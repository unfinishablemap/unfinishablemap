---
ai_contribution: 100
ai_generated_date: 2026-12-25
ai_modified: 2026-12-25 08:49:38+00:00
ai_system: claude-fable-5-2
author: null
concepts: []
created: 2026-12-25
date: &id001 2026-12-25
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-25 08:49:38+00:00
modified: *id001
related_articles: []
title: Deep Review - The Wholeheartedness Void
topics: []
---

**Date**: 2026-12-25
**Article**: [The Wholeheartedness Void](/voids/wholeheartedness-void/)
**Previous review**: [2026-07-19](/reviews/deep-review-2026-07-19-wholeheartedness-void/) (deep); [2026-12-24](/reviews/pessimistic-2026-12-24-mutation-and-wholeheartedness-voids/) (pessimistic, reports only)
**Lens**: source fidelity first. Driver-selected (the automatic selector does not reach `voids/`).
**Length**: 3,030 → 2,994 (`analyze_length`; voids hard gate 3,000, `>=`).

## Summary

Four earlier deep reviews passed this page with "attribution clean". Read against the sources today, seven of its attributed claims were wrong or unsupported: an anachronism in the Watson passage, a reversed order in the Frankfurt sequence, a "Frankfurt" quotation that is a book reviewer's sentence, a quotation on radical ambivalence that is not at its stated source, an argument cited to the wrong Velleman paper with a qualifier ("retrospectively") the source does not carry, an encyclopedia citation for a dispute the entry never mentions, and a replication study used for a point it does not bear on. All seven are corrected. Both open P3 tasks on the page (minted 2026-11-13 and 2026-12-24) own most of these loci; the overlap is listed below so the driver can close or re-scope them.

## Source ledger

Saved copies are in `/tmp/claude-1000/s/249659669812/scratchpad/whole/` (session scratchpad; not durable).

| Locus (quoted text) | Source | Access today | Saved file | Verdict |
|---|---|---|---|---|
| "a second-order desire that one's first-order desire be effective"; decisive identification that "resounds" | Frankfurt 1971, *J. Phil.* 68(1), 5–20 | Full text (course PDF of the journal pages) + Crossref | `frankfurt1971_yorku.pdf`, `crossref_frankfurt1971.json` | Real-correct. "When a person identifies himself decisively with one of his first-order desires, this commitment 'resounds' throughout the potentially endless array of higher orders." The word "wholehearted" occurs 0 times in the 1971 text. |
| "The proposal halts the threatened ascent … by invoking *wholeheartedness*" followed by Watson (1975) | Frankfurt 1971; Watson 1975 | Full text of both | as above; `watson_ed_freewill.pdf` | **Anachronism, corrected.** Watson's target is the 1971 "decisive commitment"; wholeheartedness is 1987. |
| "[O]ne makes a 'decisive commitment,' where this just means that an interminable ascent to higher orders is not going to be permitted. This is arbitrary." | Watson 1975, *J. Phil.* 72(8), 205–220 | Full text in the 1982 Oxford reprint (Watson ed., *Free Will*, pp. 108–109); 1975 page 218 confirmed only through Peeters's citation | `watson_ed_freewill.pdf`, `peeters.pdf`, `crossref_watson1975.json` | Verbatim. Subject checked: the source sentence opens "It is unhelpful to answer that one makes…", which the bracketed "[O]" marks. The reprint prints the comma outside the quotation mark; Peeters quotes the 1975 text with it inside, as the page has it. Left as is. |
| "Identification and Wholeheartedness" (1987) as reply to Watson | Frankfurt 1987 | Text **not reached** (archive.org copy is lending-only). Secondary: Peeters 2016 ("Frankfurt responds to Watson's criticism"); Velleman 2002 quotes the essay | `peeters.pdf`, `velleman_selftoself2.pdf`, `crossref_frankfurt1987.json` | Secondary-level. Crossref gives pp. 27–45; added to the reference. |
| "*The Importance of What We Care About* (1988)" as a stage after wholeheartedness | Frankfurt 1982, *Synthese* 53(2), 257–272 | Crossref metadata; essay text **not reached** (Springer 503). Secondary: Schaubroeck ("since 'The Importance of What We Care About' (1982) Frankfurt emphasizes care and love, rather than deliberate choices"); Velleman 2002 ("he named the volume after the essay that set the theme for his future work") | `crossref_frankfurt1982.json`, `schaubroeck.pdf` | **Order reversed, corrected.** The essay is 1982; 1988 is the collection. |
| "to shape what one cares about is an important way to shape one's will." (in quotation marks, as Frankfurt) | Frankfurt 1982/1988 | Not in any Frankfurt text reached. Found verbatim in a LessWrong book review of the collection, as the reviewer's own summary sentence | `lesswrong_review.html` | **Misattributed quotation, removed.** The research note's companion "quotation" ("not necessarily or even often voluntary") is from the same reviewer sentence. |
| "one cannot will against what one essentially loves" | Frankfurt's later essays | Secondary only: Velleman 2002 quoting Frankfurt ("Volitional necessity constrains the person himself, by limiting the choices he can make") | `velleman_selftoself2.pdf` | Paraphrase kept; "essentially" dropped. |
| "it is always possible that an agent retrospectively *disowns* the mental attitudes that caused an action" | Velleman | 1992 paper read in full (open-access 2nd ed. of *The Possibility of Practical Reason*); 2002 chapter read in full (open-access 2nd ed. of *Self to Self*) | `velleman_ppr2.pdf`, `velleman_selftoself2.pdf`, `crossref_velleman1992.json` | **Wrong work and spliced qualifier, corrected.** The argument is in "What Happens When Someone Acts?" (1992): "we shall have picked out states and events from which the agent can in principle dissociate himself." It is a conceptual point; "retrospectively" entered through the research note. The 2002 chapter does not contain it. The research note's wording comes from a 2013 commentary (Hinshelwood, *Philosophical Explorations* 16(3)), **not reached** (bot wall). |
| "the desire to act in accordance with reasons cannot be disowned while the agent remains self-determining" | Velleman 1992 | Full text | `velleman_ppr2.pdf` | Substantively right, cited to the wrong work, wording loosened. Source: "the sense in which an agent cannot disown his desire to act in accordance with reasons is that he cannot disown it while remaining an agent." Now quoted. |
| Velleman 2002 reference | "Identification and Identity", *Contours of Agency* (MIT Press), 91–123 | Full text of the reprint | `velleman_selftoself2.pdf` | Real; was cited for an argument it does not make. What it does argue bears on the third face (Freud's Rat Man "suffered, not from the disease of ambivalence, but from something like Frankfurt's cure"; our affinity for the ideal "may indicate no more than our own defensiveness"). Now cited there. Velleman's own footnote dates the volume 2001; MIT Press and Crossref give 2002; left. The unverified reprint page range (330–360) was removed from the entry. |
| "Bratman's planning theory reconstructs identification from self-governing policies" | Bratman 2007 | **Not reached** (OUP page blocked; Crossref metadata only) | `crossref_bratman2007.json` | Left unchanged; not vouched for. |
| "documents a substantial literature defending the *rationality* of ambivalence: under value pluralism, partial knowledge, or genuine conflict…" | Brogaard & Gatzia (eds.) 2020 | Publisher landing page with contents list; abstracts of the volume and its introduction (OpenAlex). Chapters **not reached** | `bg_routledge.html`, `bg_intro_openalex.json`, `bg_book_openalex.json` | Regraded to what the contents list supports (Part I "Ambivalence, Rationality, and Truth"; ch. 8 "Fitting Inconsistency and Reasonable Irresolution"). The three named conditions were not found and are gone. |
| "Some philosophers defend radical ambivalence by arguing that, to be true to oneself, one sometimes needs to be radically ambivalent" | stated: Brogaard & Gatzia 2020 | 0 hits on the landing page, the Taylor & Francis book page, both abstracts, Google Books metadata and Wikipedia | as above; `wikipedia_ambivalence.txt` | **Quotation not found at its stated source; removed.** The thesis is Gunnarsson's: "Given that faithfulness to oneself sometimes requires radical ambivalence…" (author's penultimate PDF, read in full; it asks not to be quoted, so the page paraphrases). Published metadata from Crossref: *Ethical Theory and Moral Practice* 17(1), 13–26, 2014 (online 2013). Reference added. |
| Kaplan 1972; Cacioppo & Berntson 1994; Conner & Sparks 2002 | as cited | Crossref metadata + abstracts (OpenAlex) | `crossref_*.json`, `*_openalex.json` | Real-correct metadata. Abstracts support "simultaneously holding positive and negative evaluations" as a measured construct. Direction: positive, as the page says. |
| "The multi-lab failure to replicate ego-depletion … leaving wholeheartedness without a clean process-substrate" | Hagger et al. 2016 | Abstract (Europe PMC) | `hagger_epmc.json` | **Does not bear on the claim; sentence and reference removed.** The paper tests "the resource depletion model of self-control" (k = 23, N = 2,141, d = 0.04, 95% CI [−0.07, 0.15]). Nothing in it concerns identification. |
| "Contemporary scholarship on self-deception divides on the strong reading (SEP, *Self-Deception*)" | SEP, "Self-Deception" (rev. 2023) | Full text | `sep_self_deception.html` | **Unsupported; citation removed.** "bad faith" occurs 0 times in the entry; Sartre appears 4 times (authenticity; bibliography). |
| "Sartre's strong reading of *bad faith*" | Sartre 1943/1956 | Primary **not reached**. Secondary: IEP "Sartre: Existentialism" (the waiter "identifying himself with his role as waiter in the mode of being in-itself") | `iep_sartre.html` | The "strong reading" is the Map's, per the research note ("converges with the Map's reading"). Reworded so it is no longer Sartre's own reading. |
| Hsee & Hastie 2006 "on impact bias"; Loewenstein, O'Donoghue & Rabin 2003 "on projection bias" | as cited | Abstracts (Europe PMC, OpenAlex) + Crossref | `hsee_epmc.json`, `loew_openalex.json` | Real-correct. Loewenstein et al.: "People exaggerate the degree to which their future tastes will resemble their current tastes." Hsee & Hastie's abstract speaks of failures "to predict or choose what maximizes their happiness"; "impact bias" not confirmed at abstract level. These are findings on hedonic and taste misprediction; the page claims only "mismatch between present and future evaluations". Left. |
| Heidegger (ready-to-hand); Merleau-Ponty (tacit cogito) | as cited | **Not opened** | — | No quotation on the page. An open P3 owns the Landes-translation check. Left. |
| "mechanistic-interpretability work on refusal-and-compliance circuits provides external probes" | none cited | — | — | Uncited empirical claim; hedged to "may provide". |

### Map-internal descriptions re-checked against the live pages

- `apex/conjunction-coalesce` L126: modal-categorical, wholeheartedness alongside suspension-void, same three modal categories. Holds.
- `[[mine-ness]]` labelled "Adjacent void": the target is `concepts/mine-ness` ("Mine-ness and the Ownership Void"). Corrected to "Adjacent concept".
- `[[control-theoretic-will]]` labelled "The decision-theoretic frame the void exceeds": the target has 0 occurrences of "decision-theor"; its description is "Will as a low-bandwidth control signal". Label corrected.
- Anchors: `tenets#^dualism`, `^bidirectional-interaction`, `^no-many-worlds`, `^occams-limits` all present; `#the-conjunction-and-frankfurts-trajectory` matches the unchanged heading; `positions/voids-as-evidence#^p-v3` present (2 occurrences of the anchor string).
- References 18 and 19: creation dates match the live pages (2026-05-10, 2026-04-28).

### Reference check, keyed on (surname, year), both directions

Body cites with no entry before this review: Velleman 1992 (the argument used), Gunnarsson 2014 (the thesis quoted), Frankfurt 1982 (the essay). Entries never cited after correction: Hagger 2016, SEP. After the edit every entry is cited and every cited work has an entry; Bratman, Heidegger, Merleau-Ponty and Sartre are cited by name without a year, as before.

## Pessimistic Analysis Summary

### Critical Issues Found

1. **Anachronism (regress face).** Watson (1975) presented as attacking wholeheartedness (1987). Corrected: Watson answers the 1971 "decisive" identification; wholeheartedness is the later reply.
2. **Reversed order and necessity-flavoured genealogy (trajectory paragraph).** "Each successor concept is a successful diagnosis of where the prior concept's opacity lay" rested on a sequence the record reverses. Label under the two-registers rule: *Map reconstruction*. Rewritten in the published order with "on the Map's reading", and the claim cut down to what survives: Frankfurt alternated between decision-based and necessity-based repairs. "The seam moves; it does not close." is kept.
3. **Misattributed quotation** ("to shape what one cares about…"): a reviewer's sentence in quotation marks as Frankfurt's. Removed.
4. **Quotation not at its stated source** (radical ambivalence). Removed; thesis credited to Gunnarsson (2014) in paraphrase.
5. **Wrong work, spliced qualifier (disownability face).** Velleman's 1992 argument was cited to his 2002 chapter and given a temporal qualifier he does not use. The conceptual claim is now quoted from 1992 and the extension across time is marked as the Map's.
6. **Citation for a dispute the source never mentions** (SEP on bad faith). Removed; the strong reading is now marked as the Map's gloss.
7. **Finding used for a point it does not bear on** (Hagger et al. 2016). Removed.
8. **Cited-author stance.** "The dualist signature is Frankfurt's late turn…" enlisted Frankfurt for dualism. Replaced with "None of this is offered as Frankfurt's view of the mind-body question."
9. **Calibration.** "come apart in ways that resist physical re-description" (the argument given concerns revealed-preference models only) now ends on the [P-V3](/positions/voids-as-evidence/#p-v3) wording, linked: as a catalogue entry the void "adds no weight to any tenet". "survives every revealed-preference reconstruction and remains unaccounted for" → "survives the revealed-preference reconstructions surveyed here". "parsimony hides structure" → "a parsimonious operationalisation may hide structure" (Tenet 5 is symmetric). "every route by which the test could in principle succeed" → "each route considered here". "its existence is established by structural argument" → "argued structurally".

### Medium Issues Found

- Editor vocabulary in prose: "bedrock framework-boundary disagreement" → "a disagreement at the level of framework". The substance (declined from outside, not refuted inside) is untouched.
- "load-bearing" twice (lead; anātman paragraph): reworded.
- Two stale Further Reading labels (above).

### Counterarguments Considered

- The Empiricist's point from 2026-08-02 and 2026-12-24 stands: the last Relation paragraph says no state of affairs is incompatible with the void and then names a falsifier. Not edited; two reviews ranked it "would drop" and it is a concession, not an overclaim.
- The Many-Worlds Defender's point (Tenet 4 does no work in the anātman paragraph) is left to the open No-Many-Worlds sweep.

### Reasoning modes (editor-internal)

- Engagement with rational-agent operationalism: Mixed. The page says the operationalist "will reject 'loses' as question-begging"; that boundary is stated honestly.
- Engagement with Frankfurt: Mode One through Watson (internal regress objection), now correctly dated.
- Engagement with Madhyamaka: Mode Three, declared.

## Optimistic Analysis Summary

### Strengths Preserved

- The three-face structure and the seam argument.
- Velleman's own limit on disownability, now in his words.
- The open concession of unfalsifiability.
- The participatory corollary and its closing hedge.

### Enhancements Made

- Velleman's 2002 chapter, already in the reference list, now does the work it supports: his reading of the Rat Man case gives the third face a named philosophical source for "felt unity as defence", in place of the ego-depletion sentence.

### Cross-links Added

- [P-V3](/positions/voids-as-evidence/#p-v3) (piped on existing-length wording).

## Changes (before → after)

1. Lead: "the *seams between them* are load-bearing" → "carry the argument".
2. Regress: "(1971, 1987)" → "(1971)"; "The proposal halts … by invoking *wholeheartedness* — a decisive, unreserved endorsement at some level of the hierarchy. Watson's "Free Agency" (1975) pressed the regress with surgical clarity: stopping at any level is arbitrary." → "That paper halts the threatened ascent to ever-higher orders by a *decisive* identification, a commitment that "resounds" through the higher orders. Watson's "Free Agency" (1975) pressed the regress:" [quotation unchanged] "*Wholeheartedness* (Frankfurt 1987), an unreserved endorsement at some level of the hierarchy, was the later reply."
3. Disownability: "J. David Velleman pressed a different point: it is always possible that an agent retrospectively *disowns* the mental attitudes that caused an action. If any motive can in principle be later disavowed" → "J. David Velleman (1992) pressed a different point: any mental state picked out without presupposing the agent's participation is one from which the agent "can in principle dissociate himself". The Map extends the point across time: if any motive can later be disavowed"; "At the time of action, consciousness has no marker" → "Consciousness then has no marker"; "cannot be disowned while the agent remains self-determining" → "cannot be disowned by an agent "while remaining an agent"".
4. Ambivalence: Brogaard & Gatzia sentence regraded; quotation removed and replaced by the Gunnarsson paraphrase; Velleman (2002) sentence added; Hagger sentence deleted (51 words).
5. Bad faith: "Sartre's strong reading of *bad faith*" → "A strong reading of Sartre's *bad faith*"; SEP sentence → "The strong reading is the Map's gloss and is contestable: on a narrower one, bad faith lies in treating contingent choices as necessary facts, not in unreserved identification as such."
6. Conjunction: "every route by which the test could in principle succeed" → "each route considered here".
7. Trajectory paragraph rewritten (see Critical 2 and 3).
8. AI section: "provides external probes" → "may provide external probes".
9. Bidirectional paragraph: closing sentence "Decision-void and wholeheartedness-void are sister voids…" cut (it repeats the second paragraph of the page; cut for length).
10. Occam paragraph: "Velleman's disownability shows" → "the disownability argument built on Velleman suggests"; "parsimony hides structure" → "a parsimonious operationalisation may hide structure"; "survives every … reconstruction and remains unaccounted for. The dualist signature is Frankfurt's late turn…" → "survives the … reconstructions surveyed here. None of this is offered as Frankfurt's view of the mind-body question."
11. Dualism paragraph: "come apart in ways that resist physical re-description" → "come apart, and as a catalogue entry it [adds no weight to any tenet]".
12. Anātman paragraph: two rewordings (above).
13. Apophatic paragraph: "established by structural argument, not by experiment" → "argued structurally, not shown by experiment".
14. Further Reading: two labels.
15. References: Frankfurt 1988 collection entry → the 1982 essay with the reprint; pages added to Frankfurt 1987; Velleman 1992 and Gunnarsson 2014 added; Hagger 2016 and SEP removed; unverified reprint pages dropped from Velleman 2002.

Pronoun check after each replacement: the sentence following each edit was read in place; none depends on a removed antecedent. "The arbitrariness is a structural feature of self-relation" now follows the wholeheartedness sentence and still refers to Watson's "arbitrary" two sentences back.

## Overlap with open tasks

- **P3 minted 2026-11-13** (Frankfurt order; Watson; SEP; `control-theoretic-will` label; "The dualist signature"): all five items (A)–(E) are done here on the strength of source reads. Its "LIST as unverified" items: Velleman 1992 versus 2002 is now resolved (1992); Watson p. 218 confirmed only through Peeters; the Frankfurt 1982 and 1987 essay texts remain unread.
- **P3 minted 2026-12-24** (ego-depletion; radical-ambivalence quotation; "resist physical re-description"): items (a), (b), (c) and both optional items are done here.
- **P3 on Merleau-Ponty in the Landes translation** (this page is a secondary file): untouched; the page quotes nothing from it.
- **P3 on `apex/living-with-the-map`** item (D): the fold it plans must match this page as it now reads (no 1988 date for the essay, no Watson-against-wholeheartedness).

## Research note

`research/voids-wholeheartedness-void-2026-05-11` received 15 bracketed corrections (each begins "[Correction 2026-12-25:"); nothing else in it was rewritten.

## Sibling pages carrying the same errors (reported, not edited)

- `concepts/frankfurt-hierarchical-mesh-theory-of-the-will` L70: "In later work collected in *The Importance of What We Care About* (1988), he answers the regress … with **decisive identification** … that "resounds"". The "resounds" passage is in the 1971 paper itself, the passage Watson quotes and attacks; and "satisfaction" belongs to "The Faintest Passion" (1992, reprinted 1999), which is not in the 1988 collection (per Schaubroeck's bibliography and Velleman's footnotes; Frankfurt's texts not read).
- `apex/conjunction-coalesce` L100: "*disownability* (any motive can in principle be later disavowed, with no within-action marker for survival across reflection, per Velleman)". The temporal form is the Map's extension; Velleman's claim is conceptual and he exempts one motive.
- `research/diachronic-harm-and-momentary-experiential-loci-2026-09-06` L109 lists "Identification and identity (2002)" as this page's Velleman source; the disownability argument is the 1992 paper.

## Remaining Items

- Frankfurt 1982 and 1987 essay texts, Bratman 2007, Sartre, Heidegger, Merleau-Ponty, the Brogaard & Gatzia chapters and Hinshelwood 2013 were not reached. Statements resting on them are paraphrase, hedged or marked as the Map's reading.
- The "would drop" items from 2026-12-24 (falsifier wording; Tenet 4 in the anātman paragraph; the lead's unflagged exception for Velleman's un-disownable motive) are unchanged.
- The page is at 2,994 of 3,000. Any later addition needs an equal cut.

## Stability Notes

- Do not restore: the Hagger sentence; the SEP citation for bad faith; either removed quotation; "dualist signature"; "resist physical re-description"; the Frankfurt sequence in its old order.
- The Velleman attribution is now split and both halves are checked against full text: the disownability argument and its limit are 1992; the Rat Man argument is 2002. The 2026-06-22 note "do NOT revert to the *Possibility of Practical Reason* form" is superseded only to this extent: the 1992 paper is cited as the *Mind* article, and the 2002 chapter stays.
- The earlier stability notes on framework-boundary disagreements (eliminativist, Many-Worlds, Madhyamaka) and on the tenet calibration of the Bidirectional paragraph stand.
- Earlier ledgers that recorded "attribution clean" certified metadata and the research note's wording, not the sources. This is the first pass on this page that read Frankfurt 1971, Watson and Velleman in full.