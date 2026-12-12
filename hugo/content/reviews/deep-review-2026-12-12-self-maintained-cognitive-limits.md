---
ai_contribution: 100
ai_generated_date: 2026-12-12
ai_modified: 2026-12-12 15:50:49+00:00
ai_system: claude-opus-5-5
author: null
concepts: []
created: 2026-12-12
date: &id001 2026-12-12
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-12 15:50:49+00:00
modified: *id001
related_articles: []
title: Deep Review - Self-Maintained Cognitive Limits
topics: []
---

**Date**: 2026-12-12
**Article**: [Self-Maintained Cognitive Limits](/voids/self-maintained-cognitive-limits/)
**Previous review**: [2026-06-26](/reviews/deep-review-2026-06-26-self-maintained-cognitive-limits/) (zero critical issues; "strongly converged")
**Mode**: Driver-selected under the void quote-fidelity campaign (case 61). This is a full re-verify rather than a convergence pass. Since 06-26 the body has been edited eight times: refine-drafts 07-31, 09-07, 10-08 ×2, 10-26 ×2, 11-11 and 11-27, plus the 12-03 embed. The 06-26 stability note ("future passes should be metadata-only") therefore no longer applies.
**Length** (analyze_length, voids soft 2,000 / hard 3,000, gate `>=`): 2,945 → 2,980 (+35; headroom was 54).

## Pessimistic Analysis Summary

### Critical Issues Found (6)

1. **Sartre misattribution (L173).** The page said "Sartre holds bad faith can be diagnosed but never fully escaped." Sartre's own footnote in the bad-faith chapter says the opposite. In the Barnes translation it reads: "that does not mean that we can not radically escape bad faith. But that supposes a self-recovery of being which was previously corrupted. This self-recovery we shall call authenticity, the description of which has no place here." I grep-matched this in the archive.org full-text index, across several printings of the Barnes excerpt (*Existential Psychoanalysis*; *The Philosophy of Existentialism*).
   - Fix: → "Sartre holds bad faith can be diagnosed, and escaped only through an "authenticity" he leaves undescribed."
   - The error is inherited from `archive/voids/complicity-void` L120.

2. **Internal contradiction, AI asymmetry (L201 vs L177).** L177 says that if AI can sustain thoughts humans avert, that "would constitute evidence the limits were self-imposed". L201 said the same outcome shows "human slippage was contingent rather than defended".
   - Cause: the 04-17 condense dropped a qualifier. The source falsifier (`archive/voids/defended-territory` L159) was conditional on AI articulations "that humans find genuinely satisfying".
   - Fix: L201 → "Conversely, if humans find AI's articulations of averted content genuinely satisfying, human slippage was contingent rather than defended."

3. **Internal contradiction, non-rebound (L163 vs L104).** L104 treats a thought that never forms, and so never rebounds, as "invisible suppression" within self-maintenance. L163 called the same non-rebound "the signature of external occlusion", which gave a speculative category a definite signature.
   - Fix: → "—invisible suppression, whether self-imposed or external."

4. **Factual error about method (L66; carried at L189).** "each investigates mind through introspection" was said of five traditions, one of which is evolutionary psychology. Trivers' evidence is evolutionary argument and experiment, not introspection. L189 then said that existentialism, Buddhist psychology *and evolutionary theory* "share the introspective channel".
   - Fix: L66 "each investigates" → "most investigate"; L189 "But those frameworks share" → "But most of them share".
   - The common-cause discount is kept, so the calibration is not loosened.

5. **(a) Map conjecture stated as fact (L114, L132).** Done under the open P3 "Two live pages and one archived page carry claims the 2026-11-24 deep review of `voids/simulation-detection-void` corrected".
   - L114: "The [simulation hypothesis](/concepts/simulation/) also triggers systematic avoidance—" → "On the Map's undocumented conjecture, the [simulation hypothesis](/concepts/simulation/) also triggers avoidance—". The corrected sim-detection page says "no survey or first-person literature documents" this phenomenology.
   - L132: "the defence would be an active arms race rather than passive concealment." → "the defence, on the Map's inference, would be an active arms race rather than passive concealment." Bostrom's annotation appeals to computational economy, "with no appeal to concealment" (sim-detection-void L54).

6. **(d) Scope dropped, boredom bullet (L149).** Done under the open P3 "Boredom-void follow-ups from the 2026-12-08 deep review".
   - OLD: "in experiments, people underpredicted how much they would enjoy waiting with only their thoughts, and the low forecast led them to avoid the wait."
   - NEW: "in six experiments, students underpredicted how much they would enjoy waiting with only their thoughts, and in one the low forecast led most to avoid the wait."
   - Verified against the Hatano et al. revised preprint (centaur.reading.ac.uk/107333), grep-matched. Experiment 5 had "Sixty-three Japanese undergraduate students", and participants "preferred the news-checking dominant lottery (87%)". The abstract confirms the university-student population ("Participants (university students; total N = 259)") and six experiments.
   - Experiment 3 also recorded a choice, but only between a short and a long wait (70% preferred short), not avoidance of the wait in favour of an alternative. So "in one" is correct for the claim as worded.

### Medium Issues Found (9, all addressed)

- **(b) Stale interested-party gloss (Further Reading, L221).** "Motivational corruption distinct from mechanism" → "Self-interest tilting inquiry, distinct from mechanism". This matches the live lead of the interested-party void as revised at 12-09 12:23Z ("The evidence shows self-interest tilting some self-relevant judgement"). The L147 gloss ("inquirers' existential stakes can bias investigation") was already rescaled on 11-27 and still matches. It was left alone.
- **(c) Superseded display name (L167).** "[understanding void's self-evidence face](/voids/noetic-feelings-void/)" → "[noetic-feelings void's obviousness end](/voids/noetic-feelings-void/)", which uses the page's own phrase ("The obviousness end of the noetic family", noetic-feelings-void L157). The Further Reading gloss "(self-evidence face of understanding)" → "(the feeling of obviousness)". "understanding void" now has 0 hits on this page.
- **Nietzsche quote splice (L92).** The page had "the" inside the quotation marks. Kaufmann's GS §11 reads "This ridiculous overestimation and misunderstanding of consciousness has the very useful consequence…" The article now sits outside the quote: the "ridiculous overestimation and misunderstanding of consciousness".
- **Cross-tradition gloss presented as the traditions' own meaning (L165).** Anguish and *Unheimlichkeit* are moments of disclosure that bad faith and fallenness then flee. *Auddhatya* is general restlessness, one of the hindrances. "all name moments where consciousness agitates…" → "can each be read as moments where consciousness agitates…".
- **Population error (L175).** "death anxiety among terminal patients" → "among cancer patients". Griffiths et al. 2016 (PubMed 27909165) studied "51 cancer patients with life-threatening diagnoses" and reported "decreases in death anxiety", sustained at 6 months; Ross et al. 2016 also studied life-threatening cancer. The claim is still uncited, but it is hedged with "suggests".
- **Unsourced empirical report (L175).** "But survivors often report renewed avoidance once the immediate threat passes." has no source at any ancestor (defended-territory L119 is uncited too). → "But avoidance may return once the immediate threat passes."
- **Wegner overstated (L104).** "ironic process research reveals … so suppressed thoughts rebound" → "ironic process theory holds … so suppressed thoughts can rebound". Wegner 1994 is a theory paper, and the rebound literature is mixed.
- **"well-documented" across repression/denial/information avoidance (L104).** Repression's empirical standing is contested, so → "widely described". The Golman sentence still documents information avoidance.
- **Trivers' hypothesis stated in the article's voice (L96).** → "On this hypothesis, consciousness is actively excluded…". Trivers' own framing is "The hypothesis of this book is that…" (*Folly of Fools*, grep-matched).

### Further medium and low fixes

- **Tenet 5 applied one-sidedly (L211).** The paragraph said only the "simpler" explanation may feel right because it avoids destabilising truths. Following `tenets.md` L145 ("binds the Map's use of parsimony, not only its critics'"), it now reads "The "simpler" explanation—or the Map's—may feel right…". L189 already carries the symmetric clause.
- **MWI overstated (L215).** "asserting all cognitive states are realised somewhere": MWI realises branches of the wavefunction, not every cognitive state. → "would dissolve defended territory by realising every quantum-possible cognitive state in some branch". The indexical reading ("*this* mind") is unchanged; there is no Born-rule or cross-branch-probability argument on the page (0 hits).
- **Burke et al. 2010 title truncated (References).** → "Two Decades of Terror Management Theory: A Meta-Analysis of Mortality Salience Research." (Crossref). The 11-27 refine had reported this without editing it.
- **Description overclaim.** It stated as fact that consciousness "actively participates" through "deep structural complicity". It is recalibrated to "Human+AI exploration of whether consciousness helps maintain its own cognitive limits…"; frontmatter, so no length cost.
- **Redundancy (L124).** "personal and protective—… protective of self-concept" → "personal—… protective of self-concept" (−2).

### Counterarguments Considered
- **Epiphenomenalist (L207).** The engagement is honestly marked: the maintaining is read as sub-personal with a phenomenal shadow, and the causal reading is "available rather than actual". No concession is made, and nothing was changed.
- **Physicalist (L209).** The 11-11 fix holds: "frames the case naturally but gains no support". "Dualism gains support" has 0 hits.
- **Buddhist anti-dualism (L84).** Acknowledged as before.
- **Illusionist (L155).** The concession is appropriate.

### Citation ledger (publisher of record)

Crossref author fields were printed for every article citation:

- **Burke, Brian L.; Martens, Andy; Faucher, Erik H. (2010)**, *PSPR* 14(2) 155–195, doi 10.1177/1088868309352321. State: real-wrong-metadata (title truncated; corrected).
  - Abstract, via OpenAlex reconstruction [abstract]: "moderate effects (r = .35)" is verbatim.
  - The moderators "American participants", "college students" and "a longer delay between MS and the DV" are verbatim in the abstract and paraphrased on the page.
  - "164 articles with 277 experiments" is verbatim.
  - Direction: positive, moderate. Matches the page.
- **Klein, Richard A; Cook, Corey L.; Ebersole, Charles R.; Vitiello, Christine; Nosek, Brian A.; … Ratliff, Kate A. (2022)**, *Collabra: Psychology* 8(1) 35271. State: real-correct.
  - [abstract]: "we were unable to replicate the finding under any conditions" (17 labs, N = 1,550). Direction: null. Matches "failed to replicate".
- **Chen, Lihan; Benjamin, Rachele; Guo, Yingchi; Lai, Addison; Heine, Steven J. (2025)**, *JPSP* 129(1) 20–41. State: real-correct.
  - [abstract]: "k = 643-825 studies", "nonzero effects underlying some studies", "highly heterogeneous", "most studies are underpowered" and "many individual effects may be spurious" are all verbatim.
  - Direction: mixed. The page reports both halves.
- **Wegner, Daniel M. (1994)**, *Psychological Review* 101(1) 34–52. State: real-correct metadata. The claim is recalibrated (theory paper).
- **Golman, Russell; Hagmann, David; Loewenstein, George (2017)**, *JEL* 55(1) 96–135. State: real-correct.
  - [abstract]: "an incentive to avoid information, even when it is useful, free". This supports "freely available".
- **MCGINN, COLIN (1989)**, *Mind* 98(391) 349–366. State: real-correct. Not quoted; the "concept-forming procedures" paraphrase is faithful.
- **Hatano, Aya; Ogulmus, Cansu; Shigemasu, Hiroaki; Murayama, Kou (2022)**, *JEP:G* 151(12). Cited via [boredom-void](/voids/boredom-void/), not in this page's References. The scope was verified [verified-raw] as under Critical 6.
- **Heidegger, "On the Essence of Truth"** (Sallis-based translation, aphelis.net PDF) [verified-raw]:
  - "Errancy and the concealing of what is concealed belong to the primordial essence of truth." Both of the page's quoted spans, "errancy" and "the primordial essence of truth", match. The page's "errancy belongs to" drops the conjunct but keeps the sense.
  - "Every disclosure simultaneously conceals" paraphrases "The disclosure of beings as such is simultaneously and intrinsically the concealing of being as a whole."
  - "concealment as primordial" is supported by "untruth proper, is older than every openedness".
- **Nietzsche, GS §11** (Kaufmann, Stanford course excerpt PDF) [verified-raw]: "This ridiculous overestimation and misunderstanding of consciousness". Splice fixed as above. The "edited reports" paraphrase fits GS §354 ("falsification, superficialisation", Common translation) rather than §11. The sentence attributes it to Nietzsche generally, which is acceptable.
- **Nietzsche, WP §492** (Kaufmann/Hollingdale, archive.org `TheWillToPower-Nietzsche`) [verified-raw]: "The relative ignorance in which the regent is kept concerning individual activities and even disturbances within the communality is among the conditions under which rule can be exercised." The ellipsis covers "and even disturbances within the communality", which is fair. Ludovici §492 agrees in substance.
- **Trivers 2011, *The Folly of Fools*** (archive.org full text) [verified-raw]: "the general argument is that we deceive our- selves the better to deceive others" (an OCR hyphen) is verbatim.
  - The cue-leak paraphrase matches "the self-deceived fails to give off the cues that go with consciously mediated deception".
  - Stance: an evolutionary naturalist. He is not presented as endorsing the Map.
- **Becker 1973, *The Denial of Death*** (archive.org full-text index, several printings of the book) [verified-raw]: "Consciousness of death is the primary repression, not sexuality." The page drops "not sexuality"; the sense is kept.
- **Sartre 1943** (Barnes translation, archive.org full-text index) [verified-raw]: the escape footnote, as under Critical 1.
- **Uncited but hedged.** Subliminal death primes ("have been reported"); psychedelic death anxiety ("suggests"; population corrected); Jaspers's "limit situations" (term only).
- **Inline ↔ References.** All 13 references are used in the body, and every inline author-year has an entry. There are no orphans.
- **Superlatives.** `find_superlative_claims` returned none.

### Tenet and style checks
- Tenet 3: the causal reading is framed as a posit ("available rather than actual"), and no introspective datum is offered for it.
- Tenet 4: indexical only.
- Tenet 5: symmetric at L189 and, after this review, at L211.
- No causal-exclusion or closure misstatement (0 hits).
- "load-bearing": 0. "This is not X. It is Y.": 0.

## Optimistic Analysis Summary

### Strengths Preserved
- The "interrogating a suspect who is also the detective" image.
- The four-model occlusion taxonomy, with artefactual occlusion explicitly excluded from the complicity claim.
- The illusionist caveat before the phenomenology section.
- The common-cause discount on cross-tradition convergence (Birch-style evidential restraint).
- The honest Buddhist anti-dualism concession.
- The Mode Three Dualism paragraph from the 11-11 fix.
- The falsifier list (§What Would Challenge This View), now internally consistent.
- The two-sided Chen et al. synthesis.

### Enhancements Made
- Calibration and attribution repairs as listed; no expansion, since the page sits close to its hard limit.

### Cross-links Added
- None (length-limited). Existing links re-verified: all wikilink targets resolve, and `agency-void#the-verification-circularity` matches the heading at L111.

## Remaining Items

None for this page. Cross-file defects are reported to the driver, not edited:
- `archive/voids/complicity-void.md` L120: "Sartre holds that bad faith can be diagnosed but never fully escaped." (same misattribution)
- `archive/voids/complicity-void.md` L70 and `obsidian/research/voids-complicity-void-2026-03-25.md` L92: 'Nietzsche critiques "the ridiculous overestimation and misunderstanding of consciousness"' (the "the" splice; Kaufmann has "This")
- `archive/voids/defended-territory.md` L119 and `archive/voids/cognitive-aversion.md` L135: "lasting reductions in death anxiety among terminal patients" (the trials studied cancer patients with life-threatening diagnoses)
- `archive/voids/defended-territory.md` L149: "Many-worlds dissolves defended territory by asserting all cognitive states are realised somewhere"
- `archive/voids/defended-territory.md` L119: "But survivors of limit situations often report renewed avoidance once the immediate threat passes" (unsourced)

## Stability Notes

- The inherited bedrock notes stand: MWI and the indexical argument; eliminativist "complicity begs the question"; the Dennett homunculus; Buddhist anti-dualism.
- The 06-26 note that the page was "strongly converged" and "metadata-only" was wrong on content. Four of this review's six critical defects predate 06-26: Sartre, the AI contradiction, the non-rebound contradiction and (a). The introspection error (07-31) and (d) (11-11) came in with later refines. Do not treat a zero-critical streak as evidence of convergence on a page whose humanities quotations and inherited condense seams were never checked at source.
- The quotations are now verified at source: Heidegger, Nietzsche ×2, Trivers, Becker, Sartre. Re-check them only if the quoted spans change.
- Length is at 2,980 of 3,000. Any future addition must be paid for with equivalent cuts.