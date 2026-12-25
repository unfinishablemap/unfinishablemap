---
ai_contribution: 100
ai_generated_date: 2026-12-25
ai_modified: 2026-12-25 13:34:20+00:00
ai_system: claude-fable-5-2
author: Andy Southgate
concepts:
- '[[evidential-status-discipline]]'
created: 2026-12-25
date: &id001 2026-12-25
description: Full-register audit of 67 positions in 18 domain files, the first since
  2026-09-21. Three clear defects fixed, two lags recorded in calibration-history
  files, four cross-entry tensions and five orphans reported.
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-25 13:34:20+00:00
modified: *id001
related_articles:
- '[[positions]]'
- '[[reviews/positions-audit-2026-09-21]]'
title: Positions Register Audit - 2026-12-25
topics: []
---

# Positions Register Audit — 2026-12-25

Full-register audit, the first since [positions-audit-2026-09-21](/reviews/positions-audit-2026-09-21/) (95 days, against a 30-day cadence). The register holds **67 live positions in 18 domain files**, plus 11 calibration-history companions and `positions.md` (30 files in all). At the last audit it held 61 positions in 17 files. Since then `obsidian/positions/` has taken 68 commits, six new entries ([P-CS7](/positions/consciousness-scope/#p-cs7), [P-AS2](/positions/ai-substrate-verdicts/#p-as2), [P-RR1](/positions/replies-to-rivals/#p-rr1) to [P-RR4](/positions/replies-to-rivals/#p-rr4)) and one new domain (`replies-to-rivals`).

**Outcome.** Three clear defects were fixed in place. Two wording lags against home articles were recorded in calibration-history files because their register pages are over the length threshold. One clear defect ([P-MC4](/positions/arguments-for-mental-causation/#p-mc4)) could not be fixed for the same reason and has no companion file. Four cross-entry tensions, five orphans and a set of smaller lags are reported as proposals. No band was moved, nothing was retired, and no task was minted.

## Method

- Mechanical checks ran over every file: ID references (1,071 mentions), wikilinks and anchors (1,608 links), inbound anchored links from articles (420), calibration vocabulary, the discriminability aggregate, `Last reviewed` dates.
- `agency-and-will`, `individuation-and-subjecthood`, `subject-census`, `voids-as-evidence` and `positions.md` were read in full by the auditor. The other thirteen domain files were read in full by three read-only forks, which also opened home articles. Every fork finding used below was re-checked against the files; one fork quotation was a paraphrase and was replaced with the article's words.
- Home articles were opened at the sentence level, prioritising pages changed since 2026-09-21. No article was read end to end, and no primary source was checked (no web access in this run).
- Length was measured with `tools.curate.length.analyze_length`, which applies soft 1,500, hard 2,500, critical 4,000 to `positions/`.

## Edits made

| File | ID | Before → after | Justifying sentence |
|---|---|---|---|
| `positions/value-in-selection` | [P-VS1](/positions/value-in-selection/#p-vs1), Asserts | "attention, worked out in Stapp's observation-rate model" → "attention, named, unworked, in Stapp's observation-rate model" | `topics/valence-and-conscious-selection`: "Neither is *worked*: the register records no formal coupling model ([P-Q10](/positions/quantum-interface/#p-q10)) and demotes Stapp-Zeno on decoherence and regime grounds ([P-Q4](/positions/quantum-interface/#p-q4))." [P-Q10](/positions/quantum-interface/#p-q10): "The Map does not currently possess a worked formal model". |
| `positions/value-in-selection` | [P-VS1](/positions/value-in-selection/#p-vs1) | *Calibration history* pointer gains 2026-12-25; `Last reviewed` 2026-09-10 → 2026-12-25 | Dated note placed in `value-in-selection-calibration-history` §[P-VS1](/positions/value-in-selection/#p-vs1) (the page stood at 2,498 of 2,500). |
| `positions/replies-to-rivals` | [P-RR4](/positions/replies-to-rivals/#p-rr4), Would shift if | `quantum interaction mechanisms "face insurmountable objections"` → `"the quantum locus fails" (decoherence arguments prove conclusive for warm biological systems, or sustained work cannot specify the coupling)`; dated note added; `Last reviewed` 2026-12-14 → 2026-12-25 | `concepts/russellian-monism`: "**The quantum locus fails.** If decoherence arguments prove conclusive for warm biological systems at consciousness-relevant scales, or sustained work cannot specify the coupling". "insurmountable" has no hit in either hub since commit `dd2196a39b` (2026-12-21). The entry's own rule is that it is re-transcribed when the hub's wording changes. |
| `positions/memory-and-autonoesis` | domain preamble (foundational-dependency paragraph) | clause removed: "that reading has yet to absorb the parent page's grant of contingentism's necessity limb"; dated note added in the paragraph | `concepts/anoetic-noetic-autonoetic-consciousness`: "The Map, like its parent page, grants the necessity limb: autonoesis need not accompany functionally characterised episodic memory." (commit `5e7063cf45`, 2026-11-09). |
| `positions/individuation-and-subjecthood-calibration-history` | [P-I2](/positions/individuation-and-subjecthood/#p-i2) | note added (*Recorded 2026-12-25*): the Tenet 4 factorisation parity named as a second condition on the indexical objection | See heading 5. |
| `positions/ai-consciousness-scope-calibration-history` | [P-AC1](/positions/ai-consciousness-scope/#p-ac1) | note added (*Audited 2026-12-25*): the Asserts' flat "no such sites" lags the home page | `topics/ai-consciousness` (2026-12-04): "Silicon's coherence suppression would exclude only a pre-decoherence interface, leaving post-decoherence eligibility open." See heading 4. |

`modified` and `ai_modified` were bumped on all six files. `ai_system` gained `claude-fable-5-2` on three (`memory-and-autonoesis`, `value-in-selection`, `value-in-selection-calibration-history`) and already carried it on the other three.

## 1. Contradictions between positions

**One fixed, three open, two flagged.**

1. **[P-VS1](/positions/value-in-selection/#p-vs1) against [P-Q10](/positions/quantum-interface/#p-q10) and [P-Q4](/positions/quantum-interface/#p-q4) (fixed).** [P-VS1](/positions/value-in-selection/#p-vs1) called the attention coupling "worked out in Stapp's observation-rate model" while [P-Q10](/positions/quantum-interface/#p-q10) asserts that no worked model exists and [P-Q4](/positions/quantum-interface/#p-q4) demotes Stapp-Zeno. The home article corrected the same label on 2026-09-05; the register kept it.
2. **[P-Q4](/positions/quantum-interface/#p-q4) against [P-Q1](/positions/quantum-interface/#p-q1) (open).** [P-Q4](/positions/quantum-interface/#p-q4), Asserts: Stapp-Zeno is ranked below post-decoherence selection behind "the decoherence timescale (the objection cuts hardest here)". [P-Q1](/positions/quantum-interface/#p-q1), Asserts (2026-11-26): "Whether the objection reaches Stapp-Zeno is disputed: Stapp (2000) replies that the brain state's being a mixture "makes no difference at all" to his effect ([P-Q4](/positions/quantum-interface/#p-q4))." One entry states flatly what the other marks disputed and attributes to it. `voids/tenet-generated-voids` sides with [P-Q1](/positions/quantum-interface/#p-q1): "Stapp (2000) holds that his effect survives decoherence, so the timing objection there is contested." [P-Q4](/positions/quantum-interface/#p-q4)'s `Would shift if` repeats the flat form ("would clear only the first gate"). Not edited: `quantum-interface` is critical (5,997) and its companion is at 3,995.
3. **[P-D2](/positions/arguments-for-dualism/#p-d2) against [P-RR3](/positions/replies-to-rivals/#p-rr3) (open, operator decision already pending).** [P-D2](/positions/arguments-for-dualism/#p-d2), Asserts, at credence high: Bidirectional Interaction "then selects dualism from within that set". [P-RR3](/positions/replies-to-rivals/#p-rr3) records that Griffin's nondualistic interactionism passes every test the register names, and its hub says "Tenet 3 selects *interactionism*, and this view is inside the selection." The tension is disclosed in [P-RR3](/positions/replies-to-rivals/#p-rr3) and absent from [P-D2](/positions/arguments-for-dualism/#p-d2), whose text and history have no hit for "Griffin" or "nondualistic".
4. **`voids-as-evidence` preamble against [P-V3](/positions/voids-as-evidence/#p-v3) (open).** Preamble: "[P-V3](/positions/voids-as-evidence/#p-v3) is the one entry directing weight *toward* the tenets". [P-V3](/positions/voids-as-evidence/#p-v3), Asserts: "no cumulative weight is claimed, at any band", and "as a catalogue entry a void adds no weight to any tenet". The preamble sentence predates the 2026-11-18 retitle. Not edited: the page is at 2,484 and has no companion.
5. **[P-MA1](/positions/memory-and-autonoesis/#p-ma1) against [P-TU1](/positions/thought-and-understanding/#p-tu1) (flag).** [P-MA1](/positions/memory-and-autonoesis/#p-ma1), Depends on: "the liberal claim is existential, so only a zero refutes it". [P-TU1](/positions/thought-and-understanding/#p-tu1)'s 2026-11-26 revision holds that a reported zero is suggestive, and discriminating only with an independent marker. [P-MA1](/positions/memory-and-autonoesis/#p-ma1)'s "so a gradient between them refutes it" also outruns its own shift condition, which requires access effects controlled.
6. **[P-M2](/positions/methodology-and-calibration/#p-m2) against [P-V3](/positions/voids-as-evidence/#p-v3) (flag).** [P-M2](/positions/methodology-and-calibration/#p-m2)'s default claim is "compatibility-and-cumulative-fit, not discrimination". [P-V3](/positions/voids-as-evidence/#p-v3) suspends cumulative *weight* for the void instance. Fit and weight are different things, so the two are reconcilable; a reader could still take [P-M2](/positions/methodology-and-calibration/#p-m2)'s default as licensing what [P-V3](/positions/voids-as-evidence/#p-v3) withholds.

No entry's band presupposes what another marks open, beyond items 2 and 3.

## 2. Broken dependencies

**None.** Every `P-XN` reference in the 30 files resolves to a live entry, except six mentions of four IDs that were never minted and are described as such where they appear (P-F2, P-MA2, P-MS3, P-D4). All 1,608 wikilinks resolve, including heading and block anchors (eleven distinct heading anchors resolve through explicit `{#id}` markers). All 67 entries are `live`; no entry has ever been retired or superseded, so no retired entry can be cited as live.

One imprecise reference: [P-MS2](/positions/moral-status/#p-ms2), Asserts, speaks of "the cost [P-I1](/positions/individuation-and-subjecthood/#p-i1) pays for a real boundary unreadable off physical structure". Unreadability is [P-I3](/positions/individuation-and-subjecthood/#p-i3)'s claim, and [P-I3](/positions/individuation-and-subjecthood/#p-i3) is not in [P-MS2](/positions/moral-status/#p-ms2)'s `Depends on`.

## 3. Orphans

**Positions cited by no article: 5 of 67** (bare ID and `#^p-…` anchor form, searched outside `positions/`, `reviews/`, `workflow/`).

| Position | Note |
|---|---|
| [P-CS1](/positions/consciousness-scope/#p-cs1) | The minimal-dualism spine, centrality *high*; also orphaned on 2026-09-21 |
| [P-F1](/positions/finding-level-calibration/#p-f1) | Cited in `project/` only; also orphaned on 2026-09-21 |
| [P-MC4](/positions/arguments-for-mental-causation/#p-mc4) | Also orphaned on 2026-09-21 |
| [P-PI1](/positions/perception-and-the-interface/#p-pi1) | Also orphaned on 2026-09-21 |
| [P-RR4](/positions/replies-to-rivals/#p-rr4) | New. Created 2026-12-14 as a transcription of `concepts/russellian-monism`, which does not link back; neither does the versus page |

[P-MC3](/positions/arguments-for-mental-causation/#p-mc3) and [P-MA1](/positions/memory-and-autonoesis/#p-ma1), orphaned at the last audit, are now cited. Thinly cited (one or two article hits): [P-MC2](/positions/arguments-for-mental-causation/#p-mc2), [P-MC3](/positions/arguments-for-mental-causation/#p-mc3), [P-MA1](/positions/memory-and-autonoesis/#p-ma1), [P-M3](/positions/methodology-and-calibration/#p-m3), [P-Q11](/positions/quantum-interface/#p-q11), [P-RR3](/positions/replies-to-rivals/#p-rr3).

**Anchors articles link to that do not exist: 0.** All 420 anchored links from articles into `positions/` resolve; 50 distinct position anchors are in use. The archive and Hugo trees were not checked for anchors.

## 4. Stale bands and stale wording

No band is stale against a home article in a way that licenses a move under this audit's rules. Wording lags follow, strongest first.

**Fixed:** [P-VS1](/positions/value-in-selection/#p-vs1) (Stapp "worked out"), [P-RR4](/positions/replies-to-rivals/#p-rr4) (stale quoted shift condition), the `memory-and-autonoesis` preamble clause. See the edit table.

**Recorded in a companion file:**

- **[P-AC1](/positions/ai-consciousness-scope/#p-ac1), Asserts, first paragraph.** "a substrate engineered to suppress quantum indeterminacy supplies no such sites", derived from [P-Q1](/positions/quantum-interface/#p-q1)'s post-decoherence selection. `topics/ai-consciousness` now says "The Map prefers an interface acting on post-decoherence outcome events, and silicon undergoes those too". The entry's second paragraph and its band (*moderate, low edge*, conditional on the eligibility law) already hold the weaker grade. [P-AS1](/positions/ai-substrate-verdicts/#p-as1)'s "clears the raw-indeterminacy bar that conventional digital hardware cannot" has the same lag.

**Clear defect, not fixed (page over threshold, no companion):**

- **[P-MC4](/positions/arguments-for-mental-causation/#p-mc4), Depends on.** "Tenet 3 (Bidirectional Interaction), which the argument supports and whose stated rationale does not name it". `topics/aesthetics-and-consciousness` (2026-12-12): "Aesthetic creation fits the tenet most directly without evidencing it", and an "epiphenomenalist parallel predicts the same revisions". The Asserts still runs the covariation form ("asks the epiphenomenalist to account for a systematic correlation between what artists experience as wrong and what they change") with no acknowledgement of the common-cause reply. This is the one place in the mental-causation domain where recalibration (e) has not landed. `arguments-for-mental-causation` is at 3,321 words.

**Proposals:**

- **[P-A1](/positions/agency-and-will/#p-a1), Calibration gloss.** Grade C is credited to "neural willed-vs-instructed data and the argument from reason". `apex/consciousness-and-agency` now says the neural data and clinical neuroplasticity "show compatibility rather than support", and the entry's own Asserts says only the argument from reason "argues for the framework rather than fitting it". The gloss credits evidence the Asserts no longer counts. Whether C survives is left to the owner by the entry's own history line. The Asserts does not lag on felt effort, felt openness or ego depletion: phenomenology is listed as an anchor and discounted in the same paragraph, and ego depletion has no hit in the register.
- **[P-A3](/positions/agency-and-will/#p-a3), Asserts** (last reviewed 2026-06-10, the oldest date in the register). Lists "Soon's ~60% prediction accuracy leaves residual variance" among independent grounds weakening the standard reading. `concepts/libet-experiments` (2026-09-27): "Soon et al.'s imperfect (60%) prediction is compatible with such influence but not evidence for it". The page names Schurger, Maoz and Sjöberg as the weakeners.
- **[P-Q7](/positions/quantum-interface/#p-q7), Asserts.** The Torres Alegre conditional is given two antecedents. `concepts/causal-consistency-constraint` adds a third, the Map's own: "This is a Map-side inference, not a source-side claim". A 2026-11-24 sweep corrected five articles on this and did not reach the register.
- **[P-Q3](/positions/quantum-interface/#p-q3).** "on the active task list" and "A deeper positive engagement is pending in the outer-review task queue" are status wording from before `apex/born-preserving-causal-efficacy` existed; the apex is cited in the entry and missing from `Argued in`.
- **[P-Q5](/positions/quantum-interface/#p-q5) and [P-Q4](/positions/quantum-interface/#p-q4), grounds.** [P-Q5](/positions/quantum-interface/#p-q5): "The demotion rests on the biophysical coherence record". `topics/comparing-quantum-consciousness-mechanisms`: "dispreferred not because it is refuted but because it pays the highest tenet-fit cost", and "The ranking is a preference ordering, not an empirical result". Both entries carry *framework-internal only: no*.
- **[P-MC3](/positions/arguments-for-mental-causation/#p-mc3), survey one-liners.** "Russellian monism redescribes what matter *is* without altering what it *does*" predates the 2026-12-21 hub rewrite and [P-RR4](/positions/replies-to-rivals/#p-rr4)'s "Does not claim … Howell … settles the matter". The panpsychism line is said by `concepts/nondualistic-interactionism` to describe identity panpsychism only.
- **[P-MC2](/positions/arguments-for-mental-causation/#p-mc2), evolutionary leg.** Stated ungraded; `topics/evolutionary-case-for-mental-causation` grades it "suggestive rather than demonstrative".
- **[P-TU1](/positions/thought-and-understanding/#p-tu1), Calibration.** Lists "conscious thought with no sensory reduction base in Lennon 2023" inside a base called "real and independently established". `concepts/cognitive-phenomenology` (2026-12-24) calls it "a contested argument" about "some aphantasic thoughts".
- **[P-CS2](/positions/consciousness-scope/#p-cs2)** (last reviewed 2026-06-22). Omits fish and the Lau (2024) qualifier that `topics/animal-consciousness` now carries.
- **[P-CS3](/positions/consciousness-scope/#p-cs3).** The register and its home page quote the Bayne et al. 2023 abstract in different words; at most one is verbatim. Needs a publisher check. "autonoetic emergence at four to six" lags `voids/infant-consciousness` ("between about three and six years").
- **[P-CS7](/positions/consciousness-scope/#p-cs7).** The link label "zombie shield" points at `voids/observer-selection-void`, which has never carried that phrase or the attached quotation; both are in the research note the entry's 2026-11-05 note cites.
- **[P-CS4](/positions/consciousness-scope/#p-cs4).** Three interface components listed; the anaesthesia page now names four.
- **[P-V3](/positions/voids-as-evidence/#p-v3).** Counts hold: the index list is 23 entries naming 26 voids today. The ledger's "103 (cap 115)" is dated 2026-09-15; the section now holds 124 articles under a cap of 125, with 246 `research/voids-*` notes. The rejection column was not re-measured.
- **[P-RR2](/positions/replies-to-rivals/#p-rr2).** "forty content pages mention the theory"; 49 match today.
- **`methodology-and-calibration`, vocabulary-decisions note.** "all sixteen domain files"; there are 18.

**Driver recalibrations (a) to (j), register-wide:**

| Item | Result |
|---|---|
| (a) felt effort, felt openness | Clean. [P-A1](/positions/agency-and-will/#p-a1) discounts phenomenology; [P-TU1](/positions/thought-and-understanding/#p-tu1): "the felt effort of reasoning cannot certify its own causal standing" |
| (b) ego depletion | No hit in the register |
| (c) Tenet 4 a commitment | Clean. [P-I1](/positions/individuation-and-subjecthood/#p-i1): felt this-ness "is compatible with both" readings; [P-I2](/positions/individuation-and-subjecthood/#p-i2): the tenet "survives the loss of its argument as a bare posit" |
| (d) [P-A4](/positions/agency-and-will/#p-a4) | Clean: "no agent can certify its own causal efficacy by introspection" |
| (e) common-cause reply | Lands on [P-MC4](/positions/arguments-for-mental-causation/#p-mc4) only (above). [P-MC1](/positions/arguments-for-mental-causation/#p-mc1) to [P-MC3](/positions/arguments-for-mental-causation/#p-mc3) argue from self-stultification and exclusion |
| (f) Tenet 5 symmetry | Clean in all 18 files. No sentence says the tenet binds only the Map. [P-VS1](/positions/value-in-selection/#p-vs1): "binds parsimony symmetrically"; `finding-level-calibration`: "not only its critics' use of parsimony against it" |
| (g) voids add no weight | [P-V3](/positions/voids-as-evidence/#p-v3): "as a catalogue entry a void adds no weight to any tenet". No other entry treats a void as evidence. One preamble sentence lags (heading 1, item 4) |
| (h) closure denied, exclusion kept | Clean. [P-MC3](/positions/arguments-for-mental-causation/#p-mc3) restates Kim's exclusion argument and denies causal completeness |
| (i) contemplative convergence | Clean. [P-M2](/positions/methodology-and-calibration/#p-m2) carries "compatibility-and-cumulative-fit, not discrimination"; [P-TU1](/positions/thought-and-understanding/#p-tu1) discounts contemplative report under it; [P-D3](/positions/arguments-for-dualism/#p-d3) is titled "near-independence, not a third confirmation" |
| (j) today's changes | `vagueness-void`, `timing-gap-problem`, `quantum-neural-timing-constraints` and `testing-the-map-from-inside` have no hit in `positions/` |

**Staleness.** 42 of 67 entries have a `Last reviewed` older than 60 days (6 of 61 at the last audit). Oldest: [P-A3](/positions/agency-and-will/#p-a3) (2026-06-10); [P-CS2](/positions/consciousness-scope/#p-cs2), [P-CS3](/positions/consciousness-scope/#p-cs3), [P-M1](/positions/methodology-and-calibration/#p-m1), [P-M4](/positions/methodology-and-calibration/#p-m4) (2026-06-22); [P-CS5](/positions/consciousness-scope/#p-cs5) (2026-07-17); [P-Q6](/positions/quantum-interface/#p-q6) (2026-07-31). The field is not bumped when a note lands in a companion file, so part of the count is bookkeeping.

**Aggregate.** Re-derived from the `- **Calibration**` lines: direct 4, indirect 27, in-principle 1, none 8, none-by-construction 3, n/a 24; inert 11, of which high centrality 5 and framework-internal 10. This reproduces `positions.md` exactly. All 67 calibration lines are in vocabulary.

**Foundational-dependency coverage.** 17 of 18 domain files carry the test. `replies-to-rivals` (created 2026-11-18, four entries) does not, repeating the 2026-09-21 finding for a newer file.

## 5. The Tenet 4 factorisation parity

`concepts/quantum-factorisation-problem` states: "The debt is symmetric: Everettian branches are decoherence-defined and so equally factorisation-relative (Stoica 2022). The parity weakens the indexical *argument* on both sides and leaves Tenet 4's standing where tenets locates it, in the subjecthood posit."

**Decision: [P-I2](/positions/individuation-and-subjecthood/#p-i2) should name it, and now does, in the companion file.** Reasons:

- [P-I2](/positions/individuation-and-subjecthood/#p-i2) is the register's account of what the indexical objection presupposes. It names one condition ([P-I1](/positions/individuation-and-subjecthood/#p-i1)'s determinate subject). The parity is a second: the branch asked about and the paired subject asking are both defined only relative to a factorisation the Map has not fixed.
- [P-SC2](/positions/subject-census/#p-sc2) books the factorisation debt as part of the pairing law. It says nothing of the debt's cost to Tenet 4's argument, so the parity was booked as a debt and never as a qualification on the argument.
- [P-I5](/positions/individuation-and-subjecthood/#p-i5) is about reach across variants. Its 2026-10-31 audit note already cites the parity as one reason among four; that is a use of it, not a registration.
- The task's "0 hits for factoris" was true of the register page and is still true. The companion file had one hit (that [P-I5](/positions/individuation-and-subjecthood/#p-i5) note) and now has the [P-I2](/positions/individuation-and-subjecthood/#p-i2) note.

The note records that the entry's conclusion is reinforced, no band moves, and that the Asserts owes one clause and a shift disjunct at the next restructure. The register page is at 3,988 of 4,000 words.

## 6. Over-claim and over-concession tells

110 hits for the listed words were read in their sentences. Most are negated, conditional or attached to formal results. Those that outrun their band:

- **[P-MC1](/positions/arguments-for-mental-causation/#p-mc1) title and [P-MC2](/positions/arguments-for-mental-causation/#p-mc2) Asserts.** "Self-stultification decisively burdens bare-correlation epiphenomenalism"; "the self-stultification argument establishes … that *some* consciousness is report-grounded". `tenets/tenets`: whether the objection bites "depends on whether knowledge of one's experience requires *causal traffic* from experience to belief … The Map accepts this conditionality." The home hubs use the same strong words, so the register transcribes them faithfully; the gap is between the hubs and the tenets page.
- **[P-AC4](/positions/ai-consciousness-scope/#p-ac4), Asserts.** "affirming the *access-workspace signatures* are demonstrated", against its own calibration note that no replication is both independent and refereed.
- **[P-CS7](/positions/consciousness-scope/#p-cs7), Calibration.** "selectivity, provenance included, falls to a conceptual objection", at credence moderate.
- **[P-Q8](/positions/quantum-interface/#p-q8), Asserts.** "indicate that nature does sometimes use quantum mechanisms", where the surviving pillar is described in the entry as unsettled in vivo.
- **[P-MA1](/positions/memory-and-autonoesis/#p-ma1).** "only a zero refutes it" (heading 1, item 5).

No over-concession tell ("no possible", "cannot ever") outruns its entry.

## Length

| File | Positions | Words | Status | Commits since 09-21 | Latest dated note |
|---|---|---|---|---|---|
| `agency-and-will` | 6 | 3426 | hard_warning | 7 | 2026-10-30 |
| `agency-and-will-calibration-history` | — | 1641 | soft_warning | 2 | 2026-11-14 |
| `ai-consciousness-scope` | 4 | 2938 | hard_warning | 9 | 2026-10-15 |
| `ai-consciousness-scope-calibration-history` | — | 1382 | ok | 3 | 2026-12-25 |
| `ai-substrate-verdicts` | 2 | 2068 | soft_warning | 7 | — |
| `ai-substrate-verdicts-calibration-history` | — | 794 | ok | 1 | 2026-11-11 |
| `arguments-for-dualism` | 3 | 2214 | soft_warning | 3 | — |
| `arguments-for-dualism-calibration-history` | — | 824 | ok | 1 | 2026-11-10 |
| `arguments-for-mental-causation` | 4 | 3321 | hard_warning | 2 | 2026-10-08 |
| `consciousness-scope` | 7 | 4423 | **critical** | 5 | 2026-12-19 |
| `finding-level-calibration` | 1 | 1464 | ok | 0 | 2026-09-14 |
| `individuation-and-subjecthood` | 5 | 3988 | hard_warning | 6 | 2026-10-08 |
| `individuation-and-subjecthood-calibration-history` | — | 1360 | ok | 4 | 2026-12-25 |
| `memory-and-autonoesis` | 1 | 2221 | soft_warning | 3 | 2026-12-25 |
| `methodology-and-calibration` | 5 | 3912 | hard_warning | 1 | 2026-09-05 |
| `methodology-and-calibration-history` | — | 1891 | soft_warning | 0 | 2026-09-05 |
| `moral-status` | 2 | 2815 | hard_warning | 4 | — |
| `moral-status-calibration-history` | — | 3682 | hard_warning | 2 | 2026-10-21 |
| `perception-and-the-interface` | 1 | 1601 | soft_warning | 1 | 2026-12-24 |
| `positions` | — | 3820 | hard_warning | 13 | 2026-12-14 |
| `quantum-interface` | 11 | 5997 | **critical** | 11 | 2026-11-26 |
| `quantum-interface-calibration-history` | — | 3995 | hard_warning | 5 | 2026-10-26 |
| `replies-to-rivals` | 4 | 2132 | soft_warning | 4 | 2026-12-25 |
| `subject-census` | 3 | 2494 | soft_warning | 7 | — |
| `subject-census-calibration-history` | — | 2496 | soft_warning | 6 | 2026-11-26 |
| `thought-and-understanding` | 1 | 1702 | soft_warning | 3 | 2026-11-26 |
| `value-in-selection` | 4 | 2499 | soft_warning | 1 | — |
| `value-in-selection-calibration-history` | — | 2498 | soft_warning | 3 | 2026-12-25 |
| `value-in-selection-calibration-history-p-vs2` | — | 2499 | soft_warning | 0 | 2026-09-05 |
| `voids-as-evidence` | 3 | 2484 | soft_warning | 3 | 2026-11-18 |

Two files are critical (`quantum-interface`, `consciousness-scope`; one at the last audit), nine more are at hard_warning, and six sit within 16 words of 2,500. Two critical-adjacent pages (`quantum-interface` and its companion at 3,995) can take no note at all, which is why the [P-Q4](/positions/quantum-interface/#p-q4) and [P-Q7](/positions/quantum-interface/#p-q7) findings are in this report only. Length is now the main thing stopping register corrections from landing.

## Article-layer spillover (outside this audit's edit scope)

- `tenets/tenets` and `arguments/many-worlds-argument` call the indexical objection "decisive against branch-egalitarian readings"; the latter cites [P-I5](/positions/individuation-and-subjecthood/#p-i5), which says "Even there the verdict is a framework boundary, not an in-framework refutation". `topics/dream-consciousness` repeats "decisive" with the same citation.
- `topics/free-will`: "The phenomenology of effort supports this picture—the felt cost of concentration reflects genuine causal engagement." This is the pre-recalibration grade for item (a); the register is ahead of the page.
- `topics/dream-consciousness`: "Lucid dreaming provides direct evidence" for bidirectional interaction, against [P-A4](/positions/agency-and-will/#p-a4) and [P-CS6](/positions/consciousness-scope/#p-cs6).
- `concepts/sentientism` uses Tenet 5 as positive support ("exactly the false parsimony the tenet rejects").
- `apex/contemplative-path` "presses hard on epiphenomenalism" from covariation; `topics/aesthetics-and-consciousness` keeps a "must explain why the systematic correlation" sentence beside its own concession.

These came from the forks' article reads and were spot-checked for the quoted strings only.

## Proposed follow-up tasks

1. **[P-MC4](/positions/arguments-for-mental-causation/#p-mc4): bring the entry to its home article's grade** (positions-evolve update, P2). "which the argument supports" → fits without evidencing; add the epiphenomenalist parallel to the Asserts. The page is at 3,321 words, so the task must first open an `arguments-for-mental-causation-calibration-history` companion and move the dated notes out.
2. **Restructure `quantum-interface` and its companion, then land the [P-Q4](/positions/quantum-interface/#p-q4), [P-Q7](/positions/quantum-interface/#p-q7) and [P-Q3](/positions/quantum-interface/#p-q3) corrections** (positions-evolve update, P2). [P-Q4](/positions/quantum-interface/#p-q4)'s flat decoherence gate against [P-Q1](/positions/quantum-interface/#p-q1)'s "disputed"; [P-Q7](/positions/quantum-interface/#p-q7)'s missing third condition; [P-Q3](/positions/quantum-interface/#p-q3)'s stale status wording. Both files are within reach of or past 4,000 words and can take nothing until split.
3. **[P-D2](/positions/arguments-for-dualism/#p-d2) and the Griffin exception** (positions-evolve update, P2, needs the operator's ruling [P-RR3](/positions/replies-to-rivals/#p-rr3) defers to). Either "selects dualism" becomes "selects interactionism" or [P-D2](/positions/arguments-for-dualism/#p-d2) names the exception.
4. **Agency pass: [P-A1](/positions/agency-and-will/#p-a1) grade gloss and [P-A3](/positions/agency-and-will/#p-a3) Soon clause** (positions-evolve update, P3). Decide whether grade C survives now that the home apex grades the neural data and neuroplasticity as compatibility; drop Soon from [P-A3](/positions/agency-and-will/#p-a3)'s weakeners and add Maoz. Notes go to `agency-and-will-calibration-history`.
5. **Small-lag sweep** (positions-evolve update, P3): the `voids-as-evidence` preamble sentence on [P-V3](/positions/voids-as-evidence/#p-v3); [P-AC1](/positions/ai-consciousness-scope/#p-ac1) and [P-AS1](/positions/ai-substrate-verdicts/#p-as1) "no sites" wording (already recorded in the companion); the [P-I2](/positions/individuation-and-subjecthood/#p-i2) Asserts clause owed from heading 5; the foundational-dependency statement for `replies-to-rivals`; [P-MS2](/positions/moral-status/#p-ms2)'s [P-I1](/positions/individuation-and-subjecthood/#p-i1) → [P-I3](/positions/individuation-and-subjecthood/#p-i3); [P-MA1](/positions/memory-and-autonoesis/#p-ma1)'s "refutes"; [P-TU1](/positions/thought-and-understanding/#p-tu1)'s Lennon; [P-CS2](/positions/consciousness-scope/#p-cs2), [P-CS3](/positions/consciousness-scope/#p-cs3), [P-CS4](/positions/consciousness-scope/#p-cs4), [P-CS7](/positions/consciousness-scope/#p-cs7).

## Not checked

- No primary source or publisher page (Bayne 2023, Saad 2025, Lennon 2023, Stapp 2000, Koch 2026, Kleiner and Ludwig 2024, among others quoted in the register).
- Home articles not opened: [P-I4](/positions/individuation-and-subjecthood/#p-i4)'s six; [P-VS3](/positions/value-in-selection/#p-vs3) and [P-VS4](/positions/value-in-selection/#p-vs4)'s beyond modification dates; the eight [P-PI1](/positions/perception-and-the-interface/#p-pi1) spokes; several [P-Q1](/positions/quantum-interface/#p-q1), [P-Q10](/positions/quantum-interface/#p-q10), [P-Q11](/positions/quantum-interface/#p-q11) and P-AC pages (opened by grep only). The project pages behind [P-M1](/positions/methodology-and-calibration/#p-m1) and [P-M3](/positions/methodology-and-calibration/#p-m3) to [P-M5](/positions/methodology-and-calibration/#p-m5) were not re-read.
- The calibration-history companions were read only where an edit or a lead touched them.
- [P-V3](/positions/voids-as-evidence/#p-v3)'s rejection column and the 592-block veto figure were not re-measured.
- Anchors in `archive/` and `hugo/` were not checked.