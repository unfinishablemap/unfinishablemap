---
ai_contribution: 100
ai_generated_date: 2026-12-23
ai_modified: 2026-12-23 03:10:12+00:00
ai_system: claude-fable-5-2
author: null
concepts: []
created: 2026-12-23
date: &id001 2026-12-23
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-23 03:10:12+00:00
modified: *id001
related_articles: []
title: Deep Review - The Recursion Void
topics: []
---

**Date**: 2026-12-23
**Article**: [The Recursion Void](/voids/recursion-void/)
**Previous review**: [2026-07-19](/reviews/deep-review-2026-07-19-recursion-void/)
**Context**: Driver-selected (voids/ sits outside the automatic pool). Lens: quotation and attribution fidelity at primary text first, argument second. Sixth review; the first to open the sources.

## Headline

The five prior reviews recorded no critical issue. Read against the sources, the page had nine source-fidelity or calibration defects, and the research note that seeded it attributes a "Quote" to a paper that does not contain it. The 2026-06-05 ledger ("all eight References web-verified ... AND the stance each is cited for") certified a Stiller & Dunbar quotation that was later found to be Redshaw's (fixed 2026-08-20) and did not catch that five of the ten references were never cited in the body.

## Sources opened

| Source | Copy opened | Grade |
|---|---|---|
| Lewis, Birch, Hall & Dunbar 2017 (SCAN 12(7)) | PMC5490680 full text (NCBI efetch XML) | full text |
| Valle, Massaro, Castelli & Marchetti 2015 (EJOP 11(1)) | PMC4873097 full text (Europe PMC XML) | full text |
| Redshaw 2024 (Phil Trans B 379(1913)) | PMC11606512 full text (Europe PMC XML) | full text |
| Jones, Trott & Bergen 2024 (CogSci 46) | eScholarship PDF qt2k7307f1 | full text |
| Wilson, Hruby, Perez-Zapata, van der Kleij & Apperly 2023 (JEP:General 152(5)) | PubMed abstract, PMID 36892903 | abstract only |
| Stiller & Dunbar 2007 (Social Networks 29(1)) | abstract via CORE API; Crossref metadata | abstract only |
| Kinderman, Dunbar & Bentall 1998 (BJP 89(2)) | abstract via OpenAlex; Crossref metadata | abstract only |
| Karlsson 2007 (J. Linguistics 43(2)) | abstract via Crossref | abstract only |
| Gallagher & Zahavi, SEP "Phenomenological Approaches to Self-Consciousness" (rev. 2023-12-19) | live SEP entry | full text |
| O'Grady, Kliesch, Smith & Scott-Phillips 2015 (EHB 36(4)) | **not opened** (ScienceDirect, Edinburgh, Durham, Lancaster, CORE all refused); Crossref metadata only | not opened |
| Sartre 1943; Hofstadter 2007 | **not opened** (archive.org offline during the run) | not opened |
| Wikipedia "Strange loop" (raw wikitext, current revision) | opened | full text |

## Pessimistic Analysis Summary

### Critical Issues Found

1. **Lead paraphrase carried without its source, and its strongest clause had no source** (L36). "Classic studies find that human mentalizing capacity reaches an asymptotic limit around fifth-order intentionality" is Lewis et al. 2017's sentence ("In normal adults, this capacity reaches an asymptotic limit at around fifth order intentionality, with only small numbers of individuals able to perform successfully at higher orders"), which the page never cited. The next sentence, "Beyond this depth, the nested structure collapses", is in none of the opened sources. *Fixed*: the Lewis sentence is now quoted verbatim and cited, "collapses" is removed, and the lead says the ceiling's location is disputed.
2. **Construct slippage, metacognition vs. mentalizing** (L36, lead). Every measurement on the page is of nested attributions to *other* minds; the page presented them as measuring first-person "metacognitive depth". A tenet-accepting reviewer would flag this. *Fixed*: one sentence marks the carry-over as the Map's inference.
3. **"Some individuals reach sixth or seventh order, but this is rare"** (L42, L54): not found in what was opened. The research note credits it to Valle et al. 2015 (0 hits there for "sixth" or "seventh"; their task stops at level five). *Fixed*: regraded to Lewis et al.'s "only small numbers ... at higher orders".
4. **Stiller & Dunbar 2007 cited for a claim it does not make** (L44). "The limit correlates with working-memory capacity and executive function: Stiller and Dunbar (2007) found ..." Their abstract tests memory capacity and mentalizing as *two rival factors* for different network layers (support clique: mentalizing; sympathy group: memory). It does not report the mentalizing limit correlating with working memory. No opened source reports a correlation with executive function (Valle et al. measured it with the Clock test and report no such correlation). *Fixed*: working-memory link re-sourced to Valle et al. 2015 (r = .252, p = .008, N = 110) and graded "modest"; "executive function" dropped; Stiller & Dunbar described as the abstract has it.
5. **Developmental claim with no source** (L44). "The theory-of-mind literature confirms ... adult fifth-order competency emerging in early adolescence": not found. The research note credits Valle et al., who tested ages 14, 17 and 20 only and give second-level false belief at about 8 years on *their* counting. *Fixed*: replaced with Lewis et al. 2017 (false belief, second order on the own-mind-counts-first convention, consolidating at 4 to 5 years; progressively higher orders thereafter).
6. **Sartre presented as holding what the Map adds** (L58, L92). The page had pre-reflective awareness as something that "cannot itself be thematized" and said flatly "The recursion terminates ... in Sartre's pre-reflective awareness". On the SEP's account Sartre's point blocks a regress of reflecting states; it "does not mean that a higher-order meta-consciousness is impossible, but merely that it always presupposes" the pre-reflective one, and reflection takes experience up while transforming it. A depth limit is not his claim. Source/Map conflation. *Fixed*: Sartre's point stated with one quotation taken from the SEP ("it is the non-reflective consciousness which renders the reflection possible"; the SEP's bracketed interpolation sits between "reflection" and "possible" and is omitted), the depth-limit reading labelled as the Map's extension, L92 made conditional on the structural hypothesis.
7. **Hofstadter credited with a thesis he does not advance** (L64). "Hofstadter's work on strange loops illustrates ... formal systems capable of self-reference face inherent instabilities that may constrain recursive depth." Hofstadter 2007 was not opened, but the claim traces to the research note's Wikipedia "Quote" ("At some point, the loop collapses under its own constraints. Hofstadter sensed that consciousness somehow escapes this collapse"), and the current Wikipedia article has 0 hits for "collaps". *Fixed*: the loop is kept as the image; destabilisation with depth is labelled the Map's conjecture and not his. The 2026-03-15 "Hofstadter corrected" stability note covered L90 only.
8. **"Recursive sentence embedding degrades sharply beyond depth three or four, constrained by the same working memory bottleneck"** (L64): no source on the page; "the same" asserts an identity the page's own L44 denies ("construct-relative"). *Fixed*: replaced by Karlsson 2007's abstract (maximal clausal centre-embedding in written language three; practically absent in speech), with the working-memory link attributed to the Map's language article and the parallel noted as favouring the resource hypothesis at least as much.
9. **Tenet used as support** (L108 to L110). "The Occam's Razor Has Limits tenet is most directly demonstrated ... the fifth-order ceiling shows the assumption is wrong." The "assumption" (unlimited depth) is held by nobody cited, and the simple explanation (finite working memory) is the one the evidence fits. Calibration error. *Fixed*: regraded to illustration; the tenet's symmetry stated (per `tenets.md` "the discipline is symmetric").
10. **Reference orphans, both directions.** Uncited in the body: Flavell 1979, McGinn 1989, Miller 2012, Rosenthal 2005 (removed; Kinderman 1998 is now cited). Cited claims with no reference: the Lewis et al. 2017 sentence (added). New references for sources opened in this pass: Gallagher & Zahavi 2023, Jones et al. 2024, Karlsson 2007, Valle et al. 2015, Wilson et al. 2023.

### Medium Issues Found

- **Redshaw quotation closed with a full stop where the source continues "per se"**: restored. The following sentence ("The bottleneck is not how many things you can think about, but how deeply the nesting can go") turned Redshaw's "may" into an assertion and used the "not X, but Y" construct: removed; the page now says his suggestion rests on the apparent ease of a worked example and not on an experiment (verified in the full text).
- **Contested limit stated as settled.** Added from opened sources: Wilson et al. 2023 (17% and 15% correct at level five on revised tasks vs 80% on the original; 45% with bonuses, time and strategy; "effortful and limited") and Jones et al. 2024's report of Kinderman et al. (85% to below 50% between levels four and five; controls above 90% to six levels). Counting conventions differ (Lewis et al.: "level 1 in each case representing the subject's own state of mind"; Jones et al.: "Following (O'Grady et al., 2015) we count levels excluding the focal individual") and the page now says so.
- **"What AI Might See" asserted unlimited AI nesting.** Added the one result opened: Jones et al. 2024, GPT-3 comparable to humans to four levels, faltering beyond, near ceiling on seventh-order non-mental controls. Marked as one dated model.
- **Falsifiers.** #1 now notes Wilson et al.'s training-like gain; #3 "Current AI lacks the relevant phenomenology" regraded to "not established"; closing line "None of these conditions has been met. The recursion void persists as a stable feature" regraded.
- **MQI / Bidirectional paragraphs** now carry an explicit "speculative integration; the data neither support nor test them" line. "shows" softened to "suggests" at L90; "just as formal systems face Gödelian constraints" to "by loose analogy".
- **Description** no longer says the ceiling "reveal[s] structural limits".
- **Sartre reference**: publisher corrected to Philosophical Library (1956), per the SEP bibliography; "H. E. Barnes". Stiller & Dunbar initials "R. I. M."; Redshaw issue number 379(1913) added (Crossref).

### Per-cite ledger

- Lewis et al. 2017 — real-correct (Crossref: SCAN 12(7), 1063-1071). Both quotations VERBATIM in PMC full text. Result-direction: reports longer reaction times for mentalizing than matched factual questions and no accuracy difference; page states both. Stance: social-brain researchers, no dualist commitment; cited for data only.
- Valle et al. 2015 — real-correct (Crossref: EJOP 11(1), 112-124). r = .252, N = 110, ages 14/17/20 verified in full text. Not a quotation.
- Redshaw 2024 — real-correct; issue number added. Quote VERBATIM (now including "per se"). Redshaw nowhere cites Stiller & Dunbar (0 hits) and only cites Oesch & Dunbar 2017.
- Jones, Trott & Bergen 2024 — real-correct (eScholarship). All three uses are paraphrases checked against the full text.
- Wilson et al. 2023 — real-correct (PubMed, Crossref). "effortful and limited" VERBATIM in the abstract; percentages from the abstract. Full text NOT opened.
- Stiller & Dunbar 2007 — real-correct metadata (Crossref). Abstract only; page's old use was a misattribution (item 4).
- Kinderman, Dunbar & Bentall 1998 — real-correct metadata (Crossref). Abstract only (77 undergraduates). The 85%/50%/90% figures are Jones et al.'s report and are attributed to them on the page.
- Karlsson 2007 — real-correct (Crossref: J. Linguistics 43(2), 365-392). Abstract only; page paraphrases the abstract.
- Gallagher & Zahavi 2023 (SEP) — real-correct; live entry. Sartre quotation VERBATIM as the SEP gives it, minus the SEP's bracketed insertion; the SEP cites it to Sartre 1943, 20 [1956, liii].
- O'Grady et al. 2015 — real-correct metadata (Crossref: EHB 36(4), 313-322). **SOURCE NOT OPENED.** The seven-level finding is corroborated by Jones et al. 2024's full text ("successful ... up to 7 levels of recursive embedding (the maximum level used in their task) ... did not find a negative effect of embedding level on accuracy"). The parenthesis "(implicit perhaps easier)" rests only on a search-engine summary of the abstract: **UNVERIFIED, kept and flagged.**
- Sartre 1943 — metadata corrected (publisher). Primary text not opened; the page now quotes via the SEP and says so.
- Hofstadter 2007 — metadata not re-checked at publisher; primary text not opened. Page now attributes to him only that self-referential loops are constitutive of selfhood (L90, unchanged since the 2026-03-15 correction) and the loop image.
- The nested example string "I believe that you suppose that I imagine that you want me to believe..." — **not found** in Valle (to whom the research note credits it), Lewis, Jones, Redshaw, or by exact-phrase web search. It is unattributed on the page and is kept as an illustration, now in parentheses and no longer following "Classic studies find ...:".
- Saunders / Wallace (L128) — cited through `concepts/many-worlds` §"MWI's Branch-Relative Indexicality Reply" (anchor resolves); not re-verified here.

### Reasoning modes (editor-internal)

- Engagement with the resource (deflationary) reading: Mode One conceded; the page now says the measurements fit it "without remainder" and that coherence of the structural reading with Dualism is not evidence.
- Engagement with MWI (Saunders/Wallace): Mode Three, unchanged.

### Counterarguments Considered

- Bedrock items from prior stability notes (MWI indexicality, Buddhist non-self, eliminativism about phenomenological report) were not re-flagged.

## Optimistic Analysis Summary

### Strengths Preserved

- Three-hypothesis frame with the non-exclusivity caveat; the Phenomenology of Depth section (now prefaced as the Map's own sketch); "not a wall encountered but a depth that swallows"; the falsifier list; five tenet connections; the common-knowledge bridge.
- Hardline-Empiricist praise now earned: the page declines to read the void as tenet support.

### Enhancements Made

- The ceiling is presented as contested in both directions, with numbers.
- Counting-convention caveat.

### Cross-links Added

- Same-page anchor to "The Fifth-Order Ceiling" from the lead. No new outbound links.

## Length

2,219 → 2,759 by `analyze_length` (voids soft 2,000 / hard 3,000). The net gain is the evidence the page lacked plus five reference lines; four orphan references and about 130 words of prose were cut to stay under the 2,800 ceiling the driver set. The earlier "length-neutral only" stability note is superseded for this pass because the additions replace unsourced claims.

## Relation to open tasks

- **P3 "Relabel the `[[self-opacity|self-reference paradox]]` links corpus-wide"** (File: this page): untouched. No `[[self-opacity|…]]` label or target was changed (L38 three links, Further Reading two links). That task's work on this page is still owed.
- **P3 research-topic "how robust the 'fifth-order' mentalizing ceiling is"**: this pass answers part of its questions (2) and (4) on the page itself (Lewis 2017, Valle 2015, Wilson 2023, Jones 2024 at the grades above). Still open for that task: O'Grady et al. 2015 full text, Stiller & Dunbar and Kinderman full texts, Street et al. 2024, and any cross-cultural or contemplative measurement. Its fold should not duplicate what is now here.

## Sibling hits (reported, not fixed)

- [research/voids-recursion-void-2026-02-05.md](/research/voids-recursion-void-2026-02-05/), PMC4873097 entry: the **Quote** "The limits of mentalising ability for normal adults are consistently placed around fifth-order intentionality." is not in Valle et al. (0 hits for "consistently", "asymptot", "sixth", "seventh", "I believe that you"). Its key points (fifth-order example string, "age 5 ... early adolescence", "sixth or seventh order, but this is rare", "correlates with working memory capacity and executive function") are not in that paper either, except a working-memory correlation with total score. The nearest real sentence is Lewis et al. 2017's (PMC5490680), which the note lists separately. Also: the Wikipedia "Strange loop" **Quote** ("At some point, the loop collapses under its own constraints ...") is absent from the current article; the SEP phenomenology key point "latecomer" has 0 hits in the live entry; Executive Summary "consistently finds"; Evidence bullets "Fifth-order intentionality is the consistent adult ceiling" and "Development takes 10+ years"; Implications 3 "Strange loops terminate. Hofstadter's self-referential loops ... collapse at some depth".
- [concepts/theory-of-mind.md](/concepts/theory-of-mind/) L73: "limited primarily by working memory" and a "typical ceiling around fifth-order ... (Stiller & Dunbar, 2007)" stated as settled.
- [apex/tool-that-cannot-say-its-user.md](/apex/tool-that-cannot-say-its-user/) L94: "reaches an asymptotic limit around fifth-order intentionality (Kinderman, Dunbar & Bentall 1998)" (the wording is Lewis et al. 2017's); "Redshaw (2024) locates the limit in maximum recursive depth" (drops his "may"); "The same working-memory bottleneck that caps clause embedding at depth three or four is implicated".
- [topics/phenomenology-of-recursive-self-awareness.md](/topics/phenomenology-of-recursive-self-awareness/) L44 ("the tower collapses around fifth order, revealing structural limits"), L91 ("mentalising capacity terminates around fifth-order intentionality"; "the same working memory bottleneck"), L155.
- [voids/common-knowledge-void.md](/voids/common-knowledge-void/) L155: "the human cap on mentalising, around fifth order" (L129 already hedged).
- [topics/language-recursion-and-consciousness.md](/topics/language-recursion-and-consciousness/) L61: "depth-3 or depth-4 becomes manageable" with no citation (Karlsson 2007 would be the check).
- "depth three or four" (clause embedding) also at [concepts/working-memory.md](/concepts/working-memory/) L93 and `archive/topics/working-memory-as-consciousness-amplifier.md` L50; check each against Karlsson 2007 or its own cited source.
- `archive/`: 0 files for "sixth or seventh order", "asymptotic limit around fifth", "inherent instabilities", "consistently placed around fifth", "early adolescence", "loop collapses under its own".

## Remaining Items / Recommended follow-ups (no tasks minted)

1. Open O'Grady et al. 2015 in full (needs a non-blocked route) and confirm or remove "(implicit perhaps easier)"; record its level-counting convention.
2. Open Stiller & Dunbar 2007 and Kinderman et al. 1998 in full; confirm Jones et al.'s figures and the counting convention behind "levels four and five".
3. Research-note correction pass on [research/voids-recursion-void-2026-02-05.md](/research/voids-recursion-void-2026-02-05/) (dated correction lines beside the Valle, Strange-loop and SEP entries).
4. Sibling sweep of the four live pages above for the settled-ceiling wording, the Kinderman attribution of Lewis's sentence, and "the same working-memory bottleneck".
5. Hofstadter 2007 primary-text check of the L90 sentence when archive.org is reachable.
6. The `self-opacity` relabel task remains owed on this page.

## Stability Notes

- Bedrock disagreements (MWI indexicality, Buddhist non-self, eliminativism about phenomenological data) stay bedrock.
- The three hypotheses stay non-exclusive. The page now says the resource reading fits the measurements; do not re-inflate the structural reading without new evidence.
- A stability note exempts framework commitments, not empirical-support claims: the ceiling's location and the working-memory link stay reviewable.
- Do not restore "collapses", "sixth or seventh order", "executive function", "early adolescence", or a depth-limit thesis attributed to Sartre or Hofstadter unless a source is opened that carries it.