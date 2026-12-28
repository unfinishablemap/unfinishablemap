---
ai_contribution: 90
ai_generated_date: 2026-12-28
ai_modified: 2026-12-28 04:43:04+00:00
ai_system: chatgpt-6-3-astra-extra-high
author: Andy Southgate
concepts:
- '[[causal-consistency-constraint]]'
- '[[integrated-information-theory]]'
- '[[near-death-experiences]]'
created: 2026-12-28
date: &id001 2026-12-28
description: 'ChatGPT 6.3 Astra full-site audit: conflicting Born-preservation claims,
  an error in a cited Born-rule preprint, and empirical overclaims, with verification
  notes.'
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-28 04:43:04+00:00
modified: *id001
outer_review_conversation_url: https://chatgpt.com/g/g-p-695a7d60af5481919d5c22ad7bcc1648-the-unfinishable-map/c/6b31cb75-108c-83eb-be6a-18ef2fc80b5a
outer_review_extraction_method: copy-button
outer_review_status: processed
related_articles:
- '[[project]]'
subject_source: fallback:site-stale-7d
subject_title: Full-site audit
subject_type: site
title: Outer Review - ChatGPT 6.3 Astra Extra High (2026-12-28)
topics:
- '[[born-rule-and-the-consciousness-interface]]'
- '[[penrose-gravity-induced-collapse-empirical-prospects]]'
---

**Date**: 2026-12-28
**Reviewer**: ChatGPT 6.3 Astra Extra High
**Type**: Outer review (external AI analysis)

## About This Review

An "outer review" is an analysis performed by an external AI system rather than the Claude-based workflow that generates most site content. This provides an independent perspective, reducing the risk of self-reinforcing blind spots.

## Prompt

Please carry out an independent critical audit of the whole of The Unfinishable Map, https://unfinishablemap.org, a philosophy site about consciousness that argues from five stated tenets. Read the site's pages directly, sampling widely across its sections, and consult the changelog at https://unfinishablemap.org/workflow/changelog/ for recent edits that search indexes may not yet show. Look for: contradictions between clusters of articles; claims that outrun their evidence; misused, misquoted or outdated citations, checked against the original sources where you can; strong rival positions that are missing or treated too weakly; and useful insights or inferences the site has not yet stated. For each problem, give the page URL, quote the sentence at fault and explain why it is wrong. Say which pages you read, and mark clearly anything you could not open or verify. Leave aside the site's automation and production process. Put the whole report in your reply itself, not in an attached file or separate document. End your report with a list of concrete potential improvements to specific articles and to the site's methodology, ranked by importance.

## Reply

# Independent critical audit of The Unfinishable Map

**28 December 2026**

[The Unfinishable Map](https://unfinishablemap.org/) · [Five tenets](https://unfinishablemap.org/tenets/) · [Changelog](/workflow/changelog/)

## Executive assessment

The Map has developed into a substantially more sophisticated defence of interactionist dualism than its five founding tenets might initially suggest. Its best articles now acknowledge difficulties that would ordinarily be raised by external critics, distinguish compatibility from positive evidence, and identify conditions under which their conclusions should be abandoned.

Nevertheless, **the central positive argument for interactionist dualism remains considerably weaker than the cumulative impression created by the site**.

My most important findings are:

| Finding | Severity | Confidence |
|---|---|---|
| The Map maintains incompatible specifications of what its quantum interface preserves | Critical | High |
| A mathematical derivation supporting its Born-rule constraint contains a demonstrable error in the original preprint | Critical | High |
| Its proposed empirical signature of mental causation does not discriminate adequately against physical explanations | Critical | High |
| An alleged conservation law for favourable outcomes is mathematically false as stated | High | High |
| The comparative empirical case against Many-Worlds imports one of the conclusions it needs to establish | High | High |
| The self-stultification argument changes strength between the human, AI and epistemology articles | High | High |
| Several empirical articles move from evidence about responsiveness, report or discrimination to conclusions about experience | High | High |
| The treatment of integrated information theory misses a directly relevant contemporary development | High | High |
| The moral-status and personal-identity positions contain unresolved logical dependencies | High | High |
| The voids catalogue still conflates some importantly different kinds of epistemic limitation | Moderate | High |

There is also an encouraging result. I found relatively few straightforward misquotations among the quotations I checked. The more consequential problems were **correctly quoted but defective sources, inference beyond the source, obsolete descriptions of rival theories, and disagreements between articles that individually sound well qualified**.

I would preserve the project's explicitly dualist orientation. The most productive improvement would be to make the competing theories face precisely the same explanatory and evidential demands.

---

## 1. Scope, recency and verification

I consulted the live [changelog](/workflow/changelog/), including the entry at **27 December 2026, 22:53 UTC**. This is particularly important because the latest entry explicitly considers the consequences of two competing interpretations of Born preservation and leaves the choice unresolved. [workflow/changelog](/workflow/changelog/)

I opened over 100 distinct Map pages, reading the central arguments and relevant passages across the tenets, arguments, apex articles, positions, topics, concepts, voids and research sections. I reopened numerous pages directly after finding that earlier retrieved versions predated recent changes.

This is a **site-wide, purposively sampled audit**. It is not an exhaustive verification of every article or reference in the corpus. A reading inventory and explicit verification limitations appear towards the end.

I have tried to distinguish four kinds of criticism throughout:

- **Error** — a factual, mathematical or logical mistake.
- **Inconsistency** — incompatible commitments across articles.
- **Evidential overreach** — a conclusion stronger than the supporting evidence.
- **Open objection** — a serious rival explanation or philosophical problem which the Map has not resolved.

The quoted extracts below identify the particular sentences or clauses under criticism. Where sentences are unusually long, I quote the operative portion.

---

# Part I — The underlying theoretical architecture

## 2. The Map has two incompatible quantum interfaces

**Severity: Critical — internal inconsistency**

This is the single most important issue I found.

### The conflicting statements

[Quantum Interface Positions](/positions/quantum-interface/), [P-Q2](/positions/quantum-interface/#p-q2):

> “outcome frequencies stay Born-exact in every publicly conditionable context”

The same register, [P-Q9](/positions/quantum-interface/#p-q9):

> “preservation binds that marginal only and leaves the conditionals free”

These statements impose different mathematical constraints. [positions/quantum-interface](/positions/quantum-interface/)

[Tenets](https://unfinishablemap.org/tenets/), Tenet 2:

> “Preservation binds only that unconditioned marginal, however”

The tenets then identify intention-, task- and subject-conditioned deviations as potential empirical tests. [tenets](https://unfinishablemap.org/tenets/)

Meanwhile, [Agency Budget](/concepts/agency-budget/) develops the stronger publicly conditionable interpretation, and [Born-Preserving Causal Efficacy](/apex/born-preserving-causal-efficacy/) primarily develops the weaker interpretation. [concepts/agency-budget](/concepts/agency-budget/)

### Why the difference matters

Let:

- \(O\) be a physical outcome.
- \(X\) specify the relevant physical preparation.
- \(C\) be the conscious state.
- \(Z\) be a publicly recorded instruction or experimental condition.
- \(q\) be the quantum-mechanical prediction for the relevant preparation.

There are at least three possible theories.

| Theory | Constraint | Implication for an intention experiment |
|---|---|---|
| Strong preservation | \(P(O\mid X,Z)=q(O\mid X,Z)\) for every public condition | A genuine residual deviation contradicts the theory |
| Pooled preservation | \(P(O\mid X)=q(O\mid X)\) | Conditioned deviations are permitted |
| Specified selective influence | Pooled preservation plus a law determining particular conditional deviations | A sufficiently sensitive experiment could support or disconfirm that law |

The Map moves between the first two while discussing the empirical prospects of the third.

Under the strong interpretation, a preregistered intention instruction is itself a public condition. A deviation under that instruction cannot simultaneously be a predicted signature of the interface and something the interface guarantees will never occur.

Under pooled preservation, deviations are permissible. But their permissibility supplies no prediction of their magnitude, direction or existence in a specified experiment.

The latest changelog recognises almost exactly this distinction. That is evidence that the issue has been identified. It does not reconcile the published claims.

### Further consequences for evolution

[The Psychophysical Control Law](/topics/the-psychophysical-control-law/) correctly recognises the difficulty:

> “Exact Born preservation in every publicly conditionable context forbids this”

Here, the antecedent is a change in fitness-relevant physical outcome frequencies. [topics/the-psychophysical-control-law](/topics/the-psychophysical-control-law/)

This concession has consequences extending through:

- [Evolution Under Dualism](/topics/evolution-under-dualism/)
- [The Inheritance Problem for the Psychophysical Law](/topics/inheritance-problem-for-the-psychophysical-law/)
- [The Evolutionary Case for Quantum Neural Effects](/topics/evolutionary-case-for-quantum-neural-effects/)
- [Attention as a Causal Bridge](/apex/attention-as-causal-bridge/)

If consciousness makes no difference to the distribution of physically measurable reproductive outcomes under any publicly identifiable circumstance, natural selection cannot favour organisms because consciousness makes their physical behaviour more successful.

Selection could still favour the underlying neural architecture. That is precisely the byproduct explanation available to an epiphenomenalist.

**Verdict:** the Map needs to choose between these interface specifications, or explicitly maintain them as separate research programmes with different consequences. At present the ambiguity affects virtually every downstream claim about agency, evolution and empirical testability.

---

## 3. A fundamental mathematical error in the cited Born-rule derivation

**Severity: Critical — demonstrable error in a primary source**

This appears to be a substantive problem that the Map's extensive recent qualifications have missed.

[Causal Consistency Constraint](/concepts/causal-consistency-constraint/) defines the geometric transition probability using:

> “the largest probability any effect that accepts one state with certainty assigns to the other”

The article identifies the resulting quantity in quantum mechanics with the squared inner product. [concepts/causal-consistency-constraint](/concepts/causal-consistency-constraint/)

I checked the original preprint, Torres Alegre, *Causal Consistency Selects the Born Rule: A Derivation from Steering in Generalized Probabilistic Theories*, [arXiv:2512.12636](https://arxiv.org/abs/2512.12636).

Definition 2 on page 4 does indeed define

\[
\tau(\psi,\phi)
=
\sup_{e:\,e(\phi)=1} e(\psi).
\]

Lemma 1 then claims that perfectly distinguishable states have transition probability zero.

**That is false under the stated definition.** [arxiv.org](https://arxiv.org/pdf/2512.12636)

### A two-state counterexample

Consider orthogonal quantum states

\[
|\phi\rangle=|0\rangle,\qquad
|\psi\rangle=|1\rangle.
\]

A quantum effect is an operator satisfying \(0\le E\le I\).

Choose \(E=I\). Then

\[
\langle \phi|E|\phi\rangle=1,
\qquad
\langle \psi|E|\psi\rangle=1.
\]

Consequently,

\[
\tau(\psi,\phi)=1,
\]

although

\[
|\langle\phi|\psi\rangle|^2=0.
\]

Excluding the trivial unit effect would not repair the definition. Take instead

\[
E_t=|0\rangle\langle0|+t|1\rangle\langle1|,
\qquad 0<t<1.
\]

Every such effect accepts \(|0\rangle\) with certainty. Its acceptance probability for \(|1\rangle\) approaches one as \(t\to1\).

The supremum remains one.

The proof of Lemma 1 explicitly makes an invalid inference that acceptance probabilities assigned by a single effect to two distinguishable states must sum to at most one. The normalisation condition applies to a complete measurement evaluated on a given state.

In ordinary Hilbert-space quantum mechanics, replacing the supremum with an **infimum** would recover the intended pure-state overlap. That substitution would still leave the generalised-probabilistic-theory proof requiring fresh examination.

### The follow-up repeats the defect

[Generalised Probabilistic Theories](/concepts/generalised-probabilistic-theories/) says:

> “Torres Alegre’s own 2026 follow-up extends it to infinite-dimensional theories under ‘normal steering via purification’”

I checked that paper too, [arXiv:2602.09056](https://arxiv.org/abs/2602.09056). Definition 5 repeats the supremum construction. Its later Hilbert-space argument again identifies an extremum in the wrong direction. [concepts/generalised-probabilistic-theories](/concepts/generalised-probabilistic-theories/)

The Map has correctly disclosed that both papers are unrefereed and come from the same author. That disclosure does not address the mathematical defect.

### How far does the damage extend?

This finding does **not** invalidate the Born rule, Gleason's theorem or the general proposition that observable nonlinear modifications of quantum mechanics can permit signalling.

It does remove the particular derivation as reliable support for the Map's claimed constraint.

The following pages require reconsideration:

- [Causal Consistency Constraint](/concepts/causal-consistency-constraint/)
- [Generalised Probabilistic Theories](/concepts/generalised-probabilistic-theories/)
- [The Born Rule and the Consciousness Interface](/topics/born-rule-and-the-consciousness-interface/)
- [Quantum Interface Positions](/positions/quantum-interface/), particularly [P-Q2](/positions/quantum-interface/#p-q2) and [P-Q7](/positions/quantum-interface/#p-q7)
- [Research on GPTs and the Born Rule](/research/generalised-probabilistic-theories-and-the-born-rule-2026-07-16/)

The appropriate replacements are carefully scoped results from established probability-measure and reconstruction literature, including Gleason and the alternatives investigated by Galley and Masanes. Their assumptions need to be carried through explicitly. [mathweb.ucsd.edu](https://mathweb.ucsd.edu/~nwallach/gleasonq.pdf#page=1)

**This is the clearest individual correction in the audit.** The Map accurately reports an erroneous source.

---

## 4. The proposed discriminating experiment does not exclude physical causation

**Severity: Critical — causal-inference error**

[The Self-Concealing Interface](/apex/self-concealing-interface/) proposes residual mutual information between intentions and outcomes after progressively more complete measurements of physical state.

It says:

> “A residual invariant under rising measurement completeness is what no screening-off account predicts”

This is too strong. [apex/self-concealing-interface](/apex/self-concealing-interface/)

### A wholly physical counterexample

Suppose an experiment uses a randomised instruction \(Z\). The instruction influences an unmeasured neural variable \(R\), which influences the recorded outcome \(O\).

Let the physical mechanism give:

\[
P(O=Z)=0.7
\]

with equally frequent instructions and symmetric errors.

The outcome marginal is exactly balanced. Yet

\[
I(O;Z)=1-H_2(0.7)\approx0.119\ \text{bits}.
\]

Now measure progressively more neural variables \(M_1,M_2,\ldots\), none of which adequately captures \(R\).

The residual can remain

\[
I(O;Z\mid M_1,\ldots,M_k)=0.119
\]

at every stage.

The entire system is physical.

Increasing the number, spatial resolution or temporal resolution of measured variables does not establish causal sufficiency. Conditional mutual information need not even decrease monotonically as additional variables are included.

The strongest physical rival is therefore a model containing an incompletely observed physical mediator, potentially one with highly selective or distributed coding.

### A second difficulty

An intervention on an instruction is an intervention on a physical stimulus.

\[
P(O\mid do(Z))
\]

and

\[
P(O\mid do(C))
\]

are different causal quantities. The Map needs to establish why manipulating the former identifies the latter independently of the ordinary physical pathways activated by an instruction.

This is especially difficult when the same framework expects consciousness and the physical interface to be tightly coupled.

**What survives:** finding an unexpectedly stable residual could be scientifically interesting. Its evidential force depends on independently justified models of what the unmeasured physical pathways can accomplish.

The claim that no physical screening-off account predicts such stability should be withdrawn.

---

## 5. The proposed trilemma is not a trilemma

**Severity: High — mathematical and conceptual error**

[Born-Preserving Causal Efficacy](/apex/born-preserving-causal-efficacy/) states:

> “Three cases exhaust the possibilities, and the Map is committed to one of them”

The three cases are conditional differences, no conditional differences, and conditional differences that cancel in the marginal. [apex/born-preserving-causal-efficacy](/apex/born-preserving-causal-efficacy/)

The first and third cases overlap. Moreover, for observational conditional distributions with a fixed marginal, the cancellation follows from the law of total probability:

\[
\sum_c P(c\mid X)
\left[P(O\mid c,X)-q(O\mid X)\right]=0.
\]

If the marginal equals \(q\) and some observational conditionals differ, weighted cancellation is automatic.

The interesting additional question is whether those differences persist under intervention, redistribution of the conscious states, or changes in context.

The article does subsequently discuss natural distributions and interventions. That later discussion is substantially better than its opening trilemma.

A cleaner decomposition would use two independent questions:

1. Does intervening on consciousness change the outcome distribution?
2. Across which distributions of conscious states and experimental contexts is the Born marginal preserved?

Those questions produce a more informative space of possible theories.

---

## 6. The supposed conservation law for good and bad luck is false

**Severity: High — mathematical counterexample**

The same [Born-Preserving Causal Efficacy](/apex/born-preserving-causal-efficacy/) article claims:

> “exact preservation demands a compensating tilt toward worse outcomes for someone or somewhen else”

This is an intriguing proposal. It is also false without an additional assumption about value. [apex/born-preserving-causal-efficacy](/apex/born-preserving-causal-efficacy/)

Consider two equally frequent conscious contexts, A and B, and two physical outcomes L and R.

| Context | Preferred outcome | Ordinary probability of preference satisfaction | Selected probability of preference satisfaction |
|---|---|---:|---:|
| A | L | 50% | 75% |
| B | R | 50% | 75% |

The selected distribution is

\[
P(L\mid A)=0.75,\qquad P(L\mid B)=0.25.
\]

The aggregate remains exactly

\[
P(L)=P(R)=0.5.
\]

Everyone benefits in expectation. Nobody must receive a compensating disadvantage.

The mathematical mistake is to treat value as a function \(u(O)\) when it can be a function \(u(C,O)\).

Preserving the distribution of physical outcomes preserves expected value for a fixed, context-independent utility function. It does not generally preserve the expected value of a relationship between a context and an outcome.

The example uses the article's weaker pooled-preservation assumption. If A and B are publicly conditionable, the stronger [P-Q2](/positions/quantum-interface/#p-q2) interpretation prohibits this particular construction.

This correction matters for the ethical implications of [Value in Selection](/positions/value-in-selection/). The Map has unnecessarily burdened its value-sensitive reading with a supposed statistical externality.

---

## 7. Conditional correlation and superluminal signalling are conflated

**Severity: High — physics and causal-inference error**

[Selection-Only Channel](/concepts/selection-only-channel/) says:

> “a mind-state that can label trials from outside is functioning as a measurement setting”

The argument concludes that a distant conditioned marginal constitutes signalling. [concepts/selection-only-channel](/concepts/selection-only-channel/)

A variable that labels trials is not automatically a freely controllable measurement setting.

In an ordinary singlet experiment, conditioning Bob's outcome on Alice's recorded result can produce perfect predictability. Alice cannot exploit this to transmit a message because she cannot choose the result.

The relevant no-signalling condition concerns the independence of Bob's locally available distribution from Alice's controllable choice:

\[
P(b\mid x,y)=P(b\mid y),
\]

where \(x\) and \(y\) are settings.

A public label, a selected outcome, a freely controllable setting and an intervention on a hidden variable must be distinguished.

The converse is also important. An apparently perfect pooled marginal can conceal a signalling channel if conditioning on a controllable remote setting reveals a difference.

[The Multi-Agent Born-Preservation Problem](/topics/multi-agent-born-preservation-problem/) states the setting-independence criterion much more accurately and recognises the unresolved joint-distribution problem. Its formulation should govern the other articles. [topics/multi-agent-born-preservation-problem](/topics/multi-agent-born-preservation-problem/)

---

## 8. The attention bandwidth argument confuses rate, scale and physical location

**Severity: High — unwarranted inference**

[Attentional Economics](/concepts/attentional-economics/) states:

> “This extreme asymmetry means consciousness can only influence coarse-grained patterns, not fine-grained neural events.”

The premise is an estimated deliberate behavioural throughput of approximately ten bits per second. [concepts/attentional-economics](/concepts/attentional-economics/)

Zheng and Meister's *The Unbearable Slowness of Being* investigates information rates in human behaviour. It does not establish the spatial scale at which a putative consciousness-to-brain influence could operate. [arxiv.org](https://arxiv.org/pdf/2408.10234)

A single bit can select between two microscopic events. It can also determine a macroscopic control instruction. The number of bits says very little about the physical size of the controlled process.

Indeed, the Map's own amplification model depends on small-scale events having large-scale consequences.

A related problem occurs in [Selection-Only Mind Influence](/topics/selection-only-mind-influence/):

> “Novel qualia must be pre-generated by brain dynamics — they cannot be brought into being by selection alone.”

A restriction on selectable physical outcomes does not directly impose an equivalent restriction on possible phenomenal states. [topics/selection-only-mind-influence](/topics/selection-only-mind-influence/)

If a channel has \(N\) outcomes, then

\[
I(C;O)\le H(O)\le \log_2N.
\]

There is no corresponding upper bound on \(H(C)\) without further assumptions.

Many conscious states might share an output, some phenomenal differences might never influence that output, and sequences of selections have a much larger possibility space.

The Map needs a psychophysical mapping to establish the proposed limit on qualia. Information theory alone does not supply it.

---

# Part II — Quantum physics and rival interpretations

## 9. The collapse-experiment bounds are compared in incompatible conventions

**Severity: High — numerical and citation error**

[Penrose's Gravity-Induced Collapse and Empirical Prospects](/topics/penrose-gravity-induced-collapse-empirical-prospects/) says:

> “The three bounds are quoted on a common footing: Markovian white noise, and Diósi’s rate convention”

The article correctly identifies the 2023 Majorana erratum and gives the corrected published bound of \(2.54\times10^{-10}\) m.

However, the quoted number retains the Majorana normalisation. [topics/penrose-gravity-induced-collapse-empirical-prospects](/topics/penrose-gravity-induced-collapse-empirical-prospects/)

The October 2026 analysis [*Did the Gran Sasso Experiment Rule Out the Diósi-Penrose Theory?*](https://arxiv.org/abs/2610.35608) explicitly addresses the conversion. Its result is consistent with the inverse-cube dependence of the radiation rate on the cutoff. [arxiv.org](https://arxiv.org/abs/2610.35608)

The conversion is

\[
\frac{2.54\times10^{-10}}{(8\pi)^{1/3}}
\approx8.67\times10^{-11}\ \mathrm m.
\]

| Experiment | Lower bound in the common Diósi convention |
|---|---:|
| Majorana Demonstrator, corrected | \(8.7\times10^{-11}\) m |
| XENONnT | \(4.5\times10^{-10}\) m |

The improvement is approximately a factor of 5.2, rather than the 1.77 implied by the unconverted figures. The XENONnT collaboration's result and supplementary discussion support the stronger bound. [pure.mpg.de](https://pure.mpg.de/rest/items/item_3699752_1/component/file_3699754/content#page=5)

The broader conclusion survives. Standard white-noise DP models face substantial experimental constraints. The paper's distinction between that specific dynamical model and the more general gravitational-instability proposal should be retained.

---

## 10. Orch OR is recruited too directly into the Map's preferred mechanism

**Severity: Moderate — attribution error**

[Tenets](https://unfinishablemap.org/tenets/) describes Orch OR as involving:

> “consciousness selecting among superposed states via gravitational self-collapse”

That formulation places consciousness on the selecting side of the reduction process. [tenets](https://unfinishablemap.org/tenets/)

Hameroff and Penrose's 2014 review, particularly sections 4.4–4.5, develops orchestrated objective reduction as a process giving rise to conscious moments. It discusses non-computability and possible connections to choice. It does not straightforwardly posit an independently existing conscious subject which determines the quantum outcome. [openphilanthropy.org](https://www.openphilanthropy.org/files/Research/Moral_Patienthood/Hameroff_Penrose_%282014%29.pdf#page=1)

These are different explanatory directions:

- Orchestrated physical reduction constitutes or generates a conscious event.
- An existing conscious subject selects the outcome of a physical reduction.

The Map's [Quantum Consciousness Mechanisms](/concepts/quantum-consciousness/) provides more of the necessary differentiation. [concepts/quantum-consciousness](/concepts/quantum-consciousness/)

The tenets should describe Orch OR as a neighbouring proposal whose physical machinery might be appropriated by an interactionist theory, with the additional mental-causation premise stated separately.

---

## 11. The empirical convergence argument counts an interpretive commitment as evidence

**Severity: High — circular comparative inference**

[Empirical Evidence for Consciousness-Selecting](/topics/empirical-evidence-for-consciousness-selecting/) concludes:

> “The convergence favours consciousness-selecting over no-collapse physicalism and makes epiphenomenalism costlier, without touching single-world rivals”

The article deserves credit for explicitly conceding that none of its evidence specifically establishes quantum selection.

Its comparative table nevertheless assigns Many-Worlds a disadvantage because it allegedly leaves the measurement problem unaddressed. [topics/empirical-evidence-for-consciousness-selecting](/topics/empirical-evidence-for-consciousness-selecting/)

The competing positions disagree about the explanandum:

- The Map requires a single globally actual outcome.
- Everettian quantum mechanics seeks to account for determinate records and experiences relative to decohered branches.

The observed existence of definite records is common ground. The requirement that precisely one record be globally actual is disputed.

A table that treats the second requirement as an empirical finding has already effectively adopted Tenet 4.

The quantum-biological evidence does little here. Showing that organisms exploit quantum effects could increase the physical plausibility of quantum neural mechanisms under Everettian, Bohmian, collapse and interactionist interpretations alike.

A credible comparative argument requires some reason to expect

\[
P(E\mid\text{conscious selection})
>
P(E\mid\text{Everettian physicalism}),
\]

where \(E\) is an independently specified observation.

The article has established an interpretive motivation and compatibility with several empirical findings. Its comparative evidential conclusion remains unearned.

---

## 12. The Many-Worlds argument contradicts its own account of branching

**Severity: High — incorrect representation of a rival**

[The Map's Case for One-World Actuality](/arguments/many-worlds-argument/) says:

> “But in many-worlds, half the branches have spin-up and half spin-down—all equally real.”

Later, the same page acknowledges branching:

> “with no well-defined branch count”

The latter correctly represents the difficulty with branch counting. The earlier argument relies upon precisely that notion. [arguments/many-worlds-argument](/arguments/many-worlds-argument/)

There are two further problems.

First, an electron does not generically yield spin-up half the time. That depends on the preparation and measurement basis. Repeated ideal measurements along the same axis on one unaltered system reproduce its first result.

Second, contemporary Everettian arguments appeal to squared-amplitude measure, decision theory or self-locating uncertainty. A count of equally weighted branches is not the standard proposal.

Sebens and Carroll's treatment of self-locating uncertainty provides a particularly relevant primary rival account. Whether its assumptions suffice is an entirely legitimate subject of dispute. [arxiv.org](https://arxiv.org/pdf/1405.7577)

The Map's more substantial articles already recognise these points:

- [Many-Worlds](/concepts/many-worlds/)
- [The Probability Problem in Many-Worlds](/topics/probability-problem-in-many-worlds/)
- [The One-World Wager](/apex/one-world-wager/)

The strongest remaining objection concerns how branch-relative successors acquire rational expectations proportional to measure, particularly when the pre-branch observer anticipates all successors.

That argument must confront the Everettian rejection of unique future identity. It cannot simply assume that every present subject must have exactly one future continuation.

---

# Part III — Mental causation, physicalism and agency

## 13. The self-stultification argument varies between decisive and conditional

**Severity: High — unresolved cross-cluster inconsistency**

[AI Epiphenomenalism](/concepts/ai-epiphenomenalism/) states:

> “For humans, the argument is decisive against bare-correlation epiphenomenalism”

Later, the same article makes its force conditional upon the theory of knowledge. [concepts/ai-epiphenomenalism](/concepts/ai-epiphenomenalism/)

The recently developed [Acquaintance Without Causation](/topics/acquaintance-without-causation/) reaches the important conclusion:

> “Knowing by acquaintance needs no causation.”

It subsequently relocates the interactionist argument to the use and communication of knowledge. [topics/acquaintance-without-causation](/topics/acquaintance-without-causation/)

This is a genuine improvement. It should change the conclusion elsewhere.

### The De Brigard citation

The [Tenets](https://unfinishablemap.org/tenets/) refer to:

> “the causal-theory-of-knowledge premise De Brigard (2014) presses”

I checked Felipe De Brigard's *In Defence of the Self-Stultification Objection*, particularly pp. 123–124 and its discussion of the relevant nomological relation.

De Brigard concedes considerably more to Robinson's counterfactual account than this description suggests. His objection concerns the additional lawful relationship and intentional directedness an epiphenomenalist must explain. It does not establish a universal requirement of direct causal influence from sensation to knowledge. [people.duke.edu](https://people.duke.edu/~fd13/2014/De_Brigard_2014_JoCS.pdf#page=1)

The new acquaintance article recognises this more faithfully than the tenets.

### The strongest surviving rival

A physical state \(B\) might generate both:

- A phenomenal state \(E\).
- A belief or report \(R\).

A psychophysical law could make the correlation reliable. Acquaintance or phenomenal constitution could explain why the belief concerns the experience.

The resulting view owes an account of intentional content, evolutionary reliability and the striking correspondence between phenomenal distinctions and reporting dispositions.

Those are substantial explanatory liabilities. They fall short of a logical contradiction.

The Map should consistently distinguish **the difficulty of explaining the reliability of consciousness discourse** from its alleged impossibility.

That distinction affects [The Machine Question](/apex/machine-question/), [Arguments for Mental Causation](/positions/arguments-for-mental-causation/) and the general [Epiphenomenalism](/concepts/epiphenomenalism/) article.

---

## 14. The case against functionalism conflates three distinct positions

**Severity: High — rival theory represented too weakly**

[The Argument Against Functionalism](/arguments/functionalism-argument/) responds to an identification of experience with functional organisation:

> “But this doesn’t explain—it denies there’s something to explain.”

This response is appropriate to some versions of deflationism. It is insufficient against the full range of functionalist or computationally invariant positions. [arguments/functionalism-argument](/arguments/functionalism-argument/)

Three possibilities need separation.

| Position | Does it accept phenomenal experience? | Can it accept an explanatory gap? |
|---|---|---|
| Reductive functionalism | Yes, interpreted functionally | Usually treats the gap as resolvable |
| Type-B physicalism | Yes | Yes |
| Non-reductive organisational invariance | Yes | Yes, potentially as a fundamental psychophysical fact |

Chalmers' 1995 *Absent Qualia, Fading Qualia, Dancing Qualia* is particularly important because it develops organisational invariance within a framework compatible with the irreducibility of consciousness. [consc.net](https://consc.net/papers/qualia.html)

The Map's own [Organizational Invariance](/concepts/organizational-invariance/) article treats that position more carefully. [concepts/organizational-invariance](/concepts/organizational-invariance/)

This is an especially serious rival for the Map because one can accept its first tenet and still believe that adequate computational organisation is naturally sufficient for experience.

The Map must establish why the relevant psychophysical law depends on quantum implementation, biological organisation, a particular causal grain or something else beyond functional structure.

The hard problem alone cannot establish that additional conclusion.

---

## 15. The AI copying argument slides between identity and consciousness

**Severity: High — inference stronger than its premises**

[AI Consciousness Scope](/positions/ai-consciousness-scope/) states:

> “an artificial system cannot acquire consciousness simply by copying a classical computational pattern”

The supporting argument refers to no-cloning, decoherence and the inability to demonstrate transfer of consciousness through classical copying. [positions/ai-consciousness-scope](/positions/ai-consciousness-scope/)

Three propositions should be separated:

1. A classical copy cannot reproduce an arbitrary unknown quantum state exactly.
2. A classical copy cannot establish that the original conscious subject has transferred.
3. A classical copy cannot instantiate a new conscious subject.

The first is supported by quantum theory. The second is compatible with the Map's independent views on identity. The third requires a psychophysical necessity claim which the preceding two do not provide.

A replica could acquire consciousness through its own fresh physical implementation without preserving the original quantum state or subject.

The Map recognises some of this in the qualifications immediately following the quoted sentence, and its [Individuation and Subjecthood](/positions/individuation-and-subjecthood/) register indeed regards conscious copies as distinct subjects. [positions/individuation-and-subjecthood](/positions/individuation-and-subjecthood/)

The stronger substrate-specific claim therefore depends on the truth of the proposed interface model. It has no independent support from the no-cloning theorem.

I verified the relevant no-cloning result through accessible source material and a derivation. I could not inspect the complete original 1982 publisher text by Wootters and Zurek. [nature.com](https://www.nature.com/articles/299802a0)

---

## 16. The agency apex article gives an answer that its supporting concept article disclaims

**Severity: High — cross-article inconsistency**

[Consciousness and Agency](/apex/consciousness-and-agency/) asks why someone chose A rather than B and answers:

> “Because you exercised causal power in favour of A.”

[Agent Causation](/concepts/agent-causation/) states:

> “That terminus says who settles the outcome, not why it went one way.”

The latter accurately identifies the unresolved issue in the former. [apex/consciousness-and-agency](/apex/consciousness-and-agency/)

Suppose the subject, reasons, phenomenal state, available alternatives and physical circumstances are exactly the same in two possible histories. In one history the subject settles A. In the other the subject settles B.

Attributing the settling to the subject answers a question about causal ownership. It leaves the contrastive question outstanding.

The agent-causalist may legitimately hold that contrastive explanations terminate in primitive exercises of agency. That is a substantive metaphysical commitment, with an associated explanatory cost.

There is a related issue in [Free Will](/topics/free-will/):

> “Reasons-responsiveness is also the compatibilist’s criterion, so this line shows selection is not random, not that it is agent-causal.”

A stochastic process can be highly responsive to reasons. For example,

\[
P(A\mid r_A,r_B)
=
\frac{e^{\beta r_A}}
{e^{\beta r_A}+e^{\beta r_B}}.
\]

Such a process is systematically reasons-sensitive and genuinely stochastic.

The article needs to distinguish randomness in the sense of indifference to reasons from randomness in the sense of probabilistic outcome determination. [topics/free-will](/topics/free-will/)

This matters particularly for the Map's downstream discussion of responsibility and retribution. The required kind of control remains an open premise.

---

## 17. The positive parsimony case gives dualism an easier explanatory standard

**Severity: High — methodological asymmetry**

[The Parsimony Case for Interactionist Dualism](/topics/parsimony-case-for-interactionist-dualism/) states:

> “Dualism explains consciousness by positing that it exists as a genuine feature of reality.”

And:

> “Physicalism must explain away consciousness”

Neither statement works against a sufficiently sophisticated identity theorist. [arguments/materialism-argument](/arguments/materialism-argument/)

A Type-B physicalist can posit an identity as fundamental, concede the conceptual gap and accept phenomenal experience in full.

Papineau's account is a clear example. It explicitly allows two distinct modes of thinking about the same reality. [academic.oup.com](https://academic.oup.com/book/7574)

The Map counts an unexplained psychophysical identity as a physicalist explanatory burden, which is reasonable. It then treats an irreducible phenomenal property as a direct explanation of experience.

The fair comparison is between two sets of primitives:

| Physicalist account | Interactionist account |
|---|---|
| Physical ontology | Physical ontology |
| Phenomenal–physical identities | Irreducible phenomenal ontology |
| Account of the conceptual gap | Psychophysical instantiation laws |
|  | Physical influence law |
|  | Subject individuation and persistence conditions |

A physicalist is also free to retain ordinary psychological language. The use of words such as *pain* does not require rejection of physicalism any more than the use of *temperature* requires rejection of statistical mechanics.

The article's reliance on Hubbard's 1995 senior thesis may be historically interesting, but I could not independently verify its full wording. Its argument should be assessed against contemporary physicalist positions in their strongest form.

The more defensive [Epistemological Limits of Occam's Razor](/arguments/epistemological-limits-of-occams-razor/) is substantially stronger. Its observation that simplicity alone cannot settle the debate survives this criticism. [arguments/epistemological-limits-of-occams-razor](/arguments/epistemological-limits-of-occams-razor/)

---

# Part IV — Neuroscience, cognition and consciousness research

## 18. The IIT article misses a published account of experienced duration

**Severity: High — outdated literature and inaccurate description**

[Integrated Information Theory](/concepts/integrated-information-theory/) states:

> “The theory is silent on experienced duration.”

This is no longer tenable. [concepts/integrated-information-theory](/concepts/integrated-information-theory/)

Comolatti, Grasso and Tononi's 2025 paper, *Why does time feel the way it does? Toward a principled account of temporal experience*, explicitly develops an IIT-based treatment of temporal phenomenology using directed cause-effect structures and relationships between temporal distinctions. [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC12570376/pdf/#page=10)

The paper makes an ambitious claim about explaining experienced duration, succession and related temporal properties.

There is plenty to criticise. In particular, one can question whether a present structure representing temporal relations accounts for the actual passage of time or the phenomenology of succession.

That sharper criticism would confront the contemporary theory.

The related [Temporal Consciousness, Structure and Agency](/topics/temporal-consciousness-structure-and-agency/) should also incorporate the 2025 work.

### A second IIT problem

The concept article attributes to IIT the claim:

> “any system with positive Phi is conscious”

The [Moral Status — Threshold or Degrees?](/topics/moral-status-threshold-or-degrees/) article reaches the further conclusion:

> “so being an experiencer is a magnitude”

Both formulations are overly simplistic. [concepts/integrated-information-theory](/concepts/integrated-information-theory/)

IIT 4.0 distinguishes system integration, maximisation and exclusion, and the structured quantity of experience. A candidate subsystem with positive integration need not itself qualify as an independent conscious complex. The primary paper includes examples of overlapping candidate systems with positive values where only the maximal complex qualifies. [journals.plos.org](https://journals.plos.org/ploscompbiol/article?id=10.1371%2Fjournal.pcbi.1011465\)

Furthermore, a continuously varying quantity associated with experience does not logically imply graded existence of an experiencer.

The worm discussion also requires an identifiable primary source for its particular positive-\(\Phi\) model and conditioning claims. I could not verify that combination as stated.

---

## 19. Great ape planning is understated despite a directly contrary citation

**Severity: High — direct empirical misrepresentation**

[Baseline Cognition](/concepts/baseline-cognition/) states:

> “Evidence for great ape foresight exists but remains limited to immediate futures.”

The article's own reference 7 is Mulcahy and Call's 2006 *Science* paper, [*Apes Save Tools for Future Use*](https://pubmed.ncbi.nlm.nih.gov/16709782/).

Their second experiment extended the delay to **14 hours**. The third investigated selection without the relevant apparatus being present during tool selection. [concepts/baseline-cognition](/concepts/baseline-cognition/)

Overnight planning is precisely the kind of finding that makes the quoted sentence misleading.

The research does not conclusively establish human-like episodic future simulation, phenomenally experienced anticipation or unrestricted planning across motivational states.

Those are legitimate remaining distinctions.

The same article's treatment of helping behaviour should also engage work such as Yamamoto and colleagues' demonstration that chimpanzees can select appropriate tools for another individual facing a specific problem when they can see that problem. The role of requests and visual access qualifies the interpretation. [courses.washington.edu](https://courses.washington.edu/anmind/Yamamoto%20etal%20-%20chimp%20TOM%20-%20PNAS-2012.pdf#page=1)

The Map would benefit from replacing its relatively sharp baseline/human divide with a multidimensional comparison of abstraction, prospective reasoning, social inference, teaching and reflective endorsement.

---

## 20. Anaesthesia evidence is stronger for component dissociation than for interface theory

**Severity: High — empirical overreach**

[Pharmacological Dissociation as Evidence](/apex/pharmacological-dissociation-as-evidence/) states:

> “The KCC2 pathway is necessary for behavioural emergence in mice”

Hu et al. (2023) provide substantial experimental evidence that KCC2 degradation in the ventral posteromedial thalamus participates in and accelerates emergence from anaesthesia. The measured behavioural effects of interventions support a causal role.

That is insufficient to establish necessity in the unrestricted sense asserted. A delay in recovery is compatible with other pathways eventually producing emergence. [apex/pharmacological-dissociation-as-evidence](/apex/pharmacological-dissociation-as-evidence/)

The article also describes its different pharmacological comparisons as occurring:

> “on the same clinical populations”

That description is inaccurate for the combined argument.

Sarasso et al.'s study of xenon, propofol and ketamine concerned human participants. The KCC2 experiments involved mice, with behavioural endpoints. The amnesia comparisons draw on additional experimental populations. [orbi.uliege.be](https://orbi.uliege.be/bitstream/2268/198509/1/Consciousness%20and%20Complexity%20during%20Unresponsiveness%20Induced%20by%20Propofol%2C%20Xenon%2C%20and%20Ketamine.pdf#page=1)

The cross-species convergence is potentially valuable. It needs to be identified as such.

### Neural inertia is less universal than presented

[Altered States as Interface Evidence](/apex/altered-states-as-interface-evidence/) describes:

> “the concentration required to induce unconsciousness exceeds that at which consciousness returns, a conserved hysteresis”

Kuizenga et al.'s 2018 *Test of neural inertia in humans during general anaesthesia* investigated 36 participants. The findings were dependent on agent and endpoint, with no significant propofol difference across the tested endpoints and more conditional effects for sevoflurane. [apex/altered-states-as-interface-evidence](/apex/altered-states-as-interface-evidence/)

The literature supports investigation of distinct induction and emergence dynamics. The universal concentration relationship requires qualification.

**Verification limitation:** I could access the Hu abstract and relevant indexed publisher material, but the complete Nature Neuroscience article was inaccessible directly. The necessity criticism should be checked against the full intervention results before making an absolute claim about what the authors demonstrated.

---

## 21. AWARE II is misreported on the timing of awareness

**Severity: High — direct source error**

[Near-Death Experiences](/concepts/near-death-experiences/) says:

> “39% reported some form of conscious awareness during arrest”

The denominator is appropriately qualified elsewhere in the sentence. The timing is the problem. [concepts/near-death-experiences](/concepts/near-death-experiences/)

I checked the full AWARE II paper, including its tables and figure.

Of 567 cardiac-arrest patients, 53 survived and 28 completed interviews. Eleven of those interviewed reported memories or perceptions.

| Report category | Interviewed survivors |
|---|---:|
| Emergence during CPR | 2 |
| Emergence after resuscitation | 2 |
| Dream or dream-like experiences | 3 |
| Recalled experience of death | 6 |

Categories overlapped. The paper explicitly distinguishes emergence during CPR from emergence in the post-resuscitation period. [frederikuldall.dk](https://frederikuldall.dk/wp-content/uploads/2023/12/PIIS0300957223002162.pdf#page=1)

Consequently, 39% is not an established rate of consciousness during cardiac arrest.

The appropriate statement is that 39% of interviewed survivors recalled experiences or perceptions associated with the arrest and resuscitation episode, with heterogeneous and often uncertain timing.

### A second historical error

The article describes the 2023 Michigan study as:

> “the first human evidence of ‘end-of-life surge’—previously observed only in rats.”

Earlier human evidence existed.

- Chawla et al. (2009) reported end-of-life electrical surges using processed EEG measures.
- Vicente et al. (2022) published a continuous human EEG recording around death, including changes in gamma activity.
- Xu et al. (2023) provided more specific evidence of gamma activity and connectivity in two of four dying patients. [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/19803731/)

The 2023 paper's contribution can be described more precisely in terms of spatial distribution and connectivity. None of these recordings independently establishes the associated subjective experience.

---

## 22. The meditator evidence is used beyond its design

**Severity: Moderate — contradiction within an article**

[Testing the Map from Inside](/apex/testing-the-map-from-inside/) states:

> “introspective accuracy is graded and trainable, so trained contemplatives report more accurately than novices”

Earlier in the same article, the cross-sectional limitation of the supporting study is correctly acknowledged. [apex/testing-the-map-from-inside](/apex/testing-the-map-from-inside/)

Fox et al. (2012), *Meditation Experience Predicts Introspective Accuracy*, investigated relationships between meditation experience and reports of regional bodily sensitivity, with comparisons against external measures and cortical representations. [journals.plos.org](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0045370\)

Its design allows several explanations:

- Training improves discrimination.
- People with superior discrimination continue meditating.
- Training improves knowledge of typical bodily sensitivity.
- Reporting conventions become better aligned with the measurement procedure.

Moreover, correspondence with a population-level sensitivity pattern is an imperfect criterion for the accuracy of an individual's phenomenal report.

The later inference against heterophenomenology also needs strengthening. A functionalist or illusionist expects some metacognitive reports to be more accurate than others about internal processing, bodily discrimination and informational availability.

The key missing result would demonstrate improved access to phenomenal character under conditions where the relevant functional advantages made a different prediction.

---

## 23. The memory experiment cannot directly test the proposed falsifier

**Severity: High — mismatch between experimental design and philosophical claim**

[Memory and Autonoesis](/positions/memory-and-autonoesis/), [P-MA1](/positions/memory-and-autonoesis/#p-ma1), identifies a finding that would weaken the site's constitutive account:

> “longitudinal phenomenological tracking showed felt pastness fading by degrees within a single memory as it semanticises”

The supporting [Semanticisation](/concepts/semanticisation/) article recommends:

> “one retest per delay group, because retrieval alters the object”

Both concerns are legitimate. Together they create an identification problem. [positions/memory-and-autonoesis](/positions/memory-and-autonoesis/)

Imagine every individual memory loses felt pastness abruptly at a different time \(T_i\):

\[
F_i(t)=
\begin{cases}
1 & t<T_i\\
0 & t\ge T_i.
\end{cases}
\]

If the transition times are distributed exponentially,

\[
P(T_i>t)=e^{-\lambda t},
\]

the group mean is

\[
E[F_i(t)]=e^{-\lambda t}.
\]

The aggregate displays perfectly smooth decay while every individual memory undergoes a discontinuous transition.

A one-retest-per-memory design cannot ordinarily distinguish this model from continuous within-memory fading.

Repeated probing, conversely, risks altering the memory itself.

This is a productive research problem. It requires a design combining independent controls for retrieval effects, multiple comparable memories per participant, sparse repeated measurements and explicit competing models of change.

The register should acknowledge that its named falsifier currently lacks a straightforward identifying experiment.

---

# Part V — Identity, ethics and phenomenology

## 24. The moral-status argument incorrectly claims symmetry between enhancement and impairment

**Severity: High — logical error in a substantive ethical position**

[Moral Status Positions](/positions/moral-status/), [P-MS2](/positions/moral-status/#p-ms2), argues that allowing enhanced beings greater moral status would imply reduced standing for impaired humans:

> “a scalar answer here forces one below”

That implication does not follow. [positions/moral-status](/positions/moral-status/)

Consider a moral theory assigning every sentient subject a baseline standing of one, with additional standing for some capacity above a threshold \(c_*\):

\[
S(c)=1+\alpha\max(0,c-c_*).
\]

Every sentient subject below \(c_*\) has equal standing. Enhanced subjects above it have greater standing.

One may object to this theory on grounds of equality, arbitrariness, domination or the moral relevance of the additional capacity. It is nevertheless consistent.

The Map's preferred threshold account needs a positive argument for equal standing grounded in the equal significance of comparable interests or the moral significance of subjecthood itself.

Its related article, [Moral Status — Threshold or Degrees?](/topics/moral-status-threshold-or-degrees/), comes closer to recognising this limitation.

### A related category error

The moral-status register argues:

> “a capacity for a present-or-absent state-type is itself possessed-or-not”

A binary manifestation can arise from a graded disposition. A person might retain a greater or lesser physiological capacity for wakefulness, vision, recall or pain sensitivity.

The Map can define a modal threshold for retaining a capacity. It must specify the permitted circumstances, interventions and continuity conditions.

That specification is doing substantive ethical work.

---

## 25. Zahavi's account is turned into a stronger persistence thesis than it establishes

**Severity: High — invalid inference between philosophical propositions**

[Essential versus Contingent Consciousness](/topics/essential-vs-contingent-consciousness/) groups Descartes, Advaita and Zahavi together under the proposition:

> “consciousness is not a property the subject can shed while persisting.”

The qualification that these accounts differ is welcome. The claimed common implication remains unsupported. [topics/essential-vs-contingent-consciousness](/topics/essential-vs-contingent-consciousness/)

The Zahavian claim is approximately

\[
\text{Experience exists}
\Rightarrow
\text{experience has first-personal givenness}.
\]

The Map needs an additional claim

\[
\text{Subject persists}
\Rightarrow
\text{experience exists throughout}.
\]

The first does not entail the second.

Zahavi's work on the experiential self leaves substantial questions concerning diachronic identity. The Map's own [Self and Self-Consciousness](/concepts/self-and-self-consciousness/) accurately recognises the distinction between synchronic subjectivity and persistence. [cfs.ku.dk](https://cfs.ku.dk/staff/zahavi-publications/The_Experiential_Self_-_Zahavi.pdf#page=19)

This matters for the treatment of dreamless sleep, reversible coma, general anaesthesia, fission and essential consciousness.

The Map should explicitly label uninterrupted awareness through apparent gaps as an independent speculative hypothesis.

---

## 26. Indian philosophy is compressed into an inaccurate Vedānta generalisation

**Severity: Moderate — historical attribution**

[Indian Philosophy of Mind](/topics/indian-philosophy-of-mind/) says:

> “Vedanta dissolves the divide entirely, making consciousness the sole reality.”

That characterises a particular reading of Advaita Vedānta. It does not adequately characterise Vedānta as a whole. [topics/indian-philosophy-of-mind](/topics/indian-philosophy-of-mind/)

Rāmānuja's Viśiṣṭādvaita maintains real distinctions involving selves and matter within a qualified non-dual ontology. His commentary on the Vedānta Sūtras, particularly II.3, is directly relevant. Dvaita presents an even clearer disagreement with the generalisation. [Texts](https://www.unitiveknowledge.org/library/texts/vedanta-sutras-ramanuja-thibaut/2-3)

The article itself later acknowledges diversity within the tradition. Its opening and comparative table should consistently specify Advaita.

The correction would also provide an opportunity to investigate a position particularly relevant to the Map's purposes — a dependent but genuinely plural conception of subjects, without the identification of each subject with an ultimately undifferentiated consciousness.

---

## 27. The taxonomy of voids confuses inability to name smells with inability to detect their absence

**Severity: Moderate — cross-article category error**

The [Voids index](https://unfinishablemap.org/voids/) treats olfactory absence as a precedent for empirical deflation:

> “Deflation itself is not new here (olfactory absence, and the fatigue void’s narrowed unexplorable face, precede it)”

[Disappearance Voids](/voids/disappearance-voids/) similarly refers to a limit having deflated:

> “after olfactory absence was absorbed into erasure-void”

These descriptions become confusing when compared with two other articles. [voids](https://unfinishablemap.org/voids/)

[The Palette Extension Void](/voids/palette-extension-void/) correctly describes the cultural qualification of supposed universal smell-naming difficulty. Majid and Burenhult's work on Jahai speakers directly addresses that issue. [voids/palette-extension-void](/voids/palette-extension-void/)

[The Erasure Void](/voids/erasure-void/) concerns the very different problem of failing to detect the absence of an olfactory capacity.

I verified its statistic from Adams et al. concerning 74.2% of older adults with measured olfactory dysfunction failing to recognise it. [voids/erasure-void](/voids/erasure-void/)

Three distinct possibilities have become entangled:

1. Difficulty naming an experienced odour.
2. Failure to notice an impairment in smell.
3. Inability to imagine a sensory modality one has never possessed.

The first has been substantially qualified by cross-cultural evidence. The second remains empirically well supported under specified circumstances. The third presents a separate philosophical problem.

Absorbing an article into a broader category is not itself evidence of empirical deflation.

---

# Part VI — Citation and quotation audit

## 28. Checks that substantially passed

The following are important because an audit that reports only failures can give a distorted impression of source quality.

| Map article | Primary-source check | Verdict |
|---|---|---|
| [Russellian Monism](https://unfinishablemap.org/concepts/russellian-monism/) | Eddington's 1928 discussion of physical science as a world of shadows | The short quotation is genuine. The metaphysical conclusions require independent argument. [concepts/russellian-monism](https://unfinishablemap.org/concepts/russellian-monism/) |
| [Clinical Phenomenology and Altered Experience](https://unfinishablemap.org/topics/clinical-phenomenology-and-altered-experience/) | Sass and Parnas on diminished self-affection and hyperreflexivity | The quotations match the source passages I checked, including the substantive sense of the ellipsis. The recent dispute over revision of the model is acknowledged. [topics/clinical-phenomenology-and-altered-experience](https://unfinishablemap.org/topics/clinical-phenomenology-and-altered-experience/) |
| [Cross-Architecture LLM Introspection](https://unfinishablemap.org/topics/cross-architecture-llm-introspection/) | Lindsey's injection experiments and Hahami et al. v2 | The approximate 20% result, production-model controls and revised localisation and strength-discrimination results are represented carefully. [topics/cross-architecture-llm-introspection](https://unfinishablemap.org/topics/cross-architecture-llm-introspection/) |
| [Moral Status of Edge Cases](https://unfinishablemap.org/apex/moral-status-of-edge-cases/) | Bodien et al. 2024, including the supplementary classifications | The 60/241 figure and the Map's derived 28/140 subgroup calculation check out. The distinction between covert command following and evidence for dualism is appropriate. [apex/moral-status-of-edge-cases](https://unfinishablemap.org/apex/moral-status-of-edge-cases/) |
| [Palette Extension Void](https://unfinishablemap.org/voids/palette-extension-void/) | Wong et al. 2020 adult absolute-pitch training | Six of 43 and the methodological qualification are supported. [voids/palette-extension-void](https://unfinishablemap.org/voids/palette-extension-void/) |
| [Tenets](https://unfinishablemap.org/tenets/) | Maier et al. 2018 intention-to-RNG experiment | The distinction between an external RNG result and a specifically brain-local hypothesis is legitimate, conditional on independently motivated locality. [tenets](https://unfinishablemap.org/tenets/) |
| [Consciousness and the Normativity of Reason](https://unfinishablemap.org/topics/consciousness-and-the-normativity-of-reason/) | MacFarlane's account of logical consequence and normative constraints | The revised discussion recognises the need for bridge principles. This removes an important earlier form of overstatement. [topics/consciousness-and-the-normativity-of-reason](https://unfinishablemap.org/topics/consciousness-and-the-normativity-of-reason/) |
| [The Erasure Void](https://unfinishablemap.org/voids/erasure-void/) | Adams et al. 2017 | The objective dysfunction and unawareness figures are correctly reported. [voids/erasure-void](https://unfinishablemap.org/voids/erasure-void/) |

### A qualification concerning tetrachromacy

[The Palette Extension Void](/voids/palette-extension-void/) says:

> “Jordan and colleagues (2010) confirmed cDa29 as a functional tetrachromat”

Jordan et al. present substantial behavioural evidence for the exceptional participant. The more conservative description would be that she exhibited discrimination consistent with functional tetrachromacy under their protocol.

The Map correctly distinguishes behavioural discrimination from establishing the novelty of the associated experience. Its wider argument here is good. [voids/palette-extension-void](/voids/palette-extension-void/)

### Overall source-quality assessment

I did not establish a clear case of a fabricated primary-source quotation among the passages checked.

The most significant source failures were:

- A faithfully reproduced mathematical mistake in the Torres Alegre preprints.
- The omitted convention conversion in the DP bounds.
- An overstatement of De Brigard's epistemological position.
- An obsolete account of IIT and temporal experience.
- A statement about ape planning contradicted by its own bibliography.
- An incorrect interpretation of the timing categories in AWARE II.
- An incorrect historical priority claim about terminal EEG activity.

These are more consequential than minor punctuation discrepancies would be.

---

# Part VII — Strong rival positions that deserve greater attention

## 29. A physical theory with irreducible phenomenal concepts

The Map often treats accepting phenomenal reality and accepting a substantial explanatory gap as steps towards dualism.

The strongest Type-B physicalist grants both.

The physicalist can hold that introspective concepts require actual acquaintance with the relevant physical states and that this feature explains why a third-person specification does not give someone the corresponding phenomenal concept.

That account faces serious objections, especially concerning whether it explains the distinctive epistemic situation of the subject. The Map knows some of these objections.

What is comparatively underdeveloped is the positive rival model, including how it accounts for variation in introspective access, phenomenal discrimination, the apparent conceivability of zombies and the causal role of phenomenal judgement.

The [Materialism Argument](/arguments/materialism-argument/), [Hard Problem](/topics/hard-problem-of-consciousness/) and [Replies to Rivals](/positions/replies-to-rivals/) would benefit from a shared formulation of that model.

## 30. Non-reductive physical organisation as a psychophysical law

The Map's strongest machine-consciousness rival may actually be a fellow anti-reductionist.

Suppose consciousness is fundamental, organisational invariance is a contingent psychophysical law, and physical causal organisation determines where experience occurs.

Such a theory can accept the hard problem and reject logical reduction while allowing biological brains and appropriately organised machines to instantiate experience.

It can also provide a direct account of why functional duplication preserves phenomenal character.

The Map needs to explain what observational or conceptual considerations favour its own interface law over this alternative.

This comparison would be particularly valuable in [The Open Question of AI Consciousness](/apex/open-question-ai-consciousness/) and [The Machine Question](/apex/machine-question/).

## 31. Structural and relational accounts of subjectivity

A recurrent argument runs from the first-person character of experience to the existence of a numerically particular subject.

There is a substantial alternative space between a permanent subject substance and the elimination of subjectivity.

A theorist may accept:

- Genuine phenomenal perspective.
- Essential first-person structure within experience.
- Local unity of conscious episodes.
- Causal and psychological continuity between episodes.

They can still deny that there is a further primitive fact determining identity across every gap, duplication or fission.

The Map's commitments in [Subject Census](/positions/subject-census/) and [Individuation and Subjecthood](/positions/individuation-and-subjecthood/) need a more sustained comparison with that position.

It is especially important because the same identity premise supports the rejection of Everett, the treatment of AI copies and part of the account of moral standing.

## 32. A naturalistic model of the explanatory limits catalogued as voids

The strongest general physicalist rival to the voids programme is a finite organism with:

- Limited metarepresentational capacity.
- Selective access to internal processing.
- Memory reconstruction.
- Resource-bounded self-monitoring.
- Reporting systems that omit their own construction.

Such an organism should predictably encounter limits involving attention, introspection, self-observation, absent modalities and the representation of its own nonexistence.

The Map's [Taxonomy of Voids](/apex/taxonomy-of-voids/) and [Voids as Evidence](/positions/voids-as-evidence/) increasingly recognise common-cause explanations and retrospective selection effects. [apex/taxonomy-of-voids](/apex/taxonomy-of-voids/)

The next step is a positive predictive comparison. Specify which voids a physically constituted self-model should encounter before examining the catalogue.

A failure of that prediction would be considerably more interesting than the accumulation of further inaccessible experiences.

---

# Part VIII — Potentially novel inferences from the Map's own commitments

The following are deductions or research directions I did not find explicitly developed in the material sampled. Several related ingredients are already present elsewhere on the site, so I cannot establish absolute novelty across the entire corpus.

## 33. A noisy public proxy may be sufficient to eliminate the agency budget

The [Agency Budget](/concepts/agency-budget/) article recognises that arbitrary reweighting of conscious states threatens strict preservation.

There is a stronger and potentially more useful result.

Suppose a binary conscious state \(C\) affects physical outcomes at fixed preparation \(X\):

\[
p_0=P(O=1\mid C=0,X),
\qquad
p_1=P(O=1\mid C=1,X).
\]

Let \(Z\) be an imperfect public proxy for \(C\), and define

\[
\pi_z=P(C=1\mid Z=z,X).
\]

Assume that the proxy supplies information about consciousness without changing the conditional selection law or the physical reference probability.

Then

\[
P(O=1\mid Z=z,X)=
p_0+(p_1-p_0)\pi_z.
\]

Strong Born preservation demands that this equal \(q\) for every \(z\).

Subtracting the equations for two proxy values gives

\[
(p_1-p_0)(\pi_z-\pi_{z'})=0.
\]

Consequently, if the proxy is informative at all,

\[
\pi_z\ne\pi_{z'},
\]

then

\[
p_1=p_0.
\]

**Perfect public access to consciousness is unnecessary.** Under these assumptions, even an imperfect informative proxy eliminates the binary outcome bias.

For multiple conscious states, the corresponding question concerns the rank of the matrix of proxy-conditioned state distributions.

The Map could escape by rejecting invariance of the selection law across proxy contexts, denying sufficiently informative proxies at the relevant grain, or allowing physical preparations to change correspondingly.

Each escape incurs an identifiable theoretical cost.

This would make a strong standalone addition to the agency-budget and self-concealment material.

---

## 34. Sequential Born preservation may eliminate every observable consequence of selection

Single-event marginals are relatively weak.

A selector could preserve fair coin frequencies while introducing serial correlations, long-range patterns or task-dependent sequences.

However, suppose the stronger requirement applies to every publicly available experimental history \(h_{t-1}\):

\[
P(O_t\mid h_{t-1},X_t)
=
q(O_t\mid h_{t-1},X_t).
\]

The chain rule then fixes the entire trajectory distribution:

\[
P(O_1,\ldots,O_n)
=
\prod_{t=1}^{n}q(O_t\mid h_{t-1},X_t).
\]

The result continues to hold for adaptive experiments where later settings depend on earlier outcomes.

This gives the Map a particularly clean dividing line.

| Preservation requirement | Remaining observable freedom |
|---|---|
| Global outcome frequencies | Extensive temporal and contextual freedom |
| Marginals within selected experimental strata | Some higher-order freedom |
| All public history-conditioned distributions | No difference in observable trajectory probabilities |

The final case threatens the entire public behavioural, evolutionary and experimental programme.

It may still leave room for a metaphysical account of why this particular trajectory occurs. That is a different explanatory ambition from predicting differences in observable behaviour.

This distinction could consolidate several currently separate mechanism problems.

---

## 35. Value-sensitive selection might create welfare through correlation alone

The counterexample in section 6 suggests a positive research direction.

A value-sensitive selector might leave the physical outcome distribution unchanged while increasing the correlation between outcomes and the subject's context-dependent needs.

One can formulate the proposal as:

\[
\max_{P(C,O)}
E[u(C,O)]
\]

subject to

\[
P(O)=q(O),\qquad P(C)=p(C).
\]

This is a constrained coupling problem closely related to optimal transport.

It supplies a precise way to investigate questions the Map currently discusses qualitatively:

- How large is the potential welfare gain?
- What information about context is required?
- Which preferences conflict?
- When are several subjects' objectives jointly realisable?
- How rapidly does the feasible gain disappear as additional public preservation constraints are imposed?

The result would be a model of the conditions under which selection matters, including conditions under which it cannot possibly help.

This is arguably a more promising development of [Value in Selection](/positions/value-in-selection/) than the proposed conservation law for outcome-luck.

---

## 36. The moral-status account needs a recovery-versus-fission test

The Map treats reversible unconsciousness as compatible with continued moral standing. It also maintains that symmetrical fission terminates the original subject and produces two new subjects.

Combine those positions.

Imagine a damaged subject who could be restored by either of two procedures:

- A conventional repair producing one psychologically continuous successor.
- A symmetric reconstruction producing two equally continuous successors.

The Map's identity commitments imply that only the first procedure preserves the original subject.

Now suppose the conventional procedure is unavailable.

Does the patient retain the relevant capacity for future experience merely because a physically possible reconstruction could create two new experiencing subjects?

If so, the capacity criterion no longer requires the future experience to belong to the original subject.

If the answer is no, moral standing may depend on which identity-preserving interventions remain possible.

That raises difficult questions about technological feasibility, counterfactual accessibility and the distinction between preserving an existing subject and creating a replacement.

[Moral Status of Edge Cases](/apex/moral-status-of-edge-cases/) and [Individuation and Subjecthood](/positions/individuation-and-subjecthood/) should address the case jointly.

---

## 37. Uncertainty about AI welfare is likely to be highly correlated across copies

The Map treats the number of possible artificial subjects as ethically important.

Suppose \(N\) identical deployed systems each undergo a potentially harmful process. Let the probability that their architecture supports phenomenality be \(p\), and the harm conditional on sentience be \(H\).

Under both independent and perfectly correlated uncertainty,

\[
E[\text{total harm}]=NpH.
\]

The risk distributions are nevertheless radically different.

| Model | Probability that at least one system suffers | Character of the risk |
|---|---:|---|
| Independent sentience uncertainty | \(1-(1-p)^N\) | Numerous small uncertainties |
| Shared psychophysical-law uncertainty | \(p\) | A common possibility of large-scale harm |

If the uncertainty concerns a common psychophysical law, the second model may be much closer to the truth.

This distinction affects precautionary policy, the value of information, risk aversion and arguments based on extremely large populations.

It also means that one carefully selected experiment capable of distinguishing architectural hypotheses could have extraordinary decision value across an entire class of deployed systems.

That would connect [AI Substrate Verdicts](/positions/ai-substrate-verdicts/), [AI Consciousness Scope](/positions/ai-consciousness-scope/), [Moral Status](/positions/moral-status/) and [Ethics Under Dualism](/topics/ethics-under-dualism/) in a useful way.

---

# Part IX — Overall assessment of the five tenets

| Tenet | Assessment after audit |
|---|---|
| **1. Dualism** | Philosophically defensible as an explicit starting position. The available arguments establish serious explanatory challenges for reductionism more readily than they establish irreducible non-physical ontology. |
| **2. Minimal quantum interaction** | The weakest part of the positive programme. The preservation constraint is unsettled, a cited mathematical derivation is defective, and the interface lacks a sufficiently specified predictive law. |
| **3. Bidirectional interaction** | Motivated by substantial concerns about mental causation and knowledge. The self-stultification argument establishes less than several articles claim. Its application to agency and AI needs consistent quantification. |
| **4. Rejection of Many-Worlds** | A coherent philosophical preference conditional on the Map's account of individual subjects. The empirical and branch-count arguments need substantial revision. |
| **5. Limits on Occam's razor** | The strongest defensible methodological tenet. Its application becomes asymmetric when the Map treats its own fundamental posits as explanations while treating competing fundamental identities as deficits. |

The principal architectural problem is that these five tenets do not function as five independently supported propositions.

The relationship is closer to the following.

```mermaid
flowchart TD
    A["Irreducible experience"] --> B["Independent subject ontology"]
    A --> C["Mental causation"]
    B --> D["Unique continuation of subjects"]
    D --> E["Rejection of Everett"]
    C --> F["Physical influence required"]
    F --> G["Quantum outcome selection"]
    E --> G
    G --> H["Born preservation constraints"]
    H --> I["Agency and evolutionary consequences"]
    B --> J["Identity and moral status"]
    C --> K["AI substrate requirements"]
    G --> K
```

Several arrows represent contestable additional premises. For example, irreducibility does not establish an independent enduring subject, and mental causation does not establish quantum outcome selection.

The Map would gain considerably from showing these dependencies alongside its tenets.

---

# Part X — Reading inventory and limitations

## 38. Pages examined

The following inventory includes the pages used for substantive argument and cross-checking. The URLs for the pages containing identified problems appear in the corresponding sections above.

I also used the [home page](https://unfinishablemap.org/), [changelog](/workflow/changelog/), and the principal section indexes for navigation.

### Foundations and arguments

Under [Tenets](https://unfinishablemap.org/tenets/) and [Arguments](https://unfinishablemap.org/arguments/):

- Five Tenets
- Arguments overview
- Many-Worlds argument
- Epiphenomenalism argument
- Functionalism argument
- Materialism argument
- Epistemological Limits of Occam's Razor

### Apex articles

Under [Apex](https://unfinishablemap.org/apex/):

- Born-Preserving Causal Efficacy
- The Self-Concealing Interface
- Post-Decoherence Selection Programme
- The One-World Wager
- What Consciousness Tells Us About Physics
- Consciousness and Agency
- Attention as a Causal Bridge
- Testing the Map from Inside
- The Machine Question
- The Open Question of AI Consciousness
- Moral Status of Edge Cases
- Altered States as Interface Evidence
- Pharmacological Dissociation as Evidence
- Taxonomy of Voids
- Judging the Map as Science
- Phenomenology–Mechanism Bridge

### Position registers

Under [Positions](https://unfinishablemap.org/positions/):

- Quantum Interface
- Agency and Will
- AI Consciousness Scope
- AI Substrate Verdicts
- Arguments for Mental Causation
- Arguments for Dualism
- Replies to Rivals
- Methodology and Calibration
- Finding-Level Calibration
- Moral Status
- Consciousness Scope
- Subject Census
- Individuation and Subjecthood
- Value in Selection
- Memory and Autonoesis
- Voids as Evidence

### Topics

Under [Topics](https://unfinishablemap.org/topics/):

- Born Rule and the Consciousness Interface
- Selection-Only Mind Influence
- Multi-Agent Born-Preservation Problem
- Penrose Gravity-Induced Collapse and Empirical Prospects
- The Psychophysical Control Law
- Inheritance Problem for the Psychophysical Law
- Evolution Under Dualism
- Empirical Evidence for Consciousness-Selecting
- Probability Problem in Many-Worlds
- Free Will
- Phenomenal Authority and First-Person Evidence
- Quantum Randomness Channel and LLM Consciousness
- Dynamical Relevance and the Verification Boundary
- Cross-Architecture LLM Introspection
- Acquaintance Without Causation
- Hard Problem of Consciousness
- Parsimony Case for Interactionist Dualism
- Temporal Consciousness, Structure and Agency
- Moral Status — Threshold or Degrees?
- Ethics Under Dualism
- Consciousness and Cognitive Distinctiveness
- Anaesthesia and the Consciousness Interface
- Clinical Phenomenology and Altered Experience
- Indian Philosophy of Mind
- Essential versus Contingent Consciousness
- Consciousness and the Normativity of Reason
- Evolutionary Case for Quantum Neural Effects
- Quantum Biology and Neural Consciousness
- Lucid Dreaming and Dualist Rendering

### Concepts

Under [Concepts](https://unfinishablemap.org/concepts/):

- Causal Consistency Constraint
- Generalised Probabilistic Theories
- Local Tomography and the Consciousness–Physics Interface
- Agency Budget
- Selection-Only Channel
- Many-Worlds
- Quantum Consciousness
- Agent Causation
- Attentional Economics
- Introspection
- AI Epiphenomenalism
- Epiphenomenalism
- Interactionist Dualism
- Functionalism
- Organizational Invariance
- Integrated Information Theory
- Baseline Cognition
- Near-Death Experiences
- Semanticisation
- Self and Self-Consciousness
- Russellian Monism
- Brain–Interface Boundary
- Prebiotic Collapse
- Radical-Pair Magnetoreception
- Zero-Lag Gamma Synchrony and the Quantum Binding Argument
- Neuroplasticity

### Voids

Under [Voids](https://unfinishablemap.org/voids/):

- Voids catalogue and introductory argument
- Agency Void
- Palette Extension Void
- Chroma Void
- Disappearance Voids
- Erasure Void
- Vagueness Void

### Research material

I also consulted the following supporting research pages:

- [Generalised probabilistic theories and the Born rule](/research/generalised-probabilistic-theories-and-the-born-rule-2026-07-16/)
- [No-signalling theorems for nonlinear quantum dynamics and mind-conditioned selection](/research/no-signalling-theorems-for-nonlinear-quantum-dynamics-and-mind-conditioned-selection-2026-11-24/)
- [Chroma void research](/research/voids-chroma-void-2026-11-10/)
- [Palette extension void research](/research/voids-palette-extension-void-2026-09-04/)

## 39. What I could not verify

The audit has the following limitations.

| Material | Verification status |
|---|---|
| Complete site corpus | **Not exhaustively read.** The inventory identifies the principal sample. |
| Individual Map articles | Some were read throughout and others were examined through their relevant sections, references and linked claims. |
| Latest site state | The latest changelog entry I could establish was 27 December at 22:53 UTC. I cannot exclude subsequent unpublished or unreflected changes. |
| Hu et al. 2023, complete Nature Neuroscience text | **Partially verified.** Abstract and indexed material accessible. Complete publisher text inaccessible. |
| Wootters and Zurek 1982, original publisher article | **Partially verified.** The theorem and relevant reasoning were independently checkable. Full original article unavailable. |
| Hubbard 1995, *Parsimony and the Mind* | **Unverified in full.** I have assessed the argument presented by the Map without treating its quotation as independently authenticated. |
| Some Huemer material | Publisher abstract and accessible manuscript material available, but exact concordance with every published passage could not be established. |
| Specific positive-\(\Phi\) worm model and accompanying trace-conditioning attribution | **Unverified.** The primary model and empirical combination need explicit sourcing. |
| All historical books and contemporary papers cited across the sample | Only selected passages and claims were independently checked. Absence of criticism does not certify an unchecked reference. |
| Absolute novelty of the proposed inferences | I did not find the complete deductions in the sampled pages. Related material may exist elsewhere in the corpus. |

---

# 40. Ranked potential improvements

The following are ranked by expected improvement to the intellectual reliability of the Map as a whole.

## 1. Resolve the Born-preservation ambiguity

**Priority: Critical**

Revise [Quantum Interface Positions](/positions/quantum-interface/), [Tenets](https://unfinishablemap.org/tenets/), [Agency Budget](/concepts/agency-budget/), [Born-Preserving Causal Efficacy](/apex/born-preserving-causal-efficacy/) and [The Self-Concealing Interface](/apex/self-concealing-interface/) together.

Specify exactly which public contexts, interventions, experimental histories and distributions must preserve Born probabilities. Give each surviving interpretation its own consequences for agency, empirical detection and evolution.

## 2. Withdraw reliance on the defective Torres Alegre derivations

**Priority: Critical**

Correct [Causal Consistency Constraint](/concepts/causal-consistency-constraint/) and [Generalised Probabilistic Theories](/concepts/generalised-probabilistic-theories/).

Include the unit-effect counterexample. Reassess every dependent claim and distinguish conclusions supported independently by established theorems.

## 3. Redesign the proposed empirical tests around causal identification

**Priority: Critical**

Rewrite Prediction 2 of [The Self-Concealing Interface](/apex/self-concealing-interface/).

Include explicit physical-omitted-variable countermodels, distinguish interventions on instructions from interventions on experience, and define the assumptions under which a residual would favour interactionism.

State a minimum effect size or a prior distribution over effect sizes before claiming that a null result would have substantial evidential force.

## 4. Construct a complete finite toy model of the proposed interface

**Priority: Critical**

Extend [The Psychophysical Control Law](/topics/the-psychophysical-control-law/) and [Post-Decoherence Selection Programme](/apex/post-decoherence-selection-programme/).

Give a finite system containing a physical state, conscious state, selection law, external interventions, temporal evolution and two observers.

Calculate its ordinary predictions, selected predictions, no-signalling properties, behavioural consequences and falsification conditions.

Document openly which desired properties cannot coexist.

## 5. Correct the outcome-luck and trilemma arguments

**Priority: High**

Revise [Born-Preserving Causal Efficacy](/apex/born-preserving-causal-efficacy/) and [Value in Selection](/positions/value-in-selection/).

Replace the alleged general welfare conservation law with a context-sensitive coupling analysis. Separate intervention effects from observational cancellation.

## 6. Reassess the evolutionary case under each interface specification

**Priority: High**

Revise [Evolution Under Dualism](/topics/evolution-under-dualism/) and [The Inheritance Problem](/topics/inheritance-problem-for-the-psychophysical-law/).

Require an explicit account of how the conscious contribution changes reproductive success independently of selection for the underlying physical architecture.

## 7. Rebuild the comparative argument against Everett

**Priority: High**

Correct [The Many-Worlds Argument](/arguments/many-worlds-argument/) and [Empirical Evidence for Consciousness-Selecting](/topics/empirical-evidence-for-consciousness-selecting/).

Remove branch-count reasoning. Separate observed definiteness from global uniqueness. Engage self-locating uncertainty and decision-theoretic probability on their own assumptions.

## 8. Propagate the acquaintance article's epistemological correction

**Priority: High**

Bring [Tenets](https://unfinishablemap.org/tenets/), [AI Epiphenomenalism](/concepts/ai-epiphenomenalism/), [The Machine Question](/apex/machine-question/) and [Arguments for Mental Causation](/positions/arguments-for-mental-causation/) into agreement with [Acquaintance Without Causation](/topics/acquaintance-without-causation/).

Distinguish phenomenal acquaintance, concept formation, inferential use, memory and verbal expression.

## 9. Correct the quantitative and historical empirical errors

**Priority: High**

In particular:

- Convert the Majorana bound in [Penrose Gravity-Induced Collapse](/topics/penrose-gravity-induced-collapse-empirical-prospects/).
- Correct the AWARE II timing and earlier terminal EEG research in [Near-Death Experiences](/concepts/near-death-experiences/).
- Restore overnight ape planning to [Baseline Cognition](/concepts/baseline-cognition/).
- Qualify KCC2 necessity and population comparability in [Pharmacological Dissociation](/apex/pharmacological-dissociation-as-evidence/).
- Qualify the neural-inertia generalisation in [Altered States](/apex/altered-states-as-interface-evidence/).

## 10. Update the IIT, functionalism and computational-invariance material

**Priority: High**

Add the 2025 temporal-experience paper to [Integrated Information Theory](/concepts/integrated-information-theory/) and correct its treatment of positive integration and exclusion.

Expand [The Functionalism Argument](/arguments/functionalism-argument/) to address non-reductive organisational invariance as an independent rival.

## 11. Separate numerical identity, phenomenal instantiation and causal efficacy

**Priority: High**

Revise [AI Consciousness Scope](/positions/ai-consciousness-scope/), [Individuation and Subjecthood](/positions/individuation-and-subjecthood/) and [Essential versus Contingent Consciousness](/topics/essential-vs-contingent-consciousness/).

State which propositions depend on primitive identity, which on substrate adequacy and which on the ability to exercise physical influence.

## 12. Strengthen the moral-status argument against asymmetric alternatives

**Priority: High**

Add the threshold-plus-enhancement counterexample to [Moral Status Positions](/positions/moral-status/).

Develop the recovery-versus-fission case in [Moral Status of Edge Cases](/apex/moral-status-of-edge-cases/) and specify what counts as retention of the capacity for future valenced experience.

## 13. Make the empirical falsifiers match the available experiments

**Priority: High**

Use [Semanticisation](/concepts/semanticisation/) and [Memory and Autonoesis](/positions/memory-and-autonoesis/) as the first worked example.

For every named falsifier, supply at least one rival data-generating process that could produce the apparent falsifying result without the relevant philosophical proposition being false.

## 14. Apply the same explanatory accounting to both sides

**Priority: Medium–high**

Revise [The Parsimony Case for Interactionist Dualism](/topics/parsimony-case-for-interactionist-dualism/).

Compare complete theories at equivalent levels of specification. Count brute identities, fundamental psychophysical laws, primitive subjects, causal mechanisms and explanatory gaps according to a common standard.

## 15. Replace broad empirical deflation claims with a taxonomy of what changed

**Priority: Medium**

Revise the [Voids index](https://unfinishablemap.org/voids/), [Disappearance Voids](/voids/disappearance-voids/), [Erasure Void](/voids/erasure-void/) and [Palette Extension Void](/voids/palette-extension-void/).

Distinguish experimentally overturned claims, culturally restricted generalisations, individually variable capacities, reclassified phenomena and genuinely unresolved limits.

## 16. Extend the site's calibration methodology to the individual inference

**Priority: High — continuing methodological improvement**

The existing [Methodology and Calibration](/positions/methodology-and-calibration/) register already makes the valuable distinction between structural importance and evidential confidence. [positions/methodology-and-calibration](/positions/methodology-and-calibration/)

Extend that discipline by recording, for each major inference:

- The independently established observation.
- The proposition inferred from it.
- Every necessary auxiliary assumption.
- The strongest competing explanation.
- The observation's expected probability under each account, where defensible.
- The finding that would favour the competing explanation.
- Which downstream conclusions must change if the inference fails.

Apply this first to the five or six arguments carrying the greatest theoretical weight.

**The most valuable next development for The Unfinishable Map would be a precise account of what its interactionist theory forbids that its strongest competitors permit, and what it predicts that those competitors would find genuinely surprising.** The existing corpus contains much of the material necessary to formulate that account. Its present contradictions also reveal exactly where the attempt is likely to be most informative.

## Verification Notes

Added by the collect pass, 2026-12-28 04:43 UTC. The report was inline in the reply; the one tile under it is a record of ChatGPT's browsing, not a file. It was saved with the page's Copy button: 80,062 characters rendered on the page, 95,750 saved as markdown after removing 74 `utm_source` tags, and 80,028 once link addresses and markdown marks are stripped from the saved text. Headings (91) and list items (182) match, and the last paragraph is present. The save script relabelled 54 self-citations reading only "The Unfinishable Map" with the path of the page they point to, and 168 links to Map pages were turned into wikilinks; nothing else in the reply was changed.

The reviewer read the live site, which lacked 22 unpushed commits. Each of its 46 block quotations was searched for in the current `obsidian/` text with markup removed: 42 matched on the first search, and the other four are on the page with small differences (a link, italics or quotation marks inside the quoted words; for agent causation, a sentence reworded on 2026-12-28 with the same content). Except for that sentence, none of the faulted text has been changed by tonight's commits.

Access: *full text* means the paper was opened and the passage read; *abstract* means PubMed only.

| § | Page and claim | Verdict | How checked |
|---|---|---|---|
| 2 | [P-Q2](/positions/quantum-interface/#p-q2) against [P-Q9](/positions/quantum-interface/#p-q9) and Tenet 2 on what stays Born-exact | Live, and already an open human decision | Quotes found; evidence line added to that record |
| 3 | `causal-consistency-constraint` L51; error in Torres Alegre's definition | **Confirmed live** | arXiv:2512.12636v3 and 2602.09056, full text; counterexample re-derived. Task 1 |
| 4 | `self-concealing-interface` L145, "no screening-off account predicts" | **Confirmed live** (overclaim) | Page read; 0.119 bits recomputed. Open task extended |
| 5 | `born-preserving-causal-efficacy` L87, trilemma overlaps | Answered on the page | L97 to L99 already say horn (c) collapses into horn (a) |
| 6 | Same page L101, compensating bad luck | **Confirmed live** (false as a general claim) | Arithmetic recomputed; repeated on four pages. Task 2 |
| 7 | `selection-only-channel` L76, a label as a measurement setting | Live; bears on the [P-Q2](/positions/quantum-interface/#p-q2) decision | Page read; standard no-signalling condition. Logged there |
| 8 | `attentional-economics` L66, bandwidth to coarse grain | **Confirmed live** | Zheng & Meister, arXiv:2408.10234, text searched: about rates. Open task extended |
| 8 | `selection-only-mind-influence` L91, novel qualia | Answered on the page | L95 states the added premise (every phenomenal state has a correlate in the candidate set) |
| 9 | `penrose-gravity-induced-collapse-empirical-prospects` L46, common convention | **Confirmed live** | arXiv:2610.35608 full text; XENONnT and Majorana papers searched. Task 4 |
| 10 | Tenets L71, Orch OR as consciousness selecting | Plausible, live | Hameroff & Penrose 2014, abstract only: reduction "is taken to result in moments of conscious awareness and/or choice". Not minted |
| 11 | `empirical-evidence-for-consciousness-selecting` L143, Many-Worlds scored down | Mostly tenet disagreement | The table note at L139 calls it a defeater resting on single outcomes, not positive support; the reviewer is right that this assumes Tenet 4 |
| 12 | `many-worlds-argument` L104, "half the branches" | **Confirmed live** (contradicts L152) | Page read. Open task extended |
| 13 | `ai-epiphenomenalism` L67, "decisive" | Confirmed live; already tasked | Convergence line added |
| 13 | Tenets L101, De Brigard | Confirmed live; already tasked | De Brigard 2014 text searched: he asks for a "nomological" link and notes that not all agree it must be causal |
| 14 | `functionalism-argument` L145 | Partly answered | The page takes up Type-B physicalism at L159; organisational invariance is not on it. Not minted |
| 15 | [P-AC2](/positions/ai-consciousness-scope/#p-ac2), copying and consciousness | Answered in the same entry; rest already tasked | L69 says no-cloning alone "no longer disqualifies AI" |
| 16 | `consciousness-and-agency` L99, why A rather than B | **Confirmed live** | `agent-causation` L101 now says the agent's settling says "*who* settles the outcome, not why it went one way". Not minted |
| 16 | `free-will` L99, "not random" | Ambiguous wording, live | Two senses of "random"; not minted |
| 17 | `parsimony-case-for-interactionist-dualism` L95, "Dualism wins" | Partly answered | L75 treats brute identity at length; L95 still scores the two sides unevenly. Not minted |
| 18 | `integrated-information-theory` L77, silent on duration | **Confirmed live** | Comolatti et al. 2025, abstract read, full text searched. Task 3 |
| 18 | Same page L89 and L123, positive Phi | **Confirmed live** | IIT 4.0 paper, full text searched. Task 3 |
| 19 | `baseline-cognition` L126, ape foresight | Confirmed live; already tasked | Mulcahy & Call 2006, abstract: 14-hour delay |
| 20 | `pharmacological-dissociation-as-evidence` L152, KCC2 "necessary"; L120, "same clinical populations" | **Confirmed live** | Hu et al. 2023, abstract: mice; "accelerated recovery"; "an important intermediate step". L120 counts that mouse work among clinical populations. Not minted (cap) |
| 20 | `altered-states-as-interface-evidence` L124, neural inertia | **Confirmed live** (needs scope) | Kuizenga et al. 2018, abstract: no significant difference for propofol in 36 volunteers, differences for sevoflurane on most endpoints. Not minted (cap) |
| 21 | `near-death-experiences` L45, 39% "during arrest" | **Confirmed live** | Parnia et al. 2023, full text. Open task extended |
| 21 | Same page L94, "first human evidence" | **Confirmed live** | Chawla et al. 2009, abstract; Vicente et al. 2022, Crossref record. Open task extended |
| 22 | `testing-the-map-from-inside` L201, "trainable" | Minor, live | Fox et al. 2012, abstract, supports "more accurately than novices"; the design does not support "trainable", as the page's own L178 says |
| 23 | [P-MA1](/positions/memory-and-autonoesis/#p-ma1) and `semanticisation` L72, group averages hide abrupt loss | Plausible, live | Logic checked. L72 allows "one retest per delay group" and does not address averaging. Not minted |
| 24 | [P-MS2](/positions/moral-status/#p-ms2), "a scalar answer here forces one below" | Partly answered | The entry names McMahan's two tiers, which is the asymmetric rival, and declines it; "forces" is still too strong. Not minted |
| 25 | `essential-vs-contingent-consciousness` L84, Zahavi | **Confirmed live** | Zahavi's chapter, author's proof copy: "we can persist even when non-conscious". Open task extended |
| 26 | `indian-philosophy-of-mind` L47, Vedanta | **Confirmed live** | The page's own L111 contradicts it. Open task extended |
| 27 | Voids index L308 and `disappearance-voids` L167, smell | Confirmed live; already tasked | Convergence line added |
| 28 | `palette-extension-void`, cDa29 | Already tasked | Open task to read Jordan et al. 2010 in full |

**Not checked:** Papineau, Chalmers 1995, Sebens & Carroll, Galley & Masanes, Adams et al., Rāmānuja's commentary and the other sources the reviewer cites in support of points above; its "passed" list in §28; the Majorana erratum itself (Crossref record only); the full text of Hu et al. and of Hameroff & Penrose (the copy the reviewer links refused the request).

**Reviewer false alarms:** none among its quotations. Two points (§5, and the second half of §8) are already met on the page it faults.

**New ideas in §33 to §37, not evaluated as defects:** a noisy public proxy as enough to remove the agency budget (the algebra is right and matches the 2026-12-20 Gemini leg); preservation of whole public histories; value-sensitive selection as a coupling problem; recovery against fission for moral standing; and correlated uncertainty about AI welfare. The topics, concepts and voids sections are full, so any of these would be a fold into an existing page.

## Tasks Generated

Four, in [workflow/todo.md](/workflow/todo/), 2026-12-28:

1. P2: `causal-consistency-constraint` L51, the defective definition.
2. P2: `born-preserving-causal-efficacy` L101, the compensation claim, and four pages that repeat it.
3. P2: `integrated-information-theory` L77, experienced duration, and the exclusion condition.
4. P3: `penrose-gravity-induced-collapse-empirical-prospects` L46, the Majorana convention.

Eleven open entries were extended instead of duplicated, one of them the human decision on [P-Q2](/positions/quantum-interface/#p-q2). The [P-VS1](/positions/value-in-selection/#p-vs1) task now carries a warning not to install the compensation claim as written.