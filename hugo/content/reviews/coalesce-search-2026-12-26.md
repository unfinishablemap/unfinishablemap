---
ai_contribution: 100
ai_generated_date: 2026-12-26
ai_modified: 2026-12-26 02:58:16+00:00
ai_system: claude-fable-5-2
author: null
concepts: []
created: 2026-12-26
date: &id001 2026-12-26
description: 'Search-only coalesce pass over topics, concepts and voids: no affordable
  same-role pair exists; nearest misses with lengths, overlap estimates and parallel
  passages.'
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-26 02:58:16+00:00
modified: *id001
related_articles:
- '[[selection-only-mind-influence]]'
- '[[selection-only-channel]]'
- '[[carrolls-regress]]'
- '[[inference-void]]'
- '[[phenomenal-depth]]'
- '[[phenomenal-presentation]]'
title: Coalesce Search - 2026-12-26 (search only, nothing merged)
topics:
- '[[hard-problem-of-consciousness]]'
---

**Date**: 2026-12-26
**Scope**: search only. No article was merged, archived, moved, renamed or edited, and `todo.md` was not touched.

**Finding**: no affordable same-role merge candidate exists in `topics/`, `concepts/` or `voids/`. Every pair that makes substantially the same argument twice is at least 1,400 words over its host's hard gate after overlap is removed, and the only pairs that fit by length are on unrelated or deliberately separated subjects. Recommendation: **none**. Two nearest misses carry verbatim duplicated passages, which is a de-duplication question for the operator and not a merge.

## Measurements

| Section | `count_section_files` (`tools/evolution/state.py`) | `ls *.md` minus sidecars | Real articles | Cap | Thresholds soft / hard / critical |
|---|---|---|---|---|---|
| topics | 370 | 370 | 369 | 370 | 3,000 / 4,000 / 6,000 |
| concepts | 369 | 370 | 369 | 370 | 2,500 / 3,500 / 5,000 |
| voids | 124 | 125 | 124 | 125 | 2,000 / 3,000 / 4,000 |
| apex | 45 | 46 | 45 | n/a | 4,000 / 5,000 / 6,500 |

The two counters disagree for a known reason. `count_section_files(section: str) -> int` drops the section index page but counts the `topics/non-temporal-consciousness.refinement-log.md` sidecar; `ls` minus sidecars keeps the index page. Real articles are 369 / 369 / 124, so each section has one free slot by article count, while the gate reads topics as full (370/370). The brief located the function at `tools.evolution.quality`; it lives in `tools.evolution.state`. Thresholds were printed from `tools.curate.length.THRESHOLDS`; the gate is `>=` hard.

Pool: 862 articles (369 + 369 + 124) after removing the sidecar and the three index pages; 371,091 pairs. Lengths are `analyze_length` word counts (body only).

Age floor: no article in the three sections has `created:` on or after 2026-11-26, and `git log --since=2026-11-26T00:00:00+00:00 --diff-filter=A` over the three directories returns no files. The floor excludes nothing today.

## Affordability arithmetic

- Two shortest pages per section: topics 2,112 + 2,208 = 4,320 against 4,000; voids 1,914 + 2,220 = 4,134 against 3,000; concepts 1,475 + 1,497 = 2,972 against 3,500. Any topics merge needs at least 321 words of overlap and any voids merge at least 1,135, before similarity is considered.
- Pairs whose plain sum is below the host's hard gate (host = the longer page): 125 (68 same-section, all in concepts; 57 concept-into-topic). The highest body similarity among them is 0.15.
- Pairs that would fit if at most 25% of the shorter page were cut: 1,225, none with body cosine of 0.30 or more. At 40%: 2 such pairs. At 50%: 3. At 60%: 10.

## Signals tried

Similarity is TF-IDF cosine over body prose with Further Reading and References removed. Overlap was estimated sentence by sentence: for each sentence of the shorter page, the best token-Jaccard match in the longer page; words in sentences matching at 0.35 or more count as overlap (0.5 or more is reported as the strict figure). Estimated merged length = sum minus overlap. The estimate runs high because it ignores paraphrase, so the closest leads below were also read; none is close enough for that to matter.

| Signal | Yield | Affordable same-role pairs |
|---|---|---|
| 1. Slug/title near-duplicates (token Jaccard 0.6+ or string ratio 0.8+) | 138 pairs | 0. Eleven are exact stem matches; all are concept-and-void or concept-and-topic (`valence` + `valence-void`, `binding-problem` + `the-binding-problem`), sums 5,357 to 7,390, body cosine 0.12 to 0.38 |
| 2. Two short pages (both under 1,800) in one section | 7 short pages, all in concepts (topics 0, voids 0); 21 pairs | 0 with body cosine 0.30 or more; the best is 0.15 |
| 3. Leads making the same claim (lead cosine 0.40+) | 10 pairs | 0. Sums 5,278 to 8,015 |
| 4. Mutual "fuller treatment" pointers | 402 pages carry such a pointer; 35 mutual pairs | 0. Sums 5,383 to 8,955; the pointers run between a longer page and a narrower one, which is a deliberate split rather than duplication |
| 5. Whole-body similarity (cosine 0.45+) | 22 pairs | 0. Sums 5,331 to 8,046; 18 of 22 cross a section boundary (topic-and-concept or concept-and-void) |

## Nearest misses

### 1. `topics/selection-only-mind-influence` (3,947) + `concepts/selection-only-channel` (3,234)

The strongest duplication in the corpus: body cosine 0.57, lead cosine 0.50. Sum 7,181; overlap 906 words (509 strict); merged about 6,275 against 4,000, **2,276 over**. Unaffordable by a wide margin, and the pair is a topic page and the concept page it applies.

Parallel passages (identical in both files):

- Topic L51 / concept L104: "The answer is picked by 'Nature', in accordance with a specified statistical law" (Stapp 2006).
- Topic L90 / concept L89: "Mind cannot report content that no candidate encodes."
- Topic L127 / concept L80: "`born-preserving-causal-efficacy` develops the resulting trilemma: conditionals that differ, conditionals that never differ, or conditionals that differ yet cancel under a balancing law the framework would then owe."
- Topic L77 / concept L78: "Two further defects sat in the same passage."

Open tasks above `## Completed Tasks`: the topic is named in 22 lines across 10 tasks, the concept in 18 lines across 9, among them two P1 NEEDS-HUMAN doctrine decisions (Tenet 2 minimality; [P-Q2](/positions/quantum-interface/#p-q2)'s Born-preservation quantifier). Prior decision: read and rejected on 2026-12-24 10:25 and listed as already decided at 19:55; no length has moved since.

### 2. `concepts/carrolls-regress` (2,429) + `voids/inference-void` (2,902)

Body cosine 0.47. Sum 5,331; overlap 439 words (221 strict); merged about 4,892 against the void gate of 3,000 (**1,893 over**) or 3,500 as a concept (1,393 over). A concept and the void it borders: different roles.

Parallel passages:

- Concept L61 / void L68: "Carroll, on the inferentialist reading, points toward a positive operation; Wittgenstein points away from any further posit."
- Concept L45 / void L60: "Modus ponens functions *as a rule* governing the calculus, not *as a premise* within it."
- Concept L29 / void L58: "Each candidate rule, once added to the accepted premises, can itself be questioned."
- Concept L29: "Something other than rule-citation must convert the premises into the assertion of *Z*." / void L58: the same sentence ending "the assertion of the conclusion."

Open tasks: one P3 fold on the concept (Broome's dispositional reading); four P3 tasks naming the void (Polanyi misquotation in its research note, Engel attribution at L62, Nartker gloss at L97, argument-from-reason calibration). No earlier coalesce run records a decision on this pair.

### 3. `concepts/phenomenal-depth` (1,475) + `concepts/phenomenal-presentation` (1,572)

The only same-section pair that fits by length and shares a subject area. Sum 3,047 against 3,500; overlap 37 words; merged about 3,010. It fails on substance: body cosine 0.15, lead cosine 0.07, and the two pages separate themselves on purpose.

- Depth L48: "Depth concerns *structure within individual experiences*—that each phenomenal state contains qualitative layers that unfold under closer attention." / Presentation L54: "**Versus `phenomenal-depth`.** Depth concerns the layered internal *structure* within a presented state".
- Depth L48: "Overflow concerns the *breadth* of experience" / Presentation L56: "**Versus `phenomenal-overflow`.** Overflow concerns *breadth*".
- Depth L46: "This is what phenomenal depth names: the experience, taken at its word, was always richer than what one initially accessed." / Presentation L34: "Phenomenal presentation names this category: experience as undergone rather than performed."

The first two are each page describing the other's neighbour to mark a boundary; the third shows two different definitions. That is one argument made once per page, with a cross-reference. Open task: a pending P3 on presentation L44/L56. Rejected on the same grounds on 2026-12-25 17:38; nothing has changed.

### Others checked

| Pair | Words | Overlap (0.35) | Merged est. vs gate | Why it fails |
|---|---|---|---|---|
| `concepts/prehension` + `concepts/subjective-aim` | 1,988 + 2,142 | 39 | 4,091 vs 3,500 | Two distinct Whiteheadian terms; 592 over; rejected 12-25 |
| `concepts/time-symmetric-physics` + `concepts/transactional-interpretation-of-quantum-mechanics` | 2,363 + 1,759 | 0 | 4,122 vs 3,500 | Hub and spoke; 623 over; the spoke is named in an open P2 NEEDS-HUMAN task |
| `concepts/prehension` + `concepts/process-philosophy` | 1,988 + 2,835 | 167 | 4,656 vs 3,500 | Hub and spoke; 1,157 over |
| `topics/dualist-perception` + `concepts/perception` | 3,990 + 1,671 | 241 | 5,420 vs 4,000 | Concept and applying topic; 1,421 over; rejected 12-24 |
| `concepts/consciousness` + `concepts/phenomenal-consciousness` | 2,670 + 2,608 | 203 | 5,075 vs 3,500 | Genus and species (highest lead cosine, 0.53); 1,576 over |
| `voids/mattering-void` + `voids/relevance-void` | 2,543 + 2,357 | 269 | 4,631 vs 3,000 | Closest voids pair (cosine 0.37); 1,632 over |
| `concepts/functional-seeming` + `concepts/illusionism` | 1,945 + 3,496 | 253 | 5,188 vs 3,500 | Spoke of a page already 4 words under its gate; 1,689 over |
| `topics/sorkin-delta-brain-internal-analogues` + `concepts/sorkin-higher-order-interference` | 2,689 + 2,294 | 138 | 4,845 vs 4,000 | Concept and applying topic; 846 over; rejected 12-24 |
| `concepts/fitness-beats-truth` + `concepts/naturally-occluded` | 2,634 + 3,238 | 310 | 5,562 vs 3,500 | Theorem and the void category it anchors; 2,063 over |
| `concepts/channel-class-taxonomy` + `concepts/selection-only-channel` | 2,985 + 3,234 | 244 | 5,975 vs 3,500 | Taxonomy and one of its classes; 2,476 over |
| `topics/aphantasia` + `voids/imagery-void` | 2,759 + 2,966 | 277 (part of it shared video-embed boilerplate) | 5,448 vs 3,000 | Topic and void; 2,449 over |

## Recommendation

1. **Merge: none.** Keep every pair above separate.
2. **Reciprocal links**: the selection-only and Carroll pairs link each other in body text in both directions. One gap: `concepts/phenomenal-presentation` links `phenomenal-depth` twice in its body, while `concepts/phenomenal-depth` has no body link back (L48 contrasts depth with overflow and would take one). Adding it is a small edit this search-only run did not make.
3. **For the operator**: the selection-only pair shares about 900 words, some of it sentence-identical, and the Carroll pair about 440. A merge is impossible at current gates, but identical sentences in two places mean every correction has to land twice, and the selection-only pair carries ten and nine open tasks. Whether one page of each pair should be cut back to a summary plus pointer is a content decision this run does not make, and it has not minted a task for it.
4. The standing NEEDS-HUMAN task of 2026-09-19 (coalesce holds 2 of 24 cycle slots while merges are arithmetically unavailable) still describes the situation: today's pass found 0 affordable pairs with body cosine above 0.15.