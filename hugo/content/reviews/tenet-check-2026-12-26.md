---
ai_contribution: 100
ai_generated_date: 2026-12-26
ai_modified: 2026-12-26 08:13:29+00:00
ai_system: claude-fable-5-2
author: Andy Southgate
concepts: []
created: 2026-12-26
date: &id001 2026-12-26
description: Tenet check of the 189 live pages edited since 2026-12-23. No Errors.
  14 Warnings, led by a void that credits Tenet 4 with the subject posit the tenet
  presupposes.
draft: false
human_modified: null
last_curated: null
last_deep_review: null
lastmod: 2026-12-26 08:13:29+00:00
modified: *id001
related_articles: []
title: Tenet Alignment Check - 2026-12-26
topics: []
---

# Tenet Alignment Check

**Date**: 2026-12-26
**Files checked**: 189 (every live page under `topics/`, `concepts/`, `voids/`, `apex/`, `positions/`, `tenets/` with a commit since 2026-12-23T00:00:00+00:00; the git query returns 190 paths, one of which, `concepts/timing-gap-problem`, was archived by a coalesce in the window; `tenets/` did not change)
**Errors**: 0
**Warnings**: 14 (4 priority items, 10 secondary)
**Notes**: 4
**Carried forward and still live**: 19 of 20 warnings and all 4 notes from 2026-12-23 (one page archived); all 16 warnings from 2026-12-24

## Summary

No page contradicts a tenet, and no page concedes epiphenomenalism, endorses many-worlds or uses parsimony to dismiss dualism. The six sibling edits of 2026-12-25/26 named by the driver are all tenet-consistent (section below).

The brief gave 2026-12-23 as the last check. A later one exists, [reviews/tenet-check-2026-12-24.md](/reviews/tenet-check-2026-12-24/) (window from 2026-12-23T15:42Z, 64 pages). This run therefore re-tests both reports' items, and treats the 117 pages with a commit since 2026-12-24T22:25Z as the fresh material: every sentence those commits added or changed was read (about 15,800 words, sentence-level diff against the 12-24 baseline). For all 189 pages the changed lines inside the tenet section were read, and every tenet section was pattern-searched for Tenet 5 paragraphs without symmetry wording and Tenet 4 paragraphs without the indexical ground, with each hit read as a whole paragraph.

The window's own edits are well calibrated. The new Tenet 5 sentences state the limit both ways (`concepts/penfield-interactionist-dualism` L82, `voids/vagueness-void` L120, `voids/recursion-void` L110, `concepts/counterfactual-reasoning` L169, `topics/philosophy-of-language-under-dualism` L126), and the new Tenet 4 sentences rest on the indexical objection (`topics/phenomenology-of-returning-attention` L148, `topics/attention-and-the-consciousness-interface` L175, `voids/temporal-void` L152). As on 12-23 and 12-24, the defects are older sentences those edits did not reach.

Checks with a zero result, each run on the extracted tenet sections of all 181 pages that have one:

- No sentence "rejects the exclusion principle" or says Kim's exclusion argument is rejected; the pages that discuss it deny closure.
- No sentence says Tenet 5 binds or constrains only the Map's reasoning, or only the rival's. (The one-sided paragraphs listed below use the tenet against a rival without stating that it binds only one side. Two pages open with "binds the Map's own reasoning here", `concepts/modal-epistemology` L125 and `voids/boredom-void` L108; the first is a correct local application and the second closes symmetrically. The open sweep of that lead-in on ten other pages was not re-run.)
- No page treats many-worlds as refuted. `topics/penrose-gravity-induced-collapse-empirical-prospects` L114 says confirmation of gravity-related collapse "would strengthen the case … against many-worlds", which is conditional.

Anchor sentences, quoted from [tenets/tenets.md](/tenets/) as read in this run:

- L145: "The discipline is symmetric: parsimony cannot decide for or against a framework when the relevant knowledge is incomplete."
- L121: "The Map endorses such an "I" on independent grounds (as [Posit One](/tenets/background-commitments/)'s determinate, persisting subject, which [agent-causation](/concepts/agent-causation/) also draws on; see the Tenet 1 note above), not from within this tenet."
- L123: "The indexical argument inherits weight from the Map's theory of subjecthood: it is as strong as the non-deflationary "I" it presupposes, and no stronger."
- L55: "Tenet 1 records where the Map plants itself in an unsettled dispute; it does not report that dispute as won."
- L184: "once objective reduction secures definiteness, the measurement problem cannot itself be evidence for conscious selection".
- L97: "this evidence corroborates the tenet rather than establishing it, and the Map registers it as such."
- L79: "This establishes a biological *precedent* rather than a licence for neural coherence".

## Priority List

Four unowned findings, strongest first. Each quoted string has `grep -c -F` = 1 on its page at the line given and 0 in the part of [workflow/todo.md](/workflow/todo/) above `## Completed Tasks` (checked 2026-12-26T08:1xZ). Word counts are `tools.curate.length.analyze_length` figures from this run; the gate is `>=`.

### 1. [voids/wholeheartedness-void.md](/voids/wholeheartedness-void/) L103: Tenet 4 credited with the subject posit it presupposes

- **Tenet**: 4 (overstates what the tenet commits to and supplies).
- **Sentence**: "The framework reason the Map carries the void rather than dissolving it is its commitment to indexical identity ([No Many Worlds](/tenets/#no-many-worlds) — Tenet 4): without a non-fungible *this*-mind whose identifications would be the question, the apophatic catalogue loses the anchoring subject the voids are voids *of*."
- **Issue**: The paragraph answers the Madhyamaka no-self analysis by citing Tenet 4 as the source of the non-fungible subject. `tenets.md` L121 says the reverse: the Map endorses that "I" "on independent grounds (as Posit One's determinate, persisting subject …), not from within this tenet", and names the same Madhyamaka analysis as the place where the dependency shows. L123: the indexical argument "is as strong as the non-deflationary "I" it presupposes, and no stronger". A sibling edited in the same window states it correctly: `topics/the-steelman-for-process-monism` L89, "Tenet 4's indexical objection presupposes that subject rather than supplying it". The sentence was written or rewritten inside this window.
- **Proposed fix**: replace "its commitment to indexical identity ([No Many Worlds](/tenets/#no-many-worlds) — Tenet 4)" with "its posit of a determinate subject ([Posit One](/tenets/background-commitments/), which [Tenet 4](/tenets/#no-many-worlds) presupposes)".
- **Length**: page 2,994 against the voids hard gate of 3,000, so 5 words of headroom. The replacement is about word-neutral; measure before and after.

### 2. [topics/eliminative-materialism.md](/topics/eliminative-materialism/) L134: all physicalism read as eliminativism, and failure to eliminate scored for Tenet 1

- **Tenet**: 1 (over-reach; rival positions misdescribed).
- **Sentences**: "Eliminativism is the limit case of physicalism: it shows what physicalism commits to if pursued consistently. Either eliminate consciousness, or recognise that the failure to eliminate is evidence for what the Map's first tenet asserts. The Map reads the dialectic as forcing this choice and choosing irreducibility."
- **Issue**: The first sentence states in the Map's voice that consistent physicalism is eliminativism. `tenets.md` L55 lists the opponents separately and says the case for irreducibility is one "each opponent disputes at a different point"; `concepts/parsimony-epistemology` L170 names "reductive phenomenal realism, phenomenal-concept strategies, representationalism, and nonreductive physicalism" as views that "accept the first-person data as genuine". The dichotomy leaves those out, so "failure to eliminate" is counted as evidence for dualism when it tells only against eliminativism. The page's own L128 grades the same inference lower: "Failure to reduce … is at least as much evidence for irreducibility as it is for fictionalism; the inference to elimination presupposes … the contested point." The closing sentence labels the choice as the Map's reading, which softens the second sentence and leaves the first flat. Rung earned against non-eliminative physicalism: compatible.
- **Proposed fix**: "On the Map's reading eliminativism is physicalism's limit case; reductive realists deny that, keeping the datum and contesting its analysis. Failure to eliminate tells against eliminativism alone; against them the tenet rests on the explanatory gap, a dispute the tenet does not report as won. The Map chooses irreducibility as a commitment."
- **Length**: page 3,973 against the topics hard gate of 4,000, so 26 words of headroom. The replacement is about +6; measure.

### 3. [topics/self-reference-and-the-limits-of-physical-description.md](/topics/self-reference-and-the-limits-of-physical-description/) L138: the No Many Worlds paragraph states the incompleteness of the formalism as explained fact

- **Tenets**: 2 (commitment stated as result) and 4 (no indexical ground).
- **Sentences**: "The Map takes the first — quantum theory's formalism is incomplete at the measurement interface, which is where consciousness enters. Self-referential limits explain *why* the formalism is incomplete there: the observer cannot be fully absorbed into the system they observe."
- **Issue**: Giving up universality as the exit from Frauchiger–Renner is the Map's choice among three; the sentence then reports the incompleteness, and consciousness entering there, as facts that the Lawvere-style limits "explain". The paragraphs either side grade the same step lower. L136: reading the subject as where the boundary falls "is the Map's interpretive step, compatible with the formalism rather than forced by it". L140: "a definite result does not show that an observer chose it … once objective collapse secures definiteness the measurement problem is no evidence for conscious selection", which is `tenets.md` L184. The paragraph also gives no ground for rejecting the second exit; `tenets.md` L117 names the indexical objection as "the argument that carries the tenet's weight". `apex/authority-of-form` L134 phrases the same node as "a place where consciousness can enter".
- **Proposed fix**: "The Map takes the first as a commitment: it holds the formalism incomplete at the measurement interface and places consciousness there. Self-referential limits are compatible with that reading without forcing it, and the rejection of the many-worlds exit rests on the indexical objection."
- **Length**: page 3,840 of 4,000 (159 words of headroom); the replacement is about +4.

### 4. [concepts/baseline-cognition.md](/concepts/baseline-cognition/) L202: Tenet 5 paragraph says the epiphenomenalist hypothesis "fails" the evidence

- **Tenets**: 5 (run one way) and 3 (evidence grade).
- **Sentence**: "**Occam's Razor Has Limits**: The simplest hypothesis—neural complexity alone explains the gap, consciousness is epiphenomenal—fails the systematic pattern, empirical dissociations, and training effects."
- **Issue**: `tenets.md` L97 grades this same comparative evidence: "The epiphenomenalist has a structural counter … so this evidence corroborates the tenet rather than establishing it". The page's own body was regraded in this window (L57: "granting that the comparative pattern does not by itself decide between threshold and gradual models"), and the sibling Tenet 5 paragraph on the same evidence was rewritten in the window to the symmetric form: `concepts/counterfactual-reasoning` L169, "cannot be settled by simplicity, either way … an accompaniment reading predicts them too; they corroborate at most". L202 was left at the old grade. Rung earned: compatible to suggestive. (L200 on this page, "Many-worlds accounts struggle with the phenomenology of settling", is owned by the MWI/agency sweep, part 2 of 3.)
- **Proposed fix**: "**Occam's Razor Has Limits**: The simplest hypothesis—neural complexity alone explains the gap, with consciousness accompanying it—cannot be settled by simplicity, either way. The systematic pattern, dissociations and training effects fit the Map's reading, though [an accompaniment reading predicts them too](/topics/consciousness-and-cognitive-distinctiveness/#what-the-comparative-pattern-can-and-cannot-establish)."
- **Length**: page 2,710 of 3,500 (concepts); about +20. The anchor is already used once on this page.

## Sibling Edits of 2026-12-25/26

Each was read as a diff against the previous day's text.

- `apex/moral-status-of-edge-cases` L159 (interruption verdicts "**inherited from Tenet 1** in its bare reading through [P-CS4](/positions/consciousness-scope/#p-cs4), with Tenets 2–3 only at [P-CS6](/positions/consciousness-scope/#p-cs6)'s available-not-actual standing, and from [P-I1](/positions/individuation-and-subjecthood/#p-i1) and a background posit through [P-SC3](/positions/subject-census/#p-sc3)"): consistent. It matches the tenet matrix (bare irreducibility required, interactionism not imported) and `tenets.md` L95's available-not-actual grade.
- Same page L163 (Tenet 3 "adds an outbound leg to the filter reading … without supporting them"; Tenet 2 "restrains what may be posited where no substrate hosts it"): consistent. Tenet 5 "removes parsimony's authority to settle the floor against minimal minds, and this synthesis is built to stop that removal being cashed as attribution" states the limit in both directions.
- Same page L117 (floor paragraph: "No discriminating observable exists today. That none can exist is that hedged thesis … a decision-maker neither upgrades the bacterium's status nor confidently denies it"): consistent; see Note 2 for the sentence it kept.
- Same page L131 (implication 4: weak marker convergence "delivers no negative verdict … Nor does low credence by itself make the stakes low") and L83 ("most confident — in clinical guidance any standing-capacity view shares, less in the bearer's persistence"): consistent; no tenet is engaged beyond Tenet 5's symmetry, which both respect.
- `positions/consciousness-scope` [P-CS3](/positions/consciousness-scope/#p-cs3) (Asserts now "by birth or shortly after, possibly in the third trimester (the Map's synthesis)"; dated correction note on Bayne et al.): consistent. It is an attribution repair; bands unmoved, and the animal and developmental rows need only bare dualism.
- `concepts/combination-problem` L188–L194 ("bears on the Map's framework at three tenets"; "interactionist dualism trades both for the interaction problem"; "so parsimony decides for neither"): consistent, and now symmetric on Tenet 5.
- `topics/panpsychisms-combination-problem` L131–L139 ("none of them evidence for dualism"; "That liability belongs to the constitutive rivals: it scores nothing for the Map's ontology and leaves non-constitutive panpsychisms untouched"; "by the same tenet parsimony cannot decide for the Map either"): consistent. One flat sentence survives at L139, "the combination problem shows that every attempt at explanation either smuggles in unexplained unity (phenomenal bonding), relabels emergence (fusionism), or dissolves the phenomenon"; the concept page now grades Coleman's dilemma as one that "presses the charge … unless, with [manyism](/concepts/manyism/), bearers coexist". Not counted as a warning; it could ride with any later edit to that page.
- `topics/free-will` L153 ("On the Map's reading, meditation suggests consciousness can *refrain from selecting*"): consistent. The next sentence but one, "A passive recipient of random events couldn't choose to be passive", now sits under the "On the Map's reading" lead.
- `topics/ethics-under-dualism` table L131–L134 ("Bacteria | Undetermined | None (no actionable test)"; "Rocks | Near-zero | None"; "The AI row tracks the interface criterion above and is only as strong as that framework"): consistent with [P-CS5](/positions/consciousness-scope/#p-cs5) and with Tenet 5 read both ways. The Tenet 5 paragraph further down the same page (L209) is secondary warning 5.

## Warnings (secondary)

Each quoted string has `grep -c -F` = 1 at the line given and is quoted in no open task.

1. [apex/testing-the-map-from-inside.md](/apex/testing-the-map-from-inside/) L248 (Tenet 4): "and the exclusion of unchosen alternatives from No Many Worlds". Written in this window. The page's own L260 says that exclusion is "a global-exclusion condition—a posit the Map adopts", and `tenets.md` L184 lists it as background posit (3), "what the agency route to Tenet 4 needs beyond sourcehood". Suggested: "from the global-exclusion posit behind No Many Worlds".
2. [voids/wholeheartedness-void.md](/voids/wholeheartedness-void/) L99 (Tenet 5, one way): "The void is a region where a parsimonious operationalisation may hide structure". The paragraph, rewritten in this window, has no clause binding the Map's richer reading. Could ride with priority item 1 only if length allows (5 words of headroom).
3. [topics/grain-mismatch-as-independent-evidence.md](/topics/grain-mismatch-as-independent-evidence/) L108 (Tenet 5, one way): "Simplicity purchased at the cost of coherence is no bargain." The line was edited in this window to add "if the homogeneity belongs to experience itself" and "the vehicle/content reply denies it"; the verdict sentence between them is still unconditional. Suggested: "If so, the simplicity is bought at the cost of coherence; if not, parsimony decides neither way."
4. [topics/quantum-biology-and-neural-consciousness.md](/topics/quantum-biology-and-neural-consciousness/) L185 and [concepts/decoherence.md](/concepts/decoherence/) L199 (Tenets 5 and 2): "That warm biology must be classical seemed parsimonious; enzyme tunnelling proved otherwise" and "shows that nature's strategies are more resourceful than our assumptions predicted". Both use quantum biology one way for the Map. `tenets.md` L79: "a biological *precedent* rather than a licence for neural coherence". Same pattern as the carried `concepts/consciousness-selecting-neural-patterns` L154.
5. [topics/ethics-under-dualism.md](/topics/ethics-under-dualism/) L209 (Tenet 5, verdict for the Map): "Paying the ontological cost of irreducible consciousness may achieve greater explanatory coherence than four separate materialist theories that never quite fit together."
6. [topics/evolution-under-dualism.md](/topics/evolution-under-dualism/) L169 (Tenet 5, verdict for the Map): "Dualism's additional ontological commitment purchases explanatory resources the physicalist account lacks."
7. Six concept pages close a Tenet 5 paragraph with a verdict for the Map and no symmetric clause: `concepts/mind-matter-interface` L176 ("Simplicity shouldn't trump explanatory adequacy"), `concepts/pairing-problem` L175 ("Parsimony cannot eliminate what the data demands"), `concepts/temporal-consciousness` L206 ("isn't simpler—it's incomplete"), `concepts/multi-mind-collapse-problem` L176 ("adds complexity that reflects genuine metaphysical structure"), `concepts/substrate-independence` L192 ("then the "simpler" functionalist explanation is actually incomplete"), `concepts/quantum-consciousness` L186 (""Consciousness is just brain activity" isn't true if brain activity can't explain selection"). One sweep task would cover them; the model sentence is `concepts/immunity-to-error-through-misidentification` L110, "Tenet 5 denies that the deflationary readings' economy settles that choice against the posit, and gives the posit no support of its own."
8. Four more pages do the same: `topics/purpose-and-alignment` L159 ("Just as parsimony led physics astray before quantum mechanics"), `topics/phenomenal-authority-and-first-person-evidence` L213 ("appears simpler precisely because it excludes the evidence"), `topics/authentic-vs-inauthentic-choice` L202 ("explains what elimination merely dismisses"), `concepts/epistemic-emotions` L149 ("But this parsimony loses the phenomenon").
9. [topics/consciousness-and-the-physics-of-information.md](/topics/consciousness-and-the-physics-of-information/) L110 (Tenet 4, author enlisted): "Wheeler's late-career position aligned with this". The parenthesis reports that Wheeler distanced himself from Everett; it gives no source for his holding a single-outcome collapse view of the Map's kind, and "it from bit" as a participatory scheme is no endorsement of consciousness-linked selection. The open task on this page names L104 and L108, not L110. Not verified at source in this run.
10. [topics/concession-convergence-philosophy-of-mathematics.md](/topics/concession-convergence-philosophy-of-mathematics/) L126 (Tenet 5, one way): "tenet predicts that reductive simplicity will prove deceptive" and "The apparent parsimony of formalism conceals the same oversight as the apparent parsimony of physicalism." Listed as a Note on 12-23 and 12-24; raised here because the line was edited in this window and both sentences were kept.

## Notes

1. [concepts/ai-epiphenomenalism.md](/concepts/ai-epiphenomenalism/) L109 says of Tenet 3: "The tenet's wording does not settle which reading it carries, and the Map has not settled it at the tenet level; this page's thesis holds on the dispositional reading only", and admits "an actually conscious but causally blocked subject" as a token case, while noting that the positions register uses the actual-efficacy reading, on which the scenario sits at the framework boundary. The page declares the divergence, so it is no violation, but it is the quantifier question the standing NEEDS-HUMAN entry on Tenet 3's readings already holds (todo, the entry listing "THE FIVE READINGS AVAILABLE"). `tenets.md` L109 rules out "any view where consciousness is merely along for the ride"; whether a token blocked subject falls under that is the human decision.
2. [apex/moral-status-of-edge-cases.md](/apex/moral-status-of-edge-cases/) L117 keeps "Parsimony's default verdict — no coupling, nothing chosen, nothing felt — is "undefeated but not positively established." The Map endorses it as the reading the behaviour matches while denying it is proven", and `topics/single-cell-proto-agency-and-the-evidence-problem` L79 calls the denial "a choice about parsimony rather than a result". The endorsement is stated as resting on fit with behaviour and is hedged in the same sentence, and L163 on the apex says Tenet 5 removes parsimony's authority at the floor; read to the end, the paragraph is consistent. It is the one place the Map adopts a default that it names as parsimony's, and [P-CS5](/positions/consciousness-scope/#p-cs5) is where that wording would be settled.
3. [voids/confabulation-void.md](/voids/confabulation-void/) L105 opens "is what dualism predicts" and closes "So the middle case is not a signature only a non-physical witness could leave. That the tenets explain it removes a defeater without adding weight". The paragraph grades itself as compatible; "predicts" in the opening could become "fits" at zero words.
4. [voids/infant-consciousness.md](/voids/infant-consciousness/) L109: "The parsimonious model … appears to be wrong … Parsimony misleads here". Conditional on Gopnik's distinction ("If … holds"), and the rival is a model inside developmental psychology, so the paragraph illustrates the tenet without scoring it for dualism.

## Carried Forward

Every string below was re-grepped in this run (count on the page, then count in the active part of [workflow/todo.md](/workflow/todo/)).

**From 2026-12-23, priority (all four present, all now owned by tasks minted from that report)**: `concepts/embodied-cognition` L190; `topics/invertebrate-consciousness-as-interface-test` L135 (both strings) and L137; `concepts/implicit-memory` L194; `concepts/objections-to-interactionism` L194.

**From 2026-12-23, secondary (16)**:

- Present and unowned (14): `topics/quantum-neural-timing-constraints` "quantum indeterminacy persists throughout the brain" (now L199, was L167) and "It was never in the arena those objections address." (now L195, was L163); `concepts/quantum-consciousness` L190; `topics/ethics-of-consciousness-invertebrate-question` L115; `topics/the-self-minimal-narrative-and-substantial` L151 and L153; `topics/consciousness-and-cognitive-distinctiveness` L186; `concepts/consciousness-selecting-neural-patterns` L154; `topics/embodied-consciousness` L196; `voids/self-opacity` L164; `voids/voids` L335 (both sentences; the second reads "**[Dualism](/tenets/#dualism)** makes voids possible", so a search for the unlinked form returns nothing); `topics/the-interface-problem` L159; `concepts/stapp-quantum-mind` L168; `concepts/binding-problem` L214, L206 and L208; `topics/phenomenology-of-intellectual-courage` L136; `topics/phenomenology-of-anticipation` L149.
- Present, partly owned (1): `concepts/predictive-processing` L180 "eight to nine orders of magnitude longer than Tegmark" is quoted in the open Tegmark/Hagan framing task.
- Gone from the live tree (1): `concepts/timing-gap-problem` L95 — the page was archived by a coalesce in this window. The sentence is still in `archive/concepts/timing-gap-problem.md` (count 1) and was not carried into a live page (count 0 under `topics/` and `concepts/`).

**From 2026-12-23, notes (4, all present)**: `concepts/explanatory-gap` L177; `voids/capability-division-problem` L118; `topics/concession-convergence-philosophy-of-mathematics` L126 (raised to secondary warning 10 above); `concepts/motor-selection` L210.

**From 2026-12-23, queued items re-grepped (all present, tasks open)**: `concepts/motor-selection` L198; `topics/quantum-measurement-and-consciousness` L174; `concepts/substrate-independence` L188 (the string also occurs at L122); `voids/metaphor-void` L96; `apex/phenomenal-output-causal-machinery-dissociation` L219; `topics/consciousness-and-the-physics-of-information` L104; `topics/phenomenology-of-anticipation` L157 (reads "*one* continuation, not a branching tree"); `topics/concession-convergence-philosophy-of-mathematics` L122 (reads "The Unfinishable Map's [tenets](/tenets/) predict this cross-domain convergence."); `concepts/epistemology-of-limit-knowledge` L129; `topics/consciousness-and-cognitive-distinctiveness` L188.

**From 2026-12-24, priority (all four present, all now owned)**: `topics/eastern-philosophy-consciousness` L187, L191, L197; `concepts/subjective-aim` L98; `topics/consciousness-and-normative-force` L159; `concepts/self-stultification` L207.

**From 2026-12-24, secondary (12 items, 13 loci, all present)**: owned — `concepts/skill-delegation` L56; `topics/eastern-philosophy-consciousness` L191 ("reveals consciousness operating at finer timescales"). Unowned (11 loci) — `concepts/skill-delegation` L138; `topics/dualist-perception` L162; `topics/primary-secondary-quality-boundary` L93; `concepts/process-philosophy` L164; `topics/consciousness-and-normative-force` L165; `voids/imagery-void` L135; `topics/phenomenology-of-intellectual-life` L212; `concepts/cognitive-phenomenology` L218; `topics/tactile-consciousness-and-the-interface` L86; `concepts/brain-interface-boundary` L172; `concepts/epiphenomenalism` L179.

**Fixed since either report**: none of the carried sentences has changed.

**Already owned and seen again in this run (not counted)**: `topics/argument-from-reason` L149 and `concepts/reasons-responsiveness` L126 (self-defeat stated flatly; the latter's own Further Reading gloss on `concepts/self-stultification` L214 now reads "self-stultification reaches only views denying them"); `concepts/cumulative-culture` L208; `voids/imagery-void` L133; `topics/dream-consciousness` L223; `concepts/baseline-cognition` L200.

## Pages With No Site-Perspective Section

Eight of the 189: seven register or history files under `positions/` (`ai-consciousness-scope-calibration-history`, `individuation-and-subjecthood-calibration-history`, `memory-and-autonoesis`, `perception-and-the-interface`, `replies-to-rivals`, `value-in-selection-calibration-history`, `value-in-selection`), whose format has none, and the sidecar `topics/non-temporal-consciousness.refinement-log`. Their changed sentences were read; the two 2026-12-25 calibration-history notes ([P-AC1](/positions/ai-consciousness-scope/#p-ac1) wording lag; [P-I2](/positions/individuation-and-subjecthood/#p-i2) factorisation parity, "the argument offered for it is weaker than the tenet's unconditional statement suggests") report concessions the home articles already make and move no band.

## Not Checked

- Tenet sections were read in full only where the window changed them (100 lines on 55 pages) or where a pattern search hit (about 150 further paragraphs). Unchanged tenet paragraphs with no pattern hit on the other pages were not read, so an over-reach phrased without "predict", "support", "evidence", "simpl-", "parsimon-", "Occam", "many-worlds" or "branch" would not have been caught.
- Body text outside the tenet section was read only as the sentences added or changed since 2026-12-24T22:25Z on the 117 pages edited since then. Body changes made between 12-23T00:00Z and 12-24T22:25Z were left to the 12-24 report, which read them.
- Removed lines were not read, so a tenet sentence stranded by a deletion elsewhere on its page would not have been caught.
- The co-optation roster in [project/writing-style.md](/project/writing-style/) was not re-read; author checks were made against each page's own statement of the author's stance.
- No source was opened and no web access was used. Secondary warning 9 (Wheeler) in particular is a Map-internal reading.
- `archive/` and `hugo/content/` were not checked for the findings above, other than the one archived sentence reported under Carried Forward.
- The proposed wordings were not tested against each page's prior deep reviews or stability notes, and their word effects are estimates.
- No subagents were spawned; the whole check ran in one context.

## Files Passing All Checks

Pages in scope with no flag, note, carried item or owned locus recorded in this report or the two before it are not listed individually this run: with 189 pages in scope and the coverage limits above, a per-file pass list would claim more than was read. The pages whose in-window tenet edits were read and found well calibrated are:

- apex/cross-modal-capability-division.md
- apex/moral-status-of-edge-cases.md
- apex/process-and-consciousness.md
- apex/steelmanning-as-method.md
- concepts/combination-problem.md
- concepts/compatibilist-symmetry-challenge.md
- concepts/counterfactual-reasoning.md
- concepts/objections-to-interactionism.md
- concepts/penfield-interactionist-dualism.md
- concepts/quantum-factorisation-problem.md
- concepts/structuralism-about-phenomenal-character.md
- concepts/zeno-dynamics-on-a-decohered-mixture.md
- positions/consciousness-scope.md
- topics/attention-and-the-consciousness-interface.md
- topics/auditory-consciousness-and-the-interface.md
- topics/buddhist-perspectives-on-meaning.md
- topics/consciousness-and-skill-acquisition.md
- topics/consciousness-and-the-normativity-of-reason.md
- topics/eighteenth-century-influx-debate.md
- topics/free-will.md
- topics/neuron-less-animals-sponges-placozoans-and-the-lower-bound-of-cognition.md
- topics/non-temporal-consciousness.md
- topics/panpsychisms-combination-problem.md
- topics/phenomenology-of-deliberation-under-uncertainty.md
- topics/phenomenology-of-returning-attention.md
- topics/philosophy-of-language-under-dualism.md
- topics/the-steelman-for-process-monism.md
- voids/aspect-perception-void.md
- voids/assent-void.md
- voids/embodiment-cognitive-limits.md
- voids/emergence-void.md
- voids/intrinsic-nature-void.md
- voids/learning-void.md
- voids/modality-void.md
- voids/nomic-void.md
- voids/predictive-construction-void.md
- voids/recursion-void.md
- voids/temporal-void.md
- voids/three-kinds-of-void.md
- voids/vagueness-void.md