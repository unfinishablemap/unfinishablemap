---
ai_contribution: 100
ai_generated_date: 2026-12-18
ai_modified: 2026-12-18 16:44:36+00:00
ai_system: claude-opus-5-5
author: null
concepts:
- '[[control-theoretic-will]]'
- '[[motor-selection]]'
- '[[attentional-economics]]'
created: 2026-12-18
date: &id001 2026-12-18
description: 'Todorov and Jordan''s optimal feedback control: a fully physical controller
  that corrects only task-relevant deviations. A fold into control-theoretic-will,
  not a new article.'
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-18 16:44:36+00:00
modified: *id001
recommended_action: fold
related_articles:
- '[[the-psychophysical-control-law]]'
target_section: concepts
target_slug: control-theoretic-will
title: Research Notes - Optimal Feedback Control and the Narrow Channel
topics:
- '[[free-will]]'
---

# Research: Optimal Feedback Control and the Narrow Channel

**Date**: 2026-12-18 (the filename keeps the harvest date, 2026-12-13, as the task specified)
**Source task**: P3 research-topic harvested from optimistic-2026-12-13-psychophysical-lawfulness-wing, Uncovered Subjects 2
**Search queries used**: WebSearch "Todorov Jordan 2002 optimal feedback control theory of motor coordination PMC full text"; Crossref `works/{DOI}` for 10.1038/nn963, 10.1038/nn1309, 10.1038/nrn1427, 10.1007/s002210050738; PubMed efetch for PMIDs 12404008, 15332089, 15208695, 10382616; full-text PDF of Todorov & Jordan (2002) from a Berkeley EECS mirror (10 pages, Nature Publishing Group typeset copy, page markers 1226–1235 present).

## Executive Summary

Todorov and Jordan (2002) model motor coordination as stochastic optimal feedback control. The optimal controller does not enforce a planned trajectory. It corrects only the deviations that interfere with the task goal and leaves variability in redundant dimensions uncorrected. This gives a quantitative motor-control example of the claim at [control-theoretic-will](/concepts/control-theoretic-will/) §What Control Theory Adds, "Bandwidth as design constraint, not deficiency": a controller can govern a high-dimensional plant by acting on only a few task-relevant dimensions. The theory is fully physical. It is an example of the host page's own concession that "A physicalist could adopt every element of the control-theoretic framing" (§Analogy, Model, and Ontology), and it supplies nothing for the tenet paragraphs. **Verdict: fold**, +99 words including the reference, drafted below. A standalone concepts article is not warranted: one theory, one point, and the Map's use of it is a single illustration.

## Key Sources

### Todorov & Jordan (2002), "Optimal feedback control as a theory of motor coordination" [full text]
- **Metadata (Crossref, verified)**: Todorov, E. & Jordan, M. I. *Nature Neuroscience* 5(11), 1226–1235, November 2002. doi 10.1038/nn963. PMID 12404008. Published online 28 October 2002.
- **URLs**: https://doi.org/10.1038/nn963 ; https://pubmed.ncbi.nlm.nih.gov/12404008/ ; full text read at https://www2.eecs.berkeley.edu/Research/Projects/CS/vision/motion/Berkeley/coordination.pdf
- **Key points**:
  - Coordination puzzle: goals are reached reliably while movement details vary from trial to trial. Variability is confined to a redundant subspace (the "uncontrolled manifold" of Scholz & Schöner), not suppressed.
  - The optimal feedback controller corrects only deviations that matter to the task. As a result, variability builds up in task-irrelevant directions, and the controller offers little resistance to perturbations in those directions.
  - Synergies, controlled parameters and "simplifying rules" emerge as properties of the optimal control law. The authors explicitly deny that they are shortcuts the controller adopts to make its job easier (see caution 2 below).
- **Quotes (verbatim)**: (Page numbers come from the PDF's page markers, which the two-column text extraction scatters, so treat them as approximate. The p. 1228 placement of the "minimal intervention" passage is firm, because the "1228" footer falls inside that paragraph.)
  - [abstract, PubMed] "We show that the optimal strategy in the face of uncertainty is to allow variability in redundant (task-irrelevant) dimensions. This strategy does not enforce a desired trajectory, but uses feedback more intelligently, correcting only those deviations that interfere with task goals."
  - [abstract, PubMed] "From this framework, task-constrained variability, goal-directed corrections, motor synergies, controlled parameters, simplifying rules and discrete coordination modes emerge naturally."
  - [full text, p. 1228, Results subsection "The minimal intervention principle"] "Our explanation of this phenomenon follows from an intuitive property of optimal feedback control that we call the 'minimal intervention' principle: deviations from the average trajectory are corrected only when they interfere with task performance."
  - [full text, p. 1228] "An optimal feedback controller has nothing to gain from correcting task-irrelevant deviations, because its only concern is task performance, and, by definition, such deviations do not interfere with performance."
  - [full text, Results, perturbation passage; about p. 1232–1233, page not pinned] "Because an optimal controller allows variability in task-irrelevant dimensions, it should also offer little resistance to perturbations in those dimensions." *(The fold does not use it.)*
  - [full text, Results, path-length example] "the optimal control signals are synergetically coupled—not because the controller is trying to 'simplify' the control problem, but because the synergy is the optimal solution to that problem."
  - [full text, Discussion, about p. 1233] "The emergence of goal-directed corrections, motor synergies, discrete coordination modes, simplifying rules and controlled parameters indicates that these phenomena may reflect the operation of task-optimal control laws rather than computational shortcuts built into the motor system."
- **"Minimal intervention" label**: verified in the full text (section heading and the p. 1228 sentence above). It may be quoted with the single quotation marks the authors use. Todorov and Jordan also published a companion NIPS 2002 paper titled "A Minimal Intervention Principle for Coordinated Movement" [metadata only, from search results; not read].
- **Tenet alignment**: Neutral. A fully physical, computational model of a physical controller.

### Todorov (2004), "Optimality principles in sensorimotor control" [abstract]
- **Metadata (Crossref, verified)**: Todorov, E. *Nature Neuroscience* 7(9), 907–915, 2004. doi 10.1038/nn1309. PMID 15332089, PMCID PMC1488877.
- **URL**: https://pubmed.ncbi.nlm.nih.gov/15332089/ (Europe PMC full-text request returned a server error, so the full text was not read.)
- **Quote** [abstract]: "Recent work has redefined optimality in terms of feedback control laws, and focused on the mechanisms that generate behavior online." Also: "At the heart of the framework is the relationship between high-level goals, and the real-time sensorimotor control strategies most suitable for accomplishing those goals."
- **Use**: review-level confirmation that OFC is the mainstream optimality framework in motor control. The fold does not need it.

### Scott (2004), "Optimal feedback control and the neural basis of volitional motor control" [metadata only]
- **Metadata (Crossref, verified)**: Scott, S. H. *Nature Reviews Neuroscience* 5(7), 532–545 (PubMed: 532–546), 2004. doi 10.1038/nrn1427. PMID 15208695.
- PubMed has no abstract for it, and the text was not read. Do not quote it. The title alone shows that OFC has been proposed as a framework for the neural basis of *volitional* control, so a writer could reasonably cite the title to make that point. Nothing beyond the title should be attributed to Scott.

### Scholz & Schöner (1999), "The uncontrolled manifold concept: identifying control variables for a functional task" [abstract]
- **Metadata (Crossref, verified)**: Scholz, J. P. & Schöner, G. *Experimental Brain Research* 126(3), 289–306, 1999. doi 10.1007/s002210050738. PMID 10382616.
- **URL**: https://pubmed.ncbi.nlm.nih.gov/10382616/
- **Quotes** [abstract]: "We give an operational meaning to "controlled" and "uncontrolled" and describe a method of analysis through which hypotheses about controlled and uncontrolled degrees of freedom can be tested. In this conception, control refers to stabilization, so that lack of control implies reduced stability." and "for the task of sit-to-stand, the position of the center of mass in the sagittal plane was controlled."
- **Use**: the empirical signature OFC explains. Todorov and Jordan cite it as their ref. 2. It is optional for the fold and was omitted to stay within budget.

## Major Positions

### Optimal feedback control (Todorov, Jordan, Scott)
- **Core claim**: Motor behaviour follows from a feedback control law that is optimal for the task's cost (task error plus effort) under sensorimotor noise. Planning and execution are not separated, and no desired trajectory is enforced.
- **Relation to site tenets**: neutral and fully physical. Its controller is a computational optimiser of a physical plant. The host page's "Not computationalism" paragraph says the Map's controller "is not a computational system", so the fold must present OFC as an example of the *framing*, never as a model of the Map's controller.

### Trajectory-planning (serial) models
- Todorov and Jordan argue that the evidence is "fundamentally incompatible" with models that "enforce a strict separation between trajectory planning and trajectory execution" [full text, p. 1226]. This matters to the Map only as background.

## Cautions for the writer (read before folding)

1. **Physical on every side.** OFC is the empirical instance of the host page's concession in §Analogy, Model, and Ontology that a physicalist could adopt the whole framing. Do not touch the Relation to Site Perspective paragraphs. Do not suggest that OFC supports, predicts or prefers a non-physical controller. Do not recruit Todorov, Jordan or Scott for dualism. Tenet 5 applies to both sides: the simplicity of a physical OFC account is no argument against the Map, and OFC's success is no argument for it.
2. **It corrects the host's wording slightly.** L102 says low bandwidth "reflects appropriate abstraction—controlling at the right level". Todorov and Jordan locate the selectivity in *optimality*. In their account synergies arise "not because the controller is trying to 'simplify' the control problem", and they are "task-optimal control laws rather than computational shortcuts". The draft fold therefore says that the selectivity "follows from optimality, not from a capacity limit". Do not write that OFC shows the controller *abstracts* or *simplifies*.
3. **Low-dimensional correction is not low bandwidth.** OFC shows that the *corrections* need to span only task-relevant dimensions. In the model, the controller still uses a full state estimate. Do not claim that OFC demonstrates a ~10 bits/s channel or measures any bandwidth. The fold claims only that "correction can be low-dimensional".
4. **Quote subject.** The verbatim abstract's subject is "This strategy" (antecedent: "the optimal strategy in the face of uncertainty"). The fold's lead-in "under uncertainty the optimal strategy" keeps that subject outside the quotation marks. Do not change it to "the controller" inside the quote.
5. **Scott 2004 is metadata only**, so cite only its title. **Todorov 2004** is abstract only.
6. **Name collision.** The live page `voids/assent-void` cites Alexander Todorov (Hasson, Simmons & Todorov 2005), a different person. Do not cross-link.

## Drafted fold

**Host**: `obsidian/concepts/control-theoretic-will.md`, §What Control Theory Adds. Append to the end of the "**Bandwidth as design constraint, not deficiency.**" paragraph (currently L102, ending "…controlling at the right level."), so the bold-lead paragraph structure stays intact. Host length at 16:42Z on 2026-12-18: 2,964 body words against a concepts hard limit of 3,500 (gate `>=`). After the fold: about 3,063.

**Prose (77 words):**

> Todorov and Jordan (2002) give motor control a quantitative version: under uncertainty the optimal strategy "does not enforce a desired trajectory, but uses feedback more intelligently, correcting only those deviations that interfere with task goals". The selectivity follows from optimality, not from a capacity limit, and the theory is wholly physical, a worked instance of the concession below that a physicalist could adopt this framing. It shows that correction can be low-dimensional, not what does the correcting.

**Reference (22 words)**, inserted alphabetically in `## References` between Stapp and Wiener:

> 1. Todorov, E. & Jordan, M. I. (2002). Optimal feedback control as a theory of motor coordination. *Nature Neuroscience*, 5(11), 1226–1235. https://doi.org/10.1038/nn963

**Total: 99 words** (`wc -w`), within the ≤ +100 budget.

"Below" refers to §Analogy, Model, and Ontology, which comes later on the same page and contains "A physicalist could adopt every element of the control-theoretic framing". If an editor prefers an explicit link, the heading-text anchor form is `[[#Analogy, Model, and Ontology|below]]`, at +0 words.

## Potential Article Angles

1. **Fold (recommended)**, as above.
2. A standalone concepts article on optimal feedback control is not recommended. The Map's only use for it is the single illustration above. A separate page would have to restate the physical-sufficiency concession at length and would invite over-reading.
3. Possible later use: [the-psychophysical-control-law](/topics/the-psychophysical-control-law/) §Open Questions asks for a control law "formalised in control-theoretic terms". OFC's cost-function form (task error plus effort) is the standard formal template, but borrowing it would import a computational optimiser that the Map disclaims. Any such note needs the same caution 1 and caution 3.

## Gaps in Research

- Scott (2004) not read (no abstract on PubMed; Nature paywall).
- Todorov (2004) full text not read (Europe PMC error); PMC1488877 should give access on a retry.
- The companion NIPS 2002 "minimal intervention principle" paper was not read.
- No check of post-2010 critiques of OFC, such as debates over whether the nervous system actually solves optimal control problems or uses cheaper heuristics. The fold makes no claim that depends on them.

## Citations

- Scholz, J. P. & Schöner, G. (1999). The uncontrolled manifold concept: identifying control variables for a functional task. *Experimental Brain Research*, 126(3), 289–306. https://doi.org/10.1007/s002210050738 [abstract]
- Scott, S. H. (2004). Optimal feedback control and the neural basis of volitional motor control. *Nature Reviews Neuroscience*, 5(7), 532–545. https://doi.org/10.1038/nrn1427 [metadata only]
- Todorov, E. (2004). Optimality principles in sensorimotor control. *Nature Neuroscience*, 7(9), 907–915. https://doi.org/10.1038/nn1309 [abstract]
- Todorov, E. & Jordan, M. I. (2002). Optimal feedback control as a theory of motor coordination. *Nature Neuroscience*, 5(11), 1226–1235. https://doi.org/10.1038/nn963 [full text]