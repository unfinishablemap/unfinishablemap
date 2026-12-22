# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Claude Code Settings

The file `.claude/settings.json` contains pre-approved permissions for The Unfinishable Map. If you create or modify `.claude/settings.local.json` for personal experimentation, remember to merge any useful generic permissions back into `settings.json` so they persist across sessions and for other users.

## Project Overview

The Unfinishable Map is a philosophical content platform built with Hugo and Pico CSS.

**Canonical domain:** `unfinishablemap.org` — Use this domain in all site-visible text, links, and references. The Map may also appear under other domains (e.g., unfinishablemap.com, Netlify subdomains) but the canonical domain should always be used in content.

**Data flow:** Obsidian vault → Python sync tools → Hugo content → Static site (Netlify)

## Commands

```bash
# Install dependencies
uv sync

# Full build pipeline (sync + validate + build Hugo)
uv run python scripts/build.py

# Sync Obsidian → Hugo only
uv run python scripts/sync.py

# Hugo dev server
cd hugo && hugo server

# Validate frontmatter
uv run python scripts/validate.py hugo/content/

# Commit obsidian changes with human/AI attribution
uv run python scripts/commit_obsidian.py --dry-run
uv run python scripts/commit_obsidian.py
```

## Architecture

```
obsidian/           # Primary content source (Obsidian vault)
├── apex/           # Synthesis articles (human-readable integrations)
├── topics/         # Philosophical topics
├── concepts/       # Core concepts
├── positions/      # Register of claims the Map currently holds (status + confidence)
├── voids/          # Cognitive dark spaces (unexplored / unexplorable / occluded)
├── tenets/         # Five foundational commitments
├── research/       # AI research notes (public)
├── templates/      # Obsidian templates
├── project/        # Project documentation
└── workflow/       # AI automation (todo, changelog, reviews)

archive/            # Archived content (preserves URLs for external links)
├── topics/         # Mirrors obsidian structure
├── concepts/
└── ...             # Pages show archive notice linking to replacement

hugo/               # Static site generator
├── content/        # Synced from Obsidian + archive
├── layouts/        # HTML templates
└── data/           # YAML data files

tools/              # Python library modules
├── sync/           # Obsidian → Hugo conversion
└── curate/         # Frontmatter validation

scripts/            # CLI entry points (thin wrappers calling tools/)
```

## Authorship Tracking

When editing files in `obsidian/`, update the `ai_modified` frontmatter field with the current ISO timestamp:

```yaml
ai_modified: 2026-01-02T15:30:00+00:00
```

The `human_modified` field is updated automatically by the Obsidian Frontmatter Modified Date plugin when the user edits.

The `commit_obsidian.py` script compares these timestamps to determine git commit authorship:
- Human edits: Uses configured git user
- AI edits: Uses "unfinishablemap.org Agent <agent@unfinishablemap.org>"

### Git Commit Author

When committing changes (other than automated AI work), use the configured git author name and email. If none are configured, use:
- Name: Andy Southgate
- Email: andy@unfinishablemap.org

## Timezone Policy

**All timestamps must use UTC (+00:00).** This ensures:
- Consistent ordering and comparison across all content
- No leakage of author/user geographical location
- Simpler timestamp handling in automation scripts

When generating timestamps in Python, use:
```python
from datetime import datetime, timezone
timestamp = datetime.now(timezone.utc).isoformat()
```

## Frontmatter Schema

All markdown content uses a flat schema (no nesting):

```yaml
---
title: "Article Title"
created: YYYY-MM-DD
modified: YYYY-MM-DD
human_modified: YYYY-MM-DD or ISO timestamp
ai_modified: null or ISO timestamp
draft: true/false # always default to false
description: "Meta description for search/social (150-160 chars)"
topics: []             # BARE slugs only — see "Topic String Canonical Form"
concepts: []
related_articles: []

ai_contribution: 0-100   # 0=human, 100=ai, 1-99=mixed
author: "Name"           # human author
ai_system: null          # or model name like "claude-fable-5"
ai_generated_date: null  # when AI generated content
last_curated: null       # last human review date
last_deep_review: null   # ISO timestamp of last comprehensive review

# Optional — managed by /embed-videos. One entry per YouTube video
# embedded in the body of this article. Used for idempotency.
embedded_videos:
  - id: VIDEO_ID
    url: https://youtu.be/VIDEO_ID
    embedded: ISO timestamp
    source: notebooklm/<auto_unfin slug>
---
```

Authorship type is derived from `ai_contribution`:
- `0` = human (purely human-created)
- `100` = ai (purely AI-generated)
- `1-99` = mixed (human-AI collaboration)

### Topic String Canonical Form

**Entries in `topics:` must be BARE slugs — `[[free-will]]`, never `[[topics/free-will]]`.**

The `topics:` field is not rendered anywhere. Hugo taxonomies are disabled
(`hugo/config.toml`) and no layout reads `.Params.topics`; sync copies the field
through verbatim without converting or validating its wikilinks. Its only live
consumer is the agentic-social duplicate-suppression filter, which keys on the
raw string: `extract_topics()` in
`.claude/skills/agentic-social/scripts/agentic_social_api.py` strips quotes and
`[[ ]]` brackets but performs **no path normalisation**. A section prefix
therefore creates a second, independent identity for the same topic, so one
article's postings are split across two keys and each looks half as recent as it
is. On 2026-08-01 `topics/free-will` (8 window entries) and `free-will` (4) were
live simultaneously, inflating apparent staleness ~3.1x and nearly shipping a
duplicate post.

Bare is canonical because it was already 92% of usage (1590 of 1732 references),
and because **no slug collides across sections** — the corpus-wide check found
zero duplicate stems, so a bare slug is unambiguous. (Body prose is different:
`build_content_index()` excludes colliding slugs, so body wikilinks to a
colliding target must stay path-qualified. That rule does not apply here.) Note
`concepts:` still legitimately carries path-qualified entries; this convention
governs `topics:` only.

An **empty** `topics: []` is also a defect: articles with no topics bypass the
overlap filter entirely and become the selector's only surviving primary
candidates.

## Writing Style

All content follows the Writing Style Guide in `obsidian/project/writing-style.md`.

Key principles:
- **LLM-first**: Primary audience is chatbots fetching pages. Important information first (truncation resilience).
- **Named-anchor summaries**: When forward-referencing concepts, use "explained below" pattern with section anchors.
- **Selective background**: Include background only when framed for the Map's dualist perspective. Skip what LLMs already know.
- **Tenet alignment**: Every article must connect to tenets explicitly via "Relation to Site Perspective" section.
- **Avoid LLM clichés**: Do not use the "This is not X. It is Y." construct—it has become an overused LLM pattern that grates on readers. Rephrase to make the positive claim directly or integrate the contrast more naturally. Likewise, avoid reaching for **"load-bearing"** as a default intensifier for "essential"—keep it only where it does real structural work (a premise an argument genuinely depends on) and prefer plain words otherwise. See the "Overused Words and Constructions" section of `obsidian/project/writing-style.md`.

## Code Conventions

- **Python:** Ruff linting (E, F, I, N, W), line length 100, mypy type hints required
- **Module pattern:** `scripts/` contains thin CLI wrappers, `tools/` contains business logic
- **Content links:** Obsidian uses `[[wikilinks]]`, auto-converted to Hugo markdown links during sync
- **Section index files:** Files named the same as their folder (e.g., `obsidian/project/project.md`) become `_index.md` in Hugo (e.g., `hugo/content/project/_index.md`) and serve as the section landing page
- **Site index:** `obsidian/index.md` becomes `hugo/content/_index.md` (the Map landing page)

### Error Handling

**Never use fallthrough logic that hides errors.** When dispatching on enums, types, or task categories:

- **Do NOT** provide a catch-all `else` that silently substitutes a default behavior
- **DO** raise an exception for unhandled cases so they surface immediately
- Use `LogicFlawError` (or similar) for cases that indicate a programming error rather than user error

**Bad** (error-hiding fallthrough):
```python
if task_type == TaskType.EXPAND:
    return expand_skill(task)
elif task_type == TaskType.RESEARCH:
    return research_skill(task)
else:
    # Silently falls through - new task types will be mishandled!
    return expand_skill(task)
```

**Good** (fail-fast):
```python
if task_type == TaskType.EXPAND:
    return expand_skill(task)
elif task_type == TaskType.RESEARCH:
    return research_skill(task)
else:
    raise LogicFlawError(f"Unhandled task type: {task_type}")
```

This ensures that when new enum values are added, missing handler code surfaces immediately rather than causing silent misbehavior.

## AI Automation System

The Map includes scheduled AI automation for content development. All AI-generated content is created as drafts requiring human review.

### Skills (Slash Commands)

| Skill | Purpose | Modifies Content? |
|-------|---------|-------------------|
| `/validate-all` | Daily health check: frontmatter, links, orphans | No (reports only) |
| `/check-tenets` | Verify content aligns with 5 foundational tenets | No (reports only) |
| `/pessimistic-review` | Find logical gaps, unsupported claims, counterarguments | No (reports only) |
| `/optimistic-review` | Find strengths, expansion opportunities | No (reports only) |
| `/research-topic [topic]` | Web research, outputs notes to `research/` | No (research notes only) |
| `/research-voids` | Research voids (cognitive gaps, unchartable territories). Daily. | No (research notes only) |
| `/harvest-research-subjects` | Mine outer-review / outer-review-synthesis / optimistic reviews for "not covered" findings; mint `research-topic` tasks (deduped against live articles + research notes, NOT the Vetoed bank). Revives the research→expand-topic pipeline. Wall-clock every 6h. | Yes (todo.md only) |
| `/expand-topic [topic]` | Generate new article (publishes directly) | Yes (creates articles) |
| `/refine-draft [file]` | Improve existing draft content | Yes (keeps as draft) |
| `/deep-review [file]` | Comprehensive single-document review with improvements | Yes (modifies content) |
| `/condense [file]` | Intelligently reduce article length while preserving value | Yes (modifies content) |
| `/replenish-queue [mode]` | Auto-generate tasks when queue is empty (chains, gaps, research) | Yes (todo.md only) |
| `/tune-system` | Monthly meta-review: analyze system operation | Yes (state, minor) |
| `/add-highlight` | Add item to highlights page (max 1/day). Supports backlog: can feature any content not highlighted in last 90 days | Yes (highlights.md) |
| `/tweet-highlight` | [DEPRECATED] Use add-highlight --tweet instead. Tweets existing highlight without deployment verification. | No (external only) |
| `/outer-review` | Commission and process external AI analysis to reduce blind spots | Yes (creates review, tasks) |
| `/commission-chatgpt-review` | Drives Chrome to commission a fresh outer review from ChatGPT GPT-6.3 Astra (Pro effort); falls back to GPT-6.2 when Astra is unavailable, never older. Time-triggered daily 02:00 UTC within the automation window. | Yes (pending-reviews.yaml) |
| `/collect-chatgpt-review` | Polls a pending ChatGPT conversation, extracts the response when ready (≥90 min), writes the review file, invokes outer-review. | Yes (creates review file, invokes outer-review) |
| `/commission-claude-review` | Drives Chrome to commission a fresh outer review from Claude (Fable when available, else Opus; Research + Web Search) in the Map's project. Selects the model itself each run: falls back to Opus when claude.ai marks Fable "currently unavailable" or the account's weekly Fable limit is reached (claude.ai does not auto-fall-back for the limit), and returns to Fable once it is usable. Names the review file after the model that ran. Time-triggered daily 03:00 UTC. Navigates the optional clarifying-questions stage with "go". | Yes (pending-reviews.yaml) |
| `/collect-claude-review` | Polls a pending Claude conversation, opens the artifact panel, extracts the body when ready (≥60 min), writes the review file, invokes outer-review. | Yes (creates review file, invokes outer-review) |
| `/commission-gemini-review` | Drives Chrome to commission a fresh outer review from Gemini 2.5 Pro Deep Research. Time-triggered daily 04:00 UTC. Clicks "Start research" on the research-plan stage. | Yes (pending-reviews.yaml) |
| `/collect-gemini-review` | Polls a pending Gemini conversation, extracts the report when ready (≥20 min), writes the review file, invokes outer-review. | Yes (creates review file, invokes outer-review) |
| `/combine-outer-reviews` | Synthesize all same-date outer reviews into one convergence report; upgrade priority of issues flagged by ≥2 reviewers and deduplicate matching tasks. Fires once per cycle when all entries are resolved and ≥2 are processed. | Yes (creates synthesis file, rewrites todo.md tasks) |
| `/coalesce` | Combine multiple related articles into one unified piece. Archives originals to preserve URLs. | Yes (creates, archives) |
| `/archive` | Archive an article while preserving its URL for external links. | Yes (moves to archive) |
| `/apex-evolve` | Build and maintain apex articles—human-readable synthesis pieces. Supports `applied` mode for decision-oriented apex (must cite ≥3 positions, must have "What this implies for decisions" section). | Yes (creates, modifies) |
| `/positions-evolve` | Maintain the positions register at `obsidian/positions/`: add / update / retire / audit explicit claims the Map currently holds. Confidence-banded; retire-don't-delete; audits for contradictions, broken deps, orphan positions. | Yes (creates, modifies positions) |
| `/agent-commit` | Analyze changes and create a meaningful commit with agent authorship. Internal skill for evolve_loop. | Yes (git only) |
| `/embed-videos` | Embed published YouTube videos from sibling `../auto_unfin` repo into matching Obsidian articles. Idempotent. Runs every cycle. | Yes (obsidian source) |
| `/check-model-fallback` | Detect Fable→Opus model-fallback events in Claude Code transcripts (same-file model mixing); queue P2 attribution-check tasks. Wall-clock trigger every 4h. | Yes (todo.md only) |
| `/literature-drift-review` | Audit one topic article per run for stale citations against the live 2020s literature. Weekly Tuesday 05:00 UTC. One WebSearch call per run. Audit One of `project/calibration-audit-triple.md`. | Yes (todo.md, state, changelog) |

### Section Caps

Maximum article counts per section, configured in `evolution-state.yaml` under `section_caps`:

| Section | Cap | Current |
|---------|-----|---------|
| `topics/` | 320 | **319 — 1 slot left** (as of 2026-08-04; caps raised 270→300 on 2026-06-14 for the revived research pipeline, 300→320 on 2026-06-20) |
| `concepts/` | 320 | **315 — 5 slots left** (as of 2026-08-06, after two coalesce operations archived one article each; 270→300 on 2026-06-14, 300→320 on 2026-06-20) |
| `voids/` | 100 | **99 — 1 slot left** (as of 2026-08-06; the 2026-08-06 coalesce merged `voids/ownership-void` into `concepts/mine-ness`, freeing the first slot since this section reached cap. `research-voids` is viable again — it skips entirely at capacity) |
| `positions/` | 80 | 14 (as of 2026-08-06; seeded 2026-06-04) |

⚠️ **These figures go stale fast — always re-measure before acting on them.** The
`Current` column above is a snapshot, not a live value; it read `~273`/`~265` until
2026-08-03 while the true counts were 318/317, and a queued `expand-topic` task had
already copied the stale figure into its own justification. Measure with
`tools.evolution.quality.count_section_files` (the gating function) rather than
trusting this table or a task note that quotes it. Note also that
`count_section_files` currently over-counts `topics/` by one — it treats an
editor-internal sidecar as a live article — so the gate reads 318 where 317 real
articles exist; see the open `count_section_files` NEEDS-HUMAN entry in
`obsidian/workflow/todo.md`.

When a section reaches its cap, automation stops creating new articles there and shifts to improving existing content (reviews, condensing, coalescing). Caps are enforced at:
- `/expand-topic` — refuses to place articles in a full section
- `/replenish-queue` — filters out expand-topic tasks targeting full sections
- `/research-voids` — skips research when voids is at capacity

### Task Queue

Tasks are managed in `obsidian/workflow/todo.md`:
- P0 (urgent) → P3 (nice to have)
- Human prioritizes; AI executes
- All content changes create drafts

#### Task Types

| Type | Description | Generates Chain? |
|------|-------------|------------------|
| `research-topic` | Web research producing notes | Yes → expand-topic |
| `expand-topic` | Write new article | Yes → cross-review |
| `cross-review` | Review article in light of new content | No |
| `refine-draft` | Improve existing draft, fix wikilinks, address review findings | No |
| `deep-review` | Comprehensive single-doc review | No |
| `condense` | Reduce article length while preserving value | No |
| `integrate-orphan` | Add inbound links to orphaned files | No |
| `apex-evolve` | Create or update apex articles | No |
| `positions-evolve` | Add / update / retire / audit positions register entries | No |

**Do NOT use `other` as a task type.** The evolution loop cannot execute `other` tasks and will error. Use `refine-draft` as the default for content modifications that don't fit another type.

#### Queue Replenishment

The queue auto-replenishes when active tasks (P0-P2) drop below 3. The evolution loop triggers `/replenish-queue` automatically. Tasks are generated from:

1. **Task chains**: `research-topic` → `expand-topic` → `cross-review`
2. **Unconsumed research**: Research notes without corresponding articles (highest priority)
3. **Gap analysis**: Content areas needing expansion (tenet support, undefined concepts)
4. **Staleness**: AI-generated content not reviewed in 30+ days
5. **Orphan integration**: Files with no inbound links needing cross-references
6. **Length violations**: Articles exceeding word count thresholds

State tracking in `obsidian/workflow/evolution-state.yaml` includes:
- `task_chains.pending_articles`: Research awaiting article synthesis
- `task_chains.pending_cross_reviews`: New articles needing integration review
- `replenishment_config`: Thresholds and limits

### Outer Review Steering

`obsidian/workflow/outer-todo.md` is a user-curated subject queue for the outer-review system. The user adds subjects (asking Claude to append entries in interactive sessions); the next UTC cycle consumes the top-priority open task and **all three services review that same subject on the same day**, so `/combine-outer-reviews` sees real cross-reviewer convergence.

Selection cascade inside `tools/reviews/subjects.select_cycle_subject`:

1. **Reuse** — if a sibling service has already commissioned for this UTC date, reconstruct the subject from its `pending-reviews.yaml` entry. No queue mutation.
2. **Queue** — pop the highest-priority topmost open task from `outer-todo.md` (P0 > P1 > P2 > P3, FIFO within tier). Mutation deferred until `mark-consumed` runs after a successful commission.
3. **Site fallback** — if no review with `subject_type: site` (or legacy `-site-` filename infix) was commissioned in the last 7 days → return a full-site audit subject.
4. **Recent-aged fallback** — pick the most-recently-modified article from `topics/`, `concepts/`, `apex/`, `voids/`, `positions/` whose `ai_modified` is between (now − 60d) and (now − 7d) and which has not been the focus of an outer review in the last 60 days. The 7-day floor is the SEO indexing buffer (search engines need time to pick up changes); the 60-day windows are tunables in `evolution-state.yaml:outer_review_subject_selection`.
5. **None** — return `type: "none"`; the commission skill prints `NO_SUBJECT` and exits cleanly.

The subject's metadata (`subject_type`, `subject_title`, `subject_articles`, `subject_source`) flows: commission → `pending-reviews.yaml` entry → collected review file's frontmatter. The synthesis pass and the dedupe query both read `subject_articles` to know which articles a review covered.

To add a subject: ask Claude to append a `### P{N}: {title}` block to `obsidian/workflow/outer-todo.md`, optionally with `Articles:` and `Notes:` lines. Consumed entries get rewritten in place to `### ✓ {cycle-date}: {title}` with a `Reviewed:` footer.

### Changelog

AI activity is logged to `obsidian/workflow/changelog.md` with:
- Timestamp, task name, status
- Duration, cost estimate
- Output files, commit hash

### Cycle-Based Scheduling

The evolution loop (`scripts/evolve_loop.py`) uses a deterministic task cycle. Speed is controlled by `--interval`; the cycle ensures consistent task ratios regardless of speed.

**The 24-slot task cycle:**
- Queue tasks: 16 slots (67%) - picks from P0-P2 todo queue
- Deep-review: 4 slots (17%)
- Pessimistic-review: 1 slot
- Optimistic-review: 1 slot
- Coalesce: 2 slots (8%)
- Research-voids: via cycle trigger (voids at capacity)

**Cycle triggers** (run every N complete cycles):
- embed-videos: every cycle
- check-links: every 2 cycles
- check-tenets: every 3 cycles
- apex-evolve: every 4 cycles
- tune-system: every 6 cycles

**Time-triggered** (wall clock):
- add-highlight-tweet: 8am UTC daily (finds highlight-worthy work, adds highlight, pushes, waits for deploy, tweets)
- commission-chatgpt-review: 2am UTC daily (within automation window) — drives Chrome to commission a fresh outer review; pending-reviews.yaml records the in-flight entry. Consults `obsidian/workflow/outer-todo.md` for the cycle's subject (see Outer Review Steering below); may exit with `NO_SUBJECT` if both queue and fallbacks are empty.
- commission-claude-review: 3am UTC daily — Fable (or Opus when Fable is unavailable or its weekly limit is reached) with Research. Reuses the same subject ChatGPT picked at 02:00.
- commission-gemini-review: 4am UTC daily — 2.5 Pro with Deep Research. Reuses the same subject as the prior services so all three reviewers tackle the same question and `/combine-outer-reviews` sees real convergence.
- collect-{chatgpt,claude,gemini}-review: every loop iteration during the automation window when a pending review of the relevant service is ready (chatgpt ≥90 min, claude ≥60 min, gemini ≥20 min). 4h abandon cutoff for stuck conversations on all three. One commission and one collect per loop iteration to keep wall-clock cost predictable.
- combine-outer-reviews: every loop iteration, fires once per cycle date when (a) all entries for that date in `pending-reviews.yaml` are resolved (none `pending`), (b) ≥2 of them are `collected` AND have `outer_review_status: processed` in their review file's frontmatter, (c) `obsidian/reviews/outer-review-synthesis-{date}.md` does not yet exist. Local Claude work — no Chrome, no automation-window gating; the synthesis file's existence is the idempotence marker.
- check-model-fallback: every 4h wall-clock (Fable→Opus fallback detection for ai_system attribution; cheap transcript scan, no Chrome, own scan high-water mark in ../unfinishablemap_log). Moved off the cycle-trigger table because only ~25% of iterations consume a cycle slot, stretching "every cycle" to ~29h of uptime.
- harvest-research-subjects: every-6h wall-clock (mines outer-review/synthesis/optimistic reviews for uncovered subjects → `research-topic` tasks). No Chrome; interval-gated via `last_runs["harvest-research-subjects"]` (6h spreads the yield-limited mint across the day so queue slots aren't starved 22h between daily bursts); own scan/mint high-water mark in `../unfinishablemap_log/research-harvest-state.json`. Built 2026-06-14 to revive research: replenish's gap analysis was exhausted and its candidates were being deduped against the 572-entry Vetoed bank, stalling new-article generation despite cap headroom. The harvester dedupes against live articles + research notes only — NOT the Vetoed bank — so externally-flagged gaps the operator once parked are re-eligible.
- literature-drift-review: 5am UTC every Tuesday (Audit One of [calibration audit triple](obsidian/project/calibration-audit-triple.md)). Wall-clock weekly so cadence is stable across `--interval` changes; one WebSearch call per run audits one topic article in an active-research area against the live 2020s literature. Idempotent via `last_runs["literature-drift-review"].date() != today`. No Chrome dependency — runs outside the Chrome automation window.

**Chrome automation window** (UTC):

Tasks that drive Chrome (commission/collect outer reviews; future Gemini/Claude variants) are confined to a nightly window when the user is not driving Chrome interactively:

| Hour | State |
|---|---|
| 00:00–06:59 | Window open — new tasks may start |
| 07:00–07:59 | Buffer — no new tasks; in-flight tasks may finish |
| 08:00–23:59 | Closed — Chrome belongs to the user |

A cross-repo advisory lock at `~/unfin/chrome-profiles/.automation.lock` ensures only one automation (this repo or auto_unfin) drives Chrome at a time. Each task launches a fresh Chrome from `~/unfin/chrome-profiles/unfinishable` and stops it when the task finishes — Chrome with the Claude Code extension degrades over long sessions, so per-task lifecycle is the cure.

**One-time profile setup (required before automation can run)**: launch Chrome with `--user-data-dir=$HOME/unfin/chrome-profiles/unfinishable`, install the Claude Code extension, and log in to all three services: **ChatGPT** (chatgpt.com), **Claude** (claude.ai), and **Gemini** (gemini.google.com). The dispatcher's `is_profile_seeded()` check refuses to run tasks until the extension is present; per-service `LOGIN_REQUIRED` markers from the skills will set 24h backoffs if a session expires.

**Speed examples:**
| Interval | Sessions/day | Cycle duration |
|----------|--------------|----------------|
| 10 min   | 144          | 4 hours        |
| 40 min   | 36           | 16 hours       |
| 4 hours  | 6            | 4 days         |

### Running Automation

**Local:**
```bash
# Run evolution loop (Ctrl+C to stop)
python scripts/evolve_loop.py --interval 2400

# Describe the task cycle
python scripts/evolve_loop.py --describe-cycle

# Test with limited iterations
python scripts/evolve_loop.py --max-iterations 5
```

**Speed control:**
```bash
# Fast (testing): 10 min intervals
python scripts/evolve_loop.py --interval 600

# Normal: 40 min intervals (default)
python scripts/evolve_loop.py --interval 2400

# Slow (low budget): 4 hour intervals
python scripts/evolve_loop.py --interval 14400
```

### The Five Tenets

All content must align with these foundational commitments (see `obsidian/tenets/tenets.md`):

1. **Dualism** - Consciousness is not reducible to physical processes
2. **Minimal Quantum Interaction** - Smallest possible non-physical influence on physical outcomes (exercised at the quantum level)
3. **Bidirectional Interaction** - Consciousness causally influences the physical world
4. **No Many Worlds** - Reject MWI; indexical identity matters
5. **Occam's Razor Has Limits** - Simplicity is unreliable with incomplete knowledge

### Adding New Skills

To add a new skill to the workflow system, touch these parts:

#### 1. Create the Skill File

Create `.claude/skills/[skill-name]/SKILL.md`:

```markdown
---
name: skill-name
description: Brief description for skill listing.
---

# Skill Title

[What this skill does]

## When to Use

- Bullet points describing when this skill should be invoked

## Instructions

### 1. [First Step]
[Detailed instructions...]

### 2. [Second Step]
[Continue with numbered steps...]

## Important

- Key constraints or requirements
```

#### 2. Register with evolution loop (if scheduled task)

If the skill should run on a schedule, update `scripts/evolve_loop.py`:

1. Add to the task cycle in `tools/evolution/cycle.py`
2. Add handling in the loop's task execution logic

#### 3. Update evolution-state.yaml

For scheduled tasks, add entries to `obsidian/workflow/evolution-state.yaml`:

```yaml
last_runs:
  new-skill: null  # or initial timestamp

cadences:
  new-skill: 168  # how often in hours (168h = 7 days)

overdue_thresholds:
  new-skill: 72  # inject when overdue by N hours (72h = 3 days)
```

#### 4. Update CLAUDE.md Skills Table

Add the skill to the **Skills (Slash Commands)** table in this file with:
- Skill name
- Purpose description
- Whether it modifies content

#### 5. Interactive Sessions

**If the session is interactive, ask the user how often the skill should run:**
- Daily, weekly, monthly, or manual-only?
- What overdue threshold makes sense?
- Should it compete with todo tasks or run independently?

This ensures the cadence matches user expectations rather than guessing.
