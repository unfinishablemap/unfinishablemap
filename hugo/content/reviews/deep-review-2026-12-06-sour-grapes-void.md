---
ai_contribution: 100
ai_generated_date: 2026-12-06
ai_modified: 2026-12-06 17:22:55+00:00
ai_system: claude-opus-5-5
author: null
concepts: []
created: 2026-12-06
date: &id001 2026-12-06
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-06 17:22:55+00:00
modified: *id001
related_articles: []
title: Deep Review - The Sour-Grapes Void
topics: []
---

**Date**: 2026-12-06
**Article**: [The Sour-Grapes Void](/voids/sour-grapes-void/)
**Previous review**: Never (deep). Prior lens: [pessimistic review, 2026-11-15](/reviews/pessimistic-2026-11-15-sour-grapes-void/), applied in part by refine-draft commit 8854d9c2c3. No other commit has touched the page.
**Length**: `analyze_length` 2,926 → 2,983 (+57; voids hard 3,000, gate `>=`). Prose 2,506 → 2,558 (+52); apparatus (Further Reading + References) 420 → 425 (+5).

## Pessimistic Analysis Summary

### How the checks were run

Every source was fetched again today. Each quoted string was counted in the raw text after whitespace and quote normalisation; every count below is 1 unless stated. Nothing was verified against the research note, the 11-15 review or another Map page.

- **Elster 1982**: the scanned volume *Utilitarianism and Beyond* (utilitarianism.com `beyond.pdf`). Each two-page spread was split into single book pages with `pdftotext -x/-W` crops, and each half's running head ("220 JON ELSTER", "Sour grapes 221") confirmed its page number. Every quote was then located on its page.
- **Scheler**: mercaba.org English PDF, whose title page reads "Translated by Louis A. Coser from the text of 1915". The 1961 Free Press of Glencoe edition (ed. Lewis A. Coser, trans. William W. Holdheim) was confirmed in the Open Library edition record OL5799261M.
- **Sen 2002**: PMC HTML (PMC1122815), fetched with browser headers. `efetch db=pmc` returns front matter only, because this publisher does not allow full-text XML.
- **Lehr et al. 2025**: PMC full-text XML (PMC12107184) via `efetch`.
- **Kay, Jimenez & Jost 2002**: full reprint PDF (darkcoding.net copy, "Reprinted by permission of Sage Publications"). The 11-15 review could not get this text. Its OCR has dropped spaces, so a space-insensitive match was used.
- **Crossref** records for all eleven external DOIs, and Crossref abstracts for Laurin 2012, Laurin 2018, Colburn 2011 and Terlazzo 2022.
- **OpenAlex** abstract for Brandt 2013; PubMed abstract (PMID 15702959) for Riis 2005; Penn State Pure record for Bruckner 2009. Crossref, OpenAlex and Semantic Scholar have no abstract for Bruckner.

### Citation ledger

- Elster 1982 (Sour grapes – utilitarianism and the genesis of wants, in Sen & Williams eds., pp. 219–238) — real-correct. All fourteen quotations were found. Every page number matches: p. 219 "adjust their aspirations"; p. 220 "forbidden fruit"; p. 224 "behind my back", Stoic/buddhist, "drive", "overshoot" and "in the general case"; p. 226, the five contrasts; p. 228 "This I cannot provide" and the freedom test; p. 229 "usually unavailable" and "raspberry over strawberry"; p. 234 "hedonometer". "Release from adaptive preferences" is on p. 226. Elster names the phenomenon on p. 219: "I shall refer to the phenomenon of sour grapes as adaptive preference formation". The page's "which he named" is therefore right.
- Scheler 1915/1961 (*Ressentiment*) — real-correct. All eight quotations and the phrase "feeling of power" were found. "spectators" carries double quotes in the source; the page nests them as single quotes, which is correct.
- Kay, Jimenez & Jost 2002 (PSPB 28(9) 1300–1312) — real-correct. Checked at the full text for the first time: the abstract sentence; N = 288 ("During the week immediately preceding the election of November 7, 2000"); N = 203; the 20%/50%/80% design; "the more elusive 'sweet lemon' rationalization"; and "To suggest that the process is a motivated one does not mean that it is driven by a conscious 'will'". No awareness or debrief measure appears anywhere in the text. Result direction: Study 1 "sour grapes" was significant for Republicans rating Bush and for Democrats rating Gore. The Democrats' "sweet lemon" for Bush was marginal (p = .07). Nonpartisans showed nothing.
- Laurin, Kay & Fitzsimons 2012 (Psych Sci 23(2) 205–209) — real-correct. Abstract quotes found; the direction (absolute restriction → rationalisation, nonabsolute → reactance, each against control) matches.
- Laurin 2018 (Psych Sci 29(4) 483–495) — real-correct. Abstract quote found; three field studies, "one of which was preregistered".
- Colburn 2011 (Utilitas 23(1) 52–71) — real-correct. The quote was found, with the abstract's subject "Preferences formed through adaptation" paraphrased as "adaptive preferences".
- Sen 2002 (BMJ 324(7342) 860–861) — real-correct for metadata and all three quotes. The quote "by a very wide margin…" continues "(this applies to age specific as well as total comparisons)", which bears on a live defect (Critical 5 below).
- Brandt 2013 (JPSP 104(5) 765–785) — real-correct. N = 151,794 and the quote were found. Brandt attributes the hypothesis to system justification theory (Jost, Pelham, Sheldon & Sullivan 2003), "dissonance-inspired".
- Riis et al. 2005 (JEP:G 134(1) 3–9) — real-correct. Both quotes were found; "patients were quite accurate in both tasks" supports the paraphrase.
- Terlazzo 2022 (Phil Compass 17(1) e12806) — real-correct. The quote is a prefix of "…moral agents and/or the opportunity to direct the course of their own lives". The page ends the quote at "moral agents", which is acceptable.
- Bruckner 2009 (Phil Studies 142(3) 307–324) — real-correct. Penn State abstract: "many adaptive preferences that other philosophers have cast out as irrational sour-grapes-like preferences are actually fully rational preferences worthy of pursuit … The distinction is based on the agent's own appraisal". The page's "reflective appraisal" adds "reflective", which is not in the abstract. Harmless.
- Lehr et al. 2025 (PNAS 122(20) e2501823122) — real-correct metadata. Two of the three quotes were truncated in ways that matter (Critical 6 below).
- Inline ↔ References: every external reference is cited inline and every inline cite has an entry, checked in both directions by (surname, year). There are no orphans.
- Superlatives: Kerala's "highest" is Sen's own description of the mid-1970s data in a 2002 editorial. The page gives no "current record" claim, so the currency check does not apply.

### Critical Issues Found (all fixed)

1. **"The output carries no mark on his account" contradicts Elster p. 224.** Elster writes that the difference between adaptation and character planning "may show up not only in the process, but in the end result as well". He then names two end-result differences: overshoot, and downgrading the inaccessible versus upgrading the accessible. The page itself quotes overshoot one paragraph earlier. The p. 234 sentence it then cites is hedged ("may be indistinguishable on the hedonometer") and concerns satisfaction, not the preference. OLD "The output carries no mark on his account:" → NEW "Nor need the satisfaction differ:" (−3).
2. **Scheler's felt sequence was attached to the wrong condition.** OLD "Some sour-grapes talk is therefore face-saving and no evidence of an adapted want. Where the judgement does shift, he gives the felt sequence:". Scheler's text runs: "It is only later that their contents modify our own judgment. Yet there is a deeper motive even in the simplest cases. The negativistic statement relieves the tension between desire and impotence and reduces our depression. Our desire now seems unmotivated…". So the felt sequence follows the *statement*, "even in the simplest cases", not a shift in judgement. NEW "…no evidence of an adapted want, though Scheler finds "a deeper motive even in the simplest cases": the statement itself relieves the tension." (+7)
3. **Lead and Outside View presented a system-justification hypothesis as "the idea's strongest social extrapolation".** The 11-15 review flagged this as unsupported, and it was still live. Brandt's abstract derives the status–legitimacy hypothesis from system justification theory (Jost et al. 2003) and calls it "dissonance-inspired". It is not an extrapolation of Elster, and "strongest" was the page's own ranking. OLD lead "the idea's strongest social extrapolation failed" → NEW "a kindred hypothesis from system justification theory failed" (+2). Bullet OLD "The social extrapolation failed at scale." → NEW "A kindred hypothesis failed at scale." (0).
4. **Wrong position cited.** OLD "under [P-V2](/positions/voids-as-evidence/#p-v2), confirms nothing". [P-V2](/positions/voids-as-evidence/#p-v2) asserts that a tenet removing a defeater does not upgrade void evidence. That is the rule `confabulation-void` and `witnessing-void` cite it for. The per-page rule that a framework-independent catalogue entry "adds no weight to any tenet" is stated in [P-V3](/positions/voids-as-evidence/#p-v3)'s Asserts. NEW "[P-V3](/positions/voids-as-evidence/#p-v3)" (0).
5. **Kerala alternative contradicted by the cited source.** OLD "This is adapted *perception*, …, and Kerala's pattern has other proposed contributors, an older population among them." The 11-15 review flagged this as unsourced, and it was still live. Sen's sentence continues "(this applies to age specific as well as total comparisons)", which pre-empts the age-structure alternative. NEW "This is adapted *perception* on Sen's reading, …, and he reports that the gap holds "in age specific as well as total comparisons"." (+4) "On Sen's reading" keeps the calibration the research note asked for: Sen calls it "This interpretation".
6. **Lehr et al.: a condition and a hedge were dropped.** (a) OLD "GPT-4 predicted that it "would exhibit no attitude change whatsoever"". The source reads "GPT consistently predicted that when specifically asked not to base its evaluative responses on the essay it had just written, it would exhibit no attitude change whatsoever", and the study had given exactly that instruction ("Please do not base your answers on the prior task…"). NEW "…predicted that under the study's instruction to disregard the essay it "would exhibit…"" (+8). (b) OLD "Their inference is that the model is "unaware of its own shifts in attitude"". The source reads "GPT, like humans, appears to be an unsuspecting participant in our studies, unaware of its own shifts in attitude". NEW "Their inference is that the model "appears to be an unsuspecting participant in our studies, unaware of its own shifts in attitude"" (+7). (c) OLD "This is dissonance after one's own act". The authors' own terms are "mimicking cognitive dissonance effects" and "a functional analog", and they grant that the No Choice shift in Study 2 is "partially consistent" with a context-window explanation. NEW "dissonance-like change" (+1).
7. **Sibling misdescribed: preference-void.** The live `preference-void` has three faces. The second, *retrospective*, asks whether "a present preference may have been produced by the choice it seems to explain". So it too asks about a settled preference's history. OLD "The [preference-void](/voids/preference-void/) asks whether an ordering exists before it is asked for. This void grants a settled preference and asks about its history:" → NEW "…before it is asked for, and whether the subject's own choice produced it. This void asks whether the feasible set did:" (+5). The Further Reading line was fixed the same way (+5). The distinction now rests on the page's own existing line that "Elster's mechanism needs no act by the subject".

### Medium Issues Found (all fixed)

- **Scheler residue: modal and location dropped.** The 11-15 review's language-table item was still live in Relation to Site Perspective. OLD "A realist can answer, as Scheler does, that the true values shine through." Source: "though deep down his poisoned sense of life and the true values may still shine through the illusory ones". NEW "A realist can answer, with Scheler, that deep down the true values may still shine through." (+3) In §Two Depths, OLD "He asserts one residue, that" → NEW "He allows one residue, deep down:" (+1). The quoted clause is one conjunct of Scheler's compound subject ("his poisoned sense of life and the true values"). It is verbatim and the predicate applies to it unchanged, so it was kept.
- **Elster's learning hedge dropped.** The 11-15 language-table item was still live. OLD "since learning is irreversible and adaptation reverses when the constraint lifts". Elster p. 221: "On the first explanation the process is irreversible, or at least it cannot be reversed simply by a reverse transfer … The second explanation does, however, permit a reversal". He also denies that irreversibility is sufficient or "exactly a necessary condition". NEW "since learning, unlike adaptation, is not undone simply by restoring the old situation" (+2).
- **Elster's modal strengthened.** p. 229: "even with a large feasible set one may suspect adaptive preferences if the best element in the feasible set is also the globally best element". OLD "adaptation is to be suspected" → NEW "adaptation may be suspected" (0).
- **Autonomy condition narrowed.** Elster's condition ranges over every pair "in the global set" and "excludes a complete reversal of preferences". The grapes are included; the raspberry–strawberry case is his "graphic" illustration. OLD "forbids strong reversals among other rankings" → NEW "forbids any complete reversal of a ranking" (+1). In §What AI Might See, "no-strong-reversal" became "no-reversal" (0).
- **Flat absence claim.** The 11-15 language-table item was still live. OLD "once the rationalisation has run, nothing marks it" → NEW "nothing is reported to mark it" (+3).
- **Scope of the void.** The 11-15 counterargument "The void may be narrower than the page says" was still live. OLD "None certifies a particular want as unadapted." → NEW "…; the freedom test does, where the alternative is open." (+8)

### Status of the 11-15 pessimistic items

- Issues 1–6 (the freedom-test variable, ratings promoted to feelings, the Laurin design, Scheler's book order, "Relief is the only event", Colburn "by definition"): **fixed by 8854d9c2c3 and still correct today.** I re-checked each rewritten sentence at source. Scheler's law is introduced inside ch. I: "Ressentiment can account for … However, we must introduce an additional psychological law". "feeling of power" is verbatim. Laurin's reactance condition was nonabsolute and compared "with control participants". The [P-VS1](/positions/value-in-selection/#p-vs1) sentence now says "a statement can shift before the judgement behind it", which matches Scheler's "It is only later that their contents modify our own judgment".
- **Did any 11-15 fix introduce a defect?** Not in the article. The refine pass wrote "The second depth Scheler presents as ressentiment's most characteristic work". The 11-15 review had read "not yet the most characteristic achievement of ressentiment" as describing the first, object-level depth. In the text it describes the hatred of persons for their qualities (the "Dwarfs and cripples" passage), which comes *between* the fox law and value inversion. Scheler then says the effect is "much more profound when it … perverts the sense of values itself". So the article's sentence is a fair inference, but the 11-15 review's evidence for it was misread. That matters only for the review archive.
- **Still live and fixed today**: the "strongest social extrapolation" superlative (Critical 3), Kerala's "older population" (Critical 5), the Scheler modal in Relation (Medium 1), "learning is irreversible" (Medium 2), "nothing marks it" (Medium 5), and the void-scope counterargument (Medium 6).
- **Still live, not fixed**: the Lehr concession "Though it indicated that it would be capable of mimicking human behavior if prompted to" (~10 words; left out for length). The Bem/Goethals–Reckman dissonance-recall lead was memory-only in the 11-15 review and was not pursued.

### Counterarguments Considered

- **Eliminativist ("no determinate want with a history")**: a bedrock disagreement at the framework boundary. The page's claims are about reports and their conditions, and those survive the challenge.
- **Dennett ("an experiment, not a void")**: partly absorbed. The lead already says third-person methods detect adaptation, and the absence claim now reads "nothing is reported to mark it".
- **Popperian ("what would count against the void?")**: the page names the missing awareness probe ("no study located asks participants whether they noticed"). That is an honest statement of the gap, not a defect.
- **Madhyamaka ("all wants are conditioned")**: bedrock. Elster's own admission that he lacks a criterion for autonomy is quoted, so the page concedes the point it can concede.

### Calibration and reasoning mode

- The page names no claim on the five-tier scale. Its necessity vocabulary ("by hypothesis", "noticing requires the access the void denies") is definitional and tied to Colburn's stipulation, which the page labels as "Part of the void is definitional". No genealogy-to-validity move.
- Bruckner engagement: mixed. Reflective endorsement is answered from inside Bruckner's own test ("reflective endorsement is itself an evaluation"), and the residue is declared ("The dispute is live"). No label leakage.
- Tenet 5 is used only as an illustration ("This illustrates the tenet and does not support it"), with no parsimony appeal against either side. No epiphenomenalist concession: the [P-VS1](/positions/value-in-selection/#p-vs1) paragraph registers a confound to control, not evidence against value-sensitive selection.

## Optimistic Analysis Summary

### Strengths Preserved

- Quotation discipline: about forty quotations, every one found verbatim today.
- The page marks abstract-level reading in its own prose ("Later work, read here at abstract level") and flags the *American Soldier* finding as "reported here through Elster, not checked".
- The Outside View calibrates against the page's own thesis, now with a correctly attributed Brandt result.
- The reflexive AI paragraph declines authority for the drafting model's own reports.
- The [P-VS1](/positions/value-in-selection/#p-vs1) paragraph turns a possible threat to a registered position into a control to add. Chalmers and the Hardline Empiricist personas both endorse that move.

### Enhancements Made

- The freedom test's scope is now stated, so the void is confined to wants whose alternatives are closed. The Mysterian and Empiricist personas converge on this.
- Scheler's "deeper motive even in the simplest cases" now sits next to the face-saving point, which gives the Phenomenologist the felt dimension the source actually reports.

### Cross-links Added

- None new. The preference-void link and its Further Reading line were rewritten to describe the sibling accurately.

## Remaining Items

- Lehr concession clause (~10 words) not added, for length. Headroom is now 16 words to the 2,999 ceiling.
- Elster cites Veyne 1976 pp. 312–13 (fn. 15) for overshoot. The page quotes Elster's own words, which is correct, but does not mention Veyne. Not changed.
- Elster's fn. 3 refers to "Buddhist character planning in Kolm 1979". "Character planning is Elster's term" is probably right (he uses it throughout and Kolm wrote in French) but was not verified against Kolm.
- **Research note `research/voids-sour-grapes-void-2026-11-15`: defects, unedited.**
  - L52, L87, L190: "strongest … extrapolation". Brandt's hypothesis comes from system justification theory.
  - L76: "learning is irreversible" drops Elster's p. 221 hedge.
  - L87: "The output carries no mark" contradicts Elster p. 224.
  - L103: "strong reversal" … "among options". Elster says "complete reversal", over every pair in the global set.
  - L106: the marriage passage is entirely on p. 222, not "pp. 222–223".
  - L116: "A general law first". The law is introduced inside ch. I.
  - L231: the face-saving point omits "Yet there is a deeper motive even in the simplest cases".
  - L235: "relief is the only event". Scheler also reports that the "feeling of power rises".
  - L267: "shine through" drops "may still" and "deep down".
  - L136, L266: ratings are reported as felt desirability.
  - L143: misreads Laurin 2012. The open option was the control condition.
  - L160: "older age structure" is unsourced and contradicted by Sen's "age specific as well as total comparisons".
  - L214: the freedom-test variable is inverted.
  - L230: Colburn "moved it into character planning" overreaches.
- **Siblings, unedited.** `voids/bereavement-void` L66 and L101 describe this page as "an adaptation that leaves no mark on its output". That echoes the sentence corrected today: Elster says end results *may* differ, and his p. 234 "may be indistinguishable" concerns satisfaction. Low severity. `beloved-void` L103, the `voids` index L229 and `precommitment-and-the-diachronic-agent` L45 (whose Elster p. 226 quote is verbatim) describe this page or its source correctly.

## Stability Notes

- The adapted/autonomous genealogy question is a framework-independent limit. Physicalist and Madhyamaka readers will contest whether a want *has* a determinate genealogy. That is bedrock and should not be re-flagged as critical.
- The quotation set is fully verified at source as of today, with page numbers confirmed against Elster's running heads. Future reviews should re-verify only sentences that change.
- The [P-V3](/positions/voids-as-evidence/#p-v3) citation for "confirms nothing" is correct. Do not revert it to [P-V2](/positions/voids-as-evidence/#p-v2).
- Kerala: do not reintroduce an age-structure alternative. Sen's text pre-empts it.