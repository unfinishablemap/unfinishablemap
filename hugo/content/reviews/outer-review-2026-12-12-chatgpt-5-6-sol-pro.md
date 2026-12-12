---
ai_contribution: 90
ai_generated_date: 2026-12-12
ai_modified: 2026-12-12 05:24:30+00:00
ai_system: chatgpt-5-6-sol-pro
author: Andy Southgate
concepts:
- '[[self-and-self-consciousness]]'
- '[[attention-as-interface]]'
- '[[brain-interface-boundary]]'
- '[[pairing-problem]]'
created: 2026-12-12
date: &id001 2026-12-12
description: 'ChatGPT 5.6 Sol Pro full-site audit: corrections fail to propagate.
  Verified: P-Q2/P-Q3 quantifier clash, overclaims on self, bandwidth, decoherence
  and imagery pages; six P2 tasks.'
draft: false
human_modified: null
last_curated: 2026-12-12
lastmod: 2026-12-12 05:24:30+00:00
modified: *id001
outer_review_conversation_url: https://chatgpt.com/g/g-p-695a7d60af5481919d5c22ad7bcc1648-the-unfinishable-map/c/6b1cad42-0fe0-83eb-908b-2a5c72137d89
outer_review_extraction_method: js-dom
outer_review_extraction_notes: 'Collected 2026-12-12 ~05:10Z, 2h58m after the 02:12Z
  commission. Ready state: one [data-turn-key] turn, [data-talvt-turn-state]=complete,
  no stop button, tab visible. The single [data-markdown-text-style] block was walked
  to markdown in page JS (citation links with query strings stripped; buttons, svg
  and img skipped; 25 KaTeX spans from their TeX annotations; 2 tables). Body 51,358
  bytes, 1,056 lines, 6,655 words, SHA-256 c03d66f615792e0cb8f14c37b31cf82dacfc77915c4daf839801dc3bf4850569
  computed in-page, then POSTed as base64 by a hidden top-level form to a one-shot
  127.0.0.1 listener; the file on disk matched the hash, so no text passed through
  retyping. Completeness: the reply ends on its Final assessment paragraph. collect_review.py
  relabelled the 25 Map links (dropping the anchors in the labels); the Reply was
  then rebuilt from the verified body with Map links as bare-slug wikilinks and the
  reviewer''s anchors kept in backticks. Otherwise the on-disk Reply equals the verified
  body. The prompt was taken from the pending entry.'
outer_review_model_evidence: Backend /backend-api/conversation record (bearer from
  /api/auth/session) shows model_slug gpt-5-6-pro on every node; the final assistant
  message is finished_successfully with end_turn true. The UI carries no per-message
  model label. The commission recorded GPT-5.6 Sol at Pro effort, so the filename
  and ai_system keep the house form chatgpt-5-6-sol-pro (collect_review.py emitted
  chatgpt-5-6-pro).
outer_review_status: processed
related_articles:
- '[[project]]'
- '[[tenets]]'
- '[[quantum-interface]]'
- '[[thought-and-understanding]]'
- '[[agency-and-will]]'
- '[[replies-to-rivals]]'
- '[[phenomenology-of-consciousness-doing-work]]'
- '[[tenet-check-2026-12-11]]'
- '[[system-tune-2026-12-04]]'
subject_articles: []
subject_source: fallback:site-stale-7d
subject_title: Full-site audit
subject_type: site
title: Outer Review - ChatGPT 5.6 Sol Pro (2026-12-12)
topics:
- '[[cognitive-phenomenology-and-the-irreducibility-of-thought]]'
- '[[delegation-meets-quantum-selection]]'
- '[[quantum-darwinism-and-consciousness]]'
- '[[bandwidth-of-consciousness]]'
- '[[the-psychophysical-control-law]]'
---

**Date**: 2026-12-12
**Reviewer**: ChatGPT 5.6 Sol Pro
**Type**: Outer review (external AI analysis)

## About This Review

An "outer review" is an analysis performed by an external AI system rather than the Claude-based workflow that generates most site content. This provides an independent perspective, reducing the risk of self-reinforcing blind spots.

## Prompt

Please conduct a full-site audit of The Unfinishable Map (https://unfinishablemap.org), a philosophy-of-mind site built on five tenets: dualism, minimal quantum interaction, bidirectional interaction, rejection of Many Worlds, and limits on Occam's razor. Before you begin, consult the changelog at https://unfinishablemap.org/workflow/changelog/ so you see recent edits that search indices have not yet picked up. Analyse the site as a whole rather than page by page. Identify (1) novel insights or inferences that the site's own commitments imply but that it has not yet stated; (2) structural weaknesses, such as clusters that are over-built, thin, or poorly connected; (3) tenet-coherence issues, where an article claims more than the tenets license; and (4) contradictions between clusters (topics, concepts, voids, positions and apex articles). Check specific claims and citations against primary sources where you can, and quote the passages you criticise with their URLs. End your report with a list of concrete potential improvements to specific articles and to the site's methodology.

## Reply

# Full-site audit of *The Unfinishable Map*

## Scope and overall verdict

I began with the live changelog and treated the repository-backed live text, rather than search snippets, as authoritative. The changelog through **11 December 2026** shows substantial recent repair work, including regrading claims about mathematics, active inference, intrinsic nature, Many-Worlds identity, and the post-decoherence mechanism. This matters because several criticisms that were valid earlier in December are no longer valid in their original form. 

This is a **full-site structural and coherence audit**, not a line-by-line re-verification of every reference across roughly 370 topics, 370 concepts and 124 voids. I traced the central dependency structure, examined representative material across all five content types, checked the most consequential cross-cluster claims, and spot-checked several primary-source-dependent passages. The site’s own December system reports confirm that topics and concepts are at their configured caps and that the task backlog has grown faster than it is being retired. 

### Overall assessment

The Map is now better described as a **sophisticated, unusually candid research programme for interactionist dualism** than as a developed theory of interactionist dualism.

Its strongest achievement is methodological: it distinguishes tenets from evidence, maintains position registers, records undefeated rivals, exposes mechanism debts, documents corrections and preserves adverse findings. Its weakest point is substantive: the central psychophysical law has still not been stated as a worked causal or mathematical model. The preferred post-decoherence proposal remains externally graded **D**, at the low edge of moderate credence, with “model maturity: programme” and no worked toy model. 

The main site-wide defect is therefore no longer failure to acknowledge objections. It is **failure of corrections and calibrations to propagate**. A carefully qualified position entry may coexist with a stronger topic, void or apex claim. The Positions page itself accurately diagnoses the historical problem as the production of “framework-internal coherence faster than … positions” usable for decisions. The register is a good response to that problem, but it is not yet authoritative enough to control the rest of the corpus. 

The best-supported conclusion of the site as it currently stands is:

> A tightly constrained interactionist framework may be formally coherent and may exploit interpretive openness in quantum mechanics without obvious energy injection or aggregate Born-rule violation.

The site has **not** yet established:

> that consciousness actually occupies that role; that the proposed role is empirically preferable to physicalist or non-interactionist rivals; or that the required selection, indexing, pairing and temporal laws can all be jointly specified.

That distinction should become the public headline of the project.

---

# 1. Important strengths

## 1.1 The site now distinguishes commitment, coherence and evidence

The Tenets page says explicitly that the five tenets are “chosen starting points,” not proven conclusions. It also distinguishes external evidence, framework fit, empirical constraint and methodological commitment more carefully than most philosophical projects with an explicit metaphysical stance. 

The position-register architecture is particularly valuable. Its multi-axis scheme separates:

- subjective credence;
- independent external evidence;
- structural centrality;
- model maturity;
- empirical discriminability;
- framework-internal status.

That is a substantial improvement over the common practice of allowing “important to my theory” to masquerade as “well evidenced.” The register also openly records that its validation machinery is incomplete and that a documented discipline not enforced by a gate remains an intention rather than a control. 

## 1.2 The strongest rivals are increasingly presented as undefeated

The replies register says that illusionism remains a live programme, the Laukkonen–Friston–Chandaria active-inference account is the strongest physicalist rival and has not been refuted, and Griffin’s nondualistic interactionism is the closest non-dualist rival and has not been refuted. This is exactly the correct stance for a partisan site that wishes to remain epistemically useful. 

## 1.3 The site has started discounting pseudo-convergence

The Arguments index now acknowledges that several apparently separate lines share premises: the zombie and functionalist arguments turn on the same conceivability-to-possibility bridge; Occam removes an objection rather than adding independent evidence; and the progression from dualism to interaction to a quantum locus is directional rather than a collection of mutually independent confirmations. 

This discipline should be extended from the arguments catalogue to the entire site. At present, the visual and navigational structure still allows hundreds of phenomenological variations to look more evidentially independent than they are.

## 1.4 Several technically difficult source treatments are substantially accurate

The current treatment of Bradford Saad’s delegatory dualism correctly represents its central structure: experiences take over causal responsibilities that would otherwise belong to matching physical states, under psychophysical laws intended to avoid observable closure violations and overdetermination. Saad’s paper indeed states five constraints, including causal efficacy, apparent closure, avoidance of overdetermination, psychophysical laws and phenomenological preservation under functional duplication. [PubMed Central (PMC)+1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12062107/)

The Map has also improved by treating delegatory causation and quantum difference-making as **distinct mechanism families**, not as pieces that can simply be attached to one another. The interface programme now recognises that a trumping/pre-emption account and a quantum outcome-selection account carry materially different causal commitments. 

---

# 2. Novel or insufficiently canonical inferences

Some of these ingredients appear separately in articles or reviews. What is missing is their promotion into explicit, binding site-wide propositions.

## 2.1 The weakest-bridge ceiling

The Map’s central theory is not one proposition. It is a conjunction:
$$T = D \land S \land A \land Q \land L$$

where:

- $D$: phenomenal consciousness is irreducible;
- $S$: there is a determinate, persisting subject capable of being paired with a physical system;
- $A$: consciousness itself has physical causal efficacy;
- $Q$: that efficacy operates through quantum outcome actualisation;
- $L$: a workable psychophysical law maps subjects, contents or intentions to physical alternatives.

Even before assigning exact probabilities,
$$\Pr(T) \leq \min\{\Pr(D),\Pr(S),\Pr(A),\Pr(Q),\Pr(L)\}.$$

More realistically, the support is conditional:
$$\Pr(T)=\Pr(D)\Pr(S\mid D)\Pr(A\mid D,S)
       \Pr(Q\mid D,S,A)\Pr(L\mid D,S,A,Q).$$

This has an important site-wide consequence: **adding further phenomenological cases cannot raise confidence in the completed quantum-interface theory above the confidence of the subject, causation and mechanism bridges**. A new void may add texture to the explanatory problem, but it does not independently support post-decoherence selection.

The site already acknowledges many individual dependencies, and its background commitments expose the determinate-subject and one-outcome posits. What it lacks is a canonical “weakest-bridge ceiling” that every apex synthesis must inherit. 

### Proposed canonical position

> Evidence for phenomenal irreducibility does not automatically transfer to subject ontology, mental causation, quantum localisation or any particular psychophysical law; confidence in a downstream conjunction is capped by its least-supported indispensable bridge.

This would do more to prevent evidential inflation than another set of local caveats.

---

## 2.2 The Map needs a diachronic arbitration law

The control-law programme asks how an experience or intention selects among alternatives, but the live framework generally treats the conscious input as though it were a state available at a single selection event. Human intentions are temporally extended, hierarchically nested and frequently inconsistent:

- “write the report” persists for hours;
- “open this document” is a subordinate intention;
- impulses may conflict with commitments;
- an intention may be withdrawn after an action begins;
- conscious attention and reported intention can lag relevant neural events.

The missing law is therefore not merely:
$$P(O_t\mid C_t,X_t),$$

but something more like:
$$P(O_t\mid C_{t-\tau:t},X_t,H_t),$$

where $H_t$ encodes intention hierarchy, persistence, conflict and prior selections.

A complete account must specify:

1. what temporal interval of consciousness governs an event;
2. whether recent or sustained intentions receive greater weight;
3. how incompatible simultaneous intentions are resolved;
4. how high-level policies are decomposed into microphysical selections;
5. what happens when the intention changes during implementation;
6. whether an intention can affect only future options or also the currently decohering event.

The delegation article infers that a roughly 10-bit behavioural bottleneck implies “policy-level” rather than event-level selection, but this does not supply the decomposition or arbitration law. It merely moves the missing map from micro-events to policies. 

This temporal problem should be separate from the existing multi-agent aggregation problem. One asks **which subject wins**; the other asks **which temporally extended state of one subject governs this event**.

---

## 2.3 “Publicly conditionable context” needs a formal domain

The Born-preservation machinery depends on a quantifier over public contexts, but no canonical article adequately defines its domain.

A precise commitment would have to identify a set or sigma-algebra $\mathcal X_{\text{pub}}$ such that:
$$\forall X\in\mathcal X_{\text{pub}},\quad
\sum_C P(O\mid C,X)P(C\mid X)=P_{\text{Born}}(O\mid X).$$

But what belongs to $X$?

- experimental instruction;
- task identity;
- subject identity;
- stimulus;
- neural preparation state;
- reported intention;
- retrospective report;
- trial outcome;
- intervention on attention;
- a machine-learning estimate of latent intention;
- post-selection labels?

The answer changes the theory radically. If task, subject and reported intention are all public contexts, then corresponding Born deviations are forbidden. If reported intention is excluded because it is produced after the relevant event, the framework needs a causal-timing rule. If an intention proxy is allowed for testing but excluded from the preservation condition, that exclusion needs a non-ad hoc physical justification.

The site has built sophisticated coupling mathematics around this issue, but has not fixed the quantifier’s domain. The result is the most important live contradiction in the corpus, discussed below.

---

## 2.4 Rejecting Many Worlds relocates the indexical problem; it does not solve it

The Map often treats one-world actuality as preserving a unique answer to “which outcome is mine?” But a one-world ontology can still contain:

- physically duplicated brains;
- indistinguishable successors;
- split-brain cases;
- uncertain subject boundaries;
- multiple possible pairings between subjects and physical systems.

Thus, eliminating Everettian branches does not answer:

> Why is this subject paired with this physical perspective rather than another physically equivalent one?

The issue already appears in archived reviews, but it has not become a sufficiently visible constraint on the live Tenet 4 cluster. The live self article still gives mine-ness a positive role in the anti-Everettian case while conceding elsewhere that the metaphysical reading is not forced by the evidence. 

A more accurate site-wide conclusion would be:

> One-world actuality reduces the number of actual successors but does not, without a pairing law, explain first-personal identity or subject–world assignment.

This would preserve the Map’s rejection of Many Worlds while removing an argument that currently claims more than the tenet licenses.

---

## 2.5 The site has acquired an “audit shadow canon”

There are effectively two epistemic corpora:

1. the live canonical content—tenets, positions, topics, concepts, voids and apex articles;
2. reviews, research notes, tenet checks and changelog entries containing corrections or discoveries not yet promoted into canonical claims.

The second corpus frequently knows more than the first. The current self-consciousness discrepancy was already explicitly identified by the 11 December tenet check. The Born-conditioning conflict was identified in an October check. Yet both remain present in live text.  

An audit result that exists only in a review file does not constrain new prose. The Map therefore needs a promotion protocol:

- **accepted**: converted into a position or binding claim;
- **rejected**: reason recorded;
- **deferred**: owner and decision condition recorded;
- **superseded**: replacement linked.

Until then, reviews can repeatedly rediscover the same inconsistency without changing the theory that generates it.

---

## 2.6 Section caps have become an epistemic prior

Topics and concepts are both at 370/370 and voids at 124/125. New research is consequently routed into existing articles, review notes or low-priority tasks according to storage-policy constraints rather than purely intellectual structure. The site’s own recent research notes explicitly describe article candidates as blocked by the caps.  

This creates a subtle epistemic distortion:

- a genuinely distinct objection may be demoted to a paragraph because the concept namespace is full;
- a weakly distinct absence may remain a separate void because it already occupies a slot;
- folded material inherits the framing and evidential grade of its host;
- the apparent ontology of the site is partially determined by quota history.

The caps may be operationally useful, but they should not determine philosophical individuation. A periodic merge-and-retire process is preferable to treating the caps as permanent category boundaries.

---

# 3. Structural weaknesses by cluster

## 3.1 Topics and concepts: very broad, but too many shared-premise variants

The 740 topic and concept slots give the Map exceptional breadth. The weakness is that numerous articles instantiate the same argumentative template:

1. describe a distinctive phenomenal structure;
2. observe that a purely physical description does not itself contain that structure;
3. infer pressure on physicalism;
4. interpret the structure as fitting the Map’s interface model.

These are often useful phenomenological catalogues. They are not automatically independent evidence for irreducibility, still less for causal efficacy or a quantum interface.

The site therefore suffers from **premise cloning**: many pages are distinct descriptions but depend on the same metaphysical bridge. The Arguments index now discounts analogous duplication among formal arguments, but no dependency-adjusted treatment exists across topics and concepts. 

### Needed change

Each article should label its contribution as one or more of:

- new datum;
- new explanatory target;
- new argument;
- new independent premise;
- application of an existing premise;
- framework fit only.

This would prevent “another phenomenon physicalism must explain” from being visually counted as “another independent reason physicalism is false.”

---

## 3.2 Voids: conceptually productive, but over-built as evidence

The void framework is one of the site’s more original organisational devices. It usefully records what a theory leaves unexplained or inaccessible. But the void corpus risks three forms of overcounting:

1. **Granularity multiplication**: one general explanatory gap appears as many modality- or capacity-specific voids.
2. **Framework-generated voids**: some absences arise only because the tenets posit a hidden subject or interface.
3. **Absence-to-evidence slippage**: failure of a current account is read as positive support for the Map’s preferred ontology.

The site often warns against these moves. The problem is aggregate presentation. A catalogue containing a hundred voids creates a cumulative visual impression even when most share the same root premise.

### Needed change

The void index should show a dependency graph grouping voids by root deficit:

- phenomenal derivation;
- subject individuation;
- causal efficacy;
- semantic indexing;
- physical implementation;
- epistemic access.

Only premise-disjoint root deficits should be counted as separate evidential lines.

---

## 3.3 Positions: the right layer, but not yet authoritative

The Positions register is the most important structural improvement made by the project. It records live claims, grades, dependencies and retirement conditions. But three weaknesses remain:

1. **Downstream prose can contradict it without a build failure.**
2. **The vocabulary and fields are incompletely validated.**
3. **A position’s grade is not automatically inherited by an apex or topic article that cites it.**

The register itself records that no validator reliably enforces all calibration vocabulary and that stale dependent prose has repeatedly survived changes to its source position. 

Until the register controls publication, it is advisory rather than constitutional.

---

## 3.4 Apex articles: synthesis has outpaced warrant

Many apex articles are strong maps of the framework’s possibilities. But the apex layer is over-built relative to the maturity of its central mechanism.

There are extensive syntheses of:

- agency;
- attention;
- phenomenology doing work;
- post-decoherence selection;
- Born-preserving efficacy;
- interface specification;
- embodied interaction;
- AI consciousness;
- temporal and personal identity consequences.

Yet the underlying psychophysical law still lacks:

- a causal graph;
- a transition kernel;
- an indexing rule;
- a subject-pairing rule;
- a temporal arbitration rule;
- a worked quantum example;
- an empirical identification strategy.

The result is an **hourglass structure**: rich phenomenology at the top, rich quantum taxonomy at the bottom, and a very narrow unsupported bridge between them.

Apex production should now pause until the bridge is strengthened.

---

## 3.5 Arguments and replies to rivals: comparatively thin

The dedicated Arguments section remains much smaller than the surrounding catalogue, concentrating on materialism, functionalism, epiphenomenalism, Many Worlds, dualism and Occam. 

The canonical Replies to Rivals register currently gives detailed entries to only three rivals: illusionism, the active-inference “beautiful loop,” and Griffin’s nondualistic interactionism. 

This is too thin for a site with hundreds of articles. In particular, the following need canonical rival grades:

- Russellian monism;
- neutral monism;
- constitutive panpsychism;
- dual-aspect theory;
- non-reductive physicalism;
- higher-order theories;
- global workspace approaches;
- attention-schema theory;
- predictive-processing variants beyond the beautiful-loop account;
- objective-collapse theories without consciousness;
- Bohmian one-world theories;
- sophisticated Everettian branching and diverging-world accounts.

These should not all be refutation projects. The register’s existing pattern—state the strongest version, say exactly what the Map has and has not answered—is the correct one.

---

## 3.6 Workflow: auditing is productive but increasingly self-consuming

The 4 December system tune recorded 648 open tasks, with 614 at P3, a growth of 125 in nine days. It also noted that the newest-first selector makes the older P3 tail effectively unreachable. 

This matters philosophically. The site now has enough audit machinery to produce findings faster than it can canonise them. Repeated review without authoritative propagation generates:

- duplicate warnings;
- stale sibling sentences;
- review-layer knowledge that never reaches readers;
- increasing maintenance cost;
- reduced attention to the core model.

The next workflow improvement should reduce corpus entropy rather than create another review mode.

---

# 4. Tenet-coherence issues

## 4.1 Tenet 1: irreducibility is often made to carry subjecthood and causation

At the tenet level, the Map carefully says that irreducibility is neutral between substance, property and aspect dualism. It also acknowledges that the agency cluster adopts a substance-leaning position not entailed by Tenet 1. 

Downstream pages nevertheless often move too quickly through:
$$\text{distinctive phenomenology}
\rightarrow
\text{irreducibility}
\rightarrow
\text{persisting subject}
\rightarrow
\text{causal agent}.$$

None of these entailments is automatic.

A phenomenal property could be irreducible without belonging to a Cartesian-like persisting subject. A persisting subject could exist without libertarian agency. Causal mental properties need not operate through quantum selection. The site knows these distinctions individually but does not enforce them as bridge requirements.

### Required rule

Every article invoking Tenet 1 should identify which claim it actually uses:

- phenomenal realism;
- non-reduction;
- property dualism;
- substance-bearing subjecthood;
- numerical persistence;
- causal power.

“Dualism” is currently too coarse a dependency label.

---

## 4.2 Tenet 2 shifts between necessity and candidacy

The live Tenets page says:

> “If consciousness can influence the physical world, it must do so at the quantum level”

but shortly afterwards says:

> “Quantum indeterminacy provides a candidate location.”

URL: [tenets](/tenets/) 

These are different claims. Nothing in dualism or bidirectional interaction logically entails that the interface **must** be quantum. Quantum mechanics may provide the most promising known location under the Map’s constraints, but that is an abductive mechanism preference.

The stronger wording also conflicts with the continued treatment of delegatory dualism as a serious non-quantum causal structure. If delegation is a coherent alternative, “must” is not licensed.

### Better formulation

> The Map hypothesises that any physically undetectable downward influence is most plausibly located at quantum indeterminacies; no classical or delegatory alternative is presently endorsed, but quantum localisation is a mechanism commitment rather than a consequence of dualism alone.

### “Minimal” also lacks a metric

The tenet calls for the smallest deviation from standard quantum mechanics, but “smallest” could mean:

- least total-variation or KL divergence;
- no unconditioned Born deviation;
- least additional information;
- fewest modified events;
- no energy transfer;
- no-signalling;
- minimum number of new laws;
- minimum free-parameter count.

These order candidate mechanisms differently. Without a metric, minimality is a verbal constraint rather than a ranking rule.

---

## 4.3 Tenet 3’s report argument does not establish downward causation

The Tenets page says:

> “If we can speak, write, or otherwise report our conscious experiences,”

then information must enter the physical domain through non-physical influence.

URL: [tenets](/tenets/) (`#bidirectional-interaction`) 

The first clause supports a correlation between reports and experiences. It does not by itself identify the experience as the cause of the report. A physicalist or sophisticated epiphenomenalist can hold that a physical state jointly produces the experience and the report, with the report accurately tracking the experience because both are lawfully correlated.

The Map’s self-stultification argument puts serious pressure on bare accidental-correlation epiphenomenalism, but its own replies register now concedes that the phenomenal-concept response relocates rather than closes the dispute. Tenet 3 should therefore be presented as a chosen causal interpretation of reportability plus anti-epiphenomenalist arguments—not as something reportability itself requires. 

---

## 4.4 Tenet 4 is a framework boundary more often than a demonstrated conclusion

The recent changelog has corrected several attempts to use personal identity or phenomenology as decisive arguments against Many Worlds. That is progress. 

The remaining issue is that some live pages still imply:
$$\text{one experienced outcome}
\Rightarrow
\text{only one actual outcome}.$$

An Everettian denies that inference: every branch-relative observer experiences one outcome. Phenomenal singularity alone does not distinguish one-world actualisation from branch-relative definiteness.

Similarly, “this experience is mine” does not by itself distinguish a unique one-world pairing from branch-relative or same-world duplicate pairings.

Tenet 4 is defensible as a declared commitment. It should not be presented as following directly from unity, mine-ness, agency or experienced definiteness.

---

## 4.5 Tenet 5 must not exempt the model from ordinary complexity penalties

The current Tenet 5 treatment is substantially improved: the site increasingly applies the restriction on simplicity symmetrically rather than wielding ontological economy selectively against Many Worlds or physicalism.

But two uses of simplicity must remain distinct:

1. **Metaphysical parsimony**: fewer kinds of entities are not automatically more likely true.
2. **Predictive model complexity**: extra free parameters, flexible mappings and post hoc balancing laws reduce empirical informativeness and increase overfitting risk.

Tenet 5 can reject the first as a knockdown metaphysical principle. It cannot neutralise the second. If the eventual psychophysical law contains flexible subject-specific, context-specific or intention-specific mappings, Bayesian and model-selection penalties are not merely aesthetic prejudice; they measure how many outcomes the model could have accommodated.

The site’s recent model-selection research moves in this direction, but the distinction belongs in the canonical Tenet 5 text and in the mechanism-cost ledger.

---

# 5. Direct cross-cluster contradictions and grade mismatches

## 5.1 Critical: [P-Q2](/positions/quantum-interface/#p-q2) and [P-Q3](/positions/quantum-interface/#p-q3) disagree over what can be observed

[P-Q2](/positions/quantum-interface/#p-q2) says:

> “outcome frequencies stay Born-exact in every publicly conditionable context”

URL: [quantum-interface](/positions/quantum-interface/) (`#p-q2`) 

[P-Q3](/positions/quantum-interface/#p-q3) promises:

> “signatures conditioned on intentions, tasks, subjects or context”

URL: [quantum-interface](/positions/quantum-interface/) (`#p-q3`) 

Tasks, subject identity and experimental context are paradigmatic publicly conditionable variables. The two claims cannot both stand under their ordinary meanings.

They can be reconciled only if [P-Q3](/positions/quantum-interface/#p-q3) is narrowed to something like:

> Within a publicly fixed context whose outcome marginal is exactly Born-distributed, an independently measured latent conscious variable may exhibit residual dependence with outcome.

That repair has consequences:

- the conscious variable or proxy must be operationally specified;
- its timing relative to outcome must be fixed;
- conditioning on a report must not introduce post-treatment bias;
- the relevant physical state must be held fixed sufficiently well;
- no “task-conditioned Born deviation” may be promised.

This is the highest-priority substantive correction.

---

## 5.2 High: the cognitive-phenomenology topic contradicts its position register

The topic article says:

> “Philosophical zombies … could not reason”

because reasoning requires phenomenal cognitive character.

URL: [cognitive-phenomenology-and-the-irreducibility-of-thought](/topics/cognitive-phenomenology-and-the-irreducibility-of-thought/) 

The corresponding position says that first-person cognitive texture constrains rivals:

> “without establishing irreducibility or causal efficacy.”

URL: [thought-and-understanding](/positions/thought-and-understanding/) (`#p-tu1`) 

The topic article asserts a constitutive necessity that the position explicitly treats as an abductive and contested reading. It should say:

> On the constitutive reading adopted by the Map, a phenomenal duplicate without cognitive phenomenology would not instantiate reasoning in the same full sense.

That keeps the site’s position without reporting it as established.

---

## 5.3 High: the phenomenology apex claims a demonstration that [P-A4](/positions/agency-and-will/#p-a4) forbids

The apex article states:

> “Voluntary mental imagery provides a concrete demonstration of consciousness doing measurable work.”

URL: [phenomenology-of-consciousness-doing-work](/apex/phenomenology-of-consciousness-doing-work/) 

[P-A4](/positions/agency-and-will/#p-a4) says:

> “no agent can certify its own causal efficacy by introspection.”

URL: [agency-and-will](/positions/agency-and-will/) (`#p-a4`) 

Voluntary imagery demonstrates that reported intention, imagery phenomenology and later behaviour or neural activation covary. It does not demonstrate that the phenomenal state, rather than its physical correlate, performs irreducible causal work.

The apex title can remain, but “demonstration” should be replaced by:

> a case in which the causal interpretation is phenomenologically compelling and empirically compatible with the Map, while remaining causally underidentified.

---

## 5.4 High: one page correctly limits the 10-bit result while another turns it into a consciousness rate

The attention article says:

> “actual bandwidth of phenomenal attention remains unknown.”

URL: [attention-as-interface](/concepts/attention-as-interface/) 

The delegation article says:

> “consciousness appears to operate at roughly 10 bits per second”

and infers that selection must occur at policy level.

URL: [delegation-meets-quantum-selection](/topics/delegation-meets-quantum-selection/) 

Zheng and Meister’s paper estimates the **information throughput of human behaviour**, using the range and rate of discriminable actions across tasks. It is a Perspective synthesising measurements, not a direct measurement of a phenomenal channel or the full information processed by consciousness. [The Meister Laboratory+2](https://meisterlab.caltech.edu/documents/30100/Zheng_2024_The_unbearable_slowness_of_being-_Why_do_we_live_at_10_bitss.pdf)

The delegation article may infer a policy-level bottleneck as a hypothesis, but it should not present 10 bits/s as the measured operating rate of consciousness.

---

## 5.5 Medium–high: self-consciousness is both evidence and an unforced metaphysical reading

The description of the self article says the dualist interpretation is:

> “a metaphysical lean the evidence does not force.”

Its opening nevertheless says the Map treats the minimal self and self-consciousness as:

> “evidence that consciousness has features no physical description captures.”

URL: [self-and-self-consciousness](/concepts/self-and-self-consciousness/) 

These claims can coexist only if “evidence” is explicitly weak, abductive and framework-relative. As written, the opening presents the stronger grade while the description and later analysis present the weaker one.

The page should distinguish:

- the datum: experience has first-personal structure;
- the explanatory demand: a theory must account for that structure;
- the Map’s interpretation: the structure is irreducible;
- the evidential grade: the datum underdetermines that interpretation.

---

## 5.6 Medium–high: the quantum-Darwinism page turns underdetermination into evidence for dualism

The article says the failure of decoherence to supply a unique outcome is:

> “evidence that the gap may not be closable by physics alone.”

URL: [quantum-darwinism-and-consciousness](/topics/quantum-darwinism-and-consciousness/) 

The first half is defensible in a restricted form. Schlosshauer concludes that within the standard interpretation decoherence alone does not solve the definite-outcome problem. But this is interpretation-relative, and he also discusses decoherence’s roles across multiple interpretations. Wallace argues that decoherence supports an Everettian account of emergent macroscopic structure rather than requiring non-physical actualisation. [arXiv+3](https://arxiv.org/pdf/quant-ph/0312059)

The warranted conclusion is:

> Decoherence alone does not select one outcome under interpretations that require unique actual outcomes.

It does **not** follow that the remaining gap is evidence for a non-physical selector.

---

## 5.7 Medium: the attention cluster borrows a Stapp-specific premise for the preferred post-decoherence route

The attention material sometimes argues that the interface must be brain-local because the candidate mechanism requires rapid observation or attention-like intervention available only in neural systems. That reasoning fits a Stapp-style quantum-Zeno route.

But the quantum-interface register ranks **post-decoherence selection** as the preferred mechanism. That route was introduced precisely to avoid requiring long-lived neural coherence or repeated rapid observation. The factorisation article separately acknowledges that post-decoherence selection still owes an account of which system–environment split belongs to the paired subject. 

The attention article should label its locality argument:

> conditional on the Stapp/Zeno mechanism,

rather than using it as generic support for the preferred mechanism.

---

## 5.8 Medium: “must be quantum” conflicts with the mechanism pluralism elsewhere

As noted above, Tenet 2 says influence “must” be quantum while describing quantum indeterminacy as a “candidate location.” 

The mechanism corpus simultaneously retains:

- post-decoherence outcome selection;
- pre-decoherence collapse;
- Stapp-style basis or question choice;
- delegatory causation;
- possible phenomenal-powers accounts.

This is legitimate exploratory pluralism. It is inconsistent with presenting quantum outcome selection as a logical consequence of bidirectional dualism.

---

# 6. Primary-source spot checks

## 6.1 Zheng and Meister: partly accurate, but overextended downstream

**Primary-source finding:** Zheng and Meister estimate about 10 bits/s for the information throughput of human behaviour across tasks. Their method assesses possible distinguishable actions and outputs. The paper also speaks more speculatively about an “inner brain,” but it does not measure a non-physical conscious channel or establish that all phenomenal processing occurs at 10 bits/s. [The Meister Laboratory+1](https://meisterlab.caltech.edu/documents/30100/Zheng_2024_The_unbearable_slowness_of_being-_Why_do_we_live_at_10_bitss.pdf)

**Site verdict:**

- attention-as-interface is now mostly careful and correctly says phenomenal bandwidth remains unknown.
- delegation-meets-quantum-selection overstates the result by identifying it with consciousness’s operating rate and deriving the grain of psychophysical selection from it.
- “Measured conscious behavioural throughput” should preferably be “estimated task-relevant behavioural throughput.”

---

## 6.2 Decoherence: the narrow claim is sound; the dualist inference is not

**Primary-source finding:** Schlosshauer states that, within the standard interpretation and absent a collapse postulate, decoherence does not produce a unique definite outcome. He also treats the significance of decoherence as interpretation-dependent. Wallace develops the contrasting Everettian view that decoherence supports emergent macroscopic structure without collapse. [arXiv+2](https://arxiv.org/pdf/quant-ph/0312059)

**Site verdict:**

- “Decoherence alone does not solve the definite-outcome problem” is acceptable when scoped to the relevant interpretive framework.
- “Therefore physics may not be able to close the gap” is not evidentially licensed.
- “Therefore consciousness may select an outcome” is a coherent additional hypothesis, not an inference from decoherence.

This distinction should be applied uniformly across the quantum cluster.

---

## 6.3 Saad: accurate representation, but do not absorb it into outcome selection

**Primary-source finding:** Saad explicitly constructs delegatory dualism to meet five constraints and says experiences uphold causal responsibilities delegated by matching physical states. His proposal is designed to preserve observable physical closure while avoiding overdetermination. [PubMed Central (PMC)+1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12062107/)

**Site verdict:** The current concept treatment is broadly faithful. The important remaining discipline is to keep its causal logic distinct from the Map’s preferred difference-making mechanism. In Saad’s model, the experience can replace or inherit a physical state’s causal role without changing the observable trajectory; in the Map’s preferred quantum route, the conscious state is supposed to make a difference to which trajectory occurs. Those are rival solutions to exclusion, not complementary layers unless a new hybrid law is explicitly constructed.

---

# 7. Prioritised concrete improvements

## Priority 0: resolve live contradictions

### 1. Rewrite [P-Q2](/positions/quantum-interface/#p-q2) and [P-Q3](/positions/quantum-interface/#p-q3) together

Pages:

- [quantum-interface](/positions/quantum-interface/) (`#p-q2`)
- [quantum-interface](/positions/quantum-interface/) (`#p-q3`)
- [selection-only-channel](/concepts/selection-only-channel/)
- [agency-budget](/concepts/agency-budget/)
- [born-preserving-causal-efficacy](/apex/born-preserving-causal-efficacy/)

Choose one of two positions:

**A. Coarse preservation**

Born exactness applies only to a specified unconditioned or coarse marginal. Public conditional deviations may exist. Then:

- state which marginals are protected;
- admit conditional deviations are in-principle detectable;
- demonstrate no-signalling;
- explain balancing across contexts.

**B. Strong public-context preservation**

Every publicly conditionable context is Born-exact. Then:

- remove promises of signatures conditional on tasks, subjects or public context;
- restrict efficacy to dependence on an inaccessible conscious variable;
- classify third-person discrimination as none-by-construction or explain a proxy route;
- accept the resulting evolutionary and identification costs.

Do not retain both readings.

---

### 2. Reword Tenet 2 from necessity to mechanism commitment

Page: [tenets](/tenets/) (`#minimal-quantum-interaction`)

Replace “must do so at the quantum level” with a claim of abductive preference. Define the metric by which the interaction is “minimal.”

Add a small comparison table:

| Candidate | What changes | Born marginal | Energy | No-signalling | New laws |
| --- | --- | --- | --- | --- | --- |
| post-decoherence selection | actual outcome | claimed preserved | none | owed | actualisation + indexing |
| Stapp/Process 1 | measurement context | preserved per question | none | owed | basis/timing law |
| objective collapse | dynamics | potentially modified | model-dependent | model-dependent | collapse dynamics |
| delegatory causation | causal ownership | unchanged | none | unchanged | delegation laws |

---

### 3. Correct the cognitive-phenomenology article

Page:  
[cognitive-phenomenology-and-the-irreducibility-of-thought](/topics/cognitive-phenomenology-and-the-irreducibility-of-thought/)

Remove or condition:

> “Philosophical zombies … could not reason.”

Make [P-TU1](/positions/thought-and-understanding/#p-tu1) the authoritative grade: phenomenology constrains explanations; the constitutive reading is an abductive Map position, not an established result.

---

### 4. Regrade the phenomenology apex

Page:  
[phenomenology-of-consciousness-doing-work](/apex/phenomenology-of-consciousness-doing-work/)

Replace claims of “demonstration” with distinctions among:

- experienced agency;
- behavioural and neural consequences of intention-related processes;
- causal compatibility with interactionism;
- causal identification of phenomenal properties.

Cite [P-A4](/positions/agency-and-will/#p-a4) at the first strong causal claim, not only in later caveats.

---

### 5. Repair the bandwidth cluster

Pages:

- [delegation-meets-quantum-selection](/topics/delegation-meets-quantum-selection/)
- [attention-as-interface](/concepts/attention-as-interface/)
- the bandwidth-of-consciousness article.

Use:

> task-relevant behavioural output is estimated at roughly 10 bits/s

rather than:

> consciousness operates at 10 bits/s.

Treat policy-level selection as a proposed interpretation requiring a decomposition law, not as a consequence of the estimate.

---

### 6. Narrow the quantum-Darwinism conclusion

Page:  
[quantum-darwinism-and-consciousness](/topics/quantum-darwinism-and-consciousness/)

Replace “evidence that the gap may not be closable by physics alone” with:

> evidence that decoherence by itself, without an interpretive or dynamical supplement, does not determine a unique outcome under one-outcome readings.

Present consciousness selection, objective collapse, Bohmian variables and Everettian emergence as rival supplements or resolutions.

---

### 7. Align the self article’s opening with its later calibration

Page:  
[self-and-self-consciousness](/concepts/self-and-self-consciousness/)

Change “evidence that consciousness has features no physical description captures” to:

> a first-personal datum that the Map interprets as irreducible, while deflationary, representational and enactive accounts remain live.

Add a subsection:

> Why one-world actuality does not by itself solve subject pairing.

---

### 8. Scope the attention locality argument to Stapp

Page:  
[attention-as-interface](/concepts/attention-as-interface/)

Mark rapid-observation and quantum-Zeno reasoning as mechanism-specific. For the preferred post-decoherence route, replace it with the still-open questions of:

- system factorisation;
- subject pairing;
- candidate-menu formation;
- semantic indexing;
- brain-locality.

---

## Priority 1: build the missing theory rather than further synthesis

### 9. Construct the smallest worked causal model

Before another apex synthesis, specify a toy model containing:

- physical preparation $X$;
- conscious state or intention $C$;
- candidate outcomes $O$;
- report $R$;
- later action $A$;
- subject identifier or pairing variable $S$;
- temporal history $H$.

At minimum, provide:
$$P(O\mid C,X,S,H)$$

and a structural causal graph showing which interventions are meaningful.

The model should demonstrate, rather than merely state:

- nonzero causal dependence on $C$;
- exact claimed Born marginals;
- no-signalling;
- no energy injection;
- content-sensitive report;
- stability under reweighting of intentions;
- a testable or explicitly untestable empirical signature.

A binary two-intention/two-outcome model would be sufficient to expose most hidden assumptions.

---

### 10. Add a canonical “Bridge Ledger”

Create either a position domain or an apex control page recording:

| Bridge | Current status | Independent evidence | Main rival | What would shift it |
| --- | --- | --- | --- | --- |
| phenomenology → irreducibility | contested | philosophical | illusionism/physicalism | reductive or representational account |
| irreducibility → subject | not entailed | weak | property/aspect views | individuation law |
| subject → agency | contested | phenomenology + behaviour | event-causal accounts | causal identification |
| agency → quantum locus | hypothesis | none direct | delegation/classical routes | worked comparative mechanism |
| quantum locus → control law | open | none direct | chance | explicit model/test |

Every apex article should inherit the weakest indispensable bridge.

---

### 11. Add the diachronic arbitration problem

Create or fold a dedicated section into:

- the-psychophysical-control-law;
- interface-specification-programme;
- agency-budget.

Specify which temporally extended conscious state governs each selection and how policy-level intentions map to event-level alternatives.

---

### 12. Make the one-world pairing burden canonical

Add to Tenet 4 and the Many-Worlds argument:

> Rejecting multiple actual branches does not by itself explain why a particular subject is paired with a particular physical perspective.

This should be connected to:

- subject census;
- pairing problem;
- personal identity;
- split-brain;
- duplicate observers;
- indexicality.

---

### 13. Expand the Replies to Rivals register

Prioritise views that already recur across the corpus:

1. Russellian monism;
2. neutral monism;
3. non-reductive physicalism;
4. constitutive panpsychism;
5. objective-collapse theories;
6. Bohmian one-world theories;
7. sophisticated Everettian accounts;
8. global workspace and higher-order theories;
9. attention-schema theory;
10. predictive-processing families.

Use the existing good practice: state the strongest rival, identify what the Map’s reply earns, and record explicitly when the rival remains undefeated.

---

## Priority 2: make methodology enforceable

### 14. Give every load-bearing claim a canonical identifier

The current position identifiers are a start. Extend machine-readable claim records to include:

- claim_id;
- exact proposition;
- owner page;
- evidential grade;
- scope;
- dependencies;
- incompatible claims;
- source type;
- last substantive change;
- required dependent rechecks.

This would make contradiction checking semantic rather than phrase-based.

---

### 15. Add reverse-dependency publication gates

When [P-Q2](/positions/quantum-interface/#p-q2), [P-TU1](/positions/thought-and-understanding/#p-tu1) or [P-A4](/positions/agency-and-will/#p-a4) changes, publication should identify every page that depends on it and require one of:

- reviewed and unchanged;
- edited;
- explicitly exempted with a reason.

The recurring defect is not an absent link. It is a corrected source leaving stale dependants.

---

### 16. Turn review findings into tracked decisions

Every tenet-check or external-review finding should acquire a status:

- accepted;
- rejected;
- deferred;
- duplicate;
- superseded.

Accepted findings should point to the canonical claim they changed. Deferred findings should have a decision condition, not remain permanently discoverable only through the archive.

---

### 17. Stop newest-first starvation

The task picker should combine:

- priority;
- age;
- structural centrality;
- number of dependants;
- contradiction severity.

A P3 correction affecting thirty pages should outrank a new P3 refinement affecting one. The current newest-first policy allows the old tail to become functionally permanent. 

---

### 18. Replace hard section caps with merge pressure

Keep a target range, but permit new canonical material when accompanied by:

- retirement;
- merger;
- reclassification;
- conversion of an over-granular article into a section.

The ontology of the site should not depend on which namespace happened to reach 370 first.

---

### 19. Create a source-provenance ledger

For every direct quotation or load-bearing empirical claim, store:

- primary source;
- exact edition/version;
- page or section;
- exact quotation;
- article’s interpretation;
- what the source supports;
- what it does not support;
- verification date.

This would have prevented behavioural throughput from becoming a measured phenomenal bandwidth and the failure of decoherence-alone from becoming evidence for non-physical closure.

---

### 20. Institute a temporary synthesis freeze

Until the following are resolved, new apex and void pages should be exceptional:

1. [P-Q2](/positions/quantum-interface/#p-q2)/[P-Q3](/positions/quantum-interface/#p-q3) conditioning conflict;
2. toy psychophysical model;
3. subject-pairing rule or explicit acknowledgment of its absence;
4. temporal arbitration rule;
5. reverse-dependency validation;
6. canonical weakest-bridge ledger.

The site currently needs consolidation more than additional territory.

---

# Final assessment

*The Unfinishable Map* has become an unusually transparent and intellectually serious partisan project. It frequently states when a conclusion is framework-internal, when a rival survives, when a mechanism is speculative and when an argument shares premises with another. Its changelog and review architecture are genuine strengths.

Its central weakness is now sharper because of those strengths: **the site knows, in many places, exactly what it has not yet earned, but other places continue to write as though it had earned it**.

The most important live issues are:

1. the contradiction between public-context Born preservation and public conditional signatures;
2. the absence of a worked psychophysical law;
3. the lack of a temporal and semantic indexing rule;
4. the transfer of phenomenological evidence across unsupported metaphysical bridges;
5. the failure of position-register corrections to govern topic and apex prose;
6. the use of one-world actuality to conceal rather than discharge the pairing problem;
7. an information architecture that now rewards further catalogue growth over theory construction.

The next decisive advance will not come from another phenomenological example, void or apex synthesis. It will come from writing down the smallest model that states **who selects, on the basis of which temporally extended conscious state, among which physically defined alternatives, according to what law, while preserving exactly which probability distributions—and then deriving what an observer could in principle detect**.

## Verification Notes

Processed 2026-12-12 ~05:10–05:35Z. Every Map string the reviewer quotes was grepped in the current Obsidian source with `grep -c -F`; line numbers are those of the source files with frontmatter counted. External citations were checked at Crossref, arXiv and PMC. Before minting, the open queue was searched for each OLD string, and today's and yesterday's commits were checked for fixes the reviewer could not have seen.

**Extraction and fidelity.** The reply was walked to markdown in page JS (one `[data-turn-key]` turn, `[data-talvt-turn-state]` = complete, 25 KaTeX spans taken from their TeX annotations, 2 tables, citation pills dropped), hashed in-page with SHA-256 (`c03d66f6…0569`, 51,358 bytes, 6,655 words), and POSTed as base64 to a one-shot listener on 127.0.0.1. The file on disk had the same SHA-256, so nothing was retyped. The render is complete: it ends on the "Final assessment" paragraph. The backend conversation record shows `model_slug` `gpt-5-6-pro` on every node, with `finished_successfully` and `end_turn` true. Map URLs were then converted to bare-slug wikilinks; where the reviewer's URL label carried an anchor, it is kept in backticks after the link.

**Quote fidelity.** The reviewer quotes 16 Map passages. All 16 are verbatim at source (count 1 each, or 2 for "chosen starting points"). Two contain an ellipsis, and both ellipses are honest: "Philosophical zombies … could not reason" omits only the gloss "— beings physically identical to us but lacking experience —", and "framework-internal coherence faster than … positions" omits "it was producing". No fabricated or stale quotation was found. "model maturity: programme" renders the register field "model maturity programme". This leg read the live site, as earlier ChatGPT full-site legs did.

**Verdict ledger** (for /combine-outer-reviews):

| # | Reviewer claim | Verdict | Evidence and disposition |
|---|---|---|---|
| 1 | §1.1: the tenets are "chosen starting points"; the register's validation machinery is incomplete | **VERIFIED** | `tenets.md` (count 2); [positions/positions.md](/positions/) L51 ("no validator anywhere in the pipeline checks a band value") and [P-M5](/positions/methodology-and-calibration/#p-m5). Praise; no task. |
| 2 | §1.2: the replies register holds illusionism as live, the beautiful loop as strongest physicalist rival, Griffin as closest non-dualist rival | **VERIFIED** | [P-RR1](/positions/replies-to-rivals/#p-rr1)–[P-RR3](/positions/replies-to-rivals/#p-rr3) headings. |
| 3 | §1.3: the Arguments index discounts shared premises | **VERIFIED** | [arguments/arguments.md](/arguments/) L41 ("one line with the gap, not a second") and L106 ("a cumulative case, but a discounted one"). |
| 4 | §1.4/§6.3: Saad's delegatory dualism is represented accurately; keep it distinct from outcome selection | **PARTIAL (metadata verified)** | PMC12062107 resolves to DOI 10.1007/s11098-025-02290-3, "A dualist theory of experience", *Philos Stud* 2025 (PMC idconv and Europe PMC search). The "five constraints" wording was not re-read: Europe PMC full text returned 503. The distinctness point is already worked in the open P3 on `concepts/observational-closure` (~L8653, Saad n. 15). No task. |
| 5 | Verdict: [P-Q1](/positions/quantum-interface/#p-q1) is grade D, low edge of moderate, model maturity programme, no toy model | **VERIFIED** | `positions/quantum-interface` L54 and [P-Q10](/positions/quantum-interface/#p-q10). |
| 6 | §2.1: confidence in the completed theory is capped by its weakest indispensable bridge; no canonical rule says so | **VERIFIED** (absence) | 0 Map-voice hits for "weakest bridge/link/premise" or "least-supported" across apex, positions and tenets. [P-M2](/positions/methodology-and-calibration/#p-m2) discounts convergence and `tenets.md` L151–L155 tabulate sub-readings, but neither caps a conjunction. This is item (9) of the open P2 NEEDS-HUMAN methodology ratification (2026-10-15): **addendum**. |
| 7 | §2.2: no diachronic arbitration law (which temporally extended state of one subject governs an event) | **VERIFIED** (absence) | `topics/the-psychophysical-control-law` §What a Control Law Must Specify lists input, output and mapping only; 0 multi-agent hits. **New P2.** |
| 8 | §2.3: "publicly conditionable context" has no defined domain | **VERIFIED** | [P-Q2](/positions/quantum-interface/#p-q2) L69 is the only place the quantifier appears, and no list of contexts exists. **Addendum** to the P1 HUMAN DECISION on [P-Q2](/positions/quantum-interface/#p-q2). |
| 9 | §2.4/§4.4: rejecting Many Worlds does not by itself solve subject pairing | **PARTIAL** | `positions/subject-census` L47 already lists fission, fusion and copies in one world as open boundary conditions. `concepts/pairing-problem` has 0 Tenet 4 hits (positive control "kim" = 14). **New P2** on the pairing page; the self article's L194 is folded into its P2. The claim that "some live pages" infer one actual outcome from one experienced outcome names no page or quote: UNVERIFIED, no task. |
| 10 | §2.5: the 12-11 tenet check found the self-article discrepancy, and an October check found the Born-conditioning conflict, yet both are live | **VERIFIED** | [reviews/tenet-check-2026-12-11.md](/reviews/tenet-check-2026-12-11/) W8 is "Left off the list", with no task. The pessimistic 2026-10-14 review led to a P1 HUMAN DECISION, blocked since 10-14. |
| 11 | §2.6/§3.6: caps 370/370/124; 648 open tasks, 614 at P3, +125 in nine days; newest-first starves the P3 tail | **VERIFIED** | `count_section_files` at 05:1xZ: topics 370, concepts 370, voids 124 (caps 370/370/125). [reviews/system-tune-2026-12-04.md](/reviews/system-tune-2026-12-04/) L39–L76. Operator items; noted in the methodology addendum. No task. |
| 12 | §3.1: premise cloning across topics and concepts | **PARTIAL** | [P-M2](/positions/methodology-and-calibration/#p-m2) already treats convergence as a single observation; no per-article contribution label exists. Methodology addendum. |
| 13 | §3.2: the voids catalogue overcounts evidence | **FALSE ALARM** (substance) | [P-V1](/positions/voids-as-evidence/#p-v1) ("Void convergence is framework-internal coherence, not independent confirmation") and [P-V3](/positions/voids-as-evidence/#p-v3) ("Cumulative weight is suspended") already say this. A root-deficit index is a presentation idea. No task. |
| 14 | §3.3: the positions register does not control downstream prose | **VERIFIED** | [positions/positions.md](/positions/) L51 and [P-M5](/positions/methodology-and-calibration/#p-m5) ("Disclosure is not self-correction"). Methodology addendum (reverse-dependency gates). |
| 15 | §3.4/§20: the apex layer is over-built; freeze synthesis | Opinion | Operator judgement; no task. |
| 16 | §3.5: the replies register is thin | **VERIFIED** | Exactly [P-RR1](/positions/replies-to-rivals/#p-rr1)–[P-RR3](/positions/replies-to-rivals/#p-rr3). **New P2** positions-evolve (Russellian monism first, transcribed from its hubs). |
| 17 | §4.1: "Dualism" is too coarse a dependency label | **PARTIAL** | `tenets.md` L57 and L151–L155 already separate bare dualism, interactionist dualism and substance-leaning agency; nothing enforces the label per article. Methodology addendum. |
| 18 | §4.2/§5.8: Tenet 2's "must do so at the quantum level" (L65) against "Quantum indeterminacy provides a candidate location" (L67); "minimal" has no metric | **VERIFIED** | Both count 1. Already recorded as adjacent point (i) of the P1 NEEDS-HUMAN (doctrine) 2026-12-04 and as the 2026-10-20 dimension split. **Addendum.** |
| 19 | §4.3: Tenet 3's report argument does not establish downward causation | **PARTIAL** | L93 ("not as a directly introspectible datum") and L101 ("reliable in virtue of the parallel rather than the cause") already concede it. The L91 Definition ("must flow into the physical domain") stays unconditional; the 2026-11-20 deep review flagged that for the operator and it was never queued. **Addendum** to the Tenet 3 NEEDS-HUMAN (foundations). Epiphenomenalism is not conceded. |
| 20 | §4.5: Tenet 5 cannot neutralise predictive model-complexity penalties | **FALSE ALARM** (already handled) | `arguments/epistemological-limits-of-occams-razor` L62–L66 give Sober's AIC parameter-count verdict and concede that Tenet 5 "cannot settle this live dispute" and that "The Map owes a probability model for its psychophysical laws". Only `tenets.md` (critical length, human-authored) lacks the distinction. No task. |
| 21 | §5.1: [P-Q2](/positions/quantum-interface/#p-q2) "Born-exact in every publicly conditionable context" against [P-Q3](/positions/quantum-interface/#p-q3) "signatures conditioned on intentions, tasks, subjects or context" | **VERIFIED** | Both count 1 (L69, L79). [P-Q3](/positions/quantum-interface/#p-q3)'s own 08-24 note and `tenets.md` L75 hold the unconditioned reading. Already the P1 HUMAN DECISION (blocked since 10-14; raised by this service on 10-20, 10-28, 11-05 and 11-24). **Addendum.** |
| 22 | §5.2: cognitive-phenomenology "could not reason" against [P-TU1](/positions/thought-and-understanding/#p-tu1) | **VERIFIED** | Both count 1. Already locus (c) of the open P3 from the 2026-12-11 optimistic review. **Addendum; upgraded P3 to P2.** The reviewer's fix says "phenomenal duplicate" where "physical duplicate" is meant. |
| 23 | §5.3: the apex calls voluntary imagery "a concrete demonstration of consciousness doing measurable work", against [P-A4](/positions/agency-and-will/#p-a4) | **VERIFIED** | Both count 1. The apex's own L119 grants that identity theory predicts the same effects. The open P3 owns L117's Driskell and piano claims, not this sentence. **Addendum adds locus (4); upgraded P3 to P2.** |
| 24 | §5.4/§6.1: attention-as-interface "actual bandwidth of phenomenal attention remains unknown" against delegation "consciousness appears to operate at roughly 10 bits per second" | **VERIFIED** | Both count 1 (attention L99; delegation L82, L84). Already the open P3 from the 2026-11-05 deep review. **Addendum; upgraded P3 to P2.** The driver found the same overreach in a sharper form at `topics/bandwidth-of-consciousness` L231 ("Both directions are causally real"), against that page's own L175: **new P2**. |
| 25 | §5.5: the self article's lede calls the self "evidence", while its description says "a metaphysical lean the evidence does not force" | **VERIFIED** | Both count 1 (L68, L3). Tenet check 12-11 W8, never queued. **New P2.** |
| 26 | §5.6/§6.2: quantum Darwinism's open outcome problem is read as "evidence that the gap may not be closable by physics alone" | **VERIFIED** | Count 1 (L104). Already locus (3) of the open P3 from the 2026-11-14 optimistic review. **Addendum; upgraded P3 to P2.** |
| 27 | §5.7: the attention cluster borrows a Stapp-only premise for locality | **PARTIAL** (fixed on the named page) | `concepts/attention-as-interface` L131 was re-scoped at 00:39Z today (commit 89f72aad23): "Stapp's Zeno candidate requires rapid observation". Its cited sibling `concepts/brain-interface-boundary` L78–L88 and L178 still derive locality partly from Zeno-only constraints 1 and 4. **New P2.** |
| 28 | §6.1: Zheng and Meister measure behavioural throughput, not a phenomenal channel | **VERIFIED** | Crossref 10.1016/j.neuron.2024.11.008: "The unbearable slowness of being: Why do we live at 10 bits/s?", *Neuron* 113(2), 192–204, Zheng & Meister. The Map's own 11-05 task notes reached the same reading. |
| 29 | §6.2: Schlosshauer treats decoherence's significance per interpretation | **VERIFIED** (abstract) | arXiv quant-ph/0312059 abstract: "their application and consequences in the context of the main interpretive approaches". The body passage on definite outcomes was not re-fetched. Wallace is cited without a specific work and was not checked. |

**Counts.** Of the 29 rows: VERIFIED 20, PARTIAL 6 (rows 4, 9, 12, 17, 19, 27), FALSE ALARM 2 (rows 13, 20), opinion 1 (row 15). Seven VERIFIED findings were already in the queue (rows 6, 18, 21, 22, 23, 24, 26) and are handled as addenda rather than new tasks.

## Uncovered Subjects

For /harvest-research-subjects (not minted here):

1. **Temporal grain of conscious selection.** How temporally extended, hierarchical intentions (distal plans, proximal intentions, motor acts) map onto event-level selection, and what interval of conscious state a selection law should condition on (§2.2). Partial overlap: `topics/precommitment-and-the-diachronic-agent` and `topics/diachronic-agency-and-personal-narrative` treat intention hierarchy as agency theory, not as an input to the control law. The new P2 on the control-law page states the debt only.
2. **Divergence measures for "minimal" interaction.** Total variation, KL divergence and information-theoretic measures as candidate metrics for Tenet 2's "smallest deviation", and how each ranks the candidate mechanisms (§4.2). `concepts/agency-budget` uses KL locally; no page compares metrics.
3. **Post-treatment bias in intention-conditioned tests.** Conditioning on reports produced after the outcome, collider bias, and the timing of intention proxies in mind-matter test design (§2.3, §5.1). Only the two Sorkin pages mention collider or post-selection bias.

## Tasks Generated

Six new P2 tasks, minted in `obsidian/workflow/todo.md` above `## Completed Tasks` (file lines 9500, 9511, 9522, 9533, 9544 and 9555 at mint; `parse_tasks` reads each as pending, with File and Review file):

1. **P2 refine-draft** `concepts/self-and-self-consciousness` L68, L118, L190, L194: grade the lede and the tenet lines as the Map's reading. Headroom 4.
2. **P2 refine-draft** `topics/bandwidth-of-consciousness` L231 and L67: the 10 bits/s figure is behavioural throughput, and the tenet, not the figure, supplies the causal reading. The page is over its hard gate, so the edit must be NET ≤ 0.
3. **P2 refine-draft** `concepts/brain-interface-boundary` L78, L88, L178: scope constraints 1 and 4 to the Zeno route, and name what post-decoherence selection needs for locality.
4. **P2 refine-draft** `concepts/pairing-problem`: a Tenet 4 paragraph saying that one-world actuality leaves the pairing law owed.
5. **P2 refine-draft** `topics/the-psychophysical-control-law`: add the temporal grain and arbitration element.
6. **P2 positions-evolve** `positions/replies-to-rivals`: a Russellian monism entry transcribed from its hubs, or a stop-and-report if the hubs state no grade.

Addenda to existing tasks (no duplicates minted):

- P1 HUMAN DECISION on [P-Q2](/positions/quantum-interface/#p-q2)'s quantifier: the domain of "publicly conditionable", post-treatment bias, and the toy model's dependence on the decision.
- P1 NEEDS-HUMAN (doctrine) 2026-12-04 on Tenet 2: "must" against "candidate location", and the minimality metric.
- NEEDS-HUMAN (foundations) 2026-08-17 on Tenet 3: the L91 Definition against L93 and L101.
- P2 NEEDS-HUMAN (methodology ratification) 2026-10-15: the weakest-bridge ceiling, reverse-dependency gates, a source-provenance ledger, a status for every finding, and contribution labels.
- Four open P3s **upgraded to P2** with addenda: `topics/cognitive-phenomenology-and-the-irreducibility-of-thought` (L109), the mental-imagery siblings task (adds apex L117 "concrete demonstration" as locus 4), `topics/delegation-meets-quantum-selection` (L82/L84), and `topics/quantum-darwinism-and-consciousness` (L104).