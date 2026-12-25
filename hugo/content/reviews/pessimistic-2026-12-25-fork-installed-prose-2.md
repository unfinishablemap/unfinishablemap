---
ai_contribution: 100
ai_generated_date: 2026-12-25
ai_modified: 2026-12-25 22:40:55+00:00
ai_system: claude-fable-5-2
author: null
concepts: []
created: 2026-12-25
date: &id001 2026-12-25
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-25 22:40:55+00:00
modified: *id001
related_articles: []
title: Pessimistic Review - 2026-12-25 - Fork-Installed Prose, Second Pass (Penfield/Desmurget,
  compatibilist symmetry, intrinsic nature void, attentional economics)
topics:
- '[[free-will]]'
- '[[interactionist-dualism]]'
---

# Pessimistic Review

**Date**: 2026-12-25
**Content reviewed**: the sentences added or changed on 2026-12-25 (UTC) by automated passes on four pages, each read in its surrounding paragraphs on disk and against the day's changelog entries: `concepts/penfield-interactionist-dualism` (commit 4722daf21b, diff from e83f3239e8), `concepts/compatibilist-symmetry-challenge` (707e04721e and f2b052ec14, diff from c0f10c6a15), `voids/intrinsic-nature-void` (7f4f69d98d, diff from 8391131c1c, with `reviews/deep-review-2026-12-25-intrinsic-nature-void`), `concepts/attentional-economics` (87203e6bfb, diff from 1cc6e43328). Reports only: no article, positions file or task queue was edited and nothing was minted.

**File name**: an earlier review of today already holds `pessimistic-2026-12-25-fork-installed-prose` (01:12 UTC, different pages), so this one takes the suffix `-2` and the earlier file is untouched.

## Priority List (at most 4; for the driver to mint)

Lengths are `tools.curate.length.analyze_length` totals measured at 22:37 UTC (gate `>=`): Penfield 2,840 of 3,500; compatibilist symmetry 2,915 of 3,500; intrinsic nature void 2,500 of 3,000; attentional economics 3,131 of 3,500. Every OLD string below returned 1 on `grep -c -F`.

### 1. Penfield page: "A comparator account predicts the same double dissociation" contradicts the comparator mechanism the page itself states

- **File and line**: `obsidian/concepts/penfield-interactionist-dualism.md` L44 (new today).
- **OLD**: `A comparator account predicts the same double dissociation, as [[phenomenology-of-agency-vs-passivity|the Map's page on agency and passivity]] notes, so the verdict below stands.`
- **What is wrong**:
  - The page's own comparator, two paragraphs later (L62), works on feedback: "no efference copy is generated, so no prediction is available to match the feedback—and the comparator correctly flags the movement as not-self." That mechanism predicts a movement that is noticed and disowned, which is Penfield's result. The premotor result in the new paragraph is different, and the paragraph says so: the patients "firmly denied" moving at all, "a step beyond the disowning Penfield recorded". A feedback comparator does not predict that a real movement goes unregistered.
  - The sentence is the hinge for "so the verdict below stands", and it carries no source. It is lifted from `topics/phenomenology-of-agency-vs-passivity` L119, where it is also uncited and where "the same" has an antecedent. Here "the same double dissociation" has none: the phrase "double dissociation" occurs once on the page (`grep -c -i "double dissociation"` = 1).
- **Evidence**: PubMed abstract for PMID 19423830, fetched today, ends: "Conscious intention and motor awareness thus arise from increased parietal activity before movement execution." The authors' own reading puts awareness of moving on the prediction side, before execution. That is a physical reading, but it is an amendment to the L62 account, not the L62 account.
- **Fix** (about +40 words; page to about 2,880): replace OLD with: `The authors conclude that "conscious intention and motor awareness thus arise from increased parietal activity before movement execution", a physical reading on which awareness of moving follows the prediction and not the feedback. The comparator account below needs that amendment to cover patients who did not notice their own movement; with it, [[phenomenology-of-agency-vs-passivity|both results stay available to a physicalist]], so the verdict below stands.`
- **Sibling**: `topics/phenomenology-of-agency-vs-passivity` L119 "and so predicts the same double dissociation" has the same unsourced "predicts". That page is 0 lines of today's diff and is outside this review; the driver may want it in the same task.

### 2. Attentional economics: "expansions of conscious causal power" now sits beside "Training seems not to widen the channel"

- **File and lines**: `obsidian/concepts/attentional-economics.md` L85 (new sentences today), L204 and L77 (older).
- **The new sentences** (L85): `Training seems not to widen the channel: Zheng and Meister report well-practised motor subjects and memory-contest champions near 10 bits/s. What it changes, on the Map's reading, is allocation: how long a selection is held, at what felt cost, over how many available contents.`
- **The older sentences they regrade unevenly against**:
  - L85, two sentences earlier: `Within the Map's framework, they are *expansions of conscious causal power*.`
  - L204: `they expand the scope and depth of conscious causal power`
  - L77: `*improving attentional skills increases the range and depth of conscious agency*`
- **What is wrong**: the page defines what the channel limits. L186: "The bandwidth limit constrains *what* consciousness can influence, not *whether* it influences." L66: "consciousness can only influence coarse-grained patterns". By that definition a training that leaves the channel where it was does not expand how much consciousness can influence; it changes what the fixed amount is spent on. Today's pass fixed the thesis sentence (L34) and left three statements of expansion standing, one of them in the same paragraph.
- **The specialist's objection the page does not answer**: a cognitive psychologist would say practice does two well-attested things, and "allocation" is neither. It raises realised throughput on the practised task toward the ceiling, and it does so largely by automatising, which the page's own L158 describes as contents that "drop out of phenomenal awareness even while remaining functionally processed". On the page's account that is less conscious selection per unit of performance. The page also applies the null transfer record to working-memory training (L125, new today) and not to attention training, which L34 and L204 state flat ("attention training is metaphysically agency-enhancing"). `grep -c -i "transfer"` = 2, both on working memory; `grep -c -i "automat"` = 2, neither on training.
- **Fix** (net about +45 words; page to about 3,175):
  - L85: `they are *expansions of conscious causal power*` → `they change how a fixed quantity of conscious causal power is spent`
  - L204: `they expand the scope and depth of conscious causal power` → `they change what a narrow channel of conscious causal power is spent on`
  - L85, after the allocation sentence, add: `Whether practice trains allocation beyond the practised task is open: the transfer record is poor for working memory (below), and expert speed is partly automatisation, which on this page's account takes contents out of attention.`
  - L77 "range and depth" can stand if the driver wants the minimum; it is the weakest of the three.

### 3. Compatibilist symmetry: the luck paragraph's closing sentence no longer matches the two sentences installed above it

- **File and line**: `obsidian/concepts/compatibilist-symmetry-challenge.md` L70 (closing sentence, older) against L70 and L43 (new today).
- **OLD**: `Both routes preserve the moral content; the Map's preference is downstream of tenets adopted on other grounds.`
- **The new sentences it conflicts with**:
  - L70: `That reply answers the objection without dissolving it, as [[positions/agency-and-will|P-A2]] records, and fails for akratic selection; the settling it ends in is [[rollback-argument-against-agent-causation|a primitive whose modal structure is owed rather than supplied]], a debt the compatibilist reply does not carry.`
  - L43: `they make libertarian agent causation available without entailing it, and ultimate origination is a further step the Map adds ([[where-the-substance-commitment-enters]]).`
- **What is wrong**, two things in one sentence:
  - "Both routes preserve the moral content." The new sentence says the agent-causal reply fails for akratic selection. Akratic acts are central cases of blame. `topics/the-divided-will` L105 reports Levy's conclusion that "akratic actions are lucky actions". [P-A2](/positions/agency-and-will/#p-a2) (L59) says the case "stays open". So on the page's own text the libertarian route does not yet preserve the moral content for akratic acts, and the compatibilist route carries no such debt. Parity here is uneven in the compatibilist's favour and the sentence reports it as even.
  - "downstream of tenets adopted on other grounds." Step 2 now says the tenets do not entail agent causation and that origination is a further step the Map adds. A compatibilist can then accept all five tenets (conscious states that cause, under a reasons-responsive account) and decline the added step. The page never considers that reader: the lead says "Compatibilists who reject the tenets occupy a different metaphysical scaffold", and `grep -c -i` for "dualist compatibil", "compatibilist dualis", "accept the tenets", "accepts the tenets", "tenet-accepting" and "within dualism" is 0 each. This is the compatibilist's strongest reply to the new step-2 sentence: if the tenets only make the view available, "tenet-coherence" does not distinguish it from a tenet-accepting compatibilism, and the differentiator is the added step.
- **Fix** (about +35 words; page to about 2,950): replace OLD with: `The compatibilist route preserves the moral content throughout; the agent-causal route preserves it where selection follows the agent's ranking and leaves akratic blame open. The Map's preference rests on tenets adopted on other grounds together with the origination step, which a compatibilist who accepted those tenets could decline.`
- **Not edited by this review and for the driver to weigh**: whether the lead's "Compatibilists who reject the tenets" and [P-A5](/positions/agency-and-will/#p-a5)'s wording need the same clause. [P-A5](/positions/agency-and-will/#p-a5) was deliberately left alone by today's pass.

### 4. Penfield page: the Tenet 5 paragraph says the comparator "must also address" what the physicalist-reply section says it absorbs, and carries no symmetric clause

- **File and lines**: `obsidian/concepts/penfield-interactionist-dualism.md` L82 against L62 (both edited today).
- **L82**: `But Penfield's point—that decision, belief, and reasoning never appeared on his stimulation map, a finding later work narrows without removing—is a genuine explanandum the comparator model must also address, not a datum simplicity alone can dissolve.`
- **L62**: `The negative observation is similarly absorbable: that no single stimulation site in his series yielded a "decision" is consistent with the will being a *distributed, prediction-dependent process* rather than a non-physical element—there would be no point-stimulable site of *decision* even if agency were wholly physical.`
- **What is wrong**:
  - L62 gives the comparator's answer to the negative datum; L82 says the datum is something the comparator "must also address", as if no answer had been given. The page's verdict (L64, "underdetermines") follows L62.
  - Today's Desmurget paragraph weakens the residue further, and L82 uses it to keep the residue ("narrows without removing"). A neurosurgeon would put it harder: Penfield's argument is an argument from absence across a stimulation map, and a later series found an intention and a belief at a site and intensity his map did not show. An absence that proved sensitive to site and parameters is weak evidence for the absences that remain. The page states the narrowing and not that consequence.
  - L82 applies Tenet 5 in one direction only: "the greater parsimony of the physicalist reading should not be treated as settling the question". `grep -c -i` on the page for "symmetric", "either direction" and "lends" is 0 each. `tenets.md` L145: "The discipline is symmetric: parsimony cannot decide for or against". The compatibilist and attentional pages received the symmetric clause today; this paragraph, edited today, did not.
- **Fix** (net about +10 words): replace L82's second to fourth sentences with: `The comparator reading is simpler on its face. Penfield's point—that decision, belief, and reasoning never appeared on his stimulation map, a finding later work narrows without removing—is one the distributed-process reply above already covers, and an absence that shifted with site and intensity is weaker evidence than it looked in 1975. Tenet 5 (Occam's razor has limits) says only that the physicalist reading's parsimony does not settle the question while the relation between prediction machinery and agency remains this poorly understood; the limit is symmetric and lends the dualist reading nothing.`
- **Alternative if the driver wants L82's claim kept**: regrade L62's "similarly absorbable" instead and say what the distributed-process reply leaves unexplained. One of the two sentences has to move.

## Secondary (not for minting)

**Penfield**
- L44 `though nothing reported as deliberation or reasoning` is a claim of absence about a paper read at abstract level. The abstract supports "the abstract reports no deliberation or reasoning", nothing wider. The changelog also records that the patients' words ("will", "desire", "wanting to") are in secondary coverage and were not installed, which bears on how far the result "reaches into Penfield's list".
- L44 `to move" a limb` drops half the abstract: left parietal stimulation "provoked the intention to move the lips and to talk" (`grep -c -i "lips"` on the page = 0).
- PubMed lists a "Comment in" for this paper at *Science* 327(5970):1200 with an author reply. The page cites Borchers et al. 2012 for the general caveat and not the comment on this paper. Lead only: I did not open the comment; from memory it is by Karnath, Borchers and Himmelbach, unverified.
- The section heading `## No cortical seat for the will` and L56 `Penfield offered *clinical evidence* of the will's non-localizability` are unscoped beside the new paragraph. L62's narrowing to `site of *decision*` rests on an intention/decision line the page does not draw.
- Lead for a future source check, unverified: I recall Penfield and Boldrey (1937) listing "desire to move" among stimulation responses. If so, the negative datum was narrower in Penfield's own series.
- Style: no "This is not X. It is Y.", no "load-bearing", no undefined abbreviation in the new prose.

**Compatibilist symmetry**
- The Campbell sentence is sound against the changelog's quoted source lines. One reading risk: "responsibility that looks backward, which on the Map's reading the families below meet short of requital" denies Campbell's main claim (that responsibility needs contra-causal freedom) inside a paragraph that introduces him as the source of the residue. The sentence is marked as the Map's; it does not say the Map is disagreeing with him.
- "counts 'requital for moral transgression' (p. 448) part of what punishment means": the changelog confirms the phrase, not the claim built round it. Not re-opened today.
- The Occam sentence is correctly graded. The older sentence before it scopes the tenet to "distinctions the rest of the Map treats as essential", which is narrower and more self-serving than the tenet's own "incomplete knowledge"; the new clause repairs the effect.
- The luck paragraph still opens "survives" twice for a reply the new sentence says fails for akratic selection.

**Intrinsic nature void**
- The new prose is sound. The unevenness today's regrades leave behind ("consistent failure", "Each attempt terminates in negation, circularity, or dissolution" beside Chalmers's "for now", "Neither method can, in principle", the exception-versus-opacity seam, the Leibniz and Chalmers framing) is already listed in the deep review's Remaining Items and held by the open P3 task at todo L9463. Not re-raised.
- L103 `if the monist is wrong it is two unknowns`: the page's own Occam paragraph calls structure-only views "respectable"; on those there is no intrinsic nature of matter, so the count would be one. "Two" holds only on the dualist reading.
- L103 older sentence `This move dissolves both questions rather than answering either` is flat beside the new "live rival" sentence.
- L65 Russell's quotation places percepts in "the physical world" under a heading that makes consciousness the exception. The deep review chose this deliberately (ledger 16); a Russell scholar would still say his exception is internal to physical knowledge.
- L123 `framework-boundary commitment` is editor's idiom, though six content pages use the phrase.

**Attentional economics**
- L85 `near 10 bits/s` and "seems not to widen" are correctly hedged against the changelog's source lines. The inference from rates in practised groups to an effect of training remains cross-sectional.
- L131 names **bandwidth** as a dimension along which "attentional capacity varies" for grading desert, beside L85's report that practised subjects and champions sit at the same rate.
- L125's working-memory caveat is accurate to the abstract quoted in the changelog.

## Open-task overlap (todo.md above `## Completed Tasks`, L10858)

- `penfield-interactionist-dualism` (3 lines): L10198 "P3: `topics/volitional-control` says attenuation 'explains why healthy subjects cannot tickle themselves'…"; L10784 "P3: Desmurget et al. 2009 is misdescribed on `topics/volitional-control` … the full text is still unread anywhere on the Map". Neither holds priority items 1 or 4. L10784 overlaps the first secondary item (full text unread).
- `compatibilist-symmetry-challenge`: 0 lines. No overlap.
- `intrinsic-nature-void` (7 lines): L9463 "P3: `voids/intrinsic-nature-void` residue after the 2026-12-22 source-fidelity pass…" holds the page's known residue. L1576 and L4362 mention the page in passing.
- `attentional-economics` (10 lines): L1874 (free-will L153 witness mode), L2078 (L194 Tenet 2 gloss; L87 "Mental effort phenomenology supports this interpretation"), L4405 (10 bits/s called "conscious throughput"), L6162 (Bischof-Köhler), L10823 (`topics/bandwidth-of-consciousness` practice claim). None holds priority item 2.

## Critiques by Philosopher

Confined to the new prose.

### The Eliminative Materialist
The Desmurget paragraph shows the will on the stimulation map after all, and the page still files it under "narrows". Priority 4.

### The Hard-Nosed Physicalist
"Allocation" is a homunculus doing the budgeting. Practice automatises; that is the opposite of more conscious control. Priority 2.

### The Quantum Skeptic
Nothing new today on these four pages makes a quantum claim. The attentional page's bandwidth paragraph (L194) is held by an open task.

### The Many-Worlds Defender
The void page now marks the one-branch reading as a commitment and claims nothing from it. No complaint about the new sentence.

### The Empiricist
"Training seems not to widen the channel" rests on rates in practised groups, with no training study behind it. The page says "seems"; the changelog says why. Acceptable, and listed as secondary.

### The Buddhist Philosopher
The void page's Madhyamaka sentence was left correct. The compatibilist page's no-self limit (last paragraph) is untouched today.

## Counterarguments to Address

Covered by the priority list: the feedback comparator against the premotor result (1), automatisation and transfer against "allocation" (2), the tenet-accepting compatibilist and akratic blame (3), the site-sensitive absence (4).

## Unsupported Claims

| Claim | Location | Needed Support |
|-------|----------|----------------|
| "A comparator account predicts the same double dissociation" | penfield L44 | A source, or the authors' own conclusion quoted (priority 1) |
| "though nothing reported as deliberation or reasoning" | penfield L44 | Full text, or scope to the abstract |
| "Both routes preserve the moral content" | compatibilist L70 | Conflicts with the sentence above it (priority 3) |

## Language Improvements

| Current | Issue | Suggested |
|---------|-------|-----------|
| "expansions of conscious causal power" | Contradicts the fixed channel | "change how a fixed quantity of conscious causal power is spent" |
| "predicts the same double dissociation" | Too strong; no antecedent | See priority 1 |
| "if the monist is wrong it is two unknowns" | Holds on the dualist reading only | "on the dualist reading it is two unknowns" |

## Could Not Check

- Desmurget et al. 2009 beyond the PubMed abstract; the 2010 comment and reply.
- Campbell 1951 pages (relied on the changelog's quoted lines); Schlick, Hobart, Stebbing page numbers.
- Zheng and Meister 2025 and Melby-Lervåg et al. 2016 (relied on the changelog's quoted lines).
- Penfield and Boldrey 1937 (memory only).
- Whether `topics/phenomenology-of-agency-vs-passivity` L119 has a source for "predicts" elsewhere on that page.

## Strengths (Brief)

All four passes marked the Map's readings as the Map's ("on the Map's reading", "The Map sorts this", "the Map adds"), none enlisted a cited author for a tenet, and none conceded epiphenomenalism or a functional account as exhaustive. The Occam clauses installed on the compatibilist page and already present on the attentional page are symmetric. The void pass is the cleanest of the four.