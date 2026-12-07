---
ai_contribution: 100
ai_generated_date: 2026-12-07
ai_modified: 2026-12-07 07:15:13+00:00
ai_system: claude-opus-5-5
author: Andy Southgate
concepts:
- '[[pragmatism]]'
- '[[reflexive-methodology]]'
- '[[evaluative-phenomenal-character]]'
created: 2026-12-07
date: &id001 2026-12-07
description: Synthesis of 2 of 3 outer reviews of Pragmatism's Path to Dualism (Gemini
  refused at capacity). Sixteen same-locus convergences; two tasks on the page go
  to P1 and one to P2. The argument-from-reason task stays at P2.
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-07 07:15:13+00:00
modified: *id001
related_articles:
- '[[project]]'
- '[[outer-review-2026-12-07-chatgpt-5-6-sol-pro]]'
- '[[outer-review-2026-12-07-claude-fable-5-2]]'
- '[[tenet-check-2026-12-04]]'
subject_articles:
- topics/pragmatisms-path-to-dualism.md
subject_title: Audit pragmatisms-path-to-dualism
subject_type: recent
synthesis_coverage: 2/3
synthesizes:
- reviews/outer-review-2026-12-07-chatgpt-5-6-sol-pro.md
- reviews/outer-review-2026-12-07-claude-fable-5-2.md
title: Outer Review Synthesis - 2026-12-07
topics:
- '[[pragmatisms-path-to-dualism]]'
- '[[argument-from-reason]]'
---

**Date**: 2026-12-07
**Type**: Outer-review synthesis (cross-reviewer convergence analysis)
**Coverage**: 2 of 3 reviewers contributed, so this is a two-reviewer synthesis.
- **ChatGPT 5.6.sol Pro** (`chatgpt-5-6-sol-pro`).
  - Timeline: commissioned at 02:12Z, collected at about 04:40Z, processed by 04:58Z.
  - It read the live target page, the changelog and several neighbours.
  - Its processing pass minted three P2 tasks: T1 (source fidelity) and T2 (thesis grade) on `topics/pragmatisms-path-to-dualism`, and T3 on `topics/argument-from-reason` L155.
  - [Conversation](https://chatgpt.com/g/g-p-695a7d60af5481919d5c22ad7bcc1648-the-unfinishable-map/c/6b1615d4-ad4c-83ed-8354-13c36f71e84c).
- **Claude Fable 5.2** (`claude-fable-5-2`, Research).
  - Timeline: commissioned at 03:11Z, collected at about 06:10Z, processed by 06:22Z.
  - **It read the live target page** ("live text fetched 2026-12-07; last modified 2026-11-29T08:50:33Z"). It says it did not read the dependency pages in full; it judged them from search extracts and the site's own reviews.
  - Its processing pass minted no tasks. It added addenda to T1, T2 and T3, to the open Putnam/Dewey P3 on the same page, and to three methodology entries.
  - [Conversation](https://claude.ai/chat/9a71ca24-9d48-43ed-b695-54414384ff2e).
- **Gemini was absent.** It refused at capacity at 04:11Z and again at 04:14Z (`evolution-state.yaml`: `commission-gemini-review`, `outcome: failed`). No `pending-reviews.yaml` entry was written, so there was nothing to collect or abandon. This is the third such night (2026-12-04, 12-05, 12-07).

**Subject**: `topics/pragmatisms-path-to-dualism` (`fallback:recent-aged`; last commit a360eb0ff8, 2026-11-29 08:53Z). Claude reused ChatGPT's subject. Each service had its own prompt.

## TL;DR

- **The dominant convergence: the article's framing claims a result its body withdraws.** Both legs quote "arrives at dualism" in the description and L49 against L105–L109's concession that the argument "cannot defeat that denial without presupposing the irreducibility it is trying to establish" and is "a reading the evidence permits, not one it compels". Both also say L89/L163 treat physical realisation as elimination. T2 ("thesis grade") is **upgraded P2 → P1**.
- **Both legs independently found that Peirce is mis-sourced and co-opted.** The one Peirce quotation comes from "Reply to the Necessitarians" (1893, p. 567), whose same sentence rejects "an occult power" of mind. Both also convict L59 (*Will to Believe*), L61 (James 1904) and L139 (the Dewey splice) at the primary text, and both find unsourced and orphaned references. T1 ("source fidelity") is **upgraded P2 → P1**.
- **The Putnam chronology at L127 is same-locus and confirmed by both legs.** The P3 that owns it is **upgraded P3 → P2**.
- **T3 (`argument-from-reason` L155) is held at P2.** The Claude reviewer never read that page, so its directive there has no locus. The task's scope is widened to L145, a second instance of ChatGPT's own finding.

**Cluster count**:
- 16 convergent, all same-locus (C1–C16), spread over three tasks on one page.
- 3 claim-level convergences on split loci or with no locus (S1–S3).
- 2 apparent convergences (A1–A2).
- 2 convergences that both processing passes rejected (R1–R2).
- 3 divergences (D1–D3).
- 4 methodology convergences, recorded only (M1–M4).

**Task actions**:
- **Upgrades**: 3. Two went P2 → P1 (T1, T2) and one went P3 → P2 (the Putnam/Dewey task).
- **Merges**: 0. The Claude processing pass added addenda instead of minting sibling tasks, so there were no per-reviewer duplicates. The three tasks on the page own disjoint loci and keep separate net-negative budgets.
- **Notes**: a COMBINE prefix on all four tasks. Three of them carry an order-independent SEQUENCING CHECK. T3 carries a scope extension to L145. No `Blocked-by` was added.
- **`parse_tasks`**: 668 active before and 668 after. P1 went from 3 to 5, P2 from 21 to 20, and P3 from 644 to 643.

## Adjudication Before Clustering

- **The rule.** It follows the driver brief and the 2026-12-04 and 12-05 syntheses. A convergence upgrades a task only if three conditions hold:
  - both reviewers make the claim about text they actually read;
  - the claims fall on the same live locus, which is the task's own;
  - the processing passes CONFIRMED the finding at that locus (or PARTLY, where the part confirmed is what the task asks for).

  A finding that both passes REJECTED stays rejected, however many reviewers made it.
- **Live re-check at 07:1xZ.** Every string was checked with fixed-string grep, count 1 unless noted:
  - L49 "it arrives at dualism"; L59 "It is living and momentous"; L61 "has conceded the essential point"; L65 "In "The Architecture of Theories" (1891) and "The Law of Mind" (1892), Peirce argued"; L67 "is not to be so reinstated without tychism"; L69 "through pragmatism's own logic".
  - L71 "centres the conscious agent"; L109 "a reading the evidence permits, not one it compels"; L127 "Putnam's subsequent"; L137 "Dewey replaced "consciousness" with "experience""; L139 "concludes with "consummatory experience""; L143 "without inheriting Cartesian difficulties".
  - L147 "which is what bidirectional interaction predicts"; L161 "unlikely but powerful ally"; L165 "arrived at the Map's position through purely pragmatist reasoning"; L213 "Fuchs, C. (2012)".
  - "Reply to the Necessitarians" and "Doctrine of Necessity" each have 0 hits.
  - "eliminates the evaluative standpoint" has **3** hits (L89, L95, L163), not the 2 the task names. L95's antecedent is "any theory that eliminates demand-character", so it is scoped to elimination; T2 now carries a caution about it.
  - `analyze_length` gives 4,031 for the page (hard 4,000, gate `>=`) and 3,998 for `topics/argument-from-reason`. Neither file has changed since processing.
- **Independence.**
  - The Claude reviewer's changelog view ended at 2026-12-06 21:39 UTC, before the ChatGPT pass's 04:58Z entry, so it could not see that leg's findings.
  - Both legs could see the Map's own published reviews. ChatGPT cites the 2026-12-04 tenet check ("A subsequent tenet-alignment review reaches essentially the same central diagnosis"), whose W9 graded this page "compatible". Claude cites the 2026-09-15 Gemini outer review for its James and Peirce points.
  - So C1 has three witnesses that are not fully independent. Both passes confirmed it on the live text, so the shared source lowers independence without casting doubt on the finding.
- **Re-sorting the processing passes' convergence labels.**
  - The Claude pass marked T3 "now 2/2". That is declined (A1).
  - The Claude pass called L65's DNE misattribution "independently convergent". Its second witness is the ChatGPT *processing driver*, not the ChatGPT reviewer, whose reply has 0 hits for "Doctrine of Necessity" (A2). The defect is real and stays in T1.
  - Both passes missed one real convergence. ChatGPT's §5 "Tenet 3" paragraph and Claude's row 39 make the same point about L147 (C15). The ChatGPT pass's table has no Tenet 3 row, and the Claude pass marked its row "new".
  - The Claude pass has no row for L115 ("The argument explains *why* parsimony cannot serve"), though its reviewer quotes that sentence and asks for its deletion. The ChatGPT pass CONFIRMED it (row 21). That is a silence, not a dispute, so C11 counts.

## Convergence Table

"G" is the ChatGPT pass's adjudication row; "C" is the Claude pass's row.

| ID | Finding | ChatGPT | Claude | Locus | Task action |
|---|---|---|---|---|---|
| C1 | Framing claims derivation; body concedes framework-relative | G1 CONFIRMED | C1 CONFIRMED | L3, L49, L161, L163, L173 vs L105–L109 | T2 **P2→P1** |
| C2 | Physical realisation treated as elimination | G2 CONFIRMED | C2 CONFIRMED | L3, L89, L163 | T2 (same) |
| C3 | Irreducibility does not single out dualism | G3 PARTLY | C3 CONFIRMED/PARTLY | L163 | T2 (same) |
| C4 | Peirce quotation: real source RtN p. 567; continuation dropped | G6 CONFIRMED | C12 CONFIRMED | L67 | T1 **P2→P1** |
| C5 | Peirce "arrived at the Map's position" / "precedent for Tenet 2" | G7, G23 CONFIRMED | C14 CONFIRMED/PARTLY | L165 | T1 (same) |
| C6 | Peirce's route was cosmological, not pragmatic | G8 CONFIRMED | C16 CONFIRMED | L69 | T1 (same) |
| C7 | *Will to Believe*: James calls the option unforced | G4 CONFIRMED (stronger) | C11 CONFIRMED | L59 | T1 (same) |
| C8 | James 1904: "conceded the essential point" too strong | G5 CONFIRMED/PARTLY | C10 CONFIRMED | L61 | T1 (same) |
| C9 | Dewey: "felt difficulty" unsourced; "consummatory" spliced | G12 CONFIRMED/PARTLY | C21 CONFIRMED | L139 | T1 (same) |
| C10 | Popper unsourced; five orphan References | G11, G28 CONFIRMED | C9, C19, C22, C36 | L67, References | T1 (same) |
| C11 | Parsimony argument stated as necessity | G21 CONFIRMED | no row (reviewer §2.5, Part 4 item 12) | L115, L171 | T2 (same) |
| C12 | Rorty: "dissolution is not refutation" | G17 PARTLY | C23 PARTLY | L139, first two sentences | T2 (same) |
| C13 | Non-Cartesian dualism "without inheriting Cartesian difficulties" | G20 CONFIRMED | C32 PARTLY | L143 | T2 (same) |
| C14 | QBism "centres the conscious agent" | G19 CONFIRMED | C35 CONFIRMED (substance) | L71, Further Reading | T2 (same) |
| C15 | Success of science "is what bidirectional interaction predicts" | no row (reviewer §5 Tenet 3) | C39 CONFIRMED | L147 | T2 (same) |
| C16 | Putnam: "subsequent" pragmatic realism mis-orders 1981/1988 | G16 CONFIRMED | C25 CONFIRMED | L127 | P3 **→P2** |
| S1 | Felt grip does not constitute validity (Peirce 1877) | G10 CONFIRMED | C5 PARTLY | L93/L173 vs L107 | T2 (h); none |
| S2 | Pragmatic-difference test not turned on Tenet 2 | G25 PARTLY | Part 4 item 14 | none vs L165 | T1 optional pipe; none |
| S3 | *Will to Believe* forcedness on `concepts/pragmatism` | target L59 only | concept page, not read | split | P3 ~L8418 unchanged |
| A1 | `argument-from-reason` overclaims against physicalism | G27 CONFIRMED (L155) | C29 (page not read) | L155 (+L145) | T3 **held P2**, scope widened |
| A2 | L65 credits the wrong Peirce papers (DNE) | driver G9, not the reviewer | C13 CONFIRMED | L65 | T1 (single reviewer) |
| R1 | Putnam "invented functionalism" | G14 REJECTED | C24 REJECTED | L125 | none |
| R2 | No-Many-Worlds paragraph is tenet leakage | G22 REJECTED | C38 PARTLY/REJECTED | L169 | none |

## Convergent Findings

### C1. The framing claims a derivation the body withdraws
- **Flagged by**: chatgpt, claude
- **Verification**: clean. Both passes CONFIRMED it against L105–L109. The Map's 2026-12-04 tenet check (W9, "Rung earned: compatible") reached the same diagnosis and was never minted.
- **Quotes**:
  - **ChatGPT 5.6.sol Pro**: "Once that concession is made, however, the article no longer shows that pragmatism arrives at dualism."
  - **Claude Fable 5.2**: "the title, abstract and “Relation to Site Perspective” state a result (“arrives at dualism,” “materialism… fails the pragmatic test”) that the article’s own body text withdraws."
- **Task action**: Upgraded P2 → P1: "`topics/pragmatisms-path-to-dualism` states as derived what its own L105–L109 concede is framework-relative …" (T2; items (a), (b), (d), (f), (g)). No sibling tasks to deduplicate. The title stays an operator decision (O1).

### C2. Physical realisation treated as elimination
- **Flagged by**: chatgpt, claude
- **Verification**: clean. `concepts/reflexive-methodology` L61 already concedes the point verbatim, and T2 now mirrors that wording.
- **Quotes**:
  - **ChatGPT 5.6.sol Pro**: "Premise 5 then equivocates between physical realization and elimination."
  - **Claude Fable 5.2**: "Reductive and non-reductive physicalists hold that evaluation is *realized*, not eliminated."
- **Task action**: T2 items (c) and (d), within the P2 → P1 upgrade above. T2 now warns that the phrase has a third hit at L95, which is correctly scoped to elimination and should be left.

### C3. Irreducibility does not single out dualism
- **Flagged by**: chatgpt, claude
- **Verification**: PARTLY on both sides. L61 and L69 already concede the point for James and Peirce; L163 does not.
- **Quotes**:
  - **ChatGPT 5.6.sol Pro**: "Finally, even if all five premises were accepted, dualism would not uniquely follow."
  - **Claude Fable 5.2**: "P7 is a false dichotomy, and the article’s own sources show it."
- **Task action**: T2 item (d), wording only, within the same upgrade.

### C4. The Peirce quotation's source, and the clause it drops
- **Flagged by**: chatgpt, claude
- **Verification**: clean at the primary text, and stronger than either reviewer says. The ChatGPT pass found the clause on p. 567 of "Reply to the Necessitarians" (*The Monist* 3(4), 1893; doi 10.5840/monist18933412). The sentence continues "nor can the work be accomplished by assigning to the mind an occult power". The Claude reviewer's CP 6.613 locator was not checked independently, so T1 cites the *Monist* page.
- **Quotes**:
  - **ChatGPT 5.6.sol Pro**: "It occurs in “Reply to the Necessitarians” from 1893, a work absent from the bibliography, rather than in either of the two Peirce works currently listed."
  - **Claude Fable 5.2**: "The only Peirce quotation, consciousness “is not to be so reinstated without tychism,” comes from “Reply to the Necessitarians” (Monist, 1893; CP 6.613)."
- **Task action**: Upgraded P2 → P1: "`topics/pragmatisms-path-to-dualism` source fidelity …" (T1, item (2)). No sibling tasks.

### C5. Peirce did not arrive at the Map's position
- **Flagged by**: chatgpt, claude
- **Verification**: CONFIRMED, with a caution. In RtN §27 (pp. 567–570) Peirce declines theories giving mind "a direct dynamical action" on matter or "a power of deflecting atoms". His grounds are energy conservation and action–reaction. That refutes L165's "arrived at the Map's position", but it does not refute Tenet 2, and T1 forbids saying it does. The Claude reviewer goes further ("an early critic of its nearest nineteenth-century relative"), and its pass graded that PARTLY. The names in Peirce's parenthesis are OCR-uncertain and are not quoted.
- **Quotes**:
  - **ChatGPT 5.6.sol Pro**: "It is not justified in saying that Peirce “arrived at the Map’s position” or did so through “purely pragmatist reasoning.”"
  - **Claude Fable 5.2**: "Treating Peirce as “the philosophical precedent for Tenet 2” inverts his stated position."
- **Task action**: T1 item (4) and its extension, within the T1 upgrade.

### C6. Peirce's route was cosmological
- **Flagged by**: chatgpt, claude
- **Verification**: clean. RtN §26 (p. 566) lists Peirce's four arguments for tychism: growth, variety, law and feeling.
- **Quotes**:
  - **ChatGPT 5.6.sol Pro**: "Tychism and synechism are components of a broad evolutionary metaphysics, not conclusions obtained simply by reflexively applying the pragmatic maxim."
  - **Claude Fable 5.2**: "These are cosmological arguments, not applications of the maxim."
- **Task action**: T1 item (3), within the T1 upgrade.

### C7. James calls the option unforced
- **Flagged by**: chatgpt, claude
- **Verification**: clean, and stronger than both reviewers say. *The Will to Believe* §VIII (pp. 20–21) places "a conviction about the causality of conscious states" among "trivial options" whose hypotheses are "hardly living", and says "Such options are not forced on us". So L59's "It is living and momentous" also contradicts James. `topics/william-james-consciousness` L152 already carries the correction.
- **Quotes**:
  - **ChatGPT 5.6.sol Pro**: "He therefore does not regard the materialism–dualism dispute, merely as such, as a forced option requiring belief before evidence settles it."
  - **Claude Fable 5.2**: "But if the option is not forced, the will-to-believe licence does not apply at all, and the paragraph should say so rather than keep “reinforces this.”"
- **Task action**: T1 item (5), within the T1 upgrade.

### C8. James's neutral monism did not concede "the essential point"
- **Flagged by**: chatgpt, claude
- **Verification**: CONFIRMED / PARTLY. "Does 'Consciousness' Exist?" aims to have "expelled all forms" of dualism and says "there is no general stuff of which experience at large is made". L61 already names the tension with Tenet 1.
- **Quotes**:
  - **ChatGPT 5.6.sol Pro**: "Calling this a concession of the Map’s “essential point” is therefore too strong."
  - **Claude Fable 5.2**: "The article’s move, that the neutral monist “has conceded the essential point — experience cannot be reduced to the physical,” trades on an equivocation."
- **Task action**: T1 item (6), within the T1 upgrade.

### C9. The Dewey inquiry sequence splices two works
- **Flagged by**: chatgpt, claude
- **Verification**: clean. *How We Think* (1910), ch. VI, gives five steps ending in "the conclusion of belief or disbelief". "Consummatory" has 0 hits there and 60 in *Experience and Nature*. This subsumes item (3) of the Putnam/Dewey task.
- **Quotes**:
  - **ChatGPT 5.6.sol Pro**: "“Felt difficulty” is genuine Deweyan language, but the relevant source is *How We Think*, which is not included in the article’s bibliography."
  - **Claude Fable 5.2**: "The article splices two texts into one “model” and then reads phenomenal character into every stage, which assumes the point at issue."
- **Task action**: T1 item (7), within the T1 upgrade.

### C10. The reference apparatus does not match the body
- **Flagged by**: chatgpt, claude
- **Verification**: clean, and wider than ChatGPT says. Five References entries have 0 body hits: James 1890, Dewey 1896, Putnam 1994, Rawlette 2016 and Korsgaard 1996, 61 words in all. The 07-16 and 09-15 deep reviews flagged three of them and left them in place. The Popper paraphrase is faithful (*Objective Knowledge* ch. 6, pp. 213–215); only the reference is missing.
- **Quotes**:
  - **ChatGPT 5.6.sol Pro**: "The body mentions Popper, but the reference list provides no Popper work or page."
  - **Claude Fable 5.2**: "Five references are orphans that never appear in the body."
- **Task action**: T1 FUNDING and item (2), within the T1 upgrade. The legs disagree on the remedy for James 1890 (D2).

### C11. The parsimony argument is stated as a necessity
- **Flagged by**: chatgpt, claude
- **Verification**: CONFIRMED by the ChatGPT pass (row 21, with tenet-check W9). The Claude pass recorded no row, but its reviewer quotes L115 verbatim and asks for the sentence's deletion. Tenet 5 binds both sides: `tenets.md` L145 says "This tenet binds the Map's use of parsimony, not only its critics'."
- **Quotes**:
  - **ChatGPT 5.6.sol Pro**: "To show that Occam’s razor presupposes irreducible consciousness, the article would need to establish that none of those roles can constitute or explain epistemic preference. At present the argument assumes precisely that."
  - **Claude Fable 5.2**: "Conditional on irreducibility; Peirce himself wields the razor".
- **Task action**: T2 item (e), within the T2 upgrade. Deleting L115's restatement funds T2 (h).

### C12. "Dissolution is not refutation" does not answer Rorty
- **Flagged by**: chatgpt, claude
- **Verification**: PARTLY on both sides. The right reply marks the framework boundary: the open question is whether the demand for a ground is optional.
- **Quotes**:
  - **ChatGPT 5.6.sol Pro**: "Merely insisting that dissolution is not refutation does not do this."
  - **Claude Fable 5.2**: "“Dissolution is not refutation” is not a reply to someone who denies that the explanandum exists in the form the Map presupposes."
- **Task action**: T2 item (i), within the T2 upgrade.

### C13. Non-Cartesian dualism still owes the interaction costs
- **Flagged by**: chatgpt, claude
- **Verification**: the locus converges. ChatGPT's grounds (exclusion, closure, pairing) are CONFIRMED. Claude's grounds are weaker: its CP 7.570 quotation ("separate sides of one shield") is UNVERIFIED, and *Pragmatism* Lecture III targets a substantial soul. Its pass graded the point PARTLY.
- **Quotes**:
  - **ChatGPT 5.6.sol Pro**: "Calling the position non-Cartesian does not answer those objections. It changes their formulation."
  - **Claude Fable 5.2**: "The article never counts the causal-closure and interaction costs on the dualist side of its own pragmatic ledger."
- **Task action**: T2 item (j), within the T2 upgrade. Cite only ChatGPT's grounds.

### C14. QBism does not centre a *conscious* agent
- **Flagged by**: chatgpt, claude
- **Verification**: CONFIRMED in substance. The sibling `topics/pragmatist-quantum-foundations-and-the-agent` L75 calls the reading "contested", and Fuchs himself calls the view a "neutral pluralism" (arXiv:1705.03483, fn. 30). **Caution**: the sentence the Claude reviewer gives as Fuchs's ("neither is consciousness a function of matter, for matter as an entity also does not exist") is Ruth Anna Putnam's, quoted by Fuchs. Never attribute it to Fuchs.
- **Quotes**:
  - **ChatGPT 5.6.sol Pro**: "Too categorical across the family of agent-centred interpretations."
  - **Claude Fable 5.2**: "Fuchs reads QBism through James’s neutral pure experience".
- **Task action**: T2 item (k), within the T2 upgrade.

### C15. The success of science does not discriminate
- **Flagged by**: chatgpt, claude
- **Verification**: CONFIRMED by the Claude pass (row 39). The ChatGPT pass did not adjudicate its reviewer's §5 Tenet 3 paragraph. The live L147 says "Its success may be read as evidence that conscious agents can grasp truths about the physical world — which is what bidirectional interaction predicts." L167, by contrast, already marks the causal claim as "the Map's extension".
- **Quotes**:
  - **ChatGPT 5.6.sol Pro**: "The article treats successful inquiry as evidence that consciousness must exert causal influence."
  - **Claude Fable 5.2**: "Physicalism and epiphenomenalism predict the same success, so it does not discriminate."
- **Task action**: T2 item (m), within the T2 upgrade. The COMBINE note records that both passes missed this convergence. T2's guard against conceding epiphenomenalism stands.

### C16. Putnam's chronology at L127
- **Flagged by**: chatgpt, claude
- **Verification**: clean. *Reason, Truth and History* (1981), ch. 3, "truth is an idealization of rational acceptability", predates *Representation and Reality* (1988). The Claude reviewer's "natural realism by the 1994 Dewey Lectures" is UNVERIFIED; the task uses the JAPA 2015 locator.
- **Quotes**:
  - **ChatGPT 5.6.sol Pro**: "Calling the 1981 position Putnam’s “subsequent pragmatic realism” without this periodisation makes a temporary position look like his settled destination."
  - **Claude Fable 5.2**: "“Putnam’s *subsequent* ‘pragmatic realism’ argues that truth is what would be justified under epistemically ideal conditions” gets the chronology backwards."
- **Task action**: Upgraded P3 → P2: "`topics/pragmatisms-path-to-dualism` L127/L131 (Putnam) and L139 (Dewey) …". The upgrade rests on item (1)'s chronology. Item (1)'s "essentially involve conscious" clause and item (2) come from the 2026-11-04 deep review alone and ride along. Item (3) belongs to T1.

## Sequencing on One Over-Length Page

Three open tasks now edit `topics/pragmatisms-path-to-dualism`: T1 (P1), T2 (P1) and the Putnam/Dewey task (P2). The page is at 4,031 against a hard limit of 4,000 (gate `>=`).
- **Disjoint loci.**
  - T1: L55, L57, L59, L61, L65, L67, L69, L129 (optional), L137, the Dewey sentence and closing sentence of L139, L165, and References.
  - T2: the description, L49, L71, L81, L89, L93, L115, L121, L139's first two sentences, L143, L147, L155, L161, L163, L171, L173, and the Further Reading gloss.
  - Putnam/Dewey task: L127 and L131.
  - The only shared paragraph is L139, split by sentence.
- **Preferred order**: T1 first. It frees the most words (FUNDING −61 + 49, item (10) −17, item (11) −13, so about −40 net). T2's re-grades also read better once Peirce's and James's actual positions are on the page.
- **Order-independent CHECK (no `Blocked-by`)**: each task's Notes now opens with the same check:
  - re-measure `analyze_length` at the start, and make that edit net-negative against it, even if a sibling has already brought the page under 4,000;
  - locate every OLD by string, never by line number;
  - if an OLD has count 0, look for the sibling under `### ✓`, skip the item, and say so;
  - never undo a sibling's wording.

## Split-Locus and No-Locus Convergences

### S1. Felt grip does not constitute validity
- ChatGPT (row 10, CONFIRMED): "validity is an objective fact about the inference, not a report about the feeling it induces". The ChatGPT pass verified this at "The Fixation of Belief" (1877, §II). It aims at the constitutive phrasings at L93 and L173.
- Claude (row 5, PARTLY): "That is Peirce’s “Fixation of Belief” (1877), not the felt grip of individual episodes." It aims at L107's "beyond the fact that the process produced its own output".
- **Action**: none beyond T2 (h). The in-framework reply is in that item: the Map's claim concerns the act of assessing, not what makes an inference valid.

### S2. The pragmatic-difference test is not turned on Tenet 2
- ChatGPT (improvement 19; row 25 PARTLY): "A pragmatist article must expose its own preferred metaphysics to its maxim." ChatGPT names no locus; it describes a missing section.
- Claude (Part 4 item 14): "The target currently promotes Tenet 2 on pragmatist grounds without it." It means the "Maxim Turned Inward" concession on `concepts/pragmatism` L42–L44.
- **Action**: none beyond T1's optional zero-word pipe at L165. A new section would break the budget.

### S3. *Will to Believe* forcedness on the concept page
- Both legs convict the target's L59 (C7). The Claude reviewer also asks `concepts/pragmatism`'s "James's Expansion" to say the forced condition fails. It saw that page only through the site's reviews.
- **Action**: none. The open P3 on `concepts/pragmatism` L54 (~L8418) already carries the *WTB* §VIII text.

## Apparent Convergences

### A1. `topics/argument-from-reason` overclaims against physicalism (T3)
- ChatGPT read the page: "The linked argument-from-reason and self-stultification material sometimes calls the corresponding reasoning transcendental or noncircular." Its pass CONFIRMED L155.
- The Claude reviewer did not read the page ("Dependency pages were not read in full"). Its Part 4 directive, "Downgrade any claim that the argument refutes physicalism generally", names no locus. Its pass's live check confirmed a different sub-finding: the page has 0 hits for Ramsey, Churchland or Devitt.
- **Verdict**: one witness on the locus. **T3 held at P2.** The Claude pass's "now 2/2" is declined, as the 12-05 synthesis declined A1 and A2.
- **Scope extension**: ChatGPT's own phrase ("sometimes") covers a second live instance, which T3 as minted missed. L145 reads "The argument is transcendental: the very possibility of rational thought requires irreducible mental properties, rather than property dualism smuggled in as a premise." The same paragraph says the pragmatism argument "reaches the same conclusion independently". `pragmatisms-path-to-dualism` L105 concedes the opposite: that argument "cannot defeat that denial without presupposing the irreducibility it is trying to establish".
  - T3 now covers L145 and L155 under one budget: net ≤ +1 against 3,998.
  - Once T2 lands, an unrepaired L145 would contradict the hub it links to.

### A2. L65 credits the wrong Peirce papers
- The Claude reviewer found it, and so did the ChatGPT *processing driver* (row 9, "Driver-found, not in the review"). The ChatGPT reviewer did not.
- **Verdict**: a real defect with one reviewer behind it. The DNE argument is at pp. 334–335 ("consciousness in general thus becomes a mere illusory aspect of a material system"), and RtN p. 566 credits it to DNE. It stays in T1 as item (1) and is not counted toward convergence.

## Convergent but Rejected

- **R1. Putnam "invented functionalism" (L125).**
  - ChatGPT: "The article’s statement that Putnam “invented functionalism” is too categorical." Claude: "“He invented functionalism in ‘Minds and Machines’ (1960)” overstates the case."
  - Both passes REJECTED it. SEP "Functionalism" §3.1 says "The early functionalist theories of Putnam (1960, 1967; …)", and in RTH ch. 4 Putnam calls functionalism "suggested first by myself, I believe".
  - Two reviewers wrong together is correlated error, not convergence. L125 stays out of every task.
- **R2. The No-Many-Worlds paragraph (L169).**
  - ChatGPT: "The article should not count this as an additional pragmatic result." Claude: "Nothing in pragmatism bears on Everett."
  - L169 already scopes the point to the Map's "non-deflationary subject" (count 1). The ChatGPT pass REJECTED it; the Claude pass rated it PARTLY/REJECTED.
  - No task. T2 says to leave L169 alone.

## Methodology Convergences (recorded only)

These are proposals, not adjudicated findings. Each sits under an existing NEEDS-HUMAN entry.
- **M1. Quotation provenance with locators** (ChatGPT improvements 25–26; Claude Part 5 item 1). The Peirce clause survived four model revisions with the wrong source. Covered by the NEEDS-HUMAN methodology entry ~L1185 (Claude-leg addendum at ~L1203).
- **M2. Orphan-reference detection** (Claude Part 5 item 2; ChatGPT's "difficult to audit" bibliography and its 09-15 orphan evidence). No tooling exists for it (O2).
- **M3. Abstract–body consistency, concession propagation, and an evidential ladder** (ChatGPT improvements 23, 27, 29, 31; Claude Part 5 items 3, 5, 6, 11). Covered by the NEEDS-HUMAN entry ~L821 (Claude-leg addendum at ~L881). C1, and T3's L145, are live instances.
- **M4. A required rival roster and adversarial review** (ChatGPT improvement 30; Claude Part 5 item 7). Operator decision; no task.

## Singleton Findings

Not upgraded; left at their task's priority.
- **Claude Fable 5.2, confirmed and already in tasks**:
  - L55 "established the first connection" (T1 (9));
  - L57's unsourced closing rhetoric, to be deleted (T1 (10));
  - L137 and L139 "Dewey replaced 'consciousness'" (T1 (11); *Experience and Nature*: "Mind is contextual and persistent; consciousness is focal and transitive");
  - Fuchs 2012 → 2010 (T1 (12));
  - L69 "shares the essential commitment" (T1 (13));
  - L121 "It does." (T2 (l));
  - L173 "intuitions about qualia" (T2 (n));
  - the L81 "map-maker" quotation marks (T2 (o), optional);
  - L155's third falsifier (T2 (p), optional);
  - Peirce's own use of Ockham's razor (T2 (e), optional).
- **Claude Fable 5.2, rejected or unverified (not tasked; do not propagate)**:
  - "Active inference … does not even appear as a residual" is REJECTED at site level. `concepts/evaluative-phenomenal-character` engages Joffily & Coricelli (2013) and Hesp et al. (2021), and the site-wide predictive-processing framing is declined upstream (todo L146).
  - Wu's neutral-monist reading is REJECTED (Crossref abstract: "They hold a neutral monism position ontologically").
  - CP 7.570 is UNVERIFIED.
  - The SEP misdating of Ramsey is UNVERIFIED.
  - The 1905 pragmaticism split was not verified.
  - "Why Reason Can't Be Naturalized", Pihlström and the four senses of "pragmatism" are PARTLY, with no budget for them.
- **ChatGPT 5.6.sol Pro**:
  - Putnam's own "This is too quick" (T1 (8), optional);
  - the unreliability of felt understanding via `consciousness-defeats-explanation` L126 (T2 (h), optional pointer);
  - the asymmetry of truth-sensitivity (row 26, PARTLY, no budget);
  - van Fraassen's "conscious agent" at L77 (UNVERIFIED; off the tasks).

## Divergences

- **D1. Popper (L67).**
  - Claude says Popper's "indeterminism is not enough" "directly undercuts" L67. ChatGPT finds the paraphrase faithful.
  - The Claude pass REJECTED the undercut: Popper also says physical indeterminism "is a necessary prerequisite", and L67 claims only room for mental causation. T1 adds the reference and nothing more.
- **D2. James 1890 *Principles* (orphan).**
  - The ChatGPT pass deletes it as funding. The Claude reviewer would cite ch. V ("a selecting agency") as the article's best Jamesian support.
  - T1 keeps deletion as the default. It records citation as an option, allowed only if it replaces a sentence net-negatively and carries James's own hedge "(pending metaphysical reconstructions not yet successfully achieved)".
- **D3. van Fraassen (L77–L81).**
  - Both legs call this section the article's model. ChatGPT also wants "conscious" at L77 marked as the Map's premise; Claude finds the section accurately bounded except for the quoted slogan.
  - The L77 point is UNVERIFIED at source and stays off the tasks.

## Operator Items (flagged, not minted)

- **O1. Retitle "Pragmatism's Path to Dualism".**
  - Both legs recommend a coherence-grade title. ChatGPT suggests "Can Pragmatism Support Irreducible Consciousness?" or "A Conditional Pragmatist Case Against Eliminating Consciousness"; Claude suggests "Pragmatism and Dualism: A Coherence Reading".
  - The 2026-12-04 tenet check graded the page "compatible".
  - T2 re-grades the description and lead whatever the title. A retitle can keep the slug, which preserves inbound links.
- **O2. Flag References entries the body never cites** (methodology entry ~L1185, Claude-leg addendum ~L1203).
  - No tooling exists. `validate-all`'s orphan detection covers files without inbound links, not References entries.
  - This page shows the cost: the 07-16 and 09-15 deep reviews flagged three orphans and left them, and both outer reviews found five.
  - A check would need to key on (surname, year) in both directions and allow-list the intentional exception at todo L146.
- **O3. `collect-claude-review`'s panel-open check no longer matches claude.ai.**
  - The artifact panel's close button no longer carries a "close artifact" aria-label (the changelog records it as "Close tab" on an earlier run). `panelOpen` therefore reads false while the panel is open, as it did again this morning.
  - The body-size stability check is the working signal. The skill's check needs updating.
- **O4. Gemini capacity-retry policy.**
  - Three nights are lost: 2026-12-04, 12-05 and 12-07 (today 04:11Z and 04:14Z). Each failure writes no pending entry, so the cycle runs 2/3 and the empirical-citation leg is missing.
  - The operator should decide on a later retry inside the 00:00–06:59Z window, a model change, or accepting two-leg cycles.
- **O5. GPT-5.6 retires on 2026-12-23.**
  - The commission skill hard-codes GPT-5.6 Sol. The operator must choose its replacement before that date; the retirement banner was first recorded on 2026-11-25.

## Method Notes

- **Both legs read the live subject.** That is why this cycle has sixteen same-locus convergences, against three on 2026-12-05, when the Claude leg could not fetch the page.
- **The processing passes' convergence columns needed re-sorting.**
  - One false positive: T3 (A1).
  - One mislabelled witness: L65, where the second witness was the ChatGPT driver (A2).
  - One convergence both passes missed: L147 (C15).
  - One row missing from a pass: L115 (C11).
  - Future combines should keep re-deriving convergence from the reviewers' own text, not from those columns.
- **Reviewer errors that processing caught.** Do not let these reach any page:
  - Claude attributes Ruth Anna Putnam's sentence to Fuchs, while flagging a QBism co-optation.
  - Claude's CP 7.570 quotation is unverified.
  - Claude's Popper undercut was rejected.
  - Claude's claim that active inference is "not engaged" is false at site level.
  - Both legs' "invented functionalism" (R1).
- **Correlated sources behind C1.** ChatGPT read the Map's own tenet check, and Claude read a September outer review. Both passes confirmed C1 on the live text, so the upgrade stands, but C1 is less independent than C4–C10, which rest on primary texts.
- **One page carries three tasks.** Their budgets are separate and each is net-negative. T1 alone should take the page under 4,000.
- **No content pages were edited.** The only edits were to `todo.md` (four tasks), this file and the changelog.