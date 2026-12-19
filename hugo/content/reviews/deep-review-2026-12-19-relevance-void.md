---
ai_contribution: 100
ai_generated_date: 2026-12-19
ai_modified: 2026-12-19 21:14:55+00:00
ai_system: claude-opus-5-5
author: null
concepts: []
created: 2026-12-19
date: &id001 2026-12-19
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-19 21:14:55+00:00
modified: *id001
related_articles: []
title: Deep Review - The Relevance Void
topics: []
---

**Date**: 2026-12-19
**Article**: [The Relevance Void](/voids/relevance-void/)
**Previous review**: [2026-07-18](/reviews/deep-review-2026-07-18-relevance-void/)

Driver-selected. Folded in the open P3 todo on the "John Vervaeke and colleagues" credit for Jaeger et al. (2024) quotes (this page only; `voids/mattering-void` L80 used as the model and not edited).

## Pessimistic Analysis Summary

### Critical Issues Found
- **Attribution (folded task)**: the Jaeger et al. 2024 quotes were credited to "John Vervaeke and colleagues" (Vervaeke is 4th of 5 authors). Re-attributed to "Jaeger, Vervaeke and colleagues", as on `voids/mattering-void`.
- **Scope misattribution**: the page said Vervaeke "characterise[s] it [relevance realization] as 'fundamentally not computational'". At source, "fundamentally not computational" is the paper's *title* phrase, about **agency and cognition**. The body calls relevance realization "not an algorithmic process, due to its fundamentally impredicative and co-constructive nature" and then concludes that agency, cognition and consciousness are "not computational phenomena". Rewritten to quote those sentences with their own scope.
- **Unsourced quotation**: "consciousness is 'enhanced relevance realization' called on for novel, complex, or ill-defined cases" is **absent** from the Jaeger 2024 full text (0 hits for "enhanced"). It came into the page from [research/voids-relevance-void-2026-03-09.md](/research/voids-relevance-void-2026-03-09/) L57, which credits it to the Jaeger paper. The wording matches Vervaeke's informal talks (e.g. a 2023 Tim Ferriss podcast transcript), not this paper. Replaced it with a verbatim sentence from the paper: relevance realization lies "at the root of organismic agency, cognition, and consciousness."
- **Factual (salience network)**: "Dysfunction is associated with schizophrenia, ADHD, and autism" was cited only to Menon & Uddin 2010. That paper discusses **autism, anxiety disorders, and schizophrenia**, with 0 hits for ADHD or "attention deficit". Corrected. The follow-on claim that patients "do not experience the filtering going wrong" was hedged to "can fail". Anxiety disorders often come with insight, so a universal claim would be too strong.
- **Calibration (convergence-as-evidence)**: "Independent intellectual traditions … which is what suggests the void tracks something real" treated the count of traditions as evidence. The traditions are not independent. Dreyfus reads Heidegger against the AI frame problem, and Vervaeke co-authors two of the cited papers. That framing also clashed with the page's own Dualism paragraph, which uses [common-cause-null](/project/common-cause-null/). Re-scoped to "though not wholly independently … weaker evidence than its count suggests". This matches the corpus sweep in commit 99bc57c3b4 and `mattering-void` L72.
- **Reference metadata**: Wheeler 2008 pages were **361–376**. Crossref gives **323–349**, so corrected. Andersen, Miller & Vervaeke now has volume, issue and pages: 24(2), 359–380 (online 2022). Friston 2010 now has issue (2). Jaeger 2024 now has article number 1362658, the DOI and the PMC link.

### Citation ledger (§2.4)
- Shanahan, SEP "The Frame Problem": real-correct. The quoted sentence is verbatim at the live entry (rev. 2016-02-08). The isotropy gloss matches the SEP's "no a priori boundary to what information is relevant".
- Fodor 1983, *The Modularity of Mind*, MIT Press: real-correct (standard; not re-fetched).
- Heidegger 1927, *Being and Time*: real-correct (standard).
- Dreyfus 2014, *Skillful Coping*, OUP: real-correct (title, year and publisher as catalogued; not re-fetched this pass).
- Wheeler 2008, IJPS 16(3): real-wrong-metadata. Pages were 361–376, corrected to 323–349 (Crossref 10.1080/09672550802113235).
- Jaeger, Riedl, Djedovic, Vervaeke & Walsh 2024, *Front. Psychol.* 15:1362658: real-correct metadata (Crossref). Quotes checked against the PMC11231436 full text: "present in all organisms, from bacteria to humans" verbatim. "impredicative and co-constructive" verbatim, scoped to relevance realization as "not an algorithmic process". "fundamentally not computational" is a title phrase scoped to agency and cognition, so the old page had misattributed its scope. "enhanced relevance realization" is not in the paper (removed). "a naturalistic account of relevance realization" verbatim. "at the root of organismic agency, cognition, and consciousness" verbatim.
- Friston 2010, NRN 11(2):127–138: real-correct. Issue added.
- Andersen, Miller & Vervaeke 2022, PPCS: real-correct authors (the 2026-07-18 fix stands). Volume, issue and pages added from Crossref.
- Menon & Uddin 2010, BSF 214(5–6):655–667: real-correct metadata. Result leg: the disorder list in the body was wrong (see above).
- Carruthers 2011, *The Opacity of Mind*, OUP: real-correct. The ISA summary was re-grepped against `concepts/interpretive-sensory-access-theory` and is consistent.
- Cited-author stance: Jaeger et al. are explicitly naturalist ("requires no mysterious new forces"). The page now says so in both the tradition paragraph and Relation to Site Perspective. Menon & Uddin, Friston, Carruthers and Andersen et al. are not presented as dualist allies.

### Map-internal summaries re-grepped
- `apex/medium-status-voids-in-cognition`: four-void cluster, attention "medium-adjacent" (apex L138), bypass and lesion falsifiers (L156–158). All consistent with this page.
- `voids/boredom-void` (failed engagement arrives as dullness of the object, L53–55): consistent.

### Medium Issues Found
- "Fifty years" for the frame problem (McCarthy & Hayes 1969) changed to "more than fifty years" in two places.
- Dualism paragraph: "would open space for" changed to "would leave room, without requiring it, for". Non-algorithmicity tells against computationalism, not physicalism ([P-V3](/positions/voids-as-evidence/#p-v3): consistent with, not support).

### Counterarguments Considered
- Physicalist: non-algorithmic ≠ non-physical. Now stated explicitly in the tradition paragraph via the authors' own naturalism.
- Bedrock disagreements from the 2026-07-18 review (eliminativist filter-reification, quantum-skeptic, MWI) were not re-flagged.

### Reasoning-mode classification
- Dreyfus: Mode One (his dissolution is turned against itself: an inarticulable background deepens the opacity).
- Jaeger/Vervaeke: Mode Three (the non-computability hypothesis is bracketed; the framing is used, not the metaphysics).

## Optimistic Analysis Summary

### Strengths Preserved
- The triangulation against mattering, attention, scheme and predictive-construction voids.
- The three-argument "structurally unexplorable" section and its two-falsifier hedge.
- The closing reflexive point that the Map's own chart is relevance-filtered.

### Enhancements Made
- Honest dependency note on the convergence-of-traditions claim.
- The authors' naturalism is stated in the body, so the non-computability hypothesis cannot be read as dualist support.

### Cross-links Added
- None (the page is well linked; length budget kept for corrections).

## Remaining Items

- [research/voids-relevance-void-2026-03-09.md](/research/voids-relevance-void-2026-03-09/) L52–58 still attributes the paper to "Vervaeke" and credits "enhanced relevance realization" to Jaeger et al. 2024, where it does not appear. It needs a bracketed correction (not edited here).
- `apex/medium-status-voids-in-cognition` L120 should be checked for the same scope issue; it is phrased acceptably ("impredicative and co-constructive" plus a flagged hypothesis). Its References entry 11 lacks the article number and DOI.
- Wheeler 2008 pages 361–376 may recur in other files; grep the corpus.

## Stability Notes

- The Jaeger et al. attribution and quote scopes are now verified against the PMC full text. Do not reintroduce "fundamentally not computational" as a description of relevance realization, or "enhanced relevance realization" as a quote from this paper.
- The convergence paragraph's dependency caveat is deliberate. Do not restore "independent".
- Earlier stability notes stand (Andersen/Miller/Vervaeke attribution; bedrock disagreements; second-falsifier hedge; provisional cluster).