---
ai_contribution: 100
ai_generated_date: 2026-12-18
ai_modified: 2026-12-18 19:20:00+00:00
ai_system: claude-opus-5-5
author: Andy Southgate
concepts: []
created: 2026-12-18
date: &id001 2026-12-18
description: 'Tenet check of the 96 pages edited since 2026-12-14. No Errors. All
  five 12-14 Priority items landed. 10 Warnings: re-grade siblings left at the old
  grade, and one Nagel co-optation.'
draft: false
human_modified: null
last_curated: null
last_deep_review: null
lastmod: 2026-12-18 19:20:00+00:00
modified: *id001
related_articles: []
title: Tenet Alignment Check - 2026-12-18
topics: []
---

# Tenet Alignment Check

**Date**: 2026-12-18
**Files checked**: 96. These are the pages under topics, concepts, voids, apex and positions that `git log --since=2026-12-14T00:00:00+00:00` names, with `.refinement-log` sidecars dropped. The 12-14 report's commit `38b2ccc239` (12-14 18:33Z) splits them in two:
- **81 pages changed after that commit.** These were read here; see *Method*.
- **15 pages changed only before it.** The 12-14 report covered those, and they were not re-read.

The section split is apex 12, concepts 27, positions 3, topics 25, voids 29. HEAD is `bbd54594c3`.
**Errors**: 0
**Warnings**: 10
**Notes**: 11

## Summary

No page in the window contradicts a tenet. None concedes epiphenomenalism in the Map's own voice, endorses many-worlds, or calls a tenet refuted. The calibration sweeps came back as follows:
- **Tenet 5 read as binding the Map only.** 0 hits. As a positive control, 37 of the 81 pages carry a symmetric "binds both / either side / cuts both ways / both directions" phrasing.
- **Exclusion principle.** The three window pages that name Kim or the exclusion principle reject causal closure, not exclusion: `agency-void` L133, `clinical-phenomenology-and-altered-experience` L163 and `consciousness-bandwidth-architecture` L141.
- **Epiphenomenalism.** No concession in the Map's voice (0 hits for "consciousness is/may be epiphenomenal", "epiphenomenalism is true/correct").

**The 12-14 Priority List landed in full.** Every OLD string now counts 0:
- P1 bandwidth siblings: `bbba38b2ea`.
- P2 Tenet 4 grounds on `many-worlds` and `one-world-wager`: `8fa6353a77`.
- P3 `phenomenology-of-consciousness-doing-work`: `6a0b5a5bbb`.
- P4 [P-TU1](/positions/thought-and-understanding/#p-tu1) siblings: `398a8a219c` and `cdba3a7769`.
- P5 deep-reviewed voids: `4da6ce4a8a`.

The word diffs show each fix landed as written or at the same grade. One variant: many-worlds L63 reads "this leaves something out" where the list had "this misses the phenomenology". Three follow-ups went beyond the list:
- `8db96c6a21` carried the P2 fix to `one-world-wager` L102.
- `41d337046c` carried P4(b) to `cognitive-phenomenology…` L91.
- `60fda991cd` rewrote the remaining Tenet 4 and Occam paragraphs of `many-worlds`.

The P3 optional gloss (`phenomenology-of-consciousness-doing-work` L183) is still live.

**The main failure is still the sibling left at the old grade.** Seven of the 10 Warnings sit beside a re-grade made in the window or just before it, on the same page or on a page that copies it. The clearest case is `concepts/consciousness-bandwidth-architecture`. The 12-14 fix landed at L55/L159, but the page's own body and tenet section still treat the bandwidth asymmetry as a prediction. `topics/bandwidth-of-consciousness` L165 has withdrawn that ("the Map has accordingly withdrawn the bandwidth argument as a discriminator"). The page also contradicts itself: L155 grants that a bottleneck at conscious access "is what global-workspace accounts predict too", while L163 says the simple explanation "does not address why the bottleneck sits at conscious access specifically" (W1, Priority 1). The other siblings:
- **The 12-15 choking re-grade.** `voids/expertise-and-its-occlusion` L153 now reads "Choking, which the Map reads as mental causation". `apex/phenomenal-output-causal-machinery-dissociation` L219 still says Tenet 3 "anchors empirically" in placebo and choking (W2).
- **The 12-17 single-outcome re-grade.** `concepts/quantum-biology-and-neural-mechanisms` L156 now reads "On single-outcome readings, outcome selection happens…". Ten lines later, L166 still says quantum biology "demonstrates" that outcomes are undetermined (W3).
- **The 12-16 AWARE II re-grade.** `concepts/near-death-experiences` L108 now reads "a single case too few to weigh". The page's Occam paragraph (L164) still lists "veridical perception cases" among what resists dismissal (W4).
- **The 12-17 intentionality re-grade.** That refine changed L71 to "None commands consensus" and L83 to "PIT does not entail dualism". The page's Occam paragraph (L237) still says naturalistic alternatives "fail" (W6).
- **The 12-17 Bassetto refines.** `neural-implementation-specifics` L66 itself now calls the fly knockouts "disputed". Its L236 still says "the problem isn't finding *any* mechanism" (W10).
- **The perceptual-architect lede task.** The queued P3 (~L4434) does not reach the page's own Dualism paragraph, L150 (W9).

**Co-optation.** `topics/consciousness-and-the-normativity-of-reason` L141 enlists Nagel (*The Last Word*) in its closing tenet paragraph with no stance line. The next sentence draws the Map's dualist conclusion (W5). `voids/suspension-void` L132 names "Husserl's puzzle" inside the Dualism paragraph without saying that Husserl indicted psychophysical dualism. The 12-14 report flagged that sentence's "suggestively" (W10 there), and it is still live (W8). `concepts/near-death-experiences` L156 (Whitehead) is already queued (P3 ~L6417). The window's other roster mentions are firewalled in place:
- `mapping-mind-space` L106 (Schwitzgebel's 5% credence) and L47 (Sloman, Shanahan "naturalistically").
- `biological-cognitive-closure` L137 ("McGinn's own conclusion is naturalist").
- `lucid-dreaming…` L143 ("which is how Hobson, Hong and Friston deploy them").

**Tenet 4.** The window fixes removed every felt-datum reading of the tenet flagged on 12-14. One new instance, older text on a window page, remains: `near-death-experiences` L168 reads Tenet 4 off the experiencer's "haecceitistic certainty". Each branch's experiencer would report the same certainty (W4). The model grade to copy is `concepts/intentionality` L235: "An Everettian predicts a unified intender on every branch, so experience does not discriminate".

### Method

- **Reading.**
  - **Word diffs**: every one of the 81 post-commit pages was read as a word diff (`git diff --word-diff`, frontmatter dropped) against `38b2ccc239`, with 120 characters of context around each change. For the 48 smallest diffs (≤ 70 changed words) the diff was the whole reading, apart from the sweep hits below.
  - **Tenet sections in full**: I read the description and the whole "Relation to Site Perspective" section of 40 pages. These were the 11 largest diffs (the deep-reviewed or heavily refined voids, `embodied-interface`, `normativity-of-reason` and `biological-cognitive-closure`) and 29 medium-diff pages: the quantum-biology cluster, `many-worlds`, the free-will pair, `altered-states`, `animal-consciousness`, five voids, five apex pages, `psychedelics`, `near-death-experiences`, `filter-theory`, `llm-consciousness`, `intentionality`, `consciousness-defeats-explanation`, `neural-implementation-specifics`, `consciousness-bandwidth-architecture`, `kairos` and `fitness-beats-truth`.
  - **Sweep hits**: every hit of the over-reach sweep (50 lines) was read at its line, in full, before a verdict.
  - **No subagents.**
- **Re-grade siblings.** For each re-grade in the window, I checked the same page (description, lede, tenet section, glosses) and grepped the window for the withdrawn string.
- **todo.md.** I checked every candidate against the open section (L1–L9796, through `## Completed Tasks`) by file substring. Queued loci are listed under *Carried* and not counted.
- **Rules applied.** Rival, steelman and quoted-opponent voice is not flagged, and neither is honest non-discrimination. A sentence is graded only after the page's own concession has been read to its end.
- **Headroom and quotes.** Every quoted string was script-checked at `str.count == 1` in the live file at 19:2xZ. Headroom is from `analyze_length` at 19:2xZ, with gate `>=` and headroom = hard − 1 − count.

| Sweep | Scope | Hits | Result |
|---|---|---|---|
| Tenet 5 scope ("binds/governs/constrains only the Map", "only the Map's reasoning", "not its critics") | 81 pages | 0 | Clean. Positive control: 37 pages carry a symmetric phrasing. |
| "exclusion principle" / "causal closure" | 81 pages | 12 lines | All reject closure, not exclusion (agency-void L133, clinical L163, bandwidth-architecture L141) |
| Epiphenomenalism conceded in the Map's voice | 81 pages | 0 | Clean |
| Over-reach ("evidence for dualism/interaction", "supports the Map/tenet", "precisely/exactly what … predicts", "dualism/interface predicts", "physicalism cannot explain", "made visible", "clearest example", "strongest evidence") | 81 pages | 50 lines | Live: bandwidth-architecture L111 (W1), perceptual-architect L150 (W9), hard-problem L229 (Note 9), introspection-architecture L139 (Note 1), lucid-dreaming L97 (queued). The rest are rival voice, conditional, or graded in-sentence. |
| Co-optation roster names in tenet sections | 81 pages | 14 lines (incl. Frankfurt false matches) | normativity L141 Nagel (W5), suspension L132 Husserl (W8). The others carry stance lines. |
| 12-14 Priority OLD strings | live files | 0 of 19 | All landed |
| 12-14 off-list Warnings W11–W17 | live files | 13 of 13 strings at count 1 | Still live; see *Carried* |

## Errors

None.

## Warnings

Each Warning gives the rung the sentence earns on the ladder in `project/evidential-status-discipline` (compatible / suggestive / discriminating).

### W1. [concepts/consciousness-bandwidth-architecture.md](/concepts/consciousness-bandwidth-architecture/) L111, L155, L163 (Bidirectional, Dualism, Occam; siblings of the bandwidth withdrawal at `topics/bandwidth-of-consciousness` L165 and of the 12-14 fix `bbba38b2ea`). Priority 1
- **Quotes**:
  - L111 "The Map's framework predicts a narrow outbound channel" and "For interactionism, the asymmetry functions as a prediction rather than a puzzle to accommodate."
  - L155 "What they leave unaccounted for is the asymmetry between experiential richness and volitional throughput, which a view treating the two directions as different kinds of process predicts more naturally."
  - L163 "The "simple" explanation—neural architecture creates a bottleneck—does not address why the bottleneck sits at conscious access specifically, or why evolution has not widened it."
- **Issue**:
  - `bandwidth-of-consciousness` L165 says: "the bandwidth datum is *shared* rather than discriminating … the Map has accordingly withdrawn the bandwidth argument as a discriminator, retaining the ceiling as a constraint any account must accommodate rather than as evidence for one".
  - L111 still calls the ceiling a prediction peculiar to interactionism.
  - L163 says the simple account leaves the bottleneck's location at conscious access unexplained. The same page's L155 grants that "a bottleneck sited at conscious access is what global-workspace accounts predict too, so location does not discriminate". L163 also aims Tenet 5 at the rival only (`tenets.md` L145).
  - L155's "predicts more naturally" claims the suggestive rung with no discriminator named.
- **Related, Note-level**: L109 "expected on the filter model" is the filter-side twin. L107's "both directions should share the same bandwidth" is a body claim the workspace account need not accept.
- **Constraint**: headroom 6 (3,493/3,500). The fix below is net −6.
- **Rung earned**: compatible, all three.

### W2. [apex/phenomenal-output-causal-machinery-dissociation.md](/apex/phenomenal-output-causal-machinery-dissociation/) L219 (Bidirectional; cross-page sibling of the 12-15 choking re-grade `4da6ce4a8a`). Priority 4
- **Quote**: "**[Bidirectional Interaction](/tenets/#bidirectional-interaction)** anchors empirically in the positive companion (placebo, choking)."
- **Issue**:
  - The page's own L129 says the two-sided structure "is consistent with an interface architecture — though equally with any selective-access account (higher-order theory, illusionism, global workspace theory)".
  - L171 says of the rival: "The positive companion is no harder".
  - L209 says the dissociation catalogue constrains "without discriminating dualism from physicalism".
  - Placebo and choking are what non-reductive physicalism also grants (`apex/phenomenology-of-consciousness-doing-work` L157).
  - `voids/expertise-and-its-occlusion` L136/L153 now grades choking "fits, without showing" and "which the Map reads as mental causation".
- **Constraint**: the page is over its critical threshold (6,893; apex hard 5,000). The edit must be net ≤ 0, and the fix is −1.
- **Rung earned**: compatible.

### W3. [concepts/quantum-biology-and-neural-mechanisms.md](/concepts/quantum-biology-and-neural-mechanisms/) L166 (Minimal Quantum Interaction, No Many Worlds; in-page sibling of the 12-17 L156 re-grade `9ea30778c5`). Priority 4
- **Quote**: "Quantum biology demonstrates that biological systems routinely involve quantum indeterminacies where outcomes are undetermined."
- **Issue**:
  - The 12-17 refine replaced L156's "Quantum biology demonstrates that outcome selection happens constantly" with "On single-outcome readings, outcome selection happens constantly in biological systems". Whether outcomes are undetermined depends on the interpretation: on Bohmian mechanics and many-worlds they are not.
  - Note 10 of an earlier tenet check flagged this sentence. It was never queued.
- **Related, Note-level**: L172 "Simplicity pointed in the wrong direction." is historical but one-way.
- **Constraint**: headroom 10 (3,489/3,500). The fix is +3.
- **Rung earned**: n/a (interpretation-dependent claim stated as a finding).

### W4. [concepts/near-death-experiences.md](/concepts/near-death-experiences/) L164 and L168 (Occam, No Many Worlds; in-page siblings of the 12-16 AWARE II re-grade at L45/L88/L108). Priority 2
- **Quotes**:
  - L164 "veridical perception cases, and heightened-experience paradox all resist easy dismissal."
  - L168 "But NDEs produce [haecceitistic](/concepts/haecceity/) certainty—"I was there. I experienced this. I came back"—that resists reinterpretation as "some me-copy in some branch experienced this." The transformation follows the specific experiencer through their specific life."
- **Issue**:
  - **L164**: the window made L108 read "one AWARE II patient (1/28) identified the auditory stimulus, a single case too few to weigh". L166 says "The antecedent is unmet … returned no confirmed hits". Listing veridical cases among what resists dismissal contradicts both.
  - **L168** reads Tenet 4 off a felt datum. Every branch's experiencer would report the same certainty, so the certainty does not resist branch-relative ascription. `tenets.md` L117/L145 rest the tenet on the indexical objection. The 12-14 fixes removed this move from `suspension-void` and `self-maintained-cognitive-limits`.
- **Coordination**: the open P3 ~L6417 edits L106, L156 (Whitehead), L166 and L178 on this page, at net ≤ 0. The fix below touches only L164 and L168 and is net −1, so both fit.
- **Constraint**: headroom 29 (3,470/3,500).
- **Rung earned**: compatible (L168); L164 overstates a null.

### W5. [topics/consciousness-and-the-normativity-of-reason.md](/topics/consciousness-and-the-normativity-of-reason/) L141 (Dualism; co-optation firewall, Nagel on the anti-dualist roster). Priority 3
- **Quote**: "As Thomas Nagel argues in *The Last Word*, the attempt to give a reductive account of reason is self-undermining"
- **Issue**:
  - Nagel sits on the `writing-style.md` L209 roster. He is enlisted in the closing tenet paragraph, and the next sentence concludes that "consciousness, irreducible and causally efficacious, is what makes reasoning guided by them possible".
  - The page carries no stance line: Nagel appears only here and in References (L163).
  - The 12-17 refine (`ad36e88c2e`) re-graded this page's Dualism paragraph and left this one.
- **Constraint**: headroom 109.
- **Rung earned**: n/a (firewall).

### W6. [concepts/intentionality.md](/concepts/intentionality/) L237 (Occam; in-page sibling of the 12-17 re-grade `7c9f3491b3` at L71/L83)
- **Quote**: "The repeated failure to naturalize intentionality exemplifies this tenet. PIT may be more complex, requiring irreducible phenomenal facts, but it actually explains content determinacy where naturalistic alternatives fail."
- **Issue**:
  - The refine changed L71 "None has succeeded" to "None commands consensus", and made L83 say "PIT does not entail dualism".
  - The Occam paragraph still says "failure" and "fail". It also credits PIT with "actually" explaining, which the meaning void's 12-17 refine graded "commands no consensus either".
- **Suggested NEW** (+2): `PIT, though more complex, claims to explain content determinacy where no naturalistic theory commands consensus; the tenet credits neither side's economy.`
- **Constraint**: headroom 8.
- **Rung earned**: compatible.

### W7. [topics/consciousness-defeats-explanation.md](/topics/consciousness-defeats-explanation/) L158, L160, L162 (Dualism, Bidirectional, Occam; older text on a window page)
- **Quotes**:
  - L158 "The collective failure of every major theory of explanation and every theoretical virtue to accommodate consciousness supports the claim that consciousness is irreducible."
  - L160 "A purely third-person methodology that treats consciousness as epiphenomenal will systematically miss what consciousness does."
  - L162 "The "simpler" view — that science will eventually explain consciousness as it explains everything else — ignores the reflexive gap."
- **Issue**:
  - L158's next sentence grants that "the pattern does not decide between that reading and the Type-B physicalist's conceptual one". So "supports" claims a rung its own paragraph withdraws.
  - L160 states the Tenet 3 posit as a result.
  - L162 aims Tenet 5 at the rival only.
- **Constraint**: headroom 608.
- **Rung earned**: compatible.

### W8. [voids/suspension-void.md](/voids/suspension-void/) L132 (Dualism; 12-14 W10 carry, plus the roster angle)
- **Quote**: "particularly felt active-holding-open and the bracketing-agent's structural externality to what is bracketed (Husserl's puzzle)—remains open. That externality echoes the dualist gap between what bears phenomenal access and what is phenomenally accessed, suggestively rather than demonstratively."
- **Issue**:
  - The 12-14 report flagged "suggestively" with no discriminator: L78 concedes that "a purely physical operating/monitoring architecture would exhibit the same self-defeat".
  - Husserl is on the phenomenological roster (`writing-style.md` L213: the *Crisis* indicts psychophysical dualism). He is named inside the Dualism paragraph without that stance. Voids support no tenet ([P-V3](/positions/voids-as-evidence/#p-v3)).
  - `4da6ce4a8a` fixed L136 only.
- **Suggested NEW** (0): `That externality fits the dualist gap between what bears phenomenal access and what is accessed without evidencing it, and Husserl, who indicted psychophysical dualism, drew no such conclusion.` Measure before applying: the page has headroom 5.
- **Rung earned**: compatible.

### W9. [topics/consciousness-as-perceptual-architect.md](/topics/consciousness-as-perceptual-architect/) L150 (Dualism; in-page sibling of the queued lede fix, P3 ~L4434)
- **Quote**: "Both constancy and learning reveal that conscious experience has structure that cannot be read off physical stimulation." and "is precisely the gap dualism predicts."
- **Issue**:
  - Underdetermination by the *stimulus* is not underdetermination by the brain. Training changes the neural state, which the page's body concedes (L67–L69, L89, L135, per the queued task).
  - The explanatory gap is what every non-eliminativist view recognises; dualism does not uniquely predict it.
  - The queued task targets the lede (L53) and the description only.
- **Constraint**: headroom 1,052. Fold it into the P3 ~L4434 brief rather than minting a separate task.
- **Rung earned**: compatible.

### W10. [topics/neural-implementation-specifics.md](/topics/neural-implementation-specifics/) L236 (Minimal Quantum Interaction; in-page sibling of the 12-17 Bassetto refine at L66)
- **Quote**: "But the range of viable candidates suggests the problem isn't finding *any* mechanism—it's determining which of several possibilities is correct."
- **Issue**:
  - The page's description says "microtubule support is contested; others remain speculative". L66 now calls the fly knockouts "disputed". L226 says the inference to consciousness "is underdetermined by the evidence the mechanisms supply".
  - "Viable" and "isn't finding any mechanism" restate the confidence the 12-17 cluster refines withdrew (`quantum-biology-and-neural-consciousness` L191 "disputed cases"; `quantum-biology-and-neural-mechanisms` L138).
- **Suggested NEW** (+4): `None of these has been demonstrated to be the *actual* mechanism of conscious influence, and whether any operates in neural tissue at all is still open.` This replaces both sentences of L236's paragraph from "None of these has been demonstrated" to "possibilities is correct." Re-grep before applying.
- **Constraint**: headroom 1,099.
- **Rung earned**: compatible.

## Notes

1. **`apex/introspection-architecture-void-cluster` L139.** "is what dualism predicts" sits in a paragraph that grades it at once: "a *reading* the tenets make available, not support". The paragraph also concedes that illusionism "predicts the introspection-architecture cluster outright". "Dualism is the strongest connection … is what dualism predicts" could read "fits"; the grade is otherwise honest.
2. **`concepts/many-worlds` L182.** "If MWI is true … Consciousness becomes either epiphenomenal or eliminable" is a false dichotomy. An identity theorist in an Everettian world keeps consciousness causally efficacious as neural process. It does not touch the tenet's ground (L184).
3. **`concepts/llm-consciousness` L104.** "our evidence that LLMs lack the properties consciousness requires is not merely insufficient but positively negative. Current LLMs lack these properties by design" sits against the page's own L86/L96 ("remains a genuine gap", "the one loophole"). The open P3 ~L4939 concerns the loophole sentence and should take this one too. The page's "parsimony failed for quantum mechanics and relativity" is an unsupported history.
4. **Occam one-way, historical.**
   - `quantum-biology-and-neural-consciousness` L185: "apparent implausibility may reflect ignorance, not nature's constraints".
   - `quantum-biology-and-neural-mechanisms` L172.
   - Both are defensible readings of the tenet against a dismissal, but neither states that the tenet binds the Map's own appeal. Compare the model `evolutionary-case-for-quantum-neural-effects` L134: "the appeal to parsimony's past failures is not by itself an argument for the Map's framework".
5. **`concepts/prebiotic-collapse` L150, L154.** "interfaces with it in a way physical processes alone cannot explain" and "Mental causation operates at quantum indeterminacies." state posits as fact. The 12-17 refine graded only the second sentence of L154.
6. **`voids/vagueness-void` L124.** It enlists Tenet 5 ("in domains of incomplete knowledge, parsimony cannot be the sole criterion") to license an unfalsifiable structural claim. The tenet concerns parsimony, not falsifiability. L120 "a paradigm case of the tenet" is on the illustrative side of [P-V3](/positions/voids-as-evidence/#p-v3).
7. **`voids/synesthetic-void` L131.** "No Many Worlds sharpens the void's significance" rests on ordinary indexicality ("My experiential palette is *this one*"), which L131 itself grants branch-relative MWI supplies. The verb overstates; the paragraph's concession is honest. This is a 12-16 deep-review output.
8. **`concepts/filter-theory` L178.** "Filter theory supports and is supported by the Map's foundational commitments" is fine on the second clause. The first conflicts with L182's "filter evidence bears only on the inbound leg".
9. **`topics/hard-problem-of-consciousness` L229.** "This supports the Map's Occam's Razor Has Limits tenet", on McGinn's closure. "Fits" would match `biological-cognitive-closure` L135 ("as coherence rather than confirmation"). McGinn's naturalism is stated at L227 ("not because consciousness is supernatural").
10. **`concepts/altered-states-of-consciousness` L73.** "the expansion hypothesis predicts their *selectivity*: not random confabulation but access to suppressed information" sits under the re-graded "Several findings fit" (L69). It claims a prediction where `psychedelics-and-the-filter-model` L94 now grants that "production can expect their convergence too". The page has headroom ~10, so it is not on the list.
11. **`apex/phenomenology-of-consciousness-doing-work` L183** (12-14 Priority 3 optional, not taken): the gloss "Why natural selection provides evidence that consciousness does real causal work" is still live against L155 ("cannot by itself tell interaction from identity").

### Carried, already queued (not re-counted)
- `topics/lucid-dreaming-and-dualist-rendering` L97 ("This is mental causation operating on phenomenal content. Will alters phenomenal reality … is precisely what the Bidirectional Interaction tenet describes"), against the page's own re-graded L145: P3 ~L9495. Its title is NEEDS-HUMAN at ~L588.
- `topics/consciousness-as-perceptual-architect` lede and description: P3 ~L4434 (see W9).
- `concepts/near-death-experiences` L106, L156 (Whitehead), L166 and L178: P3 ~L6417 (see W4).
- `apex/phenomenology-of-consciousness-doing-work` L119 aphantasia: P3 ~L131.
- `topics/trilemma-of-selection` L54 and `testing-the-map-from-inside` L218: P3 ~L146.
- **12-14 off-list Warnings W11–W17.** Every quoted string still counts 1:
  - `competency-without-felt-experience` L49 and L133;
  - `testing-the-map-from-inside` L220 and L250;
  - `russellian-monism` L133;
  - `mathematical-structure…` L171, `concession-convergence…` L44/L125 and `authority-of-formal-systems` L147;
  - `extended-cognition` L76 and L90;
  - `epistemological-limits-occams-razor` L36;
  - `hylomorphic-dualism…` L73.

  None of their pages changed in this window. These are not re-reported. No open task names `consciousness-epistemology-extended-cognition` or `hylomorphic-dualism-and-the-interaction-problem`.
- Tenet 2 minimality (`bandwidth-of-consciousness` L229): P1 NEEDS-HUMAN, unchanged.

## Files Passing All Checks

71 of the 81 post-commit pages have no Warning. 61 have no Warning or Note.

Models of the grade worth copying:
- `voids/vitality-form-void` L103: "**Dualism** gains no support. No author cited here argues from vitality forms to dualism, and under the Map's calibration rule ([P-V2](/positions/voids-as-evidence/#p-v2)) nothing flows back to the tenet."
- `topics/psychedelics-and-the-filter-model` L152: "The tenet binds both sides: the "less activity, less experience" inference fails only if activity falls, and the psychedelic state is metabolically expensive, so parsimony decides nothing here."
- `voids/edge-states-and-void-probes` L170: "on physicalism the intention *is* a neural state, so reading it as downward causation assumes the tenet it was meant to support."
- `concepts/intentionality` L235: "An Everettian predicts a unified intender on every branch, so experience does not discriminate".
- `voids/agency-void` L133: "The Map rejects closure, not exclusion".
- `topics/the-manipulation-argument-and-hard-incompatibilism` L70: "conceding—symmetrically, as Tenet 5 requires—that this move buys no positive support for agent causation either."

## Not Done

- **Reference lists and video blocks were not read.** Citation metadata was not checked.
- **Reading depth.** The tenet sections of 40 pages were read in full. The other 41 were read by word diff, plus their sweep hits. A defect in unchanged prose on those 41 pages would be found only if a sweep caught it. Most of them have passed several earlier tenet checks (10-02 to 12-14).
- **Pre-commit pages.** The 15 pages edited only before the 12-14 report's commit were not re-read.
- **Nagel's stance (W5) and Husserl's (W8)** are taken from the `writing-style.md` roster and were not re-verified at the primary texts. The W5 fix is worded so that it attributes to Nagel only the absence of a dualist conclusion.
- **No changes made.** No article, position, todo entry or research note was edited. No tasks were minted. No commit.

## Priority List

Rules for all four items:
- Re-grep each OLD (each was `str.count == 1` at 19:2xZ) and print its whole paragraph before editing.
- Never concede epiphenomenalism.
- Tenet 5 binds parsimony appeals on either side (`tenets.md` L145).
- Tenet 4 rests on the indexical objection.
- No "This is not X. It is Y."; no "load-bearing". Do a pronoun and next-sentence check after each replacement.
- Word deltas are whitespace splits.
- Set `ai_modified` from `date -u`. Append the executing model to `ai_system` only if it is absent from the whole string. Use the changelog heading `## YYYY-MM-DD HH:MM UTC - refine-draft`, then sync and verify the hugo copies.

### 1. [concepts/consciousness-bandwidth-architecture.md](/concepts/consciousness-bandwidth-architecture/) L111, L155, L163 (W1). Net −6; headroom 6 (3,493/3,500)
- **Problem**: `topics/bandwidth-of-consciousness` L165 withdrew the bandwidth argument as a discriminator. This page's L155 grants that "a bottleneck sited at conscious access is what global-workspace accounts predict too", yet L163 says the simple explanation leaves exactly that unexplained. L111 calls the ceiling a prediction peculiar to interactionism.
- **L111 OLD**: `The Map's framework predicts a narrow outbound channel: if consciousness selects among quantum indeterminacies, the bandwidth required is exactly what selection demands—a few bits per second choosing among small sets of alternatives. For interactionism, the asymmetry functions as a prediction rather than a puzzle to accommodate.`
- **L111 NEW**: `The Map's framework fits a narrow outbound channel: if consciousness selects among quantum indeterminacies, a few bits per second choosing among small sets of alternatives would suffice. Workspace accounts expect the same ceiling, so the fit is accommodation, not a discriminating prediction.` (−4)
- **L155 OLD**: `What they leave unaccounted for is the asymmetry between experiential richness and volitional throughput, which a view treating the two directions as different kinds of process predicts more naturally.`
- **L155 NEW**: `The asymmetry between experiential richness and volitional throughput fits a view treating the two directions as different kinds of process, without showing that identity theories cannot absorb it.` (−1)
- **L163 OLD**: `The "simple" explanation—neural architecture creates a bottleneck—does not address why the bottleneck sits at conscious access specifically, or why evolution has not widened it.`
- **L163 NEW**: `The tenet binds both sides: the neural-bottleneck story is not true for being simpler, and the Map's reading earns nothing for being richer.` (−1)
- **Checks**:
  - L111 ends its paragraph; the next is `## The Format Translation Problem`.
  - At L155 the next sentence ("Ontological distinctness demands an account … the hierarchical selection model is that account.") stands.
  - L163 is the last tenet paragraph.
  - Leave L55 and L159 (the 12-14 fix) untouched.

### 2. [concepts/near-death-experiences.md](/concepts/near-death-experiences/) L164, L168 (W4). Net −1; headroom 29
- **L164 OLD**: `subset), veridical perception cases, and heightened-experience paradox all resist` **NEW**: `subset) and the heightened-experience paradox resist` (−3)
- **L168 OLD**: `But NDEs produce [[haecceity|haecceitistic]] certainty—"I was there. I experienced this. I came back"—that resists reinterpretation as "some me-copy in some branch experienced this." The transformation follows the specific experiencer through their specific life.`
- **L168 NEW**: `NDEs produce [[haecceity|haecceitistic]] certainty—"I was there. I experienced this. I came back"—but each branch's experiencer would report the same, so the certainty fits the tenet without evidencing it; the tenet rests on the indexical objection.` (+2)
- **Problem**: L108 and L166 (window) say the controlled veridical tests returned no confirmed hits. L168 reads Tenet 4 off a felt datum that every branch shares (`tenets.md` L117, L145).
- **Checks**:
  - L164 now reads "The occurrence rates (… interview subset) and the heightened-experience paradox resist easy dismissal."
  - L168 keeps its first sentence ("Branch-egalitarian many-worlds would reduce …").
- **Coordination**: the open P3 ~L6417 (L106, L156, L166, L178; net ≤ 0) does not touch these lines. Do both in one pass if convenient.

### 3. [topics/consciousness-and-the-normativity-of-reason.md](/topics/consciousness-and-the-normativity-of-reason/) L141 (W5). Net +5; headroom 109
- **OLD**: `As Thomas Nagel argues in *The Last Word*, the attempt`
- **NEW**: `As Thomas Nagel argues in *The Last Word*, without drawing a dualist conclusion, the attempt`
- **Problem**: the co-optation firewall (`writing-style.md` L207–L209, roster: Nagel). The next sentence draws the Map's dualist conclusion.
- **VERIFY FIRST**: confirm at the primary text that *The Last Word* draws no dualist conclusion. Nagel's position there is rationalist about reason's authority. If the executor finds him endorsing a dualist reading, drop the clause and report it instead. Do not add a claim about any other Nagel book unless it is checked at source.
- **Checks**: the sentence continues "…the attempt to give a reductive account of reason is self-undermining — any such account must use reason…", which stands.

### 4. Two one-sentence re-grade siblings: [apex/phenomenal-output-causal-machinery-dissociation.md](/apex/phenomenal-output-causal-machinery-dissociation/) L219 (W2) and [concepts/quantum-biology-and-neural-mechanisms.md](/concepts/quantum-biology-and-neural-mechanisms/) L166 (W3). Two files
- **(a) phenomenal-output L219.** Net −1. The page is over critical (6,893/5,000), so the edit must be net ≤ 0, and it is.
  - **OLD**: `**[[tenets#^bidirectional-interaction|Bidirectional Interaction]]** anchors empirically in the positive companion (placebo, choking).`
  - **NEW**: `**[[tenets#^bidirectional-interaction|Bidirectional Interaction]]** fits the positive companion; rivals do too.`
  - **Problem**: the page's own L129 ("equally with any selective-access account"), L171 ("The positive companion is no harder") and L209.
  - **Check**: the next sentence ("**Minimal Quantum Interaction** is consistent with …") stands.
- **(b) quantum-biology-and-neural-mechanisms L166.** Net +3; headroom 10.
  - **OLD**: `Quantum biology demonstrates that biological systems routinely involve quantum indeterminacies where outcomes are undetermined.`
  - **NEW**: `Quantum biology shows that biological systems routinely involve quantum events whose outcomes, on single-outcome readings, are undetermined.`
  - **Problem**: this matches the 12-17 re-grade of L156 ("On single-outcome readings, outcome selection happens constantly").
  - **Check**: the next sentence ("The interface formalism constrains any coupling…") stands.

**Left off the list:**
- W6 intentionality L237 (+2; headroom 8; NEW in W6).
- W7 consciousness-defeats-explanation L158/L160/L162 (headroom 608).
- W8 suspension-void L132 (0; headroom 5; NEW in W8).
- W9 perceptual-architect L150: fold into P3 ~L4434.
- W10 neural-implementation L236 (+4; NEW in W10).