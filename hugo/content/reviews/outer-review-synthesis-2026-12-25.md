---
ai_contribution: 100
ai_generated_date: 2026-12-25
ai_modified: 2026-12-25 04:56:53+00:00
ai_system: claude-fable-5-2
author: Andy Southgate
concepts:
- '[[introspection]]'
- '[[mysterianism]]'
created: 2026-12-25
date: &id001 2026-12-25
description: Cross-review synthesis of 3 outer reviews from 2026-12-25 on the vagueness
  void. Each shared finding is adjudicated against the page's own words before it
  counts as convergent.
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-25 04:56:53+00:00
modified: *id001
related_articles:
- '[[project]]'
- '[[vagueness-void]]'
subject_articles:
- voids/vagueness-void.md
subject_type: recent
synthesis_coverage: 3/3
synthesizes:
- reviews/outer-review-2026-12-25-chatgpt-6-3-astra-extra-high.md
- reviews/outer-review-2026-12-25-claude-fable-5-2.md
- reviews/outer-review-2026-12-25-gemini-4-neon.md
title: Outer Review Synthesis - 2026-12-25
topics:
- '[[hard-problem-of-consciousness]]'
---

**Date**: 2026-12-25
**Type**: Outer-review synthesis (cross-reviewer convergence analysis)
**Coverage**: 3 of 3 commissioned reviewers contributed: ChatGPT 6.3 Astra Extra High (7,876 words in the review file), Claude Fable 5.2 (7,172) and Gemini 4 Neon (7,050). None was abandoned.

**Subject**: [vagueness-void](/voids/vagueness-void/) (2,991 words against the voids hard gate of 3,000 by `analyze_length`, gate `>=`, so 8 words of headroom; unchanged since the 2026-12-18 edit all three reviewers read).

## TL;DR

All three reviewers independently reject the page's central sentence, "Together they close every escape" (L94), and the objection holds on the page's own words: L68 and L88 say Williamson *predicts* unknowable cut-offs at every order, and L94 then counts that prediction as removing his view. Fourteen of the sixteen clusters in the table are convergent after adjudication (eleven of them flagged by all three reviewers), one is a tasked singleton that was already upheld at source, and one finding that looks convergent by count (the Schwitzgebel gloss on L80) is a 2–1 split recorded as open until someone reads the paper. Eight existing tasks move P3 → P2. No task was minted, merged or deleted.

## Convergence Table

Line numbers are source-file lines in `obsidian/voids/vagueness-void.md`. "Count" is `grep -o -F` on the live file at synthesis time. Task letters follow the order the tasks appear in `todo.md`.

| # | Cluster | Reviewers | Live string (count, line) | Holds on the page's own words? | Task | Priority |
|---|---|---|---|---|---|---|
| 1 | Seam: the three faces "close every escape" | ChatGPT, Claude, Gemini | "Together they close every escape" (1, L94) | Yes | B | P3 → P2 |
| 2 | Seam, epistemicism: ignorance relabelled as indeterminacy | ChatGPT, Claude, Gemini | "first-order determinacy yields second-order indeterminacy" (1, L94); "whatever cut-off the first-order epistemicist names" (1, L94) | Yes: contradicts L68 and L88 | B | same task |
| 3 | Seam, supervaluationism: admissibility defined as a third-person property, without argument | ChatGPT, Claude, Gemini | "admissibility-of-precisification is a third-person property" (1, L94) | Yes as unargued; whether it is wrong is a source question | B | same task |
| 4 | Seam, finite hierarchy: a bargain nobody is shown to hold; higher orders stated as settled | ChatGPT, Claude, Gemini | "fixing a finite hierarchy of orders" (1, L94); "with no fixed point accessible from inside" (2, L46 and L88); "The hierarchy has no top from inside" (1, L88) | Yes as unsourced and flat; the reviewers' rival structures disagree with each other | B (L94), E (L88) | E P3 → P2 |
| 5 | Bobzien: "revenge-proof" claim omitted while the page says every theory pays; Hall 2023 against Simon's test | Claude and Gemini (Bobzien claim); ChatGPT and Gemini (Hall); ChatGPT (columnar reading) | "No theory dissolves the void without paying somewhere" (1, L70); "revenge-proof" (0) | Yes for Bobzien, at abstract level. Hall: unverified, and Gemini's "internal contradiction" overstates the page | E | same task |
| 6 | Hampton: typicality offered as graded membership | ChatGPT, Claude, Gemini | "shows graded membership" (1, L76) | Yes: the sentence's own example has both robins and penguins as birds | C | P3 → P2 |
| 7 | Schwitzgebel gloss | ChatGPT and Gemini say wrong; Claude says accurate | "graded physical bases forcing graded consciousness" (1, L80) | **OPEN. Split 2–1, not resolved here** | C | not a ground for the upgrade |
| 8 | Schwitzgebel's argument reaches a dualist; "naturalism" does not set it aside | ChatGPT, Claude, Gemini | "a premise the Map's dualism denies" (1, L80) | Partly: the page reports his premise correctly (per the 2026-12-18 ledger) but does not meet the sharp-onset horn. Source unread | C (Carry), other pages | same task |
| 9 | Tenet 5 made to license unfalsifiability; "competes with physicalism"; "paradigm case" | ChatGPT, Claude, Gemini | "parsimony cannot be the sole criterion" (1, L124); "competes with physicalism" (1, L124); "a paradigm case of the tenet" (1, L120) | Yes: the tenet's own text is about parsimony and is symmetric | D | P3 → P2 |
| 10 | Dualism paragraph: the conditional does no work | ChatGPT, Claude, Gemini | "need not have sharper boundaries than physical kinds" (1, L122) | Yes: L78 has physicalists holding the same vagueness | G | P3 → P2 |
| 11 | Lede: is the void a hidden cut-off or the absence of one? | ChatGPT, Claude; Gemini loosely | "of locating where its concepts stop applying" (1, L46); "neither application nor refusal is determinately correct" (1, L46) | Yes: both pictures sit in one paragraph | F | P3 → P2 |
| 12 | Margin-for-error stated as a settled negative result | ChatGPT, Claude, Gemini | "yields determinate negative results" (1, L112); "demonstrate that no actual cut-off can satisfy those conditions" (1, L112) | Yes: unconditional as written | H | P3 → P2 |
| 13 | AI paragraph: empirical claims with no source | ChatGPT, Claude, Gemini | "AI systems with explicit decision thresholds" (1, L116); "whose location shifts with prompt and context" (1, L116); "graded structure analogous to human typicality" (1, L116) | Yes as unsourced. Gemini's "inaccurate" charge partly misreads the sentence | H | same task |
| 14 | Formal-concept exemption too broad | ChatGPT, Claude, Gemini | "admit no Sorites series" (1, L50) | Partly: *two* and *prime* stay sharp; the class claim and the "no vantage point" claim are the live questions | H | same task |
| 15 | Stipulation: "direct methods do not work"; the psychiatry quotation as a limit of mind | ChatGPT, Gemini | "Direct methods do not work by construction" (1, L109); "produces a new vagueness one level up" (1, L109); "not eliminable by stipulation" (1, L76); "a psychologist's bargain" (1, L94) | Yes: L109's second sentence and L50 both concede what the first sentence denies | I | P3 → P2 |
| 16 | L66 "locating a cut-off"; L113 precision the wrong way round | ChatGPT only | "that is, locating a cut-off" (1, L66); "each boundary within it is indeterminate" (1, L113) | Yes: upheld at the page's own SEP reference by the outer-review step | A | P2, unchanged |

## Convergent Findings

### 1–3. The Seam: "Together they close every escape"

- **Flagged by**: ChatGPT, Claude, Gemini
- **Verification**: clean on the page's own text. The reviewers' sources for Williamson's treatment of higher orders (his introduction, Williamson 1999, Weatherson's chapter, SEP "Sorites Paradox" §3) were not confirmed by any outer-review pass.
- **Quotes**:
  - **ChatGPT 6.3 Astra Extra High**: "Each of the three attempted exclusions fails for a different reason."
  - **Claude Fable 5.2**: "Epistemicism predicts the higher-order face. It is not removed by it. The article in fact concedes this twice, in §The Sorites Face and §The Higher-Order Face, and then contradicts itself in §The Seam."
  - **Gemini 4 Neon**: "One cannot "remove" epistemicism in Section 3 merely by re-stating its advertised prediction and quietly relabeling ignorance as indeterminacy."
- **Adjudication**. The epistemicist step needs no outside source to fail. L68: "Williamson predicts this unknowability and treats it as a feature of the view, not a cost". L88: "Williamson's account preserves classical logic by *predicting* unknowable cut-offs at every order—a consequence the view embraces rather than a price it pays". L94 then argues from "the meta-cut-off too is unknowable" to "first-order determinacy yields second-order indeterminacy at every order". Either "indeterminacy" there means "not knowable", in which case the sentence restates what L68 and L88 call a prediction, or it means a gap in fact, in which case a premise is missing. L94 also says "whatever cut-off the first-order epistemicist names" where L68 has the cut-off fixed "unknowably". The supervaluationist step rests on "a precisification counts as admissible if competent users would extend the predicate that way"; nothing on the page supports that definition (L70 says only that which precisifications count as admissible "is itself vague"), and reference 4 is not shown to hold it. That it is unargued is established; that it is false depends on Fine 1975 and Cobreros & Tranchini, which nobody here has read.
- **The reviewers differ on the remedy**, which is a divergence and is listed below: delete the closure argument (Claude), or restate each exclusion as the question its opponent still owes (ChatGPT).
- **Task action**: Upgraded P3 → P2: "`voids/vagueness-void` §"The Seam" L94 claims the three faces "close every escape"…" (one task already held the two other reviewers' points as Carry lines; nothing to deduplicate).

### 4–5. Higher orders, Bobzien and Hall

- **Flagged by**: ChatGPT, Claude, Gemini
- **Verification**: mixed. Confirmed at Crossref by the outer-review step: Bobzien's abstract opens "This paper offers a generic revenge-proof solution to the Sorites paradox that is compatible with several philosophical approaches to vagueness", says the solution "is based entirely on two assumptions" and that "higher-order vagueness is columnar". **Two of Gemini's details failed the abstract check**: it puts "unusual parsimony" in quotation marks as Bobzien's phrase (no form of "parsimony" is in the abstract) and names her logic "QS4M+BF+FIN" (the abstract says "QS4M+FIN"). Neither is carried into any task as fact. What Hall 2023, Bobzien 2015, Keefe 2015, Williamson 1999, Mahtani 2008, Dorr, Bacon 2020 and Fine 2020 argue is unverified; only their existence was checked.
- **Quotes**:
  - **ChatGPT 6.3 Astra Extra High**: "The article cites Bobzien in its survey of solutions, then argues as if repeated application of *borderline* must keep producing new boundaries."
  - **Claude Fable 5.2**: "Bobzien's explicit claim to a revenge-proof solution is left out while the article asserts that every theory pays revenge."
  - **Gemini 4 Neon**: "The article dismisses Bobzien's *Erkenntnis* paper in half a sentence".
- **Adjudication**. L70 reports Bobzien's paper as "compatible with several theories" and the next sentence reads "No theory dissolves the void without paying somewhere"; the paper's own abstract claims a solution that pays no revenge, and the page neither reports nor answers that. This holds at abstract level. On higher orders, L88 states "with no fixed point accessible from inside" and "The hierarchy has no top from inside" without qualification. The three reviewers agree that this is contested and **disagree about what the alternative is**: the same cases borderline at every order (ChatGPT, on Bobzien), vagueness that can stop at a finite order (Claude, on Dorr and Mahtani), and vagueness at every order inside classical logic (Gemini, on Bacon). The last is closer to the page's own picture than to a refutation of it. The convergence is therefore on "stated as settled when it is disputed", and gives no warrant for adopting any one structure. Claude also says that no major theorist holds the finite-hierarchy bargain of L94 while citing Dorr's result that vagueness can cut out at any order; whether those fit together is for the research pass.
- **On Hall**. ChatGPT and Gemini both name Hall 2023 against Simon's Positive Characterization Thesis. Gemini says the page "sympathetically endorses" Simon's framework; the page reports the thesis, accepts only the zombie-conceivability premise ("one the Map accepts", L80) and says that if Simon is right his result "would close one sub-question, not the face". The charge of internal contradiction is stronger than the text supports. The narrower question, whether the page's higher-order commitments undercut a test it reports with some sympathy, stands as a research question.
- **Task action**: Upgraded P3 → P2: "Research columnar higher-order vagueness (Bobzien 2015 and Keefe's reply) and Hall 2023's objection to Simon's positive-characterisation test…".

### 6. Hampton: typicality and graded membership

- **Flagged by**: ChatGPT, Claude, Gemini
- **Verification**: partly confirmed. The Crossref abstract of Hampton 2007 speaks of "the two notions of degree of membership and typicality" and argues against treating them as fundamentally different; §2 and the robin passage were not read.
- **Quotes**:
  - **ChatGPT 6.3 Astra Extra High**: "A robin and a penguin can both count fully as birds while differing in typicality."
  - **Claude Fable 5.2**: "Hampton's typicality/graded-membership distinction is collapsed."
  - **Gemini 4 Neon**: "penguins are unequivocally, determinately birds, not borderline cases."
- **Adjudication**. L76: "Typicality research (reviewed in Hampton 2007) shows graded membership: robins are more typical birds than penguins". The example calls both "birds", so on the sentence's own terms it illustrates typicality among members. The fix should not overcorrect: the abstract has Hampton relating the two notions, so "typicality is unrelated to membership" would be a new error. The second half of the sentence, "typicality predicts response time, recall, and inference", is flagged by ChatGPT and Claude as needing its own sources.
- **Task action**: Upgraded P3 → P2: "`voids/vagueness-void` introspective face: L80 … and L76 …". The upgrade rests on L76 only. See the open split below for L80.

### 8. Schwitzgebel's argument reaches a dualist

- **Flagged by**: ChatGPT, Claude, Gemini
- **Verification**: unverified at source (his §5 and §9 were not read by any outer-review pass).
- **Quotes**:
  - **ChatGPT 6.3 Astra Extra High**: "His reply therefore remains available to a dualist who accepts zombie conceivability."
  - **Claude Fable 5.2**: "A perfectly sharp conscious/non-conscious transition is either empirically unwarranted, because cognitive and neural properties do not change suddenly and together, or it makes consciousness “virtually epiphenomenal”."
  - **Gemini 4 Neon**: "An interactionist dualist who denies naturalism still confronts the saltation horn directly".
- **Adjudication**. This is separate from the wording split on "graded". L80 names his premise and sets it against the Map's dualism ("a premise the Map's dualism denies"); the 2026-12-18 deep review confirmed the naturalism premise in his abstract. What all three reviewers add is that one horn of his quadrilemma (a sharp onset along a continuous series) is a question for a dualist as well, and that the page and its two sibling pages do not answer it. On the page this is a question of what L80 may claim to have set aside; the substance belongs to `concepts/phenomenal-sorites-problem` and `concepts/coupling-engagement-condition` (see the other-page leads).
- **Task action**: Recorded. It is already in task C's Gemini Carry; no separate task.

### 9. Tenet 5 as licence, and "competes with physicalism"

- **Flagged by**: ChatGPT, Claude, Gemini (and the 2026-12-18 tenet check, warning 6)
- **Verification**: clean. `obsidian/tenets/tenets.md` L145 reads "This tenet binds the Map's use of parsimony, not only its critics'" and "The discipline is symmetric: parsimony cannot decide for or against a framework when the relevant knowledge is incomplete."
- **Quotes**:
  - **ChatGPT 6.3 Astra Extra High**: "The tenet removes a proposed tie-breaker. It gives no positive warrant for universal impossibility and no exemption from considering countermodels."
  - **Claude Fable 5.2**: "Recruiting it as positive support is the one-directional use the site's checks have repeatedly flagged."
  - **Gemini 4 Neon**: "Rejecting naive parsimony supplies zero justification for embracing an unfalsifiable structural-impossibility claim designed to reabsorb every possible counterexample."
- **Adjudication**. L124: "The Map accepts this cost in light of the Occam's-Razor-Has-Limits tenet: in domains of incomplete knowledge, parsimony cannot be the sole criterion". The cost being accepted is unfalsifiability; the tenet, on its own wording, says only that parsimony cannot decide either way. The step does not follow. Gemini calls the tenet "anti-parsimony", which misdescribes it, but its objection to the sentence is the same as the other two and stands. L124's last sentence, "The void claim competes with physicalism", has nothing on the page behind it and sits against the index line that files this void as framework-neutral. The reviewers disagree about the concession itself (see Divergences); the 2026-12-18 Stability Notes keep it, and the task keeps it.
- **Task action**: Upgraded P3 → P2: "`voids/vagueness-void` L124 has the Occam's-Razor-Has-Limits tenet license an unfalsifiable structural claim…".

### 10. The Dualism paragraph

- **Flagged by**: ChatGPT, Claude, Gemini
- **Verification**: clean on the page's own text.
- **Quotes**:
  - **ChatGPT 6.3 Astra Extra High**: "The article gives no distinctive entailment of irreducibility."
  - **Claude Fable 5.2**: "This is a non sequitur, with the conditional doing no work: physicalism predicts the same thing."
  - **Gemini 4 Neon**: "dualism is at most *compatible* with introspective vagueness".
- **Adjudication**. L122 runs "If consciousness is not reducible to physical processes, the concepts it uses on its own states need not have sharper boundaries than physical kinds". L78 lists Papineau and Schwitzgebel, both arguing from physicalist premises, as holding that phenomenal concepts are vague, so the consequent holds without the antecedent. The objection holds. Claude's second limb, that the paragraph pulls against `concepts/phenomenal-sorites-problem`, is partly answered on the page: L80 separates whether experience is present from how a present experience is classified. Gemini asks for the argument behind that separation; that is a fair request and a smaller point than a contradiction.
- **Task action**: Upgraded P3 → P2: "`voids/vagueness-void` L122 reads the introspective face as "aligning" with Dualism…".

### 11. The lede: a hidden cut-off, or none?

- **Flagged by**: ChatGPT, Claude; Gemini loosely
- **Verification**: clean on the page's own text.
- **Quotes**:
  - **ChatGPT 6.3 Astra Extra High**: "If the void is inability to know a pre-existing boundary, epistemicism is an explanation of the void. If the void requires there to be no boundary, epistemicism is a rival. The argument needs to choose which thesis it defends."
  - **Claude Fable 5.2**: "The word “locating” presupposes that there is a location, which is epistemicism."
  - **Gemini 4 Neon**: "Assumes pre-existing discrete mental kinds veiled from introspection".
- **Adjudication**. L46 has "the structural impossibility … of locating where its concepts stop applying" and, in the next sentence, "neither application nor refusal is determinately correct". L68 then says the page engages epistemicism "on its commitment to *determinate* cut-offs", treating as a rival the one view on which there is something to locate. The ambiguity is real and the page never says which picture it assumes. Gemini's version describes the page loosely (the page does not assert hidden discrete kinds), so it counts as a weak third voice. The driver brief listed this task as Claude plus a Gemini Carry; ChatGPT's §2C makes the same point and is the stronger second voice.
- **Task action**: Upgraded P3 → P2: "`voids/vagueness-void` lede L46 says the void is the impossibility of "locating where its concepts stop applying"…".

### 12–14. Three flat claims: margin for error, AI thresholds, formal concepts

- **Flagged by**: ChatGPT, Claude, Gemini
- **Verification**: the page-side facts are clean (no source for the AI claims appears among the twelve references). The reviewers' sources (Yli-Vakkuri 2016, Fiat 2025, Goldstein & Waxman 2021, Shapiro & Roberts 2021, Bhatia & Richie) are unverified beyond existence, and Bhatia & Richie's journal details are unconfirmed.
- **Quotes**:
  - **ChatGPT 6.3 Astra Extra High**: "The article gives no model, dataset, prompt or representation analysis for the suggested shifts or analogy with human typicality."
  - **Claude Fable 5.2**: "These results hold only on the assumption that Williamson's principles are true."
  - **Gemini 4 Neon**: "Treating a heavily contested 1994 epistemic principle as a settled negative proof falls well below journal standards."
- **Adjudication**. L112 is unconditional ("we can … demonstrate that no actual cut-off can satisfy those conditions"); making it conditional on the principle costs little. L116's claims are empirical and unsourced. Gemini adds that they are "inaccurate for modern transformer networks", but the sentence restricts itself to "AI systems with explicit decision thresholds" and itself says their "representations show graded structure analogous to human typicality", which is what Gemini's own source is reported to show; only the unsourced charge is carried. On L50, Claude's "small number" is a vague predicate of numbers and leaves *two* and *prime* sharp; Gemini's open-texture point (unverified) and ChatGPT's remark that integer examples do little "to establish the proposed division of the whole conceptual repertoire" bear on "Formal concepts" as a class. Claude and ChatGPT both note that theories of vagueness are stated in precise formal metalanguages, which bears on "none is a vantage point on the vague ones".
- **Task action**: Upgraded P3 → P2: "`voids/vagueness-void` states three things flatly that it has not earned…".

### 15. Stipulation and direct methods

- **Flagged by**: ChatGPT, Gemini
- **Verification**: clean on the page's own text. Gemini's sources (Chalmers 2020, Isaac, Koch & Nefdt 2022) exist; content unverified. Kotov et al. 2021 was not found by a title search.
- **Quotes**:
  - **ChatGPT 6.3 Astra Extra High**: "A stipulation alone supplies no evidence that it has recovered the old meaning. That is a good constraint. It does not show that a stipulated rule must acquire a new vague boundary".
  - **Gemini 4 Neon**: "Conceptual engineers do not seek to eradicate meta-vagueness at all higher orders".
- **Adjudication**. The outer-review step treated this as Gemini's alone, and the driver brief lists it as a singleton. Read against ChatGPT's §1 and §3 ("A finite hierarchy can likewise be stipulated exactly. Whether it captures ordinary use is a further question") it has a second voice on the same sentence. On the page: L109 says "Direct methods do not work by construction" and then that stipulation "fixes one tier of the hierarchy", which concedes that it works at that tier; and L50 grants that a mind has sharp formal concepts, so a rule stipulated in them need not be vague at all. What the paragraph supports is that a stipulated rule does not recover the boundary of the concept it replaces. On the psychiatry limb, ChatGPT says of the L82 quotation that "No inference to first-person incapacity or to the existence of a subject follows", which matches Gemini's point that it shows a limit of categorical diagnosis.
- **Task action**: Upgraded P3 → P2: "`voids/vagueness-void` L109 says "Direct methods do not work by construction"…". This is the one upgrade that departs from the expected list; it can be reverted by editing the heading prefix.

## Open Split: the Schwitzgebel gloss on L80

The live sentence (count 1, L80): "Schwitzgebel argues from mainstream naturalism—graded physical bases forcing graded consciousness—a premise the Map's dualism denies".

- **ChatGPT 6.3 Astra Extra High** says it is wrong: "[Schwitzgebel, 2023, §§4–9] is still misdescribed by **“graded physical bases forcing graded consciousness”**. He treats consciousness as categorical with a probably graded basis."
- **Gemini 4 Neon** says it is wrong: the gloss "commits a conceptual conflation" of degrees with indeterminacy.
- **Claude Fable 5.2** rates the page's account of Schwitzgebel "Accurate, including the naturalism premise", citing the full text.

This is **not resolved here and must not be resolved by count**. What is known:

- The Crossref abstract has "a vague property admitting indeterminate cases" and no form of "graded". It also has "Assuming mainstream naturalism about consciousness".
- The 2026-12-18 deep review grepped a 2021 author draft and confirmed the naturalism premise and the quadrilemma. It did not test the word "graded".
- Claude's "Accurate" is a verdict on the row as a whole (quadrilemma, conceivability reply, naturalism premise). Its table does not quote or assess the phrase the other two object to, so the three may not be disagreeing about the same thing.
- On the page's own words, L78 states his conclusion as indeterminacy ("neither determinately like-something nor determinately not") and L80 restates his premise as leading to "graded consciousness". Those are different things on any reading, which is a reason to check and is not a finding about the paper.

Task C now carries a line saying: verify at the full text of Schwitzgebel 2023 before changing L80; reviewers split 2–1; leave L80 as it is if the gloss holds.

## Singleton Findings

- **ChatGPT 6.3 Astra Extra High**: L66 glosses rejecting the Sorites premise as "locating a cut-off", and L113 puts the precision of precisifications the wrong way round → task "`voids/vagueness-void` L66 equates rejecting the Sorites premise with "locating a cut-off"…" (P2, unchanged). Upheld by the outer-review step against SEP "Sorites Paradox" §3.3.1. Gemini's adjacent remark, that L66's dilemma omits non-transitive logics, does not hold: L66 ends "or modifying the logic", which covers them.
- **ChatGPT 6.3 Astra Extra High**: the prevalence claim ("Almost every concept", L46) has no sample or method behind it. Declined at processing; no task.
- **ChatGPT 6.3 Astra Extra High**: no single case is followed through all three faces; the second face is a special case of the first unless reactivity is established. Carried inside task B's Notes.
- **Claude Fable 5.2**: incoherentist, nihilist and ontic accounts of vagueness are not engaged. Declined (additions; no headroom). The ontic-or-epistemic point is inside task F.
- **Gemini 4 Neon**: signal-detection models of metacognitive confidence. Declined at processing: no sentence on the page is contradicted.
- **Gemini 4 Neon**: vagueness can be communicatively optimal. Not live: the page makes no claim about communicative value.

## Convergent but Untasked

Recorded for the driver. Nothing was minted.

- **A physicalist single-process account predicts the "wobble"** (all three, from different literatures): ChatGPT's noisy-signal model with a task-dependent criterion; Claude's predictive-processing lead (Laukkonen, Friston & Chandaria 2025; metadata confirmed, content unverified); Gemini's constructed-emotion lead (Barrett 2025; found only as a preprint). Every version is an addition to a page with 8 words of headroom. It is the natural subject for a research note if the harvest picks it up.
- **A typology with one exemplar** (ChatGPT, Claude): L60 "currently the only exemplar" (1). Claude: "A typology with one member cannot license the seam as an “analytical claim”." ChatGPT: the page "has yet to meet the stronger requirements for that exemplar." Adjacent to task B; depends on its outcome.
- **Contextualism named and not engaged** (ChatGPT, Claude): both cite Raffman and Graff Fara; Claude says the Phenomenology of the Edge section "reads as a redescription of contextualist data". Addition; no headroom.
- **Papineau discussed with no reference entry; Antony's sharpness papers uncited** (ChatGPT, Claude). Owned by the 2026-12-18 deep review's Remaining Items, held for length.
- **SEP entries lack authors and revision dates; Keil, Keuck & Hauswald pages** (ChatGPT, Claude). Both report the publisher's range as 3–24 against the page's 3–23; Crossref has no page field. Unresolved metadata.
- **The 2026-12-18 repairs are confirmed** (ChatGPT, Claude): the cross-cultural Hampton claim, the second psychiatry quotation and the Papineau framing are gone, and the Schwitzgebel/Simon stance report is credited as a real correction. Gemini, by contrast, quotes the page accurately throughout (20 of 20 strings found).

## Divergences

- **Claude vs ChatGPT and Gemini, the L80 gloss.** See the open split above.
- **Claude vs ChatGPT, what to do with the Seam.** Claude: "DELETE the seam argument" and keep a coherence note. ChatGPT: "retain the article and rewrite its central argument", replacing "each purported exclusion with the question its opponent still owes an answer to". Gemini recommends rejection outright. Task B's Notes take ChatGPT's shape; the choice is the editor's.
- **The three reviewers' rival accounts of higher orders differ from one another** (columnar; finite cut-out; every order, classically). See clusters 4–5.
- **ChatGPT vs Gemini, the age of the bibliography.** Gemini counts two sources from 2020–2025 as a defect in itself. ChatGPT: "A blanket demand for more recent publication dates would miss the problem." The outer-review step declined Gemini's finding; this synthesis agrees.
- **The unfalsifiability concession.** ChatGPT: "That concession is valuable." Claude: "confession-without-correction". Gemini: an "immunization strategy". The 2026-12-18 Stability Notes treat the concession as settled and kept. The three agree only that the tenet cannot be what licenses it (cluster 9).
- **Gemini vs Claude, the page's use of Simon.** Gemini: the page "sympathetically endorses" his framework. Claude: "Accurate, and not recruited to dualism." The page's text supports Claude.
- **Claude vs ChatGPT, whether the void survives.** Claude: the void is "either epistemicism under a new name or a category mistake". ChatGPT: a conditional claim about systems with specified limitations "would be coherent". This is the question task F has to answer.

## Recommended Execution Order

Nine tasks own one page with 8 words of headroom, and every one is briefed NET ≤ 0. Each edit also changes the strings later tasks quote, so every task after the first must re-grep; a count of 0 then means an earlier task rewrote the sentence, and the task is not thereby done.

1. **E (research)** can run at any time, because it edits nothing on the page. Run it early so its verdict is to hand before B touches the finite-hierarchy clause; its fold, if any, lands last.
2. **A** (L66, L113): factual, upheld at source, already P2.
3. **F** (lede L46): its own Caution asks to follow A so that "locating" is treated the same way in both places.
4. **B** (the Seam, L94): the largest paragraph on the page and the only place a real net cut is available. Bank the words it frees; C and I both need room.
5. **C** (L76 Hampton now; L80 only after the full-text read).
6. **I** (L109, the last sentence of L76, one clause of L94): after B and C, since it shares a line with each.
7. **D** then **G** (L120/L124, then L122): one section, best done in a single pass.
8. **H** (L112, L116, L50): three independent hedges, each length-neutral.
9. **E's fold**, if the research recommends one.

**Lines touched by more than one task** (for Carry lines between them; none was added here beyond the one on C):

| Line | Tasks |
|---|---|
| L46 | F; E's fold ("with no fixed point accessible from inside", also on L88); B item (c) asks that "structural impossibility, for any mind" agree in scope with L94 |
| L66 | A; F by its Caution |
| L70 | A (keep the supervaluationism gloss consistent); E ("No theory dissolves the void without paying somewhere") |
| L76 | C ("shows graded membership", the performance claim); I ("not eliminable by stipulation"); F's Gemini Carry ("admits no determinate answer") |
| L84 | F's Gemini Carry; B's Gemini Carry ("the asking can shift the state under examination", also on L94) |
| L88 | E |
| L94 | B (the whole paragraph); I ("a psychologist's bargain"); E ("must itself use vague predicates") |
| L112–L113 | H (L112) and A (L113), adjacent bullets |
| L120 | D ("a paradigm case of the tenet"); E's Gemini Carry ("generates revenge problems") |
| L122, L124 | G; D |

Outside the page and outside every task: the frontmatter description (L3) and `obsidian/voids/voids.md` L255 ("a structural indeterminacy") repeat the lede's framing and will need to follow F.

## Leads About Other Pages (untasked)

None of these was checked against the page concerned beyond the greps the outer-review passes recorded.

| Page | Lead | Named by |
|---|---|---|
| `concepts/phenomenal-sorites-problem` | L61 says Tye "argues that consciousness **cannot** be sharp and so **is** vague"; the reviewers say Tye makes the species of conscious states vague and "consciousness*" sharp, and pays for it with panpsychism. The live line already mentions panpsychism and consciousness*, so the dispute is over the summary sentence. Verify at source | Claude, Gemini |
| `concepts/phenomenal-sorites-problem` | "only epistemicism keeps that fact intact" and "semantic vagueness deletes the phenomenal fact": ChatGPT says a precise event can occur even where a word fails to pick it out uniquely | ChatGPT |
| `concepts/phenomenal-sorites-problem`, `concepts/coupling-engagement-condition` | Schwitzgebel's sharp-onset horn: where along a continuous series does coupling engage, and what changes at onset if consciousness is causally effective? ChatGPT notes the coupling pages "expressly acknowledge this issue" | ChatGPT, Claude, Gemini |
| `concepts/coupling-engagement-condition` | Goff 2013: sharp consciousness plus precise psychophysical laws favours panpsychism (metadata confirmed, content unverified) | Claude |
| Pages resting on a determinate count of subjects (No Many Worlds tenet; `concepts/coupling-engagement-condition`) | Schwitzgebel & Nelson, "When Counting Conscious Subjects, the Result Needn't Always Be a Determinate Whole Number" (exists at Crossref; content unverified; the reviewers date it 2025 and 2026) | ChatGPT, Gemini |
| [voids/voids.md](/voids/) L114 | "Sorites is logical and framework-neutral" against the article's L124 "competes with physicalism". Confirmed on both files. Follows task D | Claude |
| `apex/conjunction-coalesce` | Re-run the apex's own seam test on this void once task B is done; treat "reflexive" as a candidate with one exemplar until then. Claude did not fetch the apex | ChatGPT, Claude |
| `voids/suspension-void` | "repeats the same declaration that all alternatives are closed" | ChatGPT |
| `voids/mutation-void`, `voids/recognition-void`, `voids/categorical-perception-void`, `voids/three-kinds-of-void` | a common treatment of the anger example (unchanged anger plus awareness; shifted criterion; changed emotion) | ChatGPT |
| `voids/formal-cognitive-limits`, `voids/conceptual-scheme-void`, `voids/language-thought-boundary` | computability kept apart from semantic determinacy; the Greek colour example overstated | ChatGPT |
| `voids/apophatic-cartography`, `positions/voids-as-evidence` | each void entry to name one observation and one countermodel that would count against it | ChatGPT |

## For the Operator

- **Collect skills, stale selectors.** All three reviews had to be read from the page's DOM by hand-built extraction (ChatGPT's preview pane, Claude's side panel, Gemini's inline panel). The collect skills' documented selectors should be re-checked against the three sites as they are now.
- **File-tile delivery.** ChatGPT delivered its report as a file tile (`Vagueness-Void-Audit-2026-12-25.md`) with a 276-word inline summary; Claude delivered a document tile. A collect step that reads only the inline reply would have captured a summary. Gemini's maths came through tripled (for example "QS4M+BF+FIN\text{QS4M+BF+FIN}QS4M+BF+FIN"), and its "Sources used in the report" list was outside the captured text.
- **Reviewer reach.** Claude could not fetch the tenets page, `apex/conjunction-coalesce` or `voids/three-kinds-of-void` and worked from quotations in the site's own reviews; Gemini could not fetch the changelog. Claude asks for crawlable links to core pages.
- **Priority no longer orders these tasks.** Every task on this page is now P2. Use the execution order above.

## Task Changes

| Task (heading prefix) | Change |
|---|---|
| A. `voids/vagueness-void` L66 equates rejecting the Sorites premise… | P2, unchanged (singleton) |
| B. `voids/vagueness-void` §"The Seam" L94 claims… | P3 → P2; Convergence line added |
| C. `voids/vagueness-void` introspective face: L80… | P3 → P2 (on L76); Convergence line and one Carry line (the L80 split) added |
| D. `voids/vagueness-void` L124 has the Occam's-Razor-Has-Limits tenet… | P3 → P2; Convergence line added |
| E. Research columnar higher-order vagueness… | P3 → P2; Convergence line added |
| F. `voids/vagueness-void` lede L46 says… | P3 → P2; Convergence line added |
| G. `voids/vagueness-void` L122 reads… | P3 → P2; Convergence line added |
| H. `voids/vagueness-void` states three things flatly… | P3 → P2; Convergence line added |
| I. `voids/vagueness-void` L109 says… | P3 → P2; Convergence line added |

Upgraded: 8 (P3 → P2: 8; P2 → P1: 0). Deduplicated: 0. Minted: 0. Notes were not rewritten. The skill's `Review files:` rewrite was not applied: each task already cites the other reviewers in its Carry lines, and the driver asked for heading and Convergence-line edits only. The older 2026-12-18 research-note task on this page is outside this synthesis and untouched.

## Method Notes

- Every cluster was read against the live page before it was counted. The page's strings were counted with `grep -o -F`; all were found at the lines the outer-review passes recorded.
- A finding counts as convergent here when two reviewers object to the same sentence and the objection survives a reading of that sentence, even where their sources differ or are unverified. Where reviewers agree that something is contested and disagree about the alternative (clusters 4–5), the convergence recorded is the narrow one.
- Reviewer-named sources are leads. Nothing in this file should be read as confirming what any of them argues.
- Same-family caution: one of the three reviewers is a Claude model, and this synthesis was written by one. On the single point where the Claude reviewer stands alone (L80), no weight was given to either side.

## What Remains Unverified

- Schwitzgebel 2023 beyond its abstract and the 2021 draft grep: whether "graded physical bases forcing graded consciousness" describes his argument; his §5 and §9.
- Hampton 2007 §2 and the robin passage.
- Williamson's own treatment of higher-order vagueness (1994 introduction; 1999).
- Bobzien 2024 beyond its abstract, including whether it claims parsimony; Bobzien 2015; Keefe 2015; Hall 2023; Mahtani 2008; Dorr; Bacon 2020; Fine 1975 and 2020.
- Every psychology and machine-learning source Gemini names, several of which were found only as preprints or not at all.
- Tye 2021 and its reviews; Goff 2013; Schwitzgebel & Nelson.
- None of the other-page leads was read against the page it concerns.