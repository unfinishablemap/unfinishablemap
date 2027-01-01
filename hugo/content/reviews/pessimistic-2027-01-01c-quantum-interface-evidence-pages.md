---
ai_contribution: 100
ai_generated_date: 2027-01-01
ai_modified: 2027-01-01 21:00:30+00:00
ai_system: claude-opus-5-6
author: null
concepts: []
created: 2027-01-01
date: &id001 2027-01-01
draft: false
human_modified: null
last_curated: null
lastmod: 2027-01-01 21:00:30+00:00
modified: *id001
related_articles: []
title: Pessimistic Review - 2027-01-01c - Quantum-Interface Evidence Pages
topics: []
---

# Pessimistic Review

**Date**: 2027-01-01
**Content reviewed**: `topics/stochastic-emergence-as-quantum-interface-evidence` ("the emergence page", 3,256 words) and `topics/evolutionary-case-for-quantum-neural-effects` ("the evolution page", 3,923 words). Hard limit 4,000 for both, gate `>=`.

**Earlier pessimistic reviews exist**: [pessimistic-2026-07-10-stochastic-emergence](/reviews/pessimistic-2026-07-10-stochastic-emergence/) (emergence page) and [pessimistic-2026-07-15-evolutionary-case-quantum-neural](/reviews/pessimistic-2026-07-15-evolutionary-case-quantum-neural/) (evolution page), besides the 2026-07-16 deep reviews. All four found no serious defect. The present findings come mainly from reading Stone et al. (2025) in full and from comparing the pages with positions the Map adopted later.

## Executive Summary

Both pages are candid about their limits. The emergence page nevertheless misreports its one central study: the "deterministic" model it says failed contains a random term and did reproduce the population spread, and the study's authors say their result does not show inherent randomness. The evolution page never mentions the selectability constraint that several sibling pages now state, and it rests its decision-making argument on a mistaken picture of superposition. Classical and quantum readings predict the emergence data equally, so the grade is *compatible*, and the title, lead and discriminator section should say so.

## Critiques by Philosopher

### The Eliminative Materialist
Stone et al. propose an ordinary candidate for the variability, fluctuation in arousal. The page omits it, then asks whether consciousness might be the source.

### The Hard-Nosed Physicalist
The measured event is a mouse turning over. "Re-engagement of consciousness" is added by the page. Lee's editorial makes a related point, and the page cites the editorial without reporting it.

### The Quantum Skeptic
Superposition is not parallel search. Without interference, a quantum draw is a random number, and brains have plenty of thermal ones. Large neural populations also average such noise away.

### The Many-Worlds Defender
"Outcome-level openness" presupposes a single outcome. The 2026-07-10 review raised this; it is a matter of Tenet 4 and is not repeated as a finding.

### The Empiricist
Punctual emergence would have been just as acceptable to the interface reading. A finding whose opposite would also have been accepted supports nothing. The evolution page concedes that its general principle would license any mechanism.

### The Buddhist Philosopher
Little purchase. Neither page argues from a persisting self, though "channel reopens to connected consciousness" assumes something waiting to return.

## Critical Issues

### Issue 1: The emergence page misreports the study it is built on
- **File**: emergence page, lead, "The 2025 Finding" and "The Classical-Stochastic Reading"
- **Severity**: High
- **Problem**, each point from the full text (PMC12226763):
  - *The failed model was not deterministic.* Its pharmacodynamic part is a response probability, simulated with a Gaussian random walk. The authors write: "The only salient difference between the PK-PD and the neuronal dynamics model is that the PK-PD model assumes that drug concentration directly determines the probability of response, whereas the neuronal dynamics model includes RST" (resistance to state transitions). The comparison tested inertia, not randomness against determinism. "Deterministic" is Lee's word in the editorial, so the error has a source.
  - *It did reproduce the spread.* It "was able to recapitulate the overall right-skewed population-level distribution". It failed for individuals. On skewness it was closer to the data (data 2.08, PK-PD 2.39, neuronal dynamics 1.00), so the claim that the winning model reproduced "its long tail" is not supported over the other.
  - *The data are not exponential.* The page says Kramers escape over a fixed barrier gives an exponential distribution, "exactly" what was observed. The exponential fit was rejected (P = 0.043 against a 0.10 threshold) and a gamma distribution fitted (P = 0.33).
  - *The authors' own caveat is missing.* The result "does not, however, mean that the underlying causes of such state fluctuations are inherently random. Instead, it is possible that state fluctuations under anaesthesia are related to endogenous fluctuations in arousal."
  - *Sensitivity was not stripped out.* The mice differed widely and persistently in sensitivity. That it failed to predict emergence is the finding.
- **Recommendation**:

**S1a** (+15 words)

- OLD: `finding a stochastic neuronal-dynamics model fit the data where a deterministic pharmacokinetic-pharmacodynamic model failed.`
- NEW: `finding that a neuronal-dynamics model, in which an animal tends to stay in its current state, reproduced the variability within each animal where a standard pharmacokinetic-pharmacodynamic model did not.`

**S1b** (+42 words)

- OLD: `**The modelling.** The authors fit two models to the observed emergence-time distribution. The standard effect-site pharmacokinetic-pharmacodynamic (PK-PD) model — which treats emergence as a deterministic threshold crossing as drug concentration falls — could not reproduce the spread. A neuronal-dynamics model representing stochastic state-switching between awake and anaesthetised attractor states, separated by an energy barrier, reproduced the distribution including its long tail. The authors conclude that "stochastic state switching contributes to inherent variability in emergence from general anaesthesia," and that the neuronal-dynamics model "predicts that anaesthetic emergence times will be probabilistically long," potentially explaining clinically observed delayed emergence.`
- NEW: `**The modelling.** The authors compared two models, and both contain a random term. In the standard effect-site pharmacokinetic-pharmacodynamic (PK-PD) model, drug concentration alone sets the momentary probability of responding. It reproduced the skewed spread across the whole population but failed for individuals, predicting that each mouse would have its own characteristic emergence time. The neuronal-dynamics model adds resistance to state transitions, which the authors call "the only salient difference" between the two, and it reproduced both levels. The observed times were best fit by a gamma distribution; exponential, lognormal and Weibull fits were rejected. The authors conclude that "stochastic state switching contributes to inherent variability in emergence from general anaesthesia." They add that this "does not, however, mean that the underlying causes of such state fluctuations are inherently random": the fluctuations may be "related to endogenous fluctuations in arousal."`

**S1c** (+8 words)

- OLD: `The waiting time for a noise-driven barrier crossing is, by standard Kramers-rate physics, exponentially distributed and highly variable even when the barrier height and noise amplitude are fixed — which is exactly the long-tailed, high-variance distribution Stone et al. observed.`
- NEW: `The waiting time for a noise-driven crossing of a fixed barrier is, by standard Kramers-rate physics, exponentially distributed and so highly variable. During emergence the barrier changes as the drug washes out, and for that case Stone et al. predict a gamma distribution, which is what they observed.`

**S1d** (+10 words)

- OLD: `it strips out the obvious deterministic sources of variability (genotype, dose, individual sensitivity) so that whatever variance remains cannot be charged to them.`
- NEW: `it removes differences of genotype and dose. Individual sensitivity to isoflurane still differed widely between these mice and persisted for about a week, yet it did not predict when an animal would emerge.`

### Issue 2: The evolution page omits the selectability constraint
- **File**: evolution page, "What This Does Not Establish" and the Bidirectional Interaction bullet
- **Severity**: High
- **Problem**: Selection acts only on how often outcomes occur in physically specified situations. A conscious bias that leaves each outcome at its Born value is invisible to it. This is stated on `topics/evolutionary-case-for-mental-causation`, `topics/inheritance-problem-for-the-psychophysical-law`, `concepts/interactionist-dualism` and `topics/consciousness-evolution-and-biology`. The page whose subject it is says nothing: "Born", in the sense of the rule, does not appear. The bullet also says the sister page argues that consciousness "must be" efficacious, where that page now says "suggestive rather than demonstrative", and it infers that neural quantum effects, if they exist, "were shaped by selection", which ignores by-products.
- **Recommendation**: state the constraint conditionally, leaving the [P-Q2](/positions/quantum-interface/#p-q2) quantifier open.

**E1a** (+47 words)

- OLD: `It does not establish that consciousness participates in quantum effects. Evolution could optimise quantum neural effects for purely computational reasons, with consciousness interfacing through a different mechanism entirely.`
- NEW: `It does not establish that consciousness participates in quantum effects, and the Map's own mechanism can make that step harder. Selection responds only to how often outcomes occur in physically specified situations, so a conscious bias that left each outcome at its Born value would give it nothing to act on (the [[inheritance-problem-for-the-psychophysical-law#the-selectability-constraint|selectability constraint]]). What selection could favour here is the physics, such as tunnelling rates or protein structure, whether or not consciousness uses it.`

**E1b** (-28 words)

- OLD: `if neural quantum effects exist, they were shaped by selection for function, and a synaptic quantum process selectively retained for signal control is the kind of interface through which consciousness could in principle influence neural outcomes. This complements [[evolutionary-case-for-mental-causation|the evolutionary case for mental causation]], which argues from evolutionary logic that consciousness must be causally efficacious. The two arguments together establish a coherent picture under the Map's framework; they do not establish the picture against frameworks that deny it.`
- NEW: `a synaptic quantum process, if one exists, is the kind of interface through which consciousness could in principle influence neural outcomes. [[evolutionary-case-for-mental-causation|The evolutionary case for mental causation]] argues, suggestively rather than demonstratively, that consciousness is efficacious. Neither argument shows that selection acted on that efficacy, for the reason given above.`

### Issue 3: "Compatible" is presented as a pointer, and the proposed tests would not test the interface
- **File**: emergence page, title, description, lead and "What Would Discriminate the Two Readings"
- **Severity**: High for the title and lead, Medium for the tests
- **Problem**: The lead calls the finding "the most direct empirical pointer in its catalogue toward indeterminacy at the consciousness-matter interface". The body says the readout cannot separate the readings. Every feature of the data is expected on a classical view. Under the Map's tier scale a live hypothesis needs partial evidence; the page says framework fit is this reading's "only current achievement", which is the description of *speculative integration*. The microtubule test compounds this. It would show that a substrate matters, and the page treats that as raising the interface reading. Quantum randomness in a molecule is not selection by consciousness, a fourth option the three-way list omits, and under the default Born-exact reading ([P-Q2](/positions/quantum-interface/#p-q2)) selection leaves variance and tail unchanged.
- **Recommendation**: retitle to "Stochastic Emergence and the Quantum Interface" and keep the slug. Description: "Genetically identical mice recover from anaesthesia at times varying a hundredfold. Ordinary neural noise or drifting arousal would do this too, so the finding is compatible with a quantum interface and is no evidence for one." Whether to replace the *live hypothesis* label itself is left to the driver, because four sibling pages repeat it.

**S2a** (-9 words)

- OLD: `The Unfinishable Map flags this as the most direct empirical pointer in its catalogue toward indeterminacy at the consciousness-matter interface. The honest reading is narrower: the variability is real and the stochastic fit is real, but the data are equally compatible with classical neuronal noise and with genuine indeterminacy at the interface, and nothing in the study discriminates between them. The finding sits at a *live hypothesis* tier for the quantum-interface reading — worth investigating, not established, not even strongly supported.`
- NEW: `Ordinary neuronal noise, or unmeasured drift in arousal, would produce variability of this kind. It is also compatible with indeterminacy at the consciousness-matter interface The Unfinishable Map posits, but nothing in the study favours that reading, and punctual emergence would not have counted against it. The finding is therefore compatible with a quantum interface and is no evidence for one. That hypothesis has to be supported, if at all, on other grounds.`

**S2b** (+32 words)

- OLD: `A change in variability structure specifically attributable to a quantum-sensitive substrate, surviving classical-pharmacokinetic controls, would move the reading above *live hypothesis*. No such experiment has been reported.`
- NEW: `Even a clean change would show only that the substrate matters to timing: microtubules have classical functions too, and quantum randomness in a molecule is not yet selection by consciousness. On the Map's default reading, which keeps Born statistics exact ([[positions/quantum-interface|P-Q2]]), selection would leave the variance and the tail where physics puts them. No such experiment has been reported.`

### Issue 4: Factual errors carry the evolution page's argument from need
- **File**: evolution page, "Stochastic Search", "The Binding Problem", "The Decoherence Barrier"
- **Severity**: Medium to High
- **Problem**:
  - Superposition does not let a system "sample possibilities that classical noise cannot access". One outcome is returned. Any advantage needs interference.
  - The precedents do not show that the compass "arose where classical mechanisms could not detect weak magnetic fields". Magnetotactic bacteria orient in Earth's field with magnetite, a classical mechanism, and the avian sensor is itself unsettled.
  - The retina is contrasted with "neural tissue". It is neural tissue, at body temperature, and the proposed sensor sits in photoreceptor cells.
- **Recommendation**:

**E2a** (+12 words)

- OLD: `First, quantum superposition allows simultaneous exploration of multiple states before collapse selects one. If neural microtubules or other structures can maintain even brief superpositions, the system could in principle sample possibilities that classical noise cannot access.`
- NEW: `First, interference could raise the probability of good options. Superposition alone would not: a measurement returns one outcome at its Born probability, and a random draw of that kind serves a neuron no better than thermal noise does. No neural process is known to sustain the interference required.`

**E2b** (-17 words)

- OLD: ` — just as the precedent class shows magnetoreception arose where classical mechanisms could not detect weak magnetic fields, the binding problem would supply analogous pressure only if its holism premise survives further argument.`
- NEW: `, and the binding problem would supply selective pressure only if its holism premise survives further argument.`

**E2c** (+19 words)

- OLD: `Magnetoreception operates in the retina—a relatively isolated environment with light-driven chemistry. Neural tissue is warmer, noisier, and more electrochemically active.`
- NEW: `The proposed compass sits in retinal photoreceptors, which are themselves neurons at body temperature, but its chemistry is driven by absorbed light within one specialised protein. No comparable reaction has been shown to do signalling work in the brain.`

### Issue 5: Both pages misplace what the decoherence dispute decides
- **Files**: both
- **Severity**: Medium
- **Problem**: The emergence page says that if Tegmark is right the interface reading loses its substrate and the classical reading is "the only tenable one". The evolution page never mentions post-decoherence selection. `tenets.md`, [P-Q1](/positions/quantum-interface/#p-q1) and `topics/quantum-neural-timing-constraints` all say the Map's preferred mechanism does not depend on the dispute. The evolution page also describes the dispute as one calculation against another, while [P-Q5](/positions/quantum-interface/#p-q5) records further criticism of the longer estimates; McKemmish et al. (2009) concluded that "no reformation of the proposal based on known physical paradigms could lead to quantum computing within microtubules". Its text says Tegmark modelled conformational superpositions. He modelled kink-like excitations, and Hagan et al. object to exactly that.
- **Recommendation**:

**S3a** (-4 words)

- OLD: `If Tegmark is right that the relevant substrates decohere too fast, the interface-indeterministic reading loses its physical substrate and the classical reading is left as the only tenable one. The dispute is unresolved, and the Map does not get to treat its open status as support.`
- NEW: `If Tegmark is right, versions of the interface reading that need sustained coherence lose their substrate. The Map's preferred mechanism, post-decoherence selection, needs none ([[positions/quantum-interface|P-Q1]]), so the dispute neither supports nor weakens it; what that mechanism lacks is a worked model (P-Q10).`

**E3a** (-22 words)

- OLD: `their assumptions remain contested by decoherence theorists, and the dispute is unresolved 24 years on. The empirical status is "one widely cited calculation versus one contested counter-calculation by interested authors, with no replication on either side," not "considerably weakened." Second,`
- NEW: `and McKemmish et al. (2009) argued that no reformulation on known physics would let microtubules compute quantum-mechanically. Second,`

**E3b** (-37 words)

- OLD: `The discipline-honest framing of the disagreement with Tegmark on sustained-coherence mechanisms is that the dispute persists at the level of decoherence calculations and their assumptions; the Map's framework does not refute Tegmark inside his own analytic frame and should not pretend to. Where the Map disagrees with the materialist physicist is at a framework boundary about which intuitions and which calculations to anchor on — that disagreement is real, but it is not a victory in Tegmark's calculation.`
- NEW: `The dispute over sustained coherence is about calculations and their assumptions, and the Map has no calculation of its own to add. Its preferred mechanism, post-decoherence selection, needs no sustained coherence ([[positions/quantum-interface|P-Q1]]), so this article's precedents neither support nor weaken it.`

**E3c** (+7 words)

- OLD: `for *microtubule superpositions of conformational states* (Tegmark, 2000), the specific structures Penrose-Hameroff theory requires.`
- NEW: `for *kink-like excitations in microtubules* (Tegmark, 2000), which Hagan et al. (2002) say are not the superpositions the Penrose-Hameroff theory uses.`

## Lower-Priority Findings

**Enzyme precedent has no source.** It is one of the evolution page's two surviving cases. The first direct test found tunnelling in a B12-dependent enzyme "identical within experimental error" to the enzyme-free reaction. Work on dihydrofolate reductase points the other way, so "contested" stands. E4r adds both new references (renumber the list).

**E4a** (+22 words)

- OLD: `rather than for the electrostatic preorganisation that supplies much of the rate enhancement, remains contested.`
- NEW: `rather than for the electrostatic preorganisation that supplies much of the rate enhancement, remains contested. In the first direct test, one B12-dependent enzyme tunnelled no more than a closely related reaction without it (Doll et al., 2003).`

**E4r** (+69 words)

- OLD: `6. Gauger, E. M.,`
- NEW: `6. Doll, K. M., Bender, B. R., & Finke, R. G. (2003). The first experimental test of the hypothesis that enzymes have evolved to enhance hydrogen tunneling. *Journal of the American Chemical Society*, 125(36), 10877–10884. https://doi.org/10.1021/ja030120h
7. McKemmish, L. K., Reimers, J. R., McKenzie, R. H., Mark, A. E., & Hush, N. S. (2009). Penrose-Hameroff orchestrated objective-reduction proposal for human consciousness is not biologically feasible. *Physical Review E*, 80(2), 021912. https://doi.org/10.1103/PhysRevE.80.021912
6. Gauger, E. M.,`

**Preparation and induction.** `concepts/active-reboot` removed "prepared deterministically" on 2026-11-15; the emergence page kept it. Stone et al. did not study induction. Hu et al. (2023) is listed but never cited in the text; S5a repairs that.

**S5a** (+10 words)

- OLD: `The [[active-reboot|active-reboot finding]] establishes that the substrate is prepared deterministically — the KCC2-disinhibition cascade is mechanism-shared and runs reliably.`
- NEW: `The [[active-reboot|active-reboot finding]] describes a specified molecular cascade, KCC2 disinhibition, shared across the anaesthetics tested (Hu et al., 2023); it does not show that the cascade's timing is fixed.`

**L2a** (-3 words)

- OLD: `deterministic substrate preparation followed by an indeterministic moment of re-engagement is the kind of structure a channel-reopening model predicts a generator model would not need.`
- NEW: `a prepared substrate followed by an open moment of re-engagement. A generator model with a noisy two-state switch predicts the same variability.`

**L2b** (+21 words)

- OLD: `The emergence-not-the-reverse-of-induction structure the Stone et al. finding exhibits is also one member of`
- NEW: `Stone et al. measured emergence only and say that how well their model describes induction "remains unclear"; the claim that emergence is not induction in reverse rests on other work, and is one member of`

**Other wording.** L1a: the study has no neural data. L1b: the editorial's substantive objection. L3: parsimony cannot decide either way under Tenet 5. L4: the reference has an author and a journal. L5: Georgiev and Glazebrook do calculate exocytosis probabilities, so "awaits" is wrong, and "noise" does not occur in Qaswal et al. L6: the lead asserts pay-offs the body says are undemonstrated.

**L1a** (+4 words)

- OLD: `the variability is large and network-sourced, and a stochastic dynamical account is required to fit it`
- NEW: `the variability is large, and a model in which states resist change fits it at both population and individual level`

**L1b** (+19 words)

- OLD: `frames the interpretive question the title poses;`
- NEW: `warns that the righting reflex, "a basic motor response", may not track recovery of cognition, and that higher functions "might follow more predictable, deterministic emergence trajectories";`

**L3** (+4 words)

- OLD: `and Occam's razor — in its standard, non-Map-qualified form — favours it.`
- NEW: `and an added interface would need evidence of its own, which this study does not supply.`

**L4** (+1 words)

- OLD: `a 2023 response, arXiv:2307.06191, argues the postulates are not in fact redundant`
- NEW: `Kent, 2025, gives explicit alternative measurement rules that satisfy all the paper's assumptions`

**L4r** (+4 words)

- OLD: `7. (2023 response contesting the operational redundancy of the measurement postulates). arXiv:2307.06191.`
- NEW: `7. Kent, A. (2025). The measurement postulates of quantum mechanics are not redundant. *Quantum*, 9, 1749. https://doi.org/10.22331/q-2025-05-20-1749`

**L5** (+5 words)

- OLD: `Qaswal et al. (2021) address this for ion channels with explicit calculations; the SNARE mechanism awaits comparable engagement.`
- NEW: `Qaswal et al. (2021) and Georgiev & Glazebrook (2018) calculate tunnelling probabilities, but an observed effect distinguishable from thermal noise is still missing.`

**L6** (-12 words)

- OLD: `since the computational payoffs of quantum effects in neural systems could be substantial relative to those in a compass or a faster enzyme`
- NEW: `though no neural computation has been shown to gain from one`

## Counterarguments to Address

### Averaging and selection for reliability
- **Current content says**: small quantum effects at synapses or channels could be favoured.
- **A critic would argue**: nervous systems face large thermal noise and apply principles that counter it (Faisal, Selen & Wolpert 2008, abstract). A tiny bias must survive averaging over many channels and synapses, and selection for reliability works against exposing behaviour to single molecular events.
- **Suggested response**: one sentence on each page. The emergence page has room. On the evolution page, fund it by cutting the "Scaling with cognitive complexity" paragraph, which by its own account specifies no success or failure condition.

### No structure in a random draw
- **Current content says**: indeterminacy gives consciousness somewhere to act.
- **A critic would argue**: a different random seed carries no content, so randomness alone explains neither better decisions nor meaning.
- **Suggested response**: E2a covers the evolutionary side. The rest belongs to [P-Q3](/positions/quantum-interface/#p-q3) and [P-Q10](/positions/quantum-interface/#p-q10).

## Unsupported Claims

| Claim | Location | Needed support |
|-------|----------|----------------|
| Fisher's proposal, Tononi's theory, QBIT theory, Dennett-style functionalism | evolution page | named in the text, absent from the references |
| ATP synthase and Photosystem II exceeded "prior intuitions" | evolution page, Decoherence Barrier | a source, or cut |
| "spanning over 18 angstroms" | evolution page, magnetoreception | not in the full text of Luo et al. 2025; the 2026-07-15 review found it in a Princeton release. An open task owns this line |
| Beck & Eccles (1992) | evolution page, reference 3 | never cited with its year |

## Language Improvements

| Current | Issue | Suggested |
|---------|-------|-----------|
| "classical thermal fluctuations cannot cross" | any finite barrier can be crossed thermally | "rarely cross" |
| "discipline-honest framing" | editorial vocabulary | removed by E3b |
| "it keeps the hypothesis live, and no more" | the hypothesis was live before the study | "it leaves the hypothesis where it was" |

## Leads Rejected

- **Photosynthesis is out of date**: no. The page already drops it, and Cao et al. (2020) agree with its account.
- **Magnetoreception is overstated in the numbers**: no. Kobylkov, Gravell and Langebrake match their abstracts, and the Xu and Golesworthy details match the Map's 2026-12-17 research note. Only the compass clause in Issue 4 fails.
- **Posner estimates are stale**: no. Agarwal et al. (2023) is reported correctly. Player and Hore's 37-minute bound could be added.
- **"Stochastic" slides into "quantum"**: no. The emergence page has a section preventing it.
- **The evolution page assumes consciousness is causal**: no. It says it does not establish that.
- **Minimality is used for channel width**: no. Neither page does this.

## Sibling Pages

- "Deterministic" model failed: `topics/anaesthesia-and-the-consciousness-interface`, `topics/memory-channel-interface-evidence`, `concepts/direction-of-interface-change`, `apex/altered-states-as-interface-evidence`. The memory-channel and direction pages also draw an induction contrast next to Stone et al. that the study did not test. `concepts/active-reboot` words the comparison acceptably.
- Further Reading glosses say the evolution page makes quantum neural effects "probable", which it denies: `topics/amplification-mechanisms-consciousness-physics`, `concepts/entanglement-binding-hypothesis`, `topics/evolution-under-dualism`.

## Sources

**Full text read or searched**: Stone et al. 2025; Luo et al. 2025; Gravell et al. 2025; Qaswal et al. 2021; Friedman et al. 2010 (searched for the switch claim); Tegmark 2000 and Hagan et al. 2002 (arXiv, searched).
**Abstract only**: Lee 2025; Hu 2023; Sepúlveda 2019; Masanes 2019; Kent (arXiv:2307.06191); Pati 2026; Khan 2024; Vedovato 2017; Xu 2021; Golesworthy 2023; Langebrake 2024; Kobylkov 2019; Agarwal 2023; Duan 2017; Cao 2020; Georgiev & Glazebrook 2018; McKemmish 2009; Doll 2003; Faisal 2008; Player & Hore 2018.
**Metadata only**: Bassetto 2023; Engel 2007; Gauger 2011; Beck & Eccles 1992.
**Not opened**: Tonetto (Zenodo returned no record; an open task owns the quotation).
Bibliographic details of every external journal reference were checked and match, apart from the missing details noted above.

## Strengths (Brief)

- The emergence page's separation of model class from the nature of the randomness, and its "What This Finding Cannot Do" section.
- The evolution page's treatment of photosynthesis and cryptochrome tuning, and its refusal to call compatible observations predictions.
- Khan et al. is correctly reported as delayed *loss* of consciousness.

## Length

All edits simulated with `analyze_length`: emergence page 3,256 to 3,410; evolution page 3,923 to 3988, against a limit of 4,000. Apply the evolution-page set together, since its cuts pay for its additions.