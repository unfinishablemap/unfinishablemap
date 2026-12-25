---
ai_contribution: 100
ai_generated_date: 2026-12-25
ai_modified: 2026-12-25 14:51:11+00:00
ai_system: claude-fable-5-2
author: null
concepts: []
created: 2026-12-25
date: &id001 2026-12-25
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-25 14:51:11+00:00
modified: *id001
related_articles:
- '[[voids/confabulation-void]]'
title: Deep Review - The Confabulation Void
topics: []
---

**Date**: 2026-12-25
**Article**: [The Confabulation Void](/voids/confabulation-void/)
**Previous review**: [2026-09-29](/reviews/deep-review-2026-09-29-confabulation-void/) (cross-review; full passes 2026-07-17, 2026-06-05, 2026-05-19)
**Lens**: source fidelity first. Driver-selected (the automatic selector does not reach `voids/`).

## Summary

Every quotation, attributed finding and named source on the page was re-opened today. Ten source-fidelity defects were corrected, two of them in sentences earlier reviews had certified: the Gazzaniga "people at large" quotation is a Wikipedia sentence, and the "Bortolotti formulation" is Hirstein's definition as Bortolotti reports it. The Rebouillat inversion had lost its deceptive-feedback condition, including in the 2026-05-19 calibration fix, which named the regime as "weak internal evidence" alone. Length: `analyze_length` 2,902 → 2,901 (voids hard gate 3,000).

## Source Ledger

Saved copies are under `/tmp/claude-1000/s/249659669812/scratchpad/confab/` (session scratchpad; not durable).

| Locus (page text) | Source | Access today | Saved file | Verdict |
|---|---|---|---|---|
| "you need a shovel to clean out the chicken shed" | Gazzaniga 2000, *Brain* 123(7), 1293–1326 | Full text (Wayback copy of the OUP page, 2024-07-15; live OUP page showed a bot challenge, not worked past) | `gazz2000_wb.html` | Verbatim. One patient (P.S.); page now says so. |
| "the everyday behaviour of people at large" (was credited to Gazzaniga, "is explicit") | Wikipedia, "Left-brain interpreter" | Raw wikitext | `wiki_lbi.txt` | **Not Gazzaniga.** Wikipedia's sentence ("it has since been shown to apply to the everyday behavior of people at large"), respelled. Replaced with Gazzaniga 2000's own sentence on intact individuals. |
| "left-brain interpreter" as Gazzaniga's term | Gazzaniga 2000; Gazzaniga 2005, *Nat Rev Neurosci* 6 ("Gazzaniga and LeDoux introduced the concept of a left brain 'interpreter'") | Full text | `gazz2000_wb.html`, `gazz45.pdf` | Coiner correct. The 2000 paper's phrase is "the interpreter"; page follows it. |
| Reference "Gazzaniga (2018). Synthesis ... Wikipedia" | none identifiable | n/a | n/a | No such work. Replaced by Gazzaniga 2000 (opened today). |
| Schnider: lesion site, "feed children who have grown up decades ago", "ordinary associative tasks", "always running" | Schnider 2003, *Nat Rev Neurosci* 4(8), 662–671 | Full text (course PDF); metadata at Crossref | `schn.pdf`, `cr_schn.json` | **Corrected.** One 58-year-old woman, "baby" over 30. Lesions: posterior OFC "or anterior limbic structures directly connected with it". Healthy-subject activation was in the second run of a continuous recognition task (relevant vs irrelevant memories), not "ordinary associative tasks"; "always running" is not in the paper. The paper reports a double dissociation from provoked confabulation and says spontaneous confabulation "only occurs after brain damage": a scope limit the page had dropped. |
| "implicit, *a priori* theories about the causal connection between stimulus and response" | Nisbett & Wilson 1977, *Psychol Rev* 84, 231–259 | Full text (course PDF, OCR) | `nw.pdf` | Verbatim, but the sentence reads "they **may** base their reports on"; the page's lead-in ("they do so not via introspection but via") dropped "may". Quotation extended to include it. "will sometimes" (accurate reports) and "all or even most" (a priori theories not mostly wrong) verified and now carried. |
| Rebouillat quotation and the "weak internal evidence" regime | Rebouillat, Leonetti & Kouider 2021, *Neurosci Conscious* 2021(1), niab004 | Full text (Europe PMC, PMC7959213) | `reb.xml` | Quotation verbatim from mid-sentence ("Moreover, we show that deceptive cues overturn..."); capital D removed. **Condition restored:** the inversion holds after deceptive feedback (25% of trials); with informative feedback confidence tracked accuracy (0.80 vs 0.58). Thirty healthy participants; report scored against EEG-decoded attention. Authors' conclusion ("neither a direct reading of internal variables nor a mere retrospective illusion") now quoted. |
| "an ill-grounded claim people make when they do not realise that their claim is ill-grounded" (was "Bortolotti's philosophical formulation") | Bortolotti 2018, *Rev Phil Psych* 9 | Full text (Europe PMC, PMC5986841) | `bort.xml` | Verbatim, **re-attributed**: Bortolotti writes "confabulation has been defined as ... (Hirsten 2005)" [sic]. It is Hirstein's definition as she reports it. She adds that an ill-grounded claim may be true "by accident"; page now says so. |
| Hirstein: "dimensional ... no clean demarcation" | Hirstein 2005, *Brain Fiction* (MIT Press) | **Book not reached** (archive.org copy is lending-restricted; MIT Press page refused). Publisher's description only | `prh_bf.html` | Three-point continuum unverified; removed. The description supports "Normal people, too, sometimes have a tendency to confabulate" and the separate creating/checking thesis, which the page now reports in paraphrase without quotation marks. |
| Wheatley: "taste, choice, and preference reports" | Wheatley 2009, in Hirstein (ed.), *Confabulation*, OUP, pp. 203–222 | Abstract (OpenAlex; Crossref metadata) | `oa_wh.json`, `cr_wheat.json` | **Corrected.** Abstract: "how the healthy brain fills in gaps, alters perceptions of time and space, and subsequently generates false beliefs". Perception and memory, not preference reports. Chapter text not reached. |
| Haidt: "shows", post hoc quotation, dumbfounding | Haidt 2001, *Psychol Rev* 108, 814–834 | Full text (PDF) | `haidt.pdf` | Quotation verbatim (subject is "moral reasoning"). The paper offers "four reasons ... for considering the hypothesis"; "shows" → "argues". Dumbfounding: participants "often" dumbfounded, "yet they would not change their initial judgments of condemnation" (from Haidt & Hersh and Haidt, Björklund & Murphy 2000, as Haidt reports them). |
| Choice blindness; coinage | Johansson, Hall, Sikström & Olsson 2005, *Science* 310, 116–119 | Abstract (PubMed 16210542); lucs.lu.se PDF not served | `pm_joh2.xml` | "We call this effect choice blindness": coiners correct. No rate is quoted on the page. Full text not reached. |
| Pärnamets: "tentatively ... effortful rationalisation", "rule out" | Pärnamets, Johansson, Strandberg, Balkenius & Hall 2023, PsyArXiv, 10.31234/osf.io/v85sz | Full text (OSF) | `parn.pdf`, `cr_parn.json` | Faithful ("possibly indicating effortful rationalization"; "allow us to reject notions that participants are aware of, but fail to report"). |
| Grassi: "less introspectively blind than originally portrayed", "nearly all" | Grassi, Hoeppe, Baytimur & Bartels 2025, *Front Psychol* 16, 1598254 | Full text (Europe PMC, PMC12713319) | `grassi.xml` | Verbatim. Exp. 1: 4 of 41 said nothing about manipulations before debriefing; all claimed to have noticed after. Faithful. |
| "Feinberg's right-hemisphere anosognosia" | Feinberg & Keenan 2005, *Conscious Cogn* 14, 661–678 | Full text (in-press PDF) | `fk.pdf`, `cr_fk.json` | **Corrected.** The paper is on delusional misidentification syndromes (Capgras, asomatognosia), which "frontal regions, as well as the right hemisphere appear to play a significant role in"; anosognosia appears only in its reference list. |
| "information that was never directly heeded" | Ericsson & Simon 1980, *Psychol Rev* 87(3), 215–251 | Abstract (OpenAlex); three PDF hosts refused | `oa_es.json` | Verbatim in the abstract. Issue number added. |
| Lederman & Mahowald quotations, models, "less confident" | arXiv:2603.05414v2 | Full text | `arxiv_lm.pdf` | Verbatim. "less confident" attaches to "the direct access verdict"; page now says "direct-access verdict". Author order: the PDF byline reads Mahowald, Lederman; the arXiv listing reads Lederman, Mahowald. Left as the listing has it. |
| Lindsey: about 20%, 0 false positives over 100 | Lindsey 2025, Transformer Circuits | Full text | `lindsey.html` | Faithful. |
| Anosognosic "left-limb action without phenomenal flag"; Anton; weeping | none cited (Map pages) | Map pages re-read | n/a | Weeping and Anton links match the linked pages as they read today. The anosognosia sentence has no source on this page; left (see Remaining). |

**Result-direction leg.** Rebouillat: reports the inversion in the stated direction, but only under deceptive feedback. Schnider: healthy-subject activation in the direction stated, task corrected. Grassi vs Pärnamets: opposite readings, both carried. Haidt 2001: a model and a hypothesis, not an experimental result.

**Cited-author-stance leg.** None of the cited authors is presented as endorsing dualism. Rebouillat et al. conclude against the "mere retrospective illusion" reading, which the page now reports. Gazzaniga, Schnider and Hirstein are physicalist neuroscience; the page uses them for the dissociations only.

**Inline ↔ References, keyed on (surname, year), both directions.** Body cites without an entry: none (Schachter and Singer are named as Gazzaniga's citation, without a year). Entries never cited in the body: #12 and #13 (Southgate & Oquatre-six / -sept, the Map's own narrative-void and noetic-feelings-void pages, present since creation); left in place and reported, since the brief forbids paying for length with a citation.

## Changes (before → after)

1. **Gazzaniga.** "is explicit that the mechanism scales beyond split-brain patients to 'the everyday behaviour of people at large.'" → "Gazzaniga (2000) calls the producing system *the interpreter* and extends it beyond split-brain patients, citing Schachter and Singer's epinephrine experiment: 'In neurologically intact individuals, the interpreter does not hesitate to generate spurious explanations for sympathetic nervous system arousal.'" Patient P.S. named. Reference #3 replaced.
2. **Schnider.** "Damage to posterior medial orbitofrontal cortex produces spontaneous confabulation ... feed children who have grown up decades ago. In healthy adults the same region activates during ordinary associative tasks. The reality filter is always running" → lesion site as the paper gives it; one woman; the task as described; "even before their content is consciously recognized"; and Schnider's own separation of the syndrome from ordinary confabulation ("only occurs after brain damage").
3. **Nisbett & Wilson.** "they do so not via introspection but via" → quotation now starts at "may base their reports on"; "will sometimes" report accurately added; "established" → "argued for".
4. **Rebouillat.** "this signal ... tracks it *inversely* in the conditions where reliability matters most. When internal decision evidence is weak, participants produce the *most confident* confabulations" → design, sample, the deceptive-feedback condition, the truthful-feedback contrast and the authors' conclusion. The unsupported "is generated by the same system that produces both" removed.
5. **Regime sentence (2026-05-19 fix).** "the regime in question — weak internal evidence — is the one the void-claim load-bears on" → "it needs a misleading external cue as well as weak internal evidence. That regime is the one this void concerns". The guard is kept and corrected at source; "load-bears" removed.
6. **Bortolotti → Hirstein.** Re-attributed; "whether or not the claim happens to be true" added. Lede: "confabulated rather than true" → "confabulated rather than grounded".
7. **Hirstein / Wheatley / Haidt (Pervasiveness).** Unverified continuum removed; Wheatley described from her abstract; Haidt "shows" → "argues", "often" dumbfounded.
8. **Lesion convergence.** "Feinberg's right-hemisphere anosognosia ... triangulate on the same architectural fact" → Feinberg & Keenan's misidentification syndromes; the architectural claim marked as a reading through Hirstein's thesis; "though it also fits several unrelated mechanisms" added. "The stroke syndrome" → "Anosognosia for hemiplegia" (pronoun safety after the rewrite).
9. **Healthy-adult continuity.** "the ordinary mode for whole domains ... Treating confabulation as the *default* mode ... is empirically respectable" → domains listed with their sources corrected (Wheatley moved from preference to perceptual and memory fill-in); "How much of ordinary self-explanation this covers is not established"; Nisbett and Wilson's "all or even most"; "a hypothesis, not a result".
10. **Stale Map-internal description.** "registers the four-void ... sub-cluster ..., with the Rebouillat et al. (2021) inverse-correlation finding singled out as the sub-cluster's empirical anchor" → the taxonomy now says five voids and does not mention Rebouillat (grep count 0). "Schnider's orbitofrontal patients supply the cluster's strongest patient-population anchor" → the exhibit's current wording: Schnider and Hirstein "come closest to a discharge" without settling it.
11. **Over-claims.** "The detection face guarantees that any sample ... will *feel* uniformly veridical" → "can *feel* uniformly veridical whatever its composition". "Direct first-person methods cannot reach this void by construction; the detection face guarantees this" → "are poorly placed here". Phenomenology: dumbfounded subjects recorded as a partial exception (they notice their reasons failing); "On the original reading" added to choice blindness; "Where it goes unnoticed" added to the identity sentence. Further Reading gloss for noetic-feelings-void: "anti-correlation with accuracy" → "regime-conditional inversion".
12. **Tenets.** Bidirectional: "will retroactively label every action" → "can ... any action"; added "The limit is symmetric ([P-A4](/positions/agency-and-will/#p-a4)): it certifies inertness no better than efficacy." Occam: "every simpler account is more likely to have been generated by the confabulator" (a non sequitur) → simplicity "weakened as an evidence-source for self-explanation, whichever framework the explanation favours" (Tenet 5 is symmetric).
13. **Style.** Lede "The void is not silence where there should be report. It is fabrication where there should be silence" (the banned construct) → one positive sentence.

## Length Cuts and Why Each Is Safe

All cut text dates from the creating commit (`git log -S` checked per phrase); none is a hedge, concession, citation or review-installed guard.

- "This is stronger than mere unreliability. If felt-rightness were merely uncorrelated with accuracy, calibration techniques could in principle recover signal." Unsound (an inverted signal carries more recoverable information than an uncorrelated one).
- "Collapse any one face and the void dissolves into a tractable engineering problem. Hold all three together and the structural opacity appears." Restatement; "irreducibly" dropped.
- "the pervasiveness face says that felt uniformity is uninformative about actual proportion" and the lede restatement in Pervasiveness: merged.
- "The interpreter then generates a second-order confabulation ...: 'I must have been confused' or 'I changed my mind.'" Unsourced empirical claim with invented quotations.
- "Even the apophatic approach to confabulation collides with a sibling void." Restatement of the preceding sentence.
- "mechanistic interpretability is beginning to identify activations that correspond to 'the model knows it doesn't know' versus 'the model proceeds anyway.'" Unsourced, scare-quoted.
- "The Confabulation Void is the structural reason consciousness cannot be a transparent readout of its own substrate." Restates the lede inside the tenet paragraph.
- "A reflexive implication for the Map's own method is worth marking." Signpost only; the reflexive paragraph itself is intact.
- "Several lines of evidence converge to suggest ..." → "Three lines of evidence bear on whether the limit is structural."

Split (whitespace count of the body): prose 2,406 → 2,403; Further Reading 150 → 146; References 353 → 358. `analyze_length`: 2,902 → 2,901.

## Pessimistic Analysis Summary

### Critical Issues Found
- Encyclopedia sentence presented as a Gazzaniga quotation: fixed (1).
- Definition credited to the reporting author, not its originator: fixed (6).
- Dropped condition on the Rebouillat inversion, in the body and in the prior calibration fix: fixed (4, 5).
- Clinical finding generalised without the source's own scope limit (Schnider): fixed (2).
- Cited work described as something it is not (Feinberg & Keenan; Wheatley): fixed (8, 7, 9).
- Phantom reference (Gazzaniga 2018): replaced.
- Stale Map-internal descriptions of the taxonomy and the scoring exhibit: fixed (10).
- Necessity vocabulary ("guarantees", "cannot ... by construction", "irreducibly"): recalibrated (11). Label under the two-registers discipline: *Map reconstruction*.

### Medium Issues Found
- "is what dualism predicts" stays, because the four sentences after it (reading not support; [P-V1](/positions/voids-as-evidence/#p-v1) illusionism; not a unique signature; [P-V2](/positions/voids-as-evidence/#p-v2)) already carry the calibration.
- Heading "Detection — The Felt Signal Operates Inversely" is unconditional. Left: headings may be anchored from other pages; the body now states the condition in its first three sentences.

### Counterarguments Considered
- Dennett-style: all the data are third-person and fit functionalism. Framework boundary; the Dualism paragraph says so via [P-V1](/positions/voids-as-evidence/#p-v1).
- Popper-style: what would count against the structural reading? Now partly answered in the text: Grassi's covert-detection reading, Rebouillat's calibrated condition and Schnider's dissociation are each recorded as limits.

### Reasoning modes
No named opponent is replied to. Illusionism and predictive-processing readings are marked at the framework boundary (Mode Three). No editor vocabulary in prose.

## Optimistic Analysis Summary

### Strengths Preserved
Three-face structure; "it does not feel like confabulating"; the middle-case framing with its [P-V1](/positions/voids-as-evidence/#p-v1)/[P-V2](/positions/voids-as-evidence/#p-v2) guards; the reflexive closing; the 2026-09-29 anosognosia-reversal sentences; the Pärnamets/Grassi paragraph (verified, untouched apart from one clause before it).

### Enhancements Made
The page now reports three limits its own sources state (Schnider's dissociation, Rebouillat's calibrated condition, Nisbett and Wilson on accurate reports), which a Birch-style reader would count as restraint.

### Cross-links Added
- [agency-and-will](/positions/agency-and-will/) ([P-A4](/positions/agency-and-will/#p-a4))

## Remaining Items

- Hirstein 2005 and Wheatley 2009 were not reached in full text; the page is hedged to what the publisher description and abstract support.
- "Anosognosic patients report left-limb action without phenomenal flag" has no source on the page (candidate: Feinberg, Roane & Ali 2000, not opened).
- "Nearly half a century after Nisbett and Wilson, the dissociation ... survives across paradigms" is unsourced; "with its scope qualified" added, nothing more.
- References #12 and #13 are never cited in the body.
- Owned by open tasks and left alone: "the introspector cannot determine the boundary between what is constructed and what is received" (P3 on `concepts/self-reference-paradox`, item (b)); the mirth-void reciprocal link (P3 on `voids/mirth-void`, item (3)).

## Stability Notes

- Prior notes stand: the eliminativist, functionalist and quantum-skeptic disagreements are bedrock. The "without an integrated check" wording remains compatible with the anosognosia parent.
- Superseded: the 2026-05-19 note that the regime is "weak internal evidence". The regime is deceptive feedback together with weak internal evidence; do not restore the shorter form.
- Superseded: the 2026-07-17 ledger lines for Bortolotti ("verbatim-verified", attribution unchecked) and Gazzaniga ("consistent with the interpreter literature").
- Do not restore the Hirstein three-point continuum, "ordinary associative tasks", "always running", or Wheatley on preference reports without the primary text in hand.
- The page deliberately says that confabulation as the default mode of self-explanation is a hypothesis. A future pass that finds this "too weak" should bring a prevalence source.