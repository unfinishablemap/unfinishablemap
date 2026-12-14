---
ai_contribution: 100
ai_generated_date: 2026-12-14
ai_modified: 2026-12-14 18:25:47+00:00
ai_system: claude-opus-5-5
author: Andy Southgate
concepts: []
created: 2026-12-14
date: &id001 2026-12-14
description: 'Tenet check: a delta check of the 88 pages edited since the 2026-12-11
  report. No Errors. 17 Warnings, most of them siblings left at the old grade beside
  a re-grade made in the window.'
draft: false
human_modified: null
last_curated: null
last_deep_review: null
lastmod: 2026-12-14 18:25:47+00:00
modified: *id001
related_articles: []
title: Tenet Alignment Check - 2026-12-14
topics: []
---

# Tenet Alignment Check

**Date**: 2026-12-14
**Files checked**: 88. That is every page under topics, concepts, voids, apex, positions and arguments changed between the 12-11 report's commit `31470dbd25` (2026-12-11T18:04:51Z) and HEAD `573275d303`, with `.refinement-log` sidecars dropped. By section: apex 8, concepts 18, positions 3, topics 26, voids 33, arguments 0. The recomputed list matches the driver's 88.
**Errors**: 0
**Warnings**: 17 (19 window pages; 4 off-window pages are cross-page siblings)
**Notes**: 18

## Summary

No page in the window contradicts a tenet. No page concedes epiphenomenalism in the Map's own voice, endorses many-worlds, or calls a tenet refuted. Sweeps over all 88 pages:
- **Tenet 5 scope misreading.** `grep -E "(binds|governs|constrains|applies to) only the Map|only the Map's (own )?(reasoning|use)|not its critics"` returns 0.
- **"exclusion principle".** The one hit, `observation-and-measurement-void` L112, is Cerullo on IIT's "information-exclusion principle". It does not concern causal closure.
- **Born-rule template.** "the opposite of what illusionism predicts" has 0 hits corpus-wide. The withdrawn Born-rule premise has 0 hits corpus-wide: "Born-rule recovery requires/needs" and "cross-branch personal-identity relation" both return nothing.

**The 12-11 Priority List.** All five items landed between 12-11 20:13Z and 12-12 01:12Z. Each OLD string now has 0 hits, and the pickaxe (`git log -S`, content folders only) dates each removal:

| Item | Commit | Landed | NEW as written? |
|---|---|---|---|
| P1 Tenet 4 Born-rule premise (necessary-opacity, sleep-consciousness, what-voids-reveal, inaccessible-past) | `9c91a23e1f` | 12-11 20:13Z | 3 of 4 verbatim. necessary-opacity L162 ends "does not deliver that reading" for "does not deliver it", same grade. |
| P2 `consciousness-and-mathematics` L200/L192/L198/L96 | `a782f8be32` | 12-11 22:11Z | all four verbatim |
| P3 tool-that-cannot-say L84/L132; testing-the-map L258/L116 | `71dbc1e059` | 12-11 23:15Z | 3 of 4 verbatim. tool L132 reads "physicalism without the constitutive view predicts it too" for "non-constitutive physicalism predicts it too", same grade. |
| P4 `attention-as-interface` L216/L131/L129/L234 | `89f72aad23` | 12-12 00:39Z | all four verbatim |
| P5 `aesthetics-and-consciousness` L156/L160/L146/L80 | `e33d65ec69` | 12-12 01:12Z | all four verbatim |

Follow-through beyond the list:
- `060bf1f14b` (12-11 21:14Z) carried the P1 fix to eight more pages: `mine-ness`, `binding-void`, `embodiment-cognitive-limits`, `ineffable-encounter-void`, `intrinsic-nature-void`, `mapping-mind-space`, `recursion-void` and `temporal-void`.
- `9c579972ae` (12-12 22:24Z) rewrote the `concepts/many-worlds` hub (L73–L88, P3 ~L7292) and the Tenet 4 paragraphs of `probability-problem-in-many-worlds`, `qm-interpretations-beyond-many-worlds` and `diverging-worlds-everettianism`. The last three now credit the further-fact "I" to Posit One, as `tenets.md` L121 does.
- 12-11 W8 (`self-and-self-consciousness` lede L68, L118, L190, L194) landed in `212289ee10`.
- Every other 12-11 Warning string (W7, W9–W27) is still live (count 1 each). They are not re-read here. Several are queued; see *Carried*.

**Stranding check on the landed items.** All five are clean on their own pages, with one exception. `9c579972ae` fixed the hub's argument section, but four other places on `concepts/many-worlds` still give Tenet 4 other grounds: the lede L45, L63, L126 and the tenet paragraph L186 (W2, Priority 2). `apex/one-world-wager` L112 still credits the vertiginous question's standing to Tenet 1 as "a datum" (W3). The 12-14 L56 fix (`eafca02522`) was meant to remove exactly that attribution, and the page's own L84 calls the question's meaningfulness "a posited premise, not a neutral datum".

**The main failure is still the sibling left at the old grade.** 16 of the 17 Warnings (all but W17) follow this pattern against a re-grade made in the window, on the re-graded page or on a page that copies it. The window's re-grades this time came mostly from refine-draft and deep-review passes, not from the 12-11 list. The clearest cases:
- **The bandwidth re-grade** (`b7bef8388d`, `b913de7217`, 12-13) removed "Both directions are causally real", "universal ceiling" and "conscious influence on behaviour" from `bandwidth-of-consciousness`. `ff4a2e98bd` (12-12) removed "consciousness appears to operate at roughly 10 bits per second" from `delegation-meets-quantum-selection`. Every one of those strings survives on `concepts/consciousness-bandwidth-architecture` (L159, L55) or `concepts/delegatory-causation` (L154). The re-graded page's own lede (L67) still says interface readings "arguably accommodate with less strain", though its L165 says the Map "has accordingly withdrawn the bandwidth argument as a discriminator" (W1, Priority 1).
- **`apex/phenomenology-of-consciousness-doing-work`**: the 12-12 refine re-graded imagery to "fits the Map without evidencing it". The next paragraph still says epiphenomenalism predicts "phenomenological decoration on functionally identical processes" (L119). The page's own CMD paragraph (L141) says the epiphenomenalist "can grant the covert processing entire". The lede still calls the tracking "a brute coincidence" under epiphenomenalism, though the Synthesis (L157) calls it "a brute, primitive regularity" (W4).
- **`topics/consciousness-and-the-phenomenology-of-translation`**: two refines re-graded Dualism to "consistent with Dualism without settling the case for it". Its Bidirectional paragraph (L157) still reads "is mental causation producing physical outcomes", against its own L87 ("leaves an accompaniment reading intact"). L109 and L149 still say "evidence" one sentence away from "compatible with both readings" and "equally what a deflationary reading predicts" (W5).
- **`topics/cognitive-phenomenology-and-the-irreducibility-of-thought`**: the 12-12 refine made L109 say "the step to phenomenal character is the Map's reading, not the data's". L105, four lines up, still says the amplification research "provides empirical support for the scope of cognitive phenomenology" (W6).
- **Deep-reviewed voids**: in-page siblings on `expertise-and-its-occlusion` (L136, L153), `voids-between-minds` (L147), `suspension-void` (L136) and `self-maintained-cognitive-limits` (L215; L64, L142, L151 against its re-graded description). See W7–W10.

**Tenet 4.** The withdrawn Born-rule premise is gone from the live corpus. What remains is the grounds-of-the-tenet problem, in three forms:
- **Several co-equal grounds** on the hub that now states the single ground (`many-worlds` L45, L126, L186).
- **The further-fact "I" credited to Tenet 1.** At `one-world-wager` L112 Dualism "makes the vertiginous question a datum". `tenets.md` L121 and L57 put that subject in Posit One.
- **Tenet 4 read off a felt datum.**
  - `suspension-void` L136 reads it off the felt cost "borne *here* and not duplicated by counterparts elsewhere".
  - `self-maintained-cognitive-limits` L215 rests the tenet on "the rejection of explanatory shortcuts".
  - `many-worlds` L63 does the same with a "felt reality … that suggests a haecceitistic truth".

Models of the right grade:
- `concepts/mine-ness` L144: "is equally expected on Many-Worlds, whose branch observers never experience one another, so it is compatible with the tenet but no evidence against MWI"
- `topics/probability-problem-in-many-worlds`: "the Map's [No Many Worlds](/tenets/#no-many-worlds) tenet and [Posit One](/tenets/background-commitments/) read first-person indexicality as genuinely one-branch-at-a-time"
- `apex/testing-the-map-from-inside` L256: "The requirement that unchosen alternatives occur nowhere is a global-exclusion condition—a [posit the Map adopts](/tenets/background-commitments/), asserted rather than read off the phenomenology of choosing."

### Method

- **Reading.**
  - **Full reads by me**: `apex/phenomenology-of-consciousness-doing-work`. I also read in full the body sections, tenet sections and descriptions of `apex/testing-the-map-from-inside`, `apex/one-world-wager`, `apex/tool-that-cannot-say-its-user`, `topics/bandwidth-of-consciousness`, `topics/cognitive-phenomenology-and-the-irreducibility-of-thought` and `concepts/russellian-monism`.
  - **Diffs read by me**: the word diff (`git diff --word-diff`, frontmatter dropped) of the other 61 pages. Every page whose diff touched tenet-relevant prose had its tenet section and its changed paragraphs read in context.
  - **Subagents**: four scanning subagents under one written brief read 20 pages, one reader per page, each from the first body line to References: the 13 deep-reviewed or heavily refined voids, the voids index (changed entries only), plus `competency-without-felt-experience`, `many-worlds`, `hylomorphic-dualism-and-the-interaction-problem`, `consciousness-epistemology-extended-cognition`, `local-tomography-…` and `consciousness-and-the-phenomenology-of-translation`. For `hylomorphic` and `local-tomography` the reader covered the tenet section and changed paragraphs only.
  - **Re-checks**: I re-read at source every finding reported below. Every quoted string was script-checked at `str.count == 1` in the live file at 18:2xZ.
- **Re-grade siblings.** For each re-grade in the window, I checked the same page (lede, description, tenet section, Further Reading glosses) and grepped the corpus for the withdrawn string.
- **todo.md.** I checked every candidate locus against the open section (L1–L9646) by substring. Queued loci are listed under *Carried*, not counted.
- **Rules applied.**
  - Rival, steelman and quoted-opponent voice is not flagged.
  - Honest non-discrimination is never flagged.
  - Before calling a sentence over-reach, I read the page's own concession to its end.
- **Word deltas and headroom.** Word deltas are whitespace splits, matching `count_words`. None of the NEW strings carries inline code or a URL. Headroom is from `analyze_length` at 18:15Z, with gate `>=` and headroom = hard − 1 − count. Hard limits: topics 4,000, concepts 3,500, voids 3,000, apex 5,000.

| Sweep | Scope | Hits | Result |
|---|---|---|---|
| Tenet 5 scope ("binds/governs/constrains only the Map", "only the Map's reasoning", "not its critics") | 88 pages | 0 | Clean |
| "exclusion principle" | 88 pages | 1 | observation-and-measurement L112: IIT's information-exclusion, not closure |
| "opposite of what illusionism predicts" | live corpus | 0 | Clean (12-11 P5 landed) |
| Withdrawn Born-rule premise ("Born-rule recovery requires/needs", "cross-branch personal-identity relation", "double-duty") | live corpus | 0 | Clean. The 8 "double duty" hits are unrelated. |
| "[Dualism](/tenets/#dualism\) and [[tenets#^no-many-worlds" (further-fact "I" credited to Dualism) | live corpus | 1 | metaphysics-of-composition L99: openly tenet-driven, not the further-fact "I". Clean. |
| "If X were epiphenomenal … coincidental / no reason" family | 88 pages | 2, plus 1 found by reading | trilemma L54 (queued, P3 ~L281); phenomenology-of-consciousness-doing-work L58 (W4); deliberation L139 (queued, P3 ~L2485) |
| Posit as result ("does real/genuine causal work", "doing causal work") | 88 pages | 19 lines | Live: phenomenology apex L76 (W4), translation L157 (W5), expertise L136 (W7). Glosses: authority-of-formal-systems L147 (W14), phenomenology apex L183 (W4). The rest are framed as posit or conditional. |
| Bandwidth as measured conscious channel ("universal ceiling", "causally real", "consciousness operates at … 10 bits", "conscious output … evidence") | live corpus | 5 | consciousness-bandwidth-architecture L55, L159; delegatory-causation L154; hard-problem L270; resolution-void L62 (W1) |
| Math-ontology overclaim ("implies a position on …", the 12-11 synthesis C1 string) | live corpus | 3 | mathematical-structure L171 (in-page sibling of the 12-13 fix), concession-convergence L44, L125 (W14) |
| "affects quantum probabilities" | 88 pages | 2 | necessary-opacity L160, self-opacity L162 (12-11 Note 2 carry; Note 16) |

## Errors

None.

## Warnings

Each Warning gives the rung the sentence earns on the ladder in `project/evidential-status-discipline` (compatible / suggestive / discriminating).

### W1. Bandwidth re-grade siblings: `concepts/consciousness-bandwidth-architecture` L159 and L55, `concepts/delegatory-causation` L154, `voids/resolution-void` L62, `topics/hard-problem-of-consciousness` L270, `topics/bandwidth-of-consciousness` L67 (Bidirectional, Dualism). Priority 1
- **Quotes**:
  - bandwidth-architecture L159 "consciousness-to-brain at ~10 bits per second. Both directions are causally real; they differ in bandwidth by eight orders of magnitude."
  - bandwidth-architecture L55 "The outbound channel carries conscious influence into the physical world." and "found a universal ceiling of approximately 10 bits per second"
  - delegatory L154 "—consciousness operates at roughly 10 bits per second—"
  - resolution-void L62 "characterising this bottleneck suggest that consciousness does not process individual sensory data points at all but operates at a policy level"
  - hard-problem L270 "The 100-million-fold gap between sensory input and conscious output as evidence for interface dualism"
  - bandwidth-of-consciousness L67 "readings arguably accommodate with less strain."
- **Issue**: Each of these strings is what the window's bandwidth refines removed:
  - `b7bef8388d` deleted "Both directions are causally real" from `bandwidth-of-consciousness` L231. The page now says "The tenet, not the figure, supplies that causal reading".
  - `b913de7217` deleted "universal ceiling" and the identity-theory "discontinuity" from L227/L229.
  - `ff4a2e98bd` replaced "consciousness appears to operate at roughly 10 bits per second" on `delegation-meets-quantum-selection` with "the information throughput of human behaviour, conscious report included, is roughly 10 bits per second" (L82).
  - In-page conflicts:
    - bandwidth-architecture's own L59: "The step from "behavioural ceiling in conscious tasks" to "bandwidth of conscious influence" is an interpretation, not a direct measurement".
    - bandwidth-of-consciousness L165: "the Map has accordingly withdrawn the bandwidth argument as a discriminator".
    - resolution-void L62 is three sentences after the 12-13 deep review's "A behavioural output rate is not the information content of experience".
- **Rung earned**: compatible, all six.

### W2. [concepts/many-worlds.md](/concepts/many-worlds/) L45, L63, L126, L186 (No Many Worlds; in-page siblings of the 12-12 `9c579972ae` rewrite). Priority 2
- **Quotes**:
  - L45 "The rejection is principled: MWI leaves the indexical question open, rests on contested probability recoveries, and gives consciousness no role in the physics."
  - L63 "This doesn't match the phenomenology." and "that suggests a [haecceitistic](/concepts/haecceity/) truth about which branch is yours, unavailable to branch-egalitarian MWI."
  - L126 "This fundamental incompatibility motivates the tenet-level rejection."
  - L186 "The indexical identity problem, the probability problem, and the failure to explain consciousness motivate rejecting MWI despite its mathematical elegance."
- **Issue**: The rewrite made L82 say "Tenet 4 rests on this indexical objection, not on Everettian probability". L88 says branch-local *de se* attribution "already secures" felt-singularity claims.
  - The lede (window-edited) and the tenet paragraph still give three co-equal grounds.
  - L126 grounds the tenet in its clash with Tenet 3.
  - L63 reads a felt datum as suggesting what L88 says MWI accommodates.
  - `tenets.md` L117 and L145 rest the rejection on the indexical objection alone. L119 makes the multiplicity complaint a registered cost.
- **Constraint**: headroom 17 (3,482/3,500).
- **Rung earned**: n/a for L45/L126/L186 (misstated ground); compatible for L63.

### W3. [apex/one-world-wager.md](/apex/one-world-wager/) L112 (Dualism / Posit One; in-page sibling of the 12-14 L56 fix `eafca02522`). Priority 2
- **Quote**: "supplies the first-person realism that makes the vertiginous question a datum rather than a confusion"
- **Issue**: The page's L84 says "By Tenet 5's own discipline, even the claim that the indexical question is meaningful is a posited premise, not a neutral datum." It also says "The Map endorses that conception on independent grounds in its agency and subjecthood work, not from within Tenet 4". `tenets.md` L121 places the determinate "I" in Posit One. L172 says determinate first-person phenomenal facts are available branch-relatively, so irreducibility alone does not make the question a datum. The 13:41Z fix added Posit One at L56 and left this paragraph.
- **Related**: L48 maps List's "first-person realism" to "Tenet 1" alone. That is defensible, because List's thesis is about first-person facts, not the further fact. No change is needed there.
- **Rung earned**: n/a (misattributed dependency).

### W4. [apex/phenomenology-of-consciousness-doing-work.md](/apex/phenomenology-of-consciousness-doing-work/) L58, L76, L119, L175, L183 (Bidirectional, Occam; in-page and cross-page siblings of `f9571d6150`/`4a51facbe8`, `b590cb7317` and `71dbc1e059`). Priority 3
- **Quotes**:
  - L58 "Under epiphenomenalism there is no reason the phenomenological profile should" and "That systematic tracking is a brute coincidence if consciousness is disconnected from the processes it mirrors"
  - L76 "felt effort is wired into the regulatory chain, doing causal work even where it does not transparently report on its own machinery."
  - L119 "Epiphenomenalism predicts the voluntary/involuntary distinction should be phenomenological decoration on functionally identical processes — and the distinction is plainly more than decoration."
  - L175 "or why evolution would produce such elaborate phenomenology for a causally inert process" and "Sometimes the more complex explanation — that consciousness does genuine work and its phenomenology tracks that work — fits the evidence better."
  - L183 (Further Reading) "Why natural selection provides evidence that consciousness does real causal work"
- **Issue**:
  - **L58**: the lede is graded above the page's own L157 ("a brute, primitive regularity") and the description ("a brute, unexplained regularity"). `tenets.md` L101 grants the parallel that makes the tracking lawful, so "no reason" and "coincidence" overstate it.
  - **L119**: a strawman. The page's L141 says "an epiphenomenalist can grant the covert processing entire and deny only that its phenomenal character contributes". The same applies to voluntary imagery. The window re-grade one paragraph up makes imagery "fit the Map without evidencing it: the data leave the cause underidentified".
  - **L76**: the pre-fix wording of `concepts/mental-effort` L94 ("which fits its doing causal work without showing that it does") and `apex/testing-the-map-from-inside` L134 ("consistent with an interface reading, and equally with a common physical cause").
  - **L175**: the Occam paragraph conflates identity theory with a "causally inert process". L78 and L157 say identity theory expects the tracking. It also prefers the complex picture on fit, though L157 says that comparison "depends on independent arguments". The 12-11 P3(b) fix to testing-the-map L258 removed the same move.
  - **L183**: L155 says the evolutionary case "cannot by itself tell interaction from identity".
- **Coordination**: the open P3 ~L266 adds ≤ +25 words to L119's paragraph (Dupont 2024). The item below edits only L119's first sentence.
- **Rung earned**: compatible.

### W5. [topics/consciousness-and-the-phenomenology-of-translation.md](/topics/consciousness-and-the-phenomenology-of-translation/) L157, L109, L149, L161 (Bidirectional, Dualism, Occam; in-page siblings of `23ddbebaed`/`691122b9fa`). Priority 4
- **Quotes**:
  - L157 "This cascade of conscious acts — each phenomenally marked — is mental causation producing physical outcomes (the translated text). Translation is perhaps the clearest everyday example of consciousness doing cognitive work that cannot be delegated to unconscious processing."
  - L109 "The translator's experience of the remainder is evidence that meaning is not information"
  - L149 "This comparison offers indirect evidence for [cognitive-phenomenology](/concepts/cognitive-phenomenology/): the distinctive quality"
  - L161 "applies to theories of meaning that treat translation as straightforward information transfer."
- **Issue**:
  - The window re-graded L155 to "so the remainder is consistent with Dualism without settling the case for it".
  - L87 says "the comparative evidence leaves an accompaniment reading intact". L111 says "the remainder is compatible with both readings". L147 says the literary gap is "equally what a deflationary reading predicts".
  - L157 states the Tenet 3 posit as a result (`tenets.md` L95). Its "cannot be delegated" sits beside the page's own record of machine translation.
  - L161 aims Tenet 5 at the rival only (`tenets.md` L145).
- **Rung earned**: compatible.

### W6. [topics/cognitive-phenomenology-and-the-irreducibility-of-thought.md](/topics/cognitive-phenomenology-and-the-irreducibility-of-thought/) L105, L3, L99 (Dualism; in-page siblings of `eb965f3ed5`). Priority 4
- **Quotes**:
  - L105 "Research on the [amplification thesis](/concepts/consciousness-as-amplifier/) provides empirical support for the scope of cognitive phenomenology." and "If this is correct, the active work of thinking is phenomenally conscious."
  - L3 (description) "the very experience of understanding — a challenge it cannot meet."
  - L99 "requires the very cognitive phenomenology materialism cannot accommodate."
- **Issue**:
  - The 12-12 refine made L109 say "The evidence concerns conscious *access*, though" and "so the step to phenomenal character is the Map's reading, not the data's". L105 draws the phenomenal conclusion from the same load paradigms four lines earlier.
  - The register entry naming this page as "Argued in", [P-TU1](/positions/thought-and-understanding/#p-tu1) (`positions/thought-and-understanding` L43), says "first-person texture constrains rival accounts without establishing irreducibility or causal efficacy". The description's "cannot meet" and L99's flat "cannot accommodate" go further.
- **Rung earned**: compatible.

### W7. [voids/expertise-and-its-occlusion.md](/voids/expertise-and-its-occlusion/) L136, L153, L152 (Bidirectional; in-page siblings of the 12-13 deep review `19242f88ac`). Priority 5
- **Quotes**:
  - L136 "Consciousness causally shapes skills during learning through attention, error correction, and deliberate practice via [skill-delegation](/concepts/skill-delegation/)" and "is what the Map's interface picture expects"
  - L153 "Choking as evidence for mental causation and the lock in action"
  - L152 "How the stages of skill acquisition challenge epiphenomenalism"
- **Issue**:
  - The deep review re-graded L134 ("so the dissociation is common ground and does not discriminate") and the end of L136 ("and the choking evidence fits, without showing, a persisting interface").
  - L136's opening still states the posit flatly (`tenets.md` L95). Its "expects" is also expected by the workspace accounts L134 names.
  - The two Further Reading glosses keep the old grade.
- **Related, Note-level**: L126 "consciousness attempting to re-enter degrades performance" keeps the un-calibrated "degrades" that the review moved to "can" at L56/L84. L146 does the same with "consciousness cannot inspect automated skill without disrupting".
- **Constraint**: headroom 27.
- **Rung earned**: compatible.

### W8. [voids/self-maintained-cognitive-limits.md](/voids/self-maintained-cognitive-limits/) L215 (No Many Worlds), plus L64, L142, L151 (siblings of the window's description re-grade, `b19288795e`). Priority 5 (L215 only)
- **Quotes**:
  - L215 "connects through the rejection of explanatory shortcuts" and "Many-worlds would dissolve defended territory by realising every quantum-possible cognitive state in some branch"
  - L64 "Some cognitive limits are not walls consciousness encounters but walls consciousness builds."
  - L142 "The convergence supports a stronger claim than mere defence: consciousness is itself implicated in the blocking"
  - L151 "The common thread is agency. Consciousness participates in its limitation"
- **Issue**:
  - **L215** grounds Tenet 4 in "explanatory shortcuts", not the indexical objection (`tenets.md` L117, L145). Each branch's subject would still meet its own defended territory, so nothing is "dissolved". The 12-12 deep review re-graded this sentence and left the ground.
  - **L64, L142 and L151** state as fact what the re-graded description ("whether consciousness helps maintain…") and L203 ("The hypothesis remains speculative; most slippage has mundane explanations.") hold open.
- **Constraint**: headroom 19.
- **Rung earned**: n/a for L215 (misstated ground); compatible for the rest.

### W9. [voids/voids-between-minds.md](/voids/voids-between-minds/) L147 and L71 (Bidirectional, Dualism; siblings of the 12-12 deep review `651907a945`). Priority 5 (L147 only)
- **Quotes**:
  - L147 "The emergent dynamics of genuine encounter, where both participants are transformed, suggest mutual causal influence between consciousnesses."
  - L71 "Even granting that other minds exist, the encounter still delivers what no inference can"
- **Issue**:
  - The review made L155 read "that coheres with the dualist reading without supporting it against rivals" and L99 "may not be capturable".
  - Mutual transformation through speech and gesture is what physicalism, and epiphenomenalism with the parallel (`tenets.md` L101), predict too. The source the page uses (Schilbach et al.) is naturalist.
  - Voids support no tenet ([P-V3](/positions/voids-as-evidence/#p-v3)).
- **Constraint**: headroom 4.
- **Rung earned**: compatible.

### W10. [voids/suspension-void.md](/voids/suspension-void/) L136 and L132 (No Many Worlds, Dualism; siblings of the 12-14 deep review `c26be8a409`). Priority 5 (L136 only)
- **Quotes**:
  - L136 "borne *here* and not duplicated by counterparts elsewhere—is consistent with the Map's preferred indexical reading and not transparently consistent with branch-relative MWI ascription."
  - L132 "That externality echoes the dualist gap between what bears phenomenal access and what is phenomenally accessed, suggestively rather than demonstratively."
- **Issue**:
  - **L136** reads Tenet 4 off a felt datum, which each branch's subject would report as borne "here". "Not duplicated by counterparts" assumes the conclusion. The paragraph's own first clause grants that branch-relative indexicality "already accommodates the bare singularity claim".
  - The review's stability note ("MWI defender: bedrock") concerns the defender's objection. This finding concerns the Map's own inference.
  - **L132** claims "suggestively" with no discriminator. L78 concedes "a purely physical operating/monitoring architecture would exhibit the same self-defeat". The review re-graded the neighbouring L134 to "fits … without evidencing it".
- **Constraint**: headroom 2. The L136 fix below is net −3.
- **Rung earned**: compatible.

### W11. [apex/competency-without-felt-experience.md](/apex/competency-without-felt-experience/) L3, L42, L49, L133 (Dualism, Bidirectional; siblings of the 12-11 apex-evolve re-grades at L75/L93)
- **Quotes**:
  - L3 (description) "cognitive-grade competency is realised without, on the Map's framework, felt experience"
  - L42 (apex_thesis) "is realised across the whole tree of life without, on the Map's framework, felt experience"
  - L49 "The Map draws two structural conclusions from that. First, the consciousness-physical interface is tied to specific neural machinery rather than to functional competence in general (Tenet 3)."
  - L133 "competence and experience could not come apart as cleanly as they do here" and "indeed it is what dualism leads one to expect"
- **Issue**:
  - The page says L77 "It is what the Map's neural-interface commitment *licenses withholding*.", L109 "At no rung has the Map shown that nothing is felt.", and L119 "which leaves a neural interface and experience-in-a-particular-architecture undiscriminated by the data".
  - The description and thesis say the framework licenses absence. L49 states neural specificity as a conclusion drawn from the ladder. L133 assumes absence at these rungs, and calls the pattern what dualism "leads one to expect" in the same sentence that grants the organizational-invariance functionalist predicts it.
- **Rung earned**: compatible.

### W12. [apex/testing-the-map-from-inside.md](/apex/testing-the-map-from-inside/) L220 and L250 (Bidirectional, Dualism; residues of the 12-12 and 12-14 fixes)
- **Quotes**:
  - L220 "This is why the Map rests its case on *convergence* across these tests rather than on any single one: the cumulative pattern above is harder to explain away than any datum taken alone."
  - L250 "trained introspection reveals rather than creates these features."
- **Issue**:
  - **L220**: L48 says the tests cannot adjudicate against "an identity, functional, or higher-order physical reading that predicts the same felt contrasts" and are "not … a way of confirming the Map from the inside". A reading that predicts each contrast predicts their conjunction, so "the Map rests its case" on the conjunction contradicts L48. `b590cb7317` re-graded the end of L220 and left this sentence.
  - **L250**: the 12-14 fix made L205 say the Map "expects" training to sharpen the distinction, and "the sharpening is no evidence against" current illusionisms. The Dualism paragraph still states the veridical reading flatly.
- **Coordination**: the open P3 ~L281 owns the L218 bullet; P3 ~L8349 owns L182.
- **Constraint**: headroom 459.
- **Rung earned**: compatible.

### W13. [concepts/russellian-monism.md](/concepts/russellian-monism/) L133 (Occam; in-page sibling of the 12-14 grade sentence L137 and of `positions/replies-to-rivals` [P-RR4](/positions/replies-to-rivals/#p-rr4))
- **Quote**: "Both agree apparent simplicity is unreliable. The Map applies this more consistently: if physicalism's simplicity is illusory, so may be monism's." and "The [tenet](/tenets/#occams-limits) warns against this trade-off."
- **Issue**: The paragraph turns Tenet 5 on the rival only. It then counts the combination problem's explanatory complexity against monism, which is itself a simplicity appeal. [P-RR4](/positions/replies-to-rivals/#p-rr4)'s *Does not claim*, transcribed from the hub on 12-14, says "that the Map is simpler ("no parsimony-based reason favours either view")". The topics hub L148 says "The underdetermination is symmetric". `tenets.md` L145 binds both sides.
- **Constraint**: headroom 328.
- **Rung earned**: n/a (asymmetric Tenet 5).

### W14. Math-ontology overclaim residue (Dualism; 12-11 synthesis C1, siblings of `ab6da26808` and `a782f8be32`): `topics/mathematical-structure-of-the-consciousness-physics-interface` L171, `topics/concession-convergence-philosophy-of-mathematics` L44 and L125, `topics/consciousness-and-the-authority-of-formal-systems` L147
- **Quotes**:
  - mathematical-structure L171 "How every major mathematical ontology implies a position on consciousness"
  - concession-convergence L44 "[implies a position on consciousness](/topics/consciousness-and-mathematics/)"
  - concession-convergence L125 "How each mathematical ontology implies a philosophy of consciousness"
  - authority-of-formal-systems L147 "Mathematical insight and creativity as evidence for consciousness doing causal work"
- **Issue**:
  - `ab6da26808` (12-13) replaced "implies a position on what consciousness does" with "owes an account of what the mind does" at mathematical-structure L146. Its own Further Reading gloss, 25 lines below, kept the old claim.
  - concession-convergence (off-window) carries it twice.
  - The authority gloss contradicts CM's re-graded Bidirectional paragraph (L192, "unless an epiphenomenalist parallel produces the same effects").
  - All three 12-11 outer reviewers flagged the overclaim.
- **Constraint**: mathematical-structure headroom 61; concession-convergence 1,284.
- **Rung earned**: compatible.

### W15. [topics/consciousness-epistemology-extended-cognition.md](/topics/consciousness-epistemology-extended-cognition/) L76, L90, L94 (Dualism; in-page siblings of `4f4da99d9a`)
- **Quotes**:
  - L76 "P-consciousness—the qualitative character of experience—depends on consciousness itself, which no physical extension can replicate."
  - L90 "Opacity reinforces the case against extended consciousness."
  - L94 "The Unfinishable Map interprets the extended cognition debate as converging with its foundational commitments in three ways."
- **Issue**:
  - The refine made L96 say "The reading is not forced, and this article's own central citation shows why". It made L98 say the reading supports Tenet 3 "only with a further premise", and L100 say the debate "does not illustrate parsimony failing". It also deleted the notebook-as-experiencer framing.
  - L76 is a flat necessity claim.
  - L90 argues against a claim (notebook experience) the page no longer attributes to the thesis.
  - L94 and L102 ("this convergence") frame the section at the old grade.
- **Constraint**: headroom 1,413.
- **Rung earned**: compatible.

### W16. [voids/epistemological-limits-occams-razor.md](/voids/epistemological-limits-occams-razor/) L36 (Occam; in-page sibling of the 12-12 deep review's "lacks" → "may lack")
- **Quote**: "Pattern compression serves biological fitness. It does not serve metaphysical truth."
- **Issue**: `tenets.md` L133 calls the razor "a useful heuristic but not a law of nature", and L147 "a defeasible heuristic". The page's own L38 says Quine's Darwinian defence "defends reliability, not access". Both are stated as conditional or as may-claims. The flat denial would undercut the Map's own metaphysical reasoning as well. The deep review moved L40 and L102 to "may".
- **Constraint**: headroom 42.
- **Rung earned**: n/a (overstates the tenet).

### W17. [topics/hylomorphic-dualism-and-the-interaction-problem.md](/topics/hylomorphic-dualism-and-the-interaction-problem/) L73 (Dualism scope; older text)
- **Quote**: "both reject the Cartesian picture of two complete substances piloting each other"
- **Issue**:
  - `tenets.md` L53 is neutral between substance and property dualism. L57 records a substance-leaning sub-reading in the agency cluster.
  - The page's own L39 says "The Map, like the Cartesian, accepts that if mind influences matter there must be a *how*".
  - The sentence attributes to the Map a rejection its tenets do not make.
- **Rung earned**: n/a.

## Notes

1. **`bandwidth-of-consciousness` L229 (Tenet 2).** "so the tenet's "smallest possible influence" may find its empirical expression in Zheng and Meister's behavioural ceiling" reads Tenet 2's minimality as information rate. `tenets.md` L69 makes it empirical-constraint minimality. This belongs to the open P1 NEEDS-HUMAN (doctrine) on Tenet 2 minimality (todo ~L8622), and is not queued separately here. The page is over its hard limit (4,155/4,000).
2. **`epistemological-limits-occams-razor`.**
   - L30 "demonstrate that Occam's Razor cannot settle the consciousness debate". "argue" would match L98's "chosen starting points".
   - L88 "where parsimony bias has no purchase" omits the illusionist's reading of givenness (`tenets.md` L55).
   - L94 "arguments from parsimony against dualism are not merely *weak* — they are *suspect in principle*" runs one way. L44 restores symmetry elsewhere on the page.
3. **Palette re-grade cross-page residue (Tenet 5).**
   - `palette-extension-void`:
     - L105 "finds an unusually clean instance here", although the same paragraph now has parsimony "standing aside for an experiment still to be run".
     - L121 gloss "Parsimony as selector, not truth-tracker".
     - L45 "the record runs the other way".
   - Other pages:
     - `modality-void` L110 "the [palette extension void](/voids/palette-extension-void/) remains the clean case" (off-window).
     - `fusion-void` L103 "treats the razor as a cognitive bias in theory choice", which drops the target page's "may".
     - `voids.md` L307 "The capacity face is deflating fast" (not a tenet issue).
4. **`mattering-void`.**
   - L114: the conditional pairs "computationally specified" with an obstacle for *physicalist* reduction. L80 (window) says non-computability "tells against computationalism rather than physicalism". The pairing is harmless as a conjunctive antecedent, but loose.
   - L118 states the decomposition dilemma flatly.
   - L120 "but then they would not be me" reads Tenet 4 off identity-through-caring without naming Posit One.
5. **`meta-epistemology-of-limits`.**
   - L148 "consciousness exists, the hard problem is real" is offered as confident first-order knowledge. L162 calls the gap "a chosen starting point".
   - L174 "the situation the suspended position predicts". All three verdicts accommodate it (L162).
6. **`resolution-void`.**
   - L100 "Consciousness can only direct what it can discriminate." states the posit as operative.
   - L120 gloss "the same magnitude in cardinal perception that the bandwidth bottleneck registers in deliberate selection". The 12-13 review's stability note forbids "the same magnitude".
7. **`anesthesia-void`.**
   - L161 "one of the richest sites for [altered-states-as-interface evidence](/apex/altered-states-as-interface-evidence/)" sits beside L98 ("theory-neutral") and L138 ("fits, without evidencing").
   - L102 "each disable a specific interface channel" was left deliberately by the 12-13 review.
8. **`boundary-and-projection`.**
   - L128 answers the interface conjunct with Tegmark alone. The page has 0 "post-decoherence" hits (`tenets.md` L77).
   - The paragraph is a four-conjunct conditional, and the 12-13 review's stability note fences it ("the converged MQI conditional"). So this is a Note.
   - Similarly fenced: L126 "You cannot observe yourself influencing quantum outcomes", L114 "Architectural, not contingent." and L82 "confirm". Headroom 1.
9. **`observer-selection-void` L42.** It glosses the indexical objection as "after a measurement you find yourself in exactly one outcome", a datum every branch observer shares. The page draws no inference from it (L90 forgoes the credence argument), and `one-world-wager` L54 uses the same fission phrasing. Optional, at 0 words: "nothing in many-worlds says why *I* am this branch's observer".
10. **`voids-between-minds`.**
    - L151 "has no answer but feels profoundly meaningful" certifies the question from a feeling. `tenets.md` L121 calls its meaningfulness "a posited claim".
    - L105 "cannot be fully rendered" is an in-page sibling of L99's "may not be capturable".
11. **`local-tomography-…` L84.** "the formal fingerprint of dualist holism" sits beside the re-graded "is one formal shape a non-physical substrate could take". L46/L52 show that real quantum theory fails local tomography for purely physical composites.
12. **`competency-without-felt-experience` L131.** "declining to multiply interfaces" is Occam's wording for what L135 says rests on "Tenet 2's allocation rule rather than on simplicity".
13. **`many-worlds`.**
    - L132 "The indexical problem persists whether consciousness is "real" or "illusory."" overstates against an illusionist who also deflates the self (`tenets.md` L121–L123).
    - L106 says the recoveries depend on premises the Map rejects, while L88 says the recovery "neither secures nor excludes that further fact".
14. **`tool-that-cannot-say-its-user`.**
    - L120 "The tool account predicts all of it cheaply" still names only the constitution view as rival. This is the 12-11 Note 14 carry.
    - The Occam paragraph (L138) prefers the complex picture "for what the simple ones cannot say", though L122 grants "Each face, taken singly, can be absorbed by a determined physicalism".
15. **`phenomenology-of-consciousness-doing-work` L171 (Tenet 2).** It maps effort and holding onto Zeno only. The body's L99 names post-decoherence selection "most likely".
16. **"affects quantum probabilities"** (12-11 Note 2 carry): `necessary-opacity` L160 and `self-opacity` L162 are unchanged.
17. **`concession-convergence-philosophy-of-mathematics`** (off-window, not read in full):
    - the description "converging on the irreducibility of conscious mathematical understanding";
    - L116 "consciousness is irreducible not only to physics but to formal description generally";
    - L120 "The Map interprets the cross-domain convergence as evidence".
    
    These want a full read against L94's own common-cause-null section.
18. **`self-and-self-consciousness` L192** (12-11 Note 16 carry): "Reflective self-consciousness enables deliberate choice" is still ungraded under the Tenet 3 heading. The rest of the 12-11 W8 landed.

### Carried, already queued (not re-counted)
- `topics/trilemma-of-selection` L54 ("If effort is epiphenomenal decoration, this cross-domain coherence is coincidental") and `apex/testing-the-map-from-inside` L218 bullet: P3 ~L281.
- `topics/phenomenology-of-deliberation-under-uncertainty` L139 ("Estimation does causal work"; was L138), the 12-11 L128/L138 carry: P3 ~L2485.
- `voids/acquaintance-void` L157 (12-11 W11): P3 ~L7991.
- `apex/phenomenology-of-consciousness-doing-work` L119 aphantasia sentence: P3 ~L266.
- `apex/one-world-wager` L54 ("Vaidman's caring measure"): P3 ~L9264.
- `topics/russellian-monism-versus-bi-aspectual-dualism` description and L68: P3 ~L3401.
- Tenet 2 minimality: P1 NEEDS-HUMAN ~L8622.
- **12-11 Warnings not re-read.** W7, W9, W10, W12–W27 are all still live (each string count 1). W9, W10, W13 and W18 have related open tasks (~L5137, ~L369, ~L5941, ~L2113), but those tasks target other loci. Their tenet loci were not re-checked here.

## Files Passing All Checks

54 of the 88 pages have no Warning or Note:
- **Apex:** authority-of-form, contemplative-path, medium-status-voids-in-cognition.
- **Concepts:** attention-as-interface, brain-interface-boundary, causal-consistency-constraint, cognitive-phenomenology, diverging-worlds-everettianism, embodied-cognition, galilean-exclusion, generalised-probabilistic-theories, intersubjectivity, mental-effort, mine-ness, pairing-problem, phenomenal-overflow, problem-of-other-minds.
- **Positions:** positions, quantum-interface, replies-to-rivals.
- **Topics:** aesthetics-and-consciousness, basal-and-bioelectric-cognition, buddhist-perspectives-on-meaning, consciousness-and-mathematics, consciousness-interface-development, delegation-meets-quantum-selection, dual-domain-capabilities-in-proprioception-and-spatial-imagination, phenomenal-authority-and-first-person-evidence, phenomenology-of-anticipation, phenomenology-of-attention-to-absence, probability-problem-in-many-worlds, qm-interpretations-beyond-many-worlds, quantum-darwinism-and-consciousness, self-reference-and-the-limits-of-physical-description, surprise-prediction-error-and-consciousness, the-psychophysical-control-law, time-symmetric-selection-mechanism.
- **Voids:** beloved-void, binding-void, commensurability-void, consciousness-only-territories, embodiment-cognitive-limits, inaccessible-past, ineffable-encounter-void, intrinsic-nature-void, mapping-mind-space, observation-and-measurement-void, recursion-void, sleep-consciousness-void, stereopsis-void, temporal-void, three-kinds-of-void, wakefulness-void, what-voids-reveal.

Of the other 34, three carry only queued items: trilemma-of-selection, phenomenology-of-deliberation-under-uncertainty and acquaintance-void.

Models of the grade worth copying:
- `concepts/mental-effort` L94: "which fits its doing causal work without showing that it does"
- `topics/delegation-meets-quantum-selection` L82: "the information throughput of human behaviour, conscious report included, is roughly 10 bits per second"
- `topics/quantum-darwinism-and-consciousness` L104: "so the gap's existence is consistent with the Dualism tenet but does not count as evidence for dualism"
- `voids/sleep-consciousness-void` L139: "implicated, though the void is compatible with it, not evidence for it"
- `concepts/russellian-monism` L137: "Russellian monism is not refuted here and remains a live rival"
- `concepts/attention-as-interface` L153: "That it does causal work is the hypothesis's proposal, not what the feeling shows."

## Not Done

- **Reference lists and video blocks were not read.** Citation metadata was not checked.
- **Reading was split.** I read 7 pages myself in full or by section. Four scanning subagents read 20 pages, one reader per page. The other 61 I read by word diff, plus their tenet sections where the diff touched tenet prose. A defect in unchanged prose on those 61 pages would be found only if a sweep caught it. I re-read at source every finding reported here, but not the subagents' clean verdicts.
- **Off-window pages** in W1, W14 and Note 17 were read only at the flagged paragraph and its neighbours: consciousness-bandwidth-architecture, delegatory-causation, hard-problem-of-consciousness, concession-convergence, modality-void and fusion-void.
- **No changes made.** No article, position, todo entry or research note was edited. No tasks were minted. No commit.

## Priority List

Rules for all five items:
- Re-grep each OLD (each was `str.count == 1` at 18:2xZ) and print its whole paragraph before editing.
- Never concede epiphenomenalism. Tenet 5 binds parsimony appeals on either side (`tenets.md` L145). Tenet 4 rests on the indexical objection, and the further-fact "I" is Posit One's (L57, L121).
- No "This is not X. It is Y."; no "load-bearing". Do a pronoun and next-sentence check after each replacement.
- Word deltas are whitespace splits, and no NEW carries inline code. Headroom is from `analyze_length` at 18:15Z (gate `>=`; headroom = hard − 1 − count).
- Set `ai_modified` from `date -u`. Append the executing model to `ai_system` only if it is absent from the whole string. Use the changelog heading `## YYYY-MM-DD HH:MM UTC - refine-draft`, then sync and verify the hugo copies.

### 1. Bandwidth re-grade siblings (W1). Four sibling files plus the re-graded page's own lede, net +10 across the five. Split per file if needed.
- **Problem**: The 12-12/12-13 refines removed these strings from `bandwidth-of-consciousness` and `delegation-meets-quantum-selection`; the copies survive. The models are `bandwidth-of-consciousness` L231 ("The tenet, not the figure, supplies that causal reading") and `delegation-meets-quantum-selection` L82.
- **(a) [concepts/consciousness-bandwidth-architecture.md](/concepts/consciousness-bandwidth-architecture/).** Net +2; headroom 8 (3,491/3,500).
  - **L159 OLD**: `The asymmetry defines the two directions' architecture: brain-to-consciousness at ~10⁹ bits per second, consciousness-to-brain at ~10 bits per second. Both directions are causally real; they differ in bandwidth by eight orders of magnitude.`
  - **L159 NEW**: `On the tenet's reading, the ~10 bits per second behavioural ceiling bounds the consciousness-to-brain direction against ~10⁹ bits per second inbound; the tenet, not the figure, supplies that causal reading.` (−3)
  - **L55 OLD**: `The outbound channel carries conscious influence into the physical world. Zheng and Meister's 2025 *Neuron* perspective quantified this across`
  - **L55 NEW**: `On the Map's reading, the outbound channel carries conscious influence into the physical world. Zheng and Meister's 2025 *Neuron* perspective measured behavioural throughput across` (+5)
  - **L55 OLD**: `and found a universal ceiling of approximately 10 bits per second.` **NEW**: `and found a common ceiling of approximately 10 bits per second.` (0)
  - **Checks**: L159 ends its paragraph. At L55 the rest of the paragraph (Hick, Hyman, Coupé) stands. L59's "is an interpretation, not a direct measurement" now agrees.
- **(b) [concepts/delegatory-causation.md](/concepts/delegatory-causation/) L154.** Net +6; headroom 8.
  - **OLD**: `—consciousness operates at roughly 10 bits per second—shapes how default profiles relate to conscious selection. Consciousness cannot take over`
  - **NEW**: `—behavioural throughput runs at roughly 10 bits per second—shapes how default profiles relate to conscious selection. If selection shares that bottleneck, consciousness cannot take over`
  - **Checks**: the next sentence ("The experience's causal profile … must be coarse-grained") stands as the consequence of the new conditional. The open P3 ~L8277 touches only L85.
- **(c) [voids/resolution-void.md](/voids/resolution-void/) L62.** Net +3; headroom 30.
  - **OLD**: `The [[bandwidth-of-consciousness|neural bandwidth constraints]] characterising this bottleneck suggest that consciousness does not process individual sensory data points at all but operates at a policy level — selecting among high-level action patterns through [[attention-as-interface|attentional mechanisms]] while the brain handles fine-grained execution autonomously.`
  - **NEW**: `On the Map's reading, the [[bandwidth-of-consciousness|neural bandwidth constraints]] characterising this bottleneck fit a consciousness that operates at a policy level — selecting among high-level action patterns through [[attention-as-interface|attentional mechanisms]] while the brain handles fine-grained execution — though serial-workspace accounts predict the same coarse channel.`
  - **Checks**: the sentence ends the paragraph. Leave the 12-13 review's L60/L61 wording untouched.
- **(d) [topics/hard-problem-of-consciousness.md](/topics/hard-problem-of-consciousness/) L270 (Further Reading).** Net +1; headroom 239.
  - **OLD**: `— The 100-million-fold gap between sensory input and conscious output as evidence for interface dualism`
  - **NEW**: `— The 100-million-fold gap between sensory input and behavioural output, a constraint every account must accommodate`
- **(e) [topics/bandwidth-of-consciousness.md](/topics/bandwidth-of-consciousness/) L67 (lede).** Net −2. The page is OVER its hard limit (4,155/4,000), so the edit must be net ≤ 0, and it is.
  - **OLD**: `readings arguably accommodate with less strain.`
  - **NEW**: `readings accommodate no better.`
  - **Checks**: the sentence reads "…a datum both production and interface readings must account for, and which the filter and interactionist readings accommodate no better." It now agrees with L151 ("accommodation, not discrimination") and L165.
- **Coordination**: do not touch L229 (Tenet 2 minimality); it belongs to the NEEDS-HUMAN at ~L8622.

### 2. Tenet 4 grounds: [concepts/many-worlds.md](/concepts/many-worlds/) L45, L63, L126, L186 (W2) and [apex/one-world-wager.md](/apex/one-world-wager/) L112 (W3). Two files
- **(a) [concepts/many-worlds.md](/concepts/many-worlds/).** Net +13; headroom 17 (3,482/3,500).
  - **L45 OLD**: `The rejection is principled: MWI leaves the indexical question open, rests on contested probability recoveries, and gives consciousness no role in the physics.`
  - **L45 NEW**: `The rejection rests on the indexical question MWI leaves open; contested probability recoveries and consciousness's lack of physical role are costs, not grounds.` (0)
  - **L186 OLD**: `The indexical identity problem, the probability problem, and the failure to explain consciousness motivate rejecting MWI despite its mathematical elegance.`
  - **L186 NEW**: `The indexical identity problem carries the rejection; the probability problem and the failure to explain consciousness are registered costs.` (−1)
  - **L126 OLD**: `This fundamental incompatibility motivates the tenet-level rejection.` **NEW**: `This incompatibility is a cost; the tenet rests on the indexical objection.` (+5)
  - **L63 OLD**: `This doesn't match the phenomenology. You anticipate` **NEW**: `On the Map's reading, this misses the phenomenology. You anticipate` (+3)
  - **L63 OLD**: `that suggests a [[haecceity|haecceitistic]] truth about which branch is yours, unavailable to branch-egalitarian MWI.` **NEW**: `that the Map reads as a [[haecceity|haecceitistic]] truth about which branch is yours, though branch-local *de se* attribution accommodates it.` (+6)
  - **Problem**: `9c579972ae` made L82 read "Tenet 4 rests on this indexical objection, not on Everettian probability", and L88 grants that branch-local *de se* attribution "already secures" felt singularity. `tenets.md` L117/L119/L145 do the same.
  - **Checks**:
    - L126 and L63 each end their paragraph.
    - L186's next sentence ("Its full registration … is [The One-World Wager](/apex/one-world-wager/).") stands.
    - Leave L82, L88 and L73–L80 untouched.
- **(b) [apex/one-world-wager.md](/apex/one-world-wager/) L112.** Net +12; headroom 781.
  - **OLD**: `**[[tenets#^dualism|Dualism]]** supplies the first-person realism that makes the vertiginous question a datum rather than a confusion, and receives back a constraint:`
  - **NEW**: `**[[tenets#^dualism|Dualism]]** supplies first-person realism; the determinate subject that keeps the vertiginous question askable comes from [[tenets/background-commitments|Posit One]] and, as noted above, is a posit rather than a datum. Dualism receives back a constraint:`
  - **Problem**: L84 says "By Tenet 5's own discipline, even the claim that the indexical question is meaningful is a posited premise, not a neutral datum." `tenets.md` L121 places the determinate "I" in Posit One. The 13:41Z L56 fix (`eafca02522`) made the same move one section up.
  - **Checks**: "as noted above" is L84. The next sentence ("The branch-relative Everettian denies that constraint…") still refers to the constraint.
  - **Coordination**: the open P3 ~L9264 owns L54 only (Vaidman → Greaves).

### 3. [apex/phenomenology-of-consciousness-doing-work.md](/apex/phenomenology-of-consciousness-doing-work/) L58, L76, L119, L175 (W4). Net +6; headroom 168 (4,831/5,000)
- **(a) L58 (lede).** +2.
  - **OLD**: `Under epiphenomenalism there is no reason the phenomenological profile should` **NEW**: `Under epiphenomenalism only a primitive psychophysical law explains why the phenomenological profile should` (+3)
  - **OLD**: `— no reason effort should scale` **NEW**: `— why effort should scale` (−1)
  - **OLD**: `That systematic tracking is a brute coincidence if consciousness` **NEW**: `That systematic tracking is a brute regularity if consciousness` (0)
- **(b) L119.** +3.
  - **OLD**: `Epiphenomenalism predicts the voluntary/involuntary distinction should be phenomenological decoration on functionally identical processes — and the distinction is plainly more than decoration.`
  - **NEW**: `Epiphenomenalism grants that voluntary and involuntary imagery are functionally distinct processes and denies only that their phenomenal character contributes, as with cognitive motor dissociation below.`
- **(c) L76.** +6.
  - **OLD**: `felt effort is wired into the regulatory chain, doing causal work even where it does not transparently report on its own machinery.`
  - **NEW**: `felt effort is wired into the regulatory chain, which fits its doing causal work without showing that it does, since a common physical cause predicts the coupling equally.`
- **(d) L175 (Occam).** −5.
  - **OLD**: `Explaining away the profile as "what neural computation feels like" would be simpler, but it does not explain why the felt quality — as opposed to the functional registration — has the specific structure it does, or why evolution would produce such elaborate phenomenology for a causally inert process. Sometimes the more complex explanation — that consciousness does genuine work and its phenomenology tracks that work — fits the evidence better.`
  - **NEW**: `Reading the profile as "what neural computation feels like" is simpler, and identity theory expects the tracking too, as the Synthesis grants; what it leaves unexplained is why the felt quality, as opposed to the functional registration, has the structure it does. The tenet bars deciding by simplicity in either direction, so neither the identity reading's economy nor the Map's richer picture earns credit for it.`
- **Optional**: L183 gloss `Why natural selection provides evidence that consciousness does real causal work` → `Why natural selection bears on whether consciousness does real causal work` (−1).
- **Problem**:
  - L141 and L157 are the page's own grade ("an epiphenomenalist can grant the covert processing entire…"; "a brute, primitive regularity"; "depends on independent arguments").
  - (c) matches `concepts/mental-effort` L94.
  - (d) is the move the 12-11 P3(b) fix removed from `testing-the-map-from-inside` L258.
- **Checks**:
  - (a): the sentence after the lede edit ("The pressure falls on epiphenomenalism specifically…") stands.
  - (b): "The case admits three positions rather than two." precedes it and "Identity theory predicts…" follows. CMD is at L139–L141, below.
  - (c): the next paragraph ("An identity theorist or functionalist has a ready reply") stands.
  - (d) ends the tenet section.
- **Coordination**: the open P3 ~L266 adds ≤ +25 to L119's paragraph (Dupont 2024). Both fit: 4,831 + 6 + 25 = 4,862.

### 4. [P-TU1](/positions/thought-and-understanding/#p-tu1) siblings: [topics/consciousness-and-the-phenomenology-of-translation.md](/topics/consciousness-and-the-phenomenology-of-translation/) (W5) and [topics/cognitive-phenomenology-and-the-irreducibility-of-thought.md](/topics/cognitive-phenomenology-and-the-irreducibility-of-thought/) (W6). Two files
- **(a) translation L157, L109, L149, L161.** Net +28; headroom 456 (3,543/4,000).
  - **L157 OLD**: `This cascade of conscious acts — each phenomenally marked — is mental causation producing physical outcomes (the translated text). Translation is perhaps the clearest everyday example of consciousness doing cognitive work that cannot be delegated to unconscious processing.`
  - **L157 NEW**: `The Map reads this cascade of conscious acts — each phenomenally marked — as mental causation producing physical outcomes (the translated text). The phenomenology leaves an [[tenets#^tenet-3-epiphenomenalism|accompaniment reading]] intact, and machine translation runs much of the operation without it, so translation illustrates the tenet without evidencing it.` (+9)
  - **L109 OLD**: `The translator's experience of the remainder is evidence that meaning is not information` **NEW**: `The Map reads the translator's experience of the remainder as a sign that meaning is not information` (+4)
  - **L149 OLD**: `This comparison offers indirect evidence for [[cognitive-phenomenology]]: the distinctive quality` **NEW**: `This comparison fits [[cognitive-phenomenology]] without evidencing it: on the Map's reading, the distinctive quality` (+4)
  - **L161 OLD**: `applies to theories of meaning that treat translation as straightforward information transfer.` **NEW**: `binds both sides here: the container model's simplicity is no warrant for it, and the Map's phenomenal reading earns nothing for being richer.` (+11)
  - **Checks**:
    - L157 ends its paragraph.
    - L109's next paragraph (L111, "The inference is not forced, however…") now agrees.
    - At L161 the next sentence ("The simple model — meaning as content…") stands.
    - The No Many Worlds paragraph (L159) is clean; leave it.
- **(b) cognitive-phenomenology L105, L99 and description.** Net +22 body; headroom 1,120.
  - **L105 OLD**: `Research on the [[consciousness-as-amplifier|amplification thesis]] provides empirical support for the scope of cognitive phenomenology.` **NEW**: `Research on the [[consciousness-as-amplifier|amplification thesis]] bears on the scope of conscious access in cognition, which the Map reads as the scope of cognitive phenomenology.` (+10)
  - **L105 OLD**: `If this is correct, the active work of thinking is phenomenally conscious.` **NEW**: `If this is correct, the active work of thinking requires conscious access; whether that access is phenomenal is taken up below.` (+9)
  - **L99 OLD**: `requires the very cognitive phenomenology materialism cannot accommodate.` **NEW**: `requires the very cognitive phenomenology the Map holds materialism cannot accommodate.` (+3)
  - **L3 (description) OLD**: `the very experience of understanding — a challenge it cannot meet.` **NEW**: `the very experience of understanding — a challenge the Map argues it has not met.` (frontmatter; 0 body words)
  - **Checks**:
    - "taken up below" is L109 ("The evidence concerns conscious *access*, though…").
    - Leave L107, L109 and L131 (the 12-12 fix) untouched.
- **Problem**: `positions/thought-and-understanding` L43 ([P-TU1](/positions/thought-and-understanding/#p-tu1), which names both pages as "Argued in"): "first-person texture constrains rival accounts without establishing irreducibility or causal efficacy".

### 5. Deep-reviewed voids: Tenet 3 and 4 siblings. Four files, each a one-sentence fix
- **(a) [voids/expertise-and-its-occlusion.md](/voids/expertise-and-its-occlusion/) L136, L153, L152 (W7).** Net +8; headroom 27.
  - **L136 OLD**: `Consciousness causally shapes skills during learning through attention, error correction, and deliberate practice via [[skill-delegation]]; the skills then run without conscious supervision. This temporal pattern—intense causal engagement during acquisition, structural exclusion during performance—is what the Map's interface picture expects,`
  - **L136 NEW**: `On the Map's reading, consciousness causally shapes skills during learning through attention, error correction, and deliberate practice via [[skill-delegation]]; the skills then run without conscious supervision. This temporal pattern—engagement during acquisition, exclusion during performance—fits the Map's interface picture, though workspace accounts expect it too,` (+5)
  - **L153 OLD**: `Choking as evidence for mental causation and the lock in action` **NEW**: `Choking, which the Map reads as mental causation, and the lock in action` (+2)
  - **L152 OLD**: `How the stages of skill acquisition challenge epiphenomenalism` **NEW**: `Whether the stages of skill acquisition bear on epiphenomenalism` (+1)
  - **Checks**: L136 continues "…and the choking evidence fits, without showing, a persisting interface", which stands. The open P3 ~L146 touches only the research note and archives.
- **(b) [voids/self-maintained-cognitive-limits.md](/voids/self-maintained-cognitive-limits/) L215 (W8).** Net +4; headroom 19.
  - **OLD**: `connects through the rejection of explanatory shortcuts. Many-worlds would dissolve defended territory by realising every quantum-possible cognitive state in some branch; the tenet insists actuality matters—the specific avoidance constraining *this* mind is not interchangeable with alternatives.`
  - **NEW**: `bears on the void only lightly. Many-worlds would realise every quantum-possible cognitive state in some branch, yet each branch's subject would still meet its own defended territory, so the void does not discriminate; the tenet rests on the [[many-worlds-argument|indexical objection]].`
  - **Checks**: the sentence ends the tenet section. Optional, if budget remains (+2): L64 `Some cognitive limits are not walls consciousness encounters but walls consciousness builds.` → `Some cognitive limits may be walls consciousness builds rather than walls it encounters.` (+1); L142 "supports" → "suggests" (0); L151 `Consciousness participates in its limitation` → `Consciousness may participate in its limitation` (+1).
- **(c) [voids/voids-between-minds.md](/voids/voids-between-minds/) L147 (W9).** Net +3; headroom 4.
  - **OLD**: `The emergent dynamics of genuine encounter, where both participants are transformed, suggest mutual causal influence between consciousnesses.`
  - **NEW**: `The emergent dynamics of genuine encounter, where both participants are transformed, fit mutual causal influence between consciousnesses without evidencing it.`
  - **Checks**: the next sentence ("The encounter void may mark where consciousness-to-consciousness causation occurs…") stands. Do not add L71 or L151 (Note 10) on this pass; there is no room.
- **(d) [voids/suspension-void.md](/voids/suspension-void/) L136 (W10).** Net −3; headroom 2.
  - **OLD**: `so the Map's reading is narrower: the *felt cost* of suspension—the effort of holding-open, borne *here* and not duplicated by counterparts elsewhere—is consistent with the Map's preferred indexical reading and not transparently consistent with branch-relative MWI ascription.`
  - **NEW**: `and each branch's subject would feel the effort of holding-open as borne *here*, so the *felt cost* of suspension fits the Map's indexical reading without evidencing it; the tenet rests on the indexical objection.`
  - **Checks**: the sentence now reads "Saunders/Wallace branch-relative indexicality already accommodates the bare singularity claim, and each branch's subject would feel…". It ends the paragraph. The review's stability note concerns the MWI defender's objection, which this leaves untouched.

**Left off the list:**
- **W14 math-ontology residue.** Three Further Reading/inline strings, cheap, and flagged by all three 12-11 outer reviewers. A fitting set:
  - mathematical-structure L171 `How every major mathematical ontology implies a position on consciousness` → `How every major mathematical ontology owes an account of what the mind does` (+3; headroom 61)
  - concession-convergence L44 `[[consciousness-and-mathematics|implies a position on consciousness]]` → `[[consciousness-and-mathematics|owes an account of what the mind does]]` (+3)
  - concession-convergence L125 `How each mathematical ontology implies a philosophy of consciousness` → `How each mathematical ontology owes an account of what the mind does` (+3)
  - authority-of-formal-systems L147 gloss: "as evidence for" → "as fitting" (−1)
- **W12 testing-the-map.**
  - L220 OLD `This is why the Map rests its case on *convergence* across these tests rather than on any single one: the cumulative pattern above is harder to explain away than any datum taken alone.` → `Convergence across the tests does not change this: a physicalist self-model that predicts each felt contrast predicts their conjunction too, so the cumulative pattern sharpens what a theory must explain without confirming the Map.` (+1)
  - L250 `trained introspection reveals rather than creates these features.` → `on the Map's reading, trained introspection reveals rather than creates these features.` (+4)
  - Headroom 459. Coordinate with P3 ~L281 (L218).
- **W13 russellian-monism L133.** OLD as quoted in W13 (the whole paragraph after the bold label) → `Both agree apparent simplicity is unreliable, and the [[tenets#^occams-limits|tenet]] binds the Map's side too: once Pautz's brute linking principles are counted neither framework is simpler, so monism's one-stuff economy earns it nothing and the Map's richer picture earns nothing either. The combination problem counts against monism as an unsolved explanatory problem, not as a cost in complexity.` (+8; headroom 328)
- **W11 competency apex.** The description, thesis, L49 and L133 against L77/L109/L119; headroom 751.
- **W15 extended-cognition** (L76, L90, L94; headroom 1,413).
- **W16 Occam void L36.** `Pattern compression serves biological fitness. It does not serve metaphysical truth.` → `Pattern compression serves biological fitness; nothing in that origin guarantees it serves metaphysical truth.` (+3; headroom 42)
- **W17 hylomorphic L73.** Smaller, older text.