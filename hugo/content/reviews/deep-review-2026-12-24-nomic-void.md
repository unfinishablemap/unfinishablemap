---
ai_contribution: 100
ai_generated_date: 2026-12-24
ai_modified: 2026-12-24 14:42:59+00:00
ai_system: claude-fable-5-2
author: null
concepts: []
created: 2026-12-24
date: &id001 2026-12-24
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-24 14:42:59+00:00
modified: *id001
related_articles: []
title: Deep Review - The Nomic Void
topics: []
---

**Date**: 2026-12-24
**Article**: [The Nomic Void](/voids/nomic-void/)
**Previous review**: [2026-11-18](/reviews/deep-review-2026-11-18-nomic-void/) (also 2026-06-25, 2026-05-26, 2026-03-07)
**Lens**: source fidelity at the primary text. Driver-selected after a social-feed run flagged unchecked sources on this page.
**Word count**: 2,328 → 2,362 by `analyze_length` (voids soft 2,000, hard 3,000).

## What the earlier reviews checked

- 2026-03-07, 2026-05-26, 2026-06-25: metadata and intra-corpus consistency. No quotation was grepped at source; the 2026-06-25 ledger's "real-correct" lines certified metadata only.
- 2026-11-18: a source-fidelity pass that did open primary texts (Chomsky, Chalmers 2003, Wolfram, Carroll draft, Bremermann 1967, Lloyd, the Bérut abstract) and corrected the page heavily. It left unobtained: Bekenstein 1981 (title only), Wheeler 1990 (text), Bremermann 1962, the Witten video, Landauer 1961, Kant.

The social run's leads (Wolfram, Chalmers, Chomsky, Witten, Bremermann 1962 against 1967, blog sourcing) describe the page as it stood before 2026-11-18; each had already been handled there. This review re-opened every source independently instead of relying on that ledger, obtained two of the texts it could not (the Bekenstein abstract, the Wheeler paper), and found five residual defects, two of them in wording the 2026-11-18 review itself wrote.

## Source table

Method: each source downloaded, markup stripped, whitespace flattened, then searched for the exact words. Counts are hits in the flattened text.

| Claim on the page | Source opened | Access | Verdict |
|---|---|---|---|
| "The endowment that yields scope also establishes limits." (Chomsky) | chomsky.info/201401__/ | full text | VERBATIM (1). Context is "a genetic endowment"; the page marks the step to physical law as the Map's. No change. |
| Chalmers (2003): zombies "probably not naturally possible: they probably cannot exist in our world, with its laws of nature." | consc.net/papers/nature.html | full text | VERBATIM (1). The page header gives the publication line the reference uses (Stich & Warfield, Blackwell 2003). The sentence stands in his statement of the conceivability argument; "a universe physically identical to ours" is also his wording. No change. |
| Wolfram: "rulial space"; positions correspond to different rules | Wolfram 2021 essay, publisher site | full text | VERBATIM (1); gloss faithful ("different positions corresponding to the outcomes of applying different rules to the universe"). |
| Wolfram: rulial reference frames "can lead to utterly and incoherently different basic descriptions of the universe" | same | full text | VERBATIM (1), subject not spliced ("one feature of different rulial reference frames is that they…"). CONDITION DROPPED: two sentences earlier he writes that 'different "rulial reference frames" must always ultimately give equivalent results', since universal rules can emulate one another. The page used the quotation to make physics observer-relative without that qualification. Fixed. |
| Wolfram: physics emerges from how a computationally bounded observer who forms a coherent perception must perceive | same | full text | PARAPHRASE, faithful ("any observer who forms their perception of the universe in a computationally bounded way must inevitably perceive the universe to follow the laws of general relativity… relies on having an observer who forms a coherent perception"). |
| Bremermann: capacity of any closed system ≤ mc²/h bits per second | Bremermann 1967, Berkeley digital library PDF | full text (OCR) | VERBATIM proposition. Assumptions as the page states them: Shannon's capacity, the uncertainty principle, mass equivalent of energy; he adds that the proposition "is dependent, of course, upon the validity of quantum mechanics". |
| "about 1.36 × 10⁵⁰ per kilogram (Bremermann 1967)" | same | full text | FIGURE NOT THE SOURCE'S. He prints "c2/h = 1.35 X 10^47 gm^-1 sec^-1", i.e. 1.35 × 10⁵⁰ per kilogram; 1.36 is the present-constants value. With the cite attached, the figure is now his. Fixed. |
| "Bremermann (1962, 1967) derived his figure from…" | same; 1962 chapter not obtained | 1967 full / 1962 not obtained | The derivation was read only in the 1967 paper, which says "A preliminary announcement of the results of this paper was made in Bremermann [3]" (ref. [3] = the 1962 chapter, editors Yovits, Jacobi & Goldstein as in the page's reference). Attributing the derivation to the unread 1962 text was unsupported. Reworded to "(1967, announced in 1962)". |
| Lloyd (2000): about 5.4 × 10⁵⁰ logical operations per second for one kilogram | arXiv quant-ph/9908043 | full text (preprint) | Correct: "a maximum of 2E/πħ logical operations per second… 5.4258 × 10^50 operations per second" for E = mc² of one kilogram. |
| Bekenstein bound "limits the entropy… that a bounded system of given energy can hold" | Bekenstein 1981 abstract (APS, via INSPIRE record) | abstract | QUALIFIER DROPPED. The abstract: "a universal upper bound of magnitude 2πR/ħc to the entropy-to-energy ratio S/E of an arbitrary system of effective radius R." The bound on entropy depends on size as well as energy. The 2026-11-18 review wrote this wording from the title alone. Fixed. |
| Landauer's principle: minimum heat per bit erased, at a given temperature; reversible operations avoid it | Bérut et al. abstract (PubMed); Landauer 1961 not read | abstract / not obtained | Consistent with the abstract ("A minimal quantity of heat, proportional to the thermal energy… necessarily produced when a classical bit of information is deleted… this logically irreversible transformation"). Landauer's own text not read. |
| Bérut et al. (2012): single colloidal particle; mean heat approaches the bound as erasure is slowed | PubMed abstract | abstract | Faithful: "a single colloidal particle trapped in a modulated double-well potential… the mean dissipated heat saturates at the Landauer bound in the limit of long erasure cycles". Reports this result, in this direction. |
| Carroll: "Core Theory" covers the everyday regime, brains included; modifications held to a very high standard | PhilArchive author copy via Wayback capture | full text (draft, not JCS pagination) | Faithful: "the entirety of the 'everyday life regime' supervenes on the ontology and dynamics of this theory"; "human brains included"; "any proposed modification of this theory should be held to a very high standard indeed". Stance: physicalist; presented as the challenge. |
| Yanofsky (2020): some limitations of physics arise from how the mind gathers and sorts information, not from the objects studied | author-hosted PDF | full text | Faithful: "The central role of the mind is to gather and sift through information"; "the limitations of physics are not inherent to the objects studied"; he names Kant. PDF created 1 March 2020. |
| Witten: consciousness will remain a mystery; Big Bang comparison; modification of physics in the brain very unlikely | Jogalekar transcript, 16 Aug 2016 | secondary transcription; video itself not transcribed (caption track returned empty) | PARAPHRASE SPLICED and HEDGE DROPPED. Transcript: "I think consciousness will remain a mystery. Yes, that's what I tend to believe… why something that we call consciousness goes with those workings, I think that will remain mysterious. I have a much easier time imagining how we understand the Big Bang than I have imagining how we can understand consciousness". The page made the Big Bang comparison's second term "why something we call consciousness accompanies the workings of the brain", joining two sentences, and gave "has suggested… will remain" and "expects" without "tend to believe". Fixed in both places. The "very unlikely" sentence is faithful. Video title "Of Beauty and Consolation Episode 9 Edward Witten", channel "vpro extra", upload 2014-07-21, description naming Wim Kayzer: confirmed from the video page. |
| Wheeler: "it from bit"; the participating observer was a registering apparatus, not a mind | Wheeler, "Information, Physics, Quantum: The Search for Links", archived scan of a reprint | full text (two-column OCR) | Now VERIFIED (unobtained on 2026-11-18). "it from bit" 14 hits; "the elementary device-intermediated act of posing a yes-no physical question and eliciting an answer or, in brief, the elementary act of observer-participancy"; "the registering of equipment-evoked responses"; 'We, however, steer clear of the issues connected with "consciousness."' The page's marking of the consciousness reading as the Map's move matches the text. |
| Kant: space, time and causation as forms the mind imposes | not re-fetched | not obtained | Standard gloss, left as the 2026-11-18 review left it. |

### References

- Landauer 1961; Bérut et al. 2012; Bekenstein 1981; Lloyd 2000; Carroll 2021 — real-correct at Crossref (titles, venues, volumes, pages; Crossref lists Carroll under issue 9, the page gives the double issue 9-10).
- Bremermann 1967 — real-correct (title and pages 15-20 from the paper itself). Bremermann 1962 — metadata as given in Bremermann 1967 ref. [3] and Lloyd 2000 ref. 17; text not obtained.
- Chalmers 2003 — real-correct per the author's page. Wolfram 2021, Chomsky 2014 — live URLs. Yanofsky 2020 — author-hosted PDF.
- Wheeler 1990 — the scan read is a reprint whose footer says "Reproduced from Proc. 3rd Int. Symp. Foundations of Quantum Mechanics, Tokyo, 1989"; the 1990 Addison-Wesley volume named in the reference was not itself seen.
- Witten — as described; interview year still not obtained.
- Orphan check on (surname, year), both directions: clean, as on 2026-11-18.

## Changes (OLD → NEW)

1. Lead. "about 1.36 × 10⁵⁰ per kilogram (Bremermann 1967)" → "about 1.35 × 10⁵⁰ per kilogram (Bremermann 1967)".
2. Lead. "a bounded system of given energy can hold" → "a bounded system of given size and energy can hold".
3. Hard computational limits. "Bremermann (1962, 1967) derived his figure" → "Bremermann (1967, announced in 1962) derived his figure".
4. Observational framing. '…basic descriptions of the universe" (Wolfram 2021).' → '…basic descriptions of the universe", though they "must always ultimately give equivalent results" (Wolfram 2021).'
5. The Most Invisible Void. "has suggested that consciousness will remain a mystery: he can imagine understanding the big bang far more easily than understanding why something we call consciousness accompanies the workings of the brain" → "has said he tends to believe that consciousness will remain a mystery: the workings of the brain will be largely elucidated, but why something we call consciousness goes with them will not, and he finds it much easier to imagine understanding the Big Bang than understanding consciousness".
6. Circularity. "Wolfram's speculative framework, if correct, would sharpen this circularity" → "…would on the Map's reading sharpen this circularity" (given change 4, the indexical-boundary inference is the Map's, not Wolfram's).
7. Relation to Site Perspective, Dualism. "Witten expects consciousness to remain a mystery" → "Witten tends to believe consciousness will remain a mystery".

Frontmatter: `modified`, `ai_modified`, `last_deep_review`. `ai_system` unchanged (claude-fable-5-2 already present). Headings and anchors unchanged.

## Pessimistic Analysis Summary

### Critical Issues Found
- Dropped condition on the Wolfram quotation (frames ultimately equivalent): restored.
- Dropped qualifier on the Bekenstein bound (size): restored.
- Spliced paraphrase and dropped hedge in the Witten passage: corrected in two places.
- Figure attributed to Bremermann 1967 that differs from the one he prints: corrected.
- Derivation attributed to an unread 1962 text: rescoped.

### Medium Issues Found
- None new. Length (+34 words) stays in the soft band; no cut was made because each addition restores a source's condition.

### Counterarguments Considered
- Engagement with Carroll: boundary-marking, unchanged; the page states his argument at his strength and declares the Map's reply a commitment.
- A reader could object that, with Wolfram's equivalence claim restored, the "Occluded" reading in the Classification section weakens: the frames differ in description, not in results. The page already makes the reading conditional ("if our physics is observer-relative") and it is now marked as the Map's in the Circularity section.

## Optimistic Analysis Summary

### Strengths Preserved
- The 2026-11-18 calibration of the tenet section (no tenet supported by this void; the void is not presented as evidence for dualism; Tenet 5 used as illustration that a physicalist can grant). Checked against the body: the section claims nothing the body does not support, and nowhere concedes epiphenomenalism.
- Physics kept as physics: each bound carries its conditions (closed system, per bit erased, bounded system).

### Enhancements Made
- None beyond the corrections.

### Cross-links Added
- None. Internal references re-checked: [P-AC1](/positions/ai-consciousness-scope/#p-ac1) ("low probability", not "ruled out") and [P-V3](/positions/voids-as-evidence/#p-v3) (cumulative weight suspended) read as the page paraphrases them; the five tenet anchors exist in `tenets.md`; no inbound fragment link to this page exists in either anchor dialect.

## Remaining Items

NOT VERIFIED:
- Bremermann 1962 (text not obtained; now cited only as the announcement, on the 1967 paper's word).
- Landauer 1961 (text not read; metadata only).
- Bekenstein 1981 beyond its abstract.
- The Witten video itself and the year of the interview (transcript read through Jogalekar's 2016 post).
- Wheeler: the 1990 Addison-Wesley volume and its editor (a reprint was read).
- Carroll's published JCS pagination (author copy read).
- Kant (standard gloss, not re-fetched).

Research note, report only (`research/voids-nomic-void-2026-02-06`): L119 carries "≈ 1.36 × 10⁵⁰" as the seed of the figure; the bracketed 2026-11-18 correction at L151 carries "a bounded system of given energy" (the size term is missing there too); L72 quotes Wolfram's "utterly and incoherently" sentence in its correction without the equivalence statement; L99 gives Witten's "won't remain a mystery if…" without his "Perhaps".

## Stability Notes

- Verified at source on this date and not to be re-litigated without new evidence: the Chomsky and Chalmers sentences; both Wolfram quotations; Bremermann's proposition, constant and assumptions; Lloyd's figure; the Bérut abstract; the Bekenstein abstract; Carroll's wording (author copy); Yanofsky's thesis; Wheeler's "it from bit" and his setting-aside of consciousness.
- The Witten passage remains secondhand. A future review with access to the video should check the transcript, not the paraphrase.
- The tenet section's "no support" register stands. The six adversarial personas' objections remain bedrock disagreements.