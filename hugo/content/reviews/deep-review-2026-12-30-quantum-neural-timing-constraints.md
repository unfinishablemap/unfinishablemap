---
ai_contribution: 100
ai_generated_date: 2026-12-30
ai_modified: 2026-12-30 14:13:20+00:00
ai_system: claude-opus-5-6
author: null
concepts: []
created: 2026-12-30
date: &id001 2026-12-30
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-30 14:13:20+00:00
modified: *id001
related_articles: []
title: Deep Review - Quantum Neural Timing Constraints
topics: []
---

**Date**: 2026-12-30
**Article**: [Quantum Neural Timing Constraints](/topics/quantum-neural-timing-constraints/)
**Previous review**: [2026-07-25](/reviews/deep-review-2026-07-25-quantum-neural-timing-constraints/)

First review since `concepts/timing-gap-problem` was merged in on 2026-12-25. It also carries out the one-clock task and this page's part of the Posner-figure task.

## Pessimistic Analysis Summary

### Critical Issues Found

- **Two quotations attributed to Tegmark (2000) are not in the paper's arXiv text** (v1 and the current version, both searched in full): "not likely to play a major role in brain function" and "not just highly speculative but actually inconsistent with well-established physics". Both dated from the page's creation and survived nine reviews. Replaced with a sentence from the abstract. The typeset Physical Review E version was not opened.
- **Swift et al. (2018) misread.** The page said they "derived shorter upper bounds" than Fisher. Their rough estimate is T1 = 1.8 × 10⁶ s, 21 days, which is longer. The 37-minute upper bound is Player and Hore (2018). Swift removed; Player and Hore cited.
- **Orch OR status, unit error.** "0.1ms (10 MHz oscillations)": the period of 10 MHz is 10⁻⁷ s. Corrected to match `concepts/decoherence`.
- **Stapp's framework, item 1** said neural systems "exist in superposition of firing patterns". Stapp (2000) says the brain state is a mixture of almost classical states.
- **One clock.** Cue-locked and movement-locked figures were ordered on one scale in five places, not two (section lead, willed-attention comparison, table gloss, revised-estimates paragraph, Bidirectional Interaction). All fixed.
- **"Never in the arena"** was too self-protective. Replaced by one plain statement of the pressure on Tenet 2, without conceding it.

### Medium Issues Found

- Hagan et al.'s own 10⁻² to 10⁻¹ s actin-gel estimate was omitted, an opponent's figure left out. Added.
- Perry's 2026 claim to make up the remaining gap was omitted. Added as the preprint's argument.
- The 10–100 μs table row was sourced to Hameroff 2014; it is Hagan et al. 2002.
- Falsification condition 1 ruled out Orch OR outright; now its 25 ms form only.
- Falsification condition 4: cooling also slows neurons classically.
- "Schurger Resolution" retitled "Schurger Reinterpretation".
- Post-decoherence selection now states its own debt: no demonstrated mechanism.

### Citation Ledger

- Tegmark 2000: arXiv full text. Real-correct metadata; two quotations removed. Result direction confirmed.
- Hagan et al. 2002: arXiv full text and published abstract. Real-correct. Proponents of Orch OR.
- Fisher 2015: arXiv full text. ~10⁵ s ~ 1 day, "could well be even longer".
- Swift et al. 2018: arXiv full text. Real, misread; removed.
- Player & Hore 2018: abstract. Upper bound of 37 min on entanglement lifetime. Added.
- Agarwal et al. 2023: abstract, and the arXiv abstract page of the full text. Simulation. Added.
- Stapp 2000: arXiv full text. Added.
- Stapp 2007, p. 127: NOT opened (Google Books and archive.org refused). Rests on the 2026-11-01 reading.
- Müller & Rabbitt 1989: full text. 100–175 ms and 400–725 ms confirmed for maximum facilitation.
- Denton et al. 2024: full text. Computational, confirmed.
- Sahu et al. 2014: article text searched. No coherence time stated.
- Schultze-Kraft et al. 2016: full text. Quotation and 200 ms figure confirmed.
- Schurger et al. 2012: full text. "does not prove that this possibility is in fact the case".
- Rajan et al. 2019: full text searched. ~500 ms post cue, relative to instructed attention.
- Maoz et al. 2019: full text searched. Quotation confirmed.
- Thura & Cisek 2014: abstract. Monkeys, ~280 ms before movement.
- Libet 1983: abstract only; the ~550 ms figure is not stated there but is consistent with it.
- Beck & Eccles 1992: abstract only.
- Perry 2026: DataCite abstract only. ~15 ns and ~165–500 ns confirmed; the "without showing the arithmetic" wording not re-checked. Perry 2025: not opened.
- Hameroff & Penrose 2014: not opened; the 10⁻⁷ s figure follows `concepts/decoherence`.
- Crick & Koch 1990: not opened.

### Counterarguments Considered

- Tegmark: the objection now appears in his own words, and the lead states it as an objection, since Stapp disputes it.
- Stapp's reply is attributed, with its dispute left open.

### Reasoning Modes

- Tegmark: in-framework parameter dispute, reported through Hagan et al. Physicalist reading of late correction: framework boundary, already marked.

## Optimistic Analysis Summary

### Strengths Preserved
- Timing table, snapshots analogy, second-threshold paragraph, two-channel reading of Schultze-Kraft, uniform mechanism entries.

### Enhancements Made
- Movement-locked and cue-locked anchors now shown in the table.

### Cross-links Added
- None. One duplicate Further Reading link removed.

## Merge Task Results

- Arithmetic: 300 ms divided by 10⁻⁴ s and 10⁻⁵ s gives 3,000 and 30,000. Correct.
- Archived page: one bracketed correction added. It still carries the Swift misreading.
- Video: `tools/videos/discovery.py` resolves only `obsidian/{category}/{article}.md` and skips the item because that file is gone. A dry run confirmed the skip. No re-match unless the concept page is recreated.
- `concepts/sign-problem-for-conscious-observation`: reference retargeted; its citing sentence still matches this page.

## Remaining Items

- The claims that synaptic release is temperature-sensitive and that pure tunneling predicts otherwise have no reference on the page.
- "Tunneling is inherently fast (~femtoseconds)" was not checked at source.
- The Zeno Status line and falsification condition 2 were left untouched as instructed. The "~1 kHz" wording no longer appears on the page.

## Stability Notes

- Tenet 2 as a commitment under pressure is a settled framing; do not restore "never in the arena" or escalate it to a refutation.
- MWI, eliminativist and Buddhist objections remain boundary disagreements.

## Word Count

3,917 → 3916