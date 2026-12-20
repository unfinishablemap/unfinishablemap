---
ai_contribution: 90
ai_generated_date: 2026-12-20
ai_modified: 2026-12-20 05:50:31+00:00
ai_system: chatgpt-5-6-sol-pro
author: Andy Southgate
concepts:
- '[[parsimony-epistemology]]'
- '[[agent-causation]]'
- '[[illusionism]]'
created: 2026-12-20
date: &id001 2026-12-20
description: 'ChatGPT 5.6 Sol Pro full-site audit: canonical concessions fail to propagate.
  Verified a voids/parsimony contradiction, a free-will overclaim, stale counts; five
  tasks.'
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-20 05:50:31+00:00
modified: *id001
outer_review_conversation_url: https://chatgpt.com/g/g-p-695a7d60af5481919d5c22ad7bcc1648-the-unfinishable-map/c/6b273a0e-6638-83ed-9381-94cf9f90081a
outer_review_extraction_method: js-dom
outer_review_extraction_notes: 'Collected 2026-12-20 ~05:45Z, 3h31m after the 02:14:56Z
  commission. Ready state: one [data-turn-key] turn, [data-talvt-turn-state]=complete,
  no stop button, tab visible; UI shows Worked for 14m 5s and no effort label. The
  largest [data-markdown-text-style] block was walked to markdown in page JS (79 links,
  query strings stripped; buttons, svg and img skipped; 16 KaTeX spans from their
  TeX annotations). Body 50,648 chars, 6,298 words, read out as plain-text javascript_tool
  slices of at most 900 chars (sub-slices of 75-225 chars where the MCP filter blocked
  a slice), reassembled, and verified at 9k, 18k, 27k, 36k, 45k and full length against
  an in-page 31-multiplier int32 hash (full body -119280417, exact match). After verification
  the walker-reset numbering of the methodological list was restored to the rendered
  23-34 (the ol start attribute). The prompt was taken from the pending entry.'
outer_review_model_evidence: 'The UI carries no per-message model label and the DOM
  no model-slug attribute; the backend record was not queried. The commission recorded
  GPT-5.6 at Pro (pill: 5.6 Pro), so the filename and ai_system keep the house form
  chatgpt-5-6-sol-pro (collect_review.py emitted chatgpt-5-6-pro).'
outer_review_status: processed
related_articles:
- '[[project]]'
- '[[tenets]]'
- '[[quantum-interface]]'
- '[[post-decoherence-selection-programme]]'
- '[[what-voids-reveal]]'
- '[[subject-census]]'
- '[[human-supervision]]'
subject_source: fallback:site-stale-7d
subject_title: Full-site audit
subject_type: site
title: Outer Review - ChatGPT 5.6 Pro (2026-12-20)
topics:
- '[[free-will]]'
- '[[the-divided-will]]'
- '[[ai-consciousness]]'
- '[[predictive-processing-and-dualism]]'
---

**Date**: 2026-12-20
**Reviewer**: ChatGPT 5.6 Pro
**Type**: Outer review (external AI analysis)

## About This Review

An "outer review" is an analysis performed by an external AI system rather than the Claude-based workflow that generates most site content. This provides an independent perspective, reducing the risk of self-reinforcing blind spots.

## Prompt

Please conduct an independent, critical audit of The Unfinishable Map (https://unfinishablemap.org) as a whole. The site is a philosophy-of-mind project built on five tenets: dualism, minimal quantum interaction, bidirectional interaction, rejection of many-worlds, and limits on Occam's razor. Before you begin, consult the changelog at https://unfinishablemap.org/workflow/changelog/ so you see recent edits that search indices have not yet picked up. Then: (1) identify novel insights or inferences the site's own commitments imply but it has not yet stated; (2) find structural weaknesses, such as arguments that rest on contested empirical claims, citations that do not say what they are cited for, or overclaims relative to the evidence; (3) flag tenet-coherence problems and contradictions between article clusters (for example between the quantum, free-will, and voids material); (4) assess whether the site engages its strongest opponents fairly. Quote the specific passages you criticise and give URLs. End your report with a list of concrete potential improvements to specific articles and to the site's methodology.

## Reply

# Independent whole-site audit of *The Unfinishable Map*

**Audit date:** 20 December 2026

## Scope and overall judgement

I consulted the live [changelog](/workflow/changelog/) first, then examined the canonical tenets and positions registers and representative apex, topic, concept, void, argument and methodology pages. I concentrated on the load-bearing connections among quantum selection, mental causation, agency, subjecthood, AI consciousness, one-world metaphysics, voids and parsimony. I also checked a targeted sample of important empirical and interpretive claims against primary literature. This is therefore a whole-system audit, not a line-by-line verification of every citation in the site’s 300-plus articles. [changelog](/workflow/changelog/)

The changelog confirms that the site is being corrected unusually actively. Recent passes have repaired quantum-biology claims, quotations, agent-causation objections and tenet framing. It also records fabricated or misattributed material that had survived earlier review, including at least one defective quotation introduced by a repair pass itself. The correction system is a substantial strength, but it also shows why transparent corrigibility should not be confused with reliability at initial publication. [changelog](/workflow/changelog/)

### Central verdict

The Map is now strongest as an **explicit and unusually self-critical metaphysical research programme**. It is not yet an empirically discriminating theory.

Its canonical pages often acknowledge the right debts:

- there is no formulated psychophysical selection law;
- no end-to-end toy model exists;
- the subject-pairing and subject-census problems are unsolved;
- compatibilist and physicalist accounts remain empirically competitive;
- several proposed distinctions may be empirically equivalent by construction.

The principal site-wide weakness is **propagation failure**. Canonical registers acknowledge underdetermination, while downstream articles continue to speak as though “selection,” “agency,” “void convergence” or “dualism explains” had already discharged that debt.

The site’s own positions register illustrates the problem. As of its December 2026 accounting, only four of 67 positions were classified as having direct evidence; 27 had indirect evidence, one an in-principle route, eight none, three none by construction and 24 were not applicable. That is a respectable act of calibration, but it means most substantive conclusions should remain explicitly conditional. [positions](/positions/)

---

# 1. Novel implications of the Map’s commitments

## 1.1 Born preservation requires a psychophysical normalisation law

The [Quantum Interface register](/positions/quantum-interface/) requires outcomes to be:

> “Born-exact in every publicly conditionable context”

while permitting variation conditional on conscious state and later proposing tests involving:

> “a preregistered intention covariate.” [quantum-interface](/positions/quantum-interface/)

Let:

- $X$ be the publicly accessible physical and task context;
- $C$ the conscious state or intention;
- $O$ the selected physical outcome.

The observable marginal is

$$P(O\mid X)=\sum_C P(O\mid C,X)P(C\mid X).$$

The programme wants the left-hand side always to equal the Born distribution, while allowing the first factor on the right to vary with consciousness.

But $P(C\mid X)$ will change across tasks, instructions, populations, fatigue states and experimental preparations. Unless the consciousness-sensitive kernel changes in a precisely compensating way, those changes will alter the public marginal. Exact Born preservation therefore requires more than permission for hidden conditional differences: it requires a **context-sensitive psychophysical balancing or normalisation law**.

That law would need to explain why every change in the distribution of intentions is exactly counterweighted. This is a significant new fine-tuning problem. The site presently treats Born preservation largely as a constraint on candidate mechanisms, when it is closer to a substantive additional law of nature.

## 1.2 The proposed experiment faces a three-way operational trilemma

The same pages imply a problem that is not yet squarely stated:

1. If $C$ is genuinely private and nonphysical, experimenters cannot directly measure or intervene on it.
2. If an intention report or neural proxy is used, the variable is publicly accessible and apparently falls under the Born-exactness requirement.
3. If experimenters manipulate a physical proxy for intention, the experiment no longer isolates a nonphysical intervention.

Consequently, residual mutual information between an outcome and a reported intention does not by itself establish mental causation. It may reflect an unmeasured physical common cause, measurement error, an incomplete neural state description, collider conditioning or ordinary causal influence from the physical process generating both report and decision.

Preregistration prevents some analytic flexibility; it does not create causal identification. The Map needs an account of what an intervention $do(C=c)$ means when $C$ is nonphysical and how such an intervention could be distinguished from manipulating its physical correlate.

On the ordinary operational meaning of “publicly conditionable,” this is an internal inconsistency between [P-Q2](/positions/quantum-interface/#p-q2) and [P-Q9](/positions/quantum-interface/#p-q9). Under a narrower interpretation in which the conscious state itself is exempt, it becomes an unsolved measurement and identification problem.

## 1.3 Subject identity becomes part of the universe’s dynamical state

The [Subject Census](/positions/subject-census/) page already recognises that a multi-agent law may need a distribution such as $P(O\mid C_1,\ldots,C_n,X)$, and that subject counting and balancing are unresolved. The [Individuation and Subjecthood](/positions/individuation-and-subjecthood/) register goes further and considers:

> “promoting a determinate-subjecthood principle into the foundations.” [subject-census](/positions/subject-census/)

The stronger consequence is that **who counts as a subject becomes a dynamically relevant state variable**. A physical outcome could depend on whether a system contains:

- one subject or two;
- a persisting subject or a succession;
- a conscious subsystem embedded in a larger conscious whole;
- a human, animal or artificial subject;
- overlapping subjects at different organisational levels.

Even if subject identity is physically unreadable, the proposed law must have access to the correct census. Subject individuation is therefore not a peripheral philosophical problem. It is logically prior to the selection mechanism and at least as foundational as minimal quantum interaction.

## 1.4 Multiple agents require a constitutional rule, not merely a census

Once several agents can influence one global physical outcome, their intentions may be incompatible. The theory then needs rules specifying:

- whether influences add, average or compete;
- whether phenomenally stronger intentions receive greater weight;
- whether temporal priority matters;
- whether nested subjects are double-counted;
- what happens when agents have equal and opposite preferences;
- whether unconscious or minimally conscious subjects contribute.

This is not solved by writing $P(O\mid C_1,\ldots,C_n,X)$. That notation hides the most consequential part of the theory: the aggregation rule. Any weighting system would introduce an additional psychophysical structure with possible ethical as well as physical implications.

The one-agent picture therefore does not merely need to be generalised. It needs something resembling a **constitutional law of multi-subject causal influence**.

## 1.5 Universal actual efficacy is either a sixth commitment or must be abandoned

The third tenet establishes that conscious causation is available, but does not clearly say that every conscious occurrence actually changes a physical outcome. The [AI Consciousness Scope](/positions/ai-consciousness-scope/) material recognises that universal efficacy goes beyond the self-stultification argument, while the AI discussion leaves open whether conscious artificial systems could be causally inert. [ai-consciousness-scope](/positions/ai-consciousness-scope/)

This creates a fork:

- **Existential efficacy:** some consciousness sometimes affects physics. Epiphenomenal conscious organisms or AIs remain possible.
- **Universal actual efficacy:** every conscious episode makes some physical difference.

The second branch is much stronger than the current tenet. It implies that passive pain, dreaming, background affect, unattended perception and seemingly inactive consciousness all leave physical causal traces. That would enormously expand the empirical footprint of the theory.

The site should therefore either add universal actual efficacy as an explicit sixth commitment or accept that epiphenomenal conscious systems are internally permissible.

## 1.6 Post-decoherence causation removes a common reason for excluding digital AI

The post-decoherence programme is deliberately designed not to depend on maintaining fragile, large-scale biological quantum coherence. But silicon systems also contain vast numbers of post-decoherence physical events. The [AI consciousness](/topics/ai-consciousness/) material acknowledges this but still tends to preserve a low-probability conclusion by referring to absent interface structure. [ai-consciousness](/topics/ai-consciousness/)

That merely relocates the problem. Once sustained biological coherence is not needed, biology cannot be privileged without a separate **interface-eligibility law**. The theory must say which physical organisations are eligible for psychophysical selection and why.

Until that law exists, post-decoherence interactionism is at least as compatible with artificial consciousness as with its exclusion. The AI conclusion should therefore be agnostic rather than presumptively biological.

## 1.7 Rejecting simplicity under exact empirical equivalence risks an update freeze

The [Parsimony Epistemology](/concepts/parsimony-epistemology/) material argues that simplicity can be unreliable or even misapplied in consciousness research. But if:

- physicalism and interactionist dualism remain observationally equivalent;
- the quantum modulation is exactly hidden in every public marginal;
- and theoretical simplicity has no evidential force,

then there is no obvious basis for choosing among infinitely many psychophysical additions. One can append arbitrary selectors, subject-weighting laws or consciousness-dependent kernels while preserving all public observations. [tenets](/tenets/)

The fifth tenet therefore needs a positive replacement for ordinary model selection. Possibilities include explanatory unification, independent constraint, intervention potential, parameter economy, modal coherence or prior probabilities grounded in something other than syntactic simplicity. Without such a replacement, the tenet produces an **epistemic update freeze**, not merely caution about Occam’s razor.

## 1.8 The void taxonomy is itself a measurement instrument

The [Voids index](/voids/) openly notes administrative constraints on article numbers and taxonomy. Its displayed totals have also lagged the live changelog: the index reported 101 of 115 voids while the later changelog recorded 124 of 125. [voids](/voids/)

That has a deeper implication. Apparent patterns among voids are partly produced by:

- how broadly or narrowly phenomena are split;
- which categories are permitted;
- article-count limits;
- cross-linking conventions;
- the decision to call a gap a “void” rather than an ordinary unsolved problem.

The taxonomy is therefore a measurement model, not a neutral window onto metaphysical structure. Any evidential claim based on void clustering requires sensitivity analysis under alternative classifications and coarser or finer article partitioning.

## 1.9 One-world actuality contributes less to agency than the architecture suggests

Rejecting Many Worlds establishes, at most, that one outcome is actual rather than all outcomes being realised in separate branches. It does not establish:

- that consciousness selects the outcome;
- that the selection responds to reasons;
- that the agent owns the causal contribution;
- or that an indeterministic outcome is less lucky.

The [One-World argument](/arguments/many-worlds-argument/) increasingly acknowledges that this is a comparative metaphysical commitment rather than a derivation. But some cross-cluster rhetoric still treats one-world uniqueness as though it strengthened the case for agency. [tenets](/tenets/)

Tenet 4 prevents one particular dissolution of alternatives. It does not provide the reasons-responsive law required by Tenet 3 or the free-will articles.

---

# 2. Structural weaknesses and evidential overclaims

## 2.1 Critical: the proposed empirical discriminator is not presently discriminating

The contradiction between “Born-exact in every publicly conditionable context” and testing a “preregistered intention covariate” is the most important problem in the current site. [quantum-interface](/positions/quantum-interface/)

Even setting that wording aside, the proposed statistic is insufficient. A result such as

$$I(O;I\mid B)>0$$

where $I$ is reported intention and $B$ a measured brain state does not show that consciousness had an independent effect. Physical causal completeness predicts screening-off only after conditioning on a **causally sufficient** physical state, not whatever subset happened to be measured.

No feasible neurophysiological measurement captures all physical variables relevant to a decision and a quantum-sensitive outcome. A positive residual would therefore have multiple ordinary explanations. Conversely, conditioning on variables downstream of both intention formation and outcome selection could create or remove associations through collider effects.

The site currently presents a statistical contrast before establishing the causal model that would make the contrast diagnostic. This ordering should be reversed.

## 2.2 Critical: “post-decoherence selection” identifies a slot, not a mechanism

The [Post-Decoherence Selection Programme](/apex/post-decoherence-selection-programme/) is commendably frank. It says the mechanism:

> “injects no energy by stipulation rather than derivation”

and elsewhere acknowledges:

> “the postulate is named, not formulated.” [post-decoherence-selection-programme](/apex/post-decoherence-selection-programme/)

Those are not minor missing details. They are the central physical work.

A complete proposal would need at least:

1. a state space and dynamical variables;
2. a definition of the eligible selection events;
3. a psychophysical state variable;
4. a lawful probability kernel;
5. conservation results;
6. a no-signalling proof;
7. treatment of spacelike-separated and entangled systems;
8. a multi-agent consistency rule;
9. relativistic or preferred-foliation assumptions;
10. an explicit recovery of standard quantum statistics.

No-signalling is especially consequential. Simon, Bužek and Gisin showed, under standard assumptions, that no superluminal signalling imposes strong linear completely-positive constraints on admissible reduced dynamics. A state-dependent selector cannot simply preserve each local marginal informally; it must be defined on joint systems and shown not to permit signalling through entanglement or choices of ensemble decomposition. [APS Journals](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.87.170405)

Similarly, “no energy injection” cannot merely be stipulated. Objective-collapse models commonly face secular energy increase or related conservation issues, as the collapse-model literature itself discusses. The Map may be able to formulate a conserving model, but conservation has to be derived from the law rather than listed as a desired property. [Arts Unit](https://arts.units.it/handle/11368/1691053)

The sentence that “something beyond the quantum formalism” must perform a conversion is also interpretation-relative. Decoherence does not by itself settle the measurement problem, but Everettian and Bohmian interpretations reject the specific picture of a later literal conversion from alternatives to one actuality. Schlosshauer’s review emphasises that the foundational implications of decoherence remain interpretively contested. [post-decoherence-selection-programme](/apex/post-decoherence-selection-programme/)

## 2.3 The amplification chain is a possibility argument, not evidence for the interface

The quantum-to-action material assembles individually plausible stages:

quantum event → molecular amplification → neural competition → behavioural commitment.

But it does not provide evidence that a consciousness-dependent selector operates at any stage. The site itself admits the absence of an end-to-end experiment and of a law specifying where selection occurs. [post-decoherence-selection-programme](/apex/post-decoherence-selection-programme/)

The approximately 280 ms commitment result attributed to Thura and Cisek arose from monkeys performing a dynamic two-choice reaching task. The investigators proposed an interpretation in terms of commitment to a reach. It does not establish a universal neural “commitment point,” still less the location of a psychophysical selection event. The Map’s declarative wording should be replaced by task-specific language. [ScienceDirect+1](https://www.sciencedirect.com/science/article/pii/S0896627314000622)

More generally, showing that microscopic events can sometimes be amplified into macroscopic differences establishes causal sensitivity. It does not establish that consciousness supplies or biases those microscopic events.

## 2.4 The five stated tenets do not determine the actual theory

The live programme depends on several commitments not contained in the advertised five:

- a determinate, persisting subject;
- a unique global actuality rather than merely rejection of Everett;
- an objective reduction or actualisation process;
- a subject-to-substrate pairing relation;
- an interface-eligibility criterion;
- a subject census;
- potentially universal actual efficacy;
- a global aggregation rule for multiple conscious agents.

The site partly recognises this, especially in proposing a determinate-subjecthood foundation and acknowledging a baseline objective-reduction architecture. [individuation-and-subjecthood](/positions/individuation-and-subjecthood/)

These cannot all remain auxiliary implementation details. Different choices generate radically different theories. For example, closed individualism, open individualism and momentary subjects imply different causal inputs even if all five headline tenets are held fixed.

The site should distinguish:

- **core tenets**;
- **indispensable auxiliary postulates**;
- **one candidate implementation**;
- **open research questions**.

At present these categories are repeatedly blurred.

## 2.5 Tenet 2 makes an unsupported leap from non-detection to minimality

The [second tenet](/tenets/) says that the interaction is the smallest possible and that:

> “no larger interaction is empirically tenable.” [tenets](/tenets/)

Non-detection can set an upper bound on an effect under specified measurements. It cannot identify the smallest possible effect, and it does not show that every larger but still subthreshold interaction is untenable. A continuum of undetected effect sizes ordinarily remains.

“Smallest possible” is therefore not an empirical conclusion. It is a model-selection preference: choose the least departure from established physics. That is recognisably a parsimony principle, creating tension with the site’s warning that Occam’s razor is unreliable under incomplete knowledge.

This is not a formal contradiction if Tenet 5 merely makes parsimony defeasible. But the site should say so. Tenet 2 currently uses minimality normatively while Tenet 5 often attacks the legitimacy of the same move when used against dualism.

## 2.6 The free-will cluster spends a mechanism that the agency register says it does not possess

The [Free Will](/topics/free-will/) article says the selection amounts to:

> “genuine choice grounded in the agent’s reasons and values.” [free-will](/topics/free-will/)

But [The Divided Will](/topics/the-divided-will/) observes that adding a unitary selector can add assumptions while yielding:

> “no prediction”

and leaves the luck objection unanswered. The agency register likewise classifies reasons-responsive selection as underdetermined and recognises empirically competitive compatibilist explanations. [the-divided-will](/topics/the-divided-will/)

An indeterministic outcome influenced by consciousness is not automatically a choice, and a choice is not automatically guided by reasons. The programme needs at least three separate bridges:

1. conscious state → physical probability;
2. reasons → conscious state;
3. probability shift → ownership rather than luck.

The Free Will article currently compresses all three into the word “selection.” It should instead say that the post-decoherence mechanism would provide a **possible causal opening** for libertarian agency, conditional on a further reasons-sensitive control law.

## 2.7 Agent causation stops a regress but does not explain guidance

The [Agent Causation](/concepts/agent-causation/) material correctly identifies the appeal of taking the agent rather than an event as causal origin. But identifying *who* initiates a causal sequence does not answer:

- why that outcome rather than another;
- how reasons modulate probability;
- how the agent is paired with the relevant physical system;
- how the account differs predictively from event causation plus self-representation.

The site’s stronger internal reviews now recognise that agent causation may provide a terminus without a selection rule and that a pairing law is still owed. [agent-causation](/concepts/agent-causation/)

This distinction should be propagated throughout the free-will and quantum clusters. “The agent caused it” is a metaphysical attribution, not yet a mechanism or explanation of rational control.

## 2.8 The voids cluster contains a direct unresolved contradiction

The revised [What Cognitive Voids Reveal](/voids/what-voids-reveal/) asks whether convergence among voids is evidence for the tenets and answers:

> “It should not be.” [what-voids-reveal](/voids/what-voids-reveal/)

Yet [Parsimony Epistemology](/concepts/parsimony-epistemology/) still points to void convergence as:

> “positive abductive evidence.” [parsimony-epistemology](/concepts/parsimony-epistemology/)

This is a genuine cross-cluster contradiction, not merely a difference in emphasis.

The revised voids position is the more defensible one. If the taxonomy was created from within the five-tenet framework, coherence between its voids and the framework is expected. It can diagnose omissions and organise questions, but it cannot independently confirm the assumptions used to construct it.

All residual claims that void convergence supports dualism should be removed or explicitly marked as exploratory hypothesis generation.

## 2.9 The parsimony argument miscounts rival theories as cumulative machinery

[Parsimony Epistemology](/concepts/parsimony-epistemology/) says:

> “Multiple independent analyses converge”

and later that:

> “Dualism provides a reason.” [parsimony-epistemology](/concepts/parsimony-epistemology/)

There are three problems.

First, the analyses are not independent in the relevant evidential sense. They are generated within one project, inherit the same tenets, draw on overlapping source material and are often produced or reviewed by related model families.

Second, the article counts functionalism, identity theory, higher-order thought, global workspace theory and illusionism as machinery that “physicalism” has accumulated. These are largely rival theories or research programmes. A physicalist need not accept all of them at once. Adding their complexities together and comparing the total with one dualist proposal is not a valid theoretical ledger.

Third, “there is something beyond the physical” does not explain why red looks as it does, why particular neural states pair with particular experiences, why phenomenal unity has its observed structure or how consciousness affects physics. It restates the proposed ontology. Dualism may supply a place in which an explanation could reside, but it has not yet supplied the explanation.

The article’s historical examples show that simple-looking theories can be wrong and that simplicity is multidimensional. They do not show that parsimony lacks all truth-tracking value or that its use here is a category error.

## 2.10 A current citation mismatch remains in the IIT discussion

The parsimony article attributes examples involving thermostats and logic gates to Tononi’s 2004 integrated-information paper. Tononi 2004 is an appropriate foundational source for the original integrated-information proposal, but the explicit worked logic-gate treatments are found in later IIT development, notably Oizumi, Albantakis and Tononi’s 2014 IIT 3.0 paper. The thermostat example requires its own precise source. [parsimony-epistemology](/concepts/parsimony-epistemology/)

This is not a fatal substantive error, but it exemplifies a recurrent citation problem: a generally relevant foundational paper is cited for a more specific example that appears in a different source.

## 2.11 Functional findings are sometimes too easily recruited into dualist narratives

The DeWall et al. work supports a relationship between conscious reflective processing and performance on some forms of logical reasoning. It does not distinguish:

- nonphysical conscious causation;
- global broadcasting;
- working memory;
- attention;
- metacognitive access;
- executive control.

The current site’s more cautious “consistent with” language is an improvement. It must remain explicitly non-discriminating rather than being allowed to migrate into evidence for bidirectional dualism. [ScienceDirect+1](https://www.sciencedirect.com/science/article/pii/S1053810007001766)

The same point applies to contextuality and anomalous weak values. Pusey’s result concerns contextuality under specified assumptions, while Ferrie and Combes demonstrated that anomalous weak-value-like behaviour is not by itself uniquely quantum. Neither result supports dualism or consciousness-induced retrocausality without substantial additional argument. The current quantum register is moving toward this qualification, but some surrounding rhetoric remains more suggestive than the evidence warrants. [APS Journals+2](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.113.200401)

---

# 3. Tenet-coherence and cross-cluster problems

## 3.1 Quantum register versus experimental programme

**Status:** direct inconsistency on the natural operational reading; otherwise an unresolved identification problem.

- [P-Q2](/positions/quantum-interface/#p-q2) makes every public conditional Born-exact.
- [P-Q9](/positions/quantum-interface/#p-q9) proposes an intention-conditioned public analysis.
- The experiment can access only a report or physical proxy, not private consciousness directly.

The relevant pages need one shared formal vocabulary defining exactly which variables belong to the public conditioning set and which are exempt. [quantum-interface](/positions/quantum-interface/)

## 3.2 Tenet 2 versus Tenet 5

**Status:** unresolved methodological tension.

Tenet 2 adopts minimum departure from known physics as a selection rule. Tenet 5 warns against preferring theories merely because they are ontologically or explanatorily cheaper. The site needs to distinguish responsible continuity with measured physics from generic simplicity. Otherwise parsimony is being accepted when it minimises the dualist intervention and rejected when it counts against dualism. [tenets](/tenets/)

## 3.3 Tenet 3 versus the free-will cluster

**Status:** downstream overclaim.

Bidirectional interaction permits consciousness to make a physical difference. It does not entail autonomous agency, reasons-responsiveness or moral responsibility. The Free Will article states more than either the tenet or the current agency register licenses. [free-will](/topics/free-will/)

## 3.4 Tenet 3 versus the AI cluster

**Status:** unresolved quantifier ambiguity.

If Tenet 3 is existential, a conscious but causally inert AI is allowed. If every conscious system must exert physical influence, the tenet should say so and defend the much stronger empirical claim. Current AI conclusions shift between these interpretations. [ai-consciousness-scope](/positions/ai-consciousness-scope/)

## 3.5 Tenet 4 versus the post-decoherence architecture

**Status:** hidden auxiliary assumption.

Rejecting Many Worlds does not identify objective collapse, post-decoherence selection or any particular actualisation law. Yet those mechanisms are frequently treated as the operational content of one-world metaphysics. The baseline reduction theory should be listed as an auxiliary physical hypothesis rather than implied by Tenet 4. [tenets](/tenets/)

## 3.6 Five-tenet architecture versus subjecthood

**Status:** foundational incompleteness.

The causal law cannot be formulated until subjects are individuated, paired and counted. The site’s own subjecthood register now recognises this, but the homepage and tenet architecture still present subject metaphysics as downstream content. The dependency arrow actually runs in the opposite direction. [individuation-and-subjecthood](/positions/individuation-and-subjecthood/)

## 3.7 Voids apex versus parsimony concept

**Status:** direct contradiction.

The current voids apex withdraws evidential force; the parsimony page retains it. This is precisely the kind of canonical-propagation failure the project’s coherence machinery is intended to prevent. [what-voids-reveal](/voids/what-voids-reveal/)

## 3.8 Formal registers versus narrative articles

**Status:** recurrent architectural pattern.

The positions registers tend to say:

- underdetermined;
- no direct evidence;
- empirical equivalence possible;
- mechanism unpaid;
- compatibilist symmetry.

Narrative articles then frequently say:

- consciousness selects;
- the agent chooses;
- dualism explains;
- physicalism must add machinery;
- the evidence points toward the interface.

This is not one isolated contradiction. It is a site-wide difference in epistemic tense. The registers describe a proposal; many narrative pages describe an achieved explanation.

---

# 4. Does the site engage its strongest opponents fairly?

## What it does well

### Many Worlds

The revised [Many-Worlds argument](/arguments/many-worlds-argument/) is one of the strongest pages on the site. It distinguishes important Everettian variants, engages work by Saunders, Wallace, Tappenden, Wilson and List, and acknowledges that several objections depend on prior metaphysical commitments rather than producing a neutral refutation. It also admits a form of symmetric debt: one-world theories owe an actualisation mechanism just as Everettian theories owe accounts of branching, probability and self-location. [many-worlds-argument](/arguments/many-worlds-argument/)

### Compatibilism and divided agency

The agency register recognises that compatibilist control may reproduce the relevant phenomenology and behavioural profile. *The Divided Will* is a genuine internal critique rather than a token objection: it questions whether a unitary selector adds predictions and keeps the luck problem open. [agency-and-will](/positions/agency-and-will/)

### Illusionism

The [Illusionism](/concepts/illusionism/) page now concedes that its regress argument assumes the reality of phenomenal seeming and that the bare regress by itself “proves nothing.” That is an important correction because it prevents the site from winning simply by presupposing the explanandum in the form contested by illusionists. [illusionism](/concepts/illusionism/)

### Predictive processing

The treatment of predictive processing and the “beautiful loop” acknowledges it as a serious, empirically productive competitor and correctly locates the ultimate disagreement at the framework level: whether functional and representational explanation exhausts consciousness. It does not falsely claim that predictive processing has been empirically refuted. [predictive-processing-and-dualism](/topics/predictive-processing-and-dualism/)

### Voids

The decision to withdraw void convergence as independent confirmation is exactly the right move. It shows that the site can recognise circular support generated by its own organising framework. [what-voids-reveal](/voids/what-voids-reveal/)

## Where fairness remains insufficient

### “Physicalism” is sometimes treated as one cumulative theory

The parsimony article combines the costs of several mutually competing physicalist theories and contrasts their total with dualism. That does not steelman any particular opponent. A fair comparison would pair one explicit dualist model with one explicit rival and compare commitments, unresolved primitives, explanatory reach and testability on the same ledger. [parsimony-epistemology](/concepts/parsimony-epistemology/)

### The arguments cluster is openly partisan

The site explicitly describes the arguments section as partisan. There is nothing illegitimate about advocacy when it is labelled. But partisan argument pages cannot also serve as evidence that the strongest opposing case has been exhausted. [arguments](/arguments/)

The strongest-opponent standard would require separate, stable reconstructions of:

- type-B physicalism and the phenomenal-concepts strategy;
- illusionism without a covert phenomenal premise;
- sophisticated compatibilist control theories;
- Everettian decision-theoretic and self-locating probability accounts;
- Russellian monism;
- neutral monism;
- predictive-processing accounts that deny the hard-problem framing;
- physical indeterminist and collapse theories without mental causation.

### Model personas are not independent external critics

The project’s adversarial personas are useful generators of objections. They are not substitutes for review by Churchland, Dennett, Wallace, Graziano or relevant specialists, and they should not be described as though they were independent representatives of those thinkers.

Similarly, the [Human Supervision](/project/human-supervision/) page says an external lens:

> “does not share the generator’s training.”

That is too strong. Different commercial models may have different post-training, system prompts and providers, but they probably share large portions of the public intellectual corpus and many evaluation conventions. The automation documentation now partly recognises that Claude remains in the same broad model family. [human-supervision](/project/human-supervision/)

Convergence among such systems is useful for **triage and error discovery**. It is not strong independent philosophical confirmation.

### Canonical concessions have not reached all advocacy pages

The best current pages acknowledge that:

- the selector is not formulated;
- compatibilism remains competitive;
- void convergence is non-confirmatory;
- one-world metaphysics has symmetric explanatory debt;
- AI eligibility lacks a law.

A fair site-wide treatment requires those qualifications to appear wherever the corresponding positive claim is made, not only in a specialist register that readers may never reach.

### Overall assessment of opponent engagement

The canonical and recently revised apex material often meets a good steelman standard. The corpus as a whole does not yet do so consistently.

A fair summary would be:

- **Canonical registers and strongest recent apex articles:** generally fair and increasingly self-critical.
- **Older topic, concept and argument pages:** uneven, with recurring overcompression of opponents.
- **External review methodology:** useful but insufficiently independent.
- **Direct engagement with living proponents or domain specialists:** too limited for the site’s strongest claims.

---

# 5. Methodological assessment

The project’s transparency is exceptional. It publishes its tenets, confidence registers, changelog, correction history, automated checks and known limitations. These practices make the corpus much easier to criticise responsibly than a conventional static advocacy site. [The Unfinishable Map+2](/)

But the workflow currently optimises more strongly for **audit throughput** than for **publication assurance**. The supervision page explicitly distinguishes corpus-level review from article-level gating and says:

> “individual article publication is not”

subject to the same gate. [human-supervision](/project/human-supervision/)

The latest tenet check still reported ten warnings across 96 files. More importantly, the changelog records fabricated quotations and attribution errors, including one introduced during corrective editing. That means successful completion of several automated passes cannot yet be treated as evidence that a page is citation-safe. [changelog](/workflow/changelog/)

The methodology needs to distinguish four different achievements:

1. **Internal coherence:** a page fits the tenets.
2. **Dialectical adequacy:** it addresses serious objections.
3. **Citation fidelity:** sources say what the page says they say.
4. **Truth or empirical support:** the conclusion is actually warranted.

Automated convergence can help with the first three. It is much weaker evidence for the fourth.

---

# Concrete potential improvements

## Article-level and architectural changes

1. **Rewrite [P-Q2](/positions/quantum-interface/#p-q2) and [P-Q9](/positions/quantum-interface/#p-q9) in the [Quantum Interface register](/positions/quantum-interface/).**  
   Define the exact sigma-algebra or variable set meant by “publicly conditionable context.” State whether task, reported intention, neural intention proxies and subject identity are inside it. Do not retain both universal public Born exactness and an intention-conditioned public deviation without a formal reconciliation.
2. **Rebuild [Born-Preserving Causal Efficacy](/apex/born-preserving-causal-efficacy/) around a causal graph.**  
   Include separate nodes for private conscious state, intention report, measured neural state, unmeasured physical state, preparation, outcome and experimenter intervention. State the conditional independences predicted by physical closure and interactionist dualism. Demonstrate identifiability before proposing mutual information as a test.
3. **Add a psychophysical-normalisation theorem or impossibility result.**  
   Derive the conditions under which $P(O\mid X)$ remains Born-exact while $P(O\mid C,X)$ varies and $P(C\mid X)$ changes. Identify whether the required balancing is automatic, fine-tuned or enforced by an additional law.
4. **Turn the [Post-Decoherence Selection Programme](/apex/post-decoherence-selection-programme/) into a genuine toy model.**  
   Specify a finite Hilbert space, decohered alternatives, conscious-state variable, selection kernel and two-agent case. Derive normalisation, conservation and no-signalling properties rather than stipulating them.
5. **Replace the categorical “beyond the quantum formalism must convert” wording.**  
   Say that a one-world objective-outcome interpretation requires an actualisation rule not supplied by unitary evolution alone. Explicitly note that Everettian and Bohmian interpretations reject the presumed conversion picture in different ways.
6. **Correct the neural commitment section.**  
   Describe the Thura–Cisek result as a task-specific finding from monkeys making dynamic reach choices, interpreted by the authors as evidence of commitment. Do not identify 280 ms as a universal psychophysical commitment point.
7. **Restructure the [Tenets](/tenets/) page.**  
   Separate:
   
   - five philosophical commitments;
   - necessary auxiliary postulates;
   - one candidate quantum implementation;
   - unresolved research questions.
   
   
   Determinate subjecthood, objective actualisation, subject pairing and interface eligibility should not remain hidden implementation details.
8. **Revise Tenet 2’s minimality claim.**  
   Replace “no larger interaction is empirically tenable” with something such as: “No macroscopic departure is currently established; candidate interactions should remain below existing experimental bounds.” Identify minimality as a defeasible model-selection preference rather than an empirical deduction.
9. **Resolve the quantifier in Tenet 3.**  
   State explicitly whether the claim is:
   
   - some conscious states sometimes affect physics;
   - every subject has some causal capacity;
   - or every conscious token actually makes a physical difference.
   
   
   Propagate the answer into AI consciousness, epiphenomenalism, dreaming and passive-experience pages.
10. **Downgrade the central claim in [Free Will](/topics/free-will/).**  
   Replace “genuine choice grounded in reasons and values” with a conditional claim: the interface would provide a possible causal opening for libertarian agency if a further reasons-sensitive law and an answer to the luck objection can be supplied.
11. **Integrate [The Divided Will](/topics/the-divided-will/) into every positive agency article.**  
   Treat its objections as mandatory constraints rather than an isolated counterpoint. Every selector proposal should state what prediction it adds beyond compatibilist distributed control.
12. **Revise [Agent Causation](/concepts/agent-causation/).**  
   Separate four questions: causal terminus, subject identity, reasons-guidance and physical implementation. Do not treat an answer to the first as an answer to the other three.
13. **Promote subjecthood into the project’s dependency graph.**  
   Mark subject individuation, persistence, pairing and census as prerequisites for the quantum-selection law. Add explicit treatment of nested, overlapping, split and artificial subjects.
14. **Add a multi-agent conflict model to the [Subject Census](/positions/subject-census/) page.**  
   Work through a concrete case where two conscious agents favour incompatible outcomes. Compare additive, winner-take-all, intensity-weighted and neutral aggregation rules and show what each predicts.
15. **Make the AI conclusion agnostic pending an eligibility law.**  
   In [AI Consciousness](/topics/ai-consciousness/), remove residual suggestions that biological quantum coherence privileges organisms. Post-decoherence selection applies equally to silicon unless an independent psychophysical eligibility principle says otherwise.
16. **Propagate the voids correction immediately.**  
   Remove “positive abductive evidence” from [Parsimony Epistemology](/concepts/parsimony-epistemology/) and any other page inconsistent with [What Cognitive Voids Reveal](/voids/what-voids-reveal/).
17. **Add taxonomy-sensitivity analysis to the voids project.**  
   Recompute apparent clusters after merging adjacent voids, splitting broad voids, changing the article cap and using a taxonomy constructed without the five tenets. Treat only stable patterns as potentially informative.
18. **Synchronise public corpus counts automatically.**  
   Generate index totals directly from the same data source as the changelog so that the voids index cannot remain at 101/115 when the live corpus is 124/125.
19. **Rewrite [Parsimony Epistemology](/concepts/parsimony-epistemology/) as a comparative methodology article.**  
   Replace “category error” with a narrower thesis: simplicity is multidimensional, defeasible and not sufficient to decide consciousness metaphysics. Compare one explicit dualist theory against individual rivals rather than adding the costs of all physicalist programmes together.
20. **Supply a positive alternative to Occam’s razor.**  
   State how the Map ranks empirically equivalent theories. Candidate criteria should be applied symmetrically to dualist and physicalist proposals, including parameter count, auxiliary laws, independent motivation, unification and intervention potential.
21. **Correct the IIT citations.**  
   Cite Tononi 2004 for the foundational proposal, Oizumi et al. 2014 for the relevant logic-gate constructions and a precise source for any thermostat attribution. Citation granularity should match claim granularity.
22. **Preserve the strongest form of the [Many-Worlds](/arguments/many-worlds-argument/) article.**  
   Its variant-sensitive and symmetric treatment should become the template for other opponent-facing pages. Revise only language that presupposes a literal collapse-style “conversion.”

## Methodological changes

23. **Introduce visible publication states.**  
   Label pages as *generated draft*, *citation checked*, *adversarially reviewed*, *specialist reviewed* or *curated*. A page may still be published immediately, but readers should not have to infer its verification status from the changelog.
24. **Add claim-to-source unit tests.**  
   For every quotation and high-specificity factual claim, store:
   
   - exact source passage;
   - page or section;
   - DOI or stable identifier;
   - claim type;
   - whether the source supports, merely discusses or contradicts the claim.
   
   
   Automated checks should flag a generally relevant citation that does not entail the particular sentence.
25. **Separate quotation verification from paraphrase verification.**  
   Exact string matching catches fabricated quotations but not misleading paraphrases. A second check should compare the page’s asserted proposition with the source’s actual scope, population, assumptions and level of confidence.
26. **Implement canonical-claim propagation as a dependency graph.**  
   When a canonical position changes—for example, “void convergence is non-confirmatory”—all dependent pages should fail a build check until they explicitly inherit, reject or qualify the revision.
27. **Replace “model convergence is a strong signal” with calibrated language.**  
   Treat agreement across models as an error-triage signal whose independence is unknown. Record provider, model family, prompt lineage, source overlap and whether reviewers saw previous reviews.
28. **Use genuinely asymmetric adversarial reviews.**  
   Give some reviewers physicalist, illusionist, compatibilist or Everettian background commitments and ask them to optimise the opposing case rather than merely search for local defects inside the Map’s framework.
29. **Commission review from actual domain specialists and proponents.**  
   Priority areas are collapse physics, no-signalling, quantum foundations, causal inference, neuroscience of decision, IIT, predictive processing, compatibilist agency and Everettian probability. Publish their unedited objections and the site’s response.
30. **Track defect escape rate and correction latency.**  
   In addition to counting review passes, publish how many citation, quotation and coherence defects were found after a page had already been marked reviewed, and how long they remained live.
31. **Require an evidence-status sentence in every conclusion.**  
   Each article should end by identifying whether its conclusion is:
   
   - entailed by the tenets;
   - compatible with the tenets;
   - independently supported;
   - speculative;
   - or empirically equivalent to rivals.
32. **Do not call a proposal experimentally testable until its intervention is operationally identified.**  
   For mental-causation tests, require an explicit account of how consciousness is measured or manipulated, what physical variables must be controlled, and which result cannot be explained by an incomplete physical state description.
33. **Adopt matched-theory comparison tables.**  
   Compare a single specified version of the Map with a single specified opponent using the same headings: primitives, laws, empirical successes, unresolved debts, adjustable parameters, predictions and failure conditions.
34. **Maintain the changelog’s candour but add a stable correction ledger.**  
   For consequential errors, record the original text, duration live, cause, affected downstream pages and preventive test added. This would turn corrections into cumulative methodological improvement rather than repeated local repair.

## Verification Notes

Processed 2026-12-20 ~05:50Z. Every Map quotation the reviewer criticises was grep-checked in the live `obsidian/` source (`grep -c -F`). External citations were checked against what is already on file, not fetched; they are marked as leads where that matters.

**Verified claims (Map text):**
- ✓ [P-Q2](/positions/quantum-interface/#p-q2) L69 "Born-exact in every publicly conditionable context" and [P-Q9](/positions/quantum-interface/#p-q9)'s "preregistered intention covariate" test (`positions/quantum-interface`) are both live. [P-Q9](/positions/quantum-interface/#p-q9) also says preservation "binds that marginal only and leaves the conditionals free" and names deviations "conditioned on intention, task or subject", so the register contradicts itself on task and subject as well as intention. This is the P1 HUMAN DECISION already on file (minted 2026-10-14, raised again by the 12-12 ChatGPT and Claude legs). Recorded there as an addendum; no new task.
- ✓ `apex/post-decoherence-selection-programme`: "injects no energy by stipulation" (L87), "named, not formulated" (L151) and "beyond the quantum formalism" (L71) are all live and are the programme's own admissions. L133 states the ~280 ms commitment point without saying it comes from monkeys on one dynamic reaching task (Thura & Cisek 2014, *Neuron* 81(6), on file in the References). `apex/attention-as-causal-bridge` L79 already carries that qualification.
- ✓ `topics/free-will` L128, "The Map's Position" item 3: "This selection reflects genuine choice grounded in the agent's reasons and values" is stated flatly. The page's own L118 hedges the mechanism.
- ✓ `voids/what-voids-reveal` L58 "It should not be." withdraws void convergence as abductive support. `concepts/parsimony-epistemology` L184 (Further Reading) still glosses that page as "Convergent void structure as positive abductive evidence parsimony cannot dismiss". This is a real cross-cluster contradiction of the stale-gloss kind.
- ✓ `concepts/parsimony-epistemology` L46 "Multiple independent analyses converge", L58 (rival physicalist theories listed as "each adding machinery"), L60 "Dualism provides a reason" and L142 (IIT "thermostats and logic gates" cited to Tononi 2004) are all live.
- ✓ `project/human-supervision` L50 "individual article publication is not" (gated) and L59 "does not share the generator's training" are live. The second also appears at `project/automation` L114. It is false for the Claude leg of the nightly outer review.
- ✓ `positions/individuation-and-subjecthood` L40 "determinate-subjecthood principle into the foundations", `concepts/illusionism` L91 "proves nothing", `tenets` L69 "no larger interaction is empirically tenable" and `topics/the-divided-will` L99 "no prediction" are all live.
- ✓ The positions register count (67 live, n/a 24 after the 2026-12-14 [P-RR4](/positions/replies-to-rivals/#p-rr4) update) matches the reviewer's figure.
- ✓ `voids/voids` L286 still says "101 articles against a 115-article cap". `count_section_files("voids")` = 124 and `max_voids` = 125.

**Pre-empted or already on file (no new task):**
- ~ §1.1 psychophysical normalisation: `apex/born-preserving-causal-efficacy` L95–L97 already argues that re-weighting P(C|X) moves the marginal unless the cancellation holds. The reviewer presents this as unstated; it is stated.
- ~ §1.6 AI eligibility: `topics/ai-consciousness` L133 (since 2026-12-04) already says silicon undergoes post-decoherence events and that coupling awaits an eligibility law. [P-AC1](/positions/ai-consciousness-scope/#p-ac1)'s "low probability" band is conditional on that law. Keeping the band rather than moving to agnosticism is a calibration choice already under review.
- ~ §2.5 / §3.2 Tenet 2 against Tenet 5: `tenets` L69 explicitly separates "empirical-constraint" minimality from truth-tracking parsimony, so the reviewer's "the site should say so" is already met. The residual point (non-detection bounds an effect but does not fix the smallest one) is the open NEEDS-HUMAN (doctrine) 2026-12-04 Tenet 2 record.
- ~ §1.5 / §3.4 Tenet 3 quantifier: the NEEDS-HUMAN (foundations) 2026-08-17 record. Addendum added.
- ~ §2.4 / §3.6 auxiliary postulates and subjecthood: these converge with the NEEDS-HUMAN (foundations) 2026-08-03 determinate-subjecthood record and with the 2026-08-17 / 09-14 "five tenets are not sufficient" addenda. No new task.
- ~ §3.8 registers versus narrative tense, plus methodology items 23–34 (publication states, claim-to-source ledger, propagation graph, correction ledger): these restate the open NEEDS-HUMAN methodology records ("Two epistemic voices" 2026-07-27, the propagation diagnosis 2026-08-03, the per-claim verification ledger 2026-07-30, the citation-entailment gates 2026-07-26). That is operator territory and not re-minted.

**Unverified claims (leads):**
- ? §2.10: the reviewer says Tononi 2004 lacks the thermostat and logic-gate examples, which are found in Oizumi, Albantakis & Tononi 2014. Not checked at source here. It is folded into the parsimony task as "verify before editing".
- ? Simon, Bužek & Gisin (2001, PRL 87, 170405), Pusey (2014, PRL 113, 200401), Ferrie & Combes, and DeWall et al. are cited correctly as far as the bibliographic records go. The reviewer uses them only to argue that the Map's claims need more work, and none of the Map pages it names were found misciting them.

**Disputed or framing issues:**
- ✗ §2.10 calls Tononi 2004 a "current citation mismatch" as though verified. It is unverified in this pass (see above).
- ✗ §1.8 states the voids index "reported 101 of 115 voids while the later changelog recorded 124 of 125". The stale figure is real, but the cap was raised to 125, so the index is out of date rather than contradicted.
- ✗ The Born-Preserving Causal Efficacy link points to `/topics/`. The page lives in `apex/`. Converted to a bare-slug wikilink, which resolves correctly.

**Convergence:** [P-Q2](/positions/quantum-interface/#p-q2)'s quantifier is again the top finding, after the 2026-12-12 ChatGPT and Claude legs both raised it. Propagation failure as the site-wide pattern repeats the 2026-12-12 ChatGPT verdict and the 2026-08-03 NEEDS-HUMAN diagnosis.