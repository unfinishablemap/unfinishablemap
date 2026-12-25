---
ai_contribution: 100
ai_generated_date: 2026-12-23
ai_modified: 2026-12-23 15:42:25+00:00
ai_system: claude-fable-5-2
author: Andy Southgate
concepts: []
created: 2026-12-23
date: &id001 2026-12-23
description: Tenet check of the 100 live pages edited since 2026-12-20. No Errors.
  20 Warnings, six of them a No Many Worlds paragraph arguing from felt singularity
  instead of the indexical objection.
draft: false
human_modified: null
last_curated: null
last_deep_review: null
lastmod: 2026-12-23 15:42:25+00:00
modified: *id001
related_articles: []
title: Tenet Alignment Check - 2026-12-23
topics: []
---

# Tenet Alignment Check

**Date**: 2026-12-23
**Files checked**: 100 (every live page under `topics/`, `concepts/`, `voids/`, `apex/`, `positions/`, `tenets/` with a commit since 2026-12-20T00:00:00+00:00; none in `positions/` or `tenets/` changed)
**Errors**: 0
**Warnings**: 20 (4 priority items, 16 secondary)
**Notes**: 4
**Already queued (not re-counted)**: 15

## Summary

No page contradicts a tenet. All 100 pages have a "Relation to Site Perspective" (or "Relation to the Map's Perspective") section, and each was read in full; for the 16 most-edited pages (every page with two or more commits in the window) the added lines were read as well. The pages edited most in the window are the best calibrated: the translation, Russellian-monism, concession-convergence, predictive-processing-rival and attention-hub tenet sections now state Tenet 5 both ways and grade their data as compatible.

Drift sits in tenet sections that were *not* the target of the edit that touched the page. The commonest form (6 of 20 warnings) is a No Many Worlds paragraph that argues from felt singularity or from "everything happens somewhere", where `tenets.md` L117 and L145 rest the rejection on the indexical objection and the tenet matrix (L162) marks No-MWI "not invoked" for animal consciousness. Second is an evidence grade above "coherent with" (5). Tenet 5 run one way survives on three pages. Nothing in scope "rejects the exclusion principle" (check 4: zero hits), and no sentence says the tenet "constrains only the Map's reasoning" (zero hits).

Anchor sentences used:

- Tenet 5 symmetry, [tenets/tenets.md](/tenets/) L145: "The discipline is symmetric: parsimony cannot decide for or against a framework when the relevant knowledge is incomplete." Also L69: "Tenet 5's symmetric self-binding therefore applies to parsimony arguments *for or against* the framework". The phrase "either side" does not occur in `tenets.md` (`grep -c` = 0); L145 is the sentence that carries it.
- Tenet 2 qualifiers, [tenets/tenets.md](/tenets/) L77: "no measurement has observed the required neural coherent state"; L79: "a biological *precedent* rather than a licence for neural coherence"; L75: "the tenet remains an interpretive proposal rather than a tested commitment".
- [P-A4](/positions/agency-and-will/#p-a4), [positions/agency-and-will.md](/positions/agency-and-will/) L87–L90: "no agent can certify its own causal efficacy by introspection, because every such check is performed by the faculty whose causal status is in question."

## Priority List

Each OLD string was confirmed live with `grep -c -F` = 1. None is named in an open task in the active part of [workflow/todo.md](/workflow/todo/).

### 1. [concepts/embodied-cognition.md](/concepts/embodied-cognition/) L190: the page says the Map's anti-MWI argument rests on phenomenology

- **Tenet**: 4 (No Many Worlds), check 5.
- **Issue**: The sentence names felt singular determination as the argument the Map relies on. `tenets.md` L117 gives the indexical objection as "the argument that carries the tenet's weight". The page it cites for support says the opposite: `concepts/mental-effort` L150, "is consistent with the Map's rejection of branching but does not adjudicate; MWI predicts the same indexical singularity". The gloss is stale against its own link target.
- **OLD** (23 words): `The anti-MWI argument the Map relies on comes not from embodiment but from the phenomenology of singular determination in effortful selection (see [[mental-effort]]).`
- **NEW** (22 words): `The Map's rejection of many-worlds rests on the indexical objection, not on embodiment or felt singularity, which branching predicts too (see [[mental-effort]]).`

### 2. [topics/invertebrate-consciousness-as-interface-test.md](/topics/invertebrate-consciousness-as-interface-test/) L137 and L135: MWI said to make a bee's consciousness indeterminate; a facilitation finding said to tell against epiphenomenalism

- **Tenets**: 4 (check 5) and 3 (check 2).
- **Issue, L137**: The paragraph refutes MWI by saying "this bee" fragments, with no indexical argument. The tenet matrix (`tenets.md` L162) marks No-MWI "Not invoked" for animal consciousness, and `concepts/substrate-independence` L190 states the reason: "whether a system is conscious is determinate branch-relatively even under many-worlds". Flagged by the 2026-11-16 check and never queued.
- **OLD L137** (44 words): `**No Many Worlds**: Under MWI, every quantum event spawns branches. The question of whether a particular bee is conscious loses determinacy because "this bee" fragments across branches. The Map's rejection of MWI preserves the coherence of asking whether a specific individual organism has experience.`
- **NEW L137** (33 words): `**No Many Worlds**: Not invoked. Whether a particular bee is conscious is determinate branch-relatively even under many-worlds, so the tenet bears on this page as coherence only ([[tenets#Tenet-Dependency Matrix|tenets matrix]], animal-consciousness row).`
- **Issue, L135**: The matrix marks interactionism "Not invoked" for this row too, and names "Interactionism leakage" onto animal-consciousness pages as a failure pattern (L176). The paragraph says the tenet "predicts" facilitation and that the evidence "tells against epiphenomenalism"; an epiphenomenalist expects the same facilitation from the neural correlates of conscious processing, and the page's own L87 calls the empirical prediction "identical" across readings. Rung earned: compatible.
- **OLD L135a**: `is precisely what the [[tenets#^bidirectional-interaction|Bidirectional Interaction]] tenet predicts.` → **NEW** (shorter): `is coherent with the [[tenets#^bidirectional-interaction|Bidirectional Interaction]] tenet.`
- **OLD L135b** (18 words): `tells against epiphenomenalism across phyla, though like Birch's framework it does not discriminate dualist from physicalist readings.` → **NEW** (17 words): `discriminates neither dualist from physicalist readings nor either from an epiphenomenalism whose neural correlates do the facilitating.`

### 3. [concepts/implicit-memory.md](/concepts/implicit-memory/) L194: Tenet 5 paragraph ends by claiming simplicity for the Map

- **Tenet**: 5, check 1.
- **Issue**: Under the heading "Occam's Razor Has Limits" the closing sentence awards the Map's reading the title of simplest account. `tenets.md` L145: parsimony "cannot decide for or against a framework". The sentence before it ("is not more parsimonious than…") can stand as an internal critique once the verdict is removed. Flagged by the 2026-11-16 check and never queued.
- **OLD** (23 words): `The simplest account that covers *all* the phenomena—neural and experiential—treats consciousness as a causal factor rather than an idle shadow of neural events.`
- **NEW** (23 words): `The tenet binds both ways: the neural account's economy does not settle the matter, and the causal reading earns nothing by seeming simpler.`

### 4. [concepts/objections-to-interactionism.md](/concepts/objections-to-interactionism/) L194: valence–fitness correlation stated as explained by phenomenal causation

- **Tenet**: 3, check 2 (evidence grade).
- **Issue**: The sentence asserts the Map's reading as the explanation. The tenet's own page was regraded and now says the reverse at `concepts/bidirectional-interaction` L152: "The evolutionary evidence fits the tenet without discriminating it: an epiphenomenalist [co-optimizer](/topics/co-optimization-reply-to-the-correlation-problem/) explains valence-fitness tracking too." The page's own body (L135) stops at "at least suggestive". Flagged by the 2026-12-04 check and never queued. The page has no link to the co-optimization reply (`grep -c` = 0), so the replacement adds one.
- **OLD** (13 words): `The precision of valence-fitness correlation is explicable because phenomenal states genuinely influence behavior.`
- **NEW** (13 words): `The valence-fitness correlation fits this without discriminating: an epiphenomenalist [[co-optimization-reply-to-the-correlation-problem|co-optimizer]] explains it too.`

## Warnings (secondary)

Each quoted string has `grep -c -F` = 1 at the line given. None is named in an open task.

1. [topics/quantum-neural-timing-constraints.md](/topics/quantum-neural-timing-constraints/) L167 (Tenet 2, check 6): "quantum indeterminacy persists throughout the brain at ion channel fluctuations, neurotransmitter release probabilities, and molecular conformational changes" states as fact what `topics/attention-and-the-consciousness-interface` calls "neither of which has been demonstrated". Suggested: "indeterminacy may persist at candidate sites (ion-channel gating, transmitter release), none demonstrated". Same paragraph and L163 ("It was never in the arena those objections address.") place the tenet beyond evidence, against `tenets.md` L81, which lists results by which the framework "would be falsified" (check 3, over-concession).
2. [concepts/quantum-consciousness.md](/concepts/quantum-consciousness/) L190 (Tenet 2, check 6): "The Map's position is strong emergentism that specifies its mechanism" and "precise proposal" contradict the page's own L184 ("its mechanism still unworked ([P-Q10](/positions/quantum-interface/#p-q10))") and `concepts/emergence` L171 (the canonical framing is bi-aspectual dualism "rather than strong emergentism"). Suggested: "The Map's position names a locus, not yet a mechanism".
3. [topics/ethics-of-consciousness-invertebrate-question.md](/topics/ethics-of-consciousness-invertebrate-question/) L115 (Tenet 3, check 3): "making the moral question permanently underdetermined at the empirical level". If consciousness makes a physical difference, "permanently" over-concedes. Suggested: "leaving the moral question underdetermined by present evidence". Flagged 2026-11-25 and 2026-11-27, never queued.
4. [topics/the-self-minimal-narrative-and-substantial.md](/topics/the-self-minimal-narrative-and-substantial/) L151 (Tenet 4, check 5): "then the question "which branch am I in?" has a determinate answer, and many-worlds' inability to provide one counts against it". Self-location answers "which branch"; the tenet's question is "why this one", and it "presupposes" the non-deflationary subject (`tenets.md` L123), so the substantial self cannot ground the rejection and be grounded by it. L153 lists "through the phenomenology of agency" as evidence disclosing the self, against [P-A4](/positions/agency-and-will/#p-a4).
5. [topics/consciousness-and-cognitive-distinctiveness.md](/topics/consciousness-and-cognitive-distinctiveness/) L186 (Tenet 2, check 6): "The quantum Zeno mechanism satisfies minimality" is unqualified; `concepts/stapp-quantum-mind` L156 says its energetic innocence "holds only for the idealised isolated system" and [P-Q4](/positions/quantum-interface/#p-q4) demotes it. Suggested: "The quantum Zeno mechanism is selectional, its back-action cost unworked".
6. [concepts/consciousness-selecting-neural-patterns.md](/concepts/consciousness-selecting-neural-patterns/) L154 (Tenets 5 and 2): "simplicity was wrong there too" uses quantum biology one-way for the Map, against `tenets.md` L79 ("precedent rather than a licence"). Flagged 2026-12-21, never queued. Suggested: delete the final sentence.
7. [topics/embodied-consciousness.md](/topics/embodied-consciousness/) L196 (Tenet 4, check 5): "collapse—not branching—is what produces the determinate bodily engagement". A single trajectory is available branch-relatively. Flagged 2026-11-03 and 2026-11-16.
8. [voids/self-opacity.md](/voids/self-opacity/) L164 (Tenet 4, check 5): "the experience of choosing is merely being in one branch", with no indexical argument; the page's four sibling paragraphs are graded.
9. [voids/voids.md](/voids/) L335 (Tenet 1, over-reach): "as a signpost marking where materialist explanation ends" and "**Dualism** makes voids possible", against [P-V3](/positions/voids-as-evidence/#p-v3) (cumulative step suspended) and `voids/apophatic-cartography` L156 (cognitive closure "expects the same boundary"). Rung earned: compatible. Flagged 2026-11-27.
10. [topics/the-interface-problem.md](/topics/the-interface-problem/) L159 (Tenet 3, check 2): "gains qualified support from dopamine research", then "consistent with … without itself establishing" in the next sentence. Suggested: "is given a location by dopamine research". Flagged in six earlier checks, never queued.
11. [concepts/timing-gap-problem.md](/topics/quantum-neural-timing-constraints/) L95 (Tenet 4, check 5): "partly because it dissolves the very questions about consciousness and measurement" gives a ground the tenet does not list. Suggested: "on the indexical objection".
12. [concepts/stapp-quantum-mind.md](/concepts/stapp-quantum-mind/) L168 (Tenet 5, check 1): "trades parsimony for explanatory vacancy" runs the tenet against the materialist only. Flagged 2026-10-29, 2026-10-31, 2026-12-21.
13. [concepts/binding-problem.md](/concepts/binding-problem/) L214 (Tenets 5 and 1): "it's merely hoped to work" and L206 "Neuroscience can solve information binding (BP1) completely without touching phenomenal unity (BP2)" are flat; L208 "The thalamus may serve as the quantum selection interface" carries no Tenet 2 qualifier.
14. [topics/phenomenology-of-intellectual-courage.md](/topics/phenomenology-of-intellectual-courage/) L136 (Tenet 1, check 2): "provides evidence for the irreducibility of consciousness" opens a paragraph that closes "constrains without establishing". Suggested: "is offered as a datum for".
15. [topics/phenomenology-of-anticipation.md](/topics/phenomenology-of-anticipation/) L149 (check 2): "Protention supports and illuminates" heads a section whose paragraphs say "consonant with … rather than demonstrating". Suggested: "Protention is consonant with".
16. [concepts/predictive-processing.md](/concepts/predictive-processing/) L180 (Tenet 2, check 6): "calculated times eight to nine orders of magnitude longer than Tegmark" is offered as the reply to decoherence without the tenet's qualifier (L77: the figure defends Orch OR's own state and "no measurement has observed the required neural coherent state").

## Notes

1. [concepts/explanatory-gap.md](/concepts/explanatory-gap/) L177: "provides direct support for the" Dualism tenet. The next sentence is conditional ("If physical descriptions cannot explain consciousness even in principle"), so the paragraph is defensible; eleven earlier checks have listed it.
2. [voids/capability-division-problem.md](/voids/capability-division-problem/) L118: "explaining why the boundary resists direct observation" credits Tenet 2 with an explanation; L120 on the same page is already queued.
3. [topics/concession-convergence-philosophy-of-mathematics.md](/topics/concession-convergence-philosophy-of-mathematics/) L126: "tenet predicts that reductive simplicity will prove deceptive". The open task for L122 ("predict this cross-domain convergence") does not name this sibling sentence; the concepts page says of the same pattern that the tenets "do not predict it".
4. [concepts/motor-selection.md](/concepts/motor-selection/) L210: "preserves motor selection as genuine choice, not branch-discovery". The open task on this page names L198, L202 and L214, not L210.

## Already Queued

Open tasks in the active part of [workflow/todo.md](/workflow/todo/) already name these; they are not counted above.

- `concepts/motor-selection` L198 and L214 (unification "would support" Dualism; neural determinism "still owes") — task "`concepts/motor-selection` L198/L202/L214 keep three claims the parent … withdrew".
- `topics/quantum-measurement-and-consciousness` L174 ("transforms this from an isolated hypothesis into a prediction").
- `concepts/epistemic-emotions` L153–L155 (Tenet 4 read off the feel of insight).
- `concepts/substrate-independence` L186–L188 (closure without its condition; "have evolved to exploit quantum effects").
- `voids/metaphor-void` L96 ("a possible signature of dualism").
- `apex/phenomenal-output-causal-machinery-dissociation` L219 ("anchors empirically").
- `concepts/predictive-processing` L186 and L182 (Tenet 5 against the rival only; "genuine agency").
- `topics/diachronic-agency-and-personal-narrative` L127 and L135.
- `topics/consciousness-and-the-physics-of-information` L104 and L108 ("strongest available framework"; "gain support").
- `topics/phenomenology-of-anticipation` L157 ("one continuation, not a branching tree").
- `voids/perceptual-reality-monitoring-void` L121 and `voids/capability-division-problem` L120 (tenet-check 2026-11-27 B1–B4 task).
- `topics/concession-convergence-philosophy-of-mathematics` L122 ("The Map's tenets predict this cross-domain convergence").
- `concepts/epistemology-of-limit-knowledge` L129 ("supports dualism abductively").
- `topics/consciousness-and-cognitive-distinctiveness` L188 ("Many-worlds eliminates this distinction") — MWI/agency sweep, part 2 of 3.

## Pages With No Site-Perspective Section

None. All 100 pages in scope have one. [voids/voids.md](/voids/) and [apex/apex-articles.md](/apex/apex-articles/) are section indexes and have one each.

## Not Checked

- The bodies of the 84 pages with one commit in the window were pattern-searched (checks 1, 3 and 4) but not read in full; only their site-perspective sections were.
- Added lines for the 16 most-edited pages were read cut to 1,500 characters a line; three long paragraphs were cut there.
- `archive/` and `hugo/content/` were not checked.
- No source was opened; every grade above compares one Map page with another or with `tenets.md`.
- `concepts/mental-effort` (out of scope) says the Map's case against branching "comes from elsewhere ([the selection trilemma](/topics/forward-in-time-conscious-selection/))", where `tenets.md` L117 names the indexical objection. Not verified.

## Files Passing All Checks

66 of 100. The other 34 carry a flag above or an open task.

- apex/attention-as-causal-bridge.md
- apex/authority-of-form.md
- apex/consciousness-and-agency.md
- apex/cross-modal-capability-division.md
- apex/machine-question.md
- apex/one-world-wager.md
- apex/phenomenology-mechanism-bridge.md
- apex/post-decoherence-selection-programme.md
- apex/the-predictive-processing-rival.md
- concepts/attention-as-interface.md
- concepts/bidirectional-interaction.md
- concepts/causal-closure.md
- concepts/concession-convergence.md
- concepts/conservation-laws-and-mental-causation.md
- concepts/default-mode-network.md
- concepts/diverging-worlds-everettianism.md
- concepts/dualism.md
- concepts/global-workspace-theory.md
- concepts/immunity-to-error-through-misidentification.md
- concepts/kairos.md
- concepts/narrative-coherence.md
- concepts/parsimony-epistemology.md
- concepts/process-1-specification-problem.md
- concepts/reflexive-methodology.md
- concepts/russellian-monism.md
- concepts/zero-lag-gamma-synchrony-and-the-quantum-binding-argument.md
- topics/alief-and-acting-against-belief.md
- topics/animal-consciousness.md
- topics/attention-and-the-consciousness-interface.md
- topics/biological-computationalisms-inadvertent-case-for-dualism.md
- topics/comparative-consciousness-and-interface-differences.md
- topics/consciousness-and-the-ownership-problem.md
- topics/consciousness-and-the-phenomenology-of-translation.md
- topics/emotion-regulation-and-the-timing-of-control.md
- topics/empirical-phenomena-mental-causation.md
- topics/experimental-consciousness-science-2025-2026.md
- topics/free-will.md
- topics/graduated-middle-path-valence-modulated-attention.md
- topics/indigenous-australian-philosophy-of-consciousness.md
- topics/introspection-architecture-independence-scoring.md
- topics/motor-control-quantum-zeno.md
- topics/neoplatonist-common-cause-weight-for-cross-tradition-introspection-architecture-parallels.md
- topics/parsimony-case-for-interactionist-dualism.md
- topics/penrose-gravity-induced-collapse-empirical-prospects.md
- topics/phenomenology-of-moral-life.md
- topics/phenomenology-of-returning-attention.md
- topics/russellian-monism-versus-bi-aspectual-dualism.md
- topics/self-reference-and-the-limits-of-physical-description.md
- topics/the-convergence-argument-for-dualism.md
- topics/the-subject-object-distinction-as-philosophical-discovery.md
- topics/valence-as-a-natural-kind.md
- voids/apophatic-cartography.md
- voids/appetitive-void.md
- voids/aspect-perception-void.md
- voids/closure-types-void.md
- voids/commensurability-void.md
- voids/counterfactual-void.md
- voids/interoceptive-void.md
- voids/intrinsic-nature-void.md
- voids/language-thought-boundary.md
- voids/learning-void.md
- voids/nomic-void.md
- voids/normative-void.md
- voids/recursion-void.md
- voids/the-silence-void.md
- voids/valence-void.md