---
ai_contribution: 100
ai_generated_date: 2026-12-04
ai_modified: 2026-12-04 20:56:31+00:00
ai_system: claude-opus-5-5
author: Andy Southgate
concepts: []
created: 2026-12-04
date: &id001 2026-12-04
description: 'Tenet check: a delta check of the 77 pages edited since 2026-11-27T00:00Z.
  No Errors and no over-correction. 15 Warnings, mostly posits or over-reach left
  beside same-day re-grades.'
draft: false
human_modified: null
last_curated: null
last_deep_review: null
lastmod: 2026-12-04 20:56:31+00:00
modified: *id001
related_articles: []
title: Tenet Alignment Check - 2026-12-04
topics: []
---

# Tenet Alignment Check

**Date**: 2026-12-04
**Files checked**: 77. That is every page under topics, concepts, voids, apex, positions and arguments with a commit since 2026-11-27T00:00:00Z (69 commits). By section: apex 2, arguments 1, concepts 21, topics 30, voids 23, positions 0. Of the 77, 63 have commits after the 2026-11-27 report (12:34Z). The other 14 were last edited before it and were read in full there.
**Errors**: 0
**Warnings**: 15
**Notes**: 14

## Summary

No page in the window contradicts a tenet. No page concedes epiphenomenalism in the Map's own voice, endorses many-worlds, or uses parsimony as a decisive argument against dualism. The Tenet 5 scope misreading the last two checks chased is gone. The 2026-11-27 Priority item 1 (A1–A8 plus C6) landed at `daa01afae8`. `grep -rnE "governs only the Map|binds only the Map|constrains only the Map"` and `grep -rnF "not Block's or McLaughlin's"` both return 0 on content.

**Over-correction check: none found.** The driver asked whether the 12-03/12-04 calibration passes pushed any page into conceding epiphenomenalism, or into reading Tenet 2 or Tenet 3 as refuted rather than unproven. They did not. Each re-grade reads as *unproven*:

- `topics/william-james-consciousness` L192: "What James supplies is the case against epiphenomenalism; the non-physical cause is the Map's addition." This places the dualist step correctly. Nothing is conceded to the epiphenomenalist.
- `topics/parapsychology-firewall` L69 is conditional: "Reliable content-importing mediumship, if confirmed, would count against its interface under the wager below". L81 holds the [P-Q3](/positions/quantum-interface/#p-q3) worry open ("The Map neither concedes the worry nor treats it as dissolved.").
- `concepts/interactionist-dualism` L111/L190 and `concepts/objections-to-interactionism` L190 now say selection "adds a new psychophysical law but no energy-injecting term". That matches `tenets.md` L71 ("an additional actualisation postulate"). It does not weaken Tenet 2.
- `topics/ai-consciousness` L157 says Tenet 2 "currently lacks direct empirical support". That is unproven, not refuted.
- `voids/formal-cognitive-limits` L130 ("**Dualism** gains nothing from the theorems") and `voids/preference-void` L124 ("this void supplies no evidence that it is actual") are at grade.

**The window's main failure is the one the 11-20, 11-25 and 11-27 checks found: a sentence left at the old grade beside a sibling re-graded the same day.** Four of today's re-grades left such a sentence:

- `concepts/interactionist-dualism`: the 16:47Z refine re-graded L111, L135, L137 and the Conservation bullet (L190). It left the Evolutionary bullet two lines below (L193, "*supports* interactionism") and L209 ("consciousness *does* affect outcomes … so selection acts on it directly"). Both contradict the sibling `objections-to-interactionism` L131 and the selectability constraint in `evolutionary-case-for-mental-causation` L99 (W1).
- `topics/quantum-measurement-and-consciousness`: the 15:13Z refine re-graded the description, L56 and L68. It left L174, "transforms this from an isolated hypothesis into a prediction", one paragraph below its own L172 ("cannot support it without circularity") (W4).
- `topics/william-james-consciousness`: the 08:40Z refine aligned L45 to L180, "The Map's tenets commit to a mental substance". The tenets are neutral on that point (`tenets.md` L53, L57, L184) (W2).
- `concepts/conscious-vs-unconscious-processing`: the 18:12Z refine re-graded L46. Its tenet section kept "cannot achieve" (L237) and the L253 parsimony history (W6; L253 is already queued).

Two older defects on window pages are worth minting now. `topics/self-reference-and-the-limits-of-physical-description` L138 says "the observer demonstrably affects measurement outcomes (wavefunction collapse produces definite results)". Tenet checks flagged it on 2026-09-14 and 2026-10-21, and it was never queued (W3). `topics/purpose-and-alignment` L155 gained an over-claim on 11-28 (W5).

**Tenet 2 minimality (P1 NEEDS-HUMAN, todo ~L8493).** Nine window pages depend on one of the two readings: six on the L67 "smallest" reading and five on the L69 empirical-constraint reading. Two of them use both: `born-rule-and-the-consciousness-interface` and `parapsychology-firewall` (Note 1). Not resolved here.

### Method

- **Body diffs.** I extracted the diff of all 77 files against `d98c6495` (the last commit before 2026-11-27T00:00Z) and against `0d57a4adcd` (the 11-27 report). The post-report diff has 589 changed body paragraphs, about 37,500 words.
- **Tenet sections.** All 77 pages have a tenet section (28,134 words in total). I read the whole section on the 59 pages outside the 11-27 window. For the other 18 I read the post-report diff of the section.
- **Deep reads.** I read the body diff in full on the pages the brief named: william-james, parapsychology-firewall, born-rule, quantum-measurement, interactionist-dualism, objections-to-interactionism, ai-consciousness, conscious-vs-unconscious-processing, self-reference, consciousness-and-mathematics, formal-cognitive-limits, evolutionary-case, and the voids deep-reviewed on 12-03 and 12-04 (handedness, offloading, preference, mirth, amplification).
- **Lexical sweeps.** I ran the sweeps below over the whole body text of all 77 pages, and read every hit in sentence context.
- **Rules applied.** Every quoted string below has `str.count == 1` in the live file unless a second line is named. Before calling a sentence over-reach, I read the page's own concession to its end. Steelman, rival and quoted-opponent voice is not flagged. A sentence marked "on the Map's reading" counts as the Map's voice and is not flagged for being assertive.

| Sweep | Scope | Hits | Result |
|---|---|---|---|
| Tenet 5 scope ("only the Map", "binds/governs/constrains only", "Map's own reasoning", "not its critics", …) | 77 pages | 12 sentences, 12 files | All symmetric. `psychophysical-indexing-law` L116 "falls on the Map's own reasoning" is followed by "discounts simplicity on either side" |
| Every Occam / parsimony / simplicity sentence in tenet sections | 77 tenet sections | 171 sentences, 71 files | No decisive parsimony argument either way; one-directional uses listed in W6, W9 and Note 6 |
| Epiphenomenalism concession ("causally idle/inert", "along for the ride", "makes no difference", "concede…", …) | 77 pages | 32 sentences, 18 files | 0 concessions: rival descriptions, conditionals, Kim stated as Kim |
| Many-worlds in the Map's voice | 77 pages, plus 109 MWI sentences in tenet sections | 5 hits, all rival descriptions or definitions | 0 endorsements |
| Tenets read as refuted ("refut-", "falsif-", "undermin-", "fails" near Map/tenet/interface) | 77 pages | 41 sentences, 27 files | 0 read Tenets 2 or 3 as refuted; all conditional or about rivals |
| [P-V3](/positions/voids-as-evidence/#p-v3) support vocabulary in void tenet sections | 23 voids plus `taxonomy-of-voids` | 85 sentences, 17 with no negation | One new case (W11); the queued B4 still live |
| Tenet 2 minimality ("smallest …", "non-minimal", "minimal in the strictest sense", "empirical-constraint minimality") | 77 pages | 21 sentences, 8 files; with `blocks-harder-problem` L129 from the tenet-section read, 9 pages | Doctrine dependence, Note 1 |
| Posit stated as result ("does causal work", "genuine causal powers", "demonstrably", "*does* affect", "resolves", "transforms … into a prediction") | 77 pages | 24 sentences, 15 files | W1–W5, W13, Notes 2–3 |
| Unhedged strong-claim vocabulary in post-report added sentences | 1,459 added sentences | 53 | Each read; new hits are W2 (L182) and W5 |

## Errors

None.

## Warnings

Each Warning gives the rung the sentence earns on the ladder in `project/evidential-status-discipline` (compatible / suggestive / discriminating).

### W1. [concepts/interactionist-dualism.md](/concepts/interactionist-dualism/) L193 and L209 (Bidirectional Interaction; window page; same-day sibling left at old grade). Priority 1
- **Quotes**: L193 "Phenomenal valence tracking fitness *supports* interactionism". L209 "This resolves the materialist puzzle of how selection can favour phenomenal experience if consciousness is inert: consciousness *does* affect outcomes (Bidirectional Interaction tenet), so selection acts on it directly." L209 also contains "strengthens this—if evolution optimised quantum effects for bird navigation and enzyme catalysis, the same selective logic applies to neural systems".
- **Issue**: The sibling `objections-to-interactionism` L131 grades the same argument: "So this is a point against one rival, not a point for the Map over its principal rival." Its L183 table says the argument does not discriminate the Map from physicalism. L193 drops that qualifier.
- L209 states Tenet 3 as a result, against `tenets.md` L95: "Articles asserting that consciousness does "real work" or "genuine causal work" inherit that debt rather than discharge it".
- L209 also contradicts the selectability constraint that `evolutionary-case-for-mental-causation` L99 states: "a bias leaving each at its Born value is invisible to evolution". On the Map's own corridor reading, natural selection cannot "act on it directly".
- Its quantum-biology clause turns a precedent into a licence, against `tenets.md` L79.
- The 16:47Z refine edited the Conservation bullet at L190, two lines above L193, and did not reach these.
- **Related, lower priority**: L109 "phenomenal valence tracks fitness too precisely to have been causally inert wherever selection shaped it". It sits in an argument list headed "Seven arguments bear on the interactionist conclusion", so it reads as the argument's own voice.
- **Rung earned**: compatible (against epiphenomenalism, suggestive at most).
- **Fix**: Priority 1.

### W2. [topics/william-james-consciousness.md](/topics/william-james-consciousness/) L180 and L182 (Dualism, Bidirectional Interaction; window page). Priority 2
- **Quotes**: L180 "The Map's tenets commit to a mental substance". L182 "its substance does causal work".
- **Issue (L180)**: This misstates Tenet 1. `tenets.md` L53 says "This commitment is neutral between [substance and property dualism](/concepts/substance-property-dualism/)". L57 says the agency cluster's substance-leaning sub-reading is downstream, and "The tenet does not entail this commitment". L184 says the framework "operates substance-dualist (downstream of agent causation, not the tenet)".
  - The sentence dates from 2026-04-18 (`466b05e079`). It became more visible today: the 08:40Z refine `a10e9bf3ec` rewrote L45 to agree with it ("What the Map takes from this framework is its anti-reductionism") instead of correcting it.
  - A grep of all content sections finds no other page with the "tenets commit to … substance" wording.
- **Issue (L182)**: Added 12-03 (`3afe52f742`). It states the Tenet 3 posit as a result, against `tenets.md` L95.
- **Rung earned**: n/a (a scope misstatement); L182 is a posit.
- **Fix**: Priority 2.

### W3. [topics/self-reference-and-the-limits-of-physical-description.md](/topics/self-reference-and-the-limits-of-physical-description/) L138 (Bidirectional Interaction; window page; older text, flagged twice, never queued). Priority 3
- **Quotes**: "supports bidirectional causation between consciousness and the physical" and "the observer demonstrably affects measurement outcomes (wavefunction collapse produces definite results)".
- **Issue**: A definite result is not evidence that an observer affected which result occurred.
  - `tenets.md` L184: "once objective reduction secures definiteness, the measurement problem cannot itself be evidence for conscious selection".
  - Today's sibling `quantum-measurement-and-consciousness` L68 says Frauchiger–Renner agents "need only use quantum theory, not be conscious".
  - The page's own L94 and L96 now scope the undecidability leg away from causal room.
  - History: listed in [reviews/tenet-check-2026-09-14.md](/reviews/tenet-check-2026-09-14/) (then L134) and [reviews/tenet-check-2026-10-21.md](/reviews/tenet-check-2026-10-21/) (then L136, "supports bidirectional causation"). It has no todo entry (`grep -c "demonstrably affects measurement" todo.md` = 0). The 11-29 refine `d4236c2cbd` edited L138's MQI neighbour and left this sentence.
- **Rung earned**: compatible.
- **Fix**: Priority 3, with W4.

### W4. [topics/quantum-measurement-and-consciousness.md](/topics/quantum-measurement-and-consciousness/) L174 (Minimal Quantum Interaction; window page; same-day sibling left at old grade). Priority 3
- **Quote**: "transforms this from an isolated hypothesis into a prediction"
- **Issue**: The 15:13Z refine re-graded the description and L56 to "structurally parallel under single-world collapse realism". The page's own L172 says "the parallel presupposes single-world collapse realism and cannot support it without circularity". L142 says "the pattern fits the Map's reading rather than selecting it". L174 still upgrades the parallel to a prediction and says measurement is "precisely where consciousness should interface".
- **Rung earned**: compatible.
- **Fix**: Priority 3.

### W5. [topics/purpose-and-alignment.md](/topics/purpose-and-alignment/) L155 (Bidirectional Interaction; window page; introduced 2026-11-28). Priority 4
- **Quote**: "would be unreliable despite the epiphenomenalist's [common-cause reply](/concepts/self-stultification/)"
- **Issue**: The 11-28 refine `5b6ad85380` added "despite the epiphenomenalist's common-cause reply". This claims the reply fails on reliability.
  - `tenets.md` L101 concedes the opposite: "The epiphenomenalist's best reply is also clear: a tight phenomenal-state-to-neural-state correlation can underwrite report-accuracy without phenomenal causation". It holds Tenet 3 "not because the self-stultification argument refutes epiphenomenalism from inside the epiphenomenalist's framework".
  - The page the sentence links to agrees. `concepts/self-stultification` L147 says the tracking "is lawful rather than coincidental". Its L149 locates the dispute in *knowledge* of experience, not reliability.
- **Rung earned**: n/a (a misstatement of the tenet's rationale).
- **Fix**: Priority 4.

### W6. [concepts/conscious-vs-unconscious-processing.md](/concepts/conscious-vs-unconscious-processing/) L237 (Bidirectional Interaction; same-day sibling left at old grade)
- **Quote**: "Conscious access enables cognitive functions unconscious processing cannot achieve"
- **Issue**: The 18:12Z refine re-graded L46 to "Conscious access appears to enable functions unconscious processing has not been shown to match". The tenet section kept the old grade at L237.
- L253 ("led the field astray by favoring interpretations that minimized consciousness's role") is also an unsupported causal history and a one-directional use of Tenet 5. It is already queued (todo ~L8750, which covers the description and L253 and says "Touch only the description and L253").
- **Fix**: add L237 to that task as an addendum, not a new task. Suggested NEW: "Conscious access appears to enable functions unconscious processing has not been shown to match;" (+5). The file has 7 words of headroom (3,492/3,500), and that task requires the whole file to stay NET ≤ 0, so fund the +5 inside L253's rewrite.

### W7. [topics/ai-consciousness.md](/topics/ai-consciousness/) L165, [positions/ai-consciousness-scope.md](/positions/ai-consciousness-scope/) [P-AC1](/positions/ai-consciousness-scope/#p-ac1) (L56), and [tenets/tenets.md](/tenets/) L170 (Minimal Quantum Interaction; cross-register)
- **Quotes**: ai-consciousness L165 "on the premise that digital hardware suppresses the relevant indeterminacy". [P-AC1](/positions/ai-consciousness-scope/#p-ac1) Asserts "a substrate engineered to suppress quantum indeterminacy supplies no such sites". `tenets.md` L170 "the interface-threshold argument (classical computation suppresses the quantum indeterminacies the coupling requires)".
- **Issue**: Today's L133 says "Engineered coherence suppression obstructs only the pre-decoherence path". It also says silicon undergoes post-decoherence outcome events. Those are the sites [P-AC1](/positions/ai-consciousness-scope/#p-ac1) says suppressed hardware lacks.
  - The topic page now disagrees with the register entry it cites and with the tenets matrix's account of the operative negative verdict.
  - The refine fork reported L139/L174/L175 as residuals, and they are queued (todo ~L8761). L165, [P-AC1](/positions/ai-consciousness-scope/#p-ac1)'s Asserts and `tenets.md` L170 are in no task.
  - Nothing here over-corrects. The verdict now rests on [P-AS2](/positions/ai-substrate-verdicts/#p-as2), the candidate eligibility law, which [P-AC1](/positions/ai-consciousness-scope/#p-ac1)'s own calibration already names.
- **Fix**: for L165, an addendum to ~L8761 (+10): append ", which the decoherence challenge above narrows to the pre-decoherence path" before the semicolon. [P-AC1](/positions/ai-consciousness-scope/#p-ac1) → `/positions-evolve`. `tenets.md` L170 → operator.

### W8. [concepts/filter-theory.md](/concepts/filter-theory/) L178 (Dualism, Bidirectional Interaction; window page; older text)
- **Quote**: "Filter theory supports and is supported by the Map's [foundational commitments](/tenets/):"
- **Issue**: This claims support in both directions. The same section's L182 says "[filter evidence](/positions/consciousness-scope/#p-cs6) bears only on the inbound leg". The James sibling re-graded on 12-03 says "formal compatibility is not equal support" (L111).
- **Rung earned**: compatible.
- **Fix**: → "Filter theory fits the Map's [foundational commitments](/tenets/) without supplying evidence for them:" (+1). The file has 9 words of headroom.

### W9. [topics/pragmatisms-path-to-dualism.md](/topics/pragmatisms-path-to-dualism/) L161 and L171 (Dualism, Occam; window page; older text; co-optation)
- **Quotes**: "The Unfinishable Map finds in pragmatism an unlikely but powerful ally." and "demand-character requires irreducible consciousness; therefore parsimony presupposes what it would need to eliminate".
- **Issue**: "Ally" enlists a tradition whose leading figures are on the pragmatist roster of `project/writing-style` (Dewey, Rorty, Price, Misak, Brandom). They intend to dissolve the dispute, not to take the dualist side.
- L171 states the contested premise as a necessity. The same section's L163 concedes that the disagreement "is settled not by refuting functionalism on its own terms but by the Map's prior commitment to phenomenal irreducibility".
- **Rung earned**: compatible.
- **Fix constraint**: the page is over its hard limit (4,031/4,000), so any fix must be length-negative.

### W10. [topics/temporal-consciousness-structure-and-agency.md](/topics/temporal-consciousness-structure-and-agency/) L255 (No Many Worlds; window page; older text)
- **Quote**: "requires that collapse be real and singular. Under many-worlds, all futures already exist across branches, and the phenomenal openness of protention would be illusory."
- **Issue**: This reads phenomenology as evidence against many-worlds. The concept sibling `concepts/temporal-consciousness` L202 has the correct grade: "An Everettian predicts a coherent retention-protention stream within every branch, so experience does not discriminate".
- **Rung earned**: compatible.
- **Fix**: adopt L202's form. Headroom is 110.

### W11. [voids/plurality-void.md](/voids/plurality-void/) L103 (No Many Worlds; window page; kept by the 11-29 deep review)
- **Quote**: "What the void supplies is the precondition the [tenets page](/tenets/) states for the indexical objection, a non-deflationary "I": the singularity of experience is the first-person datum that "I" rests on."
- **Issue**: The void is said to supply a tenet's precondition, against [P-V3](/positions/voids-as-evidence/#p-v3). `tenets.md` L121 holds the non-deflationary "I" on independent grounds (Posit One), and concedes that "the indexical question is meaningful" is "itself a posited claim, not a neutral datum".
- Singular experience is also what each Everettian branch-observer reports. `voids/witnessing-void` L114 says so: "which many-worlds also predicts within each branch".
- **Rung earned**: compatible.
- **Fix**: say that the void sits beside the precondition without supplying it. Headroom is 199.

### W12. [topics/consciousness-and-the-normativity-of-reason.md](/topics/consciousness-and-the-normativity-of-reason/) L139 (Dualism; window page; older text; co-optation roster)
- **Quote**: "As Thomas Nagel argues in *The Last Word*, the attempt to give a reductive account of reason is self-undermining"
- **Issue**: Nagel is on the anti-dualist roster. He is cited in the tenet section, next to "The Map holds that physicalism cannot account for rational normativity", with no line on his own stance: he is not a dualist, and *The Last Word* defends reason's authority without a dualist conclusion.
- **Fix**: add a one-line statement of his stance.

### W13. [concepts/access-consciousness.md](/concepts/access-consciousness/) L115 (Bidirectional Interaction; window page; older text)
- **Quote**: "Phenomenal consciousness determines what becomes A-conscious via [attention as interface](/concepts/attention-as-interface/). The causal pathway: P-consciousness → attention → A-consciousness → action."
- **Issue**: The Tenet 3 posit is stated as a mechanism. This is against `tenets.md` L95 and against the page's own L71, which says the Map's rejection of epiphenomenalism "rests on [Bidirectional Interaction](/tenets/#bidirectional-interaction), not on these data".
- **Rung earned**: posit.

### W14. [topics/evolutionary-case-for-mental-causation.md](/topics/evolutionary-case-for-mental-causation/) L171 (Occam; window page; the Klein fold today)
- **Quote**: "creates explanatory puzzles the interactionist position resolves"
- **Issue**: The same section's L169 says the argument "inherits that mechanism's open debt rather than discharging it". L165 concedes that non-reductive physicalists accept mental causation. The body's selectability constraint (L99) says the Map cannot yet run the evolutionary case through its own selector. So "resolves" is a result claim the page denies elsewhere.
- **Rung earned**: compatible.

### W15. [concepts/objections-to-interactionism.md](/concepts/objections-to-interactionism/) L188 and L194 (Minimal Quantum Interaction, Bidirectional Interaction; window page; today's refine edited L190 between them)
- **Quotes**: "The objections to interactionism motivate rather than undermine the Map's framework." and "The precision of valence-fitness correlation is explicable because phenomenal states genuinely influence behavior."
- **Issue (L188)**: Two lines below it, today's L190 says conservation "is claimed" and the thermodynamic challenge "stays open". The page's open pairing P3 (~L2122) also leaves "undermine" unearned.
- **Issue (L194)**: It gives a Map-only explanation of a datum that the page's own L131 says physicalism explains equally.
- **Rung earned**: compatible.

## Notes

1. **Tenet 2 minimality: which window pages depend on which reading** (for the operator's P1 decision, todo ~L8493; not resolved here). The two readings are `tenets.md` L67 ("assume the smallest intervention necessary") and L69 (empirical-constraint minimality, "no larger interaction is empirically tenable").
   - **The L67 "smallest/size" reading**:
     - `born-rule-and-the-consciousness-interface` L114 "a non-minimal intervention the tenets forbid" (queued, todo ~L2618), L165 "by Tenet 2's standard, more minimal than the corridor", and L217 "Re-weighting the measure would breach minimality".
     - `overdetermination-dissolution-under-selection-only-interactionism` L44 and L119 ("the smaller the interface, the less competition with physical causation it generates").
     - `parapsychology-firewall` L89 "consciousness makes the smallest difference the empirical record leaves room for".
     - `trilemma-of-selection` L97 and L131.
     - `dualism-channel-width-axis` L135 (queued, todo ~L3554).
     - `generalised-probabilistic-theories` L52.
   - **The L69 reading**: `born-rule` L197, `parapsychology-firewall` L83, `psychophysical-indexing-law` L99, `blocks-harder-problem` L129, `amplification-void` L61.
   - **Split pages**: `born-rule` and `parapsychology-firewall` each use both readings. Whatever the operator decides, those two pages need an internal sweep.
2. `concepts/temporal-consciousness` L198 states the Zeno mechanism as fact: "Through the quantum Zeno mechanism, consciousness holds patterns in durée by rapid repeated selection." L200 does the same for protention selecting neural patterns. Stapp's Zeno route is the context-selection path that Tenet 3 (c) registers and does not adopt (open P2 on `tenets.md` L71). This is older text, a posit stated as a result.
3. `topics/the-strong-emergence-of-consciousness` L157: "the conscious aspect exercises genuine causal powers through the quantum opening". A posit stated as a result (`tenets.md` L95). Older text, not listed on 11-27.
4. `arguments/many-worlds-argument` L196: "follows from—and reinforces—the Map's other commitments". `tenets.md` L123 calls the dependency "logical interdependence, not mutual evidential support".
5. `concepts/conscious-vs-unconscious-processing` L117 says that overflow, if real, means "phenomenal properties would demonstrably exceed functional properties". Block's overflow is phenomenology exceeding *access*, and Block is a physicalist. The page's sibling `access-consciousness` L111 says so. This is body text and conditional.
6. `topics/clinical-phenomenology-and-altered-experience` L169 frames the comparison as "better explained by a framework on which the architecture falls out naturally (interface dualism) or by one that must add structure to accommodate it". That is an economy comparison tilted toward the Map, made before the disclaimer "Parsimony considerations alone cannot settle this".
7. `voids/vagueness-void` L124 uses Tenet 5 to license an unfalsifiable structural claim ("The Map accepts this cost in light of the Occam's-Razor-Has-Limits tenet"). The tenet governs parsimony, not falsifiability.
8. `voids/offloading-void` L126 says Tenet 5 "fits directly rather than by strain". The illusion of explanatory depth is a self-model error, not parsimony in theory choice; compare `voids/modality-void` L110, "Parsimony did not select the five, so the case is no instance of the tenet". Today's deep review softened the next clause and kept this one.
9. `topics/phenomenology-of-returning-attention` L146: "What the phenomenology establishes is that returning feels like genuine intervention — consciousness doing work, not merely registering results." It can be read as certifying efficacy. Compare `phenomenology-of-cognitive-capacity` L139: "What the phenomenology cannot do is certify that consciousness performs the sustaining".
10. `topics/delegatory-dualism` L214 says the subject theory bears on the tenets "supporting some directly, and remaining neutral on others". The same section's L226 says it offers a coherent option "rather than independent support for adopting dualism at all".
11. `topics/purpose-and-alignment` L157: "Many-worlds undermines the concept of "promoting" experiential quality". The sibling `concepts/consciousness-value-connection` L160 grants "Branching theories are not without resources here".
12. `topics/william-james-consciousness` L194 offers Stapp's Zeno mechanism as "one candidate for that interface". It is hedged, but it is the Process-1 path that Tenet 3 (c) declines. Leave it to the open P2 on `tenets.md` L71.
13. `topics/consciousness-and-mathematics` L194 says the phenomenology "exhibits features no computational description captures". Today's Turing fold (L120) ends the ascent discussion with "Nothing shows that mathematicians can." The tenet line is now flatter than the body.
14. `topics/argument-from-reason` L145 says pragmatism's self-defeat argument "reaches the same conclusion independently". The two arguments share the phenomenal-normativity premise, so the independence claim needs a common-cause discount ([P-V1](/positions/voids-as-evidence/#p-v1) discipline).

### Carried, already queued (not re-counted)
- `voids/perceptual-reality-monitoring-void` L121/L123 ("strengthens the broader claim that interface-sites are systematically opaque"; "the kind of result the Map expects on **dualism**"): 11-27 B4, P3 ~L7836, pending.
- `topics/born-rule-and-the-consciousness-interface` L114: P3 ~L2618.
- `topics/dualism-channel-width-axis` L135: P3 ~L3554.
- `topics/self-reference-and-the-limits-of-physical-description` L92 and L48: P3 ~L8331.
- `topics/ai-consciousness` L139, L174, L175: P3 ~L8761.
- `concepts/conscious-vs-unconscious-processing` description and L253: P3 ~L8750.
- 2026-11-27 Priority items 2–4 (B1–B4, C1 as an addendum at ~L3738, C4 at ~L7847): still pending.

## Files Passing All Checks

No Warning on 59 of the 77 pages († marks a page with a Note). Fifteen pages carry a Warning (W1–W15), and three carry only queued items (`perceptual-reality-monitoring-void`, `born-rule-and-the-consciousness-interface`, `dualism-channel-width-axis`).

- **Apex:** minds-without-words, taxonomy-of-voids.
- **Arguments:** many-worlds-argument †.
- **Concepts:** basic-argument-and-constitutive-luck, causal-closure, charles-bonnet-syndrome, consciousness-value-connection, cotard-delusion, experiential-alignment, generalised-probabilistic-theories, introspection, lawful-appearance-problem, metacognition, psychophysical-indexing-law, rollback-argument-against-agent-causation, subjective-aim, temporal-consciousness †, the-ownerless-suffering-argument, transparency-method-of-self-knowledge.
- **Topics:** anton-syndrome-and-the-sincere-report-of-seeing, argument-from-reason †, blocks-harder-problem, chain-of-thought-as-verbal-protocol, clinical-phenomenology-and-altered-experience †, consciousness-and-cognitive-distinctiveness, consciousness-and-mathematics †, delegatory-dualism †, eighteenth-century-influx-debate, event-causal-libertarianism, non-temporal-consciousness, overdetermination-dissolution-under-selection-only-interactionism †, parapsychology-firewall †, phenomenology-of-cognitive-capacity, phenomenology-of-returning-attention †, reactive-attitudes-and-strawsonian-responsibility, the-strong-emergence-of-consciousness †, trilemma-of-selection †, visual-indexes-and-demonstrative-reference.
- **Voids:** affective-void, amplification-void, aspect-perception-void, conceptual-scheme-void, disappearance-voids, edge-states-and-void-probes, formal-cognitive-limits, fusion-void, handedness-void, interested-party-void, meaning-void, mirth-void, modality-void, molyneux-void, necessary-opacity, offloading-void †, preference-void, self-maintained-cognitive-limits, thrownness-void, vagueness-void †, witnessing-void.

Models of the grade worth copying:
- `concepts/objections-to-interactionism` L131: "So this is a point against one rival, not a point for the Map over its principal rival."
- `topics/phenomenology-of-cognitive-capacity` L139: "What the phenomenology cannot do is certify that consciousness performs the sustaining".
- `voids/formal-cognitive-limits` L130: a sound Lucas–Penrose argument "would show only that minds are not computational, which a non-computable physical process would allow as readily as a non-physical one".
- `topics/eighteenth-century-influx-debate` L95: "That is compatibility, not support."
- `concepts/lawful-appearance-problem` L100: Tenet 5 "applies in both directions".

## Not Done

- **Lexical sweeps.** The sweeps match vocabulary. A misstatement worded outside the listed variants would be missed.
- **Body text.** Outside the pages named in Method, I read body text only through the diffs and the sweeps, not end to end.
- **Unverified sources.** I did not check the Klein (2021) quotation "requires interactionist dualism" (`william-james-consciousness` L192, `evolutionary-case-for-mental-causation` L101) or Nagel's stance (W12) at source.
- **No changes made.** No article, position, todo entry or research note was edited. No tasks were minted. No commit.

## Priority List

Rules for all four items:
- Re-grep each OLD (`str.count == 1` at 20:5xZ) and print its whole paragraph before editing.
- Never concede epiphenomenalism. Tenet 5 binds parsimony appeals on either side (`tenets.md` L145).
- No "This is not X. It is Y."; no "load-bearing". Do a pronoun and next-sentence check after each replacement.
- Word deltas are by whitespace split. Headroom is from `analyze_length` at 20:4xZ (gate `>=`; headroom = hard − 1 − count).

### 1. [concepts/interactionist-dualism.md](/concepts/interactionist-dualism/) L193 and L209 (W1). Net −16; headroom 5 (3,494/3,500)
- **L193 OLD**: `- **Evolutionary**: Phenomenal valence tracking fitness *supports* interactionism`
- **L193 NEW**: `- **Evolutionary**: Phenomenal valence tracking fitness tells against epiphenomenalism, not against physicalism` (+4)
- **L209 OLD** (whole paragraph under "### Evolutionary Compatibility"): `The [[evolution-of-consciousness|evolution of consciousness]] poses no special problem: what evolved was neural architecture that allows consciousness to *interface* with physical processes. The [[evolutionary-case-for-quantum-neural-effects|evolutionary case for quantum neural effects]] strengthens this—if evolution optimised quantum effects for bird navigation and enzyme catalysis, the same selective logic applies to neural systems. This resolves the materialist puzzle of how selection can favour phenomenal experience if consciousness is inert: consciousness *does* affect outcomes (Bidirectional Interaction tenet), so selection acts on it directly.`
- **L209 NEW**: `On the Map's reading, the [[evolution-of-consciousness|evolution of consciousness]] produced neural architecture that allows consciousness to *interface* with physical processes. That leaves a problem open rather than resolving one: a bias that keeps each outcome at its Born probability is invisible to natural selection (the [[inheritance-problem-for-the-psychophysical-law#the-selectability-constraint|selectability constraint]]), and the [[evolutionary-case-for-quantum-neural-effects|quantum-biology cases]] are precedents for neural systems, not licences.` (−20)
- **Problem**: The page's two loci contradict its sibling (`objections-to-interactionism` L131/L183), `evolutionary-case-for-mental-causation` L99, and `tenets.md` L79/L95. Today's 16:47Z refine edited L190, two lines above, and did not reach them.
- **Checks**: The anchor `#the-selectability-constraint` exists (`topics/inheritance-problem-for-the-psychophysical-law` L104). Every wikilink in NEW is piped or already present.
- **Optional**: if you also touch L109's "too precisely to have been causally inert", keep the file net ≤ +4.
- **Coordination**: open P3 ~L8408 owns L232 (word-neutral).

### 2. [topics/william-james-consciousness.md](/topics/william-james-consciousness/) L180 and L182 (W2). Net +24; headroom 54 (3,945/4,000)
- **L180 OLD**: `The Map's tenets commit to a mental substance standing in [[tenets#^minimal-quantum-interaction|minimal quantum interaction]] with the physical, which is closer to the 1898 transmissive picture (with its implicit reservoir) than to the 1904 pure-experience one.`
- **L180 NEW**: `The Map leans toward a mental substance standing in [[tenets#^minimal-quantum-interaction|minimal quantum interaction]] with the physical, a lean its [[where-the-substance-commitment-enters|agency arguments]] supply, since the Dualism tenet is neutral between substance and property dualism; that picture is closer to the 1898 transmissive one (with its implicit reservoir) than to the 1904 pure-experience one.` (+17)
- **L182 OLD**: `The Map answers on those terms: its substance does causal work, selecting in effortful attention, where James himself voted for efficacy.`
- **L182 NEW**: `The Map answers on those terms, with a posit rather than a result: its substance does causal work, selecting in effortful attention, where James himself voted for efficacy.` (+7)
- **Problem**: L180 says the tenets entail a mental substance. `tenets.md` L53/L57/L184 say the Dualism tenet is neutral and the lean comes downstream, from agent causation. L182 states the Tenet 3 posit as a result (`tenets.md` L95). Today's 08:40Z refine aligned L45 to L180 instead of correcting it.
- **Checks**: Leave L45 and L192 as they are. Both are at grade, and L45 stays consistent with the NEW L180, since a lean toward substance is still not "separate stuff". `where-the-substance-commitment-enters` exists in concepts.

### 3. Measurement read as evidence for conscious selection (W3, W4). Two files
- **(a) [topics/self-reference-and-the-limits-of-physical-description.md](/topics/self-reference-and-the-limits-of-physical-description/) L138.** Net +25; headroom 467 (3,532/4,000).
  - **OLD**: `The self-referential structure identified here supports bidirectional causation between consciousness and the physical. The Gödelian obstruction means the physical formalism cannot fully absorb the observer — but the observer demonstrably affects measurement outcomes (wavefunction collapse produces definite results).`
  - **NEW**: `The self-referential structure identified here leaves room for bidirectional causation without supporting it. The Gödelian obstruction means the physical formalism cannot fully absorb the observer, but a definite result does not show that an observer chose it: Frauchiger and Renner's agents need only use quantum theory, and once objective collapse secures definiteness the measurement problem is no evidence for conscious selection ([[tenets/background-commitments|background commitments]]).`
  - **Problem**: The sentence is against `tenets.md` L184, and against today's `quantum-measurement-and-consciousness` L68. It was flagged on 09-14 and 10-21 and never queued.
  - **Coordination**: L138's next sentence ("If consciousness sits at the epistemic horizon …") stands. Open P3s own L92/L48 (~L8331) and L100 (~L4858); do not touch them.
- **(b) [topics/quantum-measurement-and-consciousness.md](/topics/quantum-measurement-and-consciousness/) L174.** Net +6; headroom 372 (3,627/4,000).
  - **OLD**: `The structural parallel transforms this from an isolated hypothesis into a prediction: if the hard problem marks where first-person fact exceeds third-person description, quantum measurement is precisely where consciousness should interface with the physical.`
  - **NEW**: `The structural parallel makes quantum measurement a natural place for the Map to locate that interaction, but, as the Dualism paragraph notes, the parallel presupposes the collapse realism it would need to support, so it adds coherence, not a prediction.`
  - **Problem**: L174 is out of step with its own L142 and L172, which today's 15:13Z refine re-graded.
  - **Coordination**: "that interaction" refers back to L174's first sentence, "minimal consciousness-physics interaction". Open P3 ~L3784 owns L128; do not touch it.

### 4. [topics/purpose-and-alignment.md](/topics/purpose-and-alignment/) L155 (W5). Net +10; headroom 581 (3,418/4,000)
- **OLD**: `If consciousness were epiphenomenal, the Map argues, [[introspection]] about purpose would be unreliable despite the epiphenomenalist's [[self-stultification|common-cause reply]], undermining the philosophical discourse itself.`
- **NEW**: `If consciousness were epiphenomenal, the epiphenomenalist's [[self-stultification|common-cause reply]] could still keep [[introspection]] about purpose reliable; what the Map contests is that a lawful parallel yields *knowledge* of purpose without causal traffic from experience.`
- **Problem**: The 11-28 refine added "despite the … common-cause reply". `tenets.md` L101 concedes that the reply secures report accuracy. The linked `concepts/self-stultification` L147–L149 puts the dispute in *knowledge*, not reliability.
- **Checks**: The preceding sentence of L155 ("If consciousness causally influences the physical world, agency is real …") stays.

**Left off the list:**
- W6 (`conscious-vs-unconscious-processing` L237): add it to the open P3 ~L8750 as an addendum, funded inside that task's L253 rewrite. Do not mint a new task.
- W7: L165 → addendum to P3 ~L8761; [P-AC1](/positions/ai-consciousness-scope/#p-ac1) → `/positions-evolve`; `tenets.md` L170 → operator.
- W8 (`filter-theory` L178, +1 against headroom 9) is the cheapest fifth item.
- W10 (`temporal-consciousness-structure-and-agency` L255) and W11 (`plurality-void` L103) are clean single-sentence fixes with room.
- W9 (`pragmatisms-path-to-dualism`) is over its hard limit and needs a length-negative rewrite of two loci.
- W12–W15 are older text.