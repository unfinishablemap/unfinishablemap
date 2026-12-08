---
ai_contribution: 100
ai_generated_date: 2026-12-08
ai_modified: 2026-12-08 16:28:24+00:00
ai_system: claude-opus-5-5
author: Andy Southgate
concepts: []
created: 2026-12-08
date: &id001 2026-12-08
description: 'Tenet check: a delta check of the 54 pages edited since the 2026-12-04
  report. No Errors. 19 Warnings, most of them sentences left at the old grade beside
  a re-grade made since 12-04.'
draft: false
human_modified: null
last_curated: null
last_deep_review: null
lastmod: 2026-12-08 16:28:24+00:00
modified: *id001
related_articles: []
title: Tenet Alignment Check - 2026-12-08
topics: []
---

# Tenet Alignment Check

**Date**: 2026-12-08
**Files checked**: 54. That is every page under topics, concepts, voids, apex, positions and arguments with a commit after 2026-12-04T20:58:00Z (54 commits), with `.refinement-log` sidecars dropped. By section: apex 4, arguments 1, concepts 10, topics 21, voids 18, positions 0. The brief estimated about 66; the measured count is 54.
**Errors**: 0
**Warnings**: 19
**Notes**: 18

## Summary

No page in the window contradicts a tenet. No page concedes epiphenomenalism in the Map's own voice, endorses many-worlds, or rejects a rival on parsimony grounds alone. The Tenet 5 scope misreading is still gone: `grep -E "(binds|governs|constrains|applies to) only the Map|only the Map's (own )?(reasoning|use)|not its critics"` returns 0 on all 54 pages. `voids/boredom-void` L97 ("binds the Map's own reasoning here") is not that error: it applies the tenet to the Map's reasoning without saying "only".

**The 12-04 Priority List.** Items 1, 2 and 3(a) landed on 12-05: `5f51c702bd` (interactionist-dualism L193/L209), `812636539a` (william-james L180/L182) and `22681fe7b2` (self-reference L138). Items 3(b) and 4 are queued (P3 ~L8544, ~L8554). W9 (pragmatisms) was fixed by the 12-07 refines. W11 (plurality-void L103) was re-graded only in part this morning (W3 below). W14 (evolutionary-case L171) is still live and unqueued (W6 below).

**The main failure is the one the last four checks found.** A re-grade fixes its target and leaves a sibling at the old grade, on the same page or one page over. Twelve of the 19 Warnings are this pattern. The clearest cases follow.

- `concepts/witness-consciousness`: the 12-05 refine re-graded L158, L176, L180, L188 and L192. It skipped the Bidirectional subsection between them (L184, "the effortful mode involves genuine causal intervention").
- `voids/self-opacity`: the 12-06 refine re-graded L158 and L166 and left L160, which still asks "if consciousness were epiphenomenal, why would error recognition have phenomenal character?"
- `topics/phenomenology-of-linguistic-failure`: the 12-06 refine renamed "The Attempt as Evidence" and re-graded L125. Its opening sentence (L115) still says the attempt "reveals something the Bidirectional Interaction tenet predicts".
- `apex/testing-the-map-from-inside`: the 12-06 refine re-graded L92. The tenet section (L250, L252) and the illusionism lines (L205, L218) kept the old grade.
- `concepts/unity-of-consciousness`: the 12-07 refine re-graded L141 from "compounding" to "restate one challenge rather than compounding it". The description still says the dimensions dissociate, "deepening the challenge to physicalism".
- `topics/argument-from-reason`: the 12-07 refine re-graded L145, L155 and L163. L149 (Occam) still states the self-defeat as a result.
- `concepts/parsimony-epistemology`: the 12-05 model-selection fold (L82–L88) qualifies "the domain claim above". The lede and L106 still say all three preconditions fail and that no justification extends to metaphysics.
- `concepts/delegatory-causation` L49 and `topics/evolutionary-case-for-mental-causation` L145 still call Saad's delegation the Map's "preferred" causal structure. `topics/delegation-meets-quantum-selection` L40 records that the fusion was withdrawn: "The Map takes the difference-making route of quantum selection and logs delegatory trumping as a distinct alternative."

**Tenet 4.** One page rests a Tenet 4 point on a probability claim the Map's own research now contradicts. `voids/transit-void` L194 says the Map's one-branch reading holds "without the cross-branch personal-identity relation MWI's Born-rule recovery would require". `research/everettian-wrong-place-bridge-2026-12-08` L188 says the opposite: "Tappenden's impersonal detachment shows that the Everettian decision rule needs not even the future-self relation. The Map therefore cannot claim the bridge requires identity". This is Priority 1. Every other Tenet 4 passage in the window rests on the indexical objection and grants the branch-relative reply. Models: `voids/observer-selection-void` L41/L89, `voids/beloved-void` L90, `apex/testing-the-map-from-inside` L256, `concepts/meditation-and-consciousness-modes` L187.

**Tenet 2 minimality (P1 NEEDS-HUMAN, todo ~L8398).** Not resolved here. Window pages that commit to one reading are listed in Note 1. Three of them run both readings at once.

**Today's pages.**
- `voids/plurality-void` (two refines today): one residual clause at L103 (W3).
- `concepts/unity-of-consciousness`: the description (W2). The body is at grade: L51, L115, L141, L145, L147 and L149 all read correctly.
- `voids/the-surplus-void`: clean. Every tenet line is conditional, and Occam is applied in both directions (L121).
- `voids/boredom-void`: clean, and a model. L99 confines the point to epiphenomenalism and names the identity theorist as a rival.
- `topics/bacterial-chemotaxis-and-minimal-biogenic-cognition`: clean apart from the Tenet 2 doctrine dependence (Note 1).
- `topics/personal-identity`: only the queued L86 stale quotation and Note 7.
- `topics/split-brain-consciousness`: W13. Today's commit added only links, and the defects are older.
- `concepts/combination-problem`: W12. Today's link sends readers to the plurality-void L51 that was re-graded this morning, which sharpens the L158 mismatch.

### Method

- **Reading.** I read the current body text of all 54 pages in full, from the first body line to the reference list, with line numbers.
  - The reference lists and video-embed blocks were not read (see Not Done).
  - Pages edited today were read first.
  - For every page re-graded since 12-04, I printed the commit diff. I checked the page and its description for sentences that still state the old claim, and checked named sibling pages for the same.
- **todo.md.** I checked every candidate locus against the open section of todo.md (lines 1–9128) by exact substring. Items already queued are listed under "Carried, already queued" and not re-counted.
- **Rules applied.**
  - Every quoted string below has `str.count == 1` in the live file at 16:2xZ unless a second line is named.
  - Before calling a sentence over-reach, I read the page's own concession to its end.
  - Rival, steelman and quoted-opponent voice is not flagged.
  - Honest non-discrimination is never flagged.
  - Word deltas are whitespace splits. Headroom is from `analyze_length` at 16:22Z (gate `>=`; headroom = hard − 1 − count). Voids' hard limit is 3,000.

| Sweep | Scope | Hits | Result |
|---|---|---|---|
| Tenet 5 scope ("binds/governs/constrains only the Map", "only the Map's reasoning", "not its critics") | 54 pages | 0 | Clean |
| Tie-breaker precondition ("equal explanatory power", "explain the data equally well") | 54 pages | 5 lines, 4 files | Family survives the 12-04 re-grade of epistemological-limits L34 (Note 2) |
| "opposite of what illusionism predicts" | 54 pages | 2, one file | W5 |
| MWI rejection resting on Born-rule or decision-theoretic claims | 54 pages | 2 | `personal-identity` L180 is a challenge condition (fine); `transit-void` L194 is W1 |
| Posit stated as result ("does real/genuine work", "would be inexplicable", "causally contributes") | 54 pages | 8 | 2 are in the born-preserving apex's own problem statement (fine); others are W17, queued P3 ~L8115, and Note 6 |
| Bare regress in the Map's voice ("who is deceived", "regress problem", "is there something it's like to have that seeming") | 54 pages | 3 in prose, plus one sentence from the full reads | `evolutionary-case` L127, `testing-the-map` L203, `transit-void` L149 (W11, W5 Related, Note 6); `illusionism` L79 is a rival description |
| Tenet 2 minimality wording ("smallest …", "empirical-constraint kind", "minimal in the tenet's sense") | 54 pages | 7 lines, 6 files | Note 1 |
| Co-optation roster names inside tenet sections | 54 tenet sections | 4 | All carry the author's own stance (Frankish as rival; Metzinger "grounded differently in metaphysics"; McGinn named as an alternative predictor) |

## Errors

None.

## Warnings

Each Warning gives the rung the sentence earns on the ladder in `project/evidential-status-discipline` (compatible / suggestive / discriminating).

### W1. [voids/transit-void.md](/voids/transit-void/) L194 (No Many Worlds; the brief's flagged class). Priority 1
- **Quote**: "can secure that singularity branch-locally, but the Map's stronger reading is that the stream is genuinely one-branch-only, without the cross-branch personal-identity relation MWI's Born-rule recovery would require."
- **Issue**: The sentence rests the Map's one-branch reading on a claim about Everettian probability, that Born-rule recovery needs a cross-branch identity relation. The Map's own research rejects that claim.
  - `research/everettian-wrong-place-bridge-2026-12-08` L188: "Tappenden's impersonal detachment shows that the Everettian decision rule needs not even the future-self relation. The Map therefore cannot claim the bridge requires identity". Its verdict says the Map's objection lands only on whether care over successors "exhausts what the pre-branching subject has at stake".
  - `tenets.md` L145 requires the rejection to rest on the indexical objection.
  - The hub claim this sentence echoes is the subject of an open lead, P3 ~L7267 on `concepts/many-worlds` L73–82, which asks for exactly this check. The 12-08 note now answers it.
- **Rung earned**: n/a (a premise the Map's own research withdraws).
- **Fix**: Priority 1.

### W2. [concepts/unity-of-consciousness.md](/concepts/unity-of-consciousness/) description (Dualism; today's page; sibling of the 12-07 L141 re-grade). Priority 2(a)
- **Quote** (frontmatter): "These dimensions can dissociate, deepening the challenge to physicalism."
- **Issue**: The 12-07 refine `3c710d9d9f` re-graded L141 from "presents its own version of this structural gap, compounding the explanatory challenge" to "meets a version of the same structural gap, so the three restate one challenge rather than compounding it". The description still says dissociation deepens the challenge. The body's dissociation section concludes only that unity "may be several related problems, not one" (L105). The page is linked from about 83 pages, so its description is widely read.
- **Rung earned**: compatible.

### W3. [voids/plurality-void.md](/voids/plurality-void/) L103 (No Many Worlds; today's page; the 12-04 W11 re-graded only in part). Priority 2(b)
- **Quote**: "a non-deflationary "I": the singularity of experience is the first-person datum that "I" rests on."
- **Issue**: The 08:50Z refine `d8fae295d1` changed "What the void supplies is the precondition" to "The void fits the precondition". It kept the clause saying the "I" rests on the experiential datum. Three passages say otherwise:
  - `tenets.md` L121: "The Map endorses such an "I" on independent grounds", and "the indexical question is meaningful" is "itself a posited claim, not a neutral datum".
  - The page's own L57: Posit One "takes subject individuation as primitive … and the Map holds it as a posit rather than a result."
  - The same paragraph: branching "yields multiple singularities". So singular experience is also what each branch-observer has.
- **Rung earned**: compatible.

### W4. Tenet 3 siblings left by the 12-05/12-06 re-grades, three files. Priority 3
- **(a) [concepts/witness-consciousness.md](/concepts/witness-consciousness/) L184.** Quote: "The contrast suggests both modes are real—and that the effortful mode involves genuine causal intervention."
  - The 12-05 refine `525fa5cc65` re-graded L158, L176, L180, L188 and L192 and skipped this subsection, which sits between them.
  - Felt effort is offered as evidence of intervention. `tenets.md` L93 holds Tenet 3 "not as a directly introspectible datum". The page's own L92 says "physicalist self-models predict the same structure".
- **(b) [voids/self-opacity.md](/voids/self-opacity/) L160.** Quote: "Epistemic emotions do causal work motivating inquiry and revision; if consciousness were epiphenomenal, why would error recognition have phenomenal character?"
  - The 12-06 refine `46832e979c` re-graded L158 and L166 and left this.
  - `tenets.md` L101 grants the reply: "a tight phenomenal-state-to-neural-state correlation can underwrite report-accuracy without phenomenal causation".
  - The 12-06 refine of `phenomenology-of-linguistic-failure` removed the same argument shape there ("An epiphenomenal consciousness could not try").
- **(c) [topics/phenomenology-of-linguistic-failure.md](/topics/phenomenology-of-linguistic-failure/) L115 and L111.**
  - L115 quote: "reveals something the [Bidirectional Interaction tenet](/tenets/#bidirectional-interaction) predicts." The 12-06 refine `5a928c6e77` renamed the heading from "The Attempt as Evidence" and re-graded L125 ("gains a reading, not evidence"). It left this opener. L117 says the epiphenomenalist "can grant this phenomenology whole".
  - L111 quote: "then its failure at the boundary of the phenomenal is expected under dualism." It is followed by two flat sentences giving dualism's explanation. The page's own L123 concedes "a computational account of why some content resists encoding is not excluded, so the pattern does not discriminate". L111 dates from 09-17.
  - The apex `tool-that-cannot-say-its-user` L73 copies L111's two flat sentences (W18).
- **Rung earned**: compatible, all three.

### W5. [apex/testing-the-map-from-inside.md](/apex/testing-the-map-from-inside/) L250, L252, L205, L218 (Dualism, Bidirectional Interaction; siblings of the 12-06 L92 re-grade). Priority 4
- **Quotes**:
  - L250 "The tests reveal phenomenological structures that resist reduction."
  - L252 "The felt difference between choosing and observing suggests consciousness's causal contribution varies—the phenomenology tracks genuine variation in its engagement with neural processes."
  - L205 "become *clearer* with training—the opposite of what illusionism predicts."
  - L218 "- Training refines rather than dissolves phenomenological access—the opposite of what illusionism predicts"
- **Issue (L250, L252)**: The 12-06 refine `6f4785db66` re-graded L92 to "physicalist self-models predict the same unobjectifiability, so the reading adds coherence rather than support". The tenet section kept the old grade. The page's own L48 and L62 say the felt contrast "is equally available to an account that locates the difference in two distinct physical states".
- **Issue (L205, L218)**: Three window pages deny that sharpening counts against illusionism.
  - `topics/eastern-philosophy-consciousness` L139: Kammerer's illusionism is not committed "to predicting that closer looking would dissolve the phenomenal ... the gradient constrains cruder versions of illusionism rather than the current one".
  - `concepts/meditation-and-consciousness-modes` L151: "Sharpening is in any case no evidence against illusionism".
  - `concepts/witness-consciousness` L148 says the same.
- **Related, not in the item**: L203 runs the bare regress ("Is there something it's like to have that seeming? If yes, phenomenality persists"), which `concepts/illusionism` L91 says "proves nothing". L134 and L220 are already queued (P3 ~L1979).
- **Rung earned**: compatible.

### W6. Withdrawn delegation fusion still called the Map's preference, two files; with the 12-04 W14 carry. Priority 5
- **Quotes**:
  - `concepts/delegatory-causation` L49: "The Unfinishable Map treats delegatory causation as the preferred causal structure for [interactionist-dualism](/concepts/interactionist-dualism/) because it preserves genuine"
  - `topics/evolutionary-case-for-mental-causation` L145: "The Map's preferred structural response is Saad's [causal delegation](/concepts/delegatory-causation/)"
- **Issue**: `delegation-meets-quantum-selection` L40 says the Map "takes the difference-making route of quantum selection and logs delegatory trumping as a distinct alternative". `delegatory-causation`'s own L174 calls the two "distinct and potentially competing mechanisms". `tenets.md` L91 commits Tenet 3 to "*outcome-selection*", which trumping, being difference-making-free, is not.
- **Carry (12-04 W14, unqueued)**: `evolutionary-case` L171 "creates explanatory puzzles the interactionist position resolves". The page's own L169 says the argument "inherits that mechanism's open debt rather than discharging it".
- **Rung earned**: n/a (misstatement of the Map's adopted route); L171 is compatible.

### W7. [topics/argument-from-reason.md](/topics/argument-from-reason/) L149 and L109, with [apex/phenomenology-mechanism-bridge.md](/apex/phenomenology-mechanism-bridge/) L140/L144 (Dualism, Bidirectional, Occam; siblings of the 12-07 re-grade)
- **Quotes**:
  - L149 "Physicalism appears simpler—one ontological category instead of two—but the simplicity is self-stultifying."
  - L109 "The argument from reason shows this capacity has causal efficacy"
  - Bridge L140 "three anchor points do not depend on the framework"
  - Bridge L144 "requiring no phenomenological premises and no quantum physics"
- **Issue**: The 12-07 refine `9acab4a262` re-graded L145, L155 and L163 and left L147 and L149. L155 now says the premise "carries the Map's [account of normativity](/topics/consciousness-and-the-normativity-of-reason/)", and L143 says the argument's force "rests on the phenomenal-intentionality thesis". L103 says "This 'seeing as' requires phenomenal consciousness". So the apex's claim that the argument needs no phenomenological premises, and does not depend on the framework, contradicts its own source. The bridge apex's 12-05 refine `38b4e992f7` removed "independently grounded" from its description, thesis and lede (flagged by three outer reviews) and kept L140.
- **Constraint**: argument-from-reason has 1 word of headroom (3,998/4,000), so any fix there must be length-negative. The bridge apex has 53.
- **Rung earned**: compatible.

### W8. [topics/self-reference-and-the-limits-of-physical-description.md](/topics/self-reference-and-the-limits-of-physical-description/) L136 and L118 (Minimal Quantum Interaction, Bidirectional; siblings of the 12-05 W3 fix)
- **Quotes**:
  - L136 "quantum theory's formalism is incomplete at the measurement interface, which is where consciousness enters. Self-referential limits explain *why* the formalism is incomplete there"
  - L118 "and the structural parallel between measurement and first-person experience all support dualism without depending on Gödel"
- **Issue**: The 12-05 fix at L138, two lines below L136, now says "once objective collapse secures definiteness the measurement problem is no evidence for conscious selection". L136 still places consciousness at the measurement interface as fact. It also says self-reference "explain[s] why", which the page's own L74/L76 hold to "a possible origin" and "the Map's step". L118's "structural parallel" is the one `quantum-measurement-and-consciousness` L172 grades as unable to "support it without circularity".
- **Coordination**: open P3 ~L8262 owns L92/L48. Headroom 442.
- **Rung earned**: compatible.

### W9. [concepts/parsimony-epistemology.md](/concepts/parsimony-epistemology/) lede L46, description and L106 (Occam; siblings of the 12-05 model-selection fold)
- **Quotes**:
  - L46 "Multiple independent analyses converge on the conclusion that it has no such warrant there: all three preconditions for its application fail simultaneously"
  - L106 "none of the standard justifications extends to metaphysical theory choice"
  - Also L110 "Premises, inference rule, and conclusion are all unsupported"
- **Issue**: The fold `dc0edec825` added Sober 2015's AIC case for the identity theory (L86, "qualifying the domain claim above"), and L88 says Tenet 5 "cannot settle this live dispute". The lede and L106 keep the pre-fold grade.
- **Coordination**: `arguments/epistemological-limits-of-occams-razor` has the same residue, queued (P3 ~L8574). L70 here is owned by P3 ~L8447. The natural route is an addendum to ~L8447 or a sibling of ~L8574. Headroom 403.
- **Rung earned**: n/a (a calibration overstatement of the tenet's own ground).

### W10. [topics/william-james-consciousness.md](/topics/william-james-consciousness/) L139 (Dualism; cross-page sibling of the 12-07 pragmatism re-grade)
- **Quote**: "leads to dualism because materialism eliminates the conscious standpoint on which pragmatic assessment depends"
- **Issue**: Its target page, re-graded 12-07 (`ed09f57721`), now says pragmatism "points toward dualism if phenomenal experience is irreducible" (description). It also says the route is "a reading the evidence permits, not one it compels" (L109) and that materialism "reduces the evaluative standpoint ... to bare process" (L89).
- **Constraint**: headroom 25.
- **Rung earned**: compatible.

### W11. [topics/evolutionary-case-for-mental-causation.md](/topics/evolutionary-case-for-mental-causation/) L73 and L127–L129 (Bidirectional; cross-page siblings)
- **Quotes**:
  - L73 "The interactionist has a straightforward answer"
  - L127 "This response faces a regress problem."
  - L129 "The illusionist inherits all the explanatory burdens of the epiphenomenalist"
- **Issue (L73)**: L73 gives the causal answer without qualification. The page's own L99 says the Map cannot hold Born preservation and "an evolutionary case running through the selector together". `co-optimization-reply-to-the-correlation-problem` L99 makes the interactionist explanation conditional on Mørch's phenomenal-powers reading.
- **Issue (L127–L129)**: L127 runs the bare regress that `illusionism` L91 says "proves nothing". L129 ignores the illusionist's reply that `illusionism` L141 grants: "the representational and functional work *is* the causal contribution".
- **Constraint**: headroom 432, shared with W6.
- **Rung earned**: compatible.

### W12. [concepts/combination-problem.md](/concepts/combination-problem/) L188/L190/L196, L158, L170 (Dualism, Occam; L188 is human-authored)
- **Quotes**:
  - L188 "The combination problem strengthens the case for the Map's framework:"
  - L190 "interactionist dualism may offer a cleaner ontology"
  - L196 "The combination problem is not an argument *for* the Map's framework"
- **Issue (L188/L190/L196)**: The tenet section contradicts itself: L188 against L196. L190 uses parsimony ("cleaner ontology") in the Map's favour, which `tenets.md` L145 bars ("parsimony cannot decide for or against a framework"). L188 blames to `4847977fa14` (Andy Southgate, 2026-01-20), so any edit to it needs operator sign-off.
- **Issue (L158)**: "Coleman's dilemma shows that summing bearers into a further bearer is incoherent". This is the Map's voice. Today's `plurality-void` L51 calls Coleman's exclusivity premise one "manyism (below) denies", and this page's own L61 says manyism "takes the second horn and embraces it".
- **Issue (L170)**: "so the result raises the prior on a quantum interface without supporting it". This is inconsistent with its own "a classical reading fits equally well". Today's `unity-of-consciousness` L129 says the effect "need not involve quantum states".
- **Coordination**: open P3 ~L8958 owns L129. Headroom 306.
- **Rung earned**: compatible.

### W13. [topics/split-brain-consciousness.md](/topics/split-brain-consciousness/) L178, L180, L138 (Dualism, Minimal Quantum Interaction)
- **Quotes**:
  - L178 "What splits is the body's capacity to express that unity, not the unity itself."
  - L180 "The mind does not fragment; the mechanism for mind-brain coupling does."
  - L138 "which patients' sense of being one person tells for without settling"
- **Issue (L178, L180)**: Both state the interface reading as fact. The description, L68 and L150 say the evidence "permits but does not force" it and that "whether experience divides stays open".
- **Issue (L138)**: It counts patients' sense of being one person for one subject. Today's `unity-of-consciousness` L91 notes those reports "come from the speaking hemisphere", and this page's own L78 grades Pinto's data as unity of agency, not experience.
- **Coordination**: open P3s own L150 (~L5414) and L110 (~L9112). Headroom 11, so any fix must be length-neutral.
- **Rung earned**: compatible.

### W14. [topics/eastern-philosophy-consciousness.md](/topics/eastern-philosophy-consciousness/) L127 and L191 (Bidirectional, Dualism)
- **Quotes**:
  - L127 "Dream yoga exemplifies [Bidirectional Interaction](/tenets/#bidirectional-interaction)—dreamers volitionally control dream contents—and supports filter theory"
  - L191 "Dream yoga's demonstration that consciousness persists without sensory constraint supports filter theory."
- **Issue**: The page's own L121 and L180 stopped resting filter theory on contemplative states. `concepts/interactionist-dualism` L137 says lucid-dream control is what "selection and ordinary neural causation predict alike". L193, in the same section, already says the Map notes the resemblance "without drawing support from it".
- **Constraint**: the page is over its hard limit (4,757/4,000), so any fix must be length-negative.
- **Rung earned**: compatible.

### W15. [concepts/reductionism.md](/concepts/reductionism/) L47 and L186 (Dualism; older text, window page)
- **Quotes**:
  - L47 "is itself evidence for ontological anti-reductionism about the mind"
  - L186 "is the evidential basis for the commitment"
- **Issue**: `tenets.md` L55 calls the Dualism tenet's rationale "a commitment the Map owns, not a result it reports", and says the gap judgement "is contested". The Type-B and phenomenal-concepts accounts the page itself names (L111) predict an apparent asymmetry too.
- **Coordination**: L109 is queued (P3 ~L6691). Headroom 76.
- **Rung earned**: suggestive at most.

### W16. [topics/parsimony-case-for-interactionist-dualism.md](/topics/parsimony-case-for-interactionist-dualism/) L109 and L111 (Bidirectional; older text, window page)
- **Quote**: "This conflicts with [first-person evidence](/topics/phenomenal-authority-and-first-person-evidence/) of mental efficacy"
- **Issue**: The page treats "the sense that thirst contributes to reaching for water" as evidence against supervenience epiphenomenalism, and L111 counts it as "a first-personal one against supervenience variants". `tenets.md` L93 holds Tenet 3 "not as a directly introspectible datum". The rival the page names predicts the sense.
- **Coordination**: headroom 25; L55 is queued (P3 ~L8456).
- **Rung earned**: compatible.

### W17. [concepts/meditation-and-consciousness-modes.md](/concepts/meditation-and-consciousness-modes/) L46, L181, L191 (Bidirectional, Occam; older text, window page)
- **Quotes**:
  - L46 "Effort does real work here rather than serving as a figure of speech."
  - L181 "This makes Bidirectional Interaction a claim about possibility, not necessity."
  - L191 "But simplicity must yield to phenomenology: we experience both effortful selection and effortless observation."
- **Issue**: L46 states Tenet 3's posit as a result (`tenets.md` L95). L181 recasts the tenet as possibility. `tenets.md` L89/L91 assert actual influence ("information about consciousness must flow into the physical domain"), and L95 distinguishes "available" from "actual". L191 lets the phenomenology settle what the page's own L139 and L151 say "the phenomenology cannot confirm".
- **Constraint**: headroom 0 (3,500/3,500 at the gate), so any fix must be length-negative.
- **Rung earned**: compatible.

### W18. [topics/consciousness-and-language-interface.md](/topics/consciousness-and-language-interface/) description, L46, L224, with [apex/tool-that-cannot-say-its-user.md](/apex/tool-that-cannot-say-its-user/) L73/L121 (Dualism)
- **Quotes**:
  - L224 "The separability of consciousness and language is not incidental to dualism—it is a prediction."
  - Apex L121 "Separability is a dualist prediction the clinical evidence supports"
- **Issue**: Non-constitutive physicalism, the mainstream view, predicts the same adult dissociations: aphasia, infants, animals. The pages name only the minority constitutive view as the rival. The apex's own L111 concedes "Each face, taken singly, can be absorbed by a determined physicalism".
- **Coordination**: open P3 ~L8896 owns L244 and L250 on the interface page. Fold the description, L46 and L224 into it as an addendum. Headroom there is 3, so the change must be net ≤ 0. The apex has the headroom for its own swap.
- **Rung earned**: compatible.

### W19. [concepts/interactionist-dualism.md](/concepts/interactionist-dualism/) L205 and L215 (Dualism, Bidirectional; older text on the 12-04 W1 page)
- **Quotes**:
  - L205 "only interactionism explains why those correlations involve *something it's like*"
  - L215 "Interactionism's puzzles are empirical and may yield to investigation; physicalist puzzles are conceptual and show no sign of resolution."
- **Issue**: Epiphenomenalist and property dualism also posit phenomenal character, so "only interactionism" claims a discriminator it does not have. L215 contradicts the page's own L143 ("the position's distinctive empirical content is genuinely difficult to reach"). It also contradicts `combination-problem` L196, which says whether "empirical and unspecified" beats "conceptual and unresolved" is "a question the Map acknowledges rather than presumes to have answered".
- **Constraint**: headroom 3 (3,496/3,500), so any fix must be net ≤ +2.
- **Rung earned**: compatible.

## Notes

1. **Tenet 2 minimality: which window pages commit to which reading** (for the P1 NEEDS-HUMAN, todo ~L8398; not resolved here).
   - **L69 empirical-constraint reading**: `apex/phenomenology-mechanism-bridge` L172 and `apex/born-preserving-causal-efficacy` L189 ("Its minimality is the empirical-constraint kind"); `topics/parapsychology-firewall` L83 (carried); `concepts/reinforcement-learning-reward-signals-and-machine-valence` L79 ("an empirical corridor ... not a likelihood ranking").
   - **L67 "smallest" reading**: `topics/delegation-meets-quantum-selection` L108 ("the smallest intervention the framework can specify"); `topics/parapsychology-firewall` L89 (carried).
   - **Mixed**:
     - `topics/predictive-processing-and-dualism` L143: "minimal in the tenet's sense — no energy injected, Born statistics intact — because a small bias at the precision-weighting level cascades".
     - `topics/bacterial-chemotaxis-and-minimal-biogenic-cognition` L91 states the L69 reading and then derives an allocation rule, "decline to multiply interfaces beyond the machinery that could host them". That rule has the form of a parsimony principle, which the same sentence disowns.
     - `apex/born-preserving-causal-efficacy` L123 records the L67 gloss as Route 2's fallback, which is appropriate there.
2. **Tie-breaker precondition family.** The 12-04 23:48Z refine dropped the equal-power framing at `epistemological-limits` L34. These siblings keep it: `concepts/illusionism` L159 ("parsimony arbitrates between theories of equal explanatory power"), `topics/predictive-processing-and-dualism` L149 ("only when competing accounts explain the data equally well") and `concepts/parsimony-epistemology` L96. `epistemological-limits` L96 is queued (~L8574). These are consistent with Tenet 5. They omit that model selection trades fit against complexity when fits differ.
3. **Occam illustrations with no sign that anyone chose the view for its simplicity.** `voids/stereopsis-void` L88 (a clinical critical-period rule), `voids/vitality-form-void` L99, `voids/palette-extension-void` L101 (whose own L77 calls Barbur's dissent "definitional, not evidential"), `topics/inner-speech-and-anendophasia` L105 (a folk picture), and `voids/observer-selection-void` L93 (stretches the tenet to "indifference-shaped principles"). Model: `voids/wakefulness-void` L77, "No source read says the picture was held for its simplicity."
4. `apex/born-preserving-causal-efficacy` L193 says Tenet 5 "is why the Map declines the cheaper exit of ... embracing branching". `tenets.md` L145 puts the rejection on the indexical objection, which the same sentence also gives ("dissolution does not answer why *this* outcome"). Tenet 5 only disarms the parsimony case for branching.
5. `concepts/reinforcement-learning-reward-signals-and-machine-valence` L77: "the Map posits that neural tissue can host such a juncture while present-day computing hardware does not". The page labels this posited. It is the same family as the 12-04 W7 ([P-AC1](/positions/ai-consciousness-scope/#p-ac1)). `topics/ai-consciousness` L133 says the eligibility law is missing "for brains and silicon alike". Add this locus to the [P-AC1](/positions/ai-consciousness-scope/#p-ac1) positions-evolve P3 (~L8564).
6. `voids/transit-void`:
   - L149 "if the retrospective construction is only neural, who is deceived?" is the bare regress the page's own L169 discounts.
   - L190 "certain insights might decohere faster because of their content" is quantum speculation with no source, framed as coherence.
   - L196 credits Schurger with showing the epiphenomenalist reading's simplicity "illusory", though Schurger's model is itself physicalist.
7. `topics/personal-identity`:
   - L190: "because your consciousness influences physical processes ... your conscious history has causal efficacy" (posit stated as result).
   - L160 answers decoherence with Stapp's Zeno and omits the post-decoherence route `tenets.md` L77 makes primary. Older text, on a page with a NEEDS-HUMAN length block.
8. `topics/split-brain-consciousness` L162 calls Nagel's indeterminacy "a specific problem for illusionism". The page's own L96 reads it as the question being malformed, which is the deflationist's answer.
9. `topics/terminal-lucidity-and-filter-transmission-theory`:
   - L110 "Production models predict the opposite." This no longer fits the 12-05 fold at L114 ("A production model predicts all three only through retrieval failure over spared traces").
   - L100 says caregiver over-interpretation is "contradicted" by professional reports, against L127's own selection and recall bias.
10. `concepts/interactionist-dualism` (older text):
    - L91 "cross-cultural convergence on mental causation is itself evidentially significant", against `tenets.md` L143: "cognitive naturalness doesn't determine metaphysical truth".
    - L195 "eliminativism about *that* is incoherent", against `tenets.md` L55, which treats the illusionism dispute as running to bedrock.
    - L159 and L165 state posits as results.
11. `concepts/unity-of-consciousness` L141 gives Dualism "defeasible support" from a mismatch whose premise 2 the linked `topics/quantum-holism-and-phenomenal-unity` L88 grades "a commitment of the Map's dualism, not a finding". That off-window page's L176 still says the mismatch "supports dualism" and that "conscious selection determines" outcomes. This is a lead for the next check.
12. `topics/william-james-consciousness` L121 speaks of "the Map's openness to proto-experiential properties at the quantum level". `concepts/combination-problem` L137 says "matter does not have micro-experiences".
13. `topics/eastern-philosophy-consciousness` L111 ("tells against eliminative materialism") and L177 ("cross-tradition convergence supports reliability") outrun the same page's L109 ("Nor are the traditions independent witnesses") and L189 ("illusionism grants the systematic training").
14. `voids/self-opacity` L162: "if consciousness's influence affects quantum probabilities". On the corridor reading ([P-Q2](/positions/quantum-interface/#p-q2)) the probabilities are untouched and outcomes are selected.
15. `topics/pragmatisms-path-to-dualism`:
    - L95 "eliminates the evaluative standpoint" survived the 12-07 re-grade. It is scoped to theories that eliminate demand-character, so it is acceptable.
    - L169's last sentence ("Apparent simplicity that destroys its own justification is not simple at all") drops the conditional that the sentence before it carries.
16. `topics/parsimony-case-for-interactionist-dualism` L128 and `concepts/parsimony-epistemology` L132 attribute rivals' preference to "naturalistic bias or institutional momentum". This psychologises the rival instead of answering it.
17. `topics/predictive-processing-and-dualism`:
    - L125: the reconstruction paradox "implies a functionally distinct recipient".
    - L141: "dualism explains why doing it feels like something".
    - Both are stronger than the page's own L89 framework-boundary verdict.
18. `topics/consciousness-in-simple-organisms` L257 says under many-worlds "this worm" fragments, so "is this worm conscious?" loses determinacy. Whether the worm is conscious is not obviously branch-relative. L259's haecceity point is the actual argument.

### Carried, already queued (not re-counted)
- `topics/personal-identity` L86 stale tenets quotation ("unanswerable indexical questions"; dropped from `tenets.md` 2026-05-11): P3 ~L9023.
- `topics/consciousness-in-simple-organisms` L255 (parsimony used for Tenet 3) and L261 (New York Declaration as Tenet 5): P3 ~L8115 and ~L8684.
- `concepts/combination-problem` L129: P3 ~L8958.
- `topics/split-brain-consciousness` L150 and L110: P3 ~L5414 and ~L9112.
- `concepts/reductionism` L109: P3 ~L6691.
- `concepts/parsimony-epistemology` L70: P3 ~L8447. `topics/parsimony-case-for-interactionist-dualism` L55: P3 ~L8456.
- `arguments/epistemological-limits-of-occams-razor` L30/L40/L58/L92/L96: P3 ~L8574.
- `topics/consciousness-and-language-interface` L244 and L250: P3 ~L8896.
- `apex/testing-the-map-from-inside` L134 and L220: P3 ~L1979.
- `topics/self-reference-and-the-limits-of-physical-description` L92 and L48: P3 ~L8262.
- `concepts/many-worlds` L73–82, the "requires a cross-branch personal-identity relation" lead: P3 ~L7267. The 12-08 wrong-place-bridge note now answers the lead (see W1).
- 12-04 items: W4 (P3 ~L8544), W5 (P3 ~L8554), W6 (addendum at ~L8531), W7 (~L8542 and the [P-AC1](/positions/ai-consciousness-scope/#p-ac1) P3 ~L8564), Tenet 2 P1 (~L8398).
- **12-04 Warnings still live, unqueued, and outside this window (not re-read)**: W8 `filter-theory` L178, W10 `temporal-consciousness-structure-and-agency` L255, W12 `consciousness-and-the-normativity-of-reason` L139, W13 `access-consciousness` L115, W15 `objections-to-interactionism` L188. Each string still has count 1.

## Files Passing All Checks

No Warning on 31 of the 54 pages († marks a page with a Note; ‡ a page carrying only queued items).

- **Apex:** born-preserving-causal-efficacy †.
- **Arguments:** epistemological-limits-of-occams-razor ‡.
- **Concepts:** illusionism †, reinforcement-learning-reward-signals-and-machine-valence †.
- **Topics:** anton-syndrome-and-the-sincere-report-of-seeing, bacterial-chemotaxis-and-minimal-biogenic-cognition †, consciousness-in-simple-organisms ‡ †, co-optimization-reply-to-the-correlation-problem, covert-consciousness-and-cognitive-motor-dissociation, delegation-meets-quantum-selection †, inner-speech-and-anendophasia †, parapsychology-firewall †, personal-identity ‡ †, pragmatisms-path-to-dualism †, predictive-processing-and-dualism †, terminal-lucidity-and-filter-transmission-theory †.
- **Voids:** beloved-void, boredom-void, categorical-perception-void, causal-impression-void, chroma-void, molyneux-void, observer-selection-void †, palette-extension-void †, sour-grapes-void, stereopsis-void †, the-surplus-void, vitality-form-void †, wakefulness-void, weeping-void, witnessing-void.

Models of the grade worth copying:
- `topics/co-optimization-reply-to-the-correlation-problem` L91: "The cases rule out neither co-optimizer, and that failure is no positive evidence for interactionism."
- `voids/boredom-void` L99: "an identity theorist also treats the feeling as efficacious, as the computation itself, so boredom does not discriminate interactionism from physicalism".
- `voids/observer-selection-void` L89: "A sentence moving from "I find myself in one outcome" to "this is evidence for one world" would need the updating rule no one has, and the Map forgoes that inference."
- `voids/witnessing-void` L110: "Within the Map's tenets the dualist reading remains the favoured one, though not the forced one."
- `topics/covert-consciousness-and-cognitive-motor-dissociation` L113: "That differs from a claim that parsimony fails against production, which the data do not show."

## Not Done

- **Reference lists and video blocks were not read.** The read stopped at each page's References heading. Citation metadata was not checked.
- **Sweeps match vocabulary.** A misstatement worded outside the listed variants would be found only by the full read, which was done once, by one reader.
- **Unverified at source.** I did not check the claim that the 12-08 wrong-place-bridge note's Tappenden reading is accurate. W1 relies on the note as the Map's current research verdict, not on Tappenden directly.
- **Off-window pages** were not re-read: `quantum-holism-and-phenomenal-unity` (Note 11), and the five unqueued 12-04 Warnings.
- **No changes made.** No article, position, todo entry or research note was edited. No tasks were minted. No commit.

## Priority List

Rules for all five items:
- Re-grep each OLD (`str.count == 1` at 16:2xZ) and print its whole paragraph before editing.
- Never concede epiphenomenalism. Tenet 5 binds parsimony appeals on either side (`tenets.md` L145).
- No "This is not X. It is Y."; no "load-bearing". Do a pronoun and next-sentence check after each replacement.
- Word deltas are by whitespace split. Headroom is from `analyze_length` at 16:22Z (gate `>=`; headroom = hard − 1 − count). Voids' hard limit is 3,000.

### 1. [voids/transit-void.md](/voids/transit-void/) L194 (W1). Net −3; the page is over its hard limit (3,491/3,000), so it must be net ≤ 0
- **OLD**: `can secure that singularity branch-locally, but the Map's stronger reading is that the stream is genuinely one-branch-only, without the cross-branch personal-identity relation MWI's Born-rule recovery would require.`
- **NEW**: `can secure that singularity branch-locally; the Map's stronger reading, that the stream is genuinely one-branch-only, rests on its indexical objection, not on Everettian probability.` (−3)
- **Problem**: The sentence rests Tenet 4 on a probability premise that `research/everettian-wrong-place-bridge-2026-12-08` L188 withdraws: "The Map therefore cannot claim the bridge requires identity". `tenets.md` L145 requires the indexical ground.
- **Checks**: The sentence ends the paragraph, and "its" refers to the Map. The paragraph's opening `[[tenets#^no-many-worlds|No Many Worlds]]` link already carries the tenet.
- **Coordination**: add a line to P3 ~L7267 (`concepts/many-worlds` L73–82) saying the 12-08 note answers its lead.

### 2. Two of today's pages: `concepts/unity-of-consciousness` description (W2) and `voids/plurality-void` L103 (W3)
- **(a) unity description** (frontmatter; 0 body words; about 196 → 204 characters).
  - **OLD**: `These dimensions can dissociate, deepening the challenge to physicalism.`
  - **NEW**: `These dimensions can dissociate, and each restates one challenge to physicalism.`
  - **Problem**: The 12-07 refine re-graded L141 to "the three restate one challenge rather than compounding it". The description was not updated.
  - **Coordination**: the open P3 fold of the multiple-personality research into §Dissociative Disorders (~L9096, +199 body words) does not touch the description.
- **(b) plurality-void L103.** Net +2; headroom 112.
  - **OLD**: `a non-deflationary "I": the singularity of experience is the first-person datum that "I" rests on.`
  - **NEW**: `a non-deflationary "I", without supplying it: the Map holds such an "I" on [[background-commitments|Posit One]]'s independent grounds.` (+2)
  - **Problem**: The 08:50Z refine changed "supplies" to "fits" and kept the clause that the "I" rests on the experiential datum. `tenets.md` L121 says "The Map endorses such an "I" on independent grounds". The page's own L57 holds Posit One "as a posit rather than a result".
  - **Checks**: `[[background-commitments|Posit One]]` is already used at L57 and L105. The next sentence ("The register records the upshot …") stands.
  - **Coordination**: the open Prince fold at L83 (~L9104, net ≤ +20) is in another paragraph.

### 3. Tenet 3 siblings left by the 12-05/12-06 re-grades (W4). Three files
- **(a) [concepts/witness-consciousness.md](/concepts/witness-consciousness/) L184.** Net +4; headroom 6.
  - **OLD**: `The contrast suggests both modes are real—and that the effortful mode involves genuine causal intervention.`
  - **NEW**: `The contrast fits two real modes, though felt effort cannot [[agency-void#The Verification Circularity|certify]] that the effortful one intervenes causally.` (+4)
  - **Checks**: The sentence ends the paragraph. The piped link costs no words, and the anchor is already used at `phenomenology-of-linguistic-failure` L117.
- **(b) [voids/self-opacity.md](/voids/self-opacity/) L160.** Net 0; over its hard limit (3,052/3,000).
  - **OLD**: `Epistemic emotions do causal work motivating inquiry and revision; if consciousness were epiphenomenal, why would error recognition have phenomenal character?`
  - **NEW**: `Error recognition has phenomenal character, which an [[tenets#^tenet-3-epiphenomenalism|epiphenomenalist parallel]] also predicts; that the character does causal work is a posit.` (0)
  - **Checks**: The sentence ends the paragraph, and the preceding Libet sentence stands. The `^tenet-3-epiphenomenalism` anchor is already used at `boredom-void` L99.
- **(c) [topics/phenomenology-of-linguistic-failure.md](/topics/phenomenology-of-linguistic-failure/) L115 and L111.** Net +13; headroom 1,492.
  - **L115 OLD**: `reveals something the [[tenets#^bidirectional-interaction|Bidirectional Interaction tenet]] predicts.`
  - **L115 NEW**: `has a character the [[tenets#^bidirectional-interaction|Bidirectional Interaction tenet]] can read as agency.` (+4)
  - **L111 OLD**: `then its failure at the boundary of the phenomenal is expected under dualism. Language handles the physical-functional domain because it belongs to that domain. It falters at phenomenal content because that content belongs to a different domain, one that language can gesture toward but not enter.`
  - **L111 NEW**: `then its failure at the boundary of the phenomenal fits dualism. On the Map's reading, language handles the physical-functional domain because it belongs to that domain, and falters at phenomenal content because that content belongs to a different one; as the Dualism paragraph below concedes, a computational account of the same asymmetry is not excluded.` (+9)
  - **Checks**: L115's next sentence ("Searching for words … on the Map's reading, these are acts of conscious agency") stands. "The Dualism paragraph below" is L123.
- **Problem (all three)**: Each page was re-graded since 12-04 to `tenets.md` L93/L101 (Tenet 3 is not an introspectible datum, and the epiphenomenalist's parallel secures report accuracy). In each, one Bidirectional sentence kept the old grade.

### 4. [apex/testing-the-map-from-inside.md](/apex/testing-the-map-from-inside/) L250, L252, L205, L218 (W5). Net +21; headroom 550 (4,449/5,000)
- **L250 OLD**: `The tests reveal phenomenological structures that resist reduction.`
- **L250 NEW**: `The tests characterise structures the Map reads as irreducible, though physicalist self-models predict the same felt contrasts.` (+9)
- **L252 OLD**: `The felt difference between choosing and observing suggests consciousness's causal contribution varies—the phenomenology tracks genuine variation in its engagement with neural processes.`
- **L252 NEW**: `On the tenet's reading, the felt difference between choosing and observing marks variation in consciousness's causal contribution; the breath test fixes the contrast, not its cause.` (+4)
- **L205 OLD**: `become *clearer* with training—the opposite of what illusionism predicts.`
- **L205 NEW**: `become *clearer* with training. That tells against cruder illusionisms; current versions allow sharpening too, so the sharpening is no evidence against them.` (+13)
- **L218 OLD**: `- Training refines rather than dissolves phenomenological access—the opposite of what illusionism predicts`
- **L218 NEW**: `- Training refines rather than dissolves phenomenological access` (−5)
- **Problem**: The 12-06 refine re-graded L92 ("physicalist self-models predict the same unobjectifiability, so the reading adds coherence rather than support"). It left the tenet section and the illusionism lines. `eastern-philosophy-consciousness` L139, `meditation-and-consciousness-modes` L151 and `witness-consciousness` L148 each deny that sharpening counts against illusionism.
- **Checks**: L250's next sentence ("The witnessing subject cannot become an object …") stands. L205 sits under the heading "Three lines of evidence from the tests above push back" (L199). Check that the section's lead still reads correctly with one of its three lines softened.
- **Coordination**: L134 and L220 are owned by P3 ~L1979; do not touch them. L203 (bare regress) is optional here if room is left, at net ≤ 0.

### 5. Withdrawn delegation fusion still called the Map's preference (W6), with the 12-04 W14 carry. Two files
- **(a) [concepts/delegatory-causation.md](/concepts/delegatory-causation/) L49.** Net +4; headroom 12.
  - **OLD**: `The Unfinishable Map treats delegatory causation as the preferred causal structure for [[interactionist-dualism]] because it preserves genuine`
  - **NEW**: `The Unfinishable Map logs delegatory causation as a distinct alternative to its adopted [[delegation-meets-quantum-selection|quantum-selection route]] for [[interactionist-dualism]]: it would preserve genuine` (+4)
  - **Checks**: The rest of L49 ("… [mental causation](/concepts/mental-causation-and-downward-causation/) without the theoretical cost …") stands. L51 ("Three concepts compose the mechanism") stands.
  - **Optional, if room remains**: L172's "Reports about consciousness are genuinely caused by conscious experiences" is the same posit stated as a result.
- **(b) [topics/evolutionary-case-for-mental-causation.md](/topics/evolutionary-case-for-mental-causation/) L145 and L171.** Net +18; headroom 432.
  - **L145 OLD**: `The Map's preferred structural response is Saad's [[delegatory-causation|causal delegation]]: experiences preempt the default causal profile of their underlying physical states instead of overdetermining their effects.`
  - **L145 NEW**: `The Map's own response denies closure at quantum indeterminacies; Saad's [[delegatory-causation|causal delegation]], which it logs as a distinct alternative, has experiences preempt the default causal profile of their physical states instead of overdetermining their effects.` (+10)
  - **L171 OLD**: `creates explanatory puzzles the interactionist position resolves.`
  - **L171 NEW**: `creates explanatory puzzles the interactionist position answers only by taking on the mechanism debt above.` (+8)
  - **Checks**: "above" in the L171 NEW refers to L169 ("inherits that mechanism's open debt rather than discharging it"). L147 stands after L145.
- **Problem**: `delegation-meets-quantum-selection` L40 records the withdrawal. `tenets.md` L91 commits Tenet 3 to outcome-selection, which trumping is not. L171 is the 12-04 W14, never queued.

**Left off the list:**
- W7 (argument-from-reason L149/L109; bridge apex L140/L144). argument-from-reason has 1 word of headroom, so its fix must be length-negative. Suggested bridge NEW for L144: "requiring no quantum physics, though its force rests on the phenomenal-intentionality thesis" (+3, against 53 headroom).
- W8 (self-reference L136/L118): a clean single-file item, headroom 442.
- W9 (parsimony-epistemology lede/L106): an addendum to P3 ~L8447 or a sibling of ~L8574.
- W10 (william-james L139): one clause, headroom 25.
- W18: an addendum to P3 ~L8896, net ≤ 0.
- W12: needs operator sign-off on the human-authored L188.
- W13, W14, W17, W19 are length-constrained: headroom 11, −758, 0 and 3.
- W11, W15 and W16 are older text.