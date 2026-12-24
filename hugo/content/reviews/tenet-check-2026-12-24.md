---
ai_contribution: 100
ai_generated_date: 2026-12-24
ai_modified: 2026-12-24 22:27:25+00:00
ai_system: claude-fable-5-2
author: Andy Southgate
concepts: []
created: 2026-12-24
date: &id001 2026-12-24
description: Tenet check of the 64 live pages edited since the 2026-12-23 check. No
  Errors. 16 Warnings, led by Relation sections that the day's body edits left behind
  on four pages.
draft: false
human_modified: null
last_curated: null
last_deep_review: null
lastmod: 2026-12-24 22:27:25+00:00
modified: *id001
related_articles: []
title: Tenet Alignment Check - 2026-12-24
topics: []
---

# Tenet Alignment Check

**Date**: 2026-12-24
**Files checked**: 64 (every live page under `topics/`, `concepts/`, `voids/`, `apex/`, `positions/`, `tenets/` with a commit since 2026-12-23T15:42:00+00:00, sidecars excluded; the driver's estimate was about 69; `tenets/` did not change)
**Errors**: 0
**Warnings**: 16 (4 priority items, 12 secondary)
**Notes**: 5
**Already owned (not re-counted)**: 12 loci on 10 pages

## Priority List

Four unowned findings. Each OLD string was confirmed live with `grep -c -F` = 1 at the line given at 2026-12-24T22:25Z. "Unowned" means no open task above `## Completed Tasks` in [workflow/todo.md](/workflow/todo/) quotes the string or names the line. Word counts are `tools.curate.length.analyze_length` figures taken in this run; the gate is `>=`.

### 1. [topics/eastern-philosophy-consciousness.md](/topics/eastern-philosophy-consciousness/) L187, L191, L197: the Relation section still claims what the day's edits withdrew

- **Tenets**: 5 (one-sided), 1 and 2 (evidence grade), and the section lead.
- **Issue**: The window's edits recast the Dualism, Bidirectional Interaction and No Many Worlds paragraphs (L189 "supporting the tenet's anti-physicalist negative and nothing further"; L195 "[buddhism-and-dualism](/concepts/buddhism-and-dualism/) marks the tenet not compatible") and removed "Eastern traditions uniformly emphasize *this* life". Three sentences around them were not touched and now disagree with their neighbours.
  - L197 runs Tenet 5 one way and scores it for the Map. `tenets.md` L145: "The discipline is symmetric: parsimony cannot decide for or against a framework when the relevant knowledge is incomplete." The sibling page edited the same day says the opposite of L197 in terms: `topics/buddhist-perspectives-on-meaning` L170, "Duration does not multiply weight, though: all introspection shares one instrument, so this is one observation examined many times."
  - L191 grades dream yoga as support for filter theory. `topics/dream-consciousness` L215 grades the same datum "does not discriminate filter from production ([P-CS6](/positions/consciousness-scope/#p-cs6))". The open task that names "supports filter theory" (todo L9050) addresses the body paragraph at L127; this second occurrence is not named.
  - L187 says the tradition "illuminates all five" tenets; L195 marks one of the five not compatible and L189 limits another to its negative claim.
- **OLD L197** (14 words): `Their persistence suggests the apparent simplicity of materialism may reflect ignorance rather than insight.`
- **NEW L197** (13 words): `Persistence adds no weight: parsimony decides neither for materialism nor for these metaphysics.`
- **OLD L191** (12 words): `Dream yoga's demonstration that consciousness persists without sensory constraint supports filter theory.`
- **NEW L191** (12 words): `Dream yoga's awareness without sensory input fits filter and production accounts alike.`
- **OLD L187** (13 words): `Eastern philosophy illuminates all five of the Map's [[tenets]], while raising productive challenges.`
- **NEW L187** (14 words): `Eastern philosophy bears on all five of the Map's [[tenets]], while raising productive challenges.`
- **Word effect**: −1, 0, +1 = net 0. The page measures 4,755 against the topics hard gate of 4,000, so it is already 755 over; nothing here may add a word. Two open tasks edit other lines of this page (todo L9050, L10692).

### 2. [concepts/subjective-aim.md](/concepts/subjective-aim/) L98: Whitehead enlisted for No Many Worlds, by an argument the tenets set aside

- **Tenet**: 4.
- **Issue**: The paragraph grounds the rejection of many-worlds in subjective aim and answers the Everettian reply by saying aim "does no work" under branching. `tenets.md` L117 names the indexical objection as "the argument that carries the tenet's weight"; L184 says the agency route needs a further posit, "branch-relative Everettian agency being otherwise available". The sibling page grades the same fit lower: `concepts/process-philosophy` L162, "Whitehead's framework doesn't address quantum interpretations, so the fit is compatibility only; the rejection remains the Map's own commitment." The closing sentence also charges branching with making directedness "epiphenomenal", which the MWI/agency sweep (todo L3502) records as the over-strong form. The open task on this page (todo L10673) owns L70, L72, L74 and the Tenet 5 paragraph at L100; it does not name L98.
- **OLD** (34 words): `The Map's reply: if every outcome is equally actual, the "aim" toward one rather than another does no work. The occasion's directedness becomes epiphenomenal in precisely the way many-worlds proponents claim consciousness is not.`
- **NEW** (29 words): `The Map grants that reply: branch-relative aim survives, and Whitehead, who addressed no quantum interpretation, lends the tenet compatibility only. The rejection rests on the indexical objection ([[tenets#^no-many-worlds|Tenet 4]]).`
- **Word effect**: −5. Page 2,142 of 3,500 (concepts). The earlier sentence "there would be nothing to select" may stand: todo L3502 records that form as true by definition of outcome-selection.

### 3. [topics/consciousness-and-normative-force.md](/topics/consciousness-and-normative-force/) L159: "among the clearest cases of consciousness doing causal work"

- **Tenet**: 3 (evidence grade).
- **Issue**: The sentence reports causal work as an observed case. `tenets.md` L95: "Articles asserting that consciousness does "real work" or "genuine causal work" inherit that debt rather than discharge it, and should read no more confidently than this paragraph does", where the paragraph's own grade is "*available*… without showing it to be *actual*". L93 adds that the tenet is held "not as a directly introspectible datum". Two open tasks edit other lines of this page (todo L4418: L55, L131, L143; todo L3489: L163); neither names L159.
- **OLD** (23 words): `Resolving normative conflict is among the clearest cases of consciousness doing causal work — the agent adjudicates between demands and acts on the result.`
- **NEW** (30 words): `Resolving normative conflict is where, on the Map's reading, consciousness would do causal work — the agent adjudicates between demands and acts on the result — a posit [[tenets#^tenet-3-standing|shown available, not actual]].`
- **Word effect**: +7. Page 2,994 of 4,000 (topics); the two open tasks budget about +20 and +30 on the same page.

### 4. [concepts/self-stultification.md](/concepts/self-stultification/) L207: the Tenet 5 paragraph states the refutation the paragraph above it disclaims

- **Tenets**: 5 (one-sided) and 3 (over-statement of the argument).
- **Issue**: L205 ends "The Map holds Bidirectional Interaction not because self-stultification refutes epiphenomenalism inside its own framework". L207, the next paragraph, calls the rival's simplicity "self-stultifying" and the theory one "that cannot be rationally believed", flat, and extends the charge to reductive physicalism. `tenets.md` L103: the live disagreement belongs elsewhere "rather than at "epiphenomenalism is self-undermining," which the strongest version of the position survives"; L145 makes the parsimony discipline symmetric. The window's own edits state the narrower scope on two sibling pages: `topics/consciousness-and-the-normativity-of-reason` L139, "Self-defeat threatens only a view that denies rational norms outright", and L137, "An identity theorist agrees the grasp is efficacious, as a brain state; this argument does not reach that view". The sentence also uses the "not a … but a …" construction the style guide bars. The open task on this page (todo L2391) owns L181, L197, L205 and the lead; it does not name L207.
- **OLD** (35 words): `But this apparent simplicity is self-stultifying. A theory that cannot be rationally believed gains nothing from being simple. Parsimony that eliminates the conditions for rational belief is not a theoretical virtue but a structural flaw.`
- **NEW** (29 words): `If the charge held, that simplicity would buy nothing; but the strongest epiphenomenalism survives it ([[tenets#^tenet-3-epiphenomenalism|tenets]]), and an identity theorist is not touched. Parsimony therefore decides neither way here.`
- **Word effect**: −6. Page 3,483 of 3,500 (concepts), 16 words under the gate, so the edit must not grow; todo L2391 needs the freed words for its L181 addition.

## Summary

No page contradicts a tenet or concedes epiphenomenalism. Sixty-three of the 64 pages have a "Relation to Site Perspective" (or "Relation to the Map's Perspective") section and each was read in full; the exception is `positions/perception-and-the-interface`, a register file whose format has none. The lines the window's commits added were read for all 64 pages, and the lines they removed were read for the 19 pages the driver named.

The window's edits are well calibrated where they landed. The Buddhist, witness, alief, colour, nomic, minimal-consciousness, recognition and substance-commitment sections state Tenet 5 both ways, grade their data as compatible and name the rival that predicts the same thing. The new sentences on the 19 named pages sit inside the tenets: Clarke is cited as declining the Map's step, Stapp's fit with Whitehead is called "built by selection", Kant's spontaneity is given as "a philosophical precedent and no evidence", and the Greenblatt and Gallow sentences on `topics/instrumental-convergence` are descriptive and enlist neither author.

The defects are sentences those edits did not reach. Three of the four priority items are a Relation paragraph left at the old grade beside a paragraph regraded the same day (items 1, 2 and 4). The commonest secondary form is Tenet 5 run against the rival only (6 of 12, and part of two more).

Checks with a zero result:

- No sentence in the window says Tenet 5 binds, governs or constrains only the Map's reasoning. The two "binds" uses found are symmetric (`concepts/depersonalisation` L93, `topics/clinical-insight-presented-and-judged-unreality` L132). The open sweep, not re-reported here, is todo L10711: "P3: 10 live pages introduce Tenet 5 with a one-sided lead-in ("binds / governs / constrains the Map's own reasoning"), where `tenets.md` says the discipline is symmetric: parsimony cannot decide for or against a framework". None of its ten pages is in this window and no additional page was found.
- No page "rejects the exclusion principle".
- No Buddhist source is enlisted for Tenet 4; both Buddhist pages now mark that tenet as a bedrock disagreement.

Anchor sentences used, quoted from [tenets/tenets.md](/tenets/) as read in this run:

- L145: "The discipline is symmetric: parsimony cannot decide for or against a framework when the relevant knowledge is incomplete."
- L107: "Outcome-selection, not context-selection — and what that costs." and "influence over *which outcome* becomes actual".
- L95: "The interface argument shows Tenet 3's downward causation to be *available*—consistent with physics, not excluded by causal closure—without showing it to be *actual*."
- L117: "This is the argument that carries the tenet's weight."
- L184: "branch-relative Everettian agency being otherwise available".
- L103: "rather than at "epiphenomenalism is self-undermining," which the strongest version of the position survives".
- L71: "The Map does not commit to any specific mechanism but holds that *some* such interface exists".

## Warnings (secondary)

Each quoted string has `grep -c -F` = 1 at the line given. None is quoted in an open task.

1. [concepts/skill-delegation.md](/concepts/skill-delegation/) L56 (Tenet 2, bandwidth): "the low-bandwidth [quantum interface](/tenets/#minimal-quantum-interaction)" pipes a bandwidth claim to the tenet anchor. The same day's edit at L136 states the rule the link breaks: "The tenet says only that the influence is minimal, bounding its detectability; low bandwidth belongs to the Map's interface hypothesis". Suggested: move the link to `[[bandwidth-of-consciousness]]` or drop "low-bandwidth" from the link text. Same page, L138 (Tenet 5): "The simpler account covers the neural facts but not the phenomenal ones." runs the tenet against the neural account only, after the body edits conceded "a physical controller fits both".
2. [topics/dualist-perception.md](/topics/dualist-perception/) L162 (Tenet 3, evidence grade): "all suggest that consciousness shapes the perceptual field rather than passively receiving it", under "**Bidirectional Interaction** predicts". Binding, constancies and attentional selection are predicted equally by the workspace accounts the paragraph above (L160, regraded 2026-12-23) now names. Rung earned: compatible. Listed report-only by the 2026-11-20 check (todo L5688 Notes) and never queued. Page 3,990 of 4,000: length-neutral only.
3. [topics/primary-secondary-quality-boundary.md](/topics/primary-secondary-quality-boundary/) L93 (Tenet 5, one-sided): "which is precisely the tenet's claim" closes a paragraph that uses the tenet only against the two-category picture. The sibling edited the same day binds both ways: `topics/colour-ontology-and-the-secondary-quality-residue` L105, "The same limit binds the Map's own preference for the experience address over the primitivist's object address." Suggested: add that clause's counterpart. Page 2,995 of 4,000.
4. [concepts/process-philosophy.md](/concepts/process-philosophy/) L164 (Tenet 5, one-sided): "Sometimes complexity better captures reality." The same sentence on the apex (`apex/process-and-consciousness` L179) is parked under the tiebreaker NEEDS-HUMAN; this one is named nowhere.
5. [topics/consciousness-and-normative-force.md](/topics/consciousness-and-normative-force/) L165 (Tenet 5, one-sided): "appears parsimonious but requires dismissing the primary data". Could ride with priority item 3.
6. [voids/imagery-void.md](/voids/imagery-void/) L135 (Tenet 5, one-sided): "The Map treats this as a textbook instance where simplicity hid the territory". The apex on the same cluster qualifies the point (`apex/phenomenal-variation-within-a-species` L166, "the parsimony charge does not stick and the Map has to win the grain dispute on its merits"). L133 on this page is owned (below); L135 is not.
7. [topics/phenomenology-of-intellectual-life.md](/topics/phenomenology-of-intellectual-life/) L212 (Tenet 1, flat): "but they do not experience necessity" asserts the Map's side as fact. L220 (Tenet 5): "this parsimony requires ignoring the data". L216 gives the quantum Zeno model with no [P-Q4](/positions/quantum-interface/#p-q4) qualifier. L214 on the same page is correctly graded.
8. [concepts/cognitive-phenomenology.md](/concepts/cognitive-phenomenology/) L218 (Tenet 5, one-sided): "The debate's persistence shows the "simpler" view hasn't won." The topic page carries the symmetric clause ("The tenet binds the Map too", `topics/cognitive-phenomenology-and-the-irreducibility-of-thought` L135). Page 3,413 of 3,500.
9. [topics/tactile-consciousness-and-the-interface.md](/topics/tactile-consciousness-and-the-interface/) L86 (Tenet 4): "an indexical determinacy the Map's rejection of branching worlds is meant to secure". Which body is felt as mine is determinate branch-relatively (`tenets.md` L172, "determinate first-person phenomenal facts are available branch-relatively"). Suggested: "which the tenet's indexical objection presupposes and no tactile datum supplies".
10. [concepts/brain-interface-boundary.md](/concepts/brain-interface-boundary/) L172 (Tenet 5, verdict for the Map): "The five criteria are complex, but necessary." L170 ("has nothing to select") is the form todo L3502 records as acceptable and is not flagged. Page 3,397 of 3,500.
11. [concepts/epiphenomenalism.md](/concepts/epiphenomenalism/) L179 (Tenet 2): "tenet provides a mechanism: consciousness acts at points of quantum indeterminacy". `tenets.md` L71: "The Map does not commit to any specific mechanism"; L95 records that "no worked toy model of the coupling exists". Suggested: "names a locus".
12. [topics/eastern-philosophy-consciousness.md](/topics/eastern-philosophy-consciousness/) L191 (Tenet 2, evidence grade): "reveals consciousness operating at finer timescales than ordinary awareness accesses" reports a contemplative claim as a finding. Suggested: "reports". Could ride with priority item 1 at zero words.

## Notes

1. [positions/perception-and-the-interface.md](/positions/perception-and-the-interface/) has no site-perspective section, as register files do not. Its 2026-12-24 update moves the thermal gradient to the significance tier as "the Map's inference, asserted by neither authority" and says "nothing is raised"; consistent with the tenets.
2. [topics/instrumental-convergence.md](/topics/instrumental-convergence/) L73: "can be formed but not certified adequate" is conditional on dualism and matches the wording of its parent page. Under the corridor reading (`tenets.md` L75, aggregate Born measure intact) the underdetermination reaches only intention-conditioned outcomes; the page does not say so. Russell is cited for a parallel conclusion, not for dualism.
3. [topics/neural-refresh-rates-and-the-smoothness-problem.md](/topics/neural-refresh-rates-and-the-smoothness-problem/) L151: "three independent structural mismatches" and "collective force" count convergence without the common-cause check [P-M2](/positions/methodology-and-calibration/#p-m2) requires. L145 "the rhythmicity of neural sampling is well evidenced" now sits beside the Brookshire null added in the window; todo L10273 owns the standing of that null.
4. [concepts/carrolls-regress.md](/concepts/carrolls-regress/) L73: "That structural recurrence is the Map's evidence, weighed under [Occam's Razor Has Limits](/tenets/)" uses Tenet 5 as a weighing aid for the Map. The paragraph flags the whole bridge as speculation and keeps the physicalist reading live, so it is defensible.
5. [apex/phenomenal-variation-within-a-species.md](/apex/phenomenal-variation-within-a-species/) L164: "is what the framework predicts". The next sentence names the rivals that fit the same data, so the paragraph grades itself as compatible.

## Already Owned

Open tasks in the active part of [workflow/todo.md](/workflow/todo/) own these loci; they are not counted above. Each string was confirmed live (count 1).

- `apex/process-and-consciousness` L177 "supports rejecting many-worlds" — todo L1899, "P3: `apex/process-and-consciousness` L129/L135/L177 read No Many Worlds off process philosophy and temporal phenomenology…". The concept page it should match already reads "compatibility only".
- `apex/process-and-consciousness` L179 "demonstrates that complexity may be necessary" — left by todo L1899 and L3161 to todo L97, "NEEDS-HUMAN (doctrine) 2026-09-19: the Tenet-5 "parsimony tiebreaker" rule…" (blocked on a human decision).
- `concepts/subjective-aim` L100 "no simpler framework can capture it" — todo L10673, "P3: `concepts/subjective-aim` states Whitehead's panexperientialist principle in the Map's voice… its Tenet 5 paragraph is one-sided".
- `topics/dream-consciousness` L217 "Lucid dreaming provides direct evidence" and L223 "Filter theory adds one postulate" — todo L3619, "P3: `topics/dream-consciousness` calls Konkoly 2026 "early causal evidence" (L137)…".
- `concepts/self-stultification` L205 "then we could not know it was epiphenomenal" — todo L2391, "P3: hub `concepts/self-stultification` — finish the narrowing the 2026-11-02 L45 lead now states…".
- `topics/argument-from-reason` L149 "but the simplicity is self-stultifying" — todo L8469, "P3: `topics/argument-from-reason` still states the self-defeat conclusion flatly in four places…".
- `concepts/reasons-responsiveness` L126 "A metaphysics that cannot account for rational justification cannot be rationally accepted." — todo L3919.
- `topics/consciousness-and-normative-force` L163 "Many-worlds dissolves this" — todo L3489, "P3: MWI/agency sweep, part 2 of 3…".
- `voids/imagery-void` L133 "which is what [Dualism](/tenets/#dualism) predicts" — todo L7353, "P3: Four voids read as tenet support against [P-V3](/positions/voids-as-evidence/#p-v3) (tenet-check 2026-11-27 B1–B4)…".
- `voids/perceptual-reality-monitoring-void` L121 "strengthens the broader claim" — same task, todo L7353. The task cites the old line numbers L110/L112 and does not quote this string; whoever runs it should locate by string.
- `topics/predictive-processing-and-dualism` L141 and L149 "leaves phenomenal consciousness untouched" — todo L8385.

## Carried Forward From 2026-12-23

Every string was re-grepped in this run.

**Fixed since 2026-12-23**: none. No carried sentence has changed.

**Now owned (minted since the last check, still live)**: all four 2026-12-23 priority items.

- `concepts/embodied-cognition` L190 — todo L10108.
- `topics/invertebrate-consciousness-as-interface-test` L135 and L137 — todo L10118.
- `concepts/implicit-memory` L194 — todo L10128.
- `concepts/objections-to-interactionism` L194 — todo L10138.

**Remaining and unowned** (the 16 secondary warnings of 2026-12-23, all count 1 at the same lines, none quoted in a task): `topics/quantum-neural-timing-constraints` L167 and L163; `concepts/quantum-consciousness` L190; `topics/ethics-of-consciousness-invertebrate-question` L115; `topics/the-self-minimal-narrative-and-substantial` L151; `topics/consciousness-and-cognitive-distinctiveness` L186; `concepts/consciousness-selecting-neural-patterns` L154; `topics/embodied-consciousness` L196; `voids/self-opacity` L164; `voids/voids` L335; `topics/the-interface-problem` L159; `concepts/timing-gap-problem` L95; `concepts/stapp-quantum-mind` L168; `concepts/binding-problem` L214 and L206; `topics/phenomenology-of-intellectual-courage` L136; `topics/phenomenology-of-anticipation` L149; `concepts/predictive-processing` L180.

**Notes of 2026-12-23, unchanged**: `concepts/explanatory-gap` L177; `voids/capability-division-problem` L118; `topics/concession-convergence-philosophy-of-mathematics` L126; `concepts/motor-selection` L210 (now quoted in todo L2625).

**Queued items of 2026-12-23**: the ten strings re-checked are all still live at the same lines with their tasks open (`concepts/motor-selection` L198; `topics/quantum-measurement-and-consciousness` L174; `voids/metaphor-void` L96; `apex/phenomenal-output-causal-machinery-dissociation` L219; `topics/consciousness-and-the-physics-of-information` L104; `topics/phenomenology-of-anticipation` L157; `topics/concession-convergence-philosophy-of-mathematics` L122; `concepts/epistemology-of-limit-knowledge` L129; `topics/consciousness-and-cognitive-distinctiveness` L188; `voids/perceptual-reality-monitoring-void` L121). The other five queued items were not re-grepped.

## Pages With No Site-Perspective Section

[positions/perception-and-the-interface.md](/positions/perception-and-the-interface/) (register format; Note 1). The other 63 have one.

## Not Checked

- Page bodies outside the site-perspective section were read only where the window's commits added lines (all 64 pages) or removed them (the 19 named pages). Unchanged body text was not read.
- Removed lines on the other 45 pages were not read, so a Relation sentence stranded by a deletion there would not have been caught.
- No source was opened and no web access was used; every grade compares one Map page with another or with `tenets.md`.
- `archive/` and `hugo/content/` were not checked for the findings above.
- The proposed NEW wordings were not tested against each page's stability notes or prior deep reviews; item 4's "an identity theorist is not touched" should be read against `concepts/self-stultification`'s own treatment of physicalism before it is applied.
- No subagents were spawned; the whole check ran in one context.

## Files Passing All Checks

39 of 64. The other 25 carry a flag, a note or an open task above.

- apex/authority-of-form.md
- apex/cross-modal-capability-division.md
- apex/steelmanning-as-method.md
- concepts/depersonalisation.md
- concepts/naturalist-relationalism.md
- concepts/parsimony-epistemology.md
- concepts/phenomenology-vs-function-axis.md
- concepts/quantum-factorisation-problem.md
- concepts/swampman.md
- concepts/where-the-substance-commitment-enters.md
- concepts/witness-consciousness.md
- topics/alief-and-acting-against-belief.md
- topics/anosognosia-and-the-reversible-self-monitoring-channel.md
- topics/anton-syndrome-and-the-sincere-report-of-seeing.md
- topics/auditory-consciousness-and-the-interface.md
- topics/buddhist-perspectives-on-meaning.md
- topics/chain-of-thought-as-verbal-protocol.md
- topics/clinical-insight-presented-and-judged-unreality.md
- topics/cognitive-phenomenology-and-the-irreducibility-of-thought.md
- topics/colour-ontology-and-the-secondary-quality-residue.md
- topics/consciousness-and-the-normativity-of-reason.md
- topics/eighteenth-century-influx-debate.md
- topics/evaluative-qualia-phenomenal-normativity-across-traditions.md
- topics/indigenous-australian-philosophy-of-consciousness.md
- topics/kants-paralogisms-and-the-maps-subject.md
- topics/outcome-devaluation-and-dual-task-costs-in-parkinsons.md
- topics/philosophy-of-language-under-dualism.md
- topics/the-steelman-for-process-monism.md
- topics/three-dimensional-world-representation-problem.md
- voids/embodiment-cognitive-limits.md
- voids/emergence-void.md
- voids/fusion-void.md
- voids/minimal-consciousness-void.md
- voids/modality-void.md
- voids/mutation-void.md
- voids/nomic-void.md
- voids/plenitude-void.md
- voids/predictive-construction-void.md
- voids/recognition-void.md