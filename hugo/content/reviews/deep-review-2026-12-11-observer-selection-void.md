---
ai_contribution: 100
ai_generated_date: 2026-12-11
ai_modified: 2026-12-11 21:53:03+00:00
ai_system: claude-opus-5-5
author: null
concepts: []
created: 2026-12-11
date: &id001 2026-12-11
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-11 21:53:03+00:00
modified: *id001
related_articles: []
title: Deep Review - The Observer-Selection Void
topics: []
---

**Date**: 2026-12-11
**Article**: [The Observer-Selection Void](/voids/observer-selection-void/)
**Previous review**: Never deep-reviewed. Prior dedicated review: [pessimistic 2026-12-05](/reviews/pessimistic-2026-12-05-observer-selection-void/), whose Priority items 1–4 (plus its off-list Issue 7) were applied by refine 54e666dcab.
**Context**: Driver-selected (cycle deep-review slot; void quote-fidelity campaign, case 58). Every quotation and attributed claim was checked at a primary text where one was reachable. The pass also folds in the open P3 on this page (L91 "Saad and Elga show…", L79 "something fishy is going on", and the 12-08 Schwarz addendum).

## Length

- Before: 2,990 words (`analyze_length`; voids soft 2,000 / hard 3,000; gate `>=`; headroom 9).
- After: 2,989 (net −1). Measured on a scratch copy before the live edit, then re-measured live.

## Pessimistic Analysis Summary

### Critical Issues Found (4)

- **L91, "Saad and Elga show that physicalist-leaning epistemologists must make that dependency explicit"** (P3 item 1). Elga 2025 lists "Some may doubt that randomly-generated entities are conscious at all." as one line of resistance at the argument's first step. He then says "Having flagged these lines of resistance, I would like to set them aside for the moment." He shows nothing about what epistemologists must do. This misattributes a claim to Elga. **Fixed**: "and Saad makes that dependency explicit for Boltzmann brains." Saad's abstract says the consequences "follow only given certain philosophical assumptions" and appeals to "phenomenal externalism about the physical basis of consciousness". The doubtful label "physicalist-leaning" is gone. Elga's note survives at L59, where it is reported accurately. −4 words.
- **L79, "Elga describes the stable response to Boltzmann brains as being confident that "something fishy is going on""** (P3 item 2). The string appears five times in the published *PPR* text, all in §4, the Labelscramble test case. §5 (Boltzmann) has "Some fishy hypothesis or other is true, but I am unsure which one". Even that holds only under one pattern of assumptions: indifference true, very strong cosmological evidence, and rival fishy hypotheses confirmed comparably. Under other patterns Elga's stable outcome is different (confident that the universe is small; or, implausibly, confident that one is a Boltzmann brain). The old wording took the quote from the wrong case and called a conditional verdict "the" stable response. **Fixed**: "Under one set of Elga's Boltzmann-brain assumptions, you should think "Some fishy hypothesis or other is true, but I am unsure which one"." −1.
- **L59, Saad's "putatively" dropped**: "the unacceptable consequences of Boltzmann-brain cosmologies "follow only given…"" asserts, in the page's own voice, the unacceptability that Saad's abstract marks "putatively". This also sat badly with the same sentence's "makes the proliferation benign". **Fixed**: "the putatively unacceptable consequences". +1.
- **L59, the circle had Standish's direction backwards, and its last clause misdescribed his evidence.** The paragraph opened "Standish (2013) runs the inference from class to distribution" but closed "in Standish's direction the cosmology decides the theory of consciousness". That is an internal contradiction. Standish's abstract and arXiv text reason "By considering empirical distribution functions defined over animal life on Earth" to "the vast bulk of animal life is unlikely to be conscious", so his direction is distribution → class and involves no cosmology. **Fixed**, word-neutral: "from distribution to class"; "the observed population decides who is conscious".

### Medium Issues Found (8)

- **L39, "carries a reductio its own defenders accept as one"** (pessimistic Issue 10, off-list; REAL). Defenders bite the bullet; they do not concede a reductio. Bostrom 2002 p. 89 says "A small but significant minority think it is obviously right", and its n. 1 lists Leslie and Carter among DA's "distinguished supporters". Neal 2006 p. 3 says "Leslie (1996), Carter (2004), and some others accept the Doomsday Argument as valid". **Fixed** (0): "carries a reductio its own defenders must swallow". This now matches L49 ("escape each other's reductio by accepting their own") and the voids index wording.
- **L79, "Every textbook case manufactures the void by removing memory"** (Issue 8, off-list; REAL). Doomsday, the Presumptuous Philosopher, fine-tuning and Boltzmann brains, all on this page, involve no memory removal. **Fixed** (0): "The amnesia cases manufacture the void by removing memory". This restores the research note's scope (Sleeping Beauty, the driver, Shangri La).
- **L85, the AI test bed** (Issue 9, off-list; REAL in part). Two problems. (a) "nobody knows the reference class or the base rates; for a deployed model someone outside it does" says outsiders know *the reference class*. The class is a choice; the research note said the developer knows "roughly how often a given prompt type comes from evaluation". (b) Evaluation-versus-deployment uncertainty is within-world, and scoring credences across worlds would presuppose which frequency counts, which is the Sleeping Beauty dispute itself. So the case is no test bed for the rule face. **Fixed** (0): "nobody knows the base rates; for a deployed model someone outside it knows them for a chosen class" and "a possible test bed for within-world self-location". Also "a literal Sleeping Beauty" → "a near-literal Sleeping Beauty" (0; no coin-dependent count of wakings).
- **L69, "The physicists' own resolution is to make the void a parameter"** (Issue 11, off-list; REAL as over-generalisation). Carroll, a physicist quoted two paragraphs up, takes instability as the resolution. In arXiv §5.2 he works inside Hartle–Srednicki's xerographic framing but calls the distribution concentrated on ordinary observers "cheating" and keeps the Boltzmann-brain problem "completely intact" under FNC. "The physicists' own" therefore misdescribes a split field. **Fixed** (−4): "Other physicists make the void a parameter." I did not write "which Carroll rejects": he accepts the parameterisation and rejects one choice of the parameter.
- **L51, "neither claims she lacks any non-self-locating fact"**: read literally this is false, since Beauty lacks the coin outcome, an uncentred fact. The intended point is the agreement Lewis records: "(6) Beauty gains no new uncentred evidence, relevant to HEADS versus TAILS". Elga likewise says the belief change "is not the result of your receiving new information". **Fixed** (0): "neither claims she learns any non-self-locating fact".
- **L93, Tenet 5 widened** (pessimistic Issue 13). The page said "the tenet's claim that simplicity- and indifference-shaped principles are methodological choices". `tenets.md` L145 concerns parsimony only. **Fixed** (−1): "All three extend the tenet's point about parsimony: such principles are methodological choices rather than guarantees of truth…"
- **L95, the comparative burden left out the Map's own debt** (pessimistic Counterarguments §1). Any one-world law with outcome statistics still owes the chance–credence bridge (the Principal Principle). **Fixed** (+9): "…and Everettianism's self-locating route does, though one-world statistics still owe a bridge to credence." This concedes ground and claims nothing for the Map.
- **P3 addendum (3), L89 "would need the updating rule no one has"**: examined and **NOT applied**. Schwarz 2015 (AAM, umsu.de `fission-update3.pdf`, read raw) shows that uncentred conditioning drives credence towards Everett "no matter what outcomes you observe. That does not seem rational." It also shows that shifted conditioning with branch-weight transition probabilities makes "branch weights behave just like objective chance". He states no verdict on a one-world inference. He also writes: "My proposal does not solve the confirmation-theoretic challenge to the Everett interpretation". The research note's +6 wording, "the rules on offer refuse it (Schwarz 2015)", would credit him with a reconstruction he does not state. His survey also does not cover SSA, SIA or FNC, so "rules on offer" overreaches. The live sentence is not false: the page's own claim is that no accepted rule exists. The note's version would cost +21 with the reference against 9 words of headroom. Left as is.

### Counterarguments Considered

- **Eliminative materialist (Bostrom's criteria are functional)**: answered by the 12-05 narrowing ("presupposes subjecthood without reducing to it"); L91 already grants the functionalist a criterion. Stable.
- **Dennett (void as sociology)**: the "reductio … accept as one" overstatement is fixed. The rest is bedrock.
- **Tegmark (the Map's "law" has no stated form)**: L95 already says the difference is "neither evidence for the Map nor a dissolution of the void". Bedrock.
- **Deutsch (Principal Principle debt)**: conceded in L95 (above).
- **Popper (the test bed assumes its norm)**: L85 has been rescoped to within-world.
- **Nagarjuna (the reified "this observer")**: bedrock. `tenets.md` L121 already records the Madhyamaka route as a framework boundary.

### Reasoning-mode classification (editor-internal)

- Engagement with Bostrom (class membership): Mode Three. His physicalistic reading is reported as the rival ("The Map reports that stance rather than enlisting him against it"), with no claim to refute it.
- Engagement with Everettian self-locating derivations (Sebens–Carroll): Mode Two, kept to the void's general difficulty. Circularity is deferred to the sibling page. Wilson's pro-Everett confirmation verdict is conceded.
- Engagement with Carroll / Hartle–Srednicki / Elga / Dogramaci–Schoenfield: expository, with no refutation claimed. The instability face is labelled unexplored.
- No label leakage.

### Publisher-of-record ledger (§2.4)

Crossref author fields were printed for all 19 DOIs, and every one matches the References list. Arntzenius, Frank; Bostrom, Nick (×2); Carroll, Sean M.; Dieks, Dennis; Dogramaci, Sinan; Schoenfield, Miriam; Elga, A.; Elga, Adam; Groisman, Berry; Hartle, James B.; Srednicki, Mark; Isaacs, Yoaav; Hawthorne, John; Sanford Russell, Jeffrey; Kotzen, Matthew; Lewis, D.; Piccione, Michele; Rubinstein, Ariel; Saad, Bradford; Sebens, Charles T.; Carroll, Sean M.; Standish, Russell K.; Wilson, Alastair. Volumes, issues, pages and years match. Saad 2025 *Analytic Philosophy* 66(4): 594–621 (issued online 2024-06-16, print 2025-12). Elga 2025 *PPR* 111(1): 127–136.

- Arntzenius 2003 — real-correct. Raw (JSTOR scan, joelvelasco.net). "five puzzles"; "spreading out and shifting"; Shangri La "does not involve self-locating degrees of belief"; "None of this has anything to do with self-locating beliefs". [verified-raw]
- Bostrom 2002 — real-correct. Raw (anthropic-principle.com PDF; page heads match the Routledge pagination). SSA p. 57 and "preliminary formulation" ✓; p. 71 "A rock cannot bet and cannot be wrong", "does not have a soul or a mind", "Can a severely mentally disabled person bet? Could you have found your­self as such a person?" ✓; p. 90 "Brandon Carter was first, but did not publish on the issue. John Leslie gets the credit for being the first to clearly enunciate it in print (Leslie 1989)" ✓; p. 124 (ch. 7) Presumptuous Philosopher, an experiment "completely unnecessary", "about a trillion times more like­ly" ✓; p. 136 (ch. 8) "This example was given a physicalistic reformulation, showing that the observers' disagreement does not imply some mysterious irreducible role for the observers' consciousness" ✓. Issue 12 is NOT real: p. 134 generalises it himself, "This shows that anthropic reasoning can be understood in a physicalistic framework", in a section titled "indexical facts—no conflict with physicalism". L91 stands. [verified-raw]
- Bostrom 2003 — real-correct. Raw (simulation-argument.com). "bland indifference principle"; "prescribes indifference only between hypotheses about which observer you are, when you have no information about which of these observers you are"; "that, in fact, a computer running a suitable program would be conscious"; DA "rests on a much stronger and more controversial premiss" (supports L61) ✓. [verified-raw]
- Carroll 2020 (arXiv 1702.00850) — real-correct. Raw. "cognitively unstable: they cannot simultaneously be true and justifiably believed" ✓. "cannot be swept under the rug by a choice of probability distributions over observers" ✓, though its subject in the source is "their existence" (fluctuations into locally identical observers). The page's "the problem" is a fair gloss of the preceding "the real problem is with fluctuations…", so it is left. §5.2 checked for L69. [verified-raw]
- Dieks 1992 — real-correct (Crossref: PQ 42(166): 78). The text was not obtained. Bostrom 2002 p. 122 n. 11: "Something like using SIA as an objection against DA was first done—albeit not very transparently—by Dennis Dieks in 1992 … That SIA and DA exactly cancel each other was first showed by Kopf et al. in 1994." The page cites the originator of the objection, which is acceptable. Exact cancellation is Kopf, Krtouš and Page 1994, noted for any future expansion. [secondary-raw]
- Dogramaci & Schoenfield 2025 — real-correct. Crossref abstract "even if your total empirical evidence confirms…" ✓ [abstract]. Their denial of indifference rests on Elga n. 13 (raw, below).
- Elga 2000 — real-correct. Raw (author's site). "Second answer: 1/3"; "It is not the result of your receiving new information". [verified-raw]
- Elga 2025 — real-correct. Raw: published *PPR* PDF via Wayback 20250809 (doi 10.1111/phpr.70014, open access). "contested statistical rule or principle of indifference" ✓; "is an illusion" ✓; "a corresponding model suggests that the same goes for" ✓; "Some may doubt that randomly-generated entities are conscious at all." ✓; n. 13 "Responses to the Boltzmann brain problem that favor this route include Dogramaci (2020) and Dogramaci and Schoenfield (forthcoming)", where the route is "to deny (in an extreme way) the relevant principle of indifference" ✓; "let us consider what happens either way" ✓ (L67's "whether or not a principle of indifference holds"); §5 "Some fishy hypothesis or other is true, but I am unsure which one" ✓. L59, L67 and reference 8 (fixed 11-05) were re-verified and not touched. [verified-raw]
- Groisman 2008 — real-correct. Raw (arXiv 0806.1316) and abstract: "beliefs in two different propositions". [verified-raw]
- Hartle & Srednicki 2007 — real-correct. Raw (arXiv 0704.2630): "selection fallacy that we are randomly chosen from a class of objects by some physical process"; "such assumptions should be made explicit". [verified-raw]
- Isaacs, Hawthorne & Sanford Russell 2022 — real-correct. Abstract: "two theorems"; "any updating rule that satisfies a few reasonable conditions will have the same feature"; "(at least in a suitably idealized setting)". "On every leading approach" slightly firms up "leading approaches … agree", but the theorem's "any updating rule" covers it; left. [abstract]
- Kotzen 2020 — real-correct. Abstract quote ✓; the abstract also argues against Hartle–Srednicki's conclusion. [abstract]
- Lewis 2001 — real-correct. Raw (course copy): "I disagree, and argue that P(HEADS) = P(TAILS) = 1/2"; "(6) Beauty gains no new uncentred evidence, relevant to HEADS versus TAILS". [verified-raw]
- Neal 2006 — real-correct. Raw (arXiv v1): abstract "usually produces the same results as assuming both SSA and SIA, with a sufficiently broad reference class"; p. 9 "it does not require any notion of a reference class" ✓. The 12-05 fix holds. [verified-raw]
- Needham et al. 2025 — real-correct. Raw (arXiv v3): authors ✓; "Frontier models clearly demonstrate above-random evaluation awareness … but do not yet surpass our simple human baseline" ✓; no "self-locating" or "Sleeping Beauty" in the paper (the "Anthropic" hits are the company) ✓. [verified-raw]
- Piccione & Rubinstein 1997 (synthesis) — real-correct. Raw (arielrubinstein.org/papers/54.pdf). "no consensus resolution" is now VERIFIED; on 12-05 it was unverified: "Despite all that has been said we are still confused about its resolution"; "the suggestions by different eminent scholars are far from coinciding"; "There is less of a consensus about the next step". The two ways of reasoning (follow the initial decision vs "maximizing the expected payoff given the belief") ✓. [verified-raw]
- Saad 2025 — real-correct. Abstract: "the putatively unacceptable consequences of this prediction follow only given certain philosophical assumptions" (the "putatively" is now restored); "phenomenal externalism about the physical basis of consciousness"; "psychophysical fine‐tuning problem" ✓. [abstract]
- Sebens & Carroll 2018 — real-correct. Raw (arXiv 1405.7577v3): "self-locating uncertainty" ✓; §3.1 "The Epistemic Separability Principle" ✓. [verified-raw]
- Standish 2013 — real-correct. Raw (arXiv 0802.4121) and abstract: "finding oneself a member of a particular reference class of conscious beings" ✓; "empirical distribution functions defined over animal life on Earth" (this grounds the L59 direction fix). [verified-raw]
- Wilson 2014 — real-correct. Raw: Birmingham AAM via Wayback (pure-oai, 20260501). "can endorse Bayesian confirmation theory without qualification" ✓; "the analogy between SB and confirmation in EQM breaks down in a crucial way" ✓. The 12-05 fix holds. [verified-raw]
- Schwarz 2015 (not cited on the page; checked for P3 item 3) — Crossref BJPS 66(3): 659–682 ✓; AAM read raw (see above).

**Quote ledger**: 31 quoted strings on the page (including the new Elga one). 26 are [verified-raw] and 5 are [abstract]: Isaacs ×1, Saad ×2, Kotzen ×1, Dogramaci–Schoenfield ×1. None is [unverified]. No superlative claims needing a currency check ("current record", "largest" and the like are absent). Inline ↔ References: no orphans either way. Leslie and Carter are named via Bostrom p. 90 and are not separate cites.

**Cited-author stance**: Bostrom: physicalism-compatible, reported as such. Saad: his strategy uses phenomenal externalism, and the page no longer labels his metaphysics. Elga, Kotzen, Dogramaci–Schoenfield and Carroll: none is presented as endorsing the Map. Standish: bracketed by venue. Needham et al.: the anthropic reading is marked as the Map's.

### Tenet checks

- Tenet 4: no Born-rule-recovery or cross-branch premise (grep "Born-rule": only L95's "the Born-rule question becomes a question about a law"; "cross-branch": 0). The tenet rests on the indexical objection, as `tenets.md` L117/L145 require.
- Tenet 5: no parsimony appeal on either side, and the L93 widening is repaired.
- No epiphenomenalism concession.
- The instability face stays labelled unexplored, which keeps the void honest about live dissolutions.
- Style: no "This is not X. It is Y."; no "load-bearing". Pronoun and next-sentence checks were done after each replacement ("which ties it to" → the void; "It leaves the class face untouched" → the test bed; "That is evidence the Map's question is unavoidable" → Saad's explicit dependency; "That is a difference in which questions…" → the L95 comparison).

## Optimistic Analysis Summary

### Strengths Preserved
- The lead opens on the agreement region before any reductio, with the measured edge at L45.
- It refuses to turn the indexical objection into a credence argument (L41, L89), which is the page's best calibration.
- It reports Bostrom's physicalism "rather than enlisting him against it"; it brackets Standish by venue; it marks the Needham reading as the Map's.
- It answers the tenet-generated question honestly, and its Dualism paragraph ("aggravated by the void, not supported … no evidence for the Map's answer") follows the Hardline Empiricist's pattern.
- It has two outside witnesses (economics, formal epistemology), showing the face is formal rather than parochial.

### Enhancements Made
- The L95 concession (a chance–credence bridge) makes the Tenet 4 comparison fair.
- L85 now offers a test bed it can actually support (within-world self-location).

### Cross-links Added
- None (no headroom). Every wikilink target on the page resolves (each slug checked by `find`), including `chain-of-thought-as-verbal-protocol#evaluation-awareness` (`{#evaluation-awareness}` at its L76).

## Remaining Items

- Expansion lead, no headroom: Elga 2025 n. 11 says his dissolution "is not neutral on the contested question of how to update self-locating probabilities, since the discussion below implicitly assumes an update rule in the spirit of the 'Self-Sampling Assumption'". That puts the instability face's best dissolution downstream of the rule face, which would sharpen "The Seam" (L73). A good one-clause addition for any future pass that frees words.
- Optional, low: L81 "where nothing internal to probability theory can" could read "…can settle membership" (+2), since the sentence is about the class face. It was left because context already scopes it.
- Optional, low: L61 "occluded in the territory-axis sense: the input the rule needs lies behind another void" uses dependence as a third sense of "occluded". `three-kinds-of-void` L87/L91 tolerate it ("inescapable conditioning of the only available channel"). Left.
- P3 addendum (4) (Libet) does not belong to this page. The "L151 … Libet's 1983 experiments" addendum (todo ~L3638) sits under the preceding P3 for `topics/attention-and-the-consciousness-interface`. This page has 135 lines and no Libet mention.

## Stability Notes

- MWI defenders will find the page's refusal to give Everettian probability a free pass unsatisfying, and physicalists will reject the class face's dualist reading. Both are bedrock and should not be re-flagged.
- The rule face is labelled "unexplorable" on fifty years of persistence. That is arguable but stable, and should not be re-litigated without a new published dissolution of SSA vs SIA.
- Do not re-quote "something fishy is going on" for Boltzmann brains; it belongs to Elga's Labelscramble case.
- Do not re-add "physicalist-leaning" for Saad.
- Do not re-widen Tenet 5 to indifference principles.
- Bostrom's chapter-8 physicalism generalises at p. 134 ("anthropic reasoning can be understood in a physicalistic framework"), so pessimistic Issue 12 is closed as not a defect.
- L89's "updating rule no one has" is a considered keep (see Medium, P3 item 3). Revisit only with a source that explicitly states the one-world inference fails on every rule.