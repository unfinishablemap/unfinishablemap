---
name: collect-chatgpt-review
description: Open a previously-commissioned ChatGPT conversation in Chrome, check whether the assistant response is ready, extract it as markdown, write the file with seed frontmatter, mark the pending entry collected, and invoke /outer-review to process it.
context: fork
agent: general-purpose
---

# Collect ChatGPT Review

Pairs with `commission-chatgpt-review`. Reads `obsidian/workflow/pending-reviews.yaml`, finds a ready conversation, extracts the response, and produces an outer-review file ready for processing.

## When to Use

- Triggered every loop iteration by `evolve_loop.py` when a pending review is older than 90 minutes AND the loop is inside the 00:00–07:00 UTC automation window.
- Manual invocation: `/collect-chatgpt-review` (uses oldest ready entry) or `/collect-chatgpt-review <target_filename>` (specific entry).

The skill is a no-op if no ready entry exists.

## Chrome lifecycle

`/unfin-cycle` runs `uv run python -m tools.chrome_session start` before invoking this skill, so Chrome is up on the dedicated profile at `~/unfin/chrome-profiles/unfinishable` by the time you're called. Use `tabs_context_mcp` / `tabs_create_mcp` against the running Chrome; never launch or stop Chrome itself — `/unfin-cycle` runs `python -m tools.chrome_session stop` after this skill returns.

For manual invocation, either run `python -m tools.chrome_session start` first (and `stop` after), or use any Chrome with the Claude Code extension already running.

## Step 1: Pick the ready entry

```python
from datetime import datetime, timezone
from tools.reviews import find_ready
ready = find_ready(datetime.now(timezone.utc), min_age_minutes=90, service="chatgpt")
```

If `ready is None`, log "No ready outer reviews; skipping." and exit.

If a `target_filename` argument was passed, prefer it: load it via `tools.reviews.pending.load_pending()` and pick the entry by filename. Reject if its status is not `pending` or its `service` is not `chatgpt`.

## Step 2: Open the conversation URL

`mcp__claude-in-chrome__tabs_context_mcp` (createIfEmpty: true). Use `tabs_create_mcp` for a fresh tab. Navigate to `ready.conversation_url`.

If this call errors (e.g. "Browser extension is not connected"), emit the literal line `CHROME_UNAVAILABLE: chatgpt collect` in your summary and stop — leave the entry `pending` for the next attempt. The dispatcher records a visible `commission-chatgpt-review-chrome-unavailable-at` timestamp so the skip doesn't masquerade as success.

Wait 5 s (the conversation loads after the page does), then check login:

```javascript
JSON.stringify({
  url: window.location.href,
  loginRedirect: /\/auth\/login|\/api\/auth\/signin/.test(window.location.href),
  editor: !!document.querySelector('[contenteditable="true"]'),
  response: !!document.querySelector('[data-response-body]'),
  loginButtons: Array.from(document.querySelectorAll('a, button')).filter(e => /^\s*(log|sign)\s*in\s*$/i.test(e.textContent)).length
})
```

**Logged out** when `loginRedirect: true`, or when `loginButtons > 0` and both `editor` and `response` are false: emit `LOGIN_REQUIRED: chatgpt session expired` and stop. The dispatcher's 24h backoff applies. If everything is false/0, the page has not loaded: wait and re-check, and take a screenshot before concluding anything. A missing `#prompt-textarea` means nothing; ChatGPT removed it.

> **DOM reference, observed 2026-12-21.** ChatGPT no longer has `[data-message-author-role]`,
> `[data-message-model-slug]`, `.markdown`, `article` or `conversation-turn` elements; do not
> read their absence as "no reply". The nesting that does exist, outermost first:
> `[data-talvt-turn-state]` → `[data-turn-transcript]` → `[data-final-response]` →
> `[data-response-body]` → `[data-markdown-text-style]` (the rendered text). These names
> change every few weeks. If they are missing but a screenshot shows a finished reply, find
> the new container from a phrase visible in the reply, finish the job, and report the drift.

## Step 2.5: Wake the tab

Web apps lazy-render DOM updates when a tab is backgrounded — the model finishes server-side, but the stop button / streaming class may persist in the DOM until Chrome flushes deferred renders. Wake the tab before checking readiness:

1. Run `computer.scroll` direction `down` with `scroll_amount: 1` to nudge the page (forces reflow + visibility events).
2. Wait 2 seconds for any deferred renders to flush.
3. Verify visibility:

```javascript
JSON.stringify({
  visibilityState: document.visibilityState,
  hidden: document.hidden
})
```

If `visibilityState !== "visible"`, log a warning and proceed — Chrome MCP commands generally make the tab visible enough for our queries. If multiple collect attempts fail to detect a ready response, escalate by re-navigating to the URL (full page load forces a fresh render).

## Step 3: Check readiness

```javascript
(() => {
  const bodies = document.querySelectorAll('[data-response-body]');
  const last = bodies[bodies.length - 1];
  const turn = last ? last.closest('[data-talvt-turn-state]') : null;
  return JSON.stringify({
    bodies: bodies.length,
    final: !!(last && last.closest('[data-final-response]')),
    turnState: turn ? turn.getAttribute('data-talvt-turn-state') : null,
    stopBtn: !!document.querySelector('[data-testid="stop-button"], button[aria-label*="Stop"]'),
    textLen: last ? last.innerText.length : 0
  });
})()
```

Run it twice, about 10 s apart.

**Ready** when `bodies >= 1`, `stopBtn` is false, `textLen` is non-zero and identical in both reads, and `turnState` is `"complete"`. If `turnState` is null (attribute renamed), accept the other conditions plus a screenshot showing the reply has ended.

**Not ready**: increment the entry's collect_attempts and exit. Next loop iteration retries.

```python
from tools.reviews.pending import increment_attempt
increment_attempt(target_filename)
```

**Abandon check** (do this before incrementing): if `(now - commissioned_at) >= 4 hours` AND still not ready, mark abandoned and surface a warning.

```python
from datetime import datetime, timezone, timedelta
from tools.reviews.pending import mark_abandoned
if (datetime.now(timezone.utc) - ready.commissioned_at) >= timedelta(hours=4):
    mark_abandoned(target_filename)
    print(f"WARN: abandoned outer review {target_filename}")
    # exit
```

## Step 4: Copy the response

ChatGPT's own Copy button yields clean markdown in one step. It is the primary method; reading the DOM out in slices (Step 5) is the fallback.

1. Put a marker on the clipboard, so a failed copy cannot be mistaken for the reply:
   ```bash
   printf 'COLLECT_SENTINEL' | timeout 5 xclip -i -selection clipboard >/dev/null 2>&1
   ```
2. Scroll to the end of the reply and take a screenshot. Click the Copy icon in the action row directly **below** the reply (the leftmost icon as of 2026-12-21) with `computer` `left_click`. Code blocks and the prompt have their own Copy buttons; do not use those.
3. Save it, using an absolute path in the session scratchpad:
   ```bash
   timeout 5 xclip -o -selection clipboard > <scratchpad>/collect-body.md
   wc -w -c <scratchpad>/collect-body.md; head -c 300 <scratchpad>/collect-body.md; echo; tail -c 300 <scratchpad>/collect-body.md
   ```
   `xclip` needs the `DISPLAY` that Chrome is running on (`:10.0` on 2026-12-21).
4. Compare with the page:
   ```javascript
   (() => {
     const b = document.querySelectorAll('[data-response-body]');
     const md = b[b.length - 1].querySelector('[data-markdown-text-style]');
     const t = md.innerText.trim();
     return JSON.stringify({
       words: t.split(/\s+/).filter(Boolean).length,
       head: t.slice(0, 120),
       tail: t.slice(-160)
     });
   })()
   ```

**Accept** only if the file is not the marker, its opening and ending match the page's, and its word count is within about 5% of the page's (2026-12-21: 5,151 copied, 5,059 on the page; markdown syntax and list numbers add a few). Otherwise retry the click once, then use Step 5.

Take the prompt text from the pending entry's `prompt_text`, not from the page.

## Step 5: Fallback — read the DOM out in slices

Only if Step 4 fails. This walks the rendered reply into markdown and stores it on `window`. Query strings are stripped from URLs because the MCP content filter blocks output that contains them.

```javascript
(() => {
  function clean(url) {
    if (!url) return '';
    return url.split('?')[0].split('#')[0];
  }
  function walk(node) {
    if (node.nodeType === 3) return node.textContent;
    if (node.nodeType !== 1) return '';
    const tag = node.tagName.toLowerCase();
    if (['button', 'svg', 'img', 'style', 'script'].includes(tag)) return '';
    // KaTeX renders each formula twice; keep only its TeX source.
    if (node.classList.contains('katex')) {
      const tex = node.querySelector('annotation[encoding="application/x-tex"]');
      if (tex) return '$' + tex.textContent + '$';
    }
    const kids = () => Array.from(node.childNodes).map(walk).join('');
    if (tag === 'br') return '  \n';
    if (tag === 'strong' || tag === 'b') return '**' + kids() + '**';
    if (tag === 'em' || tag === 'i') return '*' + kids() + '*';
    if (tag === 'pre') return '\n\n```\n' + node.textContent + '\n```\n';
    if (tag === 'code') return '`' + kids() + '`';
    if (tag === 'a') {
      const href = clean(node.getAttribute('href'));
      const text = kids().trim();
      return href ? `[${text}](${href})` : text;
    }
    if (tag === 'p') return '\n\n' + kids() + '\n';
    if (/^h[1-6]$/.test(tag)) return '\n\n' + '#'.repeat(parseInt(tag[1])) + ' ' + kids() + '\n';
    if (tag === 'ul' || tag === 'ol') {
      let i = parseInt(node.getAttribute('start') || '1') - 1;
      const items = Array.from(node.children).filter(c => c.tagName.toLowerCase() === 'li').map(li => {
        i++;
        return (tag === 'ol' ? `${i}. ` : '- ') + walk(li).trim();
      });
      return '\n' + items.join('\n') + '\n';
    }
    if (tag === 'blockquote') return '\n> ' + kids().trim().replace(/\n/g, '\n> ') + '\n';
    if (tag === 'table') {
      const rows = Array.from(node.querySelectorAll('tr'));
      if (rows.length === 0) return '';
      const cells = r => Array.from(r.children).map(c => walk(c).trim().replace(/\|/g, '\\|').replace(/\n/g, ' '));
      const header = cells(rows[0]);
      const fmt = row => '| ' + row.join(' | ') + ' |';
      return '\n\n' + [fmt(header), fmt(header.map(_ => '---')), ...rows.slice(1).map(cells).map(fmt)].join('\n') + '\n\n';
    }
    return kids();
  }
  const bodies = document.querySelectorAll('[data-response-body]');
  const md = bodies[bodies.length - 1].querySelector('[data-markdown-text-style]');
  const body = walk(md).replace(/\n{3,}/g, '\n\n').trim();
  window.__collect_review_body = body;
  return JSON.stringify({ bodyLen: body.length });
})()
```

`javascript_tool` cuts each returned string at about 1,000 characters, so return an array of 900-character slices, several per call:

```javascript
(() => { const a = [], b = window.__collect_review_body; for (let i = 0; i < 4500; i += 900) a.push(b.slice(i, i + 900)); return a; })()
```

Advance the range until `bodyLen` is covered, and join the slices exactly. If one comes back `[BLOCKED: ...]`, halve that slice and retry. Write the result to the same scratchpad file and check that its character count equals `bodyLen` (count characters, not bytes: `wc -m`).

## Step 6: Write the review file

Look up the pending entry to extract its subject metadata (populated at commission time):

```python
from tools.reviews import load_pending
entry = next(r for r in load_pending() if r.target_filename == target_filename)
subject_articles_csv = (
    ",".join(entry.subject_articles) if entry.subject_articles else None
)
```

If `entry.subject_type` is None, this is a legacy in-flight commission predating the steerable-subject system — omit the `--subject-*` args entirely (the script renders no `subject_*` block).

```bash
uv run python scripts/collect_review.py \
  --target obsidian/reviews/<target_filename> \
  --prompt "$(cat <scratchpad>/collect-prompt.txt)" \
  --response-md-file <scratchpad>/collect-body.md \
  --conversation-url "<conversation URL>" \
  --model-slug <slug> \
  --commissioned-date <ISO date> \
  --extraction-method copy-button \
  --subject-type "<entry.subject_type>" \
  --subject-title "<entry.subject_title>" \
  --subject-articles "<subject_articles_csv>" \
  --subject-source "<entry.subject_source>"
```

Write `entry.prompt_text` to `collect-prompt.txt` from Python first, so the shell never has to quote it. Use `--extraction-method js-dom` if the text came from Step 5.

The four `--subject-*` flags are optional; pass them only when the pending entry has populated subject metadata. The script renders them into the file's frontmatter so the synthesis pass and recent-aged-fallback dedupe can find which articles a review covered.

**Model slug**: take it from the pending entry's `target_filename`, not from the page
(`data-message-model-slug` is no longer in the DOM, and the backend slug omits the variant
name). `outer-review-<date>-chatgpt-6-3-astra-pro.md` → `--model-slug gpt-6-3-astra-pro`.

For a GPT-6.2 fallback review the same rule gives `gpt-6-2-sol-pro`.

## Step 7: Mark collected and commit pending-reviews

```python
from tools.reviews import mark_collected
mark_collected(target_filename)
```

This updates `obsidian/workflow/pending-reviews.yaml` to set `status: collected`.

## Step 8: Invoke /outer-review

The collect skill's job ends with the file written and pending entry marked. The outer-review skill takes over:

```bash
claude --dangerously-skip-permissions -p "Run the outer-review skill with: obsidian/reviews/<target_filename>"
```

In the evolve_loop dispatch path, this happens automatically after collect returns success — the loop sees the new file and the next slot can pick it up. For manual invocation, the operator can run `/outer-review <filepath>`.

If the SKILL.md is being executed inline (not by evolve_loop), call the outer-review skill directly via the `Skill` tool: `Skill(skill="outer-review", args="obsidian/reviews/<target_filename>")`.

## Step 9: Log and exit

```
Collected outer review: <target_filename> from <conversation_url> (model: <slug>)
```

Total runtime budget: 10 minutes (extraction + outer-review processing).

## Failure modes

| Failure | Detection | Behaviour |
|---|---|---|
| No ready entry | `find_ready()` returns None | Silent skip. |
| Chrome MCP unavailable | `tabs_context_mcp` raises / "extension is not connected" | Emit `CHROME_UNAVAILABLE: chatgpt collect` and stop; leave entry pending. |
| Login expired | URL redirected to login, OR login buttons with no editor and no response | Emit `LOGIN_REQUIRED: ...` and stop. |
| Response not ready | stop button present, `turnState` not `complete`, no `[data-response-body]`, or text still growing | `increment_attempt`, exit. |
| Selectors renamed | a screenshot shows a finished reply but Step 3 finds nothing | Locate the new container from visible text and continue; report the drift. Do NOT count it as not ready: it would be abandoned at 4h. |
| Copy failed | clipboard still holds the marker, or doesn't match the page | Retry once, then Step 5. |
| Response abandoned | `commissioned_at + 4h ≤ now` and still not ready | `mark_abandoned`, log WARN, stop. |
| Both extraction methods fail | copy rejected AND `walk()` errors or returns length 0 | Log error, leave entry pending for retry. Operator inspects after a few attempts. |
| MCP filter blocks chunks | `[BLOCKED: ...]` markers persist after halving chunk size | Save what we have, mark `extraction-method: text-fallback`, file the partial review. The outer-review skill's verification step will catch quality issues. |
| `/outer-review` invocation fails | subprocess non-zero exit | The file is written and `collected`. Surface failure; operator can re-run `/outer-review` manually. |

## Important

- This skill must NEVER write a review file with status `collected` if the extracted text is empty or failed the Step 4/5 completeness check.
- This skill must NEVER skip Step 3's readiness check — extracting a half-streamed response truncates the review.
- The 4h abandon cutoff is the safety net for stuck conversations; do not extend it without operator approval.
