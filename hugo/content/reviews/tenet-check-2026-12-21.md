---
ai_contribution: 100
ai_generated_date: 2026-12-21
ai_modified: 2026-12-21 22:17:37+00:00
ai_system: claude-fable-5-2
author: Andy Southgate
concepts: []
created: 2026-12-21
date: &id001 2026-12-21
description: Tenet check of the 69 live pages edited since 2026-12-18. No Errors.
  8 Warnings, seven of them a Tenet 5 paragraph left one-way beside a re-grade made
  in the window.
draft: false
human_modified: null
last_curated: null
last_deep_review: null
lastmod: 2026-12-21 22:17:37+00:00
modified: *id001
related_articles: []
title: Tenet Alignment Check - 2026-12-21
topics: []
---

# Tenet Alignment Check

**Date**: 2026-12-21
**Files checked**: 69 live pages (topics 23, concepts 20, positions 1, voids 14, apex 11) named by `git log --since='2026-12-18T19:20:59+00:00'` (the `last_runs` timestamp of the previous check), plus 12 archive pages changed in the same window. Base commit `bbd54594c3`; HEAD `cbe1fd7633`.
**Errors**: 0
**Warnings**: 8 new (plus 7 carried and already queued, and 5 carried and not queued; neither group is re-counted)
**Notes**: 10

## Summary

No page in the window contradicts a tenet. None endorses many-worlds, concedes epiphenomenalism in the Map's voice, or calls a tenet refuted. The window's edits run almost entirely in the right direction: most of the 69 diffs are calibration downgrades ("predicts" to "is consistent with", "supports" to "fits without evidencing", "there is nothing to select" to "the Map's mechanism has nothing to select").

**The one recurring failure is a Tenet 5 paragraph left one-way on a page whose other paragraphs were re-graded.** Seven of the eight Warnings are an "Occam's Razor Has Limits" paragraph that uses the tenet only against the rival ("purchases simplicity by ignoring the phenomenology", "trades parsimony for explanatory vacancy") while the same page, or a sibling edited in the window, now grants that the rival explains the datum. `tenets.md` L145 makes the discipline symmetric: "parsimony cannot decide for or against a framework". The model wording to copy is already live on 39 of the 69 pages, for example `apex/the-predictive-processing-rival` L142 ("Tenet 5 cuts both ways"), `concepts/attentional-economics` L198 ("simplicity cannot settle it in either direction") and `voids/capability-division-problem` L118.

The eighth Warning is an over-reach on Tenet 1: `topics/many-minds-interpretation` L84 counts Albert and Loewer's dualism as "a point in the Map's favour", while the page's own L58, L62 and L74 book that dualism as a price the interpretation pays and that Lockwood rebuilt the view to avoid.

**Calibration sweeps (all 69 pages):**
- **Tenet 5 read as binding the Map only, or the rivals only, as a stated rule.** 0 hits for "binds only the Map", "only the Map's reasoning/arguments", "constrains only". The one-way paragraphs above apply the tenet one-sidedly without stating a one-sided rule.
- **Exclusion principle.** Every window page that names Kim or exclusion answers by denying physical sufficiency at quantum indeterminacies (`objections-to-interactionism` L157, `consciousness-and-causal-powers` L202, `free-will` L139, `phenomenology-mechanism-bridge` L132, `consciousness-and-agency` L125). None says the Map rejects the exclusion principle. `russellian-monism` L93 says `causal-closure` "itself rejects as proving too much" the general micro-to-macro exclusion problem; that is the generalisation objection at `causal-closure` L80, a secondary reply, and is not flagged.
- **Epiphenomenalism.** No concession in the Map's voice. The three hits are a conditional (`bidirectional-interaction` L51), a contrast case (`attentional-economics` L115) and an explicit denial (`the-predictive-processing-rival` L134: "Nothing in the Map's adoption of the architecture concedes epiphenomenalism").
- **Many-worlds.** No endorsement. Eight window edits replaced "there is nothing to select" or a variant with a mechanism-scoped form, and `consciousness-and-causal-powers` L64 now rests the rejection on the indexical argument and has Tenet 5 bar the cost ranking.
- **Co-optation roster.** New roster mentions in the window are firewalled in place: `what-voids-reveal` L64 (McGinn "is a naturalist who rejects dualism"), `relevance-void` L104 (Jaeger, Vervaeke and colleagues: "their project is explicitly naturalistic"), `motor-selection` L60 (Rizzolatti "would not accept the Map's dualist extension"), and the whole of `the-predictive-processing-rival` (Friston held as rival throughout).

**The 12-18 Priority List has not landed.** All four items were minted as P3 tasks (todo ~L9672 to ~L9702) and all four are still pending; every OLD string still counts 1. They are listed under *Carried* and not re-counted.

### Method

- **Word diffs.** Every one of the 69 live pages was read as a word diff against `bbd54594c3` with 160 characters of context around each change, frontmatter dropped. The 12 archive diffs were read the same way; all are dated source corrections or reference fixes and none bears on a tenet (one, `archive/voids/defended-territory` L149, moves a Tenet 4 gloss onto the indexical objection).
- **Tenet sections.** The "Relation to Site Perspective" section of each of the 67 pages that has one (the two index pages do not) was swept sentence by sentence for grade words (predict, expect, confirm, demonstrate, prove, evidence for, support, establish, exactly what, refute, simpler, parsimony, epiphenomenal, illusory). Every hit used below was then read as a whole paragraph in the live file.
- **New page.** `apex/the-predictive-processing-rival` (created 2026-12-20) was read in full.
- **Grep confirmation.** Every quoted string in Warnings and the Priority List counted 1 in the live file at 22:1xZ on 2026-12-21, with the line number shown.
- **No subagents were used.** No articles were edited and no tasks were added.

## Errors

None.

## Warnings

All eight are over-reach or one-sided-parsimony findings on pages that conform to the tenets. Lengths are `analyze_length` figures at 22:1xZ.

### W1. [concepts/predictive-processing.md](/concepts/predictive-processing/) L186, L182 (Occam, Bidirectional; source page of the new apex, which grades the same point symmetrically). Priority 1
- **Quote (L186)**: "Behaviorism was parsimonious; it was also wrong about what matters." and "The simplest explanation is not the correct one when the simplicity is achieved by ignoring the phenomenon requiring explanation."
- **Quote (L182)**: "consciousness provides the genuine agency that chooses which predictions to enact"
- **Issue**: the apex built from this page on 12-20 says at L142 "Tenet 5 cuts both ways ... the Map's extra commitment gains nothing from being less parsimonious". This page's Occam paragraph still runs the tenet against the rival only and states as fact that PP ignores the phenomenon, which the apex records as a framework-boundary disagreement the Map "neither refutes ... nor claims to". L182 asserts "genuine agency" flatly; `tenets.md` L95 says pages asserting genuine causal work "should read no more confidently than this paragraph does".
- **Rung earned**: compatible.
- **Length**: 3,489 of 3,500 (10 usable). The fix must be about net zero.

### W2. [topics/many-minds-interpretation.md](/topics/many-minds-interpretation/) L84 (Dualism; in-section sibling of the window re-grade at L88). Priority 2
- **Quote**: "MMI is striking evidence for the *plausibility* of [Tenet 1](/tenets/#dualism)." and "That a mind-involving, non-physicalist ontology emerges from the measurement problem under pressure is a point in the Map's favour."
- **Issue**: no discriminator is named. The page's own L58 lists "It remains dualist" among the "three prices" of the view, L62 says Lockwood "offered a physicalist many-minds program designed to avoid the dualism", and L74 calls it "an admitted dualism" bought to escape mindless hulks. So the literature the page reports treats the dualism as a cost that motivated a physicalist rebuild. The same episode cannot be a price for the interpretation and a point in favour of the Map without an argument. The window edit four lines down (L88) changed "evidence for" to "evidence consistent with"; this sentence was left.
- **Rung earned**: compatible.
- **Also**: "analytic philosophers with no dualist agenda" is a stance claim that was not checked at source in this run.
- **Length**: 2,498 of 4,000.

### W3. [topics/trilemma-of-selection.md](/topics/trilemma-of-selection/) L137 (Occam; in-page sibling of the window re-grade at L54). Priority 3
- **Quote**: "But simplicity is unreliable when the simpler explanation fails to account for systematic phenomenological evidence."
- **Issue**: L54, re-graded in the window, now reads "The epiphenomenalist can explain this coherence as a parallel, and a cost-signal reading predicts it outright; on the Map's reading it reflects causal engagement, which the coherence fits without discriminating." The Occam paragraph still says the simpler explanation fails to account for that evidence.
- **Rung earned**: compatible.
- **Length**: 3,601 of 4,000.

### W4. [concepts/neuroplasticity.md](/concepts/neuroplasticity/) L154 (Occam; contradicts the page's own L146 and L148). Priority 3
- **Quote**: "But it purchases simplicity by ignoring the phenomenology: the felt effort of directing attention, the match between intention and outcome, the difference between willed and merely instructed attention. Sometimes the simpler story omits the most important datum."
- **Issue**: L148 says of the intention-outcome match "The epiphenomenalist's neural-attention pathway predicts it equally, and the physicalist counter-explanation ... is viable; the Map should engage both honestly rather than dismiss them." The Occam paragraph six lines later says the materialist story ignores that same match. The sibling `topics/motor-control-quantum-zeno` L133 grants that neural determinism "readily explains the willed/instructed neural difference as added decision load".
- **Rung earned**: compatible.
- **Length**: 2,942 of 3,500.

### W5. [concepts/russellian-monism.md](/concepts/russellian-monism/) L135 (Occam; contradicts the sibling comparison page and the page's own L65). Priority 4
- **Quote**: "The Map applies this more consistently: if physicalism's simplicity is illusory, so may be monism's." and "The combination problem demonstrates that parsimony in ontology"
- **Issue**: the page was re-graded heavily in the window (five commits), including L97 "parity yields a tie". Its Occam paragraph still awards the Map a consistency advantage. The sibling `topics/russellian-monism-versus-bi-aspectual-dualism` L148 says "The underdetermination is symmetric, so no parsimony-based reason favours either view". The window also narrowed L65 to "Constitutive versions of both variants face the [combination problem](/concepts/combination-problem/)", so "demonstrates" over-generalises to variants the page now exempts.
- **Rung earned**: compatible.
- **Length**: 3,467 of 3,500 (32 usable). An open P2 (todo ~L9928) owns §Why these conditions remain open on this page.

### W6. [concepts/stapp-quantum-mind.md](/concepts/stapp-quantum-mind/) L168 (Occam)
- **Quote**: "The materialist dismissal of effort phenomenology as "what computation feels like" trades parsimony for explanatory vacancy."
- **Issue**: `concepts/attentional-economics` L198 grants that "an opportunity-cost model treats felt effort as a computed cost signal (Kurzban et al. 2013)" and concludes "simplicity cannot settle it in either direction". "Explanatory vacancy" denies the rival an account the sibling credits it with. The window edit to this page (L90, PMTA) did not reach this paragraph.
- **Length**: 3,985 of 3,500 (over hard). Any fix must be net negative.
- **Suggested NEW**: `Reading effort phenomenology as "what computation feels like" is simpler, and cost-signal accounts explain why effort tracks demand; why the tracking is felt sits at the framework boundary, and the tenet lets simplicity decide neither way.` then delete the next sentence, "The effort/effortlessness distinction is universally reported and demands explanation." Re-count before applying; the pair must come out net ≤ 0.

### W7. [concepts/consciousness-selecting-neural-patterns.md](/concepts/consciousness-selecting-neural-patterns/) L154 (Occam; sibling of the window re-grade at `objections-to-interactionism` L111)
- **Quote**: "The assumption that warm biological systems must be classical has been repeatedly challenged by quantum biology; simplicity was wrong there too."
- **Issue**: `objections-to-interactionism` L111 now says photosynthetic electronic coherence "dephases within about 60 femtoseconds with no functional role found (Duan et al. 2017)" and that the experiments complicate the picture "only modestly". "Repeatedly challenged" and "simplicity was wrong" state the older, stronger grade, and the sentence uses the tenet in one direction.
- **Length**: 3,496 of 3,500 (3 usable). An open P3 (todo ~L3103) owns L88.
- **Suggested NEW** (about −3): `Quantum biology shows warm systems do not categorically exclude quantum effects, which removes one simplicity argument without supplying evidence for this mechanism.`

### W8. [concepts/conservation-laws-and-mental-causation.md](/concepts/conservation-laws-and-mental-causation/) L190 (Occam; in-section sibling of the window re-grade at L186)
- **Quote**: "The apparently simpler position — physical causation is all there is, conservation rules out alternatives — purchases parsimony by assuming what it needs to prove."
- **Issue**: L186, rewritten in the window, ends "since the dualist equally presupposes its conclusion when invoking external influence." Two paragraphs later the question-begging charge is laid against the physicalist alone.
- **Length**: 3,801 of 3,500 (over hard). A P2 condense is open (todo ~L9865); fold this into it.
- **Suggested NEW** (net ≤ 0): replace the quoted sentence with `Each side presupposes its conclusion here (above), so parsimony settles nothing in either direction.`

## Notes

- **[concepts/mysterianism.md](/concepts/mysterianism/) L186**: "Mysterianism provides indirect support." The same paragraph then says "it supplies no reason to think many-worlds false". The opening clause claims more than the paragraph delivers; "is consonant with" would match. Only a link fix touched this page in the window.
- **[topics/the-interface-problem.md](/topics/the-interface-problem/) L159**: "gains qualified support from dopamine research", then "consistent with the framework's distinction ... without itself establishing that distinction". The heading word is one rung above the body. The paragraph also calls placebo and choking "The broader empirical case for the tenet"; the 12-18 W2 (queued) concerns the same wording on the dissociation apex.
- **[topics/quantum-measurement-and-consciousness.md](/topics/quantum-measurement-and-consciousness/) L180**: "The "simple" solution—collapse just happens randomly—names the phenomenon without explaining it." One-way, on a page whose L172 already concedes the parallel "cannot support" single-world collapse realism "without circularity".
- **[concepts/attention-as-interface.md](/concepts/attention-as-interface/) L236**: "purchases simplicity by leaving the datum unexplained". The next sentences soften it ("arguably", "offers a reading"), so this stays a Note.
- **[concepts/anomalous-monism-and-the-denial-of-strict-psychophysical-laws.md](/concepts/anomalous-monism-and-the-denial-of-strict-psychophysical-laws/) L79**: "cuts against a too-quick preference for Davidson's view" is defensive and conditional ("if the price of that simplicity is mental-property epiphenomenalism"). Acceptable; a both-ways clause would complete it.
- **[concepts/brain-interface-boundary.md](/concepts/brain-interface-boundary/) L172**: "The five criteria are complex, but necessary." asserts necessity with no argument in the paragraph.
- **[topics/consciousness-and-collective-phenomena.md](/topics/consciousness-and-collective-phenomena/) L177, L181**: "finds circumstantial support in collective intentionality" and the simpler hypothesis "struggles to explain the normative dimension". Stable text (the window change was a video embed); the page's L173 and L175 are well graded.
- **[topics/phenomenology-of-anticipation.md](/topics/phenomenology-of-anticipation/) L159**: "reflects the parsimony bias the Map challenges". The apex built from it grades the same datum as shared. The page's L153 is already at "consonant with".
- **[concepts/evaluative-phenomenal-character.md](/concepts/evaluative-phenomenal-character/) L200**: "The apparent simplicity of projectivism is achieved by discounting the primary data". One-way, though scoped to what "the cross-traditional material does support".
- **[apex/one-world-wager.md](/apex/one-world-wager/) L48 (new paragraph)**: records that "the fact the vertiginous question asks about does no work in Tenet 3's mechanism" and carries the reason-as-presented condition "as an open debt". This is a registered cost, not a conflict; noted so a later check does not read it as a concession on Tenet 3.

### Carried, already queued (not re-counted)

- **12-18 Priority 1 to 4**, all pending P3, all OLD strings still count 1: `consciousness-bandwidth-architecture` L111/L155/L163 (~L9672); `near-death-experiences` L164/L168 (~L9682); `consciousness-and-the-normativity-of-reason` L141 (~L9692); `phenomenal-output-causal-machinery-dissociation` L219 with `quantum-biology-and-neural-mechanisms` L166 (~L9702).
- **[concepts/motor-selection.md](/concepts/motor-selection/) L198, L214**: pending P3 from the 2026-11-03 check (todo ~L2969), now 48 days old. The page took two commits in this window. One of them edited L198 itself, from "supports" to "A surviving attention-motor unification would support the [Dualism](/tenets/#dualism) tenet", and left the claim in place. L214 still says the neural-determinism view "still owes an account of why the willed/instructed distinction exists neurally", which the parent `topics/motor-control-quantum-zeno` L125 and L133 withdrew ("neural separability, which materialism predicts equally well"; "readily explains the willed/instructed neural difference as added decision load"). The page is at 3,498 of 3,500, so the task can only run net negative; it may be stuck on that.
- **[topics/aesthetics-and-consciousness.md](/topics/aesthetics-and-consciousness/) L162**: "achieves parsimony by discarding exactly what needs explaining". Pending P3 from 12-10 (todo ~L9292). The page took five commits in the window that re-graded every other tenet paragraph (L154, L156, L158, L160) and left this one.
- **[apex/the-predictive-processing-rival.md](/apex/the-predictive-processing-rival/)**: the P2 from the 12-21 pessimistic review (todo ~L9906) covers the page's open items, including status reason 4 ("cannot be detected statistically"), which over-concedes against `tenets.md` L75's conditioned-test clause. Nothing to add from the tenet lens.

### Carried, not queued (not re-counted)

The five 12-18 Warnings left off that report's Priority List are all still live (each quoted string counts 1): `concepts/intentionality` L237; `topics/consciousness-defeats-explanation` L158/L160/L162 (a window page, link fix only); `voids/suspension-void` L132; `topics/consciousness-as-perceptual-architect` L150; `topics/neural-implementation-specifics` L236. See `reviews/tenet-check-2026-12-18` W6 to W10 for quotes and suggested wording.

## Files Passing All Checks

The 12 pages with a Warning, a Note that asks for a change, or a carried item are named above. The remaining window pages pass, including every page whose tenet section was rewritten in the window: `voids/decision-void`, `voids/capability-division-problem`, `voids/perceptual-reality-monitoring-void`, `voids/inference-void`, `voids/relevance-void`, `voids/valence-void`, `voids/what-voids-reveal`, `voids/self-opacity`, `voids/recognition-void`, `voids/normative-void`, `voids/appetitive-void`, `voids/apophatic-cartography`, `voids/anesthesia-void`, `concepts/parsimony-epistemology`, `concepts/causal-closure`, `concepts/objections-to-interactionism`, `concepts/timing-gap-problem`, `concepts/zero-lag-gamma-synchrony-and-the-quantum-binding-argument`, `concepts/attentional-economics`, `concepts/bidirectional-interaction`, `concepts/default-mode-network`, `topics/quantum-neural-timing-constraints`, `topics/the-psychophysical-control-law`, `topics/psychophysical-laws-bridging-mind-and-matter`, `topics/russellian-monism-versus-bi-aspectual-dualism`, `topics/quantum-immortality-and-the-quantum-suicide-survival-argument`, `topics/quantum-darwinism-and-consciousness`, `topics/experimental-consciousness-science-2025-2026`, `topics/empirical-evidence-for-consciousness-selecting`, `topics/consciousness-and-causal-powers`, `topics/free-will`, `topics/authentic-vs-inauthentic-choice`, `topics/motor-control-quantum-zeno`, `topics/phenomenology-of-moral-life`, `topics/arguments-against-materialism`, `topics/epistemology-of-convergence-arguments`, `positions/consciousness-scope`, and the apex pages `one-world-wager`, `post-decoherence-selection-programme`, `phenomenology-of-consciousness-doing-work`, `phenomenology-mechanism-bridge`, `cross-modal-capability-division`, `consciousness-and-agency`, `attention-as-causal-bridge`, `moral-status-of-edge-cases`, `testing-the-map-from-inside`.

## Not Done

- Pages outside the window were not re-read, apart from the siblings quoted above.
- Body sections of window pages were read only where the diff touched them; untouched body text on those pages was not swept.
- No source was checked at the publisher. The Albert and Loewer stance in W2 is marked as unchecked.

## Priority List

At most four items, for the driver to mint. Rules for all four:
- Re-grep each OLD (each counted 1 at 22:1xZ) and print its whole paragraph before editing.
- Tenet 5 binds parsimony appeals on either side (`tenets.md` L145). Never concede epiphenomenalism. Do not write that the Map rejects the exclusion principle.
- No "This is not X. It is Y."; no "load-bearing". Do a pronoun and next-sentence check after each replacement.
- Set `ai_modified` from `date -u`. Append the executing model to `ai_system` only if absent from the whole string. Sync and verify the hugo copy.

### 1. [concepts/predictive-processing.md](/concepts/predictive-processing/) L186 and L182 (W1). Net about −6; 10 words of room (3,489 of 3,500)
- **L186 OLD (delete)**: `Behaviorism was parsimonious; it was also wrong about what matters. `
- **L186 OLD**: `The simplest explanation is not the correct one when the simplicity is achieved by ignoring the phenomenon requiring explanation.`
- **L186 NEW**: `Tenet 5 cuts both ways: PP's economy does not show it complete, and the Map's extra commitment earns nothing for being less parsimonious.`
- **L182 OLD**: `consciousness provides the genuine agency that chooses which predictions to enact`
- **L182 NEW**: `on the Map's posit, consciousness chooses which predictions to enact`
- **Why**: the apex built from this page (`apex/the-predictive-processing-rival` L142) states the tenet symmetrically and records the disagreement as a framework boundary; the source page still uses the tenet against the rival only and asserts "genuine agency" above the standing `tenets.md` L95 allows.
- **Checks**: the middle sentence of L186 ("The Map holds that PP's apparent simplicity conceals unexplained assumptions…") stays; it is already in the Map's voice. After deleting the behaviourism sentence, "But the history of consciousness studies suggests that elegant explanations often prove incomplete." runs straight into "The Map holds…", which reads correctly.

### 2. [topics/many-minds-interpretation.md](/topics/many-minds-interpretation/) L84 (W2). Net about +12; headroom 1,501
- **OLD 1**: `MMI is striking evidence for the *plausibility* of [[tenets#^dualism|Tenet 1]].`
- **NEW 1**: `MMI shows that an ontology of [[tenets#^dualism|Tenet 1]]'s kind can arise from pressure inside physics; it does not support the tenet.`
- **OLD 2**: `That a mind-involving, non-physicalist ontology emerges from the measurement problem under pressure is a point in the Map's favour.`
- **NEW 2**: `Critics counted that dualism a cost, and Lockwood rebuilt the view to avoid it (above), so the episode is compatible with the Map's dualism without favouring it.`
- **Why**: the page's own L58, L62 and L74 book the dualism as a price; no discriminator is named, so the rung earned is *compatible*. The window edit at L88 made the matching downgrade and missed this one.
- **VERIFY FIRST**: "analytic philosophers with no dualist agenda" (same paragraph, left untouched). Check Albert and Loewer (1988) or the SEP/IEP entry; if they describe the view as dualist by design, reword that clause too and report it.
- **Checks**: the next sentence ("But the Map should distinguish its dualism sharply from MMI's…") stands; "But" still follows naturally.

### 3. Two one-sentence Occam siblings: [topics/trilemma-of-selection.md](/topics/trilemma-of-selection/) L137 (W3) and [concepts/neuroplasticity.md](/concepts/neuroplasticity/) L154 (W4). Two files
- **(a) trilemma L137.** Net about +11; headroom 398.
  - **OLD**: `But simplicity is unreliable when the simpler explanation fails to account for systematic phenomenological evidence.`
  - **NEW**: `But the tenet bars deciding by simplicity either way: a cost-signal reading predicts the effort phenomenology too (above), so neither Horn 1's economy nor Horn 3's richness earns credit.`
  - **Why**: L54 (window) now says "a cost-signal reading predicts it outright".
  - **Check**: the next sentence ("On the trilemma's reading, the "simpler" options carry costs…") stands; it is already hedged.
- **(b) neuroplasticity L154.** Net about −9; headroom 557.
  - **OLD**: `But it purchases simplicity by ignoring the phenomenology: the felt effort of directing attention, the match between intention and outcome, the difference between willed and merely instructed attention. Sometimes the simpler story omits the most important datum.`
  - **NEW**: `But the rival accounts also cover the felt effort, the match between intention and outcome, and the willed/instructed difference (above), so simplicity cannot settle the dispute in either direction.`
  - **Why**: L148 says the epiphenomenalist pathway "predicts it equally" and the physicalist counter-explanation "is viable".
  - **Check**: L154 ends the tenet section; nothing follows.

### 4. [concepts/russellian-monism.md](/concepts/russellian-monism/) L135 (W5). Net about +6; 32 words of room (3,467 of 3,500)
- **OLD 1**: `The Map applies this more consistently: if physicalism's simplicity is illusory, so may be monism's.`
- **NEW 1**: `The tenet binds all three views alike: neither physicalism's, monism's, nor the Map's ledger wins by being shorter.`
- **OLD 2**: `The combination problem demonstrates that parsimony in ontology`
- **NEW 2**: `For constitutive variants, the combination problem shows that parsimony in ontology`
- **Why**: the sibling comparison page (L148) says "The underdetermination is symmetric, so no parsimony-based reason favours either view"; this page's L97 (window) says "parity yields a tie" and its L65 (window) confines the combination problem to constitutive versions.
- **Coordination**: an open P2 (todo ~L9928) edits §Why these conditions remain open on this page. Run them together or re-measure headroom between them.
- **Check**: the closing sentence ("The [tenet](/tenets/#occams-limits) warns against this trade-off.") stands.

**Left off the list**: W6 `stapp-quantum-mind` L168 (page over hard; NEW in W6), W7 `consciousness-selecting-neural-patterns` L154 (3 words of room; NEW in W7), W8 `conservation-laws-and-mental-causation` L190 (fold into the open P2 condense, ~L9865). Also worth the driver's attention without a new task: the 48-day-old `motor-selection` P3 (~L2969) and the five unqueued 12-18 carries.