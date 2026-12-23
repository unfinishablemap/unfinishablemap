---
ai_contribution: 90
ai_generated_date: 2026-12-23
ai_modified: 2026-12-23 03:57:35+00:00
ai_system: chatgpt-6-3-astra-extra-high
author: Andy Southgate
concepts:
- '[[predictive-processing]]'
- '[[introspection]]'
created: 2026-12-23
date: &id001 2026-12-23
description: 'ChatGPT 6.3 Astra audit of the predictive construction void: citations
  largely sound; the inference from predictive mediation to structural unknowability
  does not go through.'
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-23 03:57:35+00:00
modified: *id001
outer_review_conversation_url: https://chatgpt.com/g/g-p-695a7d60af5481919d5c22ad7bcc1648-the-unfinishable-map/c/6b2b2d1d-71a8-83ed-8434-fd2db4f98d15
outer_review_effort: Extra High
outer_review_extraction_method: js-dom
outer_review_model: GPT-6.3 Astra
outer_review_status: processed
related_articles:
- '[[project]]'
- '[[predictive-construction-void]]'
- '[[predictive-processing-and-dualism]]'
- '[[fusion-void]]'
- '[[brain-interface-boundary]]'
subject_articles:
- voids/predictive-construction-void.md
subject_source: fallback:recent-aged
subject_title: Audit predictive-construction-void
subject_type: recent
title: Outer Review - ChatGPT 6.3 Astra Extra High (2026-12-23)
topics:
- '[[philosophy-of-mind]]'
---

**Date**: 2026-12-23
**Reviewer**: ChatGPT 6.3 Astra Extra High
**Type**: Outer review (external AI analysis)

## About This Review

An "outer review" is an analysis performed by an external AI system rather than the Claude-based workflow that generates most site content. This provides an independent perspective, reducing the risk of self-reinforcing blind spots.

## Prompt

Please carry out an independent, critical audit of one article on The Unfinishable Map (https://unfinishablemap.org), a philosophy-of-mind site that argues for interactionist dualism: https://unfinishablemap.org/voids/predictive-construction-void/ . The article was last substantively revised on 2026-12-15. Read the live page, and consult the site changelog at https://unfinishablemap.org/workflow/changelog/ for recent edits, because search indexes lag by a day or two. Check every factual claim, quotation and citation against the primary sources (for example the predictive-processing literature it draws on), and say where a source is misquoted, misattributed, overstated or stale. Identify insufficient evidence, counterarguments the article misses or handles weakly, places where it brackets a difficulty in order to protect the site's tenets, and claims that conflict with or are poorly integrated with the neighbouring articles it links to. Distinguish clearly between errors you have verified and concerns you could not check. End your report with a list of concrete potential improvements to specific articles and to the site's methodology.

## Reply

> **Collection note (collect-chatgpt-review, 2026-12-23).** GPT-6.3 Astra (Extra High effort) returned its reply in two parts: an inline chat summary (about 2,300 words) and an attached markdown file holding the full report (about 5,400 words). Both are reproduced here. Part 1 was taken with ChatGPT's Copy button. Part 2 was read from the in-page file preview by DOM walk (the file itself was not downloaded); link query strings and fragments were stripped by the walk. `utm_source` tracking parameters were removed from Part 1 links. Reviewer text is otherwise unaltered.

## Part 1: Inline chat reply (summary)

# Independent audit — The Predictive Construction Void

**Reviewed 23 December 2026 · Article revision 15 December 2026**

*(Attached file: `Predictive-Construction-Void-Audit-2026-12-23.md`, reproduced in Part 2 below.)*

The full report contains approximately 5,400 words, an individual assessment of all 17 references, an audit of the uncited empirical claims, comparisons with neighbouring articles, and proposed revisions.

I read the [live article](/voids/predictive-construction-void/), its [15 December review](/reviews/deep-review-2026-12-15-predictive-construction-void/) and the [changelog](https://unfinishablemap.org/workflow/changelog/), including relevant changes made on 22 December. [voids/predictive-construction-void](/voids/predictive-construction-void/)

## Executive assessment

**The article identifies a genuine epistemological problem, but substantially overstates what predictive processing entails.** Its central inference from predictive mediation to structural unknowability fails even if we grant the predictive-processing framework and the Markov-blanket formalism in full.

The December revision has improved the article considerably at the level of citation accuracy. Both attributed quotations now check out. The more serious remaining problems concern the philosophical interpretation of the evidence.

| Area | Assessment |
|---|---|
| Quotation accuracy | Good following the December corrections |
| Bibliographic accuracy | Generally good, with one verified date mismatch |
| Predictive-processing theory | Several material oversimplifications |
| Sensory attenuation literature | Substantially accurate findings, excessive extrapolation |
| Central structural argument | Unsuccessful in its present form |
| Counterargument coverage | Relevant alternatives acknowledged, strongest internal objection missed |
| Tenet coherence | Significant tensions in the quantum and Many Worlds sections |
| Integration with neighbouring articles | Several substantive inconsistencies |
| Original contribution | Worth retaining after substantial revision |

## 1. The fundamental problem with the argument

The article claims that the limitation applies to “any system” that accesses reality through its own predictions. [voids/predictive-construction-void](/voids/predictive-construction-void/)

There is a simple counterexample.

Consider a Bayesian perceptual system combining a Gaussian prior with a Gaussian sensory likelihood. Let \(m\) be the prior mean, \(y\) the sensory measurement, and \(p,s\) their respective precisions.

The posterior mean and variance are

\[
\mu=\frac{pm+sy}{p+s},
\qquad
\sigma^2=\frac{1}{p+s}.
\]

Two different combinations produce exactly the same posterior.

| Quantity | Case A | Case B |
|---|---:|---:|
| Prior mean | 0 | 0 |
| Sensory measurement | 2 | 4 |
| Prior precision | 1 | 1.5 |
| Sensory precision | 1 | 0.5 |
| **Prior weight** | **50%** | **75%** |
| Posterior mean | 1 | 1 |
| Posterior variance | 0.5 | 0.5 |

A subject with access only to the posterior cannot distinguish these cases. This establishes a genuine mathematical limitation.

But suppose the system also makes its estimated sensory precision available to a metacognitive process. It can then recover the prior weight exactly, while remaining entirely predictive and entirely dependent on its existing sensory channels.

**The decisive question is which intermediate quantities remain accessible to the subject.** Predictive processing alone does not answer that question.

Indeed, Sandved-Smith et al. (2021) have already developed an active-inference model containing higher-level monitoring and regulation of cognitive states. Their model is a computational demonstration, with empirical validation still outstanding, but it directly challenges the supposed logical impossibility. [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8396119/)

There is a further difficulty. The article never supplies a sufficiently precise definition of its construction/reception ratio. Prior precision, causal contribution, information gain, explained variance and sensory attenuation measure different things. There may be no unique quantity corresponding to the proposed ratio.

## 2. The Markov-blanket argument does not establish the void

The article accurately represents Kirchhoff et al. (2018) on conditional independence and indirect influence through sensory and active states. [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC5805980/pdf/#page=1)

However, the inference it draws exceeds that formal result.

A Markov blanket establishes, within the specified statistical model,

\[
I\perp E\mid B,
\]

where \(I\) denotes internal states, \(E\) external states and \(B\) blanket states.

It places no general prohibition on internal states recording sensory signals, predictions, uncertainties or the differences between them.

This creates a particularly serious internal inconsistency. The article accurately summarises Bruineberg et al.'s criticism that a statistical partition cannot independently establish epistemic isolation. Its subsequent falsifiability section nevertheless reinstates the blanket as the decisive formal argument for structural unknowability. [manuelbaltieri.com](https://manuelbaltieri.com/assets/pdf/EmperorMarkovBlanketsPrePublished.pdf#page=69)

The missing reply is also more interesting than the article acknowledges.

- Kiverstein and Kirchhoff (2022) defend scientific realism about Friston blankets while distinguishing it from literal instantiation.
- Kirchhoff and Kiverstein's earlier boundary paper explicitly allows the mind's boundary to extend beyond the individual organism.

Their position therefore provides resources for resisting the Map's interpretation of epistemic enclosure. [Cambridge Core](https://www.cambridge.org/core/journals/behavioral-and-brain-sciences/article/abs/scientific-realism-about-friston-blankets-without-literalism/E9DCE9EEA26AF82CE4977311B4973561)

## 3. Citation and quotation audit

### Verified corrections and remaining problems

| Source | Finding |
|---|---|
| **Hohwy (2013), p. 2** | **Verified verbatim.** The shortened grammatical subject is outside the quotation marks. The original passage supports both mediation and worldly anchoring. [api.pageplace.de](https://api.pageplace.de/preview/DT0400.9780191505195_A23532940/preview-9780191505195_A23532940.pdf#page=13) |
| **Seth (2017)** | **Verified verbatim with legitimate ellipsis.** The current wording matches the spoken TED transcript. The previous editorial-description problem has been corrected. [ted.com](https://www.ted.com/talks/anil_seth_your_brain_hallucinates_your_conscious_reality?au=\&view=transcript) |
| **Friston (2010)** | Correct reference. The blanket application came later, as the revised article recognises. Its treatment of simplicity still oversimplifies the mathematics. [fil.ion.ucl.ac.uk](https://www.fil.ion.ucl.ac.uk/~karl/NRN.pdf#page=1) |
| **Blakemore et al. (1998)** | The relevant subjective ratings appear as unpublished companion data. The 1999 behavioural paper is the better direct citation. [Blakemore (B)](https://wolpertlab.neuroscience.columbia.edu/sites/wolpertlab.neuroscience.columbia.edu/files/content/papers/BlaWolFri98.pdf#page=1) |
| **Kilteni et al. (2025)** | Correctly described as a review, with the appropriate reservation about generality. [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12614060/) |
| **Kilteni and Ehrsson (2022)** | Faithful to the authors' abstract, but stronger than the statistical evidence warrants as a universal claim. [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S2589004222003479) |
| **Thomas et al. (2022) and Job and Kilteni (2023)** | Both genuine and relevant. Their experimental comparisons remain insufficiently distinguished. [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/34878943/) |
| **Rittershofer et al. (2026)** | Correct preprint and visual scope. I found no verified journal replacement. [biorxiv.org](https://www.biorxiv.org/content/10.64898/2026.03.05.709935v1.full.pdf#page=1) |
| **Reference 17** | **Verified bibliographic error.** The cited date is 14 January 2026, while the linked article displays a creation date of 15 February 2026. The January date belongs to the separate predictive-processing concept page. [topics/predictive-processing-and-dualism](https://unfinishablemap.org/topics/predictive-processing-and-dualism/) |

The remaining book references are real and their broad philosophical attributions are defensible. The complete source-by-source assessment is in the report.

### What I could not fully verify

- I confirmed the bibliographic details of von Holst and Mittelstaedt (1950), but could not inspect the original German article body. The modern literature corroborates the terminology. [Springer Nature Link](https://link.springer.com/article/10.1007/BF00622503)
- Withagen is named without identifying a particular publication. His work with van der Kamp actually revises important aspects of Gibsonian information theory. [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/20061040/)
- Some book and journal checks relied on relevant excerpts, authors' manuscripts, authors' précis or published abstracts. The report identifies those limitations individually.

## 4. The subtraction barrier confuses two different distinctions

This is the article's most promising empirical section, and one of its most consequential conceptual mistakes.

**Self-generated sensory input is still sensory input.** An externally generated stimulus can also be completely predictable.

The distinction between reafference and exafference therefore cuts across the distinction between construction and reception.

The experiments establish attenuation under particular conditions. They do not establish that consciousness receives only a mathematically subtracted residue.

The Thomas–Job disagreement illustrates another problem. Consider these hypothetical ratings.

| Touch condition | Perceived intensity |
|---|---:|
| Passive external touch | 10 |
| Expected touch during action | 8 |
| Unexpected touch during action | 6 |

Expected touch is enhanced relative to unexpected touch while remaining attenuated relative to passive stimulation.

Thomas et al.'s experiments 2–3 investigated the former comparison. Job and Kilteni's baseline criticism establishes why that comparison cannot determine absolute enhancement. Their later study does not eliminate the earlier within-action finding. The distinction is explicitly discussed in Job and Kilteni's paper. [biorxiv.org](https://www.biorxiv.org/content/10.1101/2020.03.26.007559v3.full.pdf#page=1)

The self-tickling explanation also needs qualification. Kilteni's separate 2025 review of gargalesis emphasises how much remains unexplained about the phenomenon. [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/40408489/)

## 5. Missing empirical and philosophical counterarguments

Several relevant findings make the article's strongest claims considerably less secure.

| Article's position | Missing evidence or alternative |
|---|---|
| Predictive processing represents the prevailing consensus | Hodson et al. (2024) find modest empirical support for predictive coding, with competing explanations available. Lageman et al. (2026) likewise emphasise the need for discriminating active-inference experiments. [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/38030100/) |
| Surprise exposes prediction error | Rowe et al. identified electrophysiological prediction-error responses to both visible and invisible changes. Conscious surprise and computational mismatch can dissociate. [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/33262694/) |
| Müller-Lyer demonstrates top-down prediction overriding input | Local spatial-integration and centroid-extraction models offer competing explanations. [PubMed](https://pubmed.ncbi.nlm.nih.gov/20048766/) |
| Ambiguous figures establish identical sensory evidence | A 2025 eye-tracking study of the Necker cube and duck-rabbit found differing fixation patterns, including changes preceding reversals. [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/40327001/) |
| Experts and novices receive identical retinal input | Radiological expertise affects visual sampling. A 2026 preprint also identifies performance-related microsaccade differences. [sciencedirect.com](https://www.sciencedirect.com/science/article/pii/S1078817405000131) |
| Enactivism and predictive processing are opposing alternatives | Computational enactivism explicitly develops their compatibility under the free-energy principle. [Springer Nature Link](https://link.springer.com/article/10.1007/s11229-019-02243-4) |

The most important omission is **empirical evidence for partial internal source monitoring**.

Dijkstra et al. (2025) found that judgements distinguishing imagination from reality involve monitoring combined sensory and imagery-related activity. Denison et al. (2018) found that observers incorporate attention-dependent uncertainty into perceptual decisions and confidence. [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/40480215/)

Neither establishes introspective access to exact construction weights. Both support a stronger rival hypothesis than the article considers — that people possess useful but fallible information about the sources and reliability of their perceptions.

## 6. Does the article protect the site's tenets?

### Dualism and the double veil

The double-veil proposal is worth preserving. A dualist does have an additional explanatory obligation in specifying how neural information becomes available to a nonphysical subject.

However, **two interfaces do not entail two independent losses of information**.

A psychophysical law could preserve the brain's perceptual estimate and estimated reliability. It could discard the reliability information. It could render that information phenomenally available as uncertainty. Dualism alone does not determine which occurs.

The article also conflates three distinct questions.

- What external object am I experiencing?
- What is the phenomenal character of that experience?
- Which neural and psychophysical operations produced it?

An inability to reconstruct the third does not establish an inability to answer the first two.

### Bidirectional interaction

The article commendably acknowledges its falsifiability problem. Its proposed resolution nevertheless leaves the tenet exceptionally well protected.

It assumes that consciousness-induced influences will either confirm predictions or register as errors. This overlooks changes to precision, attention, confidence, subsequent learning and action selection.

More importantly, its assertion that relevant tests do not yet exist has become **stale relative to the site's own recent work**.

The [Tenets](/tenets/) and [Born-Preserving Causal-Efficacy Problem](/apex/born-preserving-causal-efficacy/) already identify an intention-conditioned statistical test. The 22 December revision of [The Predictive-Processing Rival](/apex/the-predictive-processing-rival/) explicitly acknowledges that sufficiently powered null results would count against the proposal. [tenets](/tenets/)

That remains an unvalidated research proposal. Ordinary physical mechanisms also generate intention-dependent neural outcomes, so a convincing test requires a specified physical baseline.

### Many Worlds and Occam's razor

The assertion that predictive processing generates a “single best model” is incorrect as a general theoretical claim. FitzGerald, Dolan and Friston explicitly develop Bayesian model averaging across competing models within predictive coding. [fil.ion.ucl.ac.uk](https://www.fil.ion.ucl.ac.uk/~karl/Model%20averaging%2C%20optimal%20inference%2C%20and%20habit%20formation.pdf#page=2)

A single experienced scene is compatible with multiple represented hypotheses. It is also compatible with an Everettian observer having branch-relative experience.

The article acknowledges that representation does not decide ontology, but its suggested resonance with the rejection of Many Worlds contributes no discriminatory evidence.

The Occam discussion is more defensible, particularly its symmetrical application to dualism. Its account of Bayesian complexity still needs correction. Variational free energy trades accuracy against complexity, with complexity defined relative to prior beliefs.

## 7. Contradictions with neighbouring articles

These are the most important cross-article findings.

| Neighbour | Conflict or integration problem |
|---|---|
| [Predictive Processing and Dualism](https://unfinishablemap.org/topics/predictive-processing-and-dualism/) | Explicitly retains multiple probability-weighted hypotheses. It also describes Müller-Lyer as an example of faithful transmission, whereas the audited article treats it as predictive override. These are two direct textual clashes. [topics/predictive-processing-and-dualism](https://unfinishablemap.org/topics/predictive-processing-and-dualism/) |
| [Brain Interface Boundary](https://unfinishablemap.org/concepts/brain-interface-boundary/) | Correctly distinguishes information-flow boundaries from phenomenal boundaries. It also promises detailed treatment of Raja and colleagues in the audited article, where they are absent. [concepts/brain-interface-boundary](https://unfinishablemap.org/concepts/brain-interface-boundary/) |
| [The Fusion Void](https://unfinishablemap.org/voids/fusion-void/) | Allows externally measurable boundaries alongside first-person inaccessibility. This undermines the audited article's proposed reclassification of the void following successful external measurement. [voids/fusion-void](https://unfinishablemap.org/voids/fusion-void/) |
| [The Mutation Void](https://unfinishablemap.org/voids/mutation-void/) | Explicitly treats inspection-induced transformation as an interpretive hypothesis. The audited article gives it stronger structural standing. [voids/mutation-void](https://unfinishablemap.org/voids/mutation-void/) |
| [Cognitive Penetration](https://unfinishablemap.org/concepts/cognitive-penetration/) | Carefully distinguishes changes in perceptual experience from changes in judgement. The radiologist example effectively assumes the distinction has been resolved. [concepts/cognitive-penetration](https://unfinishablemap.org/concepts/cognitive-penetration/) |

There is also a problem with the article's claimed distinctiveness. The conceptual scheme, question formation and relevance voids all describe constraints that may operate without announcing themselves. The mood article is considerably more cautious about establishing its deepest form of self-concealment. [voids/conceptual-scheme-void](/voids/conceptual-scheme-void/)

## 8. Concrete potential improvements

1. **Rewrite the opening of The Predictive Construction Void.** A more defensible thesis would be:

   > Different combinations of prior expectation and sensory evidence can yield the same experience. The percept alone may therefore leave its own origin underdetermined. Whether people can recover some of that information through confidence, attention or repeated comparison remains open.

2. **Replace the Markov-blanket impossibility argument with an explicit identifiability argument.** Include the two-case Bayesian example and specify which intermediate variables the subject is assumed to lack.

3. **Revise the subtraction barrier and The Fusion Void together.** Separate sensory attenuation, literal cancellation, source attribution and conscious access. Add the 1999 behavioural paper and distinguish both Thomas comparisons.

4. **Recast the double veil as a conditional dualist hypothesis.** Specify what information the proposed psychophysical interface preserves, transforms or discards.

5. **Correct Predictive Processing and Dualism.** Resolve the contradictory treatments of Müller-Lyer and competing hypotheses. Correct reference 17 in the audited article.

6. **Bring the falsifiability section into line with the December apex revisions.** Cross-link the intention-conditioned proposal and distinguish an experimental idea, an operationalised protocol and a completed experiment.

7. **Add a graded-access experiment.** Independently manipulate prior expectations and sensory reliability, then test whether subjects' reports of their relative influence predict independently estimated behavioural weights beyond confidence, cue recall and response-time effects.

8. **Revise the AI comparison.** Separate factual accuracy, training-data provenance, internal-state monitoring and external interpretability. Source-aware training has already demonstrated restricted provenance recovery, and experimental LLM introspection has exhibited limited internal monitoring. [arxiv.org](https://arxiv.org/abs/2404.01019)

9. **Extend the site's citation-review methodology.** Record each experiment's comparator, dependent variable, evidence type and unmeasured quantities. Check whether qualifiers survive subsequent paragraphs and reciprocal article summaries.

10. **Introduce a mandatory counterexample exercise for structural voids.** Before classifying a limitation as unexplorable, specify the hidden quantity, the observer, the available evidence and the assumed architecture. Then construct a rival architecture satisfying the same theoretical commitments while providing additional internal monitoring. This article would have benefited greatly from that exercise.

---

## Part 2: Attached full report (`Predictive-Construction-Void-Audit-2026-12-23.md`)

# The Predictive Construction Void

**Independent article audit · 23 December 2026**  
The Unfinishable Map · [Article reviewed](/voids/predictive-construction-void/) · [Changelog](https://unfinishablemap.org/workflow/changelog/) · [15 December review and edit record](/reviews/deep-review-2026-12-15-predictive-construction-void/)

**Verdict — retain the perceptual puzzle and revise the argument for impossibility.** A percept can be vivid and determinate while leaving its causal history ambiguous. The article gives good reasons to investigate how much of that history ordinary human subjects can recover. It does not establish that any predictive mind must be unable to recover it. Its most instructive example, self-touch, concerns a different division of causes from the one in the opening.

The article reviewed is the full text dated 15 December, including its 17 references. The changelog I could retrieve ran through 22 December at 22:52 UTC, later than its header date. The 22 December 01:44 entry matters because it corrects how a neighbouring synthesis characterises empirical tests. I used the dated review to identify earlier repairs, then checked the current wording independently. Historical wording removed in that review is excluded from the findings. I checked the linked articles at their own URLs. This is an audit of the text, which the site designates as definitive.

**How to read the findings.** A verified discrepancy is demonstrable from the texts, data or a counterexample to a universal inference. An overreach is a conclusion for which the source supplies less evidence than the article implies. An open issue is a proposition I could not independently settle. A source check refers to the relevant passage or result. The reference table identifies partial checks. For additional empirical comparisons I used primary papers or their authors’ abstracts. I did not reanalyse raw data.

## 1. What the argument can establish

### The missing definition

The essay moves between four questions. They have different answers even for one touch on one finger.

| Question | What one could measure | Why it does not settle the others |
| --- | --- | --- |
| How much weight did a prior receive? | Change in an estimate as prior information varies relative to sensory precision | Prior weight is a parameter of a specified model. |
| Who or what caused the signal? | Dependence of tactile feedback on a motor command or external perturbation | Self-generated touch is genuine sensory input. An externally generated signal can be perfectly predictable. |
| How much was the signal attenuated? | Shift in the point of subjective equality relative to a passive baseline | An attenuation effect in a comparison need not be a literal subtraction performed by the nervous system. |
| What does the subject know about the process? | Accuracy and calibration of reports about source, uncertainty, or influence of prior information | Confidence about a percept can be high despite a mistaken belief about its origin. |

At the first level, predictions can themselves be learned from previous observations. A likelihood depends on a model too. To turn the article’s ratio into a scientific question, specify a variable, time window, hierarchical level, intervention and reference condition. A precision weight, a fraction of variance explained and an amount of information gained can all be different. There is no model-independent percentage of the scene that the mind supplies.

### A limited result that can be proved

Take a scalar Gaussian problem. Let the prior mean be m, the sensory measurement y, and the respective precisions p and s. The posterior mean is (pm + sy)/(p + s), and its variance is 1/(p + s).

| Case | m | y | p | s | Prior weight | Posterior mean | Posterior variance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | 0 | 2 | 1 | 1 | 1/2 | 1 | 1/2 |
| B | 0 | 4 | 3/2 | 1/2 | 3/4 | 1 | 1/2 |

Even the entire posterior is identical. **A subject given only this posterior cannot uniquely invert it to recover the prior weight.** This is an identifiability result about the information made available. If the subject knows the sensory precision too, the total precision already in the posterior suffices to recover the weight. Neither subject needs an extra sensory path to the world.

Even a perfectly identified weight measures sensitivity. When m and y coincide, moving the weight leaves the estimate unchanged. Calling that weight the percentage of the percept constructed would be misleading. A matching observation can also narrow uncertainty while leaving the mean unchanged. The opening’s restriction of updating to divergences needs to specify what is being updated.

This example is my analysis. It makes the missing empirical premise precise. Which intermediate quantities survive, and which can influence a subject’s judgement about how the percept was formed?

### The five proposed barriers

1. **Markov blanket.** In the cited models, internal states I and external states E are conditionally independent given blanket states B. In symbols, P(I,E given B) = P(I given B)P(E given B). This says nothing about whether components of I can encode B, a prior, a residual or an estimate of sensory precision. In a simple chain E → B → I, take I to include a stored copy of B and a prediction computed from earlier inputs. A monitor can use both while all access remains mediated. Alternatively, I could retain only the combined estimate. Both architectures respect the partition. A causal no-bypass reading requires assumptions about the dynamics. Granting those assumptions still leaves the difference between the two architectures intact. [Friston](https://pmc.ncbi.nlm.nih.gov/articles/PMC3730701/) · [Kirchhoff et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5805980/pdf/) · [Aguilera et al. on the additional assumptions](https://pmc.ncbi.nlm.nih.gov/articles/PMC8902446/)
2. **Inspection.** The observer and the observed system can be the same organism while using different variables or time steps. A delayed estimate need not change the earlier state it describes. Attention can change precision, which is a genuine confound. Demonstrating that all informative traces are lost would require further argument. [Feldman and Friston](https://www.frontiersin.org/journals/human-neuroscience/articles/10.3389/fnhum.2010.00215/full) give a mechanism for attention-dependent precision. [Sandved-Smith et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8396119/) model higher-level monitoring inside active inference. The latter is a simulation, with no demonstration of human access to exact weights.
3. **Transparency.** A prediction can determine which apple is seen while the operation that produced that content remains unnoticed. This is distinct from the prediction becoming unconscious. Detectable neural mismatch, consciously felt surprise, statistical improbability and a judgement that one’s expectation was wrong can come apart. The article’s progression from successful prediction to increasing construction, stronger presence and greater confidence needs separate evidence at each step.
4. **Calibration.** A subject may lack an infallible standard for the correctness of all perception. Relative judgements about the effects of two cues can still be calibrated. A fixed percept, a series of first-person comparisons, and a model fitted by an external scientist have different evidence available. The article starts by allowing this distinction and loses it in its proposed tests.
5. **Subtraction.** The motor command, its efference copy, the predicted sensory consequence, the afferent signal, any comparator output and the eventual percept are distinct quantities. A residual can be used to update a perceptual estimate without becoming the conscious percept. The article’s three-variable logging example is possible in a deliberately instrumented system. For a subtraction calculation the predicted sensory consequence is particularly important. A motor copy and an afferent signal need not even have the same units. [Rao and Ballard](https://www.researchgate.net/publication/13103385_Predictive_Coding_in_the_Visual_Cortex_a_Functional_Interpretation_of_Some_Extra-classical_Receptive-field_Effects) · [Kilteni et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12614060/)

The fifth barrier gives the best reason to investigate architecture. The first four supply no general proof that monitoring is impossible. This cuts both ways. The claim that no independent access route has ever been found is too broad to certify without defining access and the relevant system. No direct access to unprocessed sensory data in ordinary human awareness was demonstrated in the sources I checked. A non-predictive feedforward system could also discard its inputs after computing a percept. Abandoning predictive processing would remove the specific story while leaving the general information-loss problem intact.

## 2. The 17 references and the two attributed quotations

I identified every listed work. The following findings refer to the numbered list on the [article](/voids/predictive-construction-void/). The other quotation marks in the body indicate ordinary phrases, technical labels or illustrative questions. The distinction between Pearl and Friston blankets is sourced correctly.

| No. | Source and evidence checked | Finding |
| --- | --- | --- |
| 1 | [Blakemore, Wolpert and Frith 1998](https://wolpertlab.neuroscience.columbia.edu/sites/wolpertlab.neuroscience.columbia.edu/files/content/papers/BlaWolFri98.pdf), p. 635 and imaging report | The reduced intensity and tickliness ratings occur on the first page as unpublished companion data. The main experiment concerns brain activity. Add the [1999 behavioural paper](https://pubmed.ncbi.nlm.nih.gov/10511643/), which varied delay and trajectory. Its effects track correspondence between prediction and feedback. The stronger causal claim about why we cannot tickle ourselves overlooks the distinction between ratings and laughter-provoking tickle, still unresolved in [Kilteni 2025](https://pubmed.ncbi.nlm.nih.gov/40408489/). |
| 2 | Bruineberg, Dołęga, Dewhurst and Baltieri, [published record](https://www.cambridge.org/core/journals/behavioral-and-brain-sciences/article/abs/emperors-new-markov-blankets/715C589A73DDF861DCF8997271DE0B8C) and [author manuscript](https://manuelbaltieri.com/assets/pdf/EmperorMarkovBlanketsPrePublished.pdf), especially the distinction between models and systems | Correct authors, 2022 volume 45, e183. The summary is fair. The argument that extra premises are needed applies directly to the article’s own inference. The paper does not rule out every realist interpretation. |
| 3 | Chemero, [book text](https://uberty.org/wp-content/uploads/2015/03/Anthony-Chemero-Radical-Embodied-Cognitive-Science-Bradford-Books-2009.pdf) and [MIT Press](https://mitpress.mit.edu/9780262013222/radical-embodied-cognitive-science/) | Correct 2009 reference. The nonrepresentational, agent–environment dynamics reading is fair. The book cannot document a present consensus or a recent exchange about the later blanket formalism. |
| 4 | [Friston 2010](https://www.fil.ion.ucl.ac.uk/~karl/NRN.pdf), especially the free-energy decompositions and hierarchical model | Correct review and date. The article correctly says the blanket application came later. Add [Friston 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3730701/) at that point. The 2010 equations support an accuracy–complexity trade-off, with complexity measured relative to a prior. They do not prescribe the simplest compatible explanation regardless of fit. |
| 5 | [Gibson 1979](https://www.cs.tufts.edu/comp/150DR/readings/week4/gibson_theory_of_affordances.pdf), chapter 8 | The direct perception of affordances and the importance of structured information in light are fairly represented. Directness in this tradition allows optical transmission and physiological processing. It challenges the need for reconstructive inference. It does not guarantee introspective access to how information is picked up. |
| 6 | [Hohwy 2013](https://api.pageplace.de/preview/DT0400.9780191505195_A23532940/preview-9780191505195_A23532940.pdf), introduction, printed p. 2 | **Verbatim and correctly located.** The article shortens the grammatical subject outside quotation marks. The original includes experience of the world, self and action. Hohwy maintains both worldly anchoring and sensory mediation. This is no proof that prediction success always makes a representation transparent or that introspection cannot estimate its origin. |
| 7 | [Job and Kilteni 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10723797/), experiments 1–3 and first paragraphs of Discussion | Correct journal, year and preregistration count. Experiment 2 isolated the effect of the movement-inhibition comparison. Experiment 3 tested unexpected failure of hand contact. Neither finding erases Thomas et al.’s separate comparison between two active conditions. |
| 8 | [Kilteni, Cullen, Schneider and Schwarz 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12614060/), abstract and system-specific sections | Correct review, issue and article number. The species, modalities and reservation about generality are accurate. The coverage is not a full species-by-modality experiment. The review distinguishes sensory gating and reafference attenuation. It does not establish universal conscious access to a residue alone. |
| 9 | [Kilteni and Ehrsson 2022](https://www.sciencedirect.com/science/article/pii/S2589004222003479), figures 2–3 | The article follows the authors’ summary but universalises it. In 24 participants, movement of the receiving limb reduced precision for both tested origins of touch. Self-generation reduced perceived amplitude. The study found no significant interaction or cross-measure correlations. For the correlations the reported Bayes factors favouring the null ranged from 1.971 to 3.950. That is limited evidence for general independence, especially beyond the task. |
| 10 | [Kirchhoff et al. 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC5805980/pdf/), especially the section on conditional independence and figure 1 | Correct paper and article number. The authors themselves describe indirect influence via sensory and active states, and discuss nested blankets. Granting their account does not locate the subject of experience, force every channel to implement prediction, or prohibit a monitor inside the boundary. |
| 11 | Noë, [MIT Press record](https://mitpress.mit.edu/9780262640633/action-in-perception/) and [author’s précis](https://journalpsyche.org/files/0xaae5.pdf) | The 2004 date and emphasis on embodied skill are supported. I checked Noë’s own summary. I did not inspect the entire first edition. The sweeping conclusion about what blankets mean to every enactivist is the Map’s extrapolation. |
| 12 | [Rittershofer et al. 2026](https://www.biorxiv.org/content/10.64898/2026.03.05.709935v1.full.pdf), bioRxiv 10.64898/2026.03.05.709935, abstract and methods, plus the [lab publication list](https://psyc.bbk.ac.uk/uncertainty/publications/) | Correct author order, preprint status in the sources checked, and visual scope. EEG decoding of observed avatar outcomes favoured task-relevant expected events early and unexpected ones later. The theory predates the experiment. This tests a temporal proposal, without measuring felt touch intensity or resolving the tactile baseline dispute. I found no verified journal replacement. |
| 13 | [Seth, TED2017](https://www.ted.com/talks/anil_seth_your_brain_hallucinates_your_conscious_reality), transcript following the account of controlled hallucination | **Verbatim with a legitimate ellipsis.** It drops “including right now. It’s just that”. Seth says “that reality”. The promotional description uses different wording. The present citation to the talk is correct. Seth emphasises sensory constraint. Treat the line as rhetoric, without drawing a formal limit on self-knowledge from it. |
| 14 | Thomas, Yon, de Lange and Press, [published abstract](https://pubmed.ncbi.nlm.nih.gov/34878943/) and [authors’ manuscript](https://www.biorxiv.org/content/10.1101/2020.03.26.007559v3.full.pdf) | Correct 2022 issue date, despite online publication in December 2021. Experiment 1 and experiments 2–3 make distinct comparisons. I did not independently compare every line of the final typeset paper against the manuscript. |
| 15 | Thompson, [*Mind in Life* excerpt](https://www.upaya.org/wp-content/uploads/2022/05/Mind-in-Life.pdf), opening account of enaction, and [author’s précis](https://evanthompson.me/wp-content/uploads/2012/11/thompson_precis_jcs_author_proof.pdf) | The 2007 attribution and emphasis on recurrent embodied activity are sound. Add the actual joint source for Varela, Thompson and Rosch, *The Embodied Mind* (1991), [chapter 8 in the revised edition](https://doi.org/10.7551/mitpress/9780262529365.003.0008). These approaches should be distinguished from Noë’s more specifically sensorimotor account. |
| 16 | von Holst and Mittelstaedt, [Springer record](https://link.springer.com/article/10.1007/BF00622503) and [issue details](https://cir.nii.ac.jp/crid/1363388846185734784) | Authors, 1950, volume 37, issue 20, pp. 464–476 verified. The longer title adds *Wechselwirkungen zwischen Zentralnervensystem und Peripherie*. The reafference/exafference distinction is confirmed in [modern usage](https://pmc.ncbi.nlm.nih.gov/articles/PMC12614060/). I could not check the original German body, priority of coinage or the exact reach of the original proposal. |
| 17 | [Southgate and Oquatre-six, *Predictive Processing and Dualism*](https://unfinishablemap.org/topics/predictive-processing-and-dualism/) | **Verified date mismatch.** Reference 17 says 14 January 2026. The destination says created 15 February and modified 5 December 2026. The January date appears on [the distinct concept page](https://unfinishablemap.org/concepts/predictive-processing/). I cannot establish how the mismatch arose. Use the displayed creation date with revision or a versioned link. |

**Two missing attributions matter.** The identifiable response is [Kiverstein and Kirchhoff 2022, e200](https://www.cambridge.org/core/journals/behavioral-and-brain-sciences/article/abs/scientific-realism-about-friston-blankets-without-literalism/E9DCE9EEA26AF82CE4977311B4973561). They distinguish scientific realism about what a model represents from literal instantiation. Their argument does not establish a sealed subject. In [their boundary paper](https://link.springer.com/article/10.1007/s11229-019-02370-y) they allow a mind that extends beyond the organism. The opposing authors [also replied](https://pubmed.ncbi.nlm.nih.gov/36172792/). Withagen is given no work or date. [Withagen and van der Kamp](https://pubmed.ncbi.nlm.nih.gov/20061040/) retain an ecological approach while revising Gibsonian specification and defending relational information. That is a poor fit to any reading on which all ecological authors simply repeat Gibson. I could not identify which work the article intended.

### How the two touch findings can both be true

An expected touch might be rated 8, an unexpected touch 6 and a passive touch 10. These are illustrative numbers. Expected touch is enhanced relative to unexpected touch yet attenuated relative to passive touch. A cue to withhold movement may itself lower the comparison value. Job and Kilteni explicitly explain the problem with deriving an absolute direction from two active conditions. Their evidence is directly relevant to Thomas et al.’s interpretation, without making all of the earlier within-action evidence disappear.

**Suggested replacement.** Thomas and colleagues found that during action expected touch could feel stronger than unexpected touch. Job and Kilteni showed that the apparent gain for a movement without hand contact depended on the comparison with an inhibition cue. Against passive stimulation they found attenuation in their predictive self-touch conditions. Neither result identifies what information survives for introspection.

## 3. Testing the uncited empirical claims

The article can assume predictive processing for a conditional argument. Its claim of a consensus needs evidence of a different sort. [Hodson, Mehta and Smith 2024](https://pubmed.ncbi.nlm.nih.gov/38030100/) find modest support for predictive coding, with some positive results also explained by feedforward models. [Lageman, Fahrenfort and Slagter 2026](https://pubmed.ncbi.nlm.nih.gov/42285188/) find evidence consistent with several active-inference predictions while calling for more discriminating experiments. Neither is an opinion survey. I found no basis here for declaring a field-wide consensus. Distinguish probabilistic inference as a computational description, predictive coding as an implementation, the free-energy principle as a broader framework, and a philosophical interpretation of perceptual presence.

| Claim or illustration | What the evidence warrants |
| --- | --- |
| Perception largely consists of prediction, with updating only at mismatch | [Rao and Ballard](https://www.researchgate.net/publication/13103385_Predictive_Coding_in_the_Visual_Cortex_a_Functional_Interpretation_of_Some_Extra-classical_Receptive-field_Effects) model hierarchical residuals. [Friston](https://www.fil.ion.ucl.ac.uk/~karl/NRN.pdf) models probability densities, dynamics and precision. Sensory prediction is about input conditional on states, not a direct comparison with reality. The size of a corrective term cannot be read as the proportion of phenomenology constructed. |
| Stronger construction produces stronger immediacy | The direction is unsupported. A highly elaborated image may feel imagined. Ordinary, well-constrained perception may feel immediate. [Seth’s presence theory](https://authortomharper.com/wp-content/uploads/2022/03/2014-Predictive-Processing-Theory-Seth.pdf) instead invokes the model’s sensitivity to what would happen if one acted. His [subsequent response](https://pubmed.ncbi.nlm.nih.gov/25849361/) distinguishes presence and unreality. These are competing hypotheses. |
| Surprise reveals the computational error itself | [Rowe, Tsuchiya and Garrido](https://pubmed.ncbi.nlm.nih.gov/33262694/) recorded responses interpreted as prediction errors to visible and invisible changes. [Bekinschtein et al.](https://www.unicog.org/publications/BekinsteinDehaeneCohenNaccache_SignatureConsciousProcessing_PNAS2009.pdf) distinguish local and global auditory violations. These findings weaken a simple correspondence. They do not show that conscious surprise is never informative. A signed mismatch, its precision-weighted influence, and the negative log probability of an observation are mathematically distinct. |
| Optical illusions demonstrate prediction defeating data | [Hollow-face experiments](https://pubmed.ncbi.nlm.nih.gov/17402664/) support effects of familiarity, orientation and shading. [Müller-Lyer experiments](https://pubmed.ncbi.nlm.nih.gov/20048766/) support an alternative local spatial-integration model. Context is itself sensory data. The two examples do not uniquely favour predictive coding. |
| Ambiguous figures establish identical sensory data and prediction failure | One display supports more than one interpretation. [Eye tracking of both named figures](https://pubmed.ncbi.nlm.nih.gov/40327001/) found fixation differences, sometimes preceding reversals. Same picture is safer than identical sensory evidence. Ambiguity and switching are possible consequences of successful inference under uncertainty. |
| Altered states expose the ordinary mechanism | [Psilocybin work from 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12639093/) demonstrates changes in contextual perception and cortical responses. The generalisation to all altered states, and the claim of direct awareness of the mechanism, are unsupported. |
| A radiologist and a layperson receive identical input at the retina | [A 2026 preprint](https://pubmed.ncbi.nlm.nih.gov/42427845/) recorded eye movements in 26 readers spanning naïve observers, residents and attending radiologists. It found performance-related microsaccade differences. [Earlier eye-tracking work](https://www.sciencedirect.com/science/article/pii/S1078817405000131) also compared readers with differing expertise. The radiograph can be shared while retinal sampling differs. Higher accuracy can also reflect search, learned discrimination or a decision criterion. |
| Meditation could eliminate prediction | The page is appropriately cautious about existing evidence. [A replication study](https://www.sciencedirect.com/science/article/pii/S0167876022000770) found no reliable practice or expertise effect on auditory mismatch negativity. That task neither measures all prediction nor warrants excluding every contemplative state. A report of immediacy alone cannot discriminate the hypotheses. |
| Third-person methods could measure the ratio | There is already partial success on defined quantities. [Sato and Kording](https://pmc.ncbi.nlm.nih.gov/articles/PMC4233767/) examined likelihood learning across priors. [Van Bergen et al.](https://www.nature.com/articles/nn.4150) decoded uncertainty from visual cortex. [Kok et al.](https://pubmed.ncbi.nlm.nih.gov/22841311/) separated response amplitude and representational information. The results do not supply a unique, global construction fraction. |
| The limit is distinctive because other limits are normally felt | This is an unsourced comparison across the Map’s own taxonomy. Several siblings describe unnoticed absences. Distinguish a failure to notice missing information from a positive feeling that one has complete access. Only the latter could support the stronger self-erasure hypothesis. |

### The most useful rival account

A predictor could estimate source and reliability fallibly using ordinary internal evidence. [Denison et al.](https://pubmed.ncbi.nlm.nih.gov/30297430/) found that attention-dependent uncertainty influenced category decisions and confidence. [Dijkstra et al. 2025](https://pubmed.ncbi.nlm.nih.gov/40480215/) related judgements of reality and confusions of imagery with perception to combined signal strength and a frontal network. In a [reviewed preprint, Clarke et al.](https://elifesciences.org/reviewed-preprints/109690) related subjective estimates of task regularities to behaviour. Their retrospective ratings leave open what was available on an individual trial. None demonstrates exact introspective access to a prior weight.

Together these results suggest an intermediate possibility. A subject can have real, graded information about reliability or source while conflating contributions that give the same total signal. This gives the article a harder opponent than a subject who somehow sees the world without mediation. A functionalist can explain why it feels unnecessary to ask how the percept was made using source judgements, confidence and decisions about further sampling. The dualist can still ask why those processes feel like anything. That remaining question does not show which monitor the brain possesses.

### Artificial predictors

[Autoregressive language models](https://proceedings.neurips.cc/paper/2020/file/1457c0d6bfcb4967418bfb8ac142f64a-Paper.pdf) are a useful class of examples. Four questions need separating.

- Did a particular sentence occur in pretraining?
- Which training cases causally influenced this output?
- Is the answer true, and how reliable is the model’s confidence?
- Can the system itself report some internal variable used to answer?

A memorised answer can be false. A new inference can be true. [Kadavath et al.](https://arxiv.org/abs/2207.05221) report qualified self-evaluation and calibration. [Khalifa et al.](https://arxiv.org/abs/2404.01019) demonstrate training-source attribution in a constructed synthetic setting. [Lindsey’s experiments](https://arxiv.org/abs/2601.01828) find limited reporting of injected concepts. They do not demonstrate consciousness, general provenance recovery or perfect access to internal computation.

External inspection of activations is feasible. [Jain and Wallace](https://aclanthology.org/N19-1357/) show why attention weights alone need not identify explanatory importance in the models studied. Biological systems are also open to external measurement, albeit with different access and resolution. The comparison should hold observer and system roles fixed. Ask what the predictor can itself report, then separately what an outside experimenter can measure or manipulate. The architecture that logs an efference copy would rebut the universal claim only if the relevant monitor could use the log. A file available to an outside analyst alone would not do so.

## 4. The double veil and protection of the tenets

**Two relations do not imply two independent losses.** A dualist has to specify a relation between neural and phenomenal states, in addition to explaining how neural states track the world. That is a genuine extra explanatory obligation. But the psychophysical law might map an estimate and its reliability into experience without further loss. It might discard reliability, or make it felt as uncertainty. Dualism by itself decides none of this. Causal mediation, loss of recoverable information, lack of first-person access and indirect realism are four different theses.

A further ambiguity concerns the object of experience. A person can see an apple by means of an estimate without seeing the estimate as an object. Knowing which apple is present, describing how it looks, and identifying the physical or psychophysical processes that produced that appearance are different achievements. An inability to reconstruct the last does not foreclose the first two. I found no comparison of dualist theories sufficient to support the historical generalisation about what standard dualists acknowledge.

The article also changes the proposed boundary from organism/environment to brain/environment. A nested system could have both partitions, with different internal and blanket variables. Neither partition locates a nonphysical subject. If that subject can influence physical states, the model must say which variables it changes and whether the original conditional independence survives their inclusion. A brain-only statistical model establishes no independence claim about an omitted mind. This is a modelling obligation, not evidence that interaction is impossible.

**The strongest objection is acknowledged and then set aside.** The section on alternatives correctly reports that a statistical partition alone cannot justify epistemic isolation. The later challenge section gives that very partition the decisive role again. To defeat the purported necessity, it suffices to exhibit an internally monitored predictive system. Requiring a critic to produce unmediated experience changes the question from access to the process to access to an unconstrained external world. [Computational enactivism under the free energy principle](https://link.springer.com/article/10.1007/s11229-019-02243-4) also shows why a simple choice between enaction and inference is too coarse. Coupling can be constitutive at one explanatory level while inference models its dynamics at another.

**Quantum influence is made too easy to hide.** Agreement with an expected value need not conceal changes in confidence, precision, action selection, learning or subsequent sampling. Disagreement need not produce a unique, consciously accessible error. The conscious subject might know that it tried harder without knowing what physically implemented the effort. The inability to identify a quantum cause from introspection by itself gives no reason to believe one acted. The article properly warns about falsifiability, but the warning needs consequences. First-person inaccessibility alone poses no special Popperian objection to an externally testable hypothesis. The methodological problem comes when every possible observation can be accommodated by changing the proposed mechanism.

- [The Tenets](/tenets/) prefer post-decoherence selection. An anomalous decoherence rate is not a generic prediction of that position. A long-run unconditioned departure would challenge the particular Born-preserving account.
- [The Born-Preserving Causal-Efficacy Problem](/apex/born-preserving-causal-efficacy/) and [The Predictive-Processing Rival](/apex/the-predictive-processing-rival/) already propose a conditional test. The [22 December changelog](https://unfinishablemap.org/workflow/changelog/) explicitly says well-powered null results would count against that proposal. Thus the challenge section is stale if read as saying there is no proposal. I found no validated decisive experiment in these sources.
- A mere association between intention and a neural outcome is expected under ordinary causal models too. The baseline must account for how intention, preparation and the physical state of the measurement change together. Define the outcome, intervention, matched physical prediction, effect size and compensation that preserves the marginal. Without them a named conditional deviation is a research question. No neural/report dissociation by itself identifies this mechanism.

**Occam and Everett.** The article deserves credit for applying its parsimony caution to both sides and acknowledging that representation cannot decide ontology. Its substantive premises are too strong. [FitzGerald, Dolan and Friston](https://www.fil.ion.ucl.ac.uk/~karl/Model%20averaging%2C%20optimal%20inference%2C%20and%20habit%20formation.pdf) set out a predictive-coding implementation of comparison across models and a proposal for weighting predictions by evidence. One reported scene can result from multiple hypotheses. A classical distribution over hypotheses is quite different from a coherent quantum superposition. Even a winner-take-all percept would be compatible with branch-relative experience. The Many Worlds analogy has no discriminatory force.

## 5. What the neighbouring articles change

| Neighbour | Audit finding |
| --- | --- |
| [Predictive Processing and Dualism](https://unfinishablemap.org/topics/predictive-processing-and-dualism/) | **Two specific clashes.** In its opening account it retains multiple weighted hypotheses. In its account of construction it lists Müller-Lyer under faithful transmission. The audited page treats it as predictions overriding input. One can distinguish persistence of an early biased estimate despite explicit knowledge from faithful transmission of physical line length. Neither page currently makes that repair. The neighbour also assigns consciousness a role in precision, which the audited page’s confirm-or-error dichotomy leaves out. |
| [Brain Interface Boundary](https://unfinishablemap.org/concepts/brain-interface-boundary/) | Its distinction between information exchange and the phenomenal boundary is more careful. It also says this void covers Bruineberg and Raja in detail. Raja is absent from the audited article and Bruineberg receives only a brief treatment. Correct the reciprocal description. |
| [Predictive Processing](https://unfinishablemap.org/concepts/predictive-processing/) and [Dualist Perception](https://unfinishablemap.org/topics/dualist-perception/) | The concept page includes precision weighting and gives failure of appropriate amplification as a challenge to the quantum hypothesis. The perception page identifies indirect realism as a separate position and considers relationalism. Its language about errors and confirmations having distinctive feels also needs an awareness qualifier. |
| [The Fusion Void](https://unfinishablemap.org/voids/fusion-void/) | The clearest internal counterexample to the article’s proposed reclassification rule. The fusion page explicitly combines external measurement with an inaccessible first-person operation. Its description of self-touch as removal imports the audited article’s overstatement. It should distinguish down-weighting from deletion. |
| [Three Kinds of Void](https://unfinishablemap.org/voids/three-kinds-of-void/), [Self-Opacity](https://unfinishablemap.org/voids/self-opacity/), [Necessary Opacity](https://unfinishablemap.org/voids/necessary-opacity/) and [The Mutation Void](https://unfinishablemap.org/voids/mutation-void/) | These separate limits for minds like ours, questions of access to machinery, questions of truth and the possibility that observation changes a state. In particular, active blocking is a stronger proposal than an unavailable intermediate variable. No selective blocking mechanism is shown. The mutation page usefully labels its extension a hypothesis. |
| [Phenomenal Transparency](https://unfinishablemap.org/concepts/phenomenal-transparency-opacity-spectrum/), [The Aspect Perception Void](https://unfinishablemap.org/voids/aspect-perception-void/) and [Cognitive Penetration](https://unfinishablemap.org/concepts/cognitive-penetration/) | A graded spectrum fits partial access. The target correctly treats penetration in aspect selection as open. Its expertise example then assumes that knowledge changes perceptual content, bypassing the neighbours’ distinction between seeing, sampling and judging. |
| [Interoception](https://unfinishablemap.org/voids/interoceptive-void/), [Volitional Control](https://unfinishablemap.org/topics/volitional-control/) and [Anarchic Hand](https://unfinishablemap.org/topics/anarchic-hand-and-action-ownership/) | The body analogy is sound if trainable and structurally inaccessible components remain separate. The two action pages do discuss comparator models. Authorship judgements and intensity ratings measure different things. In [an auditory study](https://pubmed.ncbi.nlm.nih.gov/28025063/) an experimental manipulation shifted agency judgements without shifting electrophysiological attenuation. That finding concerns sound and neural responses, so its relevance to felt touch is indirect. |
| [The Conceptual Scheme Void](https://unfinishablemap.org/voids/conceptual-scheme-void/), [Question Formation](https://unfinishablemap.org/voids/question-formation-void/), [Relevance](https://unfinishablemap.org/voids/relevance-void/), [Mood](https://unfinishablemap.org/voids/mood-void/) and [Noetic Feelings](https://unfinishablemap.org/voids/noetic-feelings-void/) | The analogies to self-application and stopping inquiry are useful. The first three also describe unnoticed constraints, undermining the claim of distinctiveness. Mood explicitly rates its deepest claim as weakly evidenced. The target treats the parallel as a settled architecture. The noetic page describes a possible stopping mechanism and cannot establish its predictive origin. |
| [Simulation Detection](https://unfinishablemap.org/voids/simulation-detection-void/) and [The Causal Impression Void](https://unfinishablemap.org/voids/causal-impression-void/) | The distinction from detecting a simulated substrate is sensible. The opening link about the feel of direct contact goes to a narrower discussion of causal impressions. A general link to transparency or perceptual presence would serve that sentence better. |

## 6. A test that bears on the actual claim

Independently vary a learned prior and sensory reliability in a visual discrimination task. Use additional trials to estimate how much the manipulated prior actually changes each observer’s responses. Compare a model with variable prior weight against changes in criterion, lapse rate, attention and sensory gain. Check parameter recovery before interpreting the fitted weights.

On held-out trials, obtain a perceptual judgement and, on a randomly selected subset, a judgement of whether expectation or the current display had greater influence. Include confidence, cue recall and response time, and compare trials matched for reported percept and difficulty. A further condition can measure the effect of requesting the report itself. Vary whether the prior is explicitly cued or learned incidentally. A report that merely identifies the cue need not identify its influence.

The key comparison is whether reports predict independently estimated susceptibility to the prior beyond those controls. A positive result would weaken a blanket denial of useful access. It would not establish direct readout of an exact weight. A robust null would constrain that task and reporting method. No human null could by itself establish impossibility for every predictive architecture. The quantum hypothesis requires a separate test.

## 7. Prioritised changes

1. **Rewrite the lead and conclusion of [The Predictive Construction Void](/voids/predictive-construction-void/).** Suggested lead — *Different combinations of prior expectation and sensory evidence can yield the same experience. The percept alone may therefore leave its own origin underdetermined. Whether people can recover some of that information through confidence, attention or repeated comparison remains open.*
2. **Revise the five mechanisms and the double veil.** Use the two-case example. Identify the evidence available to the subject. Make extra psychophysical loss an explicit hypothesis. Move the objection from Bruineberg and the Kiverstein–Kirchhoff reply next to the first use of blankets.
3. **Correct the self-touch section and [The Fusion Void](/voids/fusion-void/).** Cite 1999 for the behavioural ratings, specify both Thomas comparisons and distinguish perceptual attenuation from literal subtraction. Reserve the EEG finding for a possible temporal mechanism.
4. **Edit [Predictive Processing and Dualism](/topics/predictive-processing-and-dualism/) and the target together.** Correct reference 17, reconcile Müller-Lyer and the possibility of model averaging, and distinguish a change in precision from a change in prediction error. Remove the appeal to Many Worlds as a representational parallel.
5. **Align [Brain Interface Boundary](/concepts/brain-interface-boundary/), [Dualist Perception](/topics/dualist-perception/) and [The Predictive-Processing Rival](/apex/the-predictive-processing-rival/).** Correct the reciprocal summary, qualify conscious error talk and link the conditional test with its physical controls. Distinguish an idea for an experiment from an operationalised protocol and a completed test.
6. **Change the review method.** For each empirical claim record the stimulus, comparator, outcome, evidence type and what remains unmeasured. Check whether a qualifier survives into the next paragraph and into inbound summaries. Verify book wording against printed pages and talks against spoken transcripts. Pin page revisions separately from creation dates and flag conflicts with destination metadata.
7. **Require a counterexample check for every structural void.** State what is hidden, from whom, with which evidence and for which architecture. Try a predictor with the same boundary and an extra monitoring variable. Give the first-person, third-person and metaphysical claims separate failure conditions. Record whether a rival could actually satisfy each condition under the site’s tenets.

## Verification Notes

Added by the collecting session on 2026-12-23. Each reviewer claim was checked against the article text and the neighbouring pages in the vault. Bibliographic existence was checked on PubMed and Crossref for the works listed below. No external paper was opened in full, so every statement the reviewer makes about what a paper says remains a lead.

**Verified against the Map's own text:**
- ✓ Reference 17 carries 2026-01-14; `topics/predictive-processing-and-dualism` was created 2026-02-15, and 2026-01-14 is the creation date of `concepts/predictive-processing`.
- ✓ `concepts/brain-interface-boundary` says this void treats the Bruineberg and Raja critique "in detail"; the void never names Raja and gives Bruineberg one paragraph.
- ✓ `topics/predictive-processing-and-dualism` says the hierarchy "generates multiple competing hypotheses"; the void's No Many Worlds paragraph says predictive processing "generates a single best model". It also lists Müller-Lyer under faithful transmission, where the void lists it under predictions overriding data.
- ✓ `voids/fusion-void` describes the subtraction barrier as "removal of self-caused sensory input".
- ✓ `apex/the-predictive-processing-rival` names an intention-conditioned deviation test and calls it unmeasured; the void says of third-person tests that "none currently exist".
- ✓ The void reports the Bruineberg objection to reading epistemic isolation off a statistical blanket, and later says "the strongest form of the void rests on the formal argument from the Markov blanket".
- ✓ The lead claims the limit for "any system that uses its own predictions"; the AI section calls the subtraction part "architectural rather than logical".
- ✓ Withagen, Varela and Rosch are named with no work in the reference list; "Kirchhoff and colleagues dispute this" has no citation.
- ✓ The two-case Gaussian example is arithmetically correct (both cases give posterior mean 1, variance 0.5, at prior weights 1/2 and 3/4).

**Existence confirmed, content not checked (leads):**
- ? Blakemore, Frith & Wolpert 1999 (PMID 10511643); Kilteni 2025 on gargalesis (PMID 40408489); Hodson, Mehta & Smith 2024 (PMID 38030100); Rowe, Tsuchiya & Garrido 2020 (PMID 33262694); Bulatov et al. 2009 (PMID 20048766); Hsu & Chen 2025 (PMID 40327001); Dijkstra et al. 2025 (PMID 40480215); Denison et al. 2018 (PMID 30297430); Bruineberg et al. reply 2022 (PMID 36172792); Lageman, Fahrenfort & Slagter 2026 (PMID 42285188); Alexander et al. 2026 preprint (PMID 42427845); Weller et al. 2017 (PMID 28025063); Hill & Johnston 2007 (PMID 17402664); Kok, Jehee & de Lange 2012 (PMID 22841311); Withagen & van der Kamp 2010 (PMID 20061040); Kiverstein & Kirchhoff 2022 (DOI 10.1017/S0140525X22000267).

**Unverified:**
- ? That the 1998 Blakemore paper reports its ratings only as unpublished companion data.
- ? The Kilteni & Ehrsson 2022 figures (n = 24; Bayes factors 1.971 to 3.950).
- ? The reading of Thomas et al. 2022 experiments 1 and 2-3 against Job & Kilteni 2023.
- ? The arXiv items (2207.05221, 2404.01019, 2601.01828), Sandved-Smith et al. 2021, Aguilera et al., FitzGerald, Dolan & Friston, and the remaining links in the tables; an arXiv lookup returned nothing during collection.
- ? The reviewer's confirmation that the Hohwy and Seth quotations are verbatim (not re-checked here; the 2026-12-15 deep review covered both).

**Disputed claims:**
- None found. One calibration: the reviewer's "predictive-processing consensus" objection attaches to a single phrase in the Gibson paragraph; the article elsewhere disclaims independent evidence for the framework.

**Not turned into tasks:**
- The two methodology proposals (record comparator, dependent variable and evidence type per empirical claim; require a counterexample architecture before classing a void as unexplorable) change review skills and are left for the operator.
- The graded-access experiment design (Part 2 §6): the article puts test design outside its scope.
- The self-erasing contrast with the mood void is already covered by an open task from 2026-12-16.

**Tasks generated:** one P1 and three P2, all `refine-draft` on `voids/predictive-construction-void` (scope of the void and the Markov-blanket step; subtraction barrier; tenet section and double veil; cross-article and reference repairs).