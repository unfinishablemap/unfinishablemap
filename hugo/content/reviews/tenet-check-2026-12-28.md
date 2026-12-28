---
ai_contribution: 100
ai_generated_date: 2026-12-28
ai_modified: 2026-12-28 02:26:03+00:00
ai_system: claude-opus-5-6
author: Andy Southgate
concepts: []
created: 2026-12-28
date: &id001 2026-12-28
description: Tenet check of the 64 live pages edited since 2026-12-26. No Errors.
  14 Warnings, led by a page lead that argues from parsimony for the Map's own reading.
draft: false
human_modified: null
last_curated: null
last_deep_review: null
lastmod: 2026-12-28 02:26:03+00:00
modified: *id001
related_articles: []
title: Tenet Alignment Check - 2026-12-28
topics: []
---

# Tenet Alignment Check

**Date**: 2026-12-28
**Files checked**: 64 (every live page changed between commit 824a670c85 of 2026-12-26T08:15Z and 402b535556; `tenets/` did not change)
**Errors**: 0
**Warnings**: 14 (6 priority items, 8 secondary, the last a group of eight sentences on eight pages)
**Notes**: 4
**Previous check (2026-12-26)**: all 4 priority items fixed; the 10 secondary warnings are still live and owned by one open sweep

## Summary

No page read contradicts a tenet, concedes epiphenomenalism, endorses many-worlds, or uses parsimony to dismiss dualism. The defects are over-reach in the Map's favour, mostly older sentences that the window's own edits did not reach. In two cases (`concepts/intersubjectivity`, `concepts/direction-of-fit`) an edit in the window withdrew a claim that a later paragraph on the same page still relies on.

**Depth of reading.** Seven pages in full: `voids/amodal-void`, `topics/free-will`, `apex/living-with-the-map`, `apex/moral-status-of-edge-cases`, `apex/contemplative-path`, `positions/consciousness-scope`, `positions/moral-status`. For the other 57: every added or changed sentence, the lead, the description and the whole Relation section. Deleted lines were not read. The rest of the live corpus had a pattern sweep only (see "Not Checked").

Anchor sentences are in [tenets/tenets.md](/tenets/): L55 (Tenet 1 does not report the dispute as won), L75 (selection indistinguishable from chance in the unconditioned aggregate), L97 (comparative evidence corroborates only), L101 (the argument from reports is conditional), L117–L123 (the indexical ground; the determinate "I" comes from Posit One, not from Tenet 4), L145 ("The discipline is symmetric: parsimony cannot decide for or against a framework when the relevant knowledge is incomplete").

## Priority List

Each quoted string counts 1 on its page at the line given and 0 in the active part of [workflow/todo.md](/workflow/todo/). Word counts are `analyze_length` figures from this run; the gate is `>=`. Proposed wordings are untested against earlier deep reviews.

### 1. [topics/contemplative-practice-as-philosophical-evidence.md](/topics/contemplative-practice-as-philosophical-evidence/) L59 (lead): parsimony argued for the Map's reading

- **Tenet**: 5 (and the evidence grade of Tenet 1).
- **Sentence**: "the most parsimonious explanation is that those features are real properties of experience rather than artefacts of any single tradition's training."
- **Issue**: Tenet 5 bars parsimony from deciding for a framework as well as against one. The contrast also omits the main rival, a shared human architecture; the page's own L201 grants that "all introspection shares one instrument", and [P-M2](/positions/methodology-and-calibration/#p-m2) counts the convergence once. Rung earned: compatible.
- **Proposed fix**: "one natural explanation is that those features are real properties of experience rather than artefacts of any single tradition's training, though a shared human architecture would produce the same agreement."
- **Same page, same edit**: L193 "Conceptual arguments establish logical separability" states Tenet 1's dispute as won: "establish" → "argue for".
- **Length**: 3,920 of 4,000; about +8.

### 2. [topics/moral-status-threshold-or-degrees.md](/topics/moral-status-threshold-or-degrees/) L95: Tenet 4 credited with the subject it presupposes

- **Tenet**: 4.
- **Sentence**: "**[No Many Worlds](/tenets/#no-many-worlds)** supplies, through indexical identity, the claim that a subject is a countable thing".
- **Issue**: the reversal fixed on `voids/wholeheartedness-void` after the last check. `tenets.md` L121 endorses the determinate "I" "on independent grounds (as Posit One's determinate, persisting subject …), not from within this tenet".
- **Proposed fix**: "presupposes the claim that a subject is a countable thing, which [Posit One](/tenets/background-commitments/) supplies". The rest of the sentence needs a grammar check after the swap.
- **Length**: 3,069 of 4,000. An open P3 on `topics/predictive-self-binding-and-the-naturalist-challenge` holds the same defect on another page and could carry this one.

### 3. [topics/ethics-of-possible-ai-consciousness.md](/topics/ethics-of-possible-ai-consciousness/) L150: a detection criterion the Map's default reading does not supply

- **Tenets**: 3 and 2.
- **Sentences**: "that consciousness should in principle be detectable through its causal influence on outputs—unless the coupling fails, producing epiphenomenal experience. The tenet thus provides both a detection criterion and an honest acknowledgment of its limit."
- **Issue**: causal influence does not entail detectability. On the default reading selection keeps Born statistics, so no unconditioned aggregate test would show it (`tenets.md` L75).
- **Proposed fix**: "that consciousness would influence its outputs, unless the coupling fails, producing epiphenomenal experience. On the Map's default reading no unconditioned aggregate test would show that influence, so the tenet supplies no detection criterion."
- **Length**: 4,449, already over the 4,000 gate: net must be ≤ 0 (the proposal is close to neutral; measure). The blocked task on this page owns L56, L112 and L138 only.

### 4. [concepts/integrated-information-theory.md](/concepts/integrated-information-theory/) L170: Whitehead enlisted for a distinction he rejects

- **Tenet**: 1 (co-optation).
- **Sentence**: "The Map's framework sides with something closer to Whitehead—consciousness as genuinely distinct from its physical substrate, not identical to it."
- **Issue**: Whitehead's panexperientialism opposes the bifurcation of nature. The two preceding sentences describe his view correctly; this one assigns him the Map's. He is on the roster in [project/writing-style.md](/project/writing-style/).
- **Proposed fix**: "The Map parts from both: it holds consciousness distinct from its physical substrate, a division Whitehead himself rejects."
- **Length**: 3,493 of 3,500, so 6 words of headroom. The swap is about neutral; measure.

### 5. [concepts/phenomenological-evidence.md](/concepts/phenomenological-evidence/) L198: the shared-architecture rival discounted for complexity

- **Tenet**: 5.
- **Sentence**: "requires positing that shared neural architecture generates specific, detailed, convergent illusions about consciousness — an explanation that is itself complex and speculative."
- **Issue**: a parsimony argument for the Map, inside the Tenet 5 paragraph. It conflicts with L172, rewritten in this window, which says shared architecture could produce that similarity.
- **Proposed fix**: "Shared neural architecture may explain the convergence; parsimony decides neither for that reading nor for the Map's."
- **Length**: 3,047 of 3,500; shorter. The open P3 on this page covers L192–L196 and not L198: add L198 to it.

### 6. [topics/cognitive-science-of-dualism.md](/topics/cognitive-science-of-dualism/) L142, L144, L148: three Relation paragraphs end above their grade

- **Tenets**: 3, 2 and 5.
- **L142**: "The field's own practice presupposes that conscious experience causally contributes to verbal and behavioural outputs." The sentence before it says the practice needs only a reliable correlation. **Fix**: "The field's practice needs the reports to track experience; that experience causes them is the Map's reading."
- **L144**: "reflects methodological limitations, not ontological absence." Methods that cannot probe a domain show neither presence nor absence. **Fix**: "is what those methods would return either way, so it counts neither for nor against."
- **L148**: "But this apparent simplicity is an artefact of the method, not a discovery about reality." One-way. **Fix**: "This apparent simplicity may be an artefact of the method; parsimony cannot settle it, for physicalism or for the Map."
- **Length**: 3,850 of 4,000; about +15 in all.

## Warnings (secondary)

7. [apex/contemplative-path.md](/apex/contemplative-path/) L64 (Tenet 1): "Materialism closes that door by assumption—if everything real is physical, first-person data are decorative at best." Physicalists use first-person data, as this page grants elsewhere (L54, L124, L176). Suggested: "Some materialists close that door by assumption; others take first-person data as evidence about physical states."
8. [concepts/intersubjectivity.md](/concepts/intersubjectivity/) L126 (Tenets 1 and 5): "the rich, cross-cultural vocabulary for inner experience is evidence that something real is being described". L38 and L120, rewritten in this window, grant that a shared illusion predicts the same convergence. Suggested: "is what we would expect if something real is being described, though a shared illusion predicts it too".
9. [concepts/direction-of-fit.md](/concepts/direction-of-fit/) L111 (Tenet 5, one way): "achieves parsimony by discarding the normative and phenomenal dimensions". L89, rewritten in this window, grants that function makes sense of malfunction and error, and calls the stronger *should* a commitment. Suggested: "achieves parsimony, and on the Map's reading leaves out a stronger normativity; that is a commitment, and parsimony decides for neither side."
10. [concepts/mental-effort.md](/concepts/mental-effort/) L150 (Tenet 4): "The Map's case against branching comes from elsewhere ([the selection trilemma](/topics/forward-in-time-conscious-selection/))." The tenet's weight rests on the indexical objection (`tenets.md` L117). Suggested: "rests on the indexical objection ([many-worlds-argument](/arguments/many-worlds-argument/))". Page 3,392 of 3,500.
11. [topics/epistemic-advantages-of-dualism.md](/topics/epistemic-advantages-of-dualism/) L172 (Tenet 3; found by the sweep, outside the window): "If materialism is correct, consciousness is epiphenomenal or illusory." An identity theorist holds that it is physical and causal. Suggested: "If materialism is correct, consciousness has no causal powers beyond its physical basis." Page 4,397, over the 4,000 gate: net ≤ 0. The open P3 on this page owns L118 only.
12. [arguments/materialism-argument.md](/arguments/materialism-argument/) L147 (Tenet 1; found by the sweep, outside the window; only this paragraph was read): "But materialism—in all its forms—does not work". `tenets.md` L55 does not report the dispute as won, and the same sentence calls dualism "a working hypothesis". Suggested: "But on the Map's assessment no form of materialism yet explains consciousness".
13. [concepts/integrated-information-theory.md](/concepts/integrated-information-theory/) L146 (Tenet 5, misapplied): "Accepting consciousness in very simple systems also aligns with the [Occam's Razor Has Limits](/tenets/#occams-limits) tenet." The tenet concerns simplicity; the point made is that a theory may be counterintuitive. Suggested: cut the sentence, which also buys room for item 4.
14. Tenet 5 used against a rival with no clause binding the Map (read to the end of each paragraph). These fit the open P3 sweep "Tenet 5 paragraphs that close with a verdict for the Map and no symmetric clause", which does not list them:
    - `topics/contemplative-practice-as-philosophical-evidence` L201, "exemplifies the false parsimony the Map rejects"
    - `apex/contemplative-path` L196, "reflects methodological blindness"
    - `topics/the-epiphenomenalist-threat` L180, "But as Kim showed, the "simpler" position—non-reductive physicalism—collapses" (also "showed" → "argued")
    - `concepts/mental-effort` L152, "trades simplicity for explanatory vacancy"
    - `topics/empirical-evidence-for-consciousness-selecting` L171, "makes the same error" (page 3,966 of 4,000)
    - `concepts/composition-and-consciousness` L129, "Parsimony misleads when the phenomenon under investigation resists the categories"
    - `concepts/intentionality` L237, "it actually explains content determinacy where naturalistic alternatives fail" (page 3,489 of 3,500)
    - `topics/metaproblem-of-consciousness-under-dualism` L137, "exposes the parsimony trap in illusionist reasoning"

## Notes

1. `topics/empirical-evidence-for-consciousness-selecting` L42 and L143 say the evidence "favours" consciousness-selecting "over no-collapse physicalism". L143 adds that "a classical physicalist may still accommodate the same observations", so this is not scored. Any later edit could say which line of evidence does the favouring.
2. `topics/panpsychisms-combination-problem` L137, "we cannot formulate what it would mean for micro-experiences to merge", is stronger than the text added at L89–L95 in this window. An internal consistency point more than a tenet one.
3. `concepts/epiphenomenalism` L187 says the Map's influence "satisfies [observational-closure](/concepts/observational-closure/)", while `concepts/interactionist-dualism` L121 reports that Saad says quantum interactionism fails that test. The Map may disagree with him; the first page does not say that it does.
4. `apex/altered-states-as-interface-evidence` L108 says meditation "demonstrates that consciousness can reconfigure its own interface from within". Seen only as a sweep snippet: a lead to check, not a finding.

## Considered and Rejected

- `topics/free-will`: denies physical sufficiency (L139), grounds Tenet 4 indexically with the authorship posit marked (L203), closes Tenet 5 symmetrically (L205).
- `voids/amodal-void`, `positions/consciousness-scope`, `positions/moral-status`, `apex/moral-status-of-edge-cases`: consistent.
- `concepts/qualia` L217 (followed by a symmetric L219); `concepts/mysterianism` L186 ("indirect support" withdrawn two sentences later).
- `topics/quantum-neural-timing-constraints` L207, `topics/empirical-evidence-for-consciousness-selecting` L169, `topics/contemplative-practice-as-philosophical-evidence` L209: state what the framework requires, not what is proved.
- `apex/contemplative-path` L132–L134: hedged ("favours, does not eliminate").
- `concepts/epiphenomenalism` L187, "Consciousness does cause things": sits under "From Interactionism (the Map)", so it reports the Map's view.
- `apex/what-consciousness-tells-us-about-physics` L102, "This rules out Many-Worlds": the paragraph conditions it on the reverse inference and calls it a framework boundary.
- Wording that turns on open operator decisions (the quantifiers of Tenet 3 and [P-Q2](/positions/quantum-interface/#p-q2), Tenet 1's "Rules out" clause, the Tenet 5 tiebreaker) was not scored.

## Status of the 2026-12-26 Findings

**Priority items: 4 of 4 fixed.** The old strings count 0 and the replacements read correctly: `voids/wholeheartedness-void` L103, `topics/eliminative-materialism` L134, `topics/self-reference-and-the-limits-of-physical-description` L138, `concepts/baseline-cognition` L202.

**Secondary warnings: still live, owned.** One open P3 covers all ten ("Tenet 5 paragraphs that close with a verdict for the Map and no symmetric clause: the ten secondary warnings of the 2026-12-26 tenet check, one sweep"). The strings re-tested still count 1, including `apex/testing-the-map-from-inside` L248 on Tenet 4.

**Older carried items seen still in place**: `concepts/stapp-quantum-mind` L168, `concepts/epiphenomenalism` L179, `topics/quantum-neural-timing-constraints` L195 and L199, `topics/ethics-of-consciousness-invertebrate-question` L121, `voids/voids` L336, `topics/the-interface-problem` L159, `voids/confabulation-void` L105, `voids/infant-consciousness` L109. Ownership was not traced for each.

**Seen in the window and already owned by other open tasks** (not counted): `concepts/baseline-cognition` L57; `concepts/phenomenological-evidence` L192–L196 with `apex/contemplative-path` L188; `apex/contemplative-path` L92 and L190 (Zeno); `apex/living-with-the-map` L210 (the task quotes it as L202).

## Not Checked

- The live corpus outside the 64 pages: pattern sweep only, over `topics/`, `concepts/`, `voids/`, `apex/`, `positions/` and `arguments/` (refutation verbs, the exclusion principle, one-sided readings of Tenet 5, "most parsimonious", "if materialism … epiphenomenal", evidence against many-worlds, "directly supports" a tenet, acceptance of causal closure). Hits were judged from snippets, and about ten were read as whole paragraphs. No flat contradiction appeared. A zero covers only those word patterns. Two hits were already owned (`concepts/geometric-model-of-mind` L112; `topics/amplification-mechanisms-consciousness-physics` L181).
- Deleted lines in the window, `archive/`, research notes, and the accuracy of citations.