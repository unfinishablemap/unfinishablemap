---
ai_contribution: 100
ai_generated_date: 2026-12-14
ai_modified: 2026-12-14 20:48:21+00:00
ai_system: claude-opus-5-5
author: null
concepts: []
created: 2026-12-14
date: &id001 2026-12-14
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-14 20:48:21+00:00
modified: *id001
related_articles:
- '[[voids/source-attribution-void]]'
- '[[reviews/deep-review-2026-07-15-source-attribution-void]]'
- '[[reviews/deep-review-2026-06-03-source-attribution-void]]'
title: Deep Review - The Source-Attribution Void (primary-text quotation and framing
  pass)
topics: []
---

**Date**: 2026-12-14 20:48 UTC
**Article**: [The Source-Attribution Void](/voids/source-attribution-void/)
**Previous review**: [2026-07-15](/reviews/deep-review-2026-07-15-source-attribution-void/) (sixth review overall; earlier: 04-28, 05-08, 05-11, 06-03)
**Pick**: driver-selected void, case 70 of the void-quotation campaign. Eight commits had touched the page since the 07-15 review (09-19, 09-26, 10-05, 10-06, 10-07, 11-11, 11-12, 11-15). The LLM paragraph, the Wegner I-Spy sentence and the categorical-perception sentence were all new since then and had never been deep-reviewed.
**Length**: analyze_length 3,032 (hard_warning, voids hard 3,000, gate `>=`) → **2,989** (soft_warning). Net −43.
**Folded locus**: P3 "Three void pages summarise `voids/categorical-perception-void`…", item (3), this page only. **DONE** (see Critical 9).

## Pessimistic Analysis Summary

### Critical Issues Found (9, all fixed)

1. **Johnson, Hashtroudi & Lindsay (1993): dropped qualifier, and a retrieval claim turned into a storage claim.** The page said they "argue that memories do not contain native labels specifying source". Their text (p. 3, read from the page image) says: "A central claim of the source-monitoring approach is that people do not typically directly retrieve an abstract tag or label that specifies a memory's source, rather, activated memory records are evaluated and attributed to particular sources through decision processes performed during remembering." Two changes had crept in: "typically" was dropped, and "do not retrieve" became "do not contain". The feature list also cited "reasoning effort" as their example, but p. 4 lists perceptual, contextual (spatial and temporal), semantic, affective, and cognitive operations ("organizing, elaborating, retrieving, and identifying"). **Fix**: restored their claim as a paraphrase, with "typically directly retrieve an abstract tag or label", and used their feature list. The storage reading, "how the system stores content", now appears at L75 as "The Map reads the missing tag architecturally". The lead's "Mental content lacks native origin tags" became "arrives without a readable origin tag", and §Occam's "irreducibly inferential" became "typically inferential".
2. **Schacter, Harbluk & McLachlan (1984): population dropped and finding generalised.** The page said they, "extended across decades, find that for most of what we know, we cannot recover how we came to know it", and that "Most beliefs operate as orphaned content". The abstract, read from the Harvard-hosted PDF, describes "a group of patients with severe memory disorders". On "nearly .40 of the trials" where they retrieved an item, they "failed to recollect that either of the sources had imparted it". Normal subjects at matched recall "rarely failed" to do so, "although they often forgot which of the two experimenters was the correct source." **Root cause**: the seed note `research/voids-source-attribution-void-2026-04-21` L115–L122 sourced this section from the Wikipedia "Source amnesia" entry, not from the paper. **Fix**: the finding is now reported with its population and its normal-subject contrast. The everyday generalisation is kept as an unattributed claim at "much of what we know".
3. **Choice-blindness pupillometry: the direction of the finding was reversed.** The page said pupillometric follow-ups extend the seam, "sharpening the structural finding into a verbal-channel/bodily-channel dissociation". Grassi et al. (2025) conclude the reverse. Their abstract reads: "our results suggest no failure of detection, but instead higher-level, cognitively or socially driven hesitance of reporting … participants are less introspectively blind than originally portrayed." Pärnamets et al. (2023), a team that includes Johansson and Hall, read the same dilation as "possibly indicating effortful rationalization". **Fix**: the dispute is set out as `voids/narrative-void` L65 and `voids/confabulation-void` L79 already do. Both papers are added to References, and the narrower surviving claim ("the verbal channel and the pupil can come apart on the same trial") is kept.
4. **Choice blindness: a Map inference was stated as the finding.** "The phenomenology of explaining a choice and explaining a non-choice was indistinguishable from within" is not something the study measured. Johansson et al. rated third-person features of the reports. Their text: "There were no differences between the verbal reports elicited from NM and M trials with respect to these three categories" (emotionality, specificity, certainty), with all three "rated around the midline". They also found "significantly more dynamic self-commentary in the M reports". **Fix**: the sentence is removed. "confidently produced detailed reasons … as detailed and emotionally invested as genuine ones" now reads "rated no less detailed, emotional or certain than reasons for unswapped choices".
5. **Brown & Murphy (1989): unsupported frequency and confidence claims.** The page said subjects "routinely 'originate' ideas…" and "The subject is confident of originality." The abstract (via OpenAlex) says plagiarism "occurred in all three tasks … in each experiment, despite instructions to avoid such intrusions". A secondary source (APA Monitor) gives item rates of 3–9%. I found no confidence measure in the paper [unverified]. The fluency mechanism was also implicitly credited to them. **Fix**: the finding is now stated as the abstract gives it, and the mechanism is introduced as "One proposed mechanism is fluency-based attribution".
6. **Hahami et al. 2026 v2, cited through the cross-architecture link: dropped qualifiers.** The page said "steered models *locating* an injected disturbance at 88% against 10% chance". The v2 abstract reads "models localize which of 10 sentences received an injection at up to 88% accuracy (vs. 10% chance)". That is one model (Meta-Llama-3.1-8B-Instruct), and "These capabilities are confined to early-layer injections and collapse to chance thereafter." **Fix**: now "a steered model … at up to 88% against 10% chance, for early-layer injections only".
7. **Reber et al. (2012) credited with object-scene bindings.** The parenthesis credited Reber et al. 2012 with "word pairs and object-scene bindings". Its abstract covers subliminal word pairs only. The object-scene result is Wuethrich et al. 2018, which the 06-03 and 07-15 reviews carried as a LOW completeness gap. **Fix**: deleted "and object-scene bindings" (−3). Reber's sample was "young, healthy men". That restriction does not change a "can form" existence claim, so it is noted here and not added to the page.
8. **Nisbett & Wilson (1977): hedge dropped ("established").** Their abstract says "It is proposed that when people attempt to report on their cognitive processes … they do not do so on the basis of any true introspection". The quoted "may be little or no direct introspective access to higher order cognitive processes" is verbatim from the abstract's first sentence. **Fix**: "established" → "proposed".
9. **P3 item (3): categorical perception stated at the experience grade.** "A listener hears the /b/–/p/ joint" restored a grade that the 2026-10-06 passes on `voids/categorical-perception-void` had narrowed. That page now opens "Where the world offers a continuum, report arrives already carved; whether experience does is untested", and its §Sharp says "the same mind reporting a hard edge between /b/ and /p/". **Fix**: "hears" → "reports" (net 0). `grep -c -F 'A listener hears the /b/–/p/ joint'` = 0, and the "reports" string = 1.

### Medium Issues Found (fixed)

- "correlate weakly" (L87) and "are weakly correlated" (L104 layer 2) → "imperfectly". Johnson et al. say source decisions "capitalize on average differences" and are "subject to error and disruption". Neither supports "weakly".
- L93: the process-side sentence asserted "the architectural fact behind the process-side failure". It now begins "On the Map's reading" and is shorter.
- L109 Henke: "For some content the architectural layer has a direct empirical edge". This scopes the subliminal evidence and replaces two sentences that presented the general architectural claim as directly evidenced.
- L117: "the felt response is a peculiar disorientation" was unsourced. It is now tied to Johansson et al.'s SOM: "many participants also showed considerable surprise, even disbelief at times, when we debriefed them".
- §Occam's: "engaging … structurally" → "the case illustrates Occam's Razor Has Limits without evidencing it". Under the voids-support-no-tenet rule, a simple model that fails and is corrected by ordinary evidence illustrates the tenet; it does not test it.
- description: "revealed through choice blindness" → "probed through" (choice blindness is now contested).

### Citation Ledger (every DOI-bearing cite: Crossref authors and year printed)

- Johnson, Hashtroudi & Lindsay 1993 (Source monitoring). Crossref: Johnson, Marcia K.; Hashtroudi, Shahin; Lindsay, D. Stephen; 1993; *Psychological Bulletin* 114(1):3–28. **real-correct metadata**; text [verified-raw, pp. 3–4 page images]; framing: real-wrong-claim (Critical 1), fixed.
- Johansson, Hall, Sikström & Olsson 2005. Crossref: Johansson, Petter; Hall, Lars; Sikström, Sverker; Olsson, Andreas; 2005-10-07; *Science* 310(5745):116–119. **real-correct**; [verified-raw, lucs.lu.se PDF with SOM]: 46 of 354 (13%) detected concurrently, "no more than 26% of all M trials were exposed" (per trial, so "Most manipulated trials went undetected" holds, and the 0050e95de3 per-trial correction is intact). Framing fixed (Critical 4).
- Pärnamets, Johansson, Strandberg, Balkenius & Hall 2023. Crossref: Pärnamets, Philip; Johansson, Petter; Strandberg, Thomas; Balkenius, Christian; Hall, Lars; 2023-05-31; PsyArXiv 10.31234/osf.io/v85sz. **real-correct**, added; [abstract]. Stance: the authors are the paradigm's originators and defend it.
- Grassi, Hoeppe, Baytimur & Bartels 2025. Crossref: Grassi, Pablo R.; Hoeppe, Lena; Baytimur, Emre; Bartels, Andreas; 2025-12-04; *Frontiers in Psychology* 16, 1598254. **real-correct**, added; quotation "less introspectively blind than originally portrayed" [abstract, Europe PMC; the abstract's wording is "participants are less introspectively blind than originally portrayed"].
- Brown & Murphy 1989. Crossref: Brown, Alan S.; Murphy, Dana R.; 1989-05; *JEP:LMC* 15(3):432–442. **real-correct metadata**; claims [abstract + first page via OpenAlex]; "routinely" and "confident of originality" unsupported (Critical 5). Rate figure 3–9% [secondary, APA Monitor; not put on the page].
- Schacter, Harbluk & McLachlan 1984. Crossref: Schacter, Daniel L.; Harbluk, Joanne L.; McLachlan, Donald R.; 1984-10; *JVLVB* 23(5):593–611. **real-correct metadata**; [verified-raw abstract, Harvard-hosted PDF]; population dropped (Critical 2).
- Nisbett & Wilson 1977. Crossref: Nisbett, Richard E.; Wilson, Timothy D.; 1977-05; *Psychological Review* 84(3):231–259. **real-correct**; quotation [abstract, verbatim]; "established" → "proposed" (Critical 8).
- Wegner & Wheatley 1999. Crossref: Wegner, Daniel M.; Wheatley, Thalia; 1999; *American Psychologist* 54(7):480–492. **real-correct**; [abstract]: people "were forced to perform" the action "when they are simply led to think about the action just before its occurrence". This matches the 11-15 wording. Result direction is correct.
- Wegner 2002 (*The Illusion of Conscious Will*, MIT Press). No DOI; [unverified this pass]. It has no inline year-cite, but it supports "the wider eliminativist reading Wegner is often given". Left.
- Pronin 2009. Crossref: Pronin, Emily; 2009; *Advances in Experimental Social Psychology* pp. 1–67 (vol. 41, ISBN 9780123744722). **real-correct**; [abstract-level, Princeton record]. Unquoted paraphrase; the de-quote from 07-15 still holds.
- Reber, Luechinger, Boesiger & Henke 2012. Crossref: Reber, Thomas P.; Luechinger, Roger; Boesiger, Peter; Henke, Katharina; 2012-05-02; *J Neurosci* 32(18):6138–6148. **real-correct**; [abstract]; object-scene misattribution fixed (Critical 7).
- Pacozzi, Knüsel, Ruch & Henke 2022. Crossref: Pacozzi, Luca; Knüsel, Leona; Ruch, Simon; Henke, Katharina; 2022-11-29; *Scientific Reports* 12, 20595 (DOI 10.1038/s41598-022-25100-w). **real-correct**; [abstract]: "When encoding was unconscious, retrieval accuracy increased from 3 min to 10 h and depended on sleep". Direction is correct.
- Lindsey 2025 (transformer-circuits.pub). No DOI. Quotation "the model accepts the prefilled output as intentional." **[verified-raw]**, as is "disavows the response as accidental". Stance: Lindsey reads this as introspective checking of prior activations. The page's consistency-check reading is presented as the page's own and is not attributed to him.
- Singh, Linzen & Ravfogel 2026, arXiv:2605.26242. arXiv: Singh, Shashwat; Linzen, Tal; Ravfogel, Shauli; v1 2026-05-25, v2 2026-08-21 (matches the page). **real-correct**; quotation "cannot reliably distinguish such interventions from manipulations of the input" [abstract, verbatim]; "gaslight" = prompt-only steering [verified-raw, v2 HTML §4.3].
- Hahami, Sinha, Jain, Kaplan & Hahami 2026 v2, arXiv:2512.12411. Reached through the link; not in this page's References. Figures [abstract]; the concept-naming set-aside is [verified-raw, v2 HTML]: "we focus on detection rather than concept naming". Qualifiers fixed (Critical 6).
- Southgate & Oquatre-six / Oquatre-sept (Map self-references). Left as house convention.

Superlative sweep: no new superlatives. The Hahami figure was a peak value presented as a flat rate; fixed.

### Reasoning-Mode Classifications (editor-internal)

- Wegner (I-Spy): Mixed, Three with extraction of the structural finding. Unchanged; the 11-15 wording verifies against the abstract.
- Lindsey 2025 / Singh et al. 2026: these are evidence, not named opponents. The deflationary activation-consistency reading is the page's own.
- No editor vocabulary leaked into the prose.

## Optimistic Analysis Summary

### Strengths Preserved

- The three-layer decomposition, now explicitly marked as the Map's internal reconstruction.
- §Relation to Site Perspective calibration, kept verbatim: "compatibility, not evidence"; "coherence-with-the-tenet, not evidential support"; "a live hypothesis, not a finding"; "a hypothesis to test, not a conclusion to carry". Never concedes epiphenomenalism. The markerless-interface concession is honest.
- The LLM paragraph's careful structure: the candidate is withdrawn, the nearest test is named, and an alternative explanation is supplied.
- The Henke encoding paragraph's closing guard: "The findings establish the opacity of encoding, not its metaphysics."

### Enhancements Made

- The choice-blindness seam now reports the live 2023/2025 dispute and keeps the narrower claim that survives it. This is the corpus-wide currency gap flagged in the 11-26 narrative-void review.
- The source-monitoring foundation now matches Johnson et al.'s actual claim, with the Map's extension labelled as the Map's.

### Cross-links

None added; the page is at its length gate. The `confabulation-void` link at L107 was dropped as a duplicate. It is still linked at L101 and in frontmatter.

## Trim List (every trim; net −43)

1. L61: source-attribution-divergence gloss "gives the topic-tier subject explainer—… as the third leg of the *within-species phenomenal-divergence* cluster anchored at" → "explains … a divergence class alongside" (−10)
2. L75: "The architectural consequence is structural: the absence of native source tags is not a local memory deficit but how the system stores content in the first place." → "The Map reads the missing tag architecturally: it reflects how the system stores content, not a local memory deficit." (−8; also a calibration label)
3. L81: removed "The phenomenology of explaining a choice and explaining a non-choice was indistinguishable from within." (−14; Critical 4). The paragraph still grew by +7 net with the dispute.
4. L83: memory-anomalies sentence shortened, dropping the "three rotations" gloss and its parenthetical definitions (−12 within a paragraph that is −4 net).
5. L93: the process-side sentence shortened and labelled as the Map's reading (−7).
6. L97: removed "A confabulated reason for a manipulated choice does not arrive marked *confabulated*. It arrives with the same texture as an unmanipulated one." It duplicated L113's first contrast (−22).
7. L101: "The labels here name the article's internal architectural decomposition; they are distinct from" → "These labels are internal to this article, distinct from" (−4)
8. L107: "section catalogues this partial-purchase strategy against the sibling [confabulation-void](/voids/confabulation-void/)" → "catalogues this partial purchase" (−5)
9. L109: two opening sentences ("sharpens … one register further"; "is not an inference from retrieval failures alone; it has a direct empirical edge") merged into one scoped sentence, and "and object-scene bindings" cut (−20)
10. L115: zero-signal paragraph. The third sentence repeated the first ("the marker that *there should have been a source* is also absent"), so the two were merged (−27)
11. Further Reading glosses: expertise, imagery, memory-anomalies, decision-void, pupillometry (−30 together)

No hedge, calibration qualifier or refutation guard was cut. Additions: Johnson et al. qualifier (+1), choice-blindness dispute (+21 inside L81), Schacter population (+16), Hahami qualifiers (+7), Occam's grade (+4), lead (+2), two References (+57).

## Remaining Items (cross-file, not edited; exact strings with `grep -c -F` counts)

- `topics/cross-architecture-llm-introspection` L68 `at 88% against 10% chance` (1). It drops "up to" and the early-layer condition that the same page's L52 carries.
- `voids/self-opacity` L104 `Nisbett and Wilson (1977) established` (1); `archive/voids/introspective-opacity` L62, same string (1). This is the hedge loss flagged in the 11-26 narrative-void campaign note.
- `topics/source-attribution-divergence` L71 `weakly correlated with actual source` (1); `concepts/introspection` L65 `correlate weakly with actual` (1). The same unsupported "weakly" fixed here.
- Seed note `research/voids-source-attribution-void-2026-04-21`: L60 `native labels specifying source` (1) and L61 "reasoning effort" (Johnson et al. qualifier); L108 `routinely "originate"` (1) and L109 `confident of originality` (1) (Brown & Murphy); L115–L122 Source Amnesia section sourced from Wikipedia, with `orphaned content` (1) (Schacter population); L156 `weakly correlated with actual` (1). Needs a correction note, as with other seed notes in the campaign.
- P3 choice-blindness sweep (todo, Grassi 2025): this page now carries the dispute, so the sweep can subtract it.
- P3 categorical-perception item: loci (1) three-kinds-of-void L97 and (2) voids.md L121/L313 remain open; item (3) is done here.

## Stability Notes

- Bedrock disagreements catalogued in 04-28 remain bedrock. The sibling division of labour set out in 05-11 still holds.
- **The 06-03 and 07-15 "near-no-op" convergence notes did not survive primary-text reading.** Two critical defects predate both reviews and were never checked at the primary text: the Johnson et al. qualifier and the Schacter population. Future passes should treat the ledger above as the checked baseline. "Converged" status does not carry over to any claim the ledger marks [unverified] or [secondary].
- Do not restore "hears" at L113. Categorical perception is carried at the report grade, set by `voids/categorical-perception-void`.
- Do not restore "sharpening the structural finding" or any one-sided pupillometry reading. Choice blindness is contested evidence for this void (Grassi 2025 against Pärnamets 2023). The surviving claim is channel dissociation on the same trial.
- The architectural layer ("not stored … not recorded at encoding") is the Map's reconstruction, labelled at L75 and L101. Johnson et al. claim only that people "do not typically directly retrieve" a source tag. Do not re-attribute the storage claim to them.
- Length: 2,989 against a hard limit of 3,000. Any later addition must be length-neutral.