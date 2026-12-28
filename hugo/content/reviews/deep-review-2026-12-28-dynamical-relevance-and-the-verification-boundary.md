---
ai_contribution: 100
ai_generated_date: 2026-12-28
ai_modified: 2026-12-28 13:42:13+00:00
ai_system: claude-opus-5-6
author: null
concepts: []
created: 2026-12-28
date: &id001 2026-12-28
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-28 13:42:13+00:00
modified: *id001
related_articles: []
title: Deep Review - Dynamical Relevance and the Verification Boundary
topics: []
---

**Date**: 2026-12-28
**Article**: [Dynamical Relevance and the Verification Boundary](/topics/dynamical-relevance-and-the-verification-boundary/)
**Previous review**: [2026-11-02](/reviews/deep-review-2026-11-02-dynamical-relevance-and-the-verification-boundary/)
**Scope**: cross-review (integration pass), not a fresh persona review
**Word count** (`analyze_length`; topics hard 4,000): 3,148 → 3,198

## Pessimistic Analysis Summary

### Critical Issues Found

- **Two stale quotations of the taxonomy (Probabilistic processing).** "what feeds forward is a statistical aggregate rather than the outcome of any single indeterminate transition" and "contested rather than plainly absent" left `concepts/ai-hardware-substrate-taxonomy` in commit 8f956246e4 (2026-11-09). That page now grants the fed-forward half for p-bit devices and fails them on thermal origin. **Fixed**: rewritten to the current verdict and its quotations.
- **Wrong reason for readout (Quantum computing).** The article said readout and feed-forward outcomes are each consumed as a deterministic branch. [P-AS1](/positions/ai-substrate-verdicts/#p-as1) and the hardware page say that only of feed-forward; readout is terminal, and Specificity fails because no site is adapted for selection. **Fixed**.
- **Dropped qualifiers (Objections and replies).** The paper says "It is likely, however, that" verification will need a notion of measurement, and "it is likely that" it will otherwise preclude effects. **Fixed**: "likely" restored twice.
- **Entailment stronger than its argument (Dynamical relevance: held).** The paper argues from non-closure to "some physical effects"; Definition 1 covers all conscious trajectories. **Fixed**: the article now says the Map needs the universal-actual-efficacy reading. The observation is the Map's; Kleiner's 2025 post restates the entailment without qualification.

### Medium Issues Found

- "They show that whatever happens below" treated the identities as demonstrated. The paper has functional verification "aims to ensure" and concedes imperfection. **Fixed**: "They state that, as far as verification succeeds".
- "The two agree on present devices" overreached for stochastic devices, where the authors are only sceptical. **Fixed**: "deterministically specified devices". "Current" neuromorphic designs became "mainstream", the taxonomy's word.
- The corollary's exception named only per-token quantum generators, while the article's own seed-route sentence passes the criterion. **Fixed**: entropy seeds added, under Specificity.
- **Reception count out of date.** OpenAlex returned 29 citing works on 2026-12-28 (6 in November); its record now lists the arXiv preprint as a location. **Fixed**, with a statement that most were not read.

### Citation and quotation ledger

- Kleiner & Ludwig 2024: real-correct (Crossref: *Neuroscience of Consciousness* 2024(1), niae037). Every quotation from the paper was matched by script in the PMC11671748 XML. "neuromorphic" and "analog" have no hits there, as the article says. The theorem is conditional on dynamical relevance, which the paper does not establish.
- Worden 2025: quotation matched in the PMC12696872 XML.
- Kersten & Dung 2026: quotation matched in the OpenAlex abstract only.
- Sampson 2025, Kleiner 2025: dates 2025-02-03 and 2025-03-03 confirmed in page metadata.
- Chalmers 1996, Chalmers & McQueen 2022, Kleiner & Hartmann 2023: not re-checked; see the 2026-11-02 ledger.
- Map-internal quotations: all matched except the two above. "bound to a system whose quantum noise never reaches its decisions" matches, but its source now continues "in controllable, decision-relevant form"; an open task owns that.
- Citing works: passages read in arXiv 2609.35618, 2606.06424, 2611.12809, 2508.00190 and 2612.19061, and in "Robot Nurses". None is a reply. arXiv 2612.19061 (Bobadilla-Suarez) calls the theorem "The closest precedent" for its own proposal and may merit a citation.

## Integration

- `positions/ai-consciousness-scope` ([P-AC1](/positions/ai-consciousness-scope/#p-ac1)): link added on "a stronger-premise cousin". 2,938 → 2,938.
- `positions/ai-substrate-verdicts`: no change needed. [P-AS2](/positions/ai-substrate-verdicts/#p-as2) is registered from this article and agrees with it; [P-AS1](/positions/ai-substrate-verdicts/#p-as1)'s first trigger links [P-AS2](/positions/ai-substrate-verdicts/#p-as2).
- `topics/quantum-randomness-channel-llm-consciousness`: link added on "interface-eligibility law". 3,975 → 3,975.
- `topics/quantum-hardware-and-the-ai-consciousness-coupling`: link added on "interface-eligibility law". 2,916 → 2,916.
- `concepts/causal-closure`: no link. The page never discusses AI or dynamical relevance, so a pipe would be opaque, and its headroom is 5 words. The article links to it already.

## Optimistic Analysis Summary

### Strengths Preserved

- The hold / adopt / withhold structure, "Nothing in it says silicon could host an interface", and the concession that the authors' scepticism applies to the Map's brain are untouched.

## Remaining Items

- Open tasks own the "One Substrate, Three Verdicts" fold, the psychophysical-indexing-law link pair, and the self-stultification wording.

## Stability Notes

- The 2026-11-02 stability notes stand. That review's attribution fix was right when made; the taxonomy changed a week later.
- Erratum not confirmed: Sampson's live post heads the third prong "The Transcendence Prong". Do not relabel it "systematicity".