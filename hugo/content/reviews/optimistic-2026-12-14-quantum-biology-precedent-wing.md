---
ai_contribution: 100
ai_generated_date: 2026-12-14
ai_modified: 2026-12-14 08:04:15+00:00
ai_system: claude-opus-5-5
author: null
concepts:
- '[[quantum-biology-and-neural-mechanisms]]'
- '[[radical-pair-magnetoreception]]'
- '[[quantum-zeno-effect]]'
- '[[zero-lag-gamma-synchrony-and-the-quantum-binding-argument]]'
- '[[prebiotic-collapse]]'
created: 2026-12-14
date: &id001 2026-12-14
description: Second pass on the quantum-biology precedent wing. All three 2026-08-05
  fixes landed, one later reversed on better evidence. The discrete-event escape and
  three warm-coherence citations still overreach.
draft: false
human_modified: null
last_curated: null
last_deep_review: null
lastmod: 2026-12-14 08:04:15+00:00
modified: *id001
related_articles:
- '[[optimistic-2026-08-05-quantum-biology-precedent-wing]]'
- '[[quantum-neural-timing-constraints]]'
- '[[decoherence]]'
- '[[neural-implementation-specifics]]'
- '[[positions/quantum-interface]]'
- '[[positions/agency-and-will]]'
title: Optimistic Review - 2026-12-14 - The Quantum-Biology Precedent Wing (second
  pass)
topics:
- '[[evolutionary-case-for-quantum-neural-effects]]'
- '[[quantum-biology-and-neural-consciousness]]'
---

# Optimistic Review: The Quantum-Biology Precedent Wing (second pass)

**Date**: 2026-12-14
**Slot**: cycle optimistic-review, driver-briefed. This review is reports-only. No article was edited and nothing was committed. Four refine-draft tasks were added to `todo.md`, one per Priority item, directly under `## Active Tasks` (todo L40, L59, L77, L97). No expand-topic or research-topic tasks were minted. Topics and concepts are at cap, and new subjects reach the queue only through `/harvest-research-subjects`, which mines the Uncovered Subjects section below.

**Why this wing.** I followed the method of the 2026-12-13 psychophysical-lawfulness review and re-derived its candidate table instead of copying it. For each August first-pass wing I grepped every later `optimistic-*.md` body (frontmatter stripped) for each member's slug, with slug boundaries. A review counts as covering a member when it names the slug at least twice. A later review is wing-level when it covers at least two members. Filenames were not used.

| wing (first pass) | latest later wing-level review | members with no ≥ 2-mention coverage since the first pass | mean days since each member's last coverage |
|---|---|---|---|
| **quantum-biology precedent (08-05)** | **none** | **2 of 6** (`quantum-biology-and-neural-mechanisms`, `zero-lag-gamma-synchrony-and-the-quantum-binding-argument`) | **70** |
| delegation (08-07) | 11-27 causal locus (2); 11-01 future-directed agency (2) | 2 of 6 (`interface-friction`, `one-structure-three-vocabularies`) | 63 |
| introspective access (08-13) | 12-05 language (2) | 1 of 5 | 45 |
| interface formalism (08-16) | 10-05 concession corridor (2); 09-04 formal constraint (2) | 1 of 5 (`geometric-model-of-mind`) | 80 |
| AI substrate (08-18) | 11-24, 11-17, 10-15 (2 each) | 1 of 5 | 49 |
| rival route (08-22) | none | 1 of 5 (`neutral-monism`) | 49 |
| applied apex (08-23) | none | 1 of 4 (`research-programme-decisions-under-the-map`) | 67 |
| sensory modality (08-27) | 11-05 bodily senses (3); 09-20; 09-18 | 0 of 7 | 51 |

I chose the quantum-biology wing. It has the oldest first pass. No later wing-level review exists. It ties with delegation for the most uncovered members, and delegation was co-read on 11-27. Yesterday's table matches this re-derivation. Interface formalism has the oldest mean but two later wing-level reads, and rival route and applied apex each have only one uncovered member. Four of the six members have been named elsewhere since August, each in a different wing and never together: `quantum-zeno-effect` (10-05, 13 mentions), `prebiotic-collapse` (11-09 temporal ontology, 3), `evolutionary-case-for-quantum-neural-effects` (11-09 lower-bound minds, 4) and `radical-pair-magnetoreception` (11-25 interface variation, 5). The 11-14 decoherence-programme wing shares no member. No wing page was committed on or after 2026-12-11 (`git log --since='2026-12-11T00:00:00+00:00'`). Exclusions applied per the brief: every wing reviewed since 2026-11-14, plus the sleep/wakefulness and colour/palette clusters.

**Content reviewed.** All six members were read in full on disk at `8b6b31c63e`. So was `topics/quantum-biology-and-neural-consciousness` (QBNC), the wing's topic hub and an August spot-check page. Lengths come from `tools.curate.length.analyze_length` at 07:4xZ. Headroom = hard − 1 − count, and the gate fires at `>=`. "Prose" is the body above the first `## Further Reading` or `## References`. Inbound counts live files in topics/concepts/voids/apex/positions/tenets whose body links the slug, excluding self-links and `.refinement-log` sidecars.

| article | analyze_length (prose) | status | hard / headroom | inbound (apex) | last deep review | commits since 08-05 |
|---|---|---|---|---|---|---|
| `concepts/quantum-biology-and-neural-mechanisms` (QBNM) | 3,499 (2,498) | soft_warning | 3,500 / **0** | 24 (0) | 2026-11-09 | 10 |
| `topics/evolutionary-case-for-quantum-neural-effects` (EVO) | 3,610 (3,161) | soft_warning | 4,000 / 389 | 14 (1) | 2026-07-16 | 4 |
| `concepts/radical-pair-magnetoreception` (RPM) | 2,679 (2,156) | soft_warning | 3,500 / 820 | 25 (0) | 2026-11-04 | 5 |
| `concepts/quantum-zeno-effect` (QZE) | 3,231 (2,611) | soft_warning | 3,500 / 268 | 11 (0) | 2026-11-01 | 12 |
| `concepts/zero-lag-gamma-synchrony-and-the-quantum-binding-argument` (ZL) | 2,001 (1,710) | ok | 3,500 / 1,498 | 6 (0) | 2026-08-07 | 1 |
| `concepts/prebiotic-collapse` (PBC) | 3,613 (3,120) | hard_warning | 3,500 / −114 | 51 (3) | 2026-07-26 | 8 |
| `topics/quantum-biology-and-neural-consciousness` (QBNC) | 4,386 (3,517) | hard_warning | 4,000 / −387 | 28 (0) | 2026-11-06 | 12 |
| *at named loci:* `topics/quantum-neural-timing-constraints` | 3,067 (2,680) | soft_warning | 4,000 / 932 | — | — | — |
| *at named loci:* `concepts/decoherence` | 3,480 (2,646) | soft_warning | 3,500 / 19 | — | — | — |
| *at named loci:* `topics/neural-implementation-specifics` | 2,853 (2,470) | ok | 4,000 / 1,146 | — | — | — |

QBNM's prose is 2,498 words, under even the 2,500 soft threshold. Its hard-gate reading comes entirely from References and Further Reading, so every edit to it must be word-negative. That is a fact about the apparatus, and the prose is not overweight.

I also read, at named loci only: `tenets.md` L65, L69, L71, L77, L93, L101, L117, L119, L121 and L145; `positions/quantum-interface` [P-Q1](/positions/quantum-interface/#p-q1) (L55), [P-Q4](/positions/quantum-interface/#p-q4) (L93) and the L62 update; `positions/agency-and-will` [P-A2](/positions/agency-and-will/#p-a2) (L55–L63); and `concepts/timing-gap-problem` L61. On the review side I read the 08-05 first pass in full. I also read the Stability Notes of the latest deep reviews of RPM (11-04), QBNM (11-09), PBC (07-26) and QBNC (11-06), the 11-09 QBNM review's verification ledger, `tenet-check-2026-09-25` L100–L110, and the "knockout-rescue" passages of `pessimistic-2026-05-17b` and `pessimistic-2026-07-15-evolutionary-case-quantum-neural`.

**Sources read this run.** Abstracts were read through OpenAlex, Europe PMC (`resultType=core`) or the arXiv API, and metadata was checked at Crossref:
- Fisher 2015 (arXiv 1508.05929).
- Agarwal et al. 2023.
- Hagan, Hameroff & Tuszyński 2002 (arXiv quant-ph/0005025 and the PRE abstract).
- Sahu et al. 2013 (*APL* 102:123701) and Sahu et al. 2013b (*Biosens. Bioelectron.* 47:141).
- Babcock et al. 2024, Kalra et al. 2023, Luo et al. 2025, Kobylkov et al. 2019 and Denton et al. 2024.
- Bassetto et al. 2023 (*Nature* 620:595–599).
- Xu et al. 2021 (*Nature* 594:535–540).
- Ivanov et al. 2010, Ray & Maunsell 2015, and the Esmaeilpour et al. 2025 bioRxiv summary.

I read one **full text**: Sahu, Ghosh, Fujita & Bandyopadhyay 2014 (*Sci Rep* 4:7303, Europe PMC PMC4252892, about 8,500 words with references).

**Open tasks that touch the wing (coordinate, do not duplicate).** Line numbers were taken after this review's inserts, with `^## Completed Tasks$` now at L9693. I grepped the whole active block, in every field, for the ten page slugs and for "Babcock", "Posner", "Kobylkov", "Gauger", "epothilone", "Luo et al", "Esmaeilpour", "Agarwal", "Denton", "Vicente", "Kominis", "cryptochrome", "Hagan", "Sahu", "Kalra", "discrete-event" and "discrete event". "Sahu", "Kalra" and both "discrete" forms had zero hits.

- **QBNM**:
  - **L3689** (P3, Stapp "preventing decoherence"): its 11-11 addendum owns **L98, +4**. That +4 cannot land on a page with zero headroom, so Priority 1 is drafted at −8 to make room.
  - **L3850** (P3, Craddock 2017 misdescribed): File = QBNM; it owns L108 and touches decoherence L109 and QBNC L81.
  - **L5998** (P3, Posner "hours"): owns QBNM L56, QBNC L69 and L90.
  - **L9007** (P3, illusionism "not-yet-built mechanism"): owns L152.
- **EVO**:
  - **L4511** (P3, "realistic possibility" ×3): owns L3, L38 and L40, and reads L112/L116.
  - **L5598** (P3, Luo 2025 coherence claim): owns L46. It already holds the brief's paradigm warm-coherence over-reading, so this review does not re-mint it.
- **QBNC**:
  - **L7501** (P3, Stapp-Zeno filed "pre-decoherence"): owns L47 and says "Check Fisher Posner separately". Priority 3 supplies that check, and the answer points the other way from L51/L191: Posner *is* a sustained-coherence proposal.
  - **L3825** (P3, Tegmark/Hagan "two poles"): owns L165, L167 and L171.
  - **L6010** (P3, Duch "strongest"): owns L189.
  - **L1601** (NEEDS-HUMAN length decision, blocked): this is why every QBNC edit here is net-negative.
  - **L4186** (P3, Kerskens "declined"): concerns siblings only.
  - Note for L5998's fork: the 2026-11-06 deep review's Stability Notes say both Esmaeilpour wordings ("a large and opposite effect", "large and opposite effects") are verbatim in v1. L5998's request to check QBNC L90 against the abstract is already settled.
- **ZL**: **L4377** (P3, from pessimistic 11-09): owns L35, L45, L71 and L73. It has been pending for 35 days.
- **PBC**: L2928 owns L70 (Wheeler delayed-choice stated as fact). L2570 owns L96 (Tomaz quote version). L4114 owns L106 ("MWI eliminates the causal role"). L5185 owns L40. L3150 and L8834 own L120–L132.
- **Siblings**:
  - L2735 owns neural-implementation-specifics L124/L192, and L5998 owns its L130.
  - L2718 and L3862 own quantum-neural-timing-constraints L143 and L76/L96.
  - L5072 owns the Wigner reason on `von-neumann-wigner-interpretation`.
  - L3211 concerns `evolution-under-dualism` L131 (avian-compass presupposition).
  - L7166 concerns `mind-matter-interface` L146.

## Executive Summary

The 2026-08-05 review raised three calibration concerns, and **all three landed the same day** in commit `25550c0e47`. One was later reversed on better evidence. August told the wing to standardise on Gauger's "tens of microseconds". On 10-11 the RPM page found that figure rests on Ritz 2009's single-frequency result, which Schwarze 2016 did not replicate. Every wing page now carries the same sourced sentence: "roughly 2–10 µs (Kobylkov et al. 2019)". That matches the Kobylkov abstract: "in the range 2-10 µs". August's diagnosis held (one canonical home, one number) and its preferred number did not. The wing's standout since August is the honesty of that reversal, stated on the canonical page itself: "Demoting the Gauger figure revises the number and leaves the case's standing where it was" (RPM L64).

Four openings remain. Each comes from a strength of the wing being applied beyond its scope.

1. **The discrete-event escape takes in members it does not cover.** Tegmark's calculation does not reach discrete tunnelling events, and the wing says so well (EVO L98: "not thereby vindicated"). But three pages file **Fisher's Posner spins** among the "discrete quantum events rather than sustained coherence" (QBNM L88, EVO L98, QBNC L51/L191). Fisher's own abstract says the Posner molecule's job is to "protect the neural qubits on very long times". QBNM L138 adds Stapp's Zeno and says discrete mechanisms "sidestep the decoherence timing objection entirely". That contradicts its own L98 and `tenets.md` L71. → Priorities 1, 2 and 3.
2. **Three warm-coherence citations make claims their sources do not make.**
   - QBNC L67 cites Sahu et al. 2013 for a "room-temperature quantum effect". The abstract reports a "memory-switching element" and says nothing quantum.
   - `quantum-neural-timing-constraints` L64 cites Sahu et al. 2014 for "coherence lasting approximately 100 microseconds". The full text gives no coherence time.
   - `decoherence` L107 treats a resonance frequency as an "experimentally observed" coherence timescale.

   A fourth case, Luo 2025, is already owned by L5598. → Priority 3.
3. **Fly evidence ratified after it failed.** EVO L112 counts "knockout-rescue experiments" as functional evidence for cryptochrome, and two pessimistic reviews (05-17, 07-15) ratified it. Bassetto et al. (2023, *Nature*) tested "97,658 flies" and "10,960 flies" and suggest "many-if not all-of the original results were false positives". The paper also says wild birds cannot practically be genetically modified, so there are no bird knockouts. The canonical home RPM does not mention it. → Priority 2.
4. **Residues of August's own fixes, plus one claim August praised that it should not have.** The lead fix on QBNM reached L56 but not §Why Binding May Require Quantum Holism (L142). The epothilone hedge reached QBNM and QBNC but not `decoherence` L109. PBC L154 says neural modulation "suffices for free will", against its own L132 and against [P-A2](/positions/agency-and-will/#p-a2). August praised that line for Kane; a 09-25 tenet check flagged it, and nothing was queued. → Priorities 1, 3 and 4.

## Uptake Audit: the 2026-08-05 recommendations

Each row was checked with a fixed-string grep of the live tree and `git log -S'<phrase>'`.

| 08-05 recommendation | status | evidence |
|---|---|---|
| C1: two canonical homes disagree by an order of magnitude on the radical-pair coherence figure | **landed 08-05, then superseded 10-11/10-12** | `25550c0e47` aligned the pages on "tens of microseconds", as August advised. `a65cc6174a` (10-11) found that Gauger derives the figure from Ritz 2009's 1.3 MHz result. `87eb163c09` and `28dcecb088` (10-12) propagated "roughly 2–10 µs (Kobylkov et al. 2019)" to QBNM L72, EVO L46, QZE L64 and RPM L62, verbatim. Denton's pair is separately "about 700 ns" (QBNM L74, QZE L64). August's preferred figure was wrong; its one-home rule held |
| C2: epothilone hedge dropped in the tenet section | **landed** 08-05 | QBNM L168: "suggestive rather than decisive … admits a classical reading". **Partial in effect**: `concepts/decoherence` L109 still says "confirming an Orch OR prediction" (Priority 3g) |
| C3: lead keeps "only quantum entanglement provides" | **landed** 08-05 | QBNM L56: "with quantum entanglement among the candidate mechanisms that could supply it". **Partial in effect**: L142, in the body section the lead summarises, still says "Quantum entanglement provides ontological holism: the whole is prior to parts" in the Map's voice and lists integrated information as a mechanism that cannot explain unity (Priority 1c) |
| Expansion: the anti-Zeno mirror as a standalone page | **landed in another form** | `concepts/sign-problem-for-conscious-observation` (created 08-16). QZE §The Anti-Zeno Effect now carries Kofman & Kurizki's asymmetry ("acceleration is the generic case and suppression the special one", L55) and links the sign-problem page |
| Cross-link QZE → RPM at the figure | **landed** | QZE L59 and L64 link RPM and name it "its home" |
| Cross-link ZL → QBNM | **not landed** | ZL's body links none of the other six wing pages (body-link matrix below) |
| RPM ↔ EVO reciprocal | **held** | Both directions are live |

## Praise from Sympathetic Philosophers

### The Property Dualist (Chalmers)

ZL still draws the line Chalmers most wants drawn, between feature binding and phenomenal unity, and it concedes the empirical layer to get there: "a classical mechanism can fix the *correlate* of unified experience without thereby constituting the *experience* of unity" (L79). Since August, the wing has extended the same move to the leading quantum theory. ZL L57 shows that Hameroff and Penrose themselves give a classical gap-junction account of synchrony, so "Attributing premise (c) to it misidentifies the opponent and understates the agreement." Chalmers would recognise the hard problem located precisely, not invoked broadly.

### The Quantum Mind Theorist (Stapp)

QZE now does what a Stapp sympathiser should want most: it states his best reply and then gives each side its regime. "Stapp (2000) rejects the premise that the hold must outpace decoherence … Georgiev's (2015) reply is that a mind projecting in the decoherence basis is redundant with it. Standard Zeno theory gives each claim a regime" (L78). It also names a third debt that August did not have: "Stapp's Process 1 (the mind's choice of which question is put) supplies a rule for picking among projectors and, as stated, an account of neither" (L76). PBC L142 grades the Zeno sidestep correctly as "a contested claim about a model that is not the Map's mechanism". QBNM L138 is the page that has not caught up (Priority 1b).

### The Phenomenologist (Nagel)

RPM refuses to let a physical sensor stand in for a window on experience: "RPM is a sensory transduction — physical field to physical chemistry. It is orthogonal to the dualist and bidirectional tenets, and the Map resists reading it as evidence for a mind–brain channel" (L88). ZL keeps the first-person residue where Nagel would put it, at phenomenal unity. The open L4377 will sharpen ZL L73 from "has not addressed" to "has not resolved", which makes the Nagelian point more accurate, because IIT addresses unity.

### The Process Philosopher (Whitehead)

PBC's Whitehead section is unchanged and still does what August praised. It takes the framing benefit and declines the purchase: "This doesn't commit the Map to full Whiteheadian metaphysics" (L176). Its "there was always *something* experiential, however minimal" is conditioned on "if experience is a matter of degree rather than kind". The persona constraint holds: process resonance is never used anywhere in the wing to raise a tier.

### The Libertarian Free Will Defender (Kane)

The wing is careful about where an agent could enter physics. QBNM's SNARE route "would fit Bidirectional Interaction without evidencing it" (L126). `tenets.md` L71, which the wing follows, notes that adopting Stapp's route "would weaken Tenet 3's outcome-selection to context-setting". Kane gets an honest map of candidate loci. **Praise withdrawn**: August praised PBC L154 ("modulating it in neural systems suffices for free will") as the smallest sufficient claim. It is not sufficient on the Map's own register. [P-A2](/positions/agency-and-will/#p-a2) holds that authorship "is not delivered by event-causal libertarianism (free actions caused by nondeterministic mental events)", and PBC's own L132 leaves "genuine causal work or invisible authorship" as "the Map's sharpest open question". → Priority 4.

### The Mysterian (McGinn)

QZE cites the open quantity rather than asserting it. The nearest neural model, Naskar & Joarder 2023, defers its decisive constant explicitly: "Finding the proper value of C0 is our future proposed work". The page draws the conclusion: "The authors of the nearest neural attempt flag the deciding quantity as unknown themselves" (L55). QBNM's mysterian caveat (L174) and its "primarily *defensive*" verdict (L182) are intact.

### The Hardline Empiricist (Birch)

No page in the wing touches minimal-organism consciousness. PBC L48 confines that question to panpsychism, and its Whitehead section is conditional. The persona's verdict matters here because the wing carries Tenet 2's empirical precedent. Model passages:
1. **Rejecting a favourable-looking study.** QBNC L92 treats the 106-twin EEG "entanglement" study as worse than neutral: "a successful replication would count against the Map's tenets, not for them, and the study cannot be pooled into the convergence case". Excluding data that seems to help, because its thesis sits on the disconfirming side of the parapsychology firewall, is restraint at its hardest.
2. **The allocation table.** QBNC L132–L143 assigns each evidence line to the Tenet 2 sub-reading it actually bears on: "Even a tenet-accepting reader should read the cluster as one sub-reading-allocated pattern, not three independent confirmations."
3. **The record graded against its own framework.** PBC L110 says the cosmological record is "what the Map's one-world framework *requires*, not interpretation-neutral evidence for it: Everettian branch-relative definiteness predicts the same record."
4. **A tier upgrade declined.** EVO L116 says "the absence of a principled barrier under the Map's framework is not the presence of positive evidence". L4511 will lower EVO's "realistic possibility" wording to match.

Where slippage remains it is listed as a concern, not praised: the discrete-event membership (Concern 1), three citations (Concern 2), the fly evidence (Concern 3) and PBC L154 (Concern 5). The Process Philosopher and the Hardline Empiricist still converge on PBC L172–L176, so by the skill's criterion that tension is resolved honestly.

## Content Strengths and Protected Phrases

Phrases marked *protect* should survive any later edit.

### radical-pair-magnetoreception.md
- **Strongest point**: a canonical home that demoted its own headline number in public. *Protect* L58 ("It is conditional on one experiment"), L62 ("The transfer limit does not wait on settling which estimate is right, because a coherence budget that suffices for a photochemical sensor says nothing about superpositions persisting through a neural decision window") and L64 ("Demoting the Gauger figure revises the number and leaves the case's standing where it was").
- **Why it works**: the page separates the replicated core (broadband disruption, the measured upper frequency, in-vitro sensitivity) from the contested detail (narrow-band resonance). It then shows that the grade rests only on the core. Bassetto 2023 (Priority 2d) belongs outside the core too, so adding it costs the grade nothing.

### quantum-zeno-effect.md
- **Strongest point**: the experiment-interpretation split. *Protect* L47 ("The experiment settles that the freezing is real; it does not settle the collapse interpretation the Map's reading needs"), L55 ("it has to argue for the special case rather than help itself to it"), L84 ("Fitness for the tenet is not evidence that the mechanism is neurally realised") and L90 ("tenet-driven rather than empirically forced").
- **Why it works**: Ballentine's unitary reading of Itano 1990 is stated beside the collapse reading, so the Map's interest is shown to be interpretive and not experimental.

### evolutionary-case-for-quantum-neural-effects.md
- **Strongest point**: it corrects its own favourable precedent. *Protect* L98 ("at or above the upper end of the roughly 2–10 µs estimated for the cryptochrome radical pair, so the compass precedent does not corroborate the figure"), L112 ("'the inferential machinery is the same kind we used elsewhere,' not 'the inference is currently as strong'"), L120 ("Evolution could optimise quantum neural effects for purely computational reasons") and L134 ("the appeal to parsimony's past failures is not by itself an argument for the Map's framework").
- **Why it works**: the page keeps conceding exactly what Hagan's counter-calculation cannot borrow from the compass. That makes its remaining claim, non-foreclosure, credible.

### zero-lag-gamma-synchrony-and-the-quantum-binding-argument.md
- **Strongest point**: a calibration article that argues against its own side and states its own victory narrowly. *Protect* L51 ("So the classical account is a sufficiency result, not a finished mechanism. That is enough for the calibration at issue, because the burden here runs the other way"), L57 (the Orch OR attribution correction) and L83 ("the tenet cuts both ways").
- **Why it works**: it does not overclaim its own refutation. Viriyopase's conditions are stated, and so is the point that real cortex sometimes shows non-zero lags.

### quantum-biology-and-neural-mechanisms.md
- **Strongest point**: the photosynthesis retirement (L68) is intact. The epothilone tenet line (L168) now matches the body. *Protect* L68, L168 and L182 ("primarily *defensive*").
- **Why it works**: the measurement-versus-function distinction is still the cleanest surgery in the wing. Priority 1 carries the same discipline into L138 and L142.

### prebiotic-collapse.md
- **Strongest point**: the completeness tension is stated against the Map's own resolution. *Protect* L126 ("once objective reduction secures definiteness, the measurement problem cannot itself count as evidence for conscious selection"), L132 ("A selection constrained to leave no ensemble signature is, on the data alone, indistinguishable from the chance it displaces"), L82 ("The bare ontology does not deliver the relief") and L72 ("Reading his acts of registration as *conscious* observation is the Map's move").
- **Why it works**: it is a ten-times-reviewed page that still states its sharpest liability in the body, not in a review file.

### quantum-biology-and-neural-consciousness.md
- **Strongest point**: the five-grade evidence spine and the sub-reading allocation table. *Protect* L45 ("Warm quantum biology is a *precedent*, not a *licence*"), L85 ("not a time-resolved superradiant burst"), L92 (Escolà-Gascón) and L143.
- **Why it works**: it is the only page in the wing that grades each line by which Tenet 2 sub-reading it supports.

## Calibration Concerns (flagged, not praised)

1. **The discrete-event escape takes in members it does not cover.**
   - **Posner.** Fisher 2015, abstract: the Posner molecule is "the unique molecule that can protect the neural qubits on very long times and thereby serve as a (working) quantum-memory". Agarwal et al. 2023, abstract: the hypothesis rests on "supposedly long-lived entangled 31P nuclear spin states", and "entanglement between two nuclear spins prepared in a Bell state in separate Posner molecules decays on a subsecond time scale". Posner is a coherence-lifetime proposal. Tegmark's figures miss it because nuclear spins couple weakly to their surroundings, not because Posner works through discrete events. Yet it is filed among discrete-event mechanisms at QBNM L88, EVO L98 ("discrete quantum events rather than sustained coherence"), QBNC L51 and QBNC L191 ("survive Duch's anti-coherence arguments"). QBNM's own L110/L128 and QBNC's own L47 file it correctly.
   - **Zeno.** QBNM L138 lists "Stapp's quantum Zeno effect" among "instantaneous quantum events" and says "Discrete mechanisms sidestep the decoherence timing objection entirely". This contradicts its own L98 ("within the sustained-coherence frame"), `tenets.md` L71 ("disputed"), QZE L78 ("relocates rather than closes") and EVO L98 ("not thereby vindicated").
   - **Orch OR.** The same sentence gives "Orch OR needs ~10-100 microseconds minimum". That is Hagan's *estimate*. Hagan's own arXiv abstract adds mechanisms to reach "10^-2 - 10^-1 s, … a regime in which quantum gravity can interact with neurophysiology", and `decoherence` L107 gives the original requirement as 25 ms.
   - → Priorities 1a/1b, 2a/2b and 3b/3c. The 11-09 deep review's Stability Notes keep the discrete-vs-sustained *distinction*, and these fixes keep it.
2. **Warm-coherence claims their sources do not make.**
   - QBNC L67 "Room-temperature quantum effects have been reported—memory-switching in single microtubules (Sahu et al., 2013)". The APL abstract: "a single brain-neuron-extracted microtubule is a memory-switching element, whose hysteresis loss is nearly zero … ∼500 distinct bits". There is no quantum claim. [abstract]
   - `quantum-neural-timing-constraints` L64 "Laboratory measurements by Bandyopadhyay (2014) found collective oscillations … consistent with coherence lasting approximately 100 microseconds", citing Sahu et al. 2014 *Sci Rep*. The full text reports pumped self-assembly. "Quantum tunneling" there means the STM imaging, "coherence" means in-phase signal output, and "decoher" has 0 hits. [full text]
   - `decoherence` L107 says a 10 MHz event rate would bring Orch OR "into contact with experimentally observed timescales". What was observed is resonance peaks, which Sahu 2014 attributes to its refs 15–16, the two Sahu 2013 papers. A resonance frequency is not a coherence time.
   - The same page (L62) says Hagan argued "that Tegmark analysed ion channels". Hagan's abstract says Tegmark analysed "a hybrid that replaces the superposed protein conformations of the orch. OR theory with a soliton in superposition along the microtubule".
   - → Priority 3. Luo 2025 on EVO L46 is the same family, already owned by L5598.
3. **Fly evidence ratified after it failed.** EVO L112 lists "knockout-rescue experiments" as functional evidence for cryptochrome's selective history, and `neural-implementation-specifics` L66 says "cryptochrome knockouts all produce predictable effects". Pessimistic 2026-05-17b wrote the list, and refine-draft `fc52d80628` installed it the same day. Pessimistic 2026-07-15 ruled the evidential asymmetry "justified, not a flaw" because of "behavioural + in-vitro + knockout-rescue evidence". Bassetto et al. (2023), from the Hore–Mouritsen group with Kattnig, Denton's senior author, report: "we have been unable to find evidence for magnetically sensitive behaviour in Drosophila", and they suggest "many-if not all-of the original results were false positives". They also say "much of the supporting evidence for this theory is circumstantial, largely because of the extreme challenges posed by genetic modification of wild birds". That paper postdates neither ruling: the rulings are the defect. → Priority 2.
4. **Residues of August's fixes and smaller overgrades on QBNM.**
   - L142 asserts in the Map's voice what EVO L60 attributes to "Critics of these accounts".
   - Three table cells overgrade the body: "Strong (avian behavioural)", against RPM's "leading … still-unsettled"; "Indirect (pathology match)", against L122's "primarily theoretical"; and "Growing (2024-2025)".
   - L156 says "Quantum biology demonstrates that outcome selection happens constantly", although selection presupposes a single outcome. PBC L110 states that point correctly.
   - → Priority 1c–1g.
5. **Free will claimed sufficient (PBC L154).** It is contrary to L132 and [P-A2](/positions/agency-and-will/#p-a2), and `tenet-check-2026-09-25` L106 flagged it with no task minted. The same page gives an unsourced reason for Wigner's change of mind (L62, "citing this cosmological problem"). Two siblings give different reasons: `indexical-identity-quantum-measurement` L83 (solipsism, Zeh) and `quantum-probability-consciousness` L138 (Zeh). → Priority 4.
6. **Off-list, low.**
   - PBC L118 states conservation as achieved ("operating at quantum indeterminacies without violating energy conservation"). This is the conservation family from the 12-13 review, on a page that is 114 words over its hard limit.
   - QZE L59 calls a theoretical framing "The strongest evidence that warm, wet biology can host Zeno-like dynamics" (see Uncovered Subject 1).
   - ZL L81 says a Tenet 2 influence "would operate at the phenomenal-unity residue". Tenet 2 acts on physical outcomes, so "bear on" would be the right verb.
   - QBNC's convergence table row "Computational | Quantum dynamics improve neural models" (L119) has no body section behind it.
   - QBNM L164 "Protection mechanisms provide the physical substrate" should be "would provide", given L104's "None of the five is confirmed in living neurons".
   - QBNC L185 applies Tenet 5 one way only. It claims no simplicity for the Map, so this is low.
   - `timing-gap-problem` L61 carries the 100 µs figure "(reported in Hameroff & Penrose, 2014)". That is a secondhand attribution I could not check, because the 2014 review is not in PMC [unverified].
   - QBNM L106 says Babcock's persistence "under ambient conditions remains their projection". The abstract reports the quantum-yield rise "at thermal equilibrium … highlighting the effect's persistence in the presence of disorder", so this may be an over-concession [abstract]. It is a lead for the next QBNM pass, which has no words to spend now.

## Expansion Opportunities

### High Priority
None minted. Topics and concepts are at cap. The wing's expansion route is the three Uncovered Subjects below, each with a fold host.

### Medium Priority (off-list; drafted so the driver can mint without re-deriving)

- **ZL Further Reading: two lines** (+22; headroom 1,498; L4377 does not touch Further Reading). Add «- [quantum-biology-and-neural-mechanisms](/concepts/quantum-biology-and-neural-mechanisms/) — the parent mechanisms page, which carries the same Vicente correction against Baum» and «- [evolutionary-case-for-quantum-neural-effects](/topics/evolutionary-case-for-quantum-neural-effects/) — the critics' and defenders' case on binding that §Feature Binding Is Not Phenomenal Unity compresses». This is the August cross-link, still owed.
- **QZE L59** (0; headroom 268). OLD `The strongest evidence that warm, wet biology can host Zeno-like dynamics comes from` (`grep -c -F` = 1). NEW `The strongest case that warm, wet biology can host Zeno-like dynamics comes from`. Pair it with Uncovered Subject 1.
- **PBC L118** (+4; needs an offset on a page 114 words over its hard limit). OLD `operating at quantum indeterminacies without violating energy conservation.` NEW `operating at quantum indeterminacies and required not to violate energy conservation.` Mint only with a matching cut, or hold until the page's length is settled.

### Ideas for Later
- Babcock's persistence wording on QBNM L106 (Concern 6), when QBNM has words to spend.
- QBNC's unsupported "Computational" convergence row: drop it (about −12) once NEEDS-HUMAN L1601 is decided.
- EVO §The Optimisation Argument has no direct evidence for "Cryptochrome geometries that maximise radical pair lifetime". Uncovered Subject 3 supplies the closest thing.

## Uncovered Subjects

Counts are case-insensitive fixed-string greps, first over live `topics/ concepts/ voids/ apex/ positions/ tenets/` (excluding `.refinement-log` sidecars), then over `research/`. Every non-zero hit was opened. Metadata comes from Crossref, and the Crossref or OpenAlex author field is given for every lead. Every research note should end `recommended_action: fold`, because topics and concepts are full.

**1. The Kominis–Haberkorn dispute: the Zeno effect is generic to radical-pair recombination.** *(suggested P3. Host: `concepts/radical-pair-magnetoreception`, §The Quantum-Zeno Sub-Framing, after L70. Headroom 820 now, about 711 once Priority 2 lands. No open task has the page as File. Fold ≤ +90 with reference. Secondary, word-neutral: the QZE L59 swap above.)*
- **Counts**: `Haberkorn` 0/0. `Ivanov` 0 live / 4 research, all "Ivanova", unrelated. `Kominis` 3 live (RPM, QZE, `sign-problem-for-conscious-observation`) / 3 research. None of them mentions the master-equation dispute.
- **Why it matters**: RPM and QZE credit Kominis with the biological Zeno framing and grade Denton as modelling. Neither says that Kominis's master equation was contested, or how the dispute ended. Ivanov et al. found that a consistent derivation "confirms the conventional Haberkorn approach", and also that "the quantum Zeno effect on radical pair recombination is not an exclusive feature of the approach recently proposed by Kominis, as it should be present at any rate of the singlet-triplet dephasing in the radical pair, which always accompanies the recombination process". The result cuts both ways:
  - **For the Map**: the Zeno precedent in radical pairs does not depend on one contested formalism, so it is sturdier than the pages imply.
  - **Against over-reading**: the "measurement" doing the work is a spin-selective chemical reaction, a physical coupling with no observer. That is exactly QZE L76's second burden ("'observation' in physics ordinarily denotes a physical measurement coupling"). The fold should say so and add nothing to the tenet paragraphs.
- **Sources**: Ivanov, K. L.; Petrova, M. V.; Lukzen, N. N.; Maeda, K. (2010). "Consistent Treatment of Spin-Selective Recombination of a Radical Pair Confirms the Haberkorn Approach." *J. Phys. Chem. A* 114: 9447–9455. doi 10.1021/jp1048265. Crossref authors: Konstantin L. Ivanov; Marina V. Petrova; Nikita N. Lukzen; Kiminori Maeda. **[abstract]** via OpenAlex; the quotations are verbatim. Jones, J. A.; Hore, P. J. (2010). "Spin-selective reactions of radical pairs act as quantum measurements." *Chem. Phys. Lett.* 488: 90–93. doi 10.1016/j.cplett.2010.01.063. Crossref authors: J.A. Jones; P.J. Hore. **[unverified]**: title and metadata only, no abstract returned. Do not characterise it unread.

**2. Ray & Maunsell: whether gamma plays any role in cortex.** *(suggested P3. Host: `concepts/zero-lag-gamma-synchrony-and-the-quantum-binding-argument`, §The Quantum Binding Argument, Stated Fairly, after L61 (Shadlen & Movshon). Headroom 1,498. L4377 owns L35, L45, L71 and L73, and the fold must touch none of them. Fold ≤ +80 with reference.)*
- **Counts**: `Maunsell` 0/0. `Do gamma oscillations` 0/0.
- **Why it matters**: ZL's case against premise (b) rests on Shadlen & Movshon 1999. ZL's L49 leans on Fries's communication-through-coherence account to make synchrony "not functionally mysterious". Ray & Maunsell "highlight several issues related to gamma rhythms, such as low and inconsistent power, its dependence on low-level stimulus features, problems due to conduction delays, and contamination due to spike-related activity", and conclude that "whether it also provides a mechanism for information processing or coding remains an open question". The result cuts both ways:
  - **Against Baum's (b)**: even the classical binding-by-gamma reading is open.
  - **Against ZL L49**: the functional rationale the page borrows is itself contested, on conduction delays among other things. The fold should add the doubt to L61 and soften nothing in L51, which is the sufficiency result and stands on Vicente and Viriyopase, not on Fries.
- **Source**: Ray, S.; Maunsell, J. H. R. (2015). "Do gamma oscillations play a role in cerebral cortex?" *Trends in Cognitive Sciences* 19(2): 78–85. doi 10.1016/j.tics.2014.12.002. Crossref authors: Supratim Ray; John H.R. Maunsell. **[abstract]** via Europe PMC (PMID 25555444). The full text is open at PMC5403517; read it before writing anything beyond the abstract's sentences.

**3. Migrant-versus-resident cryptochrome: the one direct test of "selection tuned the sensor".** *(suggested P3. Host: `topics/evolutionary-case-for-quantum-neural-effects`, §The Optimisation Argument, L82. Headroom 389 now, about 276 once Priority 2 lands. L4511 owns L3/L38/L40 and L5598 owns L46, so the fold must touch neither. Fold ≤ +60 with reference. Secondary, +3 plus reference: RPM L64's "in-vitro magnetic sensitivity of isolated cryptochrome", which the canonical home states without a citation.)*
- **Counts**: `cryptochrome 4 from a migratory songbird` 1 live (`quantum-randomness-channel-llm-consciousness`, References only) / 0 research. `Xu et al. (2021)` 0/0.
- **Why it matters**: EVO L82 says cryptochrome geometries "that maximise radical pair lifetime" reflect "sustained selective pressure", but it cites nothing that compares species. Xu et al. show that "the photochemistry of cryptochrome 4 (CRY4) from the night-migratory European robin (Erithacus rubecula) is magnetically sensitive in vitro, and more so than CRY4 from two non-migratory bird species, chicken (Gallus gallus) and pigeon (Columba livia)". The result cuts both ways:
  - **For the page**: this is the closest thing to evidence that selection favoured a more magnetically sensitive variant where the function matters.
  - **Against over-reading**: three species, in vitro, and the field strengths are not stated in the abstract. Bassetto 2023 shows how magnetoreception evidence can fail on replication. The fold should read Xu as "consistent with" and not as "shows".
- **Source**: Xu, J., et al. (2021). "Magnetic sensitivity of cryptochrome 4 from a migratory songbird." *Nature* 594: 535–540. doi 10.1038/s41586-021-03618-9. OpenAlex first authors: Jingjing Xu; Lauren E. Jarocha; Tilo M. Zollitsch; Marcin Konowalczyk. **[abstract]** via Europe PMC (PMID 34163056); the quotation is verbatim.

**Checked and dropped**:
- *Bassetto et al. 2023*: 1 live hit, a co-author in an RPM reference. It goes straight to Priority 2, because it corrects two live claims and should land on the canonical home.
- *Gegear et al. 2008/2010* (the fly knockout-rescue papers): 0/0. Not read; Bassetto's abstract covers the category. Do not add them unread.
- *Cao et al. 2020, "Quantum biology revisited"*: 3 live.
- *Hameroff & Penrose 2014, "beat frequencies"*: already on `decoherence` L107.
- *Kalra et al. 2023*: the QBNM L124 description matches the abstract ("the presence of the anesthetics etomidate and isoflurane reduce exciton diffusion").

## Tenet Connections

Each connection is stated in both directions. For Tenet 5, `tenets.md` L145 governs: "This tenet binds the Map's use of parsimony, not only its critics'."

- **Tenet 1, Dualism: never enlisted.** QBNM L164 ("These mechanisms don't prove dualism"), EVO L128 ("The argument does not depend on dualism"), RPM L88 ("orthogonal to the dualist and bidirectional tenets") and ZL L79 ("does not evidence dualism") all refuse to make warm biology into evidence for dualism. No cited author is enlisted. The fixes in Priorities 2 and 3 keep that rule: Bassetto, Fisher, Agarwal and Sahu are reported at their own grain.
- **Tenet 2, Minimal Quantum Interaction: precedent, not licence, held; the discrete-event membership is not.** [P-Q8](/positions/quantum-interface/#p-q8)'s line is live on QBNC L45, RPM L28/L84, QZE L66 and QBNC L134. QZE L84 keeps Zeno below post-decoherence selection, and QZE L55 hands the direction problem to the sign-problem page. The defect is the set of mechanisms said to escape the timing objection (Priorities 1–3). The fixes keep Zeno as a live fallback, as `tenets.md` L71 requires.
- **Tenet 3, Bidirectional Interaction: a commitment, with one over-reach.** QBNM L168 and QBNC L181 hold it conditionally, and nothing in the wing presents introspection as evidence for it. PBC L154 is the one place where neural modulation is said to secure free will (Priority 4). Nothing in this review concedes epiphenomenalism. The fix restores the completeness tension the page itself names; it does not weaken Tenet 3.
- **Tenet 4, No Many Worlds: grounded in the indexical objection where it is grounded at all, and never in Everettian probability.** PBC L104 ("'which outcome' merely relocates to 'which me'") and QBNC L183 ("why am I experiencing *this* branch?") name the indexical objection. QZE L88 and QBNM L170 state only the dependency, that the selective role presupposes collapse, which is accurate. QBNM L156 states outcome selection as a demonstrated fact (Priority 1g). PBC L110 is the model to copy.
- **Tenet 5, Occam's Razor Has Limits: symmetric on four pages, one-way on two.** RPM L86 ("the anti-parsimony point must not be overdrawn either"), EVO L134, ZL L83 ("the tenet cuts both ways") and QZE L90 ("A purely classical account of neural selection is simpler and adequate to the physics as measured") bind both sides. QBNM L172 and QBNC L185 use parsimony's historical failure only against the rival. Neither claims simplicity for the Map, so both are low (Concern 6).

## Cross-Linking Suggestions

Body-link matrix among the seven read pages, counted at 07:5xZ:
- QBNM links EVO, RPM, ZL and QBNC.
- EVO links QBNM, RPM and QBNC.
- RPM links QBNM, EVO, QZE and QBNC.
- QZE links RPM and QBNC.
- QBNC links QBNM, EVO and RPM.
- **ZL and PBC link none of the others.**

| From | To | Reason | Cost |
|------|-----|--------|------|
| ZL Further Reading | `quantum-biology-and-neural-mechanisms` | carried from 08-05; the parent page carries the same Vicente correction (L144) | +~10, off-list |
| ZL Further Reading | `evolutionary-case-for-quantum-neural-effects` | its §The Binding Problem states the critics' and defenders' case that ZL L73 compresses | +~12, off-list |
| PBC L144 "Avian magnetoreception's" | `radical-pair-magnetoreception` | PBC states the compass coherence figure without linking its canonical home | 0, inside Priority 4 |
| QBNM L142 "contested" | `evolutionary-case-for-quantum-neural-effects` | the sibling that handles the binding conditionals | 0, inside Priority 1 |
| QBNM L138 "disputed" | `zeno-dynamics-on-a-decohered-mixture` | the page that settles when a Zeno hold survives a mixture | 0, inside Priority 1 |

## New Concept Pages Needed

None. Concepts are at cap, and the wing's vocabulary already has homes: precedent-not-licence ([P-Q8](/positions/quantum-interface/#p-q8)), the canonical-home figures (RPM, QZE), the sign problem, Zeno on a decohered mixture, and the completeness tension.

## Priority List

Every OLD string below occurs **exactly once** in its file, checked at 07:5xZ with `str.count`. Net costs are `count_words(new) − count_words(old)`. Re-grep and print each live line before editing, because line numbers drift. Each item was minted as its own refine-draft task. The task's Notes carry every OLD/NEW, the length figures, the coordination and the guards, because only File, Notes and Review reach the fork.

### 1. QBNM: discrete-event membership, Orch OR's requirement, the binding residue, and four overgrades. [concepts/quantum-biology-and-neural-mechanisms.md](/concepts/quantum-biology-and-neural-mechanisms/) L88, L138, L142, table, L156. **Net −8**; headroom 0 → 8, which lets L3689's +4 at L98 land afterwards. **Task added** (todo L40).

- **(a) L88** (+1). OLD: `does not directly address discrete-event mechanisms (ion-channel tunnelling, SNARE tunnelling, Posner-molecule nuclear spins).` NEW: `does not directly address discrete-event mechanisms (ion-channel and SNARE tunnelling) or Posner nuclear spins.`
- **(b) L138** (−10). OLD: `A critical distinction: some mechanisms require sustained superposition (Orch OR needs ~10-100 microseconds minimum), while others operate through discrete events—synaptic tunneling, ion channel tunneling, and Stapp's quantum Zeno effect each involve instantaneous quantum events. Discrete mechanisms sidestep the decoherence timing objection entirely.`
  NEW: `Orch OR and Posner spins require sustained superposition, while synaptic and ion-channel tunnelling are discrete events that face different objections, not none; whether Stapp's Zeno effect escapes the timing objection is [[zeno-dynamics-on-a-decohered-mixture|disputed]].`
- **(c) L142** (+3). OLD: `Classical mechanisms—gamma synchrony, thalamocortical loops, integrated information—explain correlation without explaining unity. Neurons firing together remain separate neurons. Quantum entanglement provides ontological holism: the whole is prior to parts.`
  NEW: `Critics hold that classical mechanisms—gamma synchrony, thalamocortical loops—explain correlation without explaining unity. Entanglement is non-separable, but whether that yields *phenomenal* unity is [[evolutionary-case-for-quantum-neural-effects|contested]], and integrated information theory claims a classical holism.`
- **(d–f) Table** (0, −1, 0). `| Strong (avian behavioural); the 2024 Zeno result is modelling |` → `| Behavioural, mechanism unsettled; the 2024 Zeno result is modelling |`. `| Indirect (pathology match) |` → `| Modelling only |`. `| Growing (2024-2025) |` → `| Contested (2024-2025) |`.
- **(g) L156** (−1). OLD: `Quantum biology demonstrates that outcome selection happens constantly in biological systems.` NEW: `On single-outcome readings, outcome selection happens constantly in biological systems.`
- **Coordination**: L3689 (L98), L3850 (L108), L5998 (L56) and L9007 (L152) are untouched. The task is order-independent. The 11-09 Stability Notes keep the discrete-vs-sustained distinction, and so does this task. Guards: keep L68, L76, L148, L168, L174 and L182, and the five falsifiers. Do not call Zeno ruled out.

### 2. EVO, with RPM and neural-implementation-specifics: Posner filed as discrete, and the fly evidence after Bassetto 2023. **Net**: EVO +113 (389 → 276), RPM +109 (820 → 711), NIS +42. **Task added** (todo L59).

- **(a) EVO L98** (−3). OLD: `several proposed neural quantum mechanisms — ion channel tunnelling, synaptic tunnelling, Posner molecule nuclear spin — operate through discrete quantum events` NEW: `two proposed neural quantum mechanisms — ion channel tunnelling and synaptic tunnelling — operate through discrete quantum events`
- **(b) EVO L98** (+35, plus the Agarwal reference, +30). OLD: `SNARE and Posner mechanisms await comparable engagement.` NEW: `the SNARE mechanism awaits comparable engagement. Fisher's Posner nuclear spins are a different case: they need sustained coherence and escape Tegmark's figures through weak coupling, and simulations put inter-Posner entanglement below a second, dimers at hundreds of seconds (Agarwal et al. 2023).`
- **(c) EVO L112** (+18, plus the Bassetto reference, +33). OLD: `radical-pair lifetimes measurable in vitro, behavioural correlates of magnetic field detection in birds, knockout-rescue experiments.` NEW: `radical-pair lifetimes measurable in vitro and behavioural correlates of magnetic field detection in birds; the fly knockout-rescue results once added to that list did not survive a large replication (Bassetto et al. 2023).`
- **(d) RPM §What Remains Unsettled** (+76, plus the reference, +33): a new bullet, «**The fly evidence.** …», with both Bassetto quotations (text in the task). The grade, the lead and L64's replicated core are unchanged.
- **(e) NIS L66** (+9, plus the reference, +33). OLD: `magnetic field perturbations, light wavelength manipulation, and cryptochrome knockouts all produce predictable effects.` NEW: `magnetic field perturbations and light wavelength manipulation produce predictable effects, though fly cryptochrome-knockout results did not survive replication (Bassetto et al. 2023).`
- **Coordination**: L4511 (EVO L3/L38/L40) and L5598 (EVO L46) are untouched, and the verdict sentences of L112 and L116 stay. L2735 and L5998 own other NIS lines. The task is order-independent. Guard: do not say RPM is refuted. Bassetto still calls the radical-pair hypothesis "The most promising".

### 3. QBNC, with quantum-neural-timing-constraints and decoherence: three coherence claims their sources do not make, plus Posner and Zeno misfiled as discrete survivors. **Net**: QBNC −18; QNTC +9 (932 → 923); decoherence +3 (19 → 16, with L3850 ≤ +5 still to come). **Task added** (todo L77).

- **(a) QBNC L67** (−6, and −19 for the reference deletion). OLD: `Room-temperature quantum effects have been reported—memory-switching in single microtubules (Sahu et al., 2013) and superradiance-consistent tryptophan fluorescence (Babcock et al., 2024, detailed below).` NEW: `A room-temperature quantum optical effect has been reported: superradiance-consistent tryptophan fluorescence (Babcock et al., 2024, detailed below).` Delete reference 14 (Sahu 2013) and renumber the entries after it.
- **(b) QBNC L51** (+3). OLD: `it does not address discrete-event mechanisms (ion-channel tunnelling, synaptic SNARE tunnelling, Posner-molecule nuclear spins, Stapp-style quantum Zeno events), which face different objections.` NEW: `it does not address discrete-event mechanisms (ion-channel tunnelling, synaptic SNARE tunnelling, Stapp-style quantum Zeno events) or weakly coupled Posner-molecule nuclear spins, which face different objections.`
- **(c) QBNC L191** (+4). OLD: `discrete-event mechanisms (Stapp's Zeno; Fisher's Posner; ion channel tunnelling) survive Duch's anti-coherence arguments, while sustained-coherence Orch-OR-style proposals do not.` NEW: `discrete-event tunnelling mechanisms survive Duch's anti-coherence arguments and sustained-coherence Orch-OR-style proposals do not, while Stapp's Zeno and Fisher's Posner spins are disputed cases.`
- **(d) QNTC L62** (+2). OLD: `They argued that Tegmark analysed ion channels rather than the Orch OR model's microtubule sites,` NEW: `They argued that Tegmark analysed a soliton hybrid rather than the Orch OR model's superposed tubulin conformations,`
- **(e) QNTC L64** (+7). OLD: `Laboratory measurements by Bandyopadhyay (2014) found collective oscillations in isolated single microtubules at warm temperatures consistent with coherence lasting approximately 100 microseconds. These were in vitro measurements; whether such coherence persists in the noisy environment of living neural tissue remains undemonstrated.`
  NEW: `A coherence time of about 100 microseconds in isolated warm microtubules is credited to Bandyopadhyay's laboratory, but the paper cited for it here (Sahu et al. 2014) reports electromagnetically pumped self-assembly and states no coherence time; no coherence of any duration has been measured in living neural tissue.` (Alternative if Hameroff & Penrose 2014 can be read and carries the figure: «Hameroff and Penrose (2014) report…» with that citation.)
- **(f) decoherence L107** (+2). OLD: `bringing theory into contact with experimentally observed timescales.` NEW: `though a resonance frequency is not a measured coherence time.`
- **(g) decoherence L109** (+1). OLD: `confirming an Orch OR prediction` NEW: `consistent with an Orch OR prediction`
- **Coordination**: L7501 (QBNC L47; this task answers its "Check Fisher Posner separately"), L5998 (L69, L90), L3850 (L81; decoherence L109's method words), L3825 (L165–L171), L6010 (L189), L2718 and L3862 (QNTC). The task is order-independent. NEEDS-HUMAN L1601: QBNC stays net-negative. Guard: do not "fix" QBNC L90's singular Esmaeilpour quotation (11-06 Stability Notes).

### 4. PBC: free will claimed sufficient, an unsourced Wigner reason, and a missing link to the canonical home. [concepts/prebiotic-collapse.md](/concepts/prebiotic-collapse/) L154, L62, L144. **Net −1** on a page 114 words over its hard limit. **Task added** (todo L97).

- **(a) L154** (+3). OLD: `modulating it in neural systems suffices for free will.` NEW: `modulating it in neural systems would suffice if [[#the-completeness-tension|the completeness tension]] resolves.`
- **(b) L62** (−4). OLD: `Wigner himself abandoned his view in the 1970s-80s, citing this cosmological problem.` NEW: `Wigner himself abandoned his view in the 1970s-80s.`
- **(c) L144** (0). OLD: `Avian magnetoreception's compass models need` NEW: `[[radical-pair-magnetoreception|Avian magnetoreception's]] compass models need`
- **Coordination**: L5185 (L40), L2928 (L70), L2570 (L96), L4114 (L106) and L3150/L8834 (L120–L132) are untouched. L5072 owns the Wigner reason on `von-neumann-wigner-interpretation`. The task is order-independent. Guards: keep L72, L82, L110, L126, L132 and L142. The 07-26 Stability Notes on the completeness tension stand; the fix points to that tension and does not edit it.