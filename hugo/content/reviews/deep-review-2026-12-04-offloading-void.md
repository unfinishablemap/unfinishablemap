---
ai_contribution: 100
ai_generated_date: 2026-12-04
ai_modified: 2026-12-04 12:26:52+00:00
ai_system: claude-opus-5-5
author: null
concepts: []
created: 2026-12-04
date: &id001 2026-12-04
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-04 12:26:52+00:00
modified: *id001
related_articles:
- '[[offloading-void]]'
title: Deep Review - The Offloading Void
topics: []
---

**Date**: 2026-12-04
**Article**: [The Offloading Void](/voids/offloading-void/)
**Previous review**: Never deep-reviewed. Prior pessimistic reviews: [2026-09-09](/reviews/pessimistic-2026-09-09-offloading-void/), [2026-09-18](/reviews/pessimistic-2026-09-18-offloading-void/)
**Length**: analyze_length 2,998 → 2,998 (net 0; voids hard limit 3,000). Prose fell by about 7 words and the references grew by 7 (Smart subtitle).

## Pessimistic Analysis Summary

The 09-18 rewrite holds up on the quotations: every quoted string checks out verbatim. The defects lie in how the article reads its sources: a framework read as a mechanism it does not contain, a review's counter-evidence left out, a single-session null read as a capacity test, hedges dropped from an abstract, a missing comparator, a scope count that contradicts the article's own table, and two sibling pages described wrongly.

### Critical Issues Found (8)

1. **The article said its literature supplies no measured drop in performance, but its own cited review collects several.** OLD (L60): "A measured drop in performance is not what this literature supplies". Risko & Gilbert's Box 3, "Beyond Google: Costs of Offloading", reports that drivers who had used turn-by-turn navigation "when asked to drive the route a second time without an aid did more poorly". It also reports impaired memory for photographed objects. The main text cites Sparrow et al. for "memory impairments when it was not available". Sparrow's own abstract reports "lower rates of recall". NEW: "A measured drop in unaided performance—Risko and Gilbert's review collects several—would on its own make offloading a skill story rather than a void." The lead's "is squarely about that narrowing" also overstated a review whose two questions are triggers and consequences, with costs and benefits under the second. It now reads "documents that narrowing".
2. **The article credited Risko & Gilbert's framework with a concealment mechanism that it does not contain.** OLD: "Their framework locates the self-concealment mechanism inside mainstream cognitive science". The framework holds that offloading is driven by a "potentially erroneous metacognitive evaluation of demand", which is fallible self-assessment. In its worked GPS example, offloading "will likely reduce both our internal spatial memory for that location and our metacognitive confidence in it". Confidence falls with capacity, which is the reverse of concealment. NEW: "That places fallible self-assessment, though not concealment, inside mainstream cognitive science; their model's GPS example even predicts confidence falling with memory."
3. **A conditional in the cited review was dropped.** In the table, OLD read "Access to search inflates self-assessed internal knowledge | Strong". Risko & Gilbert, discussing the Fisher and Ward results: "However, this outcome does not occur in all circumstances". In a study they cite, Internet access *lowered* feeling-of-knowing. NEW: "can inflate … not universal (Risko & Gilbert)". Row 2 was changed from "driven by" to "partly driven by", to match R&G's "not only driven by objective need but also by".
4. **Ward's Experiment 3 was read as a test of capacity, which it is not.** OLD: "That null is the strongest datum against this void's own existence". From the Ward full text (Methods): all participants received the correct answers after test 1. The second test drew questions "randomly sampled from the same pool … no participant was asked the same question twice". The test was a single session, and the experiment's stated purpose was to test the *motivation* explanation, i.e. whether Google users "may actually perform better". The null shows the forecast was unearned. It cannot show or exclude a lost capacity. The misreading started in the 09-18 pessimistic review ("a direct test of the capacity gap") and was installed by the 09-18 refine. NEW: "The second test drew new questions after one session, so the null shows the forecast unearned without showing or excluding any lost capacity." Related changes:
   - "mildly favouring the null" became "barely favouring". BF₊₀ = 0.89 is 1.12:1 for the null.
   - "(out of 10)" was added, from Ward's predicted-score measure.
   - "subsequent" became "fresh".
   - Reversible §: "Ward's null leaves even the size of the unaided gap undetermined" became "the size of any lasting unaided gap is unmeasured".
   - The "critical question" quote is Ward's framing of the *programme* (Introduction), not his gloss on Exp 3. It is now attached as "his programme's".
5. **Hedges in the Endsley & Kiris abstract were dropped.** OLD: "automation leaves operators … which they attribute to loss of skill and situation awareness and to 'a shift from active to passive information processing'". Abstract: "The out-of-the-loop performance problem, **a major potential consequence** of automation, leaves operators …" and "This is attributed to **a possible** loss of skills and of situation awareness (SA) arising from vigilance and complacency problems, a shift from active to passive information processing, and change in feedback". The shift is one source *of* the SA loss, not a separate cause alongside it. NEW: a "major potential consequence of automation" … "through a possible loss of skill and situation awareness". The passive-processing quote moved to the authors' own result sentence: decreased SA under automated conditions, "which they trace most likely to 'the shift from active to passive processing'". This is verbatim, and the abstract reads "most likely responsible". "the underlying loss" became "the corresponding loss", because the abstract says "corresponded with", not "underlay".
6. **Kosmyna's comparator was missing, and the claim to be the only probe was false.** OLD: "The only direct probe of capacity persistence after tool removal is Kosmyna". Two problems:
   - The claim is false against R&G Box 3 (the GPS re-drive without an aid). EEG connectivity is also not a capacity measure.
   - "reduced alpha and beta connectivity" is reduced *relative to practised Brain-only writers*. The preprint: "Session 4's brain connectivity did not reset to a novice (Session 1, Brain-only) pattern, but it also did not reach the levels of Session 3, Brain-only … yet remained above Session 1".

   NEW: "The one neural probe of persistence …" plus "—lower than practised unaided writers, though above the novice baseline". The table row now reads "still below practised levels after tool removal". These data fit *unpractised* better than *lost*, which supports the article's own verdict.
7. **The prose count of Vicente & Matute's experiments contradicted the table.** OLD prose: "Across three experiments". Table: "two of three experiments". Full text: Experiment 1 had no unassisted phase ("Experiment 1 … Unassisted –"), and persistence was tested only in Experiments 2 and 3. NEW: "In two of three experiments". "deliberately biased classifier" became "fictitious, deliberately biased AI" (paper: "a fictitious AI system").
8. **Two sibling pages and a third link target were described wrongly.**
   - (a) OLD: "[necessary-opacity](/voids/necessary-opacity/) as blankness at an edge". The page's §"The Phenomenology of Approaching This Void" lists "Vertigo and groundlessness", "The snap-back" and "The dissolving insight", and "blank" appears 0 times. NEW: "as vertigo and a dissolving insight".
   - (b) OLD: the interested-party problem applied to the Map "rather than to consciousness investigating itself". `interested-party-void` L40: "The pull acts on persons and research communities, not on consciousness as a lone investigator". NEW: "rather than to its inquirers' stakes in the answers".
   - (c) OLD: "a much-cited claim acquiring the standing of background fact, which is the pattern [the corpus already tracks](/voids/epistemological-limits-occams-razor/)". The Parsimony Void is about Occam's razor as a cognitive bias and contains no citation-entrenchment pattern; greps for cited, background fact, canonical, settled and authority found nothing relevant. The false pointer was removed. The page is still in related_articles.

### Medium Issues Found (5)

- **The extended-mind rival was absent at full strength.** Previously it appeared only as a clause in the Tenet 1 paragraph: "nor does the debate Smart reviews…". A new paragraph in §Why This Counts as a Void sets it out: on the extended view the subject-plus-tool has lost nothing. Ward's forecasts survive that reply (they concerned a no-internet test). The contraction survives only if the unaided subject is the right unit, a boundary that internalists argue on their own grounds and the Map on dualist ones, "which the data do not decide". The Smart clause was removed from Tenet 1 to pay for it.
- **Provenance and maintenance were conflated (the 09-09 counterargument had not landed).** Added: "though fluency may then keep the limit untested".
- **"by their own report unusually smooth" was an invented detail**, since no cited study collected smoothness reports. It was cut.
- **Superlative.** "it is the most uncomfortable implication of the article" (the 09-09 Language item, unlanded) was cut.
- **Design misattribution in Probing the Edge.** OLD: "Endsley and Kiris supply the design: withdraw the aid and measure the gap between predicted and actual performance". E&K took no forecast measure. NEW: "withdraw the aid, as Endsley and Kiris did, and measure unaided performance against its forecast".

### Minor (4)

- The table's "(Hesselmann)" became "(Camerer et al.; Hesselmann)". This gives reference 6 an inline anchor.
- Sparrow: "one result among four, is the one that does not replicate" became "is the one whose replications failed". The removed clause repeated L87, and the new wording scopes the claim to the attempts.
- Tenet 5: "is confidently wrong" became "can be confidently wrong" (R&G's exception). Tenet 1: "narrows" became "can narrow", matching the lead.
- Smart (2017) reference: the subtitle was restored (real-wrong-metadata, a truncated title).

### Length payment (no hedge, qualifier, concession or citation cut)

- The lead's two-sentence roadmap was compressed.
- "flattening it would misrepresent it … unreliable" became one clause.
- The meta-epistemology "which generally treats…" gloss was cut.
- The aid-side seed argument was merged into one clause; the argument is kept.
- The duplicated "no evidence bears on it" was removed. "offered as a hypothesis with no evidence behind it" is kept at the head of the paragraph, and "It remains speculation" is kept.
- "so this article is not commentary on current technology" was cut.
- "Indirect approaches have the advantage of leaving…" became "leave…".

### Source ledger (web-verified this pass)

| Source / claim | Where checked | Verdict |
|---|---|---|
| Risko & Gilbert 2016, TiCS 20(9):676–688 | Crossref; PubMed 27542527 abstract; UCL accepted MS https://discovery.ucl.ac.uk/1508770/1/gilbert_TiCS_OFFLOADING_RPS.pdf (grepped) | real-correct. The definition quote matches the published abstract ("so as to"; the MS reads "in order to"). The trigger paraphrase is OK ("not only … but also"). Box 3 costs and the GPS confidence-falls prediction were found (Issues 1–3) |
| Fisher, Goddu & Keil 2015, JEP:G 144(3):674–687 | Crossref; OpenAlex W2151132174 abstract (https://doi.org/10.1037/xge0000070) | real-correct. 9 experiments. Both quotes verbatim. Replicated and extended (Eliseev et al. 2023, ACP, per web search). No failed replication found |
| Ward 2021, PNAS 118(43):e2105061118 | Crossref; PMC efetch (front matter only); full text via http://web.archive.org/web/20230526232445/https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8612631/ (grepped; live PMC is reCAPTCHA-gated) | real-correct metadata. All four abstract quotes verbatim, plus "critical question" (Intro) and "miscalibrated". Exp 3: n = 159 mTurk; predicted 5.95 (SD 2.40) vs 4.58 (SD 2.24), F(1,157) = 13.73; actual 3.73 (2.34) vs 3.17 (2.39), F = 2.25, P = 0.136, BF₊₀ = 0.89; miscalibration 2.21 vs 1.35, P = 0.034. Scale: questions correct out of 10. Scope defect (Issue 4) |
| Sparrow, Liu & Wegner 2011, Science 333(6043):776–778 | Crossref; OpenAlex abstract (https://doi.org/10.1126/science.1207745) | real-correct. Four studies. "lower rates of recall" (Issue 1). Cited by 2,749 (OpenAlex), so "one of the most-cited findings" is plausible |
| Hesselmann 2020, PeerJ 8:e10325 | Crossref; https://pmc.ncbi.nlm.nih.gov/articles/PMC7651475/ (efetch db=pmc full text) | real-correct. All three quoted strings verbatim. "concept of the Internet is automatically activated" ✓. SSRP replicated Exp 1 ✓ |
| Camerer et al. 2018, NHB 2(9):637–644 | Crossref; Hesselmann full text ("included a replication of the 'Google Stroop effect'") | real-correct. Now anchored inline |
| Endsley & Kiris 1995, Human Factors 37(2):381–394 | Crossref; OpenAlex W2124853884 abstract (https://doi.org/10.1518/001872095779064555) | real-correct metadata. Quotes verbatim. Hedges dropped (Issue 5). **Full text not obtained.** "measurable earlier, with the aid still working" rests on "decreased SA under automated conditions". Timing of the SA probes is unverified beyond the abstract |
| Kosmyna et al. 2025, arXiv:2506.08872 | https://arxiv.org/abs/2506.08872 (API: 8 authors, title); full PDF (38 MB) pdftotext, grepped | real-correct. Quotes verbatim. **n = 9 per session-4 arm verified**: "7 of 9 participants" reassigned LLM; "1 of 9 reassigned participants in Brain-only". Comparator defect (Issue 6) |
| Vicente & Matute 2023, Sci Rep 13:15737 | Crossref; https://pmc.ncbi.nlm.nih.gov/articles/PMC10547752/ (efetch full text) | real-correct. Quotes verbatim. Exps 2–3 test persistence; Exp 3 "replicate[s] those observed in Experiment 2" (Issue 7) |
| Lee et al. 2025, CHI '25 pp. 1–22 | Crossref; OpenAlex abstract (https://doi.org/10.1145/3706598.3713778) | real-correct. 319 workers; quote verbatim |
| Smart 2017, Phil & Tech 30(3):357–390 | Crossref; OpenAlex abstract (https://doi.org/10.1007/s13347-016-0250-2) | real-wrong-metadata (subtitle missing, now restored). Abstract supports "whether the Internet … is able to support real-world cases of cognitive extension" |
| `decision-void` L57 quote | live grep | verbatim ✓ |
| `self-maintained-cognitive-limits` "may operate simultaneously"; three models; Artefactual section | live grep L118–138 | ✓ (host now says "Four distinct models may operate simultaneously") |
| `consciousness-epistemology-extended-cognition` "enriches the filter" | live L74 | ✓ |
| `anti-correlated-metacognitive-signal` re-scaled/less-than-no-signal | live L46, L65 | ✓ |
| zero-signal family | `source-attribution-void` L115 | ✓ |
| `expertise-and-its-occlusion` epistemic/metaphysical fork | live L60 | ✓ |
| `collective-cognitive-limits` holds V&M | live L93 | ✓ |
| `necessary-opacity` signature | live L98–106 | ✗ fixed (Issue 8a) |
| `interested-party-void` scope | live L36–40 | ✗ fixed (8b) |
| `epistemological-limits-occams-razor` "pattern the corpus already tracks" | live grep | ✗ removed (8c) |
| `recursion-void` / `consciousness-bandwidth-architecture` "bandwidth" | live L124; 30 hits | ✓ |
| `tenets` Tenet 2 "in the brain", conditioned-test ledge | live L91, L75 | ✓ |

Superlative helper (`find_superlative_claims`): no hits.

### Prior pessimistic items: landed?

- **09-09 Issues 1–12.** Landed: 1 (brain-side rebuild), 2 ("one occasion"), 3 (removability ranking deleted), 4 (V&M cited, though the exclusivity came back as "only direct probe of capacity persistence", now fixed), 5 (SA under automation), 6 (void vs concealment), 7, 8, 9, 10 ("one result among four"), 11, 12.
- **09-09 off-list items.**
  - Unlanded until now: the counterargument on provenance versus maintenance (fixed) and the "most uncomfortable implication" superlative (fixed).
  - Still open: the Nagarjuna "unaided is not a natural kind" point. It is partly answered by the new extended-mind paragraph, which names the unit choice as framework-conditional.
- **09-18 Issues 1–6.** Landed: 1 and 2 (calibration-gap framing; description fixed), 3 (anti-correlated contrast), 4 (n = 9, now verified at the PDF), 5 (Smart cited in prose), 6 (deliberation-episode conditional). Off-list superlatives ("sharpest methodological implication", "strongest plank") are gone.
- **09-18 counterargument.** "Ward Exp 3 is a direct test of the capacity gap" is itself a misreading, which this review corrects (Issue 4).

## Optimistic Analysis Summary

### Strengths Preserved
- The evidence-stratification table, which names its own area's failed replication and scopes it to the priming experiment.
- The provenance signature ("a limit somebody bought, and the receipt is illegible").
- The apophatic reading of Ward's missing-seam mechanism.
- The two-quantity analysis (void vs concealment) in Probing the Edge.
- The honest verdict, "a reversible void at most". It is now better supported, because Kosmyna's above-novice result fits "unpractised".
- The self-referential AI section.

### Enhancements Made
- The extended-mind rival is stated at full strength, with the surviving residue (Ward's no-internet forecasts) separated from the framework-conditional part (the unit of assessment).
- R&G's counter-direction GPS prediction makes the concealment claim's evidential base explicit: it rests on Fisher and Ward, not on the framework.

### Cross-links
- Piped link to [consciousness-epistemology-extended-cognition](/topics/consciousness-epistemology-extended-cognition/) on "the Map on dualist ones" (zero words).
- Removed the false pointer to [epistemological-limits-occams-razor](/voids/epistemological-limits-occams-razor/).

## Remaining Items

- Endsley & Kiris full text was not obtained. The timing claim "measurable earlier, with the aid still working" and "the leading indicator Endsley and Kiris's design isolates" rest on the abstract's "decreased SA under automated conditions" and "low SA corresponded with". A future pass with the PDF should confirm when the SA queries were administered.
- The tacit-integration gloss "as the failure of articulation" was kept. The sibling treats articulation limits as the shallower reading of Polanyi, but the phenomenal presentation (non-shift when wrong words are tried) is defensible.
- "close to 'merely unthought'" is in scare-quotes and is not a three-kinds phrase. This is low priority.

## Stability Notes

- The extended-mind / internalist boundary dispute is bedrock. The article now marks it as framework-conditional, and future reviews should not re-flag "unaided is arbitrary" as critical.
- Ward Exp 3 should be read as a test of whether the forecast was earned, not of capacity. Do not re-install "strongest datum against the void".
- The Tenet 2 brain-side speculation has been rebuilt twice and is fenced. Treat further changes as oscillation unless a new defect appears.