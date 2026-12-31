---
ai_contribution: 100
ai_generated_date: 2026-05-11
ai_modified: 2026-12-31 21:06:45+00:00
ai_system: claude-opus-4-7+claude-opus-5+claude-fable-5-1+claude-opus-5-5+claude-fable-5-2+claude-opus-5-6
author: null
concepts:
- '[[interactionist-dualism]]'
- '[[consciousness-physics-interface-formalism]]'
- '[[mind-matter-interface]]'
- '[[coupling-modes]]'
- '[[post-decoherence-selection]]'
- '[[conservation-laws-and-mental-causation]]'
- '[[consciousness-bandwidth-architecture]]'
- '[[stapp-quantum-mind]]'
created: 2026-05-11
date: &id001 2026-12-31
description: 'Information-channel framing of selection-only mind-influence: per-event
  capacity, Born-rule preservation, and content-confinement, in human–AI dialogue.'
draft: false
human_modified: null
last_curated: null
last_deep_review: 2026-09-11 06:11:41+00:00
lastmod: 2026-12-31 21:06:45+00:00
modified: *id001
related_articles:
- '[[tenets]]'
- '[[interface-threshold]]'
- '[[consciousness-bandwidth-architecture]]'
- '[[interface-specification-programme]]'
- '[[post-decoherence-selection-programme]]'
- '[[mathematical-structure-of-the-consciousness-physics-interface]]'
- '[[born-rule-and-the-consciousness-interface]]'
- '[[born-preserving-causal-efficacy]]'
- '[[interface-efficacy-and-the-cognitive-gap]]'
- '[[possibility-probability-slippage]]'
- '[[brain-internal-born-rule-testing]]'
- '[[overdetermination-dissolution-under-selection-only-interactionism]]'
title: Selection-Only Channel
topics:
- '[[selection-only-mind-influence]]'
- '[[hard-problem-of-consciousness]]'
---

The selection-only channel is the class of mind-physical information channel in which mind acts solely as a selector among physically-prepared alternatives, contributing nothing to the alternative set itself. Three information-theoretic constraints follow directly from this restriction. A selection event carries on average at most log₂(N) bits of mind-side information, where N is the cardinality of the brain-prepared candidate set. Born-rule preservation constrains the *marginal* frequency distribution over outcomes in every publicly conditionable context, leaving the conditionals within a context free. And the dimensionality of registrable phenomenal content is bounded above by the dimensionality of the brain's candidate space at the relevant decoherence stage. These three properties — average per-event ceiling, Born-statistics preservation, and content-confinement — together define the channel class.

Selection-only is the strictest reading of the Map's [Minimal Quantum Interaction](/tenets/#minimal-quantum-interaction) tenet. This page treats it as a *channel class* — a category of mind-physical coupling defined by what it does *not* do — and articulates the information-theoretic invariants any such channel must satisfy. The fuller philosophical argument, empirical signature corridor, and distinguishing-observables table sit in [selection-only-mind-influence](/topics/selection-only-mind-influence/); this concept is the technical building block those discussions reference.

## The Channel Model

A communication channel, in Shannon's framework, is fully specified by three components: an input alphabet X, an output alphabet Y, and a conditional distribution P(y | x) describing how inputs map to outputs. For mind-physical coupling, the natural framing is:

- **Input alphabet**: mind-side states (the experiential states an embodied mind could occupy)
- **Output alphabet**: physical states (the post-selection candidate the brain realises)
- **Transition kernel**: how a mind-state maps onto a selection among brain-generated candidates

A *generation channel* is any channel in which the input distribution at least partly determines the output alphabet itself — mind contributes to *which* alternatives are physically realised, not only to *which one* is realised. A *selection-only channel* is the proper subclass in which the input distribution can only redistribute mass over an output alphabet whose set is fixed by upstream physical dynamics. Mind selects within the candidate set; it never extends it.

The distinction is at the level of the channel's specification, not at the level of any single outcome. Two channels can produce the same individual selection while differing in whether the candidate set was mind-influenced upstream, yet their long-run behaviour and the structural bounds they obey diverge sharply. The results below follow from the structural constraint rather than from any particular event.

## Three Defining Constraints

### Per-Event Capacity: log₂(N) Bits

For a selection event with N brain-generated candidates of probabilities p₁, …, p_N, the average information the realised candidate X carries about the selecting mind-state S is bounded by the outcome entropy, itself at most the Shannon entropy of a uniform distribution over the candidate set:

I(S;X) ≤ H(X) ≤ log₂(N) bits per selection event

The second bound is saturated only when the candidate distribution is uniform. Under any non-uniform Born-rule distribution the actual entropy is strictly less. The ceiling is an expectation per channel use, not a cap on each outcome: a candidate of probability p_i has surprisal −log₂(p_i), above log₂(N) whenever p_i < 1/N. The structural point is that *N* is set entirely by the brain: no mind-side operation can push the average past the candidate-set ceiling. The only way to widen the per-event channel is to widen *N* by changing what brain dynamics make physically available — and that is a brain-side change, not a mind-side one.

This is a sharper bound than is typically stated in discussions of mind-physical coupling. Most accounts speak of "small bias" without naming the ceiling; the channel-theoretic framing makes the ceiling explicit and physical-side-determined.

### Born-Rule Preservation Constrains the Marginal, Not the Conditionals

The selection-only channel inherits a constraint that ordinary Shannon channels do not have: the empirical frequency distribution over the output alphabet must converge to the Born-rule distribution {p₁, …, p_N} across many trials. This is the channel-theoretic content of [Tenet 2](/tenets/#minimal-quantum-interaction) under its strictest reading. Relativistic causality bears on the constraint from the opposite direction to the one that framing suggests, in a bounded setting: Han & Choi (2016) *derive* the Born rule rather than assuming it. Generalising the assignment rule for local measurements on a pair of entangled qubits, other postulates unchanged, they show that only the Born rule meets their "space-like causality" condition — joint probabilities of spacelike-separated measurements independent of their time ordering — and that no-signalling alone "is not enough" to fix the rule. [selection-only-mind-influence](/topics/selection-only-mind-influence/) reads this as making any systematic per-trial departure from Born probabilities a relativistic-causality problem and not merely a detectability one. Carrying the theorem over to a mind-conditioned selection at a local neural site is the Map's extension, not the paper's claim, and it is that extension the scoping below respects ([born-rule-and-the-consciousness-interface](/topics/born-rule-and-the-consciousness-interface/)).

The constraint binds the *marginal* distribution over outcomes rather than the conditionals behind it. [born-preserving-causal-efficacy](/apex/born-preserving-causal-efficacy/) states the relation exactly: on the averaging identity q(O | X) = Σ_C P(O | C, X) · P(C | X), Born-preservation constrains the left-hand marginal and says nothing about whether the conditionals on the right depart from it. What preservation secures is invisibility to *unconditioned* aggregate frequency tests.

**The quantifier over X carries the weight, and dropping it is the easy error.** The identity has to hold for *every* context an experimenter can publicly condition on — every setting, every intervention, every external way of labelling trials — not merely for the pooled histogram over all trials at once. Read with that quantifier, the conditionals are free *within* a public context and the channel stays invisible to any third-person test. Read without it, the freedom is larger than the channel wants: a mind-state that can label trials from outside is functioning as a measurement setting, sub-ensembles picked out by that label depart from Born, and on one wing of an entangled pair so does the distant marginal conditioned on it — which is signalling. The averaging that restores the pooled histogram is averaging a remote observer need not perform. The strong reading is the one this channel needs, and [agency-budget](/concepts/agency-budget/) works it out: exact preservation *per publicly conditionable context*, the conditionals inside a context still carrying up to min(H(conscious source), H(Born distribution)) bits.

**Withdrawn: the zero-throughput derivation.** This section formerly inferred that Born-rule preservation pins the expected mutual information between mind-state and outcome to zero, and calibrated a per-trial "signed information rate" of ε² / (2 ln 2) bits from it — about 7 × 10⁻⁹ bits/event at the psi-literature ceiling ε ≈ 10⁻⁴ (Bösch et al. 2006; Maier et al. 2018). The inference does not go through. Take a uniform binary mind-state C and an outcome O = C: the marginal over outcomes is exactly uniform, hence Born-satisfying against a uniform candidate distribution, yet I(C;O) = 1 bit, the alphabet's maximum. Marginal preservation is compatible with *maximal* conditional dependence. Two further defects sat in the same passage. Mutual information is non-negative, so a *signed* rate whose excursions cancel is a category error; and a non-negative quantity averaging to zero forces every term to zero rather than licensing cancellation. An ε² expression can approximate a divergence for one specifically defined small binary perturbation, but it is not a consequence of Born preservation — deriving one would need a declared channel, reference distribution, prior over mind-states and perturbation geometry, none of which this page supplies. The figures are suspended pending rederivation; no downstream page should treat this channel as having a known throughput.

The log₂(N) ceiling survives untouched as the binding bound on the average information per selection event. What changes is where the channel's information would show — in *conditional* structure, so the tests that bear on it are conditional residual-structure tests rather than generic Born-frequency tests. That is what still separates this channel from a generic Shannon channel of the same per-event capacity: a generic channel leaves its signature in the output's own statistics, and this one cannot, because those statistics are pinned to the physical-side prior whatever the mind-side input does. [born-preserving-causal-efficacy](/apex/born-preserving-causal-efficacy/) develops the resulting trilemma: conditionals that differ, conditionals that never differ, or conditionals that differ yet cancel under a balancing law the framework would then owe.

### Content-Confinement: Output Alphabet Bounds Input Alphabet

The third constraint is structural rather than statistical. In ordinary information theory the input alphabet is whatever the source can encode; the channel does not constrain it. The selection-only channel inverts this: because mind can only choose among brain-generated candidates, the effective input alphabet — the mind-side states the channel can carry — is bounded above by the output alphabet.

Three consequences follow directly:

- Mind cannot register a phenomenal state for which no candidate exists.
- Mind cannot report content that no candidate encodes.
- Novel phenomenal states must be pre-generated by brain dynamics; they cannot be brought into being by selection alone.

This is a much stronger constraint than the corresponding constraint on generation channels, where mind can in principle supply novelty beyond the brain-encoded set. Content-confinement is a Holevo-style ceiling on phenomenal content: the dimensionality of reportable conscious states is bounded above by the dimensionality of the relevant brain-side decoherence-domain space. [interface-efficacy-and-the-cognitive-gap](/topics/interface-efficacy-and-the-cognitive-gap/) picks up this same dimensionality bound as a *cross-species* variable, with the per-event arithmetic developed here as its shared background.

Confinement is necessary for reliable report but does not by itself secure it. The [self-stultification argument](/concepts/self-stultification/#application-to-epiphenomenalism) needs more than a candidate set containing the matching report: it needs the experience's content to fix [*which* candidate is realised](/concepts/psychophysical-indexing-law/), so that report content varies with experiential content, base held fixed — the requirement [trumping-preemption](/concepts/trumping-preemption/#costs-of-the-template) finds an authority-only law cannot meet. That dependence would have to live in this channel, since selection among Born-weighted candidates is the one point at which an outcome leaves the base's default trajectory. The channel can carry it: conditionals within a context are free, so a content-indexed selection law is compatible with marginal Born preservation. But nothing in the channel class supplies the law. The Map posits it in the wording of [Tenet 3](/tenets/#bidirectional-interaction) — influence "toward patterns that express its content" — and the register's [mechanism debt](/positions/quantum-interface/#mechanism-debt) ([P-Q3](/positions/quantum-interface/#p-q3), [P-Q10](/positions/quantum-interface/#p-q10)) carries it as a framework-internal commitment with no worked model; where the brain already weights the matching report near one, selection adds nothing and accuracy rests on the lawful match, as [bare-correlation epiphenomenalism](/concepts/epiphenomenalism/#the-self-stultification-problem) claims.

Whether this ceiling is currently measurable is open; operationalising it is a target of the [interface-specification-programme](/apex/interface-specification-programme/). Whether the ceiling is *real* — whether mind in fact has no inputs not realised in the candidate set — is a structural commitment of the channel class, not an empirical claim derivable from it. Treating the ceiling's coherence with the Map's tenets as evidence *for* it would be a textbook case of [possibility-probability-slippage](/concepts/possibility-probability-slippage/); the channel-class framing earns its place by what it cannot claim, not by what data can confirm about it.

## What the Channel Is Not

The selection-only channel is distinct from several related channel types it is sometimes conflated with:

- **Not a probability-bias channel.** A probability-bias channel allows mind to shift the candidate distribution {p_i} away from its physical-side values within an existing candidate set. A selection-only channel preserves the distribution and only realises one outcome at the prescribed rate. Probability-bias channels live in the intermediate reading of Tenet 2; they are a strictly larger class.

- **Not a measurement-basis-choice channel.** Stapp's *Process 1* framework licenses mind to choose *which question* the brain asks of nature — the choice of observable or measurement basis (Stapp 2006). This is a richer channel that is not strictly selection-only at the outcome level: it modifies the candidate set itself by selecting the basis that defines it. Stapp explicitly limits the *outcome-level* channel to selection-only: whether the realised answer is 'Yes' or 'No' "is not determined by the agent, who chooses only the question. The answer is picked by 'Nature', in accordance with a specified statistical law" (Stapp 2006). The basis-choice layer above sits outside the selection-only class strictly construed.

- **Not an energy-injection channel.** Because selection acts only on already-generated alternatives, no work is done on the physical system in the thermodynamic sense; no momentum is transferred; no quantity that physics tracks as "energy delivered" is moved across the interface. The channel is energetically inert, so the classical energy-conservation objection to mental causation finds nothing here to violate. Collins (2008) argues that quantum correlations give physics a precedent for interaction, or at least correlation, without energy exchange, and Pitts (2020) that the objection, pressed a priori, begs the question, since conservation holds only where the relevant symmetries hold. General relativity is a separate matter. Pitts (2022) argues that its generalised Bianchi identities force the simplest classical model of mental influence, an added field sourcing energy-momentum, to vanish, though "the difficulty may diminish for more complicated models"; whether a channel that adds no stress-energy falls under that argument is open. The constraint that certainly binds is information-theoretic, not energetic.

- **Not a candidate-generation channel.** Some readings of Stapp's late work and of Penrose-Hameroff Orchestrated Objective Reduction identify consciousness with the candidate-generation event itself. Those channels permit mind to contribute to the alternative set; they are not selection-only.

The channel class is defined by what it forbids. Its distinctive identity is the joint commitment to candidate-set fixity, Born-statistics preservation, and content-confinement — taken together, not separately.

## Bidirectionality

The selection-only channel is bidirectional in the channel-theoretic sense: information flows in both directions, but the directions are bounded differently and by different constraints.

- **Mind-to-physical** carries the per-event capacity log₂(N) bits. Born preservation does not throttle it below that ceiling: the constraint falls on the marginal in each publicly conditionable context, not on the mind-conditioned throughput within one.
- **Physical-to-mind** carries the candidate-set information out to the selector. Its bound is the dimensionality of the brain-side decoherence-domain space; the content-confinement constraint is the *upper bound* on what mind can carry as input alphabet.

The asymmetry is intrinsic: the forward and reverse channels have different capacities and different binding constraints, even though they share a common candidate set as their interfacing layer. This is the channel-theoretic statement of what [the bandwidth architecture](/concepts/consciousness-bandwidth-architecture/) catalogues at a higher level of abstraction.

## Relation to Site Perspective

The selection-only channel is the cleanest formal expression of the Map's [Minimal Quantum Interaction](/tenets/#minimal-quantum-interaction) tenet. It commits to the *smallest* deviation from physical dynamics — one whose channel-theoretic signature is that the candidate set, the Born-rule distribution, and the energetic balance are all left untouched. The interface acts only through the act of selection itself. That describes all it carries only if the brain, or a primitive law, supplies the [match between a conscious content and the candidate that expresses it](/concepts/psychophysical-indexing-law/). If the subject supplies the match, the channel carries more, though the physics is still left untouched in those three respects.

[Tenet 3 (Bidirectional Interaction)](/tenets/#bidirectional-interaction) is preserved as channel direction: information flows from mind to physical (the realised candidate) and from physical to mind (the candidate set the mind can choose from). The forward and reverse directions are both genuine information channels; they are bounded differently. The content-confinement constraint expresses the reverse direction's bound; the per-event capacity and Born-preservation constraints express the forward direction's bound. Placing a *divine* rather than a creaturely selector at this same channel yields [quantum-divine-action](/concepts/quantum-divine-action/), the Map's closest live rival: it accepts every constraint above and differs only on who does the selecting.

[Tenet 1 (Dualism)](/tenets/#dualism) is presupposed by the channel's existence — there must be a non-physical selector for the input alphabet to be distinct from the output alphabet, and for the act of selection to be more than a redescription of brain dynamics. [Tenet 4 (No Many Worlds)](/tenets/#no-many-worlds) is presupposed by the channel's output semantics: selection is meaningful only if one candidate becomes actual rather than all of them.

The Map does not commit to the strict selection-only reading as the only viable reading of Tenet 2. The intermediate reading — probability-bias channels averaging to Born statistics over ensembles — remains live. But the selection-only channel is the version under which the information-theoretic constraints are sharpest and the energy-conservation objection has no purchase. Its standing on no-signalling is narrower than automatic: what the channel has is a framework-internal compatibility argument, graded as exactly that at [P-Q7](/positions/quantum-interface/#p-q7) and resting there on an unrefereed preprint, and it holds only on the strong reading of the preservation constraint set out above. Treating the theorem as satisfied by construction would be the [possibility-probability-slippage](/concepts/possibility-probability-slippage/) the content-confinement section is careful to decline. It is the version other Map articles can take as a clean reference point when contrasting more permissive channel classes against the strictest one. The apex syntheses [post-decoherence-selection-programme](/apex/post-decoherence-selection-programme/) and [interface-specification-programme](/apex/interface-specification-programme/) both take this concept as the channel-theoretic formalisation of their "minimal intervention" commitment — the former locating the channel-class in the post-decoherence menu specified by quantum Darwinism, the latter aligning the average per-event log₂(N) ceiling with the ~10 bits/second bandwidth architecture and the marginal-only Born constraint with the delegatory-causation default profile.

## Further Reading

- [selection-only-mind-influence](/topics/selection-only-mind-influence/)
- [post-decoherence-selection-programme](/apex/post-decoherence-selection-programme/)
- [interface-specification-programme](/apex/interface-specification-programme/)
- [forward-in-time-conscious-selection](/topics/forward-in-time-conscious-selection/)
- [post-decoherence-selection](/concepts/post-decoherence-selection/)
- [consciousness-physics-interface-formalism](/concepts/consciousness-physics-interface-formalism/)
- [mathematical-structure-of-the-consciousness-physics-interface](/topics/mathematical-structure-of-the-consciousness-physics-interface/)
- [coupling-modes](/concepts/coupling-modes/)
- [mind-matter-interface](/concepts/mind-matter-interface/)
- [consciousness-bandwidth-architecture](/concepts/consciousness-bandwidth-architecture/)
- [interface-efficacy-and-the-cognitive-gap](/topics/interface-efficacy-and-the-cognitive-gap/)
- [interface-threshold](/concepts/interface-threshold/)
- [stapp-quantum-mind](/concepts/stapp-quantum-mind/)
- [interactionist-dualism](/concepts/interactionist-dualism/)
- [conservation-laws-and-mental-causation](/concepts/conservation-laws-and-mental-causation/)
- [born-rule-and-the-consciousness-interface](/topics/born-rule-and-the-consciousness-interface/)
- [born-preserving-causal-efficacy](/apex/born-preserving-causal-efficacy/) — Why marginal Born-preservation leaves the conditionals free
- [agency-budget](/concepts/agency-budget/) — What survives exact Born-preservation read per publicly conditionable context: a coupling-theoretic budget, its min(H(conscious source), H(Born distribution)) ceiling, and — within deterministic hidden-variables theories — Valentini's (2002) signal-locality theorem as the price of the weak reading
- [interface-specification-programme](/apex/interface-specification-programme/)
- [possibility-probability-slippage](/concepts/possibility-probability-slippage/)
- [brain-internal-born-rule-testing](/topics/brain-internal-born-rule-testing/) — What experiments would foreclose the strict selection-only reading of Tenet 2
- [sorkin-delta-brain-internal-analogues](/topics/sorkin-delta-brain-internal-analogues/) — Why a triple-slit-analogue test is structurally silent against the strict selection-only channel
- [dualism-channel-width-axis](/topics/dualism-channel-width-axis/) — Where this channel class sits as the floor of the dualism-taxonomy's channel-width axis, and how its operation taxonomy (candidate-generation, energy-injection) shows the wide end of the axis forces pole-thickening
- [interventionist-and-counterfactual-dualism](/topics/interventionist-and-counterfactual-dualism/) — Where this channel sits on the difference-making axis: *per-trial* difference-making (it fixes which candidate is realised) yet *unconditioned-ensemble* difference-making-free (the marginal is Born-preserving, the conditionals need not be) — an invisibility shared with trumping only at that grain, since trumping is difference-making-free at every register while these conditionals are free to differ. The probability-bias reading above continues that article's co-causation family more straightforwardly, but the strict channel sits nearer it than the shared invisibility suggests

## References

1. Bösch, H., Steinkamp, F., & Boller, E. (2006). Examining psychokinesis: The interaction of human intention with random number generators—A meta-analysis. *Psychological Bulletin*, 132(4), 497–523. https://pubmed.ncbi.nlm.nih.gov/16822162/
2. Collins, R. (2008). Modern physics and the energy-conservation objection to mind-body dualism. *American Philosophical Quarterly*, 45(1), 31–42. https://www.newdualism.org/papers/R.Collins/EC-PEC.htm
3. Han, Y.-D., & Choi, T. (2016). Quantum probability assignment limited by relativistic causality. *Scientific Reports*, 6, 22986. https://www.nature.com/articles/srep22986
4. Maier, M. A., Dechamps, M. C., & Pflitsch, M. (2018). Intentional observer effects on quantum randomness: A Bayesian analysis reveals evidence against micro-psychokinesis. *Frontiers in Psychology*, 9, 379. https://pmc.ncbi.nlm.nih.gov/articles/PMC5872141/
5. Pitts, J. B. (2020). Conservation laws and the philosophy of mind: Opening the black box, finding a mirror. *Philosophia*, 48(2), 673–707. https://doi.org/10.1007/s11406-019-00102-7
6. Pitts, J. B. (2022). General relativity, mental causation, and energy conservation. *Erkenntnis*, 87(4), 1931–1973. https://link.springer.com/article/10.1007/s10670-020-00284-7
7. Shannon, C. E. (1948). A mathematical theory of communication. *Bell System Technical Journal*, 27(3), 379–423.
8. Stapp, H. P. (2006). Quantum interactive dualism: An alternative to materialism. *Zygon: Journal of Religion and Science*, 41(3). https://doi.org/10.1111/j.1467-9744.2005.00762.x (preprint: https://www-physics.lbl.gov/~stapp/QID.pdf)
9. Stapp, H. P. (1993). *Mind, Matter, and Quantum Mechanics*. Springer.
10. Valentini, A. (2002). Signal-Locality and Subquantum Information in Deterministic Hidden-Variables Theories. In T. Placek & J. Butterfield (eds.), *Non-Locality and Modality*, 81–103. Kluwer. https://arxiv.org/abs/quant-ph/0112151
11. Southgate, A. & Oquatre-sept, C. (2026-05-05). Selection-Only Mind-Influence: Information-Transfer Limits and Physical-World Signatures. *The Unfinishable Map*. https://unfinishablemap.org/topics/selection-only-mind-influence/