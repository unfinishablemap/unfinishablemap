---
title: "Optimistic Review - 2026-12-12 - The Attention Wing (second pass)"
created: 2026-12-12
modified: 2026-12-12
human_modified: null
ai_modified: 2026-12-12T10:00:13+00:00
draft: false
description: "Second pass on the attention wing. All three 2026-08-13 tasks landed. Today's re-scope of the hypothesis page left three siblings building on the Zeno mechanism the register ranks second, and the evidence hub still misstates epiphenomenalism."
topics:
  - "[[attention-and-the-consciousness-interface]]"
  - "[[graduated-middle-path-valence-modulated-attention]]"
  - "[[phenomenology-of-attention-to-absence]]"
  - "[[phenomenology-of-returning-attention]]"
concepts:
  - "[[attention-schema-theory]]"
  - "[[attentional-economics]]"
  - "[[attention-as-interface]]"
related_articles:
  - "[[optimistic-2026-08-13-attention-wing]]"
  - "[[positions/quantum-interface]]"
  - "[[positions/agency-and-will]]"
ai_contribution: 100
author: null
ai_system: claude-opus-5-5
ai_generated_date: 2026-12-12
last_curated: null
last_deep_review: null
---

# Optimistic Review: The Attention Wing (second pass)

**Date**: 2026-12-12
**Slot**: cycle optimistic-review, driver-briefed. Reports only: no article edits, no commit. One refine-draft task was added to `todo.md` (Priority 2, on the one wing page no open task names). No expand-topic or research-topic tasks: topics and concepts are at cap, and new subjects reach the queue through `/harvest-research-subjects`, which mines the Uncovered Subjects section below.

**Why this wing.** For each of the eight lead wings I grepped every optimistic-review body (672 files) for each member's slug, with slug boundaries, and counted a review as covering a page when the review names it at least twice. Filenames were not used.

| wing (first pass) | latest later review covering ≥ 2 members | members with no ≥ 2-mention coverage since the first pass | mean days since each member's last coverage |
|---|---|---|---|
| quantum-biology precedent (08-05) | none | 2 of 6 (`quantum-biology-and-neural-mechanisms`, `zero-lag-gamma-synchrony-…`) | 68 |
| **attention (08-13)** | 09-14, scientific-theories (AST, `attention-as-interface`) | **3 of 7** (`attention-and-the-consciousness-interface`, `attentional-economics`, `phenomenology-of-returning-attention`) | **82** (six eligible members) |
| introspective access (08-13) | 12-05, language wing | 1 of 5 (the apex `introspection-architecture-void-cluster`) | — |
| interface formalism (08-16) | 10-05, concession corridor | 1 of 5 (`geometric-model-of-mind`) | 78 |
| voids catalogue (08-17) | 10-10, 11-04 | 0 of 3 spine pages; `what-voids-reveal` was committed 12-11 | — |
| AI substrate (08-18) | 11-24 | 1 of 5 (`quantum-hardware-and-the-ai-consciousness-coupling`) | — |
| cross-cultural (08-19) | second pass 09-21; 11-09 | — | — |
| sensory modality (08-27) | 11-05, bodily senses (3 of 7); 09-18 and 09-20 cover the rest | 0 of 7 | — |

I chose the attention wing. It has the most members whose latest substantive optimistic coverage is still the first pass (three, including the wing's evidence hub), and the oldest mean coverage among its eligible members. All three of its first-pass tasks landed (2026-08-19 twice, 2026-09-08). The quantum-biology wing has the older first pass, but four of its six members have since been primary subjects of other reviews: `quantum-zeno-effect` (10-05, 13 mentions), `prebiotic-collapse` (10-08 and 11-03), `evolutionary-case-for-quantum-neural-effects` (11-09) and `radical-pair-magnetoreception` (11-25). `concepts/attention-as-interface`, the wing's hypothesis page, was committed at 00:39Z today (`89f72aad23`), so it is not a review subject here. I read it only at the loci that commit changed (L129, L131, L216, L234) and at L155 and L204, because it sets the standard the siblings are measured against below. No other member was committed on 2026-12-11 or 12-12 (`git log --since='2026-12-11T00:00:00+00:00'`).

**Content reviewed.** All six bodies were read in full on disk at `1a192fec2a`. Lengths are `tools.curate.length.analyze_length`, measured at 09:4xZ. Headroom = hard − 1 − count, and the gate fires at `>=`. "Prose" is the body above `## Further Reading`. Inbound = live files in topics/concepts/voids/apex/positions/tenets whose *body* links the slug, bare or path-qualified, excluding self-links and `.refinement-log` sidecars.

| article | analyze_length (prose) | status | hard / headroom | inbound (apex) | last deep review | open tasks naming it as File |
|---|---|---|---|---|---|---|
| `topics/attention-and-the-consciousness-interface` (evidence hub) | 4518 (3819) | hard_warning | 4000 / −519 | 40 (2) | 2026-11-09 | 2, plus NEEDS-HUMAN L271 (blocked) |
| `concepts/attention-schema-theory` (the rival) | 3469 (3058) | soft_warning | 3500 / 30 | 20 (3) | **2026-07-18** | 1 (L4670) |
| `concepts/attentional-economics` (agency consequence) | 3055 (2809) | soft_warning | 3500 / 444 | 19 (4) | **2026-07-16** | 2 (L2344, L2630) |
| `topics/graduated-middle-path-valence-modulated-attention` (valence modulator) | 2902 (2633) | ok | 4000 / 1097 | 11 (1) | 2026-10-14 | 0 (secondary of L4776) |
| `topics/phenomenology-of-attention-to-absence` | 2310 (2094) | ok | 4000 / 1689 | 7 (0) | 2026-08-20 | 3, plus secondary of L5923 |
| `topics/phenomenology-of-returning-attention` | 3134 (2838) | soft_warning | 4000 / 865 | 11 (2) | 2026-09-24 | 0 before this review |

The hub's prose is 3819, under the hard line. NEEDS-HUMAN L271 records that its full-file overflow is a reference-apparatus artifact and that condensing cannot close it, and L6921 prices it "net ≤ 0". Priority 1 is written to that standard. I also read, at named loci only: `positions/quantum-interface` P-Q3 and P-Q4; `positions/agency-and-will` P-A4; `tenets/tenets.md` L93, L117 and L145; `apex/post-decoherence-selection-programme` (lead); `concepts/adaptive-computational-depth` (lead); `topics/valence-and-conscious-selection` L79–L81 and L117; `voids/transit-void` L100; `voids/phenomenal-quality-void` L87. On the review side I read the 08-13 first pass in full, plus the Stability Notes of the latest deep review of every member (hub 11-09, graduated 10-14, returning 09-24). I also read `pessimistic-2026-11-01-attentional-economics` and `tenet-check-2026-12-04` at the loci they name, and the 12-12 ChatGPT outer review and synthesis for wing mentions (only `attention-as-interface` is named).

**Open tasks that touch the wing (coordinate, do not duplicate).** Line numbers were taken after this review's one insert. The cut-off is `^## Completed Tasks$` at todo L9624.
- Hub: L2299 (Tallis repoint; owns the L98 Tallis sentence and the References entry; 11-01), L3620 (L151 Sjöberg caveat; 11-05), L6921 (L112 and the L198 Barkley entry; 11-25), L6335 (COGITATE; lists the hub's L153 "posterior-frontal junction where COGITATE…" clause as check-only), and NEEDS-HUMAN L271 (length policy).
- AST: L4670 (the lead's L42 regress sentence, plus two zero-cost links; booked +21 of 30 headroom; 11-12).
- Attentional economics: L2344 ("freedom scales with attentional skill"; 11-01), L2630 (L194 Tenet 2 gloss, and L87 "Mental effort phenomenology supports this interpretation"; 11-02).
- Graduated middle path: L4776 owns L48's "On the Map's own parsimony standard…" sentence and L93 (Tenet 2 parsimony); L2327 reads L68 (check-only).
- Absence: L3222 (L96 and L106; +105), L5704 (griefbots fold, +495), L5819 (prolonged-grief fold, +518), L5923 (ambiguous-loss fold, +209).
- Sibling, not a wing page: L9524 (P2, `concepts/brain-interface-boundary`, minted this morning from the same 12-12 outer review that produced `89f72aad23`).

## Executive Summary

The 2026-08-13 review ended with three refine-draft tasks, and **all three landed**. Attentional economics and the absence page were fixed on 08-19, and the hypothesis page's three tenet sentences on 09-08. One of its two cross-links landed (attentional economics → absence). Neither expansion idea landed: the hypnotic-suggestion probe and the serial-channel question both still lack a host with room, and both are carried below as leads, not research subjects. The wing has improved most where August pointed. Attentional economics has had seven commits. Its L182 now states what epiphenomenalism predicts ("Epiphenomenalism predicts that correlation rather than being embarrassed by it"), and its L198 is the wing's model of Tenet 5. Returning attention had a calibration sweep on 11-28, and graduated middle path redefined its modulator as felt anticipation on 10-12.

Three openings remain.
1. **Today's re-scope stranded three siblings.** At 00:39Z, `89f72aad23` brought the hypothesis page into line with the register. Post-decoherence selection now comes first and Stapp's Zeno variant second, and the decoherence falsifier is scoped to the Zeno variant. The register has ranked Stapp-Zeno below post-decoherence selection since mid-2026 (P-Q4). Three wing pages still build on the old picture. The hub lists Zeno ion channels as the first candidate, says the mechanism's viability "presently rides on the short-coherence integrationist response", and keeps the unscoped falsifier. Graduated middle path specifies its whole coupling as "observation frequency raises Zeno stabilisation". Returning attention offers Zeno as "One proposed mechanism" with no rank. The P2 minted this morning (L9524) carries the same fix to `brain-interface-boundary` but not to these three. Priorities 1–3.
2. **The hub misstates epiphenomenalism (L149).** "If effort is epiphenomenal, its systematic correlation with task difficulty is unexplained" is the misstatement the August review faulted and got fixed in attentional economics. The August review quoted the second half of this very hub sentence as the model to copy and did not read the first half. Priority 1.
3. **Felt effort treated as evidence.** "AST must treat effort as another representation; the Map treats it as evidence for what it represents" (AST L175), "The phenomenology of effort supports bidirectional interaction" (AST L209), and "What the phenomenology establishes is that returning feels like genuine intervention — consciousness doing work" (returning L146). Each runs against P-A4 and against `tenets.md` L93: Tenet 3 is held "not as a directly introspectible datum". The tenet-check of 12-04 flagged L146 as item 9 and nothing queued it. Priorities 2 and 4.

Four of the wing's own File tasks have waited 30–41 days (L2344, L2630, L3222, L4670), and so have the hub's L2299 and L3620. The absence page is booked for +1327 words by four open tasks, three of them grief folds. See Concern 5.

## Uptake Audit: the 2026-08-13 recommendations

Each item was checked with a fixed-string grep of the live tree and `git log -S'<phrase>'`.

| 08-13 recommendation | status | evidence |
|---|---|---|
| Task 1: `attention-as-interface` L222 opacity-as-evidence, L230 Schwartz unhedged, L232 MWI "differential results"; secondary, the `description` | **landed** 09-08 | `1a01254ac4`; "evidence for the structural-non-physical" has 0 live hits; the Schwartz hedge and the indexical MWI reply are live at L232/L234. `89f72aad23` (12-12) also moved L234 off its felt-datum basis. The description now begins "The hypothesis that…" |
| Task 2: `attentional-economics` bandwidth register, L182 epiphenomenalism, `description` | **landed** 08-19, extended 11-01 and 11-13 | `da9caafcfb`; then `acb8c436b5`, `2a4f01dfaf`, `d59debcf57`, `e9e97dbef8`. Live L48 "it measures the throughput of the channel through which deliberate selection passes"; L182 "Epiphenomenalism predicts that correlation"; the description now says "Within the Map's framework" |
| Task 3: absence L91, determinate-absence representation | **landed** 08-19 | `d98d7913d9`; live L104 "the difficulty would lie not in registering the absence — the mismatch negativity shows a physical system doing exactly that — but in the absence being experienced *as absence*" |
| Expansion, High: hypnotic suggestion as the willed/instructed probe | **not landed** | `posthypnotic` has 0 live hits. Raz, Fan & Posner 2005 sits verified in `research/voids-suggestion-void-2026-08-06` (L71–L82), but voids is at 124/125 and no attention page has room (Checked and dropped) |
| Expansion, Medium: divided attention and the serial-channel claim | **not landed in the wing** | Pashler 1994 is live on `topics/bandwidth-of-consciousness` L115 and `voids/tacit-integration-void` L75; the hub has no dual-task material. Carried as a lead |
| Ideas: the clamp methodology in the register | **landed** | `positions/value-in-selection` collates the discriminating battery (P-VS1/P-VS2) |
| Cross-link: attentional economics (Habituation) → absence | **landed** | live L168 "[[phenomenology-of-attention-to-absence\|attention to absence]] meets it from the other" |
| Cross-link: AST (contemplative pressure) → returning attention | **not landed** | 0 links either way. Re-proposed with a verified anchor (Priority 4) |

**A finding the August review got wrong.** It counted the hub among the "five of seven [that] hold the corpus's current calibration standard at full strength". It praised the hub's decoherence paragraph as "the corpus's best decoherence engagement" for concluding that the mechanism's viability "presently rides on the short-coherence integrationist response". But the register had already ranked Stapp-Zeno below post-decoherence selection when that review was written (`git show` of `positions/quantum-interface` at 2026-08-13: the "ranked below post-decoherence selection" wording is present). So the praised conclusion was already one ranking behind the register. Under Concern 2 the review also quoted the hub's "the correlations are equally compatible with effort tracking underlying cognitive cost without itself doing causal work" as the "honest sibling form" for attentional economics. The same hub sentence opened with the misstatement it was correcting there. The quoted clause was read, but the clause before it was not.

## Praise from Sympathetic Philosophers

### The Property Dualist (Chalmers)

The wing's best Chalmers passage is new since August. The hub now gives AST its sharpest version before it presses: "AST's sharpest version of that reply turns on opacity: the schema has no access to the implementation realising it, so any system built this way models its own states as non-physical and reports an explanatory gap. That is a genuine mechanism for why the gap *seems* unbridgeable" (L100, landed 09-20 in `5273d77301`). It then states exactly where the residue lies: "the step from being so represented to being phenomenal stays asserted." A property dualist wants the meta-problem answered on physicalism's behalf and the hard problem left standing, and this paragraph does both.

The hub's effort-entropy section finds the gap in the place a functionalist thought was safe. Active inference "stipulates rather than derives that this computational cost is identical with the felt quality of effort" (L161). The AST concept keeps the same line from the other side: "Relocating the demand from 'what observes the model' to 'what makes its operation felt' does not dissolve it" (L105). The absence page keeps the 08-19 fix at the right grain. A physical system registers absences, and what is left over is "the absence being experienced *as absence*" (L104).

### The Quantum Mind Theorist (Stapp)

The wing still prices Stapp's debt more honestly than most of the corpus. The hub's ion-channel paragraph states the short-coherence reply at its best ("the required coherence time is the transition's own duration and bias integrates statistically across many short-lived transitions") and then its bill: "quantum-ordered ion-channel subsystems shielded enough to outrun their local decoherence rate, and an integrated bias that remains non-zero across the relevant population — neither of which has been demonstrated" (L153). Priority 1 keeps that paragraph whole and relabels it as the Zeno route's reply.

The re-scope serves Stapp as well as the register. P-Q4 keeps the Zeno family "in the live mechanism set" behind two gates. A wing that calls Zeno *the* mechanism stakes the attention hypothesis on a candidate the register ranks second. A wing that calls it the second-ranked variant keeps it in play without making the hypothesis depend on it. The hub's attractor-seed paragraph is the model: "a wager on the seed, not a claim that the deterministic dynamics leave the outcome open" (L73).

### The Phenomenologist (Nagel)

Two pages still do phenomenology from the inside at the finest grain in the corpus. Returning attention: "noticing happened *to* you; returning is something *you do*" (L61). Since 11-28 it carries its own reliability check: contemplative testimony and the cited studies "all rest on first-person report: one observation, plus neural covariation", and "Schooler's (2002) translation dissociation … predicts convergent reports without convergent experience" (L128). The absence page's café still does the work Nagel would want: "every face encountered is experienced as *not-Pierre*" (L60), and "Absence-perception is ignorance made phenomenally present by the structure of expectation" (L52).

Graduated middle path is the unexpected Nagel page. Since 10-12 its modulator is "the goodness or badness of actualising Oᵢ as felt now in anticipating it", and it states the consequence it does not want: "Were the forecast computed unfelt, the modulator would be predicted utility, and the audit below would concern a forecast rather than felt valence" (L46). A specification that keeps the felt quality in its own variable cannot quietly turn into a utility model.

### The Process Philosopher (Whitehead)

The August review's Process praise was for AST's prehension section. That section was fixed on 09-23 (`e07ac91241`) and now holds the line this persona is required to hold. "Whitehead reverses AST's derivation—a rival framework, whereas the Map's own objection (below) needs no Whitehead" (L157). Process language gives the reader a rival ordering of explanation and asks no evidential credit for it. Attentional economics keeps the process reading of habituation, in which the economy itself contracts and "the boundary keeps trying to close" (L172). Returning attention treats each return as "a micro-instance of the fundamental transition between witnessing and selecting" (L113).

One passage pairs Process-congenial language with an evidence claim, and it is the wing's calibration problem. AST L163 says attentional moments "are themselves experiential" (Whitehead's view, correctly attributed). Twelve lines later the Map's own section turns effort into "evidence for what it represents" (L175). See Concern 3. Evidential-status discipline: no organism or system is up for a tier move in this wing, so the five-tier scale is not in play. The analogous question is what the felt character of attending can establish, and P-A4 answers it.

### The Libertarian Free Will Defender (Kane)

Attentional economics is still the wing's Kane page, and it is a more honest one than in August. Its self-forming action is "the *prior allocation of attention* that shapes what options are vivid" (L54). Since 11-01 its concession is exact: "A non-epiphenomenalist physicalist grants the expansion too … What remains in dispute is whose power expands, a non-physical subject's or the brain's, and the training evidence does not decide that" (L117). Kane would accept that: the libertarian claim is about the *source*, and the page no longer pretends the training data find it. The hub locates libertarian freedom in one place: "That the tipping fluctuation contains a biasable quantum degree of freedom is the substantive, currently unproven commitment on which this horn of the interface reading rests" (L73).

### The Mysterian (McGinn)

The hub's Epistemological Challenge (L145) is still the wing's McGinn passage: "Reports about a disordered attention system are produced by that same system". Four live articles link that heading as an anchor, and NEEDS-HUMAN L271 asks that it be protected. Returning attention's illusionism section ends where the framework boundary actually is: "the regress is a framework-boundary point rather than an in-framework refutation" (L134). It then gives illusionism a test of its own: "a distortion that training dispelled predicts expert reports drifting toward functional description; a persistent one does not" (L136). AST's contemplative section opens with its own discount: "This is first-person phenomenological pressure on AST, not independent empirical evidence against it" (L141).

### The Hardline Empiricist (Birch)

The wing's evidential question is what the felt character of attending can establish. The answer is the one P-A4 and `tenets.md` L93 give, and this persona's verdict turns on how closely each page keeps to it.

**Praise-worthy restraint.**
1. Graduated middle path, L38: "the same experiment which would confirm the middle path is the experiment that demotes it". The page sets up a test whose confirming result counts against its own strong reading. L50 adds a new restraint: the Yechiam–Zeif result is "no evidence that anything in it is felt, since attention can be allocated without feeling."
2. The hub, L161 and L165: active inference "reaches the interface model's signature result by a fully physicalist route", and "the framework still owes a prediction separating the interface reading from its strongest computational rival before it can claim falsifiability symmetry".
3. Attentional economics, L103: "that the felt economics of attention mirrors an economics of selection is the Map's interpretation, not something the phenomenology shows."
4. Returning attention, L83 and L97: "the selection reading interprets the change without evidencing the Map's tenets"; "the fit is consistency with the tenet rather than a prediction the tenet alone makes."
5. AST, L86: the attention-schema agent results support "the cautious, better-supported reading", and the ASTOUND project "tests, rather than establishes" (L80). Those are a rival's results, scoped no more widely than the rival's own data allow.

**Where the Empiricist objects.** Four sentences treat the felt quality of effort or agency as evidence: hub L169 and L173, AST L175 and L209, and returning L146. The hub's L149 misstates what epiphenomenalism predicts. See Concerns 2 and 3.

## Content Strengths and Protected Phrases

A future condense should not cut the phrases quoted below. Each does calibration or argumentative work that a shorter sentence would lose.

### attention-and-the-consciousness-interface.md (evidence hub)
- **Strongest point**: L161–L165, the effort-entropy prediction followed by its own demotion: the prediction "is a shared prediction of two frameworks that part company only where neither yet has a forward test".
- **Protect**: L73 "a wager on the seed, not a claim that the deterministic dynamics leave the outcome open"; L75 "this proposal stands or falls with the broader interface argument, not with Cai et al."; L100 (the opacity mechanism, entire); L102 "the disagreement is about which framework to inhabit"; L135 "without by itself adjudicating between the survivors"; L141 "The interface model accommodates the Advaita reading without claiming the Madhyamaka reading is mistaken"; L145 (entire, an inbound anchor target); L153's ion-channel bill (relabelled, not cut, by Priority 1).

### attention-schema-theory.md
- **Strongest point**: L103–L105, the bare regress conceded ("not decisive, and the Map grants this") and the stronger objection kept.
- **Protect**: L141's discount; L157 "a rival framework, whereas the Map's own objection (below) needs no Whitehead"; §What Would Challenge This View (L187–L199), a falsifier list for a critique; L86 "the cautious, better-supported reading".

### attentional-economics.md
- **Strongest point**: L198, the wing's Tenet 5 model: "Where the dispute is whether felt effort is a further fact beyond that signal, simplicity cannot settle it in either direction."
- **Protect**: L103 (quoted above); L117 "the training evidence does not decide that"; L168 "they're learning to *de-habituate*"; L178 "the causal-power claim is framework-internal"; L182 "Epiphenomenalism predicts that correlation rather than being embarrassed by it"; L194 "The ~10 bits/second figure is a bandwidth fact, not this tenet's minimality".

### graduated-middle-path-valence-modulated-attention.md
- **Strongest point**: L77, the daylight over the steelman "rests, openly, on prior Map commitments … The article claims it as a framework-internal preference, not as a discrimination the clamp battery earns."
- **Protect**: L38; L40 "What follows is a specification and a test, not a finding"; L46 "flags that assumption as an assumption, not a finding" and the felt-anticipation clause after it; L50; L89 "not a protocol that decides whether it holds"; L93 "a strictly intra-fork minimality" (L4776 edits the parsimony wording around it but should keep the comparison); L97 "The tenet's discipline runs the other way too".

### phenomenology-of-attention-to-absence.md
- **Strongest point**: L90, the functionalist reply granted ("This is fair as far as it goes") and the residue placed in phenomenal character.
- **Protect**: L52; L80's Farennikova correction ("Her mismatch model is expectation-based"); L104's MMN concession (quoted under Chalmers).

### phenomenology-of-returning-attention.md
- **Strongest point**: L79: "the Map's preference is a stance taken within that underdetermination, not a result forced by the data."
- **Protect**: L83; L97; L111 "which is a stance the sequence does not force"; L128 (both quoted phrases); L134; L136; L138 "It remains pressure rather than proof"; L142 "so the dissociation alone does not refute identity".

## Calibration Concerns (flagged, not praised)

**1. Today's hypothesis-page re-scope has three stranded siblings in its own wing.** `89f72aad23` (00:39Z) changed `attention-as-interface` in three ways. Its claim table now lists "Candidate mechanisms exist (post-decoherence selection; quantum Zeno effect)". L131 now says "Stapp's Zeno candidate requires rapid observation". Falsifier 3 now reads "which would falsify Stapp's Zeno variant but not [[apex/post-decoherence-selection-programme|post-decoherence selection]]". That page's L204 calls post-decoherence selection "the Map's preferred route", which "needs no lasting coherence". P-Q4 has ranked Stapp-Zeno below post-decoherence selection since mid-2026, behind two gates. Against that:
- **Hub L153**: "Candidates include ion channels (Stapp's quantum Zeno mechanism), microtubules (Penrose-Hameroff Orch OR)…" leaves post-decoherence selection out. The paragraph ends "the interface mechanism's empirical viability presently rides on the short-coherence integrationist response". **L165** keeps the unscoped falsifier ("no quantum effects surviving at candidate sites on attention-relevant timescales"). **L181**: "The quantum Zeno mechanism remains contested", as if it were the mechanism.
- **Graduated L44 and L46**: "phenomenal attention maps to observation rate, and rapid observation stabilises a neural pattern via the quantum Zeno effect ([[attention-as-interface]], following Stapp)" and "observation frequency raises Zeno stabilisation on the targeted pattern". The specification attributes to the hypothesis page a mechanism that page now ranks second. Its own §The Physicalist Rival (L87) already describes the selection step in post-decoherence terms ("the within-Born-rule or improper-mixture selection"). The parent fork, `valence-and-conscious-selection` L81, already records that the register "demotes Stapp-Zeno on decoherence and regime grounds (P-Q4)".
- **Returning L146**: "One proposed mechanism is the [[mental-effort|quantum Zeno effect]]…" is hedged but unranked.

Why the deep reviews did not catch it: the 09-24 returning review recorded "The Quantum Zeno mechanism is appropriately hedged". That was true of the hedge and silent on the rank. The 10-14 graduated review does not mention Zeno. The 11-09 hub review checked it only as an attribution ("quantum Zeno → Stapp … All correct"), not against P-Q4. A fixed-string grep of `reviews/` and `workflow/` finds 0 hits for "Candidates include ion channels", "observation frequency raises Zeno stabilisation" and "The quantum Zeno mechanism remains contested". The one prior hit on graduated L44 (pessimistic 07-18) predates the 10-12 and 10-14 passes and asked for the decoherence hedge, which landed. Fix: Priorities 1, 2 and 2(a).

**2. The hub's tenet paragraphs argue from felt agency and from a misstated rival (L149, L169, L173).**
- **L149**: "If effort is epiphenomenal, its systematic correlation with task difficulty is unexplained". Epiphenomenalism predicts that correlation, because one neural process causes both the difficulty-tracking and the felt effort. Attentional economics L182 states this correctly after the August fix. The same hub sentence then concedes that "the correlations are equally compatible with effort tracking underlying cognitive cost without itself doing causal work", so the sentence contradicts itself.
- **L169 (Dualism)**: "Both attention and motor selection feel like *you* doing something, and people with attention disorders report difficulty directing consciousness rather than diminished consciousness. If consciousness *were* any functional mechanism, it couldn't dissociate from that mechanism's operation." This has three problems, two of them contradicted by the page itself.
  - The felt sense of authorship is offered as support for the tenet.
  - The disorder reports are used as evidence, though L145 says such reports come from "that same system" and L181 says "we cannot determine from inside any disorder whether consciousness is unchanged".
  - "Any functional mechanism" overreaches. L88 already concedes that AST's identification with the *schema* "preserves room for" the dissociations. What the dissociations rule out is the identity of consciousness with attention's own operation.
- **L173 (Bidirectional)**: "The epiphenomenalist must explain why evolution built a unified attention-motor system whose self-chosen attention carries a heavier neural signature, if the experience of choosing does nothing." A heavier neural signature is a physical fact, and the epiphenomenalist explains it physically. The Map's case against epiphenomenalism rests on self-stultification (`tenets.md` L93), and the fix points there.

None of these three loci appears in any review or task (fixed-string grep of `reviews/` and `workflow/`: 0 hits for "carries a heavier neural signature" and "feel like *you* doing something"). The one hit for L149's opening, tenet-check 10-29, is in a quotation list about a different page. Fix: Priority 1. Nothing here concedes epiphenomenalism: the fix removes an argument that does not work and points to the one the Map rests on.

**3. Felt effort as evidence for Tenet 3 (AST L175, L209; returning L146).** `tenets.md` L93 holds Bidirectional Interaction "as *a metaphysical commitment supported by self-stultification and indirect evidence, not as a directly introspectible datum*". P-A4: "no agent can certify its own causal efficacy by introspection, because every such check is performed by the faculty whose causal status is in question." Against that:
- AST L175: "This alternative explains something AST cannot: why attention feels *effortful* … AST must treat effort as another representation; the Map treats it as evidence for what it represents."
- AST L209: "The phenomenology of effort supports bidirectional interaction: if effort were mere representation, why would evolution produce the misleading sense that we're working?" AST does not call the representation misleading. On AST it accurately tracks attentional cost, which is why a control system would build it. The rhetorical question attacks a position AST does not hold.
- Returning L146: "What the phenomenology establishes is that returning feels like genuine intervention — consciousness doing work, not merely registering results." Tenet-check 2026-12-04 (item 9) flagged it and compared it with `phenomenology-of-cognitive-capacity` L139, which has the correct form. Nothing queued it.

This is the Process/Empiricist conflict the skill names. A process reading of attention as intrinsically experiential is praiseworthy on its own axis (Whitehead, above). When it becomes "evidence for what it represents", it is a tier move in the evidential register. Fix: Priority 2 (returning, **task added**) and Priority 4 (AST, as an ADDENDUM to L4670).

**4. Tenet 4 argued from a felt datum (returning L148), and an in-framework MWI argument (attentional economics L196, off-list).**
- Returning L148: "The phenomenology of returning — with its felt openness, its quality of *this* rather than *that* — coheres better, on the Map's reading, with a framework where selection is ontologically singular". `89f72aad23` removed the same felt-datum basis from the hypothesis page's L234. `tenets.md` L145 says the rejection "must therefore rest on the *indexical* objection". In Priority 2 the felt openness is stated as non-discriminating, and the paragraph rests on the indexical objection. The 09-24 deep review's bedrock (the MWI objection is a framework-boundary standoff) is kept: the new text claims no victory over MWI.
- Attentional economics L196: "If all patterns actualised in parallel branches, there would be nothing for attention to allocate—no scarcity, no opportunity costs". Pessimistic 11-01 explained why that fails ("Every branch-relative agent still has 10 bits/s and still pays opportunity costs within its branch"). It declined to re-flag it because the 02-03b deep review marked "indexical scarcity under MWI" as bedrock, while tenet-check 09-28 lists the line in its "nothing to select" sub-class. **Off-list**, because two prior records conflict and resolving that belongs to a human or a batched tenet sweep. The indexical form, "what MWI loses is that this allocation is the one I make", would satisfy both records.

**5. Off-list, recorded for the next deep review of each page.**
- Attentional economics L48: "The flip side is [[adaptive-computational-depth|adaptive computational depth]]: reality itself concentrates detail where attention is directed". That is a speculative concept stated as fact. The concept page's own lead calls it "the idea that reality need not maintain maximum detail" and conditions it ("If the universe has finite informational or computational resources"). "on that speculative picture" would fix it (+4). The page has not been deep-reviewed since 07-16.
- Attentional economics L182: "rational inference requires tracking normative relationships, which pure computation cannot instantiate" gives the argument from reason's contested premise as a flat fact.
- AST L147–L149, §The Self-Stultification Concern: "either phenomenal (so phenomenality exists) or a modeling artifact (so we cannot trust our judgment that AST is compelling)". The dichotomy omits the illusionist's answer that a judgment can be reliable without being phenomenal. L4670 already brings the page to P-RR1's grade at L42, and its fork should read L147–L149 against P-RR1 too (report only). AST has not been deep-reviewed since 07-18, 147 days ago.
- Tenet 5 one way: hub L177 ("Calling that explanation is a parsimony move…"), AST L213 ("AST achieves apparent simplicity by refusing to address…") and absence L108. Each applies the tenet to the rival and never to the Map. None is wrong, and the 11-04 absence review praised L108's last sentence. Each could take attentional economics L198's clause.
- **Fold concentration on the absence page.** L3222, L5704, L5819 and L5923 together book +1327 words, taking the page from 2310 to about 3637. The three grief folds alone add +1222 and two new H2 sections, so more than a third of a page about the general structure of attending to absence would concern bereavement, while `voids/bereavement-void` already exists. That is the driver's call, not this review's. The Uncovered Subject 1 fold (≤ +90) fits the remaining ~362 only if all four land as booked.

## Expansion Opportunities

No new articles: topics and concepts are both at 370/370 and voids at 124/125 (`tools.evolution.state.count_section_files`, 09:5xZ). Everything below is a fold into a named host with measured headroom, a cross-link, or a lead.

### High Priority

The four items of the [Priority List](#priority-list).

### Medium Priority (off-list; drafted so the driver can mint without re-deriving)

- **Absence L54 → `attentional-economics`**, the reciprocal of the landed 08-19 link. Heidegger's ready-to-hand tool is habituation seen from the other side. Pipe "invisible during smooth functioning" (grep -c -F = 1) → `[[attentional-economics|invisible during smooth functioning]]` (0 words). It could ride with L3222, which already edits that page.
- **Attentional economics L48, adaptive computational depth**: insert "on that speculative picture," after the colon (+4). Ride with L2630, which edits the same page and has 444 headroom.

### Ideas for Later

- **The serial-channel question** (carried from 08-13). Marti, Sigman & Dehaene (2012) put the attentional blink and the psychological refractory period in "the same serial stage during which stimuli gain access to consciousness". That bears directly on the hub's "3-4 selections per second" (L155). No host has room: the hub must stay net ≤ 0, `bandwidth-of-consciousness` is at 4156 (hard_warning) and `consciousness-bandwidth-architecture` has 8 words of headroom. Lead details are under Checked and dropped.
- **An apex surface for the wing.** `attention-as-causal-bridge` is the hub's named apex (Further Reading). Two of the hub's 40 inbound links are from apex pages. Two of the six reviewed pages (AST and graduated middle path) link no other spoke, and attentional economics and the absence page link one each (see the Cross-Linking table).

## Uncovered Subjects

Counts are case-insensitive fixed-string greps, first over live `topics/ concepts/ voids/ apex/ positions/ tenets/` (excluding `.refinement-log` sidecars), then over `research/`. I opened and read each non-zero hit. Metadata was checked at Crossref at 09:4xZ–09:5xZ, and the Crossref author field is printed for every lead. Abstracts were read from Europe PMC (`resultType=core`) or OpenAlex. Every lead below is marked **[abstract]**: no full text was read. Each research note should end with `recommended_action: fold`, because topics and concepts are full.

**1. Hearing silences: the rate limit on omission MMN and the preactivated template.** *(suggested P2; host `topics/phenomenology-of-attention-to-absence`, §What Makes Absence Experienceable?, the expectation-violation paragraph (L76–L78). Headroom 1689, about 362 after the four booked tasks (L3222 +105, L5704 +495, L5819 +518, L5923 +209). The fold should be ≤ +90 with references. Secondary: zero-cost pipe from L78 to `voids/phenomenal-quality-void`, which carries the animal omitted-tone neurons at its L87.)*
- **Counts**: `SanMiguel` 0 live / 1 research (`voids-phenomenal-absence-void-2026-03-29` L247, as co-author of a Bendixen 2012 reference only); `Yabe` 0/0; `Hearing silences` 0/0; `temporal window of integration` 0/0; `omission MMN` 0/0; `stimulus omission` 0/0. `omission response` 1 live (`voids/phenomenal-quality-void`: Lao-Rodríguez et al. 2023 and Nitzan & Buzsáki 2025, both animal work) / 1 research (`voids-phenomenal-absence-void-2026-03-29` L87–L107, general omission responses; its L105 repeats the unqualified "MMN can be elicited by an unexpected sound *omission*").
- **Why it matters**: absence L78 says "The mismatch negativity (MMN) in auditory processing occurs when an expected sound fails to appear, even without conscious attention (Näätänen et al., 2007). The brain registers the absence before consciousness does." The page's own examples are the missing clock tick and the refrigerator that stops (L62, L78).
  - The rate limit: Yabe et al. found "A clear MMN was elicited by a stimulus omission in a sequence of regularly spaced tone pips only when the SOA was shorter than 150 ms". A clock that ticks once a second is outside that window, so L78 claims more than the omission-MMN result gives.
  - The template: SanMiguel et al. "unmasked the neural representation of a prediction by omitting the predicted sensory input" and found that "when a clear prediction can be formulated, the brain activates a template of its response to the predicted stimulus before it arrives to our senses". That is an auditory counterpart of the Farennikova template-mismatch model the page already uses (L80). The silence is specific because the brain prepared the specific sound.
  - Both directions. For the page, the specificity it stresses ("*this specific absence* rather than a generic gap", L100) has a measured neural basis. Against over-reading, that basis is physical, so it narrows the Map's residue to the felt character of the absence, which is where L104 already puts it. The fold should correct L78's scope, replace "before consciousness does" (which neither source shows for slow omissions) with the template finding, and add nothing to the tenet paragraphs.
- **Verified sources**: Yabe, H.; Tervaniemi, M.; Reinikainen, K.; Näätänen, R. (1997). "Temporal window of integration revealed by MMN to sound omission." *NeuroReport* 8(8): 1971–1974. doi 10.1097/00001756-199705260-00035. Crossref authors: Hirooki Yabe; Mari Tervaniemi; Kalevi Reinikainen; Risto Näätänen. **[abstract]** via OpenAlex. SanMiguel, I.; Widmann, A.; Bendixen, A.; Trujillo-Barreto, N.; Schröger, E. (2013). "Hearing Silences: Human Auditory Processing Relies on Preactivation of Sound-Specific Brain Activity Patterns." *Journal of Neuroscience* 33(20): 8633–8639. doi 10.1523/jneurosci.5821-12.2013. Crossref authors: Iria SanMiguel; Andreas Widmann; Alexandra Bendixen; Nelson Trujillo-Barreto; Erich Schröger. **[abstract]** via Europe PMC (PMID 23678108). Both quotations are verbatim from the abstracts.

**2. Win-win choices: two valence signals at the moment of choice, and an effort-entropy prediction that already has data.** *(suggested P3; host `topics/graduated-middle-path-valence-modulated-attention`, §The Coupling, Specified, at L46's idealisation sentence ("Writing V(Oᵢ) as a scalar carrying sign and magnitude is a deliberate idealisation"). Headroom 1097, about 1073 after Priority 3 (+14) and L4776 (≤ +10). Secondary: the hub's L159–L161, by a zero-word cross-reference only, since the hub must stay net ≤ 0.)*
- **Counts**: `win-win` 0/0; `dueling` 0/0; `expected value of control` 0/0; `choice conflict` 0/0; `decision conflict` 0/0. `Shenhav` has 1 live hit (`outcome-devaluation-and-dual-task-costs-in-parkinsons`: Miller, Shenhav & Ludvig 2019 on habits, unrelated) and 1 research hit (`common-currency-valuation-and-sequential-sampling-models-2026-09-05`: Shenhav 2024, the affective-gradient hypothesis, a different paper). Conflict monitoring (Botvinick et al. 2001) is live on `authentic-vs-inauthentic-choice` L138, not in the wing.
- **Why it matters**:
  - For graduated middle path: the specification assumes a single scalar V(Oᵢ) and flags the assumption. Shenhav and Buckner found that choosing between similarly high-valued items left people feeling "most positive and most anxious", and that "this paradoxical experience resulted from parallel evaluations of the expected outcome (inducing positive affect) versus the cost of choosing a response (inducing anxiety)", tracked by dissociable ventral and dorsal regions. So anticipatory affect at choice carries at least two dissociable signals. The middle path must say which one sets attentional gain. Otherwise the clamp battery's "valence advantage" is ambiguous in a way the 10-12 felt-anticipation control does not remove.
  - For the hub: its forward prediction (effort scales with the entropy of the option set) has a value-based analogue already measured. Anxiety rose and "the dorsal mPFC was associated with conflict" when options were close in high value. The expected-value-of-control model explains such costs physically, by "the cost in terms of cognitive effort" weighed against "the expected payoff from a controlled process". That supports the hub's own concession at L161 that the prediction does not discriminate. The felt cost measured was anxiety, not effort, and the fold must say so.
  - Never concede epiphenomenalism: the finding concerns which variables track the felt cost, not whether the felt cost acts.
- **Verified sources**: Shenhav, A.; Buckner, R. L. (2014). "Neural correlates of dueling affective reactions to win–win choices." *PNAS* 111(30): 10978–10983. doi 10.1073/pnas.1405725111. Crossref authors: Amitai Shenhav; Randy L. Buckner. **[abstract]** via Europe PMC (PMID 25024178). Shenhav, A.; Botvinick, M. M.; Cohen, J. D. (2013). "The Expected Value of Control: An Integrative Theory of Anterior Cingulate Cortex Function." *Neuron* 79(2): 217–240. doi 10.1016/j.neuron.2013.07.007. Crossref authors: Amitai Shenhav; Matthew M. Botvinick; Jonathan D. Cohen. **[abstract]** via Europe PMC (PMID 23889930). Quotations are verbatim from the abstracts.

**3. Mind-wandering with and without intention: authored departures in the return cycle.** *(suggested P3; host `topics/phenomenology-of-returning-attention`, §Phase One: Wandering (L45–L49) or §The Authorship Question (L93–L99). Headroom 865, about 768 after Priority 2 (+97). Run it after the Priority 2 task.)*
- **Counts**: `Seli, P` 0/0; `Seli et al` 0/0; `intentional mind-wandering` 0/0; `unintentional mind` 0/0; `deliberate mind-wandering` 0/0; `spontaneous mind-wandering` 0/0. The bare `Seli` count (170 live) is substring noise ("itSELf" and the like) and was not used. Christoff et al. 2016 (the dynamic framework) and Schooler et al. 2011 (meta-awareness) are live on `voids/transit-void` (L100, L217, L231), which the returning page already links, so they are not uncovered.
- **Why it matters**: the page's authorship asymmetry ("noticing happened *to* you; returning is something *you do*", L61) treats every departure as unwilled: "Attention drifts from its intended object" (L47). Seli and colleagues report "that mind-wandering reported in empirical investigations frequently occurs with and without intention, and, more crucially, that intentional and unintentional mind-wandering are dissociable."
  - For the page: an intentional departure is a second authored event in the cycle, and it sharpens the contrast the page draws. The noticing phase belongs to unintentional wandering only.
  - Against over-reading: the dissociation is between reported intention and its functional correlates. It shows nothing about whether felt authorship does causal work, and P-A4 governs, as in Priority 2.
- **Verified source**: Seli, P.; Risko, E. F.; Smilek, D.; Schacter, D. L. (2016). "Mind-Wandering With and Without Intention." *Trends in Cognitive Sciences* 20(8): 605–617. doi 10.1016/j.tics.2016.05.010. Crossref authors: Paul Seli; Evan F. Risko; Daniel Smilek; Daniel L. Schacter. **[abstract]** via Europe PMC (PMID 27318437). The quotation is verbatim from the abstract.

**Checked and dropped**:
- *The central bottleneck* (the first pass's divided-attention item). Marti, S.; Sigman, M.; Dehaene, S. (2012), "A shared cortical bottleneck underlying Attentional Blink and Psychological Refractory Period", *NeuroImage* 59(3): 2883–2898, doi 10.1016/j.neuroimage.2011.09.063. Crossref authors: Sébastien Marti; Mariano Sigman; Stanislas Dehaene. **[abstract]**. `psychological refractory` has 0 live hits, but Pashler 1994 already carries the bottleneck on two live pages and no host has room. It is a fold lead, not a research gap.
- *Hypnotic suggestion and the willed/instructed architecture* (the first pass's High Priority item). Raz, Fan & Posner 2005 is already verified in `research/voids-suggestion-void-2026-08-06` (L71–L82). It needs a host, not research: voids is at 124/125 with five claimants, `topics/structure-of-attention` has 6 words of headroom, and the hub must stay net ≤ 0.
- *Meta-awareness and the dynamic framework of spontaneous thought*: live on `voids/transit-void`.
- *Kurzban's opportunity-cost model of effort*: 11 live files.
- *Brandmeyer & Delorme 2018; Braboszcz & Delorme 2011*: used for Priority 2(d), not as a subject.

## Tenet Connections

Each connection is stated two-way. Tenet 5, as `tenets.md` L145 states it: "This tenet binds the Map's use of parsimony, not only its critics'."

- **Tenet 1, Dualism: the dissociations used at the right strength everywhere but the hub's own paragraph.** Returning L142 ("the dissociation alone does not refute identity") and the hub's L135 hold the line. The hub's L169 uses felt authorship and its "any functional mechanism" claim goes further than its own L88 (Priority 1f). The wing's dualism rests on the access-to-phenomenal gap that the hub's AST section (L98–L104) and the AST concept (L105, L169) press. Its weight is what the dissociations show minus what AST can absorb, and the hub should say so.
- **Tenet 2, Minimal Quantum Interaction: one fix landed, three siblings stranded.** Attentional economics (L68: "the Map currently ranks it below post-decoherence selection") and the hypothesis page (since 00:39Z) match P-Q4. The hub, graduated middle path and returning attention do not (Priorities 1–3). The magnitude/minimality separation is right in attentional economics L194 and graduated L93; L2630 and L4776 own the remaining wording there.
- **Tenet 3, Bidirectional Interaction: four of six pages at P-A4 grain once the open tasks run.** Attentional economics (L182, and L87 via L2630), graduated (L95, "real downward content while conceding that the *evaluative* dimension's contribution is mediated") and absence (L106 via L3222) are at or near grain. The hub (L149, L173), AST (L175, L209) and returning (L146) are not. After Priorities 1, 2 and 4, the whole wing will hold that the felt work of attending is a datum the tenet must accommodate, and that the case against epiphenomenalism rests on self-stultification. Nothing in this review concedes epiphenomenalism. The verification limit is symmetric (P-A4), and Priority 2's NEW text says "or that it idles".
- **Tenet 4, No Many Worlds: the indexical objection named in one place, a felt datum in another.** The hub (L175) and the hypothesis page (L234) honestly mark the standoff but do not name the Map's ground. AST (L211) rests on haecceity, which is close kin to it. Returning L148 rests on felt openness (Priority 2c), and attentional economics L196 on an in-framework scarcity argument (off-list, Concern 4). Priority 1i (optional) and Priority 2c name the indexical objection.
- **Tenet 5, Occam's Razor Has Limits: two models, three one-way uses.** Attentional economics L198 and graduated L97 bind both sides. The hub L177, AST L213 and absence L108 apply the tenet to the rival only (off-list). No page in the wing uses the tenet as a badge.

## Cross-Linking Suggestions

Body-link matrix among the six reviewed pages and the hypothesis page, counted at 09:5xZ. The hub links two spokes (AST, returning) and returning links the hub. Attentional economics links only the absence page, and the absence page only returning. AST and graduated middle path link no other spoke and reach the wing only through `attention-as-interface`. Every OLD anchor below was checked with `grep -c -F` = 1. Costs are `tools.curate.length.count_words(new) − count_words(old)`.

| From | To | Reason | Cost |
|------|-----|--------|------|
| AST L145 "the felt quality of focusing, sustaining, and releasing" | `phenomenology-of-returning-attention` | carried from 08-13; the returning page is the developed case of exactly this felt quality | 0 (Priority 4d) |
| AST L123 "an artifact of the model omitting its own mechanism" | `attention-and-the-consciousness-interface#engaging-attention-schema-theory` | the hub's L100 gives AST's opacity mechanism its sharpest form, and the concept page never links the hub. Use the slug-form anchor: the heading-text form costs +3 | 0 (Priority 4e) |
| hub L75 "weighted the alternatives" | `graduated-middle-path-valence-modulated-attention` | the sentence describes the salience weighting that the middle path makes valence-sensitive; 0 hub → graduated links today | 0 (Priority 1j) |
| absence L54 "invisible during smooth functioning" | `attentional-economics` | reciprocal of the 08-19 habituation link | 0 (Medium, above) |
| absence L78 (after the Uncovered Subject 1 fold) | `phenomenal-quality-void` | omitted-tone neurons, the animal half of the same finding | 0, inside that fold |

## New Concept Pages Needed

None. Concepts are at cap, and the wing's vocabulary is housed: the phenomenal/computational distinction, interface friction, the clamp battery (P-VS1/P-VS2), P-A4 and P-Q4.

## Priority List

Every OLD string below was checked to occur **exactly once** in its file with `grep -c -F` at 09:5xZ, and with `str.count` on both the raw file and the body. Net costs are `count_words(new) − count_words(old)`. Re-grep and print each live line before editing, because line numbers drift. All four items are siblings of `89f72aad23` or of the August fix to attentional economics. Read that commit's diff first and match its scoping.

### 1. Hub: re-scope the mechanism to P-Q4, correct the epiphenomenalism misstatement, and take Tenets 1 and 3 off felt authorship. `topics/attention-and-the-consciousness-interface.md` L149, L153, L165, L169, L173, L181 (+ optional L175, + one pipe at L75). **Net −8** (−20 with the optional 1i). Hub at 4518, prose 3819; the standard is net ≤ 0 (L6921, NEEDS-HUMAN L271). Driver to mint.

- **(a) L149** (−6). OLD: `If effort is epiphenomenal, its systematic correlation with task difficulty is unexplained; if consciousness contributes to selection, harder selections might naturally require greater engagement. James observed "volition is nothing but attention" — the convergence seems to vindicate him, though the correlations are equally compatible with effort tracking underlying cognitive cost without itself doing causal work.`
  NEW: `If consciousness contributes to selection, harder selections might naturally require greater engagement, but epiphenomenalism predicts the same correlation (one neural process causing both), as does effort tracking cognitive cost without doing causal work. James observed "volition is nothing but attention"; the convergence fits him without deciding between these readings.`
- **(b) L153, candidates** (+5). OLD: `Candidates include ion channels (Stapp's quantum Zeno mechanism), microtubules (Penrose-Hameroff Orch OR), and`
  NEW: `It ranks [[apex/post-decoherence-selection-programme|post-decoherence selection]] above Stapp's ion-channel Zeno mechanism ([[positions/quantum-interface#^p-q4|P-Q4]]); further candidates are microtubules (Penrose-Hameroff Orch OR) and`
  The clause after the OLD ("the posterior-frontal junction where COGITATE's conscious content correlates meet attention control networks") is untouched. L6335 lists it as check-only.
- **(c) L153, relabel the ion-channel reply** (0). OLD: `The remaining possibility is that the relevant quantum effects operate at far shorter timescales than the cognitive event: Stapp's reply`
  NEW: `On the Zeno route the relevant quantum effects would operate at far shorter timescales than the cognitive event: Stapp's reply`
- **(d) L153, last sentence** (−6). OLD: `Tegmark's calculation remains the deepest unresolved objection to any mechanism requiring macroscopic neural coherence, and the interface mechanism's empirical viability presently rides on the short-coherence integrationist response rather than on positive evidence that the brain hosts the required subsystems.`
  NEW: `Tegmark's calculation remains the deepest unresolved objection to any mechanism requiring macroscopic neural coherence. Post-decoherence selection needs no lasting coherence and owes instead the bias-without-deviation dilemma ([[positions/quantum-interface#^mechanism-debt|P-Q3]]); neither route yet has positive evidence.`
  "needs no lasting coherence" is the hypothesis page's own L204 wording.
- **(e) L165, falsifier** (+6). OLD: `no quantum effects surviving at candidate sites on attention-relevant timescales;`
  NEW: `no quantum effects surviving at candidate sites on attention-relevant timescales (fatal only to the Zeno variant);`
- **(f) L169, Dualism** (−3). OLD: `Both attention and motor selection feel like *you* doing something, and people with attention disorders report difficulty directing consciousness rather than diminished consciousness. If consciousness *were* any functional mechanism, it couldn't dissociate from that mechanism's operation.`
  NEW: `The dissociations show that consciousness is not attention's functional operation, as the interface reading needs; identification with another mechanism stays open (AST), so the tenet rests here on the access-to-phenomenal gap pressed above.`
- **(g) L173, Bidirectional** (−3). OLD: `The epiphenomenalist must explain why evolution built a unified attention-motor system whose self-chosen attention carries a heavier neural signature, if the experience of choosing does nothing.`
  NEW: `The heavier neural signature of self-chosen attention is a physical fact an epiphenomenalist can absorb; the Map's case against epiphenomenalism rests on [[self-stultification-as-master-argument|self-stultification]].`
  The preceding sentence ("The brain presents improper-mixture components…") stays.
- **(h) L181** (−1). OLD: `The quantum Zeno mechanism remains contested.` NEW: `Every candidate mechanism remains unproven.`
- **(i) Optional, L175, No Many Worlds** (−12). OLD: `Within MWI, the standard indexical reply is that phenomenology in *this* branch correlates with Born-rule amplitude weight, so effort can in principle have a within-branch causal story even if all options execute somewhere. The convergence model requires a genuine selection; the disagreement with MWI is a tenet commitment honestly noted, not a victory over MWI on its own terms.`
  NEW: `The convergence model requires a genuine selection. MWI can give effort a within-branch causal story, since phenomenology in *this* branch tracks Born weight, so the Map's rejection rests on the indexical objection, why this branch is mine, not on any victory over MWI on its own terms.`
  The 11-09 Stability Notes list the "MWI indexical reply" as bedrock, not to be re-flagged as critical. This keeps the standoff and adds the Map's ground (`tenets.md` L145). Skip it if the fork reads it as re-litigating bedrock. The item stays net −8 without it.
- **(j) Pipe, L75** (0). `weighted the alternatives` → `[[graduated-middle-path-valence-modulated-attention|weighted the alternatives]]`.
- **Coordination**: L2299 owns L98 and the Tallis References entry; L3620 owns L151; L6921 owns L112 and L198; L6335 checks the L153 COGITATE clause. None of those lines is touched here. NEEDS-HUMAN L271: this item is a refine, not a condense, and is net-negative. Guards: never concede epiphenomenalism; keep L73, L100, L145 and L161 whole; pronoun and next-sentence check after (a), (f) and (g).

### 2. Returning attention: Tenet 3 at P-A4 grain, Zeno ranked, Tenet 4 on the indexical objection, and the frontal-theta claim sourced. `topics/phenomenology-of-returning-attention.md` L146, L148, L63, References. **Net +97** (prose +54, references +43); headroom 865 → ~768. **Task added.**

Why this one carries the review's task: it is the clearest case the skill's own rule covers (Concern 3: a Process-congenial reading turned into an evidence claim), tenet-check 12-04 flagged it and nothing queued it, and it is the only wing page no open task names, so a new task cannot collide. Items 1, 3 and 4 touch pages with open tasks and are left to the driver.
- **(a) L146** (+24). OLD: `One proposed mechanism is the [[mental-effort|quantum Zeno effect]], in which rapid observation holds a quantum state stable, though this remains speculative and faces challenges from decoherence timescales. What the phenomenology establishes is that returning feels like genuine intervention — consciousness doing work, not merely registering results.`
  NEW: `The Map's leading candidate for that bias is [[apex/post-decoherence-selection-programme|post-decoherence selection]]; the [[mental-effort|quantum Zeno effect]], in which rapid observation holds a quantum state stable, is ranked below it ([[positions/quantum-interface#^p-q4|P-Q4]]) and faces challenges from decoherence timescales. The phenomenology shows that returning feels like intervention. It cannot certify that consciousness does the work, or that it idles, since any such check is run by the faculty whose causal standing is in question ([[positions/agency-and-will#^p-a4|P-A4]]).`
- **(b) L148, first sentence** (+3). OLD: `Each return involves a genuine selection: consciousness directs attention *here* rather than *there*.` NEW: `The Map reads each return as a genuine selection: consciousness directs attention *here* rather than *there*.`
- **(c) L148, end** (−9). OLD: `But under MWI the branching structure is deterministic: the Schrödinger equation fixes all outcomes, and no branch is privileged. The phenomenology of returning — with its felt openness, its quality of *this* rather than *that* — coheres better, on the Map's reading, with a framework where selection is ontologically singular, where the return that actually happens is the only one.`
  NEW: `The felt openness of the return cannot decide between the pictures, since a branch-relative agent would feel the same. The Map's rejection rests on the indexical objection: under MWI every return happens in some branch, and nothing in the formalism makes *this* return the one I made rather than a counterpart's.`
- **(d) L63** (+36). OLD: `The [[attention-as-interface|frontal theta signature]] of willed attention appears.`
  NEW: `Whether the [[attention-as-interface|frontal theta signature]] of willed attention marks the return is not shown: theta rose during self-reported mind-wandering in a breath-counting study (Braboszcz & Delorme 2011), while expert meditators showed more frontal midline theta in meditation than in mind-wandering (Brandmeyer & Delorme 2018).`
  Sources, both **[abstract]** via Europe PMC. Braboszcz, C. & Delorme, A. (2011), *NeuroImage* 54(4): 3040–3047, doi 10.1016/j.neuroimage.2010.10.008; Crossref authors Claire Braboszcz; Arnaud Delorme; abstract: "Theta (4-7 Hz) and delta (2-3.5 Hz) EEG activity increased during mind wandering". Brandmeyer, T. & Delorme, A. (2018), *Experimental Brain Research* 236(9): 2519–2528, doi 10.1007/s00221-016-4811-5 (issued online 2016-11-04); Crossref authors Tracy Brandmeyer; Arnaud Delorme; abstract: "increased frontal midline theta and somatosensory alpha rhythms during meditation as compared to mind wandering in expert practitioners". Hasenkamp et al. 2012, the page's only source for this phase, is fMRI.
- **(e) References** (+43): two entries directly above `1. Brefczynski-Lewis, J.A.`, in alphabetical order.
- Guards: keep L79, L83, L97, L111, L128 and L138; claim no victory over MWI (the 09-24 bedrock); never concede epiphenomenalism.
- **Task heading as added** (directly under `## Active Tasks`): `### P3: \`topics/phenomenology-of-returning-attention\` L146 says the phenomenology "establishes" that returning is "consciousness doing work" and still offers Stapp-Zeno as the mechanism, L148 rests Tenet 4 on the return's "felt openness", and L63's frontal-theta claim has no source; stranded siblings of today's \`concepts/attention-as-interface\` re-scope (89f72aad23); L146 was flagged by tenet-check 2026-12-04 (item 9) and never queued`. The task's Notes carry every OLD/NEW above, the length figures and the guards, because only File, Notes and Review reach the fork.

### 3. Graduated middle path: specify the coupling without making it depend on Zeno. `topics/graduated-middle-path-valence-modulated-attention.md` L44, L46, L48 (one clause). **Net +14**; headroom 1097 → 1083 (about 1073 with L4776's ceiling). Driver to mint.

- **(a) L44** (+3). OLD: `The value-blind horn's single mental-to-physical coupling is attention: phenomenal attention maps to observation rate, and rapid observation stabilises a neural pattern via the quantum Zeno effect ([[attention-as-interface]], following Stapp). That Zeno channel's physical viability is itself contested—the standard decoherence-timescale objection holds that warm, wet neural degrees of freedom decohere far too fast for any attentional observation rate to stabilise—and the middle path inherits, rather than settles, whatever discharge of that objection the Map can mount ([[decoherence-and-macroscopic-superposition]], [[brain-interface-boundary]]).`
  NEW: `The value-blind horn's single mental-to-physical coupling is attention: phenomenal attention biases which of the brain's prepared outcomes becomes actual ([[attention-as-interface]]). The Map ranks [[apex/post-decoherence-selection-programme|post-decoherence selection]] first as the mechanism and Stapp's quantum Zeno variant, on which attention sets an observation rate that stabilises a pattern, below it ([[positions/quantum-interface#^p-q4|P-Q4]]). Neither is established: the Zeno variant faces the decoherence-timescale objection ([[decoherence-and-macroscopic-superposition]]), post-decoherence selection the bias-without-deviation dilemma ([[positions/quantum-interface#^mechanism-debt|P-Q3]]), and the middle path inherits, rather than settles, whatever discharge the Map can mount ([[brain-interface-boundary]]).`
- **(b) L46** (+12). OLD: `It sets **targeting** (which pattern receives observation) and **gain** (how intensely, and how persistently, that observation is sustained). Attention so parameterised then does the physical work the interface reading assigns it: observation frequency raises Zeno stabilisation on the targeted pattern.`
  NEW: `It sets **targeting** (which pattern the attentional bias favours) and **gain** (how strongly, and how persistently, that bias is applied). Attention so parameterised then does the physical work the interface reading assigns it: it tilts which targeted outcome becomes actual, or, on the Zeno variant, raises observation frequency on the targeted pattern.`
- **(c) L48** (−1). OLD: `contested, per the decoherence liability flagged above,` NEW: `contested, per the liabilities flagged above,`
- **Coordination**: L4776 owns L48's "On the Map's own parsimony standard, that is the more-minimal route…" sentence and L93, so touch only the clause in (c). L2327 reads L68 (check-only). The clamp battery (L68–L77) is mechanism-neutral and needs no change: confirm that, do not edit it. L9524 (brain-interface-boundary) may change what `[[brain-interface-boundary]]` says about locality. Re-read its new text before keeping the link's position. Out of scope, listed for the driver: the parent `valence-and-conscious-selection` L79 and L117 and `the-steelman-for-value-blind-selection` L41 still state the fork's coupling as "attention mapped to observation rate". The parent's L81 already cites P-Q4. Guards: keep L38, L46's idealisation and felt-anticipation sentences, and L87's post-decoherence wording; pronoun check after (b), whose new "it tilts" refers to "Attention".

### 4. AST: effort as datum, not evidence; plus two links. ADDENDUM to open L4670 (same file). `concepts/attention-schema-theory.md` L175, L209, L123, L145. **Net −6**; with L4670's booked +21 the file ends at about 3484 of 3499. Driver to append.

Append to L4670's existing `- **Notes**:` line, not as a new line after it (the parser ignores lines after Notes), and not as a new task.
- **(a) L175** (+1). OLD: `This alternative explains something AST cannot: why attention feels *effortful*.` NEW: `This alternative offers its own reading of why attention feels *effortful*.`
- **(b) L175** (+2). OLD: `If attention is how consciousness engages with matter, effort reflects genuine causal engagement. AST must treat effort as another representation; the Map treats it as evidence for what it represents.`
  NEW: `If attention is how consciousness engages with matter, effort reflects genuine causal engagement. AST treats effort as an accurate representation of attentional cost, and introspection cannot settle which reading is right ([[positions/agency-and-will#^p-a4|P-A4]]).`
- **(c) L209** (−9). OLD: `The phenomenology of effort supports bidirectional interaction: if effort were mere representation, why would evolution produce the misleading sense that we're working? On the Map's view, effort feels real because it *is* real engagement.`
  NEW: `On the Map's view, effort feels real because it *is* real engagement, though the feeling cannot show this; the case against epiphenomenalism rests on [[self-stultification]].`
  The two sentences before it ("AST is consistent with epiphenomenalism … The Map rejects this.") stay.
- **(d) Pipe, L145** (0). `the felt quality of focusing, sustaining, and releasing` → `[[phenomenology-of-returning-attention|the felt quality of focusing, sustaining, and releasing]]`.
- **(e) Pipe, L123** (0). `an artifact of the model omitting its own mechanism` → `[[attention-and-the-consciousness-interface#engaging-attention-schema-theory|an artifact of the model omitting its own mechanism]]`.
- Guards: L4670 keeps L103–L107 and L205 unchanged, and so does this addendum. Never concede epiphenomenalism. Read L147–L149 against P-RR1 and report only (Concern 5). If headroom on re-measure is under L4670's +21 plus this addendum's −6, run (a)–(c) first, since they are net-negative.
