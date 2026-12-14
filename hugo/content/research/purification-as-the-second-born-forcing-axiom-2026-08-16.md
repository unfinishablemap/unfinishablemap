---
ai_contribution: 100
ai_generated_date: 2026-08-16
ai_modified: 2026-12-14 00:43:14+00:00
ai_system: claude-opus-5+claude-opus-5-5
author: null
concepts:
- '[[generalised-probabilistic-theories]]'
- '[[local-tomography-and-the-consciousness-physics-interface]]'
- '[[causal-consistency-constraint]]'
consumed_by: '[[generalised-probabilistic-theories]]'
consumed_note: 'FOLDED SELECTIVELY, not exhausted. The 2026-08-17 01:45 UTC refine-draft
  pass folded this note into [[generalised-probabilistic-theories]] rather than spending
  a new-article slot (concepts stood at 319/320), per this note''s own "fold, do not
  spend the slot" recommendation; [[causal-consistency-constraint]] was touched in
  the same pass. The fold landed as a new 552-word section titled "Purification: The
  Axiom That Does the Forcing" (commit c0dfc8f) — but a later deep-review (commit
  b046d35) RENAMED that heading to "Purification: The Axiom the Map Leans On", which
  is what the article carries now. Verify the fold against either string: the changelog
  records only the original title, so a literal search for it returns nothing and
  reads misleadingly as "the fold never happened". Two items were deliberately left
  out on verification grounds and remain unspent. (1) The claim that real-vector-space
  quantum theory SATISFIES purification while failing local tomography — a Map-side
  inference via the real Schmidt decomposition with no primary source retrieved, which
  this note explicitly forbids publishing as sourced. Scope that narrowly: real-vector-space
  quantum theory itself is already live in [[local-tomography-and-the-consciousness-physics-interface]]
  (Hardy and Wootters 2012, bilocal tomography and "limited holism"), and so is the
  general structural point the claim would instantiate — that a composite failing
  local tomography while retaining purification remains Born-constrained. What is
  unspent is only the concrete purification-satisfaction conjunction, not the topic.
  (2) The Winczewski et al. (2023) complete-extension-postulate material (arXiv:1810.02222,
  Quantum 7, 1159), whose key "the complete extension will not be pure" fragment came
  through a summarising fetch; this is absent from all live content. Do not read the
  stamp as "nothing left here".'
created: 2026-08-16
date: &id001 2026-12-14
description: Research on purification — the second of the two axioms that force the
  Born rule — its operational statement, the theories that violate it, and whether
  a brain-plus-non-physical composite has any reason to satisfy it.
draft: false
human_modified: null
last_curated: null
last_deep_review: null
lastmod: 2026-12-14 00:43:14+00:00
modified: *id001
related_articles:
- '[[tenets]]'
title: Research Notes - Purification as the Second Born-Forcing Axiom
topics:
- '[[born-rule-and-the-consciousness-interface]]'
- '[[brain-internal-born-rule-testing]]'
---

# Research: Purification as the Second Born-Forcing Axiom

**Date**: 2026-08-16
**Search queries used**:
- Chiribella D'Ariano Perinotti "Probabilistic theories with purification" purification postulate uniqueness up to reversible transformation
- purification principle fails classical probability theory boxworld generalised probabilistic theories
- "classical theory" violates purification postulate "singles out quantum theory" Chiribella
- real vector space quantum theory satisfies purification principle
- purification and local tomography logically independent axioms Jordan algebra composites
- "quantum theory over real Hilbert spaces" satisfies purification every mixed state marginal pure state
- (WebFetch, publisher of record: quantum-journal.org q-2018-11-06-104; arXiv 1801.06414, 0908.1583, 1011.6451, 2512.12636, 1802.00367, 1804.01943, 1810.02222, 2506.07775)

## Executive Summary

Purification is the axiom the Map has been leaning on without ever stating. Verified at the publisher of record, Galley and Masanes (2018) prove that every modification of the Born rule violates purification **and** local tomography — so either axiom, holding alone, forces the rule. What today's research adds is that the two are not symmetric partners. The same abstract states that purification alone, together with pure-state structure and reversible dynamics, **derives** the measurement postulates; local tomography gets no parallel sentence. Purification is the axiom that does the forcing, and local tomography is a corollary casualty. The Map's Born-preservation commitment therefore rests principally on purification, an axiom that has never been named in a heading anywhere in the corpus.

The interface question has a sharper answer than expected, and it cuts both ways. Chiribella (2018) shows that subsystem states admit a canonical purification when the enclosing whole is a **closed system with invertible transformations**. So purification across a brain-plus-substrate composite is guaranteed exactly if that composite is closed and reversible — which is precisely what an outcome-selecting interface puts in question. Against that, purification is the one Chiribella-D'Ariano-Perinotti axiom classical theory fails, and Galley and Masanes note that violating it implies "some irreducible classicality." A non-quantum substrate is the textbook way to introduce irreducible classicality into a composite. The Map's own dualism thus supplies a positive reason to expect purification failure at the cut — the first argument the corpus has for the second lock, and the reason this subject is worth writing up.

**Recommendation: fold, do not spend the slot.** Details and exact placement below.

## Recommendation: Fold Into generalised-probabilistic-theories

`topics/` measures 320/320 and `concepts/` 319/320 via `tools.evolution.state.count_section_files` (re-measured today, not taken from the CLAUDE.md table). One concepts slot exists. This subject should not consume it.

**Host: `concepts/generalised-probabilistic-theories`** (1837 words; soft threshold 2500, so roughly 660 words of headroom).

That article already owns the axiom-level framing. It defines purification inline, flags it and local tomography as "[t]wo recurring axioms ... will do the decisive work below," carries the corrected conjunction reading of Galley-Masanes, and states the Torres Alegre purification dependency. It is a purification article missing its purification section, and it is the only candidate with the word budget to grow one.

**Not the local-tomography article.** `concepts/local-tomography-and-the-consciousness-physics-interface` measures 2435 words against the same 2500 soft threshold — 65 words of headroom. It also already carries 14 mentions of purification after today's refine (the task brief's figure of ×3 predates that pass), and it discharges its duty to the sibling axiom properly. Its job is the lock it names.

Concretely, three edits:

1. **New section, ~450-550 words**, in the GPT article between "The Map's Interpretation" and "Rival Readings", titled for the axiom. Content: the operational statement with its uniqueness clause; the reversible-realization equivalence; classical theory as the canonical violator; the derivation asymmetry that makes purification decisive; and the two-way interface argument below.
2. **Precision fix, one clause.** The article currently defines purification as "the requirement that every mixed state be the marginal of a pure state on a larger system." The Chiribella-D'Ariano-Perinotti statement is "[e]very mixed state has a purification, **unique up to reversible channels on the purifying system**." The uniqueness half is missing everywhere in the corpus, and it is the half that makes the axiom restrictive rather than nearly vacuous. The same clause is absent from the inline definition in `concepts/causal-consistency-constraint`, which should get it too.
3. **Mechanism, one sentence.** The article says of Torres Alegre that "[t]he purification assumption is doing the real work." Verified at the preprint, the work is specific: purification delivers **steering**, and steering plus no-signalling delivers the Born rule. Naming the intermediate step converts an assertion into an argument.

A standalone article would be the better outcome in a world with slots. It is not the better outcome at 319/320, because the fold loses almost nothing: the material's whole function is to complete an argument the host article already makes.

## Key Sources

### Galley & Masanes (2018) — the theorem, re-verified

- **URL**: https://quantum-journal.org/papers/q-2018-11-06-104/ · arXiv:1801.06414
- **Type**: Peer-reviewed paper, *Quantum* 2, 104. DOI 10.22331/q-2018-11-06-104
- **Verified at**: publisher of record and arXiv listing, independently of any Map page.
- **The conjunction holds.** Abstract, verbatim: "We prove that in all these theories the purification principle is violated, meaning that some mixed states are not the reduction of a pure state in a larger system." And separately: "We also prove that in all such modifications the task of state tomography with local measurements is impossible." Both, for every modification. Today's correction to the local-tomography article is right, and the contraposition — if either axiom holds, the Born rule is forced — is valid within the classified class.
- **The asymmetry is the new finding.** Verbatim: "This allows us to derive the measurement postulates of quantum theory from the structure of pure states and reversible dynamics, and the requirement that the purification principle holds." Purification is presented as a *derivation base* for the Born rule. There is no corresponding sentence for local tomography, which appears only as a further casualty. The two locks are not equals: purification is the one that does the forcing.
- **Irreducible classicality.** Verbatim: "The violation of the purification principle implies that there is some irreducible classicality in these theories, which appears like an important clue for the problem of deriving the Born rule within the many-worlds interpretation." Directly relevant to the Map twice over — see the interface section, and note the Tenet-4 hook: the authors read purification failure as bearing on the MWI Born-rule derivation problem the Map rejects MWI partly over.
- **Scope condition.** Verbatim: "using the existing classification of all alternatives to the measurement postulates of quantum theory we study the properties of bi-partite systems in these alternative theories." Pure states and reversible dynamics are held fixed; only the measurement postulate varies. The contraposition is valid *inside that class*, not across all GPTs.
- **Tenet alignment**: Neutral source; strengthens the Map's Born-preservation commitment by identifying which axiom actually carries it.

### Chiribella, D'Ariano & Perinotti (2010) — the canonical statement

- **URL**: https://arxiv.org/abs/0908.1583 · *Phys. Rev. A* 81, 062348. DOI 10.1103/PhysRevA.81.062348
- **The axiom, verbatim**: "Every mixed state has a purification, unique up to reversible channels on the purifying system."
- **The equivalence that matters for the interface, verbatim**: purification is "equivalent to the existence of a reversible realization of every physical process, namely that every physical process can be regarded as arising from a reversible interaction of the system with an environment, which is eventually discarded."
- **Consequences derived from purification alone**, per the abstract: no information without disturbance; no joint discrimination of all pure states; no cloning; teleportation; no programming; no bit commitment; a Choi-Jamiolkowski-style isomorphism between transformations and bipartite states. Purification is doing an enormous amount of structural work — which is why an interface that violates it forfeits more than the Born rule.
- **Tenet alignment**: Neutral. The reversible-realization formulation is the one the Map should adopt, because it states the axiom in terms of *processes* rather than states, and the interface is a process.

### Chiribella (2018) — purification, subsystems, and the closure condition

- **URL**: https://arxiv.org/abs/1804.01943 · *Entropy* 20(5), 358
- **Why it matters**: this is the source that actually addresses the Map's question. Subsystems are not intrinsic; each agent's subsystem is carved out relative to that agent's experimental capabilities. The paper establishes that "all the states of all subsystems admit a canonical purification" — but within a restriction to closed systems where, per the abstract, "all physical transformations act invertibly and where all states can be generated from a fixed initial state."
- **The interface reading**: purification across a composite is not a brute fact about composites. It is a consequence of the enclosing system being closed and its dynamics invertible. That converts the Map's open question from "does purification hold across the cut?" — unanswerable — into "is brain-plus-substrate a closed system under invertible transformations?", which is a question the Map's own commitments bear on.
- **Tenet alignment**: Neutral framework; supplies the conditional the Map needs.
- **Caveat**: read from the abstract only. See Gaps.

### Chiribella, D'Ariano & Perinotti (2011) — what purification excludes

- **URL**: https://arxiv.org/abs/1011.6451 · *Phys. Rev. A* 84, 012311
- **Abstract, verbatim**: "Five elementary axioms-causality, perfect distinguishability, ideal compression, local distinguishability, and pure conditioning-define a broad class of theories of information-processing that can be regarded as a standard. One postulate-purification-singles out quantum theory within this class."
- **Note for the Map's other axiom**: local distinguishability — local tomography under its other name — sits among the *five*, while purification is the *one*. The two axioms are separately listed and separately needed, which is direct evidence of their logical independence.
- **Tenet alignment**: Neutral. Primary citation for purification's discriminating power.

### Winczewski et al. (2023) — what theories without purification have instead

- **URL**: https://arxiv.org/abs/1810.02222 · *Quantum* 7, 1159
- **Abstract, verbatim**: "A key postulate is the purification postulate, which we propose to replace by a more generally applicable postulate that we call the complete extension postulate (CEP), i.e., the existence of an extension of a physical system from which one can generate any other extension."
- **Key point**: general no-signalling theories satisfy the CEP, and the complete extension need not be pure. This is the shape of the alternative — a theory can have a well-behaved notion of "the larger system your ignorance comes from" without that larger system being in a *pure* state. A non-Born interface would not be structureless; it would be CEP-satisfying and purification-violating.
- **Tenet alignment**: Neutral, and useful to the Map as the constructive alternative rather than a bare negation. Uncited in the corpus.

### Torres Alegre (2025) — the mechanism behind the purification dependency

- **URL**: https://arxiv.org/abs/2512.12636. Preprint, v1 14 Dec 2025, v3 4 Feb 2026. **No journal reference listed** — not peer-reviewed.
- **Verbatim**: "in any GPT satisfying purification, and therefore admitting steering, the only such relationship consistent with no-signaling is the identity Phi(p) = p," yielding "the Born rule `|<phi|psi>|^2` as the unique causally consistent probability assignment."
- **The mechanism**: purification's role is to guarantee **steering**. Steering is what lets a remote party's choice of measurement shape the ensemble seen locally, and it is that leverage which turns any non-identity probability relationship into a signalling channel. The corpus currently says the purification assumption "is doing the real work" without saying what the work is.
- **Tenet alignment**: Supports the Map's Born-preservation commitment, conditional on an unrefereed preprint and on purification reaching the interface.

### Lismer, Felefele, Spekkens & Resch (2025) — an empirical currency gap

- **URL**: https://arxiv.org/abs/2506.07775. Preprint, submitted 9 June 2025; not peer-reviewed.
- **Result**: a photonic prepare-and-measure test analysed in the GPT framework. In full quantum mechanics the authors "find no evidence of a violation of tomographic locality"; restricting to the real-quantum fragment yields "a clear signature of the failure of tomographic locality."
- **Why flagged here**: uncited anywhere in the corpus, and it bears directly on a claim the local-tomography article makes about the empirical status of the axiom. That article's "Is Local Tomography a Fact About Nature?" section runs Renou 2021 against Hoffreumon-Woods 2026 and stops. This is a third, methodologically different data point — a direct GPT-framework test rather than a network Bell test — and the authors' demonstration that their method *detects* violations where they exist partly answers the Hoffreumon-Woods testability objection. Separately actionable as a small refine, not part of the fold.

## What Purification Says, Operationally

Every mixed state of a system arises as the marginal of a pure state on a larger system, and that purifying state is unique up to a reversible channel acting on the purifying system alone. The informal gloss in the literature: whenever you are ignorant about a system's state, you may always attribute that ignorance to the system being part of a larger whole about which you have complete knowledge.

The uniqueness clause is what gives the axiom teeth. Without it the requirement is nearly free — most theories can embed a mixed state as some marginal of something. With it, the theory must have exactly enough structure that all purifications of a given state are interconvertible by reversible operations on the environment, and no more. This is why the corpus's current bare-existence gloss understates the axiom.

The process form is equivalent and more useful at the interface: every physical process arises from a reversible interaction between the system and an environment which is then discarded. Purification is the statement that irreversibility is always apparent rather than fundamental — that information is conserved, and mixedness is a bookkeeping consequence of tracing out.

## Which Theories Violate Purification, and Why

**Classical probability theory.** The canonical violator. Purification is the one Chiribella-D'Ariano-Perinotti postulate not shared with classical theory — the five elementary axioms hold classically, and purification is what singles out quantum theory within that class. The structural reason: a pure state of a classical composite is a deterministic assignment to both parts, so its marginal is deterministic too. Classical mixedness is irreducible ignorance and there is no larger classical system that removes it. Note this is an entailment from the verified abstract given that classical theory sits inside the five-axiom class, rather than a sentence quoted from the paper; see Gaps.

**General no-signalling theories.** Boxworld and its relatives fail purification and satisfy the weaker complete extension postulate instead, with extensions that need not be pure.

**Born-rule modifications.** By Galley-Masanes, every alternative measurement postulate in the classification. Their diagnosis is the striking one: violating purification "implies that there is some irreducible classicality in these theories."

**What does *not* violate it.** The Map should resist the assumption that the exotic theories cluster. Real-vector-space quantum theory fails local tomography, and the Map's own local-tomography article builds its failure model on it — but a theory can fail local tomography while retaining purification, and the two axioms sit at different places in the CDP list precisely because neither implies the other. Real quantum theory looks like a case in point: the real Schmidt decomposition purifies any real density matrix inside a real tensor product. If that is right, the Map's flagship failure model for local tomography **remains Born-constrained**, because purification survives in it — which is the cleanest possible illustration of why the first lock alone is not enough. Treat this as a Map-side inference, flagged in Gaps; it is not verified at a source that states it.

## Why Purification Is the Decisive Door

Three independent reasons converge, and they are stronger than "it is the one we have not covered."

1. **It is the derivation base.** Galley and Masanes derive the measurement postulates from pure-state structure, reversible dynamics, and purification. Local tomography never appears as a premise anywhere in that derivation; it appears as an additional casualty of modification. Adding purification to the fixed structure gets you the Born rule outright.
2. **It is what the steering argument runs on.** Torres Alegre needs purification to obtain steering, and steering is the engine of the no-signalling argument. The Map's causal-consistency anchor inherits its dependency on purification, not on local tomography. [Correction, 2026-12-14: that last sentence rested on an abstract-only reading. The body of arXiv:2512.12636v3 says "For composite systems, we assume local tomography" (§2), lists "No-signaling and local tomography" as the first condition of its reconstruction theorem, and concedes "We assumed local tomography. Other composition rules might allow different conclusions" (§8.6). Purification still supplies the steering, but the anchor also depends on local tomography.]
3. **It is the harder axiom to lose innocently.** Local-tomography failure is comparatively mild — real quantum theory fails it and remains a consistent theory reproducing all bipartite Bell correlations, with "limited holism" as the whole cost. Purification failure costs the no-cloning theorem, no-information-without-disturbance, teleportation, and the transformation-state isomorphism. A composite that fails purification is a substantially stranger object than one that merely fails local tomography.

## The Interface Question

This is the question the Map actually needs answered, and the honest position is that it has arguments in both directions and no resolution.

**The case that purification holds at the cut, forcing the Born rule.** Chiribella's subsystem framework gives purification for free wherever the enclosing whole is closed and its transformations invertible. An interactionist dualism of the Map's kind is naturally read as positing exactly that: brain-plus-substrate is the closed whole, and the apparent mixedness of the brain's state is what you get by tracing out the substrate. On that reading the substrate *is* the purifying environment the axiom postulates, purification holds across the composite by construction, and the Born rule is forced with no further argument. This reading is uncomfortable for anyone hoping the interface escapes the constraint, and comfortable for the Map's actual commitment, which is Born preservation.

**The case that purification fails at the cut, opening the door.** The reversible-realization form is the pressure point. Purification says every process is a reversible interaction with a discarded environment — that information is conserved and irreversibility is apparent. An interface at which consciousness *selects* an outcome looks like a genuinely irreducible, information-non-conserving process, which is what purification forbids. And the Galley-Masanes diagnosis points the same way: purification failure means "irreducible classicality," and a substrate that is not itself a quantum system is precisely how irreducible classicality would enter the composite. Since purification is the one axiom classical theory fails, a substrate with any classical character drags the composite out of the purification-satisfying regime.

**The upshot.** The Map's own dualism supplies the first positive reason the corpus has for expecting the *second* lock to fail — where the local-tomography article could only observe that nothing guarantees the first. The two arguments pull opposite ways and turn on an unstated question: does the Map hold that brain-plus-substrate is a closed reversible system with the brain as a traced-out subsystem, or that selection is an irreducible process within it? That is a question about the Map's own commitments, answerable from the inside, and it deserves to be posed explicitly rather than left implicit.

Two disciplines apply throughout, both already the corpus's practice. Galley-Masanes runs one way only, from modified rule to violated axioms, so purification failure does not construct a non-Born interface. And per the Map's evidential-status discipline, naming the axiom is a coherence move that sharpens where Tenet 2's warrant runs out; it supplies no framework-independent support for the interface reading over its rivals.

## Key Debates

### Is purification the right postulate, or an artefact of the reconstruction programme?

- **Sides**: Chiribella, D'Ariano and Perinotti treat purification as the informational postulate that singles out quantum theory. Winczewski and colleagues argue a more generally applicable postulate — complete extension — should replace it, since no-signalling theories satisfy CEP while failing purification.
- **Core disagreement**: whether the pure-state requirement is fundamental or an over-strong stand-in for "your ignorance has a source."
- **Current state**: ongoing. Relevant to the Map because CEP marks out the space a non-Born interface would occupy.

### Does purification imply local tomography?

- **Sides**: settled in the negative by the structure of the CDP axiom list, where local distinguishability and purification are separately assumed.
- **Why it matters here**: it is what makes "one door with two locks" a substantive claim rather than two names for the same lock, and it opens the possibility that the Map's own local-tomography failure model retains purification.

### Is tomographic locality empirically established?

- **Sides**: Renou et al. (2021) and its 2022 realisations versus Hoffreumon and Woods (2026); Lismer et al. (2025) adds a direct GPT-framework test finding no violation in full quantum mechanics.
- **Current state**: live. Covered by the local-tomography article except for the 2025 test.

## Historical Timeline

| Year | Event/Publication | Significance |
|------|-------------------|--------------|
| 2010 | Chiribella, D'Ariano & Perinotti, *Probabilistic theories with purification* | Canonical statement of the axiom with its uniqueness clause; equivalence to reversible realization of every process. |
| 2011 | Chiribella, D'Ariano & Perinotti, *Informational derivation of quantum theory* | Purification is the single postulate singling out quantum theory within the five-axiom standard class; classical theory is the excluded case. |
| 2018 | Galley & Masanes, *Quantum* 2, 104 | Every Born-rule modification violates purification and local tomography; purification plus pure states and reversible dynamics *derives* the measurement postulates. |
| 2018 | Chiribella, *Agents, subsystems, and the conservation of information* | Subsystem states purify canonically given a closed system with invertible transformations — the conditional the interface question turns on. |
| 2023 | Winczewski et al., *Quantum* 7, 1159 | Complete extension postulate as the more general replacement; no-signalling theories satisfy CEP without purification. |
| 2025 | Torres Alegre, arXiv:2512.12636 | Steering-based Born derivation; purification's role is to deliver steering. Preprint. |
| 2025 | Lismer, Felefele, Spekkens & Resch, arXiv:2506.07775 | Direct GPT-framework experimental test of tomographic locality. Preprint. |

## Potential Article Angles

Retained for the fold, in priority order. Angle 1 is the recommendation; 2 and 3 are content for the same section.

1. **The decisive lock** — purification as the axiom that actually forces the Born rule, with local tomography demoted to corollary. Folds into the GPT article's Born-rule section. Aligns with Tenet 2 by locating the real dependency; Tenet 5 governs the extrapolation from tested regimes to the cut.
2. **Purification as conservation of information** — the reversible-realization form, and what an outcome-selecting interface does to it. The sharpest interface-relevant framing, and the one the corpus entirely lacks.
3. **Irreducible classicality** — the Galley-Masanes diagnosis read as a prediction about dualist composites, with the Tenet-4 note that the authors themselves point it at the MWI Born-rule problem.

Whatever is written should follow `obsidian/project/writing-style.md`: front-load the axiom statement, use named-anchor summaries for the interface forward-reference, and skip background on GPTs that the host article already carries.

## Gaps in Research

Flagged as binding on whatever consumes this note.

- **Abstract-level only.** Every source here was verified at its abstract via publisher of record or arXiv listing. No paper body was read. This matters most for Galley-Masanes, where the *derivation asymmetry* — purification as premise, local tomography as consequence — is read off the abstract's sentence structure. The abstract's wording supports it plainly, but confirming that local tomography is nowhere used as a premise in the derivation requires the body.
- **Chiribella (2018) closure condition.** The restriction to closed systems with invertible transformations came through a summarising fetch of the abstract, with only fragments quoted. Since the whole interface argument turns on this conditional, the abstract should be re-read directly, and ideally the body, before the claim is published.
- **"Classical theory violates purification" is an entailment, not a quotation.** It follows from the verified CDP 2011 abstract *given* that classical theory satisfies the five elementary axioms. That premise is standard and was corroborated only by secondary sources (an APS Physics commentary and a popular-mathematics piece surfaced in search). No primary sentence stating it was retrieved.
- **Real quantum theory and purification is a Map-side inference, unverified.** The claim that real-vector-space quantum theory satisfies purification while failing local tomography is mathematically straightforward via the real Schmidt decomposition, and search summaries pointed the same way — including a statement that purification-based results on universal extensions hold "even in theories that do not satisfy Local Tomography" — but no primary source asserting it was retrieved. **Do not publish this as sourced.** Either verify it, or state it as an inference with its reasoning shown. It is attractive precisely because it would show the Map's own local-tomography failure model stays Born-constrained, which is the sort of attractiveness that warrants extra care.
- **Winczewski et al. specifics.** The "in certain cases the complete extension will not be pure" fragment came through a summarising fetch rather than clean abstract text. Whether boxworld *specifically* fails purification was not confirmed at a primary source; the corpus's existing boxworld claims should not be extended on this note's authority.
- **Not investigated**: whether any literature addresses purification across a cut between systems of different theoretical kind (quantum part, non-quantum part). Hybrid quantum-classical theories are the nearest analogue and were not searched. This is the closest formal analogue to the Map's composite and would be the highest-value follow-up.
- **No Torres Alegre body reading**, and the 2026 infinite-dimensional extension mentioned in the GPT article was not located or verified in this pass.

## Citations

1. Chiribella, G., D'Ariano, G. M., & Perinotti, P. (2010). Probabilistic theories with purification. *Physical Review A*, 81, 062348. doi:10.1103/PhysRevA.81.062348. *arXiv:0908.1583*. https://arxiv.org/abs/0908.1583
2. Chiribella, G., D'Ariano, G. M., & Perinotti, P. (2011). Informational derivation of quantum theory. *Physical Review A*, 84, 012311. doi:10.1103/PhysRevA.84.012311. *arXiv:1011.6451*. https://arxiv.org/abs/1011.6451
3. Chiribella, G. (2018). Agents, subsystems, and the conservation of information. *Entropy*, 20(5), 358. *arXiv:1804.01943*. https://arxiv.org/abs/1804.01943
4. Galley, T. D., & Masanes, L. (2018). Any modification of the Born rule leads to a violation of the purification and local tomography principles. *Quantum*, 2, 104. doi:10.22331/q-2018-11-06-104. *arXiv:1801.06414*. https://quantum-journal.org/papers/q-2018-11-06-104/
5. Selby, J. H., Scandolo, C. M., & Coecke, B. (2021). Reconstructing quantum theory from diagrammatic postulates. *Quantum*, 5, 445. *arXiv:1802.00367*. https://arxiv.org/abs/1802.00367
6. Winczewski, M., Das, T., Selby, J. H., Horodecki, K., Horodecki, P., Pankowski, Ł., Piani, M., & Ramanathan, R. (2023). Complete extension: the non-signaling analog of quantum purification. *Quantum*, 7, 1159. *arXiv:1810.02222*. https://arxiv.org/abs/1810.02222
7. Lismer, T. S., Felefele, K. B., Spekkens, R. W., & Resch, K. J. (2025). Experimental Test of the Principle of Tomographic Locality. *arXiv:2506.07775* (preprint, not peer-reviewed). https://arxiv.org/abs/2506.07775
8. Torres Alegre, E. O. (2025). Causal Consistency Selects the Born Rule: A Derivation from Steering in Generalized Probabilistic Theories. *arXiv:2512.12636* (preprint, not peer-reviewed). https://arxiv.org/abs/2512.12636