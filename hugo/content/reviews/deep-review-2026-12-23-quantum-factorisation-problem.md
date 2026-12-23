---
ai_contribution: 100
ai_generated_date: 2026-12-23
ai_modified: 2026-12-23 22:02:56+00:00
ai_system: claude-fable-5-2
author: null
concepts: []
created: 2026-12-23
date: &id001 2026-12-23
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-23 22:02:56+00:00
modified: *id001
related_articles: []
title: Deep Review - The Quantum Factorisation Problem
topics: []
---

**Date**: 2026-12-23
**Article**: [The Quantum Factorisation Problem](/concepts/quantum-factorisation-problem/)
**Previous review**: [2026-09-30](/reviews/deep-review-2026-09-30-quantum-factorisation-problem/) (read first, with its stability notes; none is disturbed below)

**Length**: 3,570 → 3,444 body words by `analyze_length` (concepts soft 2,500 / hard 3,500, gate `>=`). The page was over its hard threshold and finishes 56 words under it.

**Lens**: source fidelity first (every quotation and technical attribution grepped in the primary text with line breaks flattened), calibration second.

## Pessimistic Analysis Summary

### Critical Issues Found

- **Technical attribution contradicted by the source (Kremnizer & Ranchin 2015).** The page said their collapse model "has the same inherited status" as quantum IIT's fixed qudit network. arXiv:1405.0879 defines quantum integrated information as an infimum "over decompositions of the Hilbert space into subsystem Hilbert spaces" (by an isomorphism), which is the opposite of taking a factorisation as given; the worked GHZ and W examples do split given qubits. **Fixed**: the sentence now reports the definition verbatim and the examples. The published *Foundations of Physics* text was not obtained; the reference marks the quotation as from arXiv.
- **Gap attributed to a paper that does not press it (Barrett & Mediano 2019).** The page called the units-as-given gap "the gap Barrett and Mediano (2019) press". Their three problems (arXiv:1902.04321 §3.1–3.3) are: no canonical metric, the requirement of a discrete set of states, the requirement of Markovian dynamics. None is the unit decomposition. The 2026-09-30 review ratified the misreading in its reasoning-mode ledger. **Fixed**: the three grounds are named and described as neighbouring.
- **"Tried to close by formulating" (Barrett 2014).** arXiv:1407.4706 hypothesises that consciousness "arises from information intrinsic to fundamental fields" and says "what is needed is a measure of intrinsic information applicable to the configuration of a continuous field". He proposes; he does not formulate. **Fixed**.
- **Term attributed to the populariser (Tegmark's "cruelest cut").** Tegmark's text reads "what Tononi calls 'the cruelest cut'" (twice), defines the cut as the one minimising mutual information, and calls the Hamiltonian version "analogous". The word "recurse" and its cognates are absent from arXiv:1401.1219. **Fixed**: the criterion is described as a Hamiltonian analogue of what he says Tononi calls the cruelest cut; the recursion at L66 is marked as this page's extension.
- **Dropped condition on the quarter-bit bound.** Tegmark's Φ is "the I-value minimized over all possible factorizations", which is why the bound is so low. The page said the bound "tells directly against" state-based entanglement binding without that condition. **Fixed**: condition quoted; the bound is stated as no no-go relative to a fixed factorisation.
- **Quotation with broken framing (Chalmers & McQueen).** "which systems can collapse quantum wave functions" is verbatim, in their experimental-tests section ("it is possible to test which systems can collapse…"); the page presented it as something the model "must say". **Fixed**: quotation removed (the claim does not need it).
- **Source's own remark missed (Zanardi, Tomka & Campos Venuti 2018).** The page said that Zanardi building quantum IIT on a fixed network "is this page's observation, not his". Remark 10 of arXiv:1806.01421 reads: "At the quantum level one might define the minimization (16) over all possible virtual bi-partitions of HΛ [15, 16] … Of course at the computational level this would be a tremendous challenge", citing his own 2001 and 2004 papers. **Fixed**: the remark is quoted.
- **Word put in the source's mouth (Soulas et al.).** "counterexample" does not occur in arXiv:2512.07468v2; it is Stoica's description of their construction. Their own wording is that Stoica's theorem is "correct only in some weaker version". **Fixed** with the verbatim phrase.
- **Label the source does not use (Stoica 2025; Ismael & Schaffer 2020).** "Russellian" does not occur in arXiv:2503.12959; "priority monism" occurs in Ismael & Schaffer only in a reference title, and the cosmos-as-fundamental step is introduced by "a natural line of thought". **Fixed**: both marked.
- **Stale Map-internal claims.** The page said the apex statement "mentions neither factorisation nor tensor-product structure" and that the mechanism's statement "nowhere books" the split. `apex/post-decoherence-selection-programme` L143 now asks "relative to which system/environment factorisation" (count 1), and `concepts/post-decoherence-selection` L51 has said einselection is split-relative since 2026-11-04. **Fixed** in the lead and in §The Map's Exposure.
- **Calibration verb.** Cotler, Penington & Ranard: "We argue that in fact, the energy spectrum alone almost always encodes…". "showed" → "argued".
- **Tenet 5 used one way.** The paragraph listed the Stoica and Cotler readings and omitted the Soulas reading under which the point lapses, and did not state the symmetry (`tenets.md` L145). **Fixed**: both added.

### Medium Issues Found

- **Gambini & Pullin**: the quotation is from the sequel's abstract, which the text did not say (only the reference did). Now said inline, the sequel has its own reference entry, and "whether the full texts do is unchecked" is replaced by a result: the sequel takes a subject's state to be one that "cannot be put as a tensor product"; neither arXiv text contains "factoriz-", "partition", "nested", "hierarch-" or "overlap" (keyword search, not a reading).
- **Stapp's *Zygon* page range** resolved at the publisher (zygonjournal.org article 13454; OpenAlex agrees): 599–616. The 2026-09-30 "unresolved" note is removed.

### Citation ledger (§2.4) — access level and classification

| Source | Access | Item | Classification |
|---|---|---|---|
| Zanardi 2001, quant-ph/0103030 | full text grepped | "selects a preferred tensor product structure i.e., a partition into subsystems"; "is accordingly relativized" | verbatim |
| Zanardi, Lidar & Lloyd 2004, quant-ph/0308043 | full text grepped | "the partition … is dictated by the set of operationally accessible interactions and measurements"; "and the associated notion … relative and observable-induced" | verbatim; source opens "It is argued that" (page's "put the point" is acceptable) |
| Tegmark 2015, arXiv:1401.1219 | full text grepped | eight spans (observer, other way around, factorization question, fails catastrophically, grinds to a halt, quarter of a bit, additional principle, "quantum factorization problem") | verbatim |
| same | same | "cruelest cut" as his criterion; "then recurse" | framing broken (Tononi's term; recursion absent) — repaired |
| same | same | quarter-bit bound "tells directly against" | dropped condition — repaired |
| Cotler et al. 2019, arXiv:1702.06142 | full text grepped | generic uniqueness, conditional on a local description | faithful paraphrase; verb softened |
| Carroll & Singh 2021, arXiv:2005.12938 | full text grepped (body not read) | "can be defined by looking for subsystems that exhibit quasi-classical behavior"; algorithm | verbatim; paraphrase faithful to abstract |
| Kabernik, Pollack & Singh 2020, arXiv:1909.12851 | full text grepped | generalised bipartitions / irreducible representations | faithful paraphrase |
| Loizeau & Sels 2024, arXiv:2409.01391 | full text grepped | "The minimal ingredients … preferred tensor product structure" | verbatim (elision marked) |
| Zanardi et al. 2024, arXiv:2212.14340 | full text grepped | "dynamical criterion of minimal scrambling" | faithful (title-level claim) |
| Stoica 2022, arXiv:2102.08620 | full text grepped | two spans | verbatim |
| Soulas et al. 2025, arXiv:2512.07468v2 | full text grepped | "been widely misinterpreted"; "a Hamiltonian and a state are enough structure…" | verbatim; "counterexample" not theirs — repaired |
| Stoica 2026, arXiv:2603.07674 | full text grepped | "can't be both invariant … so it can't be a counterexample"; trilemma; "doesn't claim that no unique preferred structure is possible" | verbatim / faithful paraphrase |
| Albantakis et al. 2023, arXiv:2212.14787 | full text grepped | two exclusion spans | verbatim |
| Barrett 2014, arXiv:1407.4706 | full text grepped | "tried to close by formulating" | overstated — repaired |
| Barrett & Mediano 2019, arXiv:1902.04321 | full text grepped | unit gap | not in source — repaired |
| Zanardi, Tomka & Campos Venuti 2018, arXiv:1806.01421 | full text grepped | networks of quantum systems; remark 10 | faithful; new quotations verbatim |
| Chalmers & McQueen 2022, arXiv:2105.02314 | full text grepped | "networks of finite-dimensional non-relativistic qudits" | verbatim |
| same | same | "which systems can collapse quantum wave functions" | verbatim, framing broken — removed |
| Kremnizer & Ranchin 2015, arXiv:1405.0879 | full text grepped; published version not obtained | "same inherited status" | contradicted — repaired |
| Gambini & Pullin 2025, arXiv:2409.01368; sequel arXiv:2505.11530 | both full texts grepped | "In entangled systems, …"; "cannot be put as a tensor product" | verbatim, both in the sequel; attribution now inline |
| Ismael & Schaffer 2020, author PDF | full text grepped | cosmos as most fundamental | faithful with the source's hedge restored; "priority monism" label removed |
| Georgiev 2021, arXiv:2105.01410 | full text grepped | split into individual minds | faithful paraphrase |
| Stoica 2025, arXiv:2503.12959 | full text grepped | two spans | verbatim; "Russellian" label marked as the Map's |
| Stapp 2006, Zygon PDF | full text grepped | brain as the system; no factorisation criterion ("factoriz", "tensor", "subsystem": 0 hits) | supported; pages 599–616 |
| Carroll & Singh 2019, arXiv:1801.08132 | full text grepped | definition of Hilbert-space fundamentalism | faithful |

Metadata: Crossref re-run for Stapp, Gambini & Pullin, Loizeau & Sels, Chalmers & McQueen, Carroll & Singh 2019; arXiv API for the two preprints (no journal reference on either as of today, so "Both papers are unrefereed" stands as far as arXiv shows). `find_superlative_claims`: none. Orphans, both directions on (surname, year): none; the sequel (Gambini & Pullin 2025b) was quoted without its own entry and now has one (26 entries).

Stance leg: Tegmark physicalist (stated); Stoica intrinsic-natures, not dualist (stated); Gambini & Pullin panprotopsychist (stated); Ismael & Schaffer monist, with the phenomenal extension marked as the Map's; Carroll & Singh Everettian (stated at Tenet 5); IIT authors and Chalmers & McQueen are not presented as endorsing the Map.

### Counterarguments Considered

- *Many-Worlds Defender*: the parity paragraph claims no formal refutation of Everett; Stoica 2022's own scope is theories that derive structure from Hamiltonian and state alone, and the page's Level 1 is stated as shared by everyone. Bedrock beyond that (stability note unchanged).
- *Quantum Skeptic*: the quarter-bit bound is now stated with its condition, which weakens the page's use of it; that is the correct direction.
- *Empiricist*: absence claims are scoped to dated searches; the new one (Gambini & Pullin) is labelled a keyword search.
- *Eliminative Materialist, Hard-Nosed Physicalist, Buddhist*: no new issue; settled items not re-raised.

### Reasoning-mode classification (editor-internal)

- IIT exclusion: Mode One, now resting on IIT's own pre-given units and Zanardi et al.'s own remark; the Barrett & Mediano support is downgraded to neighbouring.
- Tegmark: Mode One (his own reported failures), unchanged.
- Gambini & Pullin: Mode Two, now on the sequel's text.
- The Everettian: Mixed, unchanged.
No editor vocabulary in the article body.

## Optimistic Analysis Summary

### Strengths Preserved

- The three-level decomposition and the neutral core.
- "A constraint on the Map's own programme, not evidence for it" and the closing refusal to bank evidential support (Hardline Empiricist).
- The Level 1 / Level 2 split in §The Map's Exposure (Property Dualist).
- The three reasons for declining the consciousness-first route (Mysterian).
- Stoica held as an ally on the premise only (Quantum Mind Theorist); the Process Philosopher's pull toward reading him as support is again resolved for the Empiricist.

### Enhancements Made

- Zanardi et al.'s own acknowledgement of the gap and Kremnizer & Ranchin's quantification over decompositions give the IIT paragraph two primary-text anchors it lacked.
- Tenet 5 now states the reading under which its point lapses, and the symmetry.

### Cross-links Added

None (one in-page anchor link to `#level-1`).

## Cuts (page was over the hard threshold)

1. Lead: "The exposure reaches past the Map's speculative binding pages." (restated at §The Map's Exposure); signpost sentence shortened.
2. §Three Levels: the inline list of the three demands before the numbered list that states them.
3. §Level 1: Tegmark's "almost no attention in the literature" quotation (2015 colour, not needed).
4. §Level 1: "the point that matters for this page holds" (signposting).
5. §Levels 2 and 3: the Chalmers–McQueen "which systems" quotation (framing defect) and the parenthetical it supported.
6. §The Map's Exposure: "at two levels kept apart here"; the repeated Stoica quotation; "This is the page's finding."; the second statement of the cruelest-cut recursion.
7. §Tenet 4 parity: the second mention of the many-worlds concession (kept at §The preferred mechanism).
8. §Inversion: the closing summary paragraph ("Both readings of the problem are live…").
9. §Relation: the last sentence's two trailing clauses.
10. Further Reading: all eight glosses (links kept).
11. References: Stapp's unresolved-pages note; the Chalmers & McQueen search note shortened.
No hedge, counter-consideration, citation or rival statement was cut; the Carroll–Singh parenthetical and "Not a refutation" are intact.

## Remaining Items

- The research note `research/quantum-factorisation-problem-2026-09-25` carries the source defects repaired here (L58, L108, L110, L115, L119, L199, L230, L265); reported to the driver, not edited.
- Published versions not obtained: Kremnizer & Ranchin (*Found. Phys.*), Gambini & Pullin (*JCS*), Barrett & Mediano (*JCS*), Chalmers & McQueen (OUP), Tegmark (*CSF*). All checks are against arXiv versions.
- Carroll & Singh 2021: the body was grepped, not read; "might isolate such a whole" remains a lead.

## Stability Notes

- All six stability notes of 2026-09-30 stand.
- The Kremnizer & Ranchin infimum over decompositions is a definition, not a boundary rule; do not upgrade it into a Level 2 answer without reading the published paper.
- The page's claim about the apex is now that it asks the factorisation question and leaves it open. Re-grep the apex before re-flagging.
- Tenet 5's paragraph is conditional on the Stoica–Soulas dispute and now says the point lapses if Soulas et al. are right; that is by design.