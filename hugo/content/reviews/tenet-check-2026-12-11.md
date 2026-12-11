---
ai_contribution: 100
ai_generated_date: 2026-12-11
ai_modified: 2026-12-11 18:02:02+00:00
ai_system: claude-opus-5-5
author: Andy Southgate
concepts: []
created: 2026-12-11
date: &id001 2026-12-11
description: 'Tenet check: a delta check of the 53 pages edited since the 2026-12-08
  report. No Errors. 27 Warnings, 21 of them sentences left at the old grade beside
  a re-grade made since 12-08.'
draft: false
human_modified: null
last_curated: null
last_deep_review: null
lastmod: 2026-12-11 18:02:02+00:00
modified: *id001
related_articles: []
title: Tenet Alignment Check - 2026-12-11
topics: []
---

# Tenet Alignment Check

**Date**: 2026-12-11
**Files checked**: 53. That is every page under topics, concepts, voids, apex, positions and arguments with a commit after 2026-12-08T16:30:09Z (the 12-08 report's commit), with `.refinement-log` sidecars dropped. By section: apex 3, concepts 15, topics 17, voids 18, positions 0, arguments 0. The recomputed list matches the driver's 53.
**Errors**: 0
**Warnings**: 27
**Notes**: 16

## Summary

No page in the window contradicts a tenet. No page concedes epiphenomenalism in the Map's own voice, endorses many-worlds, or calls a tenet refuted. The Tenet 5 scope misreading is still gone: `grep -E "(binds|governs|constrains|applies to) only the Map|only the Map's (own )?(reasoning|use)|not its critics"` returns 0 on all 53 pages. The exclusion-principle error is absent too. The one hit, `topics/clinical-phenomenology-and-altered-experience` L163, has the correct form: "The Map rejects [causal closure](/concepts/causal-closure/) instead."

**The 12-08 Priority List.** All five items landed on 12-08 between 16:37Z and 20:39Z: `ccda125017` (transit-void L194), `0acdf631df` (unity description, plurality-void L103), `3dab51158a` (witness-consciousness L184, self-opacity L160, phenomenology-of-linguistic-failure L111/L115), `65afee966d` (testing-the-map L205/L218/L250/L252) and `a68f9819ed` (delegatory-causation L49, evolutionary-case L145/L171). Each OLD string has 0 corpus hits outside `reviews/` and `workflow/`, and each NEW is present as written. The stranding check, item by item:
- **P1, transit-void.** Clean on its own page. The same withdrawn premise is live on `voids/necessary-opacity` L162, which is in this window, and on three off-window voids (W1, Priority 1).
- **P2, unity and plurality-void.** Both clean. The unity description now matches L141, and plurality-void L103 reads correctly beside L57.
- **P3(a), witness-consciousness.** The Bidirectional subsection is now at grade. The Epiphenomenalism Worry reply at L168 still runs self-stultification as decisive (W7).
- **P3(b), self-opacity.** Clean. The 12-08 Note 14 locus at L162 is unchanged (Note 2).
- **P3(c), phenomenology-of-linguistic-failure.** Clean on its own page; L123 is a model. Its apex, `tool-that-cannot-say-its-user`, still carries the two flat sentences the 12-08 check said it copied, at L84 and L132 (W3, Priority 3).
- **P4, testing-the-map-from-inside.** The fix landed as written. In the same tenet section, the Occam paragraph (L258) still says brain-state accounts "don't explain" the structure that L250 now says they predict. L116 keeps the "if epiphenomenal, why" form that the 12-08 fix removed from self-opacity (W4, Priority 3). On another page, `aesthetics-and-consciousness` L146 still ends "the opposite of what illusionism predicts" (W6, Priority 5).
- **P5, delegatory-causation and evolutionary-case.** Clean. "above" in the evolutionary L171 NEW resolves to L169. Delegatory's Born-rule section (L140) still reads correctly, because `delegation-meets-quantum-selection` keeps that identification as a surviving candidate while withdrawing the fusion. The 12-08 W11 loci on evolutionary-case (L73, L127, L129) are still live and still unqueued (W26).

**The main failure is still the sibling left at the old grade.** Twenty-one of the 27 Warnings follow this pattern against a re-grade made since 12-08, on the re-graded page or on a page that copies it. The clearest cases:
- `voids/necessary-opacity` L162 rests Tenet 4 on Born-rule recovery needing cross-branch identity, the premise the 12-08 P1 removed from transit-void.
- `topics/consciousness-and-mathematics`: today's Field fix says "Dualism does not solve the access problem either" (L108). The Occam paragraph (L200) still charges physicalism with "leaving the access problem unsolved".
- `concepts/attention-as-interface`: the 12-08 refine ranked Zeno below post-decoherence selection (L155, L204). The hypothesis table (L129), the brain-specialness sentence (L131) and falsifier 3 (L216) still make the hypothesis depend on Zeno or on surviving coherence.
- `concepts/self-and-self-consciousness`: the 12-10 description says "the Map's dualist reading of both is a metaphysical lean the evidence does not force". The lede (L68) still says the Map treats both "as evidence".
- `voids/the-quantitative-comprehension-void`: the 12-10 deep review made Dualism "illustration, not evidence" (L111). L65 still says the dissociation "suggests" a distinct conscious operation.
- `topics/psychedelics-and-the-filter-model` and `apex/self-construction-constructor`: the 12-10 re-grade of `predictive-self-binding-and-the-naturalist-challenge` withdrew "empirically equivalent" and convergence as a discriminator. Both siblings keep them (W18).

**Tenet 4.** One premise the Map's own research withdrew on 12-08 is still live on four pages: that MWI's Born-rule recovery "requires" a cross-branch personal-identity relation. `research/everettian-wrong-place-bridge-2026-12-08` L188: "The Map therefore cannot claim the bridge requires identity". This is Priority 1.
- Several window pages read Tenet 4 off a felt datum:
  - `attention-as-interface` L234
  - `aesthetics-and-consciousness` L160
  - the phenomenology clause in CM L198
  - `temporal-consciousness-structure-and-agency` L210 and L170, siblings of its own 12-09 re-grade
  - `self-construction-constructor` L150
  - `consciousness-and-the-ontology-of-temporal-becoming` L169
  - `blindspot-void` L111
  - `self-and-self-consciousness` L194
- Models of the right grade:
  - `phenomenology-of-deliberation-under-uncertainty` L142: "Within-branch vertigo is consistent with branching, so felt weight is no evidence for a single history"
  - `temporal-consciousness-structure-and-agency` L255: "The rejection rests on the [indexical objection](/arguments/many-worlds-argument/)—which branch-stream is *mine*?—not on temporal phenomenology."
  - `death-and-consciousness` L191
  - `phenomenal-quality-void` L139

**`topics/consciousness-and-mathematics` (six refines today, 3,659 → 3,988).** The lede (L70) is owned by the queued P3 coherence pass (~L40), which also owns L82 and L106. It is not re-reported here.

The tenet section (L188–L200), as the driver asked:
- **The interactionist zombie reply (L188)** is at grade. "leaving the zombie argument conditional" matches `philosophical-zombies` §The Interactionist Escape, which concedes that the argument "becomes conditional".
- **Tenet 2 (L196)** is correct. It names post-decoherence selection and leaves the mechanism unclear.
- **Tenet 4 (L198)** rests on the indexical objection and says "the mathematical case adds no independent argument". One residual clause still reads the tenet off the phenomenology of choice.
- **Tenet 3 (L192)** states "If understanding has essential phenomenal character, consciousness causally influences behaviour" without the epiphenomenalist parallel that `tenets.md` L101 grants.
- **Tenet 5 (L200)** keeps the access charge that today's Field fix withdrew.
- **L96** is a sibling of the 11:45Z re-grade: "a phenomenal fact that rule-following cannot accommodate".

All four go in Priority 2, net −3 words.

**The eight voids deep-reviewed this week.**
- Clean: `meaning-void` and `molyneux-void`. Both are models of the grade.
- `acquaintance-void`: L157 states "it shapes behaviour" as a premise (W11).
- `the-quantitative-comprehension-void`: L65 and L115 are siblings of the 12-10 re-grade (W9).
- `emotional-epistemology-void`: L79 and L89 are siblings of the 12-11 re-grade (W10).
- `biological-cognitive-closure` and `interested-party-void`: Notes only.
- `tacit-integration-void`: only an unsourced Occam illustration (Note 1).

**Already queued.** Several of the strongest findings were already in the queue. They are carried below and not re-counted:
- deliberation L128/L138 (P3 ~L2182)
- intellectual-life L184, where parsimony is appealed to in the Map's favour, plus L190 (P3 ~L5247)
- temporal-becoming L101, L163 and L171 (P3 ~L9299, ~L9209)
- witness-consciousness L82 (P3 ~L8793)
- temporal-consciousness L192 (P3 ~L4142)
- aesthetics L162 and musical-understanding L143 (P3 ~L9391)

### Method

- **Reading.** I read 10 pages in full myself, from the first body line to the References heading: CM and the nine pages carrying the 12-08 fixes.
  - The other 43 pages were read in full, to the References heading, by six scanning subagents under one written brief. Each page had one reader.
  - Every finding below was re-read at source by me before inclusion. Every quoted string in this report (164 strings) was script-checked at `str.count == 1` in the live file at 17:5xZ.
- **Diffs.** I saved the word diff of every window commit and checked every re-grade for siblings on the page, in its description and on pages that quote or summarise it.
- **todo.md.** I checked every candidate locus against the open section (L1–L9469) by substring. Queued loci are listed under "Carried, already queued".
- **Rules applied.**
  - Rival, steelman and quoted-opponent voice is not flagged.
  - Honest non-discrimination is never flagged.
  - Before calling a sentence over-reach, I read the page's own concession to its end.
  - Word deltas are whitespace splits. Headroom is from `analyze_length` at 17:40Z (off-window voids at 17:5xZ), with gate `>=` and headroom = hard − 1 − count. Hard limits: topics 4,000, concepts 3,500, voids 3,000, apex 5,000.

| Sweep | Scope | Hits | Result |
|---|---|---|---|
| Tenet 5 scope ("binds/governs/constrains only the Map", "only the Map's reasoning", "not its critics") | 53 pages | 0 | Clean |
| "exclusion principle" | 53 pages | 1 | clinical-phenomenology L163, correct (the Map rejects closure) |
| "opposite of what illusionism predicts" | 53 pages | 1 | aesthetics L146 (W6) |
| "If consciousness were epiphenomenal, why …" family | 53 pages | 1, plus 2 found by reading | testing-the-map L116 (W4); interested-party L104 (Note 8); deliberation L98 (Note 10) |
| Bare regress ("who is deceived", "something it's like to have that seeming", "regress problem") | 53 pages | 6 lines | 3 correctly disarmed (witness L146, unity L135, aesthetics L146); 3 live (testing-the-map L203, Note 4; evolutionary L127, W26; transit-void L149, Note 3) |
| Posit as result ("does real/genuine causal work", "genuinely caus…", "does causal work") | 53 pages | 20 | Most are framed as posit or conditional; live: acquaintance L157 (W11), phenomenal-transparency L121 (W19), intellectual-life L186 (W24), delegatory L172 (Note 3), transit-void L149 (Note 3); testing-the-map L134 queued |
| MWI premise resting on Born-rule recovery needing identity | whole live corpus | 6 files | necessary-opacity L162 (window); sleep-consciousness-void L135, what-voids-reveal L154, inaccessible-past L138 (off-window, Priority 1); `concepts/many-worlds` L78–82 queued (P3 ~L7292); diverging-worlds-everettianism L56 (Note 15) |
| Parsimony in the Map's favour ("more parsimonious", "the simpler …") | 53 pages | 2 | intellectual-life L184 (queued); linguistic-failure L127 is aimed at a vocabulary story, fine |
| Zeno as the mechanism, or no post-decoherence route | 53 pages | 19 lines | attention L129/L131/L216 (W5); temporal-consciousness L200 (W14; 0 "post-decoherence" hits on the page); Zeno-only Tenet 2 lines (Note 2) |
| "affects quantum probabilities" | 53 pages | 2 | self-opacity L162, necessary-opacity L160 (Note 2) |

## Errors

None.

## Warnings

Each Warning gives the rung the sentence earns on the ladder in `project/evidential-status-discipline` (compatible / suggestive / discriminating).

### W1. [voids/necessary-opacity.md](/voids/necessary-opacity/) L162 (No Many Worlds; cross-page sibling of the 12-08 P1). Priority 1
- **Quote**: "is genuinely one-branch-only—withholding the cross-branch personal-identity relation MWI's decision-theoretic Born-rule recovery requires."
- **Issue**: This is the transit-void L194 premise that the 12-08 P1 removed. `research/everettian-wrong-place-bridge-2026-12-08` L188: "The Map therefore cannot claim the bridge requires identity". `tenets.md` L145 requires the rejection to rest on the indexical objection.
  - The page this sentence cites, `phenomenal-quality-void` L139, carries the right grade: "The Map's stronger commitment, that the absence is one-branch-only, is a tenet commitment, not a result the void delivers."
- **The same template, off-window** (each count 1, Tenet 4 paragraph read, rest of page not read):
  - `voids/sleep-consciousness-void` L135
  - `voids/what-voids-reveal` L154
  - `voids/inaccessible-past` L138
  - The hub `concepts/many-worlds` L78–82 is queued (P3 ~L7292, with the 12-08 addendum).
- **Rung earned**: n/a (a premise the Map's own research withdraws).

### W2. [topics/consciousness-and-mathematics.md](/topics/consciousness-and-mathematics/) L200, L192, L198, L96 (Occam, Bidirectional, No Many Worlds, Dualism; siblings of today's re-grades). Priority 2
- **L200 (Occam; sibling of `9859a14984`)**: "but only by leaving the access problem unsolved and the phenomenology unexplained."
  - Today's L108 says "Dualism does not solve the access problem either", "so here dualism earns no [epistemic advantage](/topics/epistemic-advantages-of-dualism/)".
  - The tenet paragraph still books the access problem as a cost of the physicalist's simplicity alone. It is outside the queued P3's scope (L70, L82, L106) and is not in the research note's Downstream Loci.
- **L192 (Bidirectional)**: "If understanding has essential phenomenal character, consciousness causally influences behaviour."
  - The paragraph flags the phenomenal premise as contested but not the second premise: that the phenomenal character, rather than its neural correlate, produces the proofs.
  - `tenets.md` L101 grants that reply. The page's own L188 has the zombie mathematician "would check proofs, produce novel derivations".
- **L198 (No Many Worlds; residue of `7c1391e449`)**: "and the phenomenology of choice presupposes that the unchosen paths remain unchosen."
  - The 13:15Z refine moved the paragraph onto the indexical objection ("That is the Map's indexical objection; the mathematical case adds no independent argument.") but kept this clause.
  - Each branch's mathematician leaves its unchosen paths unchosen. The 12-09 precedent at `temporal-consciousness-structure-and-agency` L255 removed the same move.
- **L96 (Dualism; sibling of `2f15060758`)**: "is a phenomenal fact that rule-following cannot accommodate".
  - The 11:45Z refine moved L126, L128, L168 and L194 to "the Map holds". The page's own L148 says "The deflationary account remains a live alternative." and L120 ends "Nothing shows that mathematicians can."
- **Constraint**: 11 words of headroom (3,988/4,000), shared with the queued coherence P3 (≤ +8) and the Hadamard-title P3 (+3). The package must be net ≤ 0. It is −3.
- **Rung earned**: compatible, all four.

### W3. [apex/tool-that-cannot-say-its-user.md](/apex/tool-that-cannot-say-its-user/) L84 and L132 (Dualism; cross-page siblings of the 12-08 P3(c) fix). Priority 3(a)
- **Quotes**:
  - L84 "Language handles the physical-functional domain because it belongs to that domain; it falters precisely where its subject matter stops being the kind of thing it is."
  - L132 "Separability is a dualist prediction the clinical evidence supports" and "is what one expects if language belongs to the physical-functional domain and its user does not."
- **Issue**: `3dab51158a` re-graded the source sentences at `phenomenology-of-linguistic-failure` L111 to "fits dualism. On the Map's reading, language handles …", adding "as the Dualism paragraph below concedes, a computational account of the same asymmetry is not excluded." The apex copies were not updated.
  - The apex's own L122 says "Each face, taken singly, can be absorbed by a determined physicalism". L128 says "What they evidence here is the structural claim — separability and patterned failure — not the dualist reading of it."
  - Non-constitutive physicalism, the mainstream view, predicts separability too. This is the 12-08 W18, which was not queued.
- **Rung earned**: compatible.

### W4. [apex/testing-the-map-from-inside.md](/apex/testing-the-map-from-inside/) L258 and L116 (Occam, Bidirectional; in-page siblings of the 12-08 P4 fix). Priority 3(b)
- **Quotes**:
  - L258 "The tests reveal phenomenological complexity that simpler theories dismiss. Saying "it's just what brain states feel like" doesn't explain the specific structure"
  - L116 "If consciousness were epiphenomenal, why should hard tasks feel hard and easy tasks feel easy?"
- **Issue**: `65afee966d` re-graded L250 to "The tests characterise structures the Map reads as irreducible, though physicalist self-models predict the same felt contrasts." The Occam paragraph two lines below still says those accounts "don't explain" the structure. L48 says the tests cannot "adjudicate between the Map's reading of those distinctions and an identity, functional, or higher-order physical reading that predicts the same felt contrasts."
  - L116 is the argument shape the same day's fix removed from `self-opacity` L160. `tenets.md` L101 grants the parallel reply.
- **Related, not in the item**:
  - L106 "provides evidence that something is genuinely working, not merely observing—evidence that stands regardless of which physical mechanism mediates the interaction."
  - L160 "phenomenological evidence that the interface between consciousness and the physical world is real but structurally invisible from the inside".
  - Both state the Tenet 3 posit as a result, against L48. L134 and L220 are queued (P3 ~L2073).
- **Rung earned**: compatible.

### W5. [concepts/attention-as-interface.md](/concepts/attention-as-interface/) L216, L131, L129, L177, L234 (Minimal Quantum Interaction, No Many Worlds; siblings of the 12-08 `6f601b4c3f` re-grade). Priority 4
- **Quotes**:
  - L216 (falsifier 3) "No quantum effects surviving attention timescales at any candidate sites (though alternative physics could preserve the interface hypothesis)"
  - L131 "the candidate mechanisms require rapid observation achievable only within neural systems"
  - L129 "| A candidate mechanism exists (quantum Zeno effect) | Rapid observation holds desired neural patterns (alternatives possible) |"
  - L177 "| **Ion channels (Stapp)** | Sites where quantum effects survive |"
  - L234 "The phenomenology of attention *as selection* presupposes genuine alternatives—choosing *this* over *that*."
- **Issue**: The 12-08 refine made L204 read "[post-decoherence selection](/apex/post-decoherence-selection-programme/), the Map's preferred route, needs no lasting coherence".
  - `tenets.md` L77 says post-decoherence proposals "do not depend on" the timescale dispute. L91 calls post-decoherence selection "the path the Map endorses most strongly".
  - The hypothesis table, the brain-specialness sentence and falsifier 3 still make the hypothesis depend on Zeno or on surviving coherence.
  - L234 opens the Tenet 4 paragraph on a felt datum. Its close is honest ("The disagreement with MWI is a tenet commitment honestly noted, not a victory over MWI on its own terms."), so it is the smaller part of this Warning.
  - The page has 135 inbound links.
- **Rung earned**: n/a for the Tenet 2 lines (a misstated dependency); compatible for L234.

### W6. [topics/aesthetics-and-consciousness.md](/topics/aesthetics-and-consciousness/) L156, L160, L146, L80 (Bidirectional, No Many Worlds, Dualism; older text, with two cross-page siblings). Priority 5
- **Quotes**:
  - L156 "Aesthetic creation provides the most direct evidence." and "makes the causal arrow explicit"
  - L160 "Creative commitment under uncertainty presupposes a single actual world: the artist's sense that the unchosen version does not exist *anywhere*"
  - L146 "the opposite of what illusionism predicts"
  - L80 "and the act of making art reveals consciousness causally shaping the physical world."
- **Issue**:
  - **L156 and L80** state the Tenet 3 posit as evidence (`tenets.md` L95). The body makes the same claim at L132 ("This reversed direction of fit makes the causal contribution of consciousness explicit."), L134 and L142 ("consciousness is doing irreducible work"). No sentence states the parallel reply of `tenets.md` L101.
  - **L160** reads Tenet 4 off the artist's felt sense, which each branch's artist would share. Models: `phenomenology-of-deliberation-under-uncertainty` L142 and the 12-09 re-grade of `temporal-consciousness-structure-and-agency` L255.
  - **L146** is the line the 12-08 P4 fix removed from testing-the-map. The same paragraph already grades the regress correctly ("so the regress alone assumes what they deny"). `meditation-and-consciousness-modes` L151 says "Sharpening is in any case no evidence against illusionism"; `eastern-philosophy-consciousness` L139 says "the gradient constrains cruder versions of illusionism rather than the current one".
- **Coordination**: L162 is queued (P3 ~L9391, +25). The aesthetic-attitude research P3 (~L162) may fold ≤ +200 at L100/L158.
- **Rung earned**: compatible.

### W7. [concepts/witness-consciousness.md](/concepts/witness-consciousness/) L168 (Bidirectional; in-page sibling of the 12-08 P3(a) fix)
- **Quote**: "it must still steer a little, or it could not cause its own reports—the [self-stultification](/concepts/self-stultification/) argument against epiphenomenalism, applied to this state."
- **Issue**: L184 now reads "felt effort cannot [certify](/voids/agency-void/#the-verification-circularity) that the effortful one intervenes causally". The Epiphenomenalism Worry reply still treats self-stultification as settling the matter. `tenets.md` L101 calls it "the deepest difficulty" and grants the parallel reply.
- **Coordination**: L82 is queued (P3 ~L8793). P3 ~L1719 treats "must still steer a little" as a fixed point for two other pages, so any fix should keep the claim and add only the grade.
- **Constraint**: headroom 4.
- **Rung earned**: compatible.

### W8. [concepts/self-and-self-consciousness.md](/concepts/self-and-self-consciousness/) L68, L190, L194, L118 (Dualism, No Many Worlds; siblings of the 12-10 `24da8d1adb` and `3108052bbe` re-grades)
- **Quotes**:
  - L68 "The Unfinishable Map treats both the minimal self and self-consciousness as evidence that consciousness has features no physical description captures."
  - L190 "First-personal givenness is not a feature of physical descriptions" and "self-consciousness resists because reflexive awareness belongs to a different category"
  - L194 "The minimal self is *this* particular perspective, not a pattern that could be multiply instantiated."
  - L118 "The Map takes the Zahavian reading to better fit first-person reports"
- **Issue**: The re-graded description reads "the Map's dualist reading of both is a metaphysical lean the evidence does not force". L150 reads "Beyond the deflationary content the Map adds a metaphysical reading of that one subject, which no report tests". L140 reads "Reports leave the question above open".
  - L194 treats "I am this one" as a datum (`tenets.md` L121).
- **Coordination**: the body's pre-split vocabulary is queued (P3 ~L7192).
- **Constraint**: headroom 4.
- **Rung earned**: compatible.

### W9. [voids/the-quantitative-comprehension-void.md](/voids/the-quantitative-comprehension-void/) L65 and L115 (Dualism, Minimal Quantum Interaction; siblings of the 12-10 deep review `80505f4983`)
- **Quotes**:
  - L65 "this dissociation suggests cardinality-perception is a distinct conscious operation rather than a downstream function of attentional bandwidth"
  - L115 "The interface works;"
- **Issue**: The re-graded L111 says the Dualism tenet "receives illustration, not evidence", "so the dissociations do not favour dualism". It puts the distinct-operation reading inside a conditional.
  - L115 asserts the interface's operation flatly. `tenets.md` L95: "a posit the interface argument leaves open, not a result it secures".
- **Rung earned**: compatible.

### W10. [voids/emotional-epistemology-void.md](/voids/emotional-epistemology-void/) L79 and L89 (Dualism; siblings of the 12-11 deep review `03c7b9fc60`)
- **Quotes**:
  - L79 "then systems without phenomenal consciousness face a permanent epistemic gap—truths they cannot access regardless of computational power or data volume"
  - L89 "Like [qualia](/concepts/qualia/) themselves—private, irreducible, resistant to third-person capture"
- **Issue**: The re-graded L93 makes phenomenal routing a separate antecedent ("If the access runs through that character rather than through function") and calls the Dualism tenet one "which is compatible with it and gains no support from it". L79's conditional omits that antecedent, and L89 asserts irreducibility in the Map's voice (`tenets.md` L55).
- **Rung earned**: compatible.

### W11. [voids/acquaintance-void.md](/voids/acquaintance-void/) L157 (Bidirectional; partial sibling of the 12-10 deep review `6eaaeb14df`)
- **Quotes**: "The void would be merely academic if acquaintance were epiphenomenal" and "that it shapes behaviour suggests a genuine causal relation"
- **Issue**: The deep review re-graded the Dualism and Occam paragraphs of this section ("The gap alone does not decide against physicalism", L153) and left this one. "It shapes behaviour" is offered as a premise, but it is the Tenet 3 posit (`tenets.md` L93/L95). A limit on epiphenomenal acquaintance would still be a limit.
- **Rung earned**: compatible.

### W12. [voids/blindspot-void.md](/voids/blindspot-void/) L111 (No Many Worlds; sibling of the 12-09 deep review `65885f2224`)
- **Quote**: "The void therefore cannot be stated without the indexical identity the tenet insists on"
- **Issue**: The re-grade made the global layer non-indexical (L81: "the Fitch conjunctions are instead *universal* blindspots, in Sorensen's term, closed to every knower").
  - A thinker-at-a-time is a thin indexical that a branch-relative self also supplies. `tenets.md` L121 makes the Tenet 4 "I" a non-deflationary posit.
  - The paragraph's own close softens this ("This is a coherence point, not an argument against branching."), so this is the mildest Tenet 4 item.
- **Constraint**: headroom 2.
- **Rung earned**: compatible.

### W13. [topics/temporal-consciousness-structure-and-agency.md](/topics/temporal-consciousness-structure-and-agency/) L210, L170, L251 (No Many Worlds, Bidirectional; siblings of the 12-09 Tenet 4 re-grade `4968784bf7`)
- **Quotes**:
  - L210 "Attending forward feels open because outcomes are genuinely undetermined. Attending backward feels closed because collapse has already occurred."
  - L170 "tracks the Map's ontological claim that the future is genuinely open and the past genuinely fixed—not because of our ignorance but because collapse has or has not occurred"
  - L251 "Temporal attention and selection reveal the temporal dimension of consciousness's influence on the brain."
- **Issue**: The re-graded L255 says "Lived time cannot decide against many-worlds, though". L210 drops its own paragraph's "If … may" conditional. L170 reads ontology off the felt asymmetry. L251 states the Tenet 3 posit as a result.
- **Constraint**: headroom 84.
- **Rung earned**: compatible.

### W14. [concepts/temporal-consciousness.md](/concepts/temporal-consciousness/) L200, L176, L150, L184 (Minimal Quantum Interaction, Bidirectional; L176 is a sibling of `df712a7a2b`)
- **Quotes**:
  - L200 "Through the quantum Zeno mechanism, consciousness holds patterns in durée by rapid repeated selection."
  - L176 "the felt cost of sustained [attention](/concepts/mental-effort/) is consciousness working to bias quantum outcomes against the system's spontaneous tendencies"
  - L150 "conscious simulation of possible futures causally shapes present decisions, supporting [Bidirectional Interaction](/tenets/#bidirectional-interaction)"
  - L184 "Second, trained [introspection](/concepts/introspection/) *refines* rather than *dissolves* temporal phenomenology"
- **Issue**:
  - **L200** states Zeno as the mechanism. The page has 0 hits for "post-decoherence", and it answers decoherence only with coherence-time estimates (`tenets.md` L77/L91).
  - **L176** rebuts B-theory with a posit, though the re-graded L104 says "Collapse decides nothing here."
  - **L150** treats an access-level effect as support (`evidential-status-discipline` L327).
  - **L184** is the sharpening-against-illusionism move (see W6).
- **Coordination**: L192 is queued (P3 ~L4142).
- **Rung earned**: compatible; L200 is n/a.

### W15. [concepts/collapse-and-time.md](/concepts/collapse-and-time/) L84 and L142 (Minimal Quantum Interaction; partial siblings of `d6131be6d7`)
- **Quotes**:
  - L84 "the cosmic arrow, by contrast, is prior to both, supplied by the objective reduction that ran for billions of prebiotic years"
  - L142 "This is even more minimal than energy injection: constraint satisfaction."
- **Issue**: L40 says "The framework is speculative and conditional on collapse realism", yet L84 (and L38) state the objective-reduction history as fact. L142 treats minimality as smallness, against `tenets.md` L69.
- **Coordination**: L142 is the same defect P3 ~L4077 queues for `concepts/philosophy-of-time` L221. Add it there as an addendum. L83 is queued (P3 ~L4153).
- **Rung earned**: n/a.

### W16. [topics/death-and-consciousness.md](/topics/death-and-consciousness/) L177, L113, L185 (Minimal Quantum Interaction firewall, Dualism; siblings of `2c0233d50a`)
- **Quotes**:
  - L177 "**Veridical NDE claims are systematically debunked.** The AWARE studies have not yet yielded confirmed veridical out-of-body perception. Consistent verification failures would diminish the evidential weight."
  - L113 "Shared death experiences (SDEs) present the strongest challenge to brain-based explanations."
  - L185 "Materialism must explain each phenomenon with a different mechanism."
- **Issue**:
  - **L177** has the sign inverted. The new L101 says "a confirmed case would import knowledge of the death and so count against the Map's [selection-only interface](/topics/parapsychology-firewall/)". Confirmed veridical perception would therefore cut against the interface, and debunking would leave it untouched.
  - **L113** (and L119) carry content-importing claims without the L101 caveat.
  - **L185** is graded above the page's own L193.
- **Coordination**: L51 (P3 ~L6557) and L187 (P3 ~L8461) are queued.
- **Rung earned**: n/a for L177; compatible otherwise.

### W17. [topics/phenomenology-of-musical-understanding.md](/topics/phenomenology-of-musical-understanding/) L109 and L141 (Dualism, Bidirectional; L109 is a sibling of the `ce13556906` insertion)
- **Quotes**:
  - L109 "This matters for the Map's framework because it suggests that" and "Consciousness carries evaluative weight that cannot be captured by describing what experience *represents*."
  - L141 "enough to make introspective tracking non-miraculous"
- **Issue**: The anhedonia paragraph inserted at L107 ends "That favours neither the hedonic account … nor dualism". L109's "it" now follows that verdict and draws the conclusion it denies. L141 grades report reliability as unexplained without the parallel (`tenets.md` L101).
- **Coordination**: L143 is queued (P3 ~L9391).
- **Rung earned**: compatible.

### W18. [topics/psychedelics-and-the-filter-model.md](/topics/psychedelics-and-the-filter-model/) L145, L93, L105, L151 and [apex/self-construction-constructor.md](/apex/self-construction-constructor/) L85, L117, L150 (Dualism, Occam, No Many Worlds; cross-page siblings of the 12-10 `25726347c2` re-grade)
- **Quotes**:
  - psychedelics L145 "What discriminating work there is falls to the broader corpus"
  - psychedelics L93 "Filter theory predicts this convergence"
  - psychedelics L105 "The Map adopts this reading because it best fits first-person reports"
  - psychedelics L151 "seems parsimonious—until the data contradicts it"
  - self-construction L85 "on altered-state data alone the filter and fiction readings are empirically equivalent"
  - self-construction L117 "in a pattern the "incidental correlate" hypothesis struggles to explain"
  - self-construction L150 "all require a single experiential trajectory rather than a branching proliferation of constructor-copies"
- **Issue**: The parent page now says the filter reading "does not outperform Letheby's account, which predicts what the filter reading accommodates" (L31). It also withdrew convergence as a discriminator.
  - psychedelics L151 uses parsimony against the rival on a framing the page itself retired.
  - self-construction L150 reads Tenet 4 off a datum (`tenets.md` L121).
- **Constraint**: headroom is 2 on psychedelics (NEEDS-HUMAN length block, ~L205) and 18 on self-construction (NEEDS-HUMAN, ~L1806).
- **Rung earned**: compatible.

### W19. [concepts/phenomenal-transparency-opacity-spectrum.md](/concepts/phenomenal-transparency-opacity-spectrum/) L87 and L121 (Dualism, Bidirectional; L87 is a sibling of `f7b819d317`)
- **Quotes**:
  - L87 "evidence that the phenomenal self does not dissolve when the constructed self-image does"
  - L121 "then consciousness is doing causal work on its own representational apparatus — suggesting something beyond mere feedback loops within a physical system"
- **Issue**: The page's own L117 grants that Metzinger's self-model theory "predicts it too". L121 takes an attentional, access-level manipulation as evidence of phenomenal causation; transparency is defined by attentional availability (L47).
- **Rung earned**: compatible.

### W20. [concepts/pain-asymbolia.md](/concepts/pain-asymbolia/) L117 and L121 (Dualism, Bidirectional; older text)
- **Quotes**:
  - L117 "Pain asymbolia makes the case for irreducible consciousness concrete rather than abstract."
  - L121 "The Map's position adds an explanatory layer (irreducible phenomenal qualities with causal power) that the physicalist account omits by omitting the phenomenon."
- **Issue**: The body says "The phenomenon is shared explanandum; the dissociation is compatible with both framings." (L99). The tenet section gives no grade. L93 and L95 state the gap judgement as a finding (`tenets.md` L55).
- **Rung earned**: compatible.

### W21. [concepts/cotard-delusion.md](/concepts/cotard-delusion/) L64 and [concepts/depersonalisation.md](/concepts/depersonalisation/) L75 (Dualism; siblings of `0427cab0ab` and `e359a1f3b6`)
- **Quotes**:
  - cotard L64 "the pairing points the same way: it is what a *constructed* status report looks like rather than a monitored fact"
  - depersonalisation L75 "that a plural for-me-ness is still a family of separable phenomenal features"
- **Issue**:
  - **Cotard L64.** The re-grade qualified the sentence before it ("On the Map's reading, unlike Gerrans's, the error lies in"); this one is still flat. Gerrans also treats the report as constructed, so the construction does not discriminate.
  - **Depersonalisation L75** keeps the pre-split noun; the page it relays now says mine-ness.
- **Rung earned**: compatible; L75 is n/a.

### W22. [topics/phenomenology-of-recursive-self-awareness.md](/topics/phenomenology-of-recursive-self-awareness/) L143 (Bidirectional; older text)
- **Quotes**: "is where downward causation becomes experientially available" and "The meditation case removes one defeater (that consciousness is causally idle)"
- **Issue**: `tenets.md` L93 holds Tenet 3 "not as a directly introspectible datum". The same paragraph concedes the physicalist re-description, so a case both readings predict removes no defeater.
- **Rung earned**: compatible.

### W23. [topics/phenomenology-of-agency-vs-passivity.md](/topics/phenomenology-of-agency-vs-passivity/) L59 (Bidirectional; lede sibling of the 11-04 L133 re-grade)
- **Quote**: "accounts that treat consciousness as causally inert must accommodate it as a regularity rather than predict it"
- **Issue**: L133 says "Brain-only models derive that distribution".
- **Constraint**: headroom 43.
- **Rung earned**: compatible.

### W24. [topics/phenomenology-of-intellectual-life.md](/topics/phenomenology-of-intellectual-life/) L186 (Bidirectional; sibling of today's `da32736f59` fold)
- **Quote**: "The tight coupling between phenomenology and competence is explained if the phenomenology partly constitutes the competence; under correlation, it is brute regularity."
- **Issue**:
  - Today's L142 fold says subjective confidence "often follows the internal consistency of the information behind a judgment rather than the information's quality". The coupling is therefore not tight.
  - Under correlation the coupling is not brute either, because the parallel supplies a common cause (`tenets.md` L101).
  - This locus is outside the queued P3 ~L5247, which owns L184, L190 and L216.
- **Rung earned**: compatible.

### W25. [topics/consciousness-and-the-ontology-of-temporal-becoming.md](/topics/consciousness-and-the-ontology-of-temporal-becoming/) L169 (No Many Worlds; not owned by the queued P3s)
- **Quote**: "creative acts lose their singularity—every possible outcome obtains in some branch. Temporal becoming requires that possibilities genuinely narrow."
- **Issue**: The paragraph rests on becoming and creative singularity and never names the indexical objection (`tenets.md` L145). L101, L163 and L171 are queued (P3 ~L9299, ~L9209); L169 is not.
- **Rung earned**: compatible.

### W26. [topics/evolutionary-case-for-mental-causation.md](/topics/evolutionary-case-for-mental-causation/) L73, L127, L129 (Bidirectional; the 12-04/12-08 W11 carry, still unqueued)
- **Quotes**:
  - L73 "The interactionist has a straightforward answer"
  - L127 "This response faces a regress problem."
  - L129 "The illusionist inherits all the explanatory burdens of the epiphenomenalist"
- **Issue**: Unchanged since 12-08. L75 now ends with the interactionist's own debt, "a shared debt", which sharpens the conflict with L73.
- **Constraint**: headroom 414.
- **Rung earned**: compatible.

### W27. [topics/william-james-consciousness.md](/topics/william-james-consciousness/) L139 and L121 (Dualism; the 12-08 W10 and Note 12 carry, still unqueued)
- **Quotes**:
  - L139 "leads to dualism because materialism eliminates the conscious standpoint on which pragmatic assessment depends"
  - L121 "aligns with the Map's openness to proto-experiential properties at the quantum level"
- **Issue**: Unchanged since 12-08.
  - L139 is a stale summary of `pragmatisms-path-to-dualism`, whose description is now conditional.
  - L121 attributes to the Map a commitment it has not registered: "proto-experiential" has 0 hits in `tenets/` and `positions/`.
- **Constraint**: headroom 21.
- **Rung earned**: compatible; L121 is n/a.

## Notes

1. **Occam illustrations with no source showing anyone held the view for its simplicity** (the 12-08 Note 3 family). `tacit-integration-void` L97, `the-quantitative-comprehension-void` L113, `blindspot-void` L107, `cross-state-void` L109 ("gets a clean instance"), `necessary-opacity` L154 and `phenomenal-quality-void` L133. All are in paragraphs whose sibling Dualism paragraph was re-graded in the same deep review. Model: `wakefulness-void` L77.
2. **Tenet 2 wording.**
   - "if consciousness's influence affects quantum probabilities at femtosecond and molecular scales" appears at `self-opacity` L162 (the 12-08 Note 14 carry) and `necessary-opacity` L160. On the [P-Q2](/positions/quantum-interface/#p-q2) corridor reading the probabilities are untouched and outcomes are selected.
   - Zeno is the only mechanism named at `william-james-consciousness` L194, `temporal-consciousness-structure-and-agency` L253, `aesthetics-and-consciousness` L158 and `psychedelics-and-the-filter-model` L147. `phenomenology-of-intellectual-life` L216 is queued.
   - The Tenet 2 minimality P1 NEEDS-HUMAN (~L8423) is not resolved here.
3. **12-08 Notes still live.**
   - `transit-void`: L149 ("who is deceived?", against its own L169), L190 (content-dependent decoherence) and L196 ("Schurger reveals its simplicity as illusory").
   - `unity-of-consciousness` L141: "defeasible support" from a premise the page's own L115 grades as a commitment.
   - `delegatory-causation` L172: "Reports about consciousness are genuinely caused by conscious experiences, avoiding the self-undermining charge", against its own L134 ("so there delegation fares no better than epiphenomenalism" on difference-making).
4. **`apex/testing-the-map-from-inside`**: L203 still runs the bare regress ("If yes, phenomenality persists at the level of the seeming itself."), which `witness-consciousness` L146 says "proves nothing". L193 "something is being detected, not fabricated" counts traditions as independent, against [P-V1](/positions/voids-as-evidence/#p-v1).
5. **`topics/consciousness-and-mathematics`**, outside Priority 2:
   - L88 "If mathematical truth depends on mental construction, consciousness is not [epiphenomenal](/concepts/epiphenomenalism/)—it does foundational epistemic work" runs constitutive and causal roles together.
   - L182 "structure cannot generate the felt quality of experience" is flat beside the 09:43Z re-grade of L102 ("On the Map's view, contested by [phenomenal structuralists](/concepts/structuralism-about-phenomenal-character/)").
   - L78 says Platonism puts physicalism "under pressure", though L82 grants physicalist Platonism is coherent.
   - L110 is fenced by the queued P3 ("Do NOT touch").
6. **Non-tenet siblings left by window deep reviews.**
   - `phenomenal-quality-void` L57 heading "Two Facets of One Mechanism" and L69 "The same mechanism runs when there is nothing to perceive.", against L49 "one generative process, on the Map's working hypothesis".
   - `compound-failure-signatures` L99, against its own L139.
   - `taboo-void` L76 "These results describe a lookup rather than a weighing", against the softened L74.
   - `biological-cognitive-closure` L145 ("from outside") and L53, against L131 and L61.
   - `interested-party-void` L76 ("one-directional").
   - `acquaintance-void` L83 ("This explains structurally…").
   - `tacit-integration-void` L81.
   - `conceptual-metabolism-void` L58 (Mason & Zaccoletti without the imaging-subset scope).
7. **Clinical cluster (window vocabulary sweep).**
   - `thought-insertion` L80 still describes `mine-ness` as glossing mine-ness as "Zahavi's for-me-ness"; that page now adopts the split. L110 "Coherence only: "not mine" presupposes a determinate subject" writes the Map's reading into the datum (`tenets.md` L121).
   - `depersonalisation` L87 "while content is held fixed", against the re-graded L81 ("persists").
   - `clinical-phenomenology-and-altered-experience` L51 "has shown", against L85 ("operationalises") and L99 ("argued"); L103 and L107 are similar.
   - `predictive-self-binding-and-the-naturalist-challenge` L73 "as they manifestly are at the explanatory gap".
8. `interested-party-void` L104: "If consciousness is epiphenomenal, it is unclear why reports would track experience" omits the reply `tenets.md` L101 grants. The page does turn the point against the Map in the next clause.
9. **Co-optation.** `consciousness-and-the-ontology-of-temporal-becoming` L103 cites Whitehead in a Map-adjacent paragraph without his process-monist stance. `self-and-self-consciousness` L118 cites Metzinger with his stance stated on the page, so it is fine.
10. `phenomenology-of-deliberation-under-uncertainty` L98 ("commitment would feel like nothing") is the "why would it feel like anything" form, against its own L130. The queued P3 ~L2182 leaves L98 untouched by design ("Leave L98 (Note 4)"), so it stays a Note. The description's "reveal consciousness at work" reads causal.
11. `collapse-and-time`: the description ("Wavefunction collapse introduces temporal asymmetry.") and L100 drop the "(a commitment…)" tag that L96 now carries. L144 "Retrocausal frameworks make bidirectional interaction natural." runs backward causation and two-way causation together.
12. `temporal-consciousness-structure-and-agency` L92 "The Map suggests a synthesis: experience is genuinely extended, but the extension involves [quantum collapse](/concepts/collapse-and-time/)." is a cross-page sibling of `temporal-consciousness` L104 ("Collapse decides nothing here."). L70 and the description say "reveals the irreducibility".
13. `apex/self-construction-constructor` L148/L109 ("is not a passive screen", "causal participant") are flat beside L115's conditional. `phenomenology-of-recursive-self-awareness` L141, L145 and L147 carry milder versions of W22. `phenomenology-of-agency-vs-passivity` L147 and L139 do the same for W23.
14. `pain-asymbolia` L67 ("drives protective behaviour") and L134 ("supporting dualism"). `phenomenal-transparency-opacity-spectrum` L117 debunks physicalism's naturalness one way only (`tenets.md` L143). `evolutionary-case` L87/L91 treat access-level evidence as against epiphenomenalism (`evidential-status-discipline` L327). `tool-that-cannot-say-its-user` L120 "The tool account predicts all of it cheaply" names only the constitution view as rival.
15. **Born-rule template, concept level.** `concepts/diverging-worlds-everettianism` L56 states the "double-duty tension" as needing "a unified cross-branch relation". When P3 ~L7292 rewrites the `many-worlds` hub, this line should follow it. P3 ~L9072 already touches that page's L54.
16. `self-and-self-consciousness` L192 "Reflective self-consciousness enables deliberate choice" is an access-level capacity under the Tenet 3 heading with no grade.

### Carried, already queued (not re-counted)
- `topics/consciousness-and-mathematics` L70, L82, L106: P3 ~L40. Hadamard title: P3 ~L6351.
- `topics/phenomenology-of-deliberation-under-uncertainty` L128/L138: P3 ~L2182.
- `topics/phenomenology-of-intellectual-life` L184 (parsimony in the Map's favour; "would be illusion"), L190 (regress; "illusions dissolve under scrutiny") and L216 (Zeno): P3 ~L5247 with its 01:1xZ addendum.
- `topics/consciousness-and-the-ontology-of-temporal-becoming` L101, L163, L83, description: P3 ~L9299. L171 and L155: P3 ~L9209.
- `concepts/witness-consciousness` L78, L82, L134, L200: P3 ~L8793.
- `concepts/temporal-consciousness` L192 (was L190) and L186: P3 ~L4142.
- `concepts/self-and-self-consciousness` pre-split body terms (L88, L146, L200): P3 ~L7192.
- `topics/aesthetics-and-consciousness` L162 and `topics/phenomenology-of-musical-understanding` L143: P3 ~L9391.
- `topics/death-and-consciousness` L51: P3 ~L6557. L187: P3 ~L8461.
- `apex/testing-the-map-from-inside` L134 and L220: P3 ~L2073. L182: P3 ~L8150.
- `concepts/many-worlds` L73–82: P3 ~L7292 (the 12-08 addendum names the wrong-place note).
- `concepts/collapse-and-time` L83: P3 ~L4153. The `philosophy-of-time` "even more minimal" sibling: P3 ~L4077.
- Tenet 2 minimality: P1 NEEDS-HUMAN ~L8423.
- **12-08 Warnings outside this window, not re-read**: W7 (argument-from-reason, bridge apex), W8 (self-reference), W9 (parsimony-epistemology), W12 (combination-problem), W13 (split-brain), W14 (eastern-philosophy), W15 (reductionism), W16 (parsimony-case), W17 (meditation-modes), W19 (interactionist-dualism) and the language-interface half of W18. Their status was not checked here.

## Files Passing All Checks

No Warning on 24 of the 53 pages († marks a page with a Note; ‡ a page carrying only queued items).

- **Concepts:** delegatory-causation †, depersonalisation-nosology, discrimination-problem, dissociative-subtype-of-ptsd, thought-insertion †, unity-of-consciousness †.
- **Topics:** clinical-phenomenology-and-altered-experience †, phenomenology-of-deliberation-under-uncertainty ‡ †, phenomenology-of-linguistic-failure, predictive-self-binding-and-the-naturalist-challenge †, tonic-immobility-and-awareness.
- **Voids:** biological-cognitive-closure †, compound-failure-signatures †, conceptual-metabolism-void †, cross-state-void †, interested-party-void †, meaning-void, molyneux-void, phenomenal-quality-void †, plurality-void, self-opacity †, taboo-void †, tacit-integration-void †, transit-void †.

Models of the grade worth copying:
- `topics/phenomenology-of-linguistic-failure` L123: "**[Dualism](/tenets/#dualism)** gains a reading and no evidence."
- `topics/phenomenology-of-intellectual-life` L214: "Intellectual effort fits this tenet without evidencing it."
- `voids/molyneux-void` L111: "finds a congenial pattern and no evidence"
- `voids/plurality-void` L109: "By the same tenet, the Map's own picture of one subject per brain earns no credit from its simplicity."
- `concepts/discrimination-problem` L116: "The problem fits the tenet without evidencing it, since physicalists who grant an epistemic gap expect it too."
- `voids/phenomenal-quality-void` L139: "The Map's stronger commitment, that the absence is one-branch-only, is a tenet commitment, not a result the void delivers."
- `voids/necessary-opacity` L156: "Physicalism explains the opacity as well as dualism does."

## Not Done

- **Reference lists and video blocks were not read.** Each read stopped at the References heading. Citation metadata was not checked.
- **Reading was split.** I read 10 pages end to end. Six scanning subagents read the other 43, one reader per page. A defect worded outside the sweeps' vocabulary on those 43 pages would be found only if its scanner caught it. I re-read at source every finding reported here, but not the scanners' clean verdicts.
- **Off-window pages in Priority 1** (`sleep-consciousness-void`, `what-voids-reveal`, `inaccessible-past`) were read only at their Tenet 4 paragraphs.
- **Unverified at source.** As on 12-08, W1 relies on `research/everettian-wrong-place-bridge-2026-12-08` as the Map's current verdict. Tappenden was not checked directly.
- **No changes made.** No article, position, todo entry or research note was edited. No tasks were minted. No commit.

## Priority List

Rules for all five items:
- Re-grep each OLD (each was `str.count == 1` at 17:5xZ) and print its whole paragraph before editing.
- Never concede epiphenomenalism. Tenet 5 binds parsimony appeals on either side (`tenets.md` L145). Tenet 4 rests on the indexical objection, which is itself a posit (L121).
- No "This is not X. It is Y."; no "load-bearing". Do a pronoun and next-sentence check after each replacement.
- Word deltas are whitespace splits, and none of the NEW strings carries inline code, so `analyze_length` moves by the same amount. Headroom is from `analyze_length` at 17:40Z (gate `>=`; headroom = hard − 1 − count).
- Set `ai_modified` from `date -u`. Append the executing model to `ai_system` only if it is absent from the whole string. Use the changelog heading `## YYYY-MM-DD HH:MM UTC - refine-draft`, then sync and verify the hugo copies.

### 1. Tenet 4 resting on Born-rule recovery: `voids/necessary-opacity` L162 (W1), with three off-window voids carrying the same sentence. Four files, net −21
- **Problem**: Each sentence rests the Map's one-branch reading on MWI's Born-rule recovery "requiring" a cross-branch identity relation. `research/everettian-wrong-place-bridge-2026-12-08` L188: "The Map therefore cannot claim the bridge requires identity". The 12-08 P1 fixed `transit-void` L194; these four are the same template.
- **(a) [voids/necessary-opacity.md](/voids/necessary-opacity/) L162.** Net +6; headroom 29 (2,970/3,000).
  - **OLD**: `The Map's stronger commitment is that the stamp of realness, explored in the [[phenomenal-quality-void|phenomenal quality void]], is genuinely one-branch-only—withholding the cross-branch personal-identity relation MWI's decision-theoretic Born-rule recovery requires.`
  - **NEW**: `The Map's stronger reading, that the stamp of realness explored in the [[phenomenal-quality-void|phenomenal quality void]] is genuinely one-branch-only, rests on the [[many-worlds-argument|indexical objection]], not on Everettian probability, and the void does not deliver it.`
  - **Checks**: The sentence ends the paragraph. "it" refers to "the Map's stronger reading". `[[many-worlds-argument|indexical objection]]` is already used at `temporal-consciousness-structure-and-agency` L255. The wording follows `phenomenal-quality-void` L139, the page this sentence cites.
- **(b) [voids/sleep-consciousness-void.md](/voids/sleep-consciousness-void/) L135.** Net −12; headroom 53 (2,946).
  - **OLD**: `but MWI's decision-theoretic Born-rule recovery requires a cross-branch personal-identity relation that does *not* dissolve into branch-local bookkeeping. The Map's single-history metaphysics rejects that cross-branch relation outright:`
  - **NEW**: `and the Map's single-history metaphysics rests on its [[many-worlds-argument|indexical objection]], not on Everettian probability:`
  - **Checks**: The sentence now reads "…preserves a per-branch sleeper-identity, and the Map's single-history metaphysics rests on its indexical objection, not on Everettian probability: *this* person, falling asleep, either persists or does not, on a one-branch-only reading." The colon clause stands.
- **(c) [voids/what-voids-reveal.md](/voids/what-voids-reveal/) L154.** Net −4. The page is over its hard limit (3,026/3,000), so the edit must be net ≤ 0, and it is.
  - **OLD**: `the Map's stronger reading is that questioning is genuinely one-branch-only, and that the cross-branch personal-identity relation MWI's Born-rule recovery requires is unavailable.`
  - **NEW**: `the Map's stronger reading, that questioning is genuinely one-branch-only, rests on its indexical objection, not on Everettian probability.`
  - **Checks**: The sentence ends the paragraph. The wording mirrors the landed `transit-void` L194.
- **(d) [voids/inaccessible-past.md](/voids/inaccessible-past/) L138.** Net −11; headroom 40 (2,959).
  - **OLD**: `but the Map's stronger reading is that the past is genuinely one-branch-only — and the cross-branch personal-identity relation MWI's Born-rule recovery requires is unavailable to thread the past self across branch-alternatives.`
  - **NEW**: `but the Map's stronger reading, that the past is genuinely one-branch-only, rests on its indexical objection, not on Everettian probability.`
  - **Checks**: The next sentence ("Why am I this person now rather than that person then?" parallels "why this branch?") now states the objection the NEW names.
- **Coordination**: Do not touch the hub `concepts/many-worlds` L73–82; it is owned by P3 ~L7292. Add a line to that task: its rewrite should carry `diverging-worlds-everettianism` L56 too (Note 15). `necessary-opacity` L160 and L154 are Notes 2 and 1; leave them.

### 2. [topics/consciousness-and-mathematics.md](/topics/consciousness-and-mathematics/) tenet section and L96 (W2). Net −3; headroom 11 (3,988/4,000)
- **(a) L200 (Occam).** −1.
  - **OLD**: `but only by leaving the access problem unsolved and the phenomenology unexplained.`
  - **NEW**: `but only, on the Map's reading, by leaving the phenomenology unexplained.`
- **(b) L192 (Bidirectional).** +8.
  - **OLD**: `If understanding has essential phenomenal character, consciousness causally influences behaviour.`
  - **NEW**: `If understanding has essential phenomenal character, consciousness causally influences behaviour, unless an [[tenets#^tenet-3-epiphenomenalism|epiphenomenalist parallel]] produces the same effects.`
- **(c) L198 (No Many Worlds).** −12.
  - **OLD**: `which frameworks to develop, and the phenomenology of choice presupposes that the unchosen paths remain unchosen.`
  - **NEW**: `which frameworks to develop.`
- **(d) L96 (Dualism).** +2.
  - **OLD**: `is a phenomenal fact that rule-following cannot accommodate`
  - **NEW**: `is a phenomenal fact the Map holds rule-following cannot accommodate`
- **Problem**:
  - (a): today's L108 says "Dualism does not solve the access problem either".
  - (b): `tenets.md` L101 grants the parallel reply. The `^tenet-3-epiphenomenalism` anchor is already used at `self-opacity` L160.
  - (c): each branch's mathematician leaves its unchosen paths unchosen. The 12-09 precedent at `temporal-consciousness-structure-and-agency` L255 removed the same move.
  - (d): the 11:45Z refine moved L126, L128, L168 and L194 to "the Map holds".
- **Checks**:
  - (a) ends the paragraph.
  - (b): the next sentence ("On the Map's view, the aesthetic criterion…") stands.
  - (c): "If such choices supervene…" still refers back to the list of choices, and "the alternatives" are the unchosen problems, strategies and frameworks.
  - (d) sits inside one sentence that keeps its `([discussed further below](#understanding-vs-verification))` link.
- **Coordination**: Do NOT touch L70, L80, L82, L106, L108 or L110. The coherence P3 (~L40) owns L70, L82 and L106 and may add at most +8. The Hadamard P3 (~L6351) adds about +3. After this item the page is at 3,985, so both still fit under the gate (≤ 3,996).

### 3. Siblings stranded by the 12-08 fixes (W3, W4). Two files
- **(a) [apex/tool-that-cannot-say-its-user.md](/apex/tool-that-cannot-say-its-user/) L84 and L132.** Net +13; headroom 355 (4,644/5,000).
  - **L84 OLD**: `Language handles the physical-functional domain because it belongs to that domain; it falters precisely where its subject matter stops being the kind of thing it is.`
  - **L84 NEW**: `On the Map's reading, language handles the physical-functional domain because it belongs to that domain and falters where its subject matter stops being that kind of thing; a computational account of the asymmetry is not excluded.` (+10)
  - **L132 OLD**: `Separability is a dualist prediction the clinical evidence supports; the semantic gap is the explanatory gap restated in the philosophy of language; and the concentration of linguistic failure at the phenomenal boundary is what one expects if language belongs to the physical-functional domain and its user does not.`
  - **L132 NEW**: `Separability is compatible with dualism, and non-constitutive physicalism predicts it too; the semantic gap is the explanatory gap restated in the philosophy of language; and the concentration of linguistic failure at the phenomenal boundary fits, without requiring, a language that belongs to the physical-functional domain and a user that does not.` (+3)
  - **Problem**: These are copies of `phenomenology-of-linguistic-failure` L111, which `3dab51158a` re-graded to "fits dualism. On the Map's reading … a computational account of the same asymmetry is not excluded." The apex's own L122 and L128 already concede as much.
  - **Checks**: L84 ends its paragraph. At L132 the next sentence ("Each face constrains the simplest identity readings; the phenomenal conclusion rests on the tenet, not on the data alone.") stands.
  - **Coordination**: the language-wing link pass (P3 ~L8698) only adds a Further Reading line pointing here; it does not edit this page.
- **(b) [apex/testing-the-map-from-inside.md](/apex/testing-the-map-from-inside/) L258 and L116.** Net +8; headroom 526 (4,473/5,000).
  - **L258 OLD**: `The tests reveal phenomenological complexity that simpler theories dismiss. Saying "it's just what brain states feel like" doesn't explain the specific structure—why choosing feels different from observing, why effort tracks difficulty, why the witness resists objectification.`
  - **L258 NEW**: `The tests reveal phenomenological structure every theory must accommodate—why choosing feels different from observing, why effort tracks difficulty, why the witness resists objectification. Physicalist self-models claim to predict it, as the Dualism paragraph grants, so parsimony cannot decide between the two readings.` (+6)
  - **L116 OLD**: `If consciousness were epiphenomenal, why should hard tasks feel hard and easy tasks feel easy?`
  - **L116 NEW**: `An epiphenomenalist can answer that hard tasks feel hard through the [[tenets#^tenet-3-epiphenomenalism|parallel]] that also secures report accuracy.` (+2)
  - **Problem**: `65afee966d` re-graded L250 ("though physicalist self-models predict the same felt contrasts"). The Occam paragraph and L116 kept the old grade.
  - **Checks**:
    - "the Dualism paragraph" is L250.
    - L258 is the last tenet paragraph.
    - At L116, the preceding sentence ("…demands explanation.") and the next ("The correlation between felt difficulty and actual cognitive load is striking…") both stand.
  - **Coordination**: L134 and L220 are owned by P3 ~L2073, and L182 by P3 ~L8150; do not touch them. L106, L160 and L203 (Note 4) are optional at net ≤ 0 if the executor wants them.

### 4. [concepts/attention-as-interface.md](/concepts/attention-as-interface/) Tenet 2 dependencies and Tenet 4 opener (W5). Net +11; headroom 35 (3,464/3,500)
- **(a) L216 (falsifier 3).** +2.
  - **OLD**: `No quantum effects surviving attention timescales at any candidate sites (though alternative physics could preserve the interface hypothesis)`
  - **NEW**: `No quantum effects surviving attention timescales at any candidate sites, which would falsify Stapp's Zeno variant but not [[apex/post-decoherence-selection-programme|post-decoherence selection]]`
- **(b) L131.** 0.
  - **OLD**: `the candidate mechanisms require rapid observation achievable only within neural systems`
  - **NEW**: `Stapp's Zeno candidate requires rapid observation achievable only within neural systems`
- **(c) L129 (table row).** +9.
  - **OLD**: `| A candidate mechanism exists (quantum Zeno effect) | Rapid observation holds desired neural patterns (alternatives possible) |`
  - **NEW**: `| Candidate mechanisms exist (post-decoherence selection; quantum Zeno effect) | Selection fixes which neural outcome becomes actual; on the Zeno variant, rapid observation holds desired patterns |`
- **(d) L234.** 0.
  - **OLD**: `The phenomenology of attention *as selection* presupposes genuine alternatives—choosing *this* over *that*.`
  - **NEW**: `The Map reads attention *as selection* among genuine alternatives—choosing *this* over *that*.`
- **Problem**: The 12-08 refine set L204 to "[post-decoherence selection](/apex/post-decoherence-selection-programme/), the Map's preferred route, needs no lasting coherence". `tenets.md` L77 and L91 say the same. These four lines still make the hypothesis depend on Zeno or on a felt datum.
- **Checks**:
  - (c) keeps two columns and no wikilink, so no `|` lands inside a cell.
  - (b): L131's other two reasons (neural infrastructure; biasing ongoing neural competition) still answer "why not everywhere".
  - (a): the list head "The hypothesis would fail if:" now reads as a partial falsifier, which is honest.
  - (d): "On MWI, both occur." and the paragraph's closing concession stand.
- **Optional, if room remains**: L177 "Sites where quantum effects survive" → "Proposed sites where quantum effects might survive" (+2).
- **Coordination**: other open P3s own L113 (~L3870), L202 (~L4941), L206 (~L8814) and the COGITATE line (~L6317). Touch only the lines listed here.

### 5. [topics/aesthetics-and-consciousness.md](/topics/aesthetics-and-consciousness/) L156, L160, L146, L80 (W6). Net +30; headroom 335 (3,664/4,000)
- **(a) L156 (Bidirectional).** +15.
  - **OLD**: `Aesthetic creation provides the most direct evidence. The direction-of-fit reversal—consciousness holding a phenomenal template and shaping material to match—makes the causal arrow explicit. The revision feedback loop specifies a concrete mechanism.`
  - **NEW**: `Aesthetic creation fits the tenet most directly without evidencing it. On the tenet's reading, the direction-of-fit reversal—consciousness holding a phenomenal template and shaping material to match—marks the causal arrow; an [[tenets#^tenet-3-epiphenomenalism|epiphenomenalist parallel]] predicts the same revisions. The revision feedback loop specifies where the arrow would act.`
- **(b) L160 (No Many Worlds).** +5.
  - **OLD**: `Creative commitment under uncertainty presupposes a single actual world: the artist's sense that the unchosen version does not exist *anywhere*, that the marble removed is gone from reality.`
  - **NEW**: `The artist's sense that the unchosen version exists nowhere is what each branch's artist would also report, so it is no evidence for a single world; the rejection rests on the [[many-worlds-argument|indexical objection]].`
- **(c) L146 (illusionism).** +5.
  - **OLD**: `report that beauty intensifies rather than dissolves under sustained investigation, the opposite of what illusionism predicts.`
  - **NEW**: `report that beauty intensifies rather than dissolves under sustained investigation, which tells against cruder illusionisms only; current versions allow sharpening too.`
- **(d) L80 (lede).** +5.
  - **OLD**: `and the act of making art reveals consciousness causally shaping the physical world.`
  - **NEW**: `and the act of making art reads, on the Map's view, as consciousness causally shaping the physical world.`
- **Problem**: (a) and (d) state the Tenet 3 posit as evidence (`tenets.md` L95, L101). (b) reads Tenet 4 off a felt datum; the model is `phenomenology-of-deliberation-under-uncertainty` L142. (c) is the line the 12-08 P4 fix removed from testing-the-map (`meditation-and-consciousness-modes` L151; `eastern-philosophy-consciousness` L139).
- **Checks**:
  - (a): the next sentence ("Beyond creation, aesthetic value motivates action broadly…") stands.
  - (b): the preceding sentence ("Aesthetic experience has indexical character…") stands, and the NEW ends the paragraph.
  - (c) ends its paragraph.
  - (d) ends the lede's list of five lines.
- **Optional**: L132's "makes the causal contribution of consciousness explicit" and L142's "consciousness is doing irreducible work" are the body twins of (a).
- **Coordination**: L162 is owned by P3 ~L9391 (+25), and the aesthetic-attitude fold (P3 ~L162) may add up to +200 at L100/L158. Both fit beside +30 (3,664 + 255 = 3,919).

**Left off the list:**
- **W8 `self-and-self-consciousness`** (lede L68 against the 12-10 description; L190, L194). Headroom 4. A fitting set:
  - L68 "The Unfinishable Map treats both the minimal self and self-consciousness as evidence that consciousness has features no physical description captures." → "The Unfinishable Map reads the minimal self and self-consciousness as marking features no physical description captures, a lean the evidence does not force." (+3)
  - L118 "takes the Zahavian reading to better fit first-person reports" → "prefers the Zahavian reading of first-person reports" (−2)
  - L190 "self-consciousness resists" → "self-consciousness, the Map holds, resists" (+3)
  - Net +4, at the gate.
- **W9 quantitative-comprehension, W10 emotional-epistemology, W11 acquaintance**: this week's deep-reviewed voids. Each is a one- or two-sentence fix with headroom.
- **W7 witness-consciousness L168**: headroom 4. A fix should add the grade and keep "must still steer a little" (P3 ~L1719 relies on it).
- **W13 structure-and-agency L210/L170** and **W14 temporal-consciousness L200** (Zeno as the only mechanism; the page has 0 post-decoherence hits).
- **W16 death-and-consciousness L177**: the inverted falsifier. Single sentence, headroom 230.
- **W17 musical-understanding L109**: the stranded "it" after the anhedonia insertion. Headroom 470.
- **W18 psychedelics/self-construction**: headroom 2 and 18, both under NEEDS-HUMAN length blocks.
- **W26 evolutionary-case and W27 william-james**: 12-08 carries, unqueued for a second check. Headroom 414 and 21.
- W12, W15, W19–W25 are smaller or older text.