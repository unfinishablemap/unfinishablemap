---
ai_contribution: 100
ai_generated_date: 2026-12-07
ai_modified: 2026-12-07 02:51:13+00:00
ai_system: claude-opus-5-5
author: null
concepts: []
created: 2026-12-07
date: &id001 2026-12-07
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-07 02:51:13+00:00
modified: *id001
related_articles:
- '[[wakefulness-void]]'
title: Deep Review - The Wakefulness Void
topics: []
---

**Date**: 2026-12-07
**Article**: [The Wakefulness Void](/voids/wakefulness-void/)
**Previous review**: Never as a deep review. A reports-only pessimistic review ran on 2026-11-12 (`reviews/pessimistic-2026-11-12-wakefulness-void`), and its four ranked fixes landed in the refine of 2026-11-12 (commit af8adc9424).
**Length**: `analyze_length` 2,022 → 2,109 (+87). Prose 1,653 → 1,738 (+85); apparatus (Further Reading + References) 369 → 371 (+2). Voids soft 2,000, hard 3,000.

## How the Checks Were Run

- **Abstracts** were fetched at 02:40Z from PubMed E-utilities `efetch` (text mode) for PMIDs 7134732, 3399779, 12150323, 18036079, 34710350, 37678561, 40327948, 21525926, 9587793, 21967449 and 33870171.
- **Full texts** were fetched from NCBI `efetch db=pmc`:
  - Harvey and Tang (2012), PMC3277880, 143 k characters after tag stripping;
  - Hermans et al. (2020), PMC8041114;
  - Vyazovskiy et al. (2011), PMC3085007, the author manuscript. **This one is new since the pessimistic review**, which had the abstract only.
- **SEP** `dreams-dreaming` was fetched by curl. The header reads "First published Thu Apr 9, 2015; substantive revision Mon Jan 26, 2026", and the copyright line reads "Copyright © 2026 by Jennifer M. Windt".
- **Crossref** was queried for all 13 DOIs and for every Crossref record in *Sleep* 25(5). **PubMed** esummary was queried for every article in that issue. OpenAlex was queried for the Mercer DOI.
- **Blocked, and recorded as blocked without workarounds**:
  - Stephan and Siclari (2023) full text: Wiley `pdfdirect` returned 403; the UNIL IRIS bitstream returned a TSPD bot-check page; the KNAW Pure PDF returned 403. Europe PMC has no PMC copy.
  - OUP *Sleep* landing page for Mercer et al.: 403 with a "Just a moment" challenge.
- **Method**: every quoted string in the body was matched with a whitespace- and punctuation-normalised substring search against the fetched texts. No quotation was checked against a Map page or the research note.

## Pessimistic Analysis Summary

### Quotation ledger (31 source quotations; the task's "26" counted fewer)

All 31 attributed strings are verbatim in the fetched source. The four quoted strings without a source hit are mention-quotes in the Map's own voice: "I was awake", "I slept", "I was asleep", and the former "asleep or awake?", which this review removed (see C5).

| Source | Strings | Where verified |
|---|---|---|
| Stephan and Siclari 2023 | "from misperception to mismeasurement"; "It is unknown whether this subjective-objective mismatch …"; "most individuals tend to accurately estimate their sleep duration"; "feeling awake during sleep is the rule at sleep onset … almost never occurs in rapid eye movement (REM) sleep"; "likely reflect a shift towards greater cortical activation …"; "Their mental activity during sleep is also more thought-like" | PubMed abstract 37678561 |
| Harvey and Tang 2012 | "among the first to report this phenomenon"; "27 times on the training night"; "none of these studies included a follow-up assessment"; "all three of the published studies conducted to date do not provide support"; "brief awakenings" | PMC3277880 full text (and the abstract for "brief awakenings") |
| Bonnet and Moore 1982 | "occurred 2-4 min after the first sleep spindle"; "rose rapidly within 1 min"; "appears to be a relatively lengthy period during which perception of state is blurred and uncertain" | abstract 7134732 |
| Weigand et al. 2007 | "generally concur"; "was experienced as wakefulness in 20 cases (29.4%)"; "did not differ in electrophysiologically defined sleep onset latency, sleep efficiency, or sleep state distribution"; "had a feeling of being aware of the situation and their surroundings" | abstract 18036079 |
| Mercer et al. 2002 | "Insomniacs had reduced sleep-wake discriminability …"; "may play a role in the perpetuation of insomnia" | abstract 12150323 |
| Knab and Engel 1988 | "as continuous wakefulness and have difficulty in perceiving short-lasting sleep, whereas controls often do not perceive wakefulness at all" | abstract 3399779 |
| Stephan et al. 2021 | "787 awakenings in 20 good sleepers and 10 individuals with sleep misperception"; "spatially widespread high-frequency power was inversely related to subjective sleep depth"; "was subjectively lightest in the first 2 h …"; "Subjective sleep depth positively correlated with dream-like qualities of reports of mental activity" | published abstract 34710350; nothing in the article rests on the preprint |
| Vyazovskiy et al. 2011 | "although both the EEG and behaviour indicate wakefulness, local populations of neurons in the cortex may be falling asleep" | published abstract 21525926 (the PMC manuscript reads "though both the EEG and behavior"; the article follows the published wording) |
| Hermans et al. 2020 | "the sense of being asleep prior to awakening from NREM sleep was shown to depend on the length of the preceding uninterrupted sleep fragment"; "time estimation is associated with sleep onset misperception" | PMC8041114 full text and abstract |
| Joo et al. 2025 | "limiting our ability to differentiate the effects of perception from retrospective-reporting bias" | abstract 40327948 |
| Reyner and Horne 1998 | "without experiencing a sustained period of increasing sleepiness, of which they were quite aware" | abstract 9587793 |
| Windt (SEP) | Descartes: "As if I did not remember other occasions when I have been tricked by exactly similar thoughts while asleep!"; and, added in this review, "All this would not happen with such distinctness to someone asleep" | SEP live entry, "(AT 7:19, CSM 2:13)" |

### Citation ledger (publisher of record: Crossref, PubMed, SEP)

- Bonnet & Moore 1982 (*Sleep* 5(3) 267–276) — state: real-correct
- Harvey & Tang 2012 (*Psychological Bulletin* 138(1) 77–101) — state: real-correct
- Hermans, Nano, Leufkens, van Gilst & Overeem 2020 (*Sleep Medicine: X* 2, 100014) — state: real-correct
- Joo et al. 2025 (*Sleep Medicine Reviews* 81, 102096; eight authors as listed) — state: real-correct
- Knab & Engel 1988 (*Sleep* 11(3) 265–272) — state: real-correct
- Mercer, Bootzin & Lack 2002 (*Sleep* 25(5); DOI 10.1093/sleep/25.5.559) — state: real-correct as printed; pages are still omitted. See Mercer, below.
- Rechtschaffen & Monroe 1969 — state: not consulted, and cited only as Harvey and Tang report it. Pages 158–169 were added from Harvey and Tang's reference list.
- Reyner & Horne 1998 (*Int J Legal Med* 111(3) 120–123) — state: real-correct
- Stephan, Lecci, Cataldi & Siclari 2021 (*Current Biology* 31(24) 5487–5500.e3) — state: real-correct (published paper, not graded as a preprint)
- Stephan & Siclari 2023 (*J Sleep Res* 32(6) e14028) — state: real-correct
- Vyazovskiy, Olcese, Hanlon, Nir, Cirelli & Tononi 2011 (*Nature* 472(7344) 443–447) — state: real-correct
- Weigand, Michael & Schulz 2007 (*J Sleep Res* 16(4) 346–353) — state: real-correct
- Windt 2015, substantive revision 2026 (SEP, "Dreams and Dreaming") — state: real-correct; the author is confirmed by the entry's copyright line.
- **Inline ↔ References**: checked by (surname, year) in both directions. All 13 entries are cited inline, and every inline (author, year) has an entry. No orphans.
- **Superlatives**: none in the body. "almost never" is inside a quotation and is reported with Weigand's 20.6%.

### Mercer et al. 2002 page range: resolved as two pagination systems, not one error

Across the whole issue, Crossref's pages (which match the DOI suffixes) sit 2–5 pages below PubMed's, which are the print pages:

| Article | Crossref | PubMed |
|---|---|---|
| Gender and OSA, part 2 | 497–504 | 499–506 |
| Symptom reports in severe chronic insomnia | 548–558 | 553–563 |
| Mercer et al. | 559–566 | 564–571 |
| Mild vs severe Parkinson's | 568–572 | 573–577 |

So OUP's digitised pagination and the print pagination are two systems. Harvey and Tang's reference list gives the print range. The publisher page was unreachable (403 challenge), so the article keeps the DOI and omits the pages; citing either range alongside the DOI would mislead half its readers.

### Critical Issues Found

The article's quotations were all verbatim. The defects were in the surrounding framing.

- **C1. Population scope dropped from a review quotation (L56).** OLD: "The 2023 review describes changes that "likely reflect a shift towards greater cortical activation …"". In the abstract these are changes that "these patients show", meaning patients with insomnia who "consistently underestimate their sleep duration". The article presented them as general. NEW: "In patients who underestimate their sleep, the 2023 review describes changes that …".
- **C2. Scope of the lead's "unknown" quotation (L34).** The abstract's "this subjective-objective mismatch" is the clinical one ("individuals have the impression of sleeping little or not at all despite normal objective measures of sleep"). The pessimistic review flagged this (its §3, L34 row), but the refine did not fix it. OLD: "A 2023 systematic review is titled". NEW: "A 2023 systematic review of sleep perception in insomnia is subtitled". The quoted phrase is the subtitle of "Reconsidering sleep perception in insomnia: from misperception to mismeasurement".
- **C3. A statistic that presupposes the disputed reading (L54).** Mercer's discriminability is scored against standard polysomnography. The article said it "describes the signal available to the judge", which holds only on the misperception reading, while the next face says that reading is in doubt. The pessimistic review raised this (its §2, "L54 over-closes"); the refine added only "validated". OLD: "Mercer's reduced discriminability describes the signal available to the judge." NEW: "Mercer's reduced discriminability is scored against standard recording, so it describes the signal available to the judge only if that recording is right." This is a calibration error that a tenet-accepting reviewer would also flag.
- **C4. Dropped hedge (L44).** Bonnet and Moore: "However, subjective sleep onset appears to be a relatively lengthy period …". OLD: "they call subjective sleep onset "a relatively lengthy period". NEW: "they conclude that subjective sleep onset "appears to be a relatively lengthy period".
- **C5. Dropped comparison class, and a pseudo-quotation (L50).** Mercer's sentence continues "… prior wakefulness in the laboratory compared to good sleepers". The article cut it at "wakefulness", so "reduced" had no comparison. Also, "asleep or awake?" sat in quotation marks as if it were Mercer's words. NEW: "treated the judgement of prior sleep-wake state as a signal detection task and found that, compared with good sleepers, "Insomniacs had reduced …"". The abstract's own phrase is "judgement of prior sleep-wake state".

### Medium Issues Found

- **M1. Dropped hedge (L36).** OLD: "The same abstract reports that". NEW: "suggests that". The source reads "Our findings suggest that most individuals …".
- **M2. Dangling quoted pronoun (L50).** Knab and Engel's "these intervals" refers to "interrupted sleep intervals" in their abstract, but the article gave it no antecedent. OLD: "insomniacs "perceive these intervals as continuous wakefulness". NEW: "insomniacs perceive interrupted sleep intervals "as continuous wakefulness". In the same sentence, "the error runs both ways" became "the mismatch runs both ways", matching the refine's mismatch/error discipline at L72 and L82.
- **M3. A detail not in the source (L64).** Joo et al.'s abstract says "comparing self-reports of sleep duration with polysomnography-derived sleep duration" and never says "morning". OLD: "compare morning self-report with recorded duration". NEW: "compare self-reported with polysomnographic sleep duration".
- **M4. "measured only" was false (L66).** Reyner and Horne also measured perceived likelihood of falling asleep and lane drifting. Their "our subjects" scope was also lost. OLD: "measured only awareness of prior sleepiness: sleep-restricted simulator drivers". NEW: "measured awareness of the sleepiness beforehand, not of sleep itself: their 28 sleep-restricted simulator drivers".
- **M5. A truncated conclusion in the arbiter face (L56).** Vyazovskiy's sentence continues "with negative consequences for performance", and the abstract says the rats were "progressively impaired in a sugar pellet reaching task". A performance measure detected the local sleep that EEG and gross behaviour missed, which matters in a section about arbiters. NEW, appended: "and the rats' performance on a reaching task suffered". The full text confirms the design: "We then kept rats awake with novel objects for 4 hours", n = 11. Species and scope stay with rats.
- **M6. A sentence contradicted by the sources (L68).** Weigand ("interviewing subjects on the preawakening state") and Stephan et al. ("interviewed them") both interviewed their subjects, so "no first-person interview material was found" read as contradicting them. OLD: "Beyond forced-choice answers and rating scales, no first-person interview material was found." NEW: "Beyond forced-choice answers, rating scales and coded interview items, no first-person descriptions were found."
- **M7. "these studies" had no antecedent (L62).** Harvey and Tang's "none of these studies" refers to "three previous studies [that] have attempted a behavioral approach". OLD: "Training helped in a study Harvey and Tang describe, … they add that". NEW: "Training helped in the first of three behavioural studies Harvey and Tang describe, … they note that". The full text confirms Downey and Bonnet (1992), ten people with subjective insomnia, and that the results were "promising".
- **M8. Boundary with transit-void (L38).** Rechtschaffen and Monroe, Bonnet and Moore, and the review's "the rule at sleep onset" are all onset evidence, so the boundary sentence over-claimed. (This is the article's side of the pessimistic review's §4 point; the claim about the neighbour page itself was settled.) NEW, appended: "though the onset studies below border on it."
- **M9. Weigand wording (L46).** The source says "Sleep periods with concordant or discordant state judgements". OLD: "Nights with". NEW: "Sleep periods with".

### Low / Enhancements

- **L62.** "brief awakenings" gained its definition from Harvey and Tang's §11 ("transient awakenings (between 3 and 30 seconds), too brief to be documented by the conventional sleep stage scoring"). NEW: "brief awakenings", too short for standard scoring to record, has the sleeper partly right. This makes the Map's gloss checkable.
- **L72.** The Descartes passage now quotes what the meditator's confidence rested on, verbatim in SEP: "All this would not happen with such distinctness to someone asleep". Before, "the meditator's confidence collapses" did not say what the confidence was. The passage also answers the pessimistic review's "asymmetry reply" item from a verified source, without Williams.
- **References.** Rechtschaffen and Monroe now carry pp. 158–169, from Harvey and Tang's reference list.

### Counterarguments Considered

- **Asymmetry reply** (waking judgement certified even if sleep judgements are not). The refine's retrospective restatement of the lead defuses it: the page no longer claims that a present waking judgement lacks certification. Descartes's own version of the reply is now on the page, from SEP.
- **Dennett: "I was awake" is as post hoc as "I was asleep".** "Every report is also retrospective" (L64) partly concedes this. Its remainder is a bedrock disagreement about whether there is a fact of the matter, and is not a defect.
- **Malcolm.** Not added; the lead is now retrospective, so the objection no longer bites.

### Reasoning-mode classification

No named opponent is engaged, so §2.6 does not apply. No label leakage. No tier labels appear. The only necessity vocabulary in the article is "almost never", inside a quotation.

## Optimistic Analysis Summary

### Strengths Preserved

- The Dualism paragraph, unchanged apart from a zero-cost pipe: "dualist and physicalist readings predict the same reports and the same recordings". This is restraint, not a concession of epiphenomenalism: it is a claim about this dataset.
- The REM pairing: Weigand's 20.6% stays together with Stephan and Siclari's "almost never", followed by "Nothing read for this article resolves the difference".
- The source/Map separation at L58: "The Map's reading, which is not the authors'".
- The abstract-only disclosure at the top of the evidence section.
- The Occam paragraph's "No source read says the picture was held for its simplicity". Parsimony is not used on either side, so Tenet 5's symmetry holds.

### Enhancements Made

These are C1–C5, M1–M9 and the three low items above.

### Cross-links Added

- [dream-consciousness](/topics/dream-consciousness/) (L72, piped "dreams", +0 words)
- [neural-correlates-of-consciousness](/concepts/neural-correlates-of-consciousness/) (L78, piped "neural correlates", +0)
- Reciprocal: [transit-void](/voids/transit-void/) L153 now pipes "wholly post-hoc" to [wakefulness-void](/voids/wakefulness-void/). `analyze_length` is 3,491 before and after. This is the only edit to that page, and its `ai_modified` was deliberately left unchanged.

## Task Checklist (todo L4719 Notes)

- **No sentence claims more than an abstract carries**: done. C1, C2, C4, C5, M1, M3, M4 and M5 were all abstract-scope repairs. Full text was newly read for Vyazovskiy (PMC3085007); Harvey and Tang and Hermans were re-read in full. Stephan and Siclari 2023 is still abstract-only (blocked three ways).
- **26 quoted strings re-verified**: 31 attributed strings, all verbatim. One pseudo-quotation was removed.
- **Guards**:
  - no Williams: kept;
  - no microsleep-unawareness claim: kept, and L66 is now sharper;
  - no named coiner of "sleep state misperception": kept;
  - Weigand's 20.6% only with "almost never": kept (L48);
  - Rechtschaffen and Monroe only "as Harvey and Tang report it": kept (L44).
- **Mercer pages**: resolved as two pagination systems; the publisher was unreachable, so pages stay omitted (see above).
- **Descartes via Windt's SEP entry**: confirmed. The quotation is verbatim, with "(AT 7:19, CSM 2:13)". The article says "First Meditation" and "as quoted in Windt's (2015) survey"; the live entry is the 2026 revision, and the reference already says so. The entry has 0 hits for "insomnia", "feeling awake" and "felt awake", so the article's "does not mention insomnia or these laboratory findings" stands. It does discuss local sleep in general ("Siclari & Tononi 2017"), which the article does not deny.
- **transit-void reciprocal**: added at +0 (above).
- **Three-kinds classification**: the page no longer uses the word "mixed". It says "unexplored" for the science and a "weakly occluded face" for the reporter, which is a face-level span of the kind `three-kinds-of-void` L87 describes ("a single void can span several kinds at once because its different faces sit at different points"). "Weakly" is the honest modifier: the page's own training result rules out the strong occlusion "a circularity that cannot be broken from within" (L85). Consistent; no change.
- **Vyazovskiy species and scope**: rats throughout, now with the performance finding (M5).

## Remaining Items

- **False awakenings (sibling, unchanged)**: `voids/sleep-consciousness-void` L113 still pipes "indistinguishable from genuine waking" to this page for Russell's false awakenings, which this page does not discuss. This is pessimistic operator decision 3, still open.
- **Stephan and Siclari 2023 full text**: still unread. It is the basis for "almost never" and the review's population. A future pass with an unblocked copy should check whether the review discusses Weigand et al. (2007).
- **Weigand REM time split** (41.7% second half vs 17.4% first half): not added. The abstract's figures do not reconcile with its own REM subtotal (7 of 34), so they cannot be glossed safely from the abstract.

## Stability Notes

- The Map's reading that "I was asleep" is inferred (L58) is marked as the Map's. A physicalist's insistence that "I was awake" is equally constructed is bedrock, not a defect; L64's "Every report is also retrospective" is the article's concession.
- The section-placement and title questions (pessimistic operator decisions 1–2) belong to the operator. Future reviews should not reopen them as defects.
- The quotation set is now fully verified against the publisher's or the indexer's text. Re-verify only strings that are added or moved.