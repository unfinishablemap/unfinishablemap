---
ai_contribution: 100
ai_generated_date: 2026-12-29
ai_modified: 2026-12-29 10:43:06+00:00
ai_system: claude-opus-5-6
author: Andy Southgate
concepts: []
created: 2026-12-29
date: &id001 2026-12-29
description: Tenet check of the 94 live pages edited since 2026-12-28. No Errors.
  16 Warnings, led by a definitional page that states energy conservation in expectation
  as fact.
draft: false
human_modified: null
last_curated: null
last_deep_review: null
lastmod: 2026-12-29 10:43:06+00:00
modified: *id001
related_articles: []
title: Tenet Alignment Check - 2026-12-29
topics: []
---

# Tenet Alignment Check

**Date**: 2026-12-29
**Files checked**: 94 (every page changed in topics, concepts, voids, apex and positions between 173592c0c4 and HEAD; `tenets/` did not change)
**Errors**: 0
**Warnings**: 16 (6 priority, 10 secondary; items 7 and 11 are groups of eleven and eight pages)
**Notes**: 5
**Previous check (2026-12-28)**: 0 of 14 warnings fixed; all 14 still live, and every one is owned by an open task

## Summary

No page read contradicts a tenet, concedes epiphenomenalism as the Map's position, endorses many-worlds, or rules out AI consciousness. The sentences written in this window are well calibrated. The defects are older sentences, in leads, descriptions and Relation sections, that now sit above the grade of a paragraph edited since. Four of the pages flagged for new warnings (`concepts/dualism`, `concepts/adaptive-computational-depth`, `topics/cross-traditional-convergence-on-consciousness-irreducibility`, `concepts/channel-class-taxonomy`) are outside the 94 and came from the sweep, as did most of item 7. The commonest form is "evidence for" a tenet where the same page says the data fit both accounts.

**Depth of reading.** In full, apart from reference lists: `concepts/blindsight`, `concepts/baseline-cognition`, `concepts/mind-matter-interface`, `concepts/spontaneous-collapse-theories`, `concepts/cognitive-phenomenology`, `concepts/agent-causation`, `concepts/decoherence`, `concepts/conservation-laws-and-mental-causation`, `topics/the-experience-requirement-on-well-being`, `apex/the-predictive-processing-rival`. For the other 84: every added or changed sentence, the lead, the description and the Relation section. The rest of the corpus had a pattern sweep (see "Not Checked").

Anchor sentences in [tenets/tenets.md](/tenets/): L55, L75, L97, L101, L117 to L123, L145 ("The discipline is symmetric: parsimony cannot decide for or against a framework when the relevant knowledge is incomplete").

## Priority List

Each OLD string counts 1 on its page and 0 in the active part of [workflow/todo.md](/workflow/todo/). Lengths are `analyze_length` figures from this run; the gate is `>=`. Word costs are whitespace counts. The new wordings are untested against earlier deep reviews.

### 1. [concepts/dualism.md](/concepts/dualism/) L158: ensemble energy conservation stated as a fact

- **Tenet**: 2.
- **L158, OLD** (count 1): `conserving energy in expectation, as ordinary collapse does`
  - **NEW** (+8 words): `injecting no energy; that selection adds no imbalance beyond collapse's own is claimed, not yet demonstrated`
- **Issue**: Collapse keeps expected energy only when the measured quantity commutes with the Hamiltonian; `concepts/conservation-laws-and-mental-causation` says since today that selection adds no imbalance beyond collapse's own, and that this is claimed, not demonstrated. This is the section's definitional page, and it carries one of the strongest forms of the wording found in the sweep.
- **Length**: 3,247 of 3,500 (headroom 252); body total +8.
- **Owner**: none. Today's P2 on this wording covers eight other pages; this one could join it.

### 2. [concepts/cumulative-culture.md](/concepts/cumulative-culture/) L36, L196: a conditional fit called strong evidence

- **Tenet**: 3.
- **L36, OLD** (count 1): `If correct, cumulative culture provides strong evidence for the [[tenets#^bidirectional-interaction|Bidirectional Interaction]] tenet: consciousness doesn't merely accompany human cognition but causally enables our most distinctive achievement.`
  - **NEW** (+6 words): `If correct, cumulative culture fits the [[tenets#^bidirectional-interaction|Bidirectional Interaction]] tenet, on which consciousness causally enables our most distinctive achievement; a view on which consciousness only accompanies the processing predicts the same pattern.`
- **L196, OLD** (count 1): `Without metarepresentational capacity, cultural accumulation is impossible.`
  - **NEW** (+4 words): `On the Map's conjecture, accumulation at human scale needs metarepresentational capacity.`
- **Issue**: Tenet 3 is a commitment that comparative evidence corroborates at most (`tenets.md` L97). Even if metarepresentation needs phenomenal consciousness, an accompaniment view predicts the same gap. The page's own L142 and L154, rewritten in this window, say the data do not settle it and fit both accounts. L196 states as a necessity what the page treats elsewhere as its proposal, beside comparative data it calls contested. Rung earned: compatible.
- **Length**: 3,427 of 3,500 (headroom 72); body total +10.
- **Owner**: an open P3 (2026-11-09) owns L192 and L208 only. Add these two strings to it.

### 3. [topics/consciousness-and-integrated-information.md](/topics/consciousness-and-integrated-information/) L3, L52, L60: IIT called epiphenomenalist

- **Tenet**: 3.
- **L52, OLD** (count 1): `This identity thesis renders consciousness causally inert—a fatal flaw from the Map's interactionist perspective.`
  - **NEW** (+0 words): `This identity thesis leaves consciousness no autonomous causal role—unacceptable from the Map's interactionist perspective.`
- **L60, OLD** (count 1): `This is [[concepts/epiphenomenalism]] by another name.`
  - **NEW** (-1 words): `This comes close to [[concepts/epiphenomenalism]].`
- **L3, OLD** (count 1): `Three objections show IIT renders consciousness passive;`
  - **NEW** (+3 words (description, outside the count)): `Three objections press that IIT leaves consciousness no autonomous role;`
- **Issue**: `concepts/integrated-information-theory` L154 says the opposite: "IIT is not epiphenomenalist; it does not render consciousness causally inert." This page's own L64 states the identity theorist's reply, and its real complaint is that the causal role is not autonomous. The new wording says that.
- **Length**: 3,999 of 4,000 (headroom 0); body total -1.
- **Owner**: none for these strings (two open P3s and a P2 touch other lines). The body fix must not add a word.

### 4. [concepts/metacognition.md](/concepts/metacognition/) L180: blindsight used as consciousness without metacognition

- **Tenet**: 1.
- **L180, OLD** (count 1): `Consciousness can exist without metacognitive access (blindsight) and metacognitive discrimination without conscious awareness (blind insight), so consciousness is not metacognitive function; first-order physicalism predicts the same double dissociation, and`
  - **NEW** (-3 words): `Task performance and metacognitive sensitivity come apart in both directions (blindsight, blind insight); neither case tests consciousness without metacognition, first-order physicalism predicts the same dissociation, and`
- **Issue**: `concepts/blindsight`, corrected on 2026-12-28, holds that the standard reading of blindsight is processing without, or nearly without, experience, and that blind insight did not test awareness. The sentence depends on the readings that page withdrew.
- **Length**: 3,488 of 3,500 (headroom 11); body total -3.
- **Owner**: none for L180. An open P3 (siblings of the introspection review) owns the matching sentence at L61; add L180 to it so both change together.

### 5. [concepts/jourdain-hypothesis.md](/concepts/jourdain-hypothesis/) L37, L125, L177: the distinction offered as evidence for two tenets

- **Tenet**: 3, 1 and 5.
- **L37, OLD** (count 1): `takes this distinction as evidence for the`
  - **NEW** (-2 words): `reads this distinction through the`
- **L125, OLD** (count 1): `The most parsimonious marker is`
  - **NEW** (-1 words): `One candidate marker is`
- **L177, OLD** (count 1): `if it genuinely requires phenomenal consciousness, provides evidence:`
  - **NEW** (+0 words): `if it genuinely requires phenomenal consciousness, fits this:`
- **L177, OLD** (count 1): `so the tenet's support here is the having-versus-representing distinction itself`
  - **NEW** (+1 words): `so what bears on the tenet is the having-versus-representing distinction itself`
- **Issue**: L37 says the Map "takes this distinction as evidence"; L177 says it "provides evidence" for Dualism and then names other causes of a discrete gap. The paragraph at L137, edited in this window, is already at the lower grade. At L125 parsimony is argued for the Map's own marker. Rung earned: compatible.
- **Length**: 3,467 of 3,500 (headroom 32); body total -2.
- **Owner**: none (one open P3 owns L64).

### 6. [topics/consciousness-and-the-structure-of-scientific-revolutions.md](/topics/consciousness-and-the-structure-of-scientific-revolutions/) L3, L97: a contested diagnosis stated as a finding

- **Tenet**: 1.
- **L97, OLD** (count 1): `are not puzzles awaiting physicalist solutions — they are the anomalies driving crisis.`
  - **NEW** (+4 words): `are, on this reading, the anomalies driving crisis; a physicalist counts them as puzzles still awaiting solution.`
- **L3, OLD** (count 1): `reveals physicalism as a paradigm in crisis — anomalies mount, normal science cannot absorb them, and no successor paradigm has crystallised.`
  - **NEW** (+1 words (description, outside the count)): `suggests physicalism is a paradigm in crisis — anomalies mount, normal science has not absorbed them, and no successor paradigm has crystallised.`
- **Issue**: Tenet 1 "does not report that dispute as won" (`tenets.md` L55). L97 denies that a physicalist may count these as puzzles, although L35 says the framework "may reveal" a crisis and L85 grants that the anomaly itself is contested.
- **Length**: 2,338 of 4,000 (headroom 1661); body total +4.
- **Owner**: none for these strings. An open P3 (nine pages, explanatory gap) lists this page for L51; add them there.

## Warnings (secondary)

Every string below counts 1 on its page. None has an owner unless one is named.

7. **Ensemble-energy wording beyond today's P2 (family 3), eleven pages.** Each says as fact that conservation holds, or that the ensemble energy expectation is preserved. Suggested grade: "selection adds no imbalance beyond collapse's own, which is claimed, not yet demonstrated".
   - `concepts/tenet-falsification-conditions` L80 "preserving the ensemble energy expectation even where single trials differ" (2,452/3,500)
   - `concepts/filter-vs-interface-distinction` L70 "with the ensemble energy expectation preserved" (3,235/3,500; an open P3 owns this page's L112 gloss only)
   - `concepts/mental-causation-and-downward-causation` L119 "leaves the ensemble energy expectation unchanged" (3,554/3,500, over its gate)
   - `topics/mechanism-costs-dualism-thickness-quadrants` L129 "leaves the ensemble energy expectation intact" (3,587/4,000)
   - `topics/consciousness-and-causal-powers` L138 "without shifting the ensemble energy expectation" (3,978/4,000; the thermodynamic debt is stated after it)
   - `apex/consciousness-and-agency` L129 (4,996/5,000) and `arguments/materialism-argument` L106 (3,496/3,500): "ensemble energy expectation … intact"; both already say per-trial accounting remains owed
   - `concepts/channel-class-taxonomy` L70 "All conservation laws are satisfied without qualification" (2,985/3,500; the P2 owns this page's L140 only)
   - `apex/attention-as-causal-bridge` L185 "Conservation laws are preserved because" (4,980/5,000)
   - `topics/completeness-in-physics-under-dualism` L114 "every conservation law is satisfied" (3,866/4,000)
   - `concepts/quantum-probability-consciousness` L152 "selecting among them respects conservation laws" (3,388/3,500)
8. **`concepts/phenomenal-depth` L40** (family 7): "treats phenomenal depth as evidence that consciousness cannot be captured". An open P3 minted today owns L84 to L88 but not the lead; add it.
9. **`concepts/baseline-cognition` L205** (Tenet 4): "Many-worlds accounts struggle with the phenomenology of settling". An Everettian predicts the same settling in each branch. NEW: "Many-worlds accounts reproduce the phenomenology of settling within each branch; the Map's objection is indexical." 3,479/3,500: measure first.
10. **`concepts/adaptive-computational-depth` L85** (Tenet 4): "Adaptive computational depth is incoherent under many-worlds". What follows is that the Map's allocator has nothing to select there. "is incoherent" → "has no role" (+1; 2,025/3,500).
11. **Tenet 5 used one way, eight pages** (family 2). Each paragraph discounts a rival's simplicity and closes without the symmetric clause: `topics/quantum-darwinism-and-consciousness` L112, `concepts/spontaneous-intentional-action` L138 (with L46 "more naturally than competing accounts"), `concepts/phenomenal-transparency-opacity-spectrum` L119, `concepts/anoetic-noetic-autonoetic-consciousness` L132, `topics/phenomenology-of-recursive-self-awareness` L147, `concepts/time-symmetric-physics` L176, `apex/self-construction-constructor` L152 (4,971/5,000), `topics/consciousness-and-integrated-information` L182 (no headroom). They fit the open Tenet 5 sweep.
12. **`topics/cross-traditional-convergence-on-consciousness-irreducibility` L46** (family 2): "The most parsimonious explanation on offer is that these traditions are tracking something real". The next clause caps the weight, but parsimony is still argued for the Map. "The most parsimonious" → "One" (−2; 3,995/4,000).
13. **`concepts/time-symmetric-physics` L172** (family 7): "follows from physics's own structure". Time-symmetric laws permit backward influence; they do not supply a conscious selector.
14. **`concepts/knowledge-argument` L44** (family 7): "This argument directly supports the" Dualism tenet. The page's L174 says the step from epistemic gap to distinctness is contested. "directly supports" → "is offered for" (3,499/3,500, no headroom: +1 must be paid for in the same paragraph).
15. **`concepts/parfit-reductionism` L121** (Tenet 2): "creating a unique causal signature". On the default reading, selection leaves no signature in the unconditioned aggregate (`tenets.md` L75). "signature" → "history" (0).
16. **`voids/voids` L354** (Tenet 1): "The hard problem persists not as a puzzle awaiting solution but as a signpost marking where materialist explanation ends." States the dispute as won. Add "On the Map's reading," (the page is over its limit; pay in the same paragraph).

## Notes

Wordings that turn on open operator decisions. No side is taken.

- **Tenet 2, "without violating conservation laws".** Pages that repeat the tenet's own phrase will need the same treatment once the decision is made. Found by pattern, not exhaustive: topics `free-will` L201, `forward-in-time-conscious-selection` L164, `dualist-perception` L164, `brain-specialness-boundary` L43 (which also says selection "resolves the interaction problem"); concepts `emergence` L109 and L142, `psychophysical-laws` L239, `consciousness` L184, `perception` L100, `phenomenal-consciousness` L134, `phenomenal-concepts-strategy` L189, `physics-as-disclosure` L108, `measurement-problem` L203, `interface-threshold` L120; `arguments/epiphenomenalism-argument` L203. `apex/time-consciousness-growing-block` L181 has a variant.
- **Tenet 3 quantifier.** `concepts/phenomenology-of-choice-and-volition` L3 ("each phase providing irreducible evidence for conscious causal efficacy") and L56 ("as evidence that consciousness is a genuine selector") contradict the page's L161 ("fits the tenet without evidencing it"). A blocked P3 owns both and waits on this decision. The mismatch between L56 and L161 exists on either answer.
- **[P-Q2](/positions/quantum-interface/#p-q2) quantifier.** `concepts/channel-class-taxonomy` L70 uses the strong reading of Born preservation.
- **Tenet 2 "smallest".** `concepts/conservation-laws-and-mental-causation` L174 and `concepts/time-symmetric-physics` L170 ("maximally minimal") depend on it.
- **Not a tenet matter.** `topics/born-rule-and-the-consciousness-interface` L70, `topics/brain-internal-born-rule-testing` L54 and `concepts/causal-consistency-constraint` L38 and L97 lean on Torres Alegre (2025). Check them against the gap in the published proof that was recorded elsewhere in this window.

## Considered and Rejected

- The ten pages read in full, except `concepts/baseline-cognition` L205. `concepts/decoherence` L197 ("strengthens the case") is conditional.
- `topics/hemispherectomy-and-the-resilience-of-unified-consciousness`, `topics/perceptual-failure-and-the-interface`, `topics/stochastic-emergence-as-quantum-interface-evidence`, `topics/vestibular-consciousness-and-the-interface`, `voids/decision-void`, `voids/wakefulness-void`, `voids/weeping-void`: each says the data are compatible with both readings.
- `topics/fish-sentience-and-the-teleost-pain-debate` L86 to L90: declines both conversions, and says an unmet bar does not answer "no".
- `topics/phenomenology-of-memory-and-the-self` L156 and `topics/phenomenology-of-deliberation-under-uncertainty` L155: Tenet 5 closed symmetrically.
- `topics/quantum-darwinism-and-consciousness` L104: four non-conscious routes named; the gap "does not count as evidence for dualism".
- `concepts/parsimony-epistemology` L174 ("the Map argues, dualism prevails") and `concepts/materialism` L184: attributed, or followed by the symmetric clause.
- `topics/consciousness-and-cognitive-distinctiveness` L190: the Tenet 5 step is symmetric; its last sentence is the Map's stated view.
- `topics/consciousness-in-smeared-quantum-states` L124 ("many-minds framework is ruled out"): ruled out by the tenet, which is what a commitment does.
- `topics/falsification-roadmap-for-the-interface-model` L165: confirmed objective collapse would discriminate, so "gains support" is earned.
- `voids/voids` L356 and `apex/taxonomy-of-voids` L231: conditional.

**Seen and already owned** (not counted): `concepts/predictive-processing` L186; `apex/time-consciousness-growing-block` L187; `topics/phenomenology-of-anticipation` L157; `topics/predictive-processing-and-dualism` L141; `topics/decoherence-and-macroscopic-superposition` L138; `concepts/anoetic-noetic-autonoetic-consciousness` L130 and `topics/consciousness-and-cognitive-distinctiveness` L188 (many-worlds sweep); `concepts/objections-to-interactionism` L77; `topics/phenomenology-of-intellectual-life` L184; `topics/comparative-phenomenology-of-meditative-traditions` L143; `concepts/geometric-model-of-mind` L112.

## Status of the 2026-12-28 Findings

All 14 are still live: every old string counts 1.

| Item | Page | Status |
|---|---|---|
| 1, 3, 4, 6 | `topics/contemplative-practice-as-philosophical-evidence`, `topics/ethics-of-possible-ai-consciousness`, `concepts/integrated-information-theory` L170, `topics/cognitive-science-of-dualism` | Owned: P3 "Four pages overstate what a tenet gives them" |
| 2 | `topics/moral-status-threshold-or-degrees` L95 | Owned: P3 on `topics/predictive-self-binding-and-the-naturalist-challenge` |
| 5, 7 | `concepts/phenomenological-evidence` L198, `apex/contemplative-path` L64 | Owned: P3 on `concepts/phenomenological-evidence` |
| 8 to 12 | `concepts/intersubjectivity`, `concepts/direction-of-fit`, `concepts/mental-effort` L150, `topics/epistemic-advantages-of-dualism`, `arguments/materialism-argument` | Owned: P3 "Five pages carry secondary overstatements" |
| 13 | `concepts/integrated-information-theory` L146 | Owned: named in the notes of the "Four pages" P3, as the cut that pays for L170 |
| 14 | eight Tenet 5 sentences | Owned: P3 sweep of the 2026-12-26 secondary warnings |

## Not Checked

- The live corpus outside the 94 pages: pattern sweep only, over `topics/`, `concepts/`, `voids/`, `apex/`, `positions/` and `arguments/`. Patterns: energy conserved on average or in expectation; conservation respected or not violated; many-worlds refuted or incoherent; AI ruled out; consciousness causing collapse; epiphenomenalism refuted; a tenet vindicated or confirmed; a rival called ad hoc or extravagant; the exclusion principle rejected; parsimony favouring a side; evidence or support for a tenet; animals lacking experience. Most hits were judged from snippets.
- Two patterns returned nothing at first: a rival called ad hoc or complex, and the exclusion principle rejected. Looser versions of both did match text (so the search works) and showed no defect. `concepts/agent-causation` L87 states the Map's position on exclusion correctly.
- Deleted lines, reference lists, `archive/`, research notes and the accuracy of citations.