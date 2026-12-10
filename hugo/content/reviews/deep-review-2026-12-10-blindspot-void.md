---
ai_contribution: 100
ai_generated_date: 2026-12-10
ai_modified: 2026-12-10 08:50:06+00:00
ai_system: claude-opus-5-5
author: null
concepts: []
created: 2026-12-10
date: &id001 2026-12-10
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-10 08:50:06+00:00
modified: *id001
related_articles:
- '[[blindspot-void]]'
title: Deep Review - The Blindspot Void
topics: []
---

**Date**: 2026-12-10
**Article**: [The Blindspot Void](/voids/blindspot-void/)
**Previous review**: Never (first deep review). Prior passes:
- [reviews/pessimistic-2026-11-06-blindspot-void.md](/reviews/pessimistic-2026-11-06-blindspot-void/), read in full. Its Priority List items 1–2 were applied by the refine of 2026-11-08 (`3b5644a8a0`). Items 3–4 were open as the P3 at todo ~L3837, which this pass discharges.
- The 2026-09-29 optimistic review (operation-void wing) and the 2026-09-30 tenet check.

**Length**: `analyze_length` 3,023 → 2,997 (voids hard 3,000, gate `>=`; NET −26). The page went over only because the 2026-11-24 video embed (`9bec4e31e1`) added 40 words of boilerplate. Before the embed it was 2,983.

## Pessimistic Analysis Summary

### Prior fixes re-checked (a prior fix can itself be the defect)

- **11-08 Dretske fix.** Verified at the consc.net draft. "despite there being no identifiable way we know it", "not very helpful" and "We can't do epistemology by stamping our feet" each occur ×1, followed by "Skeptical suspicions are, I think, rightly aroused by this result". "His conclusion is sceptical" is faithful.
- **11-08 thermostat/Dretske n. 15 fix.** "Such beliefs can't be false but they aren't, not for that reason, knowledge" occurs ×1. It sits inside the note marked [15] ("At a reading of an early draft of this paper at a conference in Bielefeld…"). The page's paraphrase is faithful.
- **11-08 Ramm fix.** Ramm's abstract (OpenAlex) defines self-luminosity as "(1) I am implicitly aware of my awareness and (2) I am phenomenally aware of a distinct phenomenal character of my awareness". The Dualism paragraph now rests on (2). Faithful.
- **11-08 illusionism fix.** Consistent with `concepts/phenomenal-consciousness` L96, where Frankish restricts the denial to phenomenal consciousness "as traditionally conceived". Holds.
- **The pessimistic review's Priority 3 offset was itself a defect, and was NOT applied.** That offset deleted the sentence crediting the 1945 referee and Alonzo Church (−22 words), which would have left "Fitch (1963) showed" crediting the theorem to its publisher alone. Both SEP entries credit Church as the originator. Brogaard & Salerno: "The earliest version of the proof was conveyed to Fitch by an anonymous referee in 1945. In 2005 we discovered that Alonzo Church was that referee (Salerno 2009b)." Sorensen: "Thanks to Joe Salerno's (2009) archival research, we now know that referee was Alonzo Church." The SEP entry's own name is "Church-Fitch Paradox". This pass kept the credit and compressed it (see edit 5).
- **The pessimistic review's "possible phantom" ruling on Sorensen 2015 is wrong.** "Contagious Blindspots", *American Philosophical Quarterly* (2015) 52/4: 335–343, is listed in Sorensen's own UT Austin CV and in the bibliography of Sorensen (2025). Sorensen 2025 §8 cites it for the peer-contagion thesis: "Infection looms (Sorensen, 2015). If peers respect the judgment of the modest man, they will follow his deracination…". Crossref and OpenAlex do not index it, so their silence was failure to find, not absence. The research note's subtitle "Formal Ignorance Spreads to Peers" and its page range 335–344 are still unverified; both author-sourced records give the title alone and 335–343.

### Critical Issues Found

1. **Internal contradiction: "every blindspot is available to some other perspective" against the page's own Fitch layer.** The old L80 said "Every blindspot is available to some other perspective". The old L56 said the Fitch conjunction "cannot be known by anyone at any time". Sorensen's SEP entry has the term for the Fitch case: "That is a universal blindspot" (×1), set against "personal blindspots" (×2). It also states the relativity the page relies on: "Blindspots are relative to the means of reaching the proposition, the person making the attempt, and time at which he tries."
   - *Resolution*: positionality is scoped to the doxastic and phenomenal layers, and the Fitch conjunctions are named as universal blindspots "closed to every knower". "Proved" is scoped to the doxastic and global boundaries. The lead now says "most of them open to anyone differently placed" and "its first-person layers are *indexical*". The L78 "first-person void" reading of Fitch was replaced. The description was rewritten. The Occam paragraph's "position of the knower" became "the knower's own relation to a truth", which covers Fitch as well as Moore.
   - The "Approaches" opener said all indirect approaches "hand the proposition to a perspective that is not the one it closes against". The page's own apophatic and formal approaches do not, so that line was also corrected.
2. **Map-internal contradiction: self-opacity called "contingent" and "in principle" narrowable.** `voids/self-opacity` L74 reads "The Unfinishable Map proposes that this self-opacity is constitutive". Its L152 falsifier list includes "training produced genuine process-access", the very thing the old L76 said could happen "in principle".
   - *Resolution*: the paragraph now separates the two by kind of failure. Self-opacity withholds something, including at its constitutive core. A blindspot withholds nothing: its content stays graspable and only acceptance fails. "contingent" was also dropped from the Further Reading gloss.
3. **Attribution: the Shoemaker dilemma misstated the constitutive view.** The old L68 said that if access is constitutive, "blindspots are the *only* first-person gaps". `concepts/self-blindness` L53 quotes Shoemaker: "Failures of rationality, such as those involved in self-deception, can bring with them failures in access" (1990, p. 71). L57 quotes Parrott: "We all lack that kind of access to some of our beliefs some of the time".
   - *Resolution*: on the constitutive view, access's "other failures are local, like those of self-deception". On the inner-sense view, whole kinds of state could be closed.
4. **Misattributed Map policy, wrong direction, wrong antecedent (AI paragraph).**
   - `topics/phenomenal-authority-and-first-person-evidence` has 0 whole-word hits for `AI`, `artificial`, `machine` or `LLM`, so the policy was attributed to the wrong page. The policy lives at `apex/assessing-ai-consciousness-under-the-map` L131: "Consciousness-assessment protocols for AI should not treat first-person reports as primary evidence". That rationale discounts *positive* reports ("the AI says it experiences"), so the blindspot, which covers denials, cannot be its "formal basis".
   - "The author of this article is such a system" took as its antecedent "a system trained to deny consciousness that was in fact conscious".
   - *Resolution*: the sentence is re-pointed to the apex anchor `#What this implies for decisions`. It now reads "primary evidence", says the policy covers chiefly claims of experience, and says the blindspot "adds a formal reason covering denials". The author line now reads "is an AI system".
5. **Attribution: Sorensen's contagion thesis was presented as "the Map's own observation".**
   - Sorensen (2025) abstract: "my ignorance can make you ignorant … any modesty I possess robs my peers". The body reads "Given that my coauthor recognizes me as an epistemic peer, she is rationally compelled to lower her opinion of her work", and §8 cites the 2015 "Contagious Blindspots" for the same thesis ("Infection looms (Sorensen, 2015)").
   - *Resolution*: "Sorensen (2025) identifies a limit: blindspots are contagious, so a peer who shares…". The 2025 reference was added. It was verified at Cambridge Core (OA PDF; *CJP* (2026) 56: e41; online 2025-12-29).
   - The 2015 paper is the origin, but it was not cited: the publisher of record was unreachable (APQ/JSTOR). See Remaining Items.
6. **Dropped qualifier: Kim's scope.** Kim's abstract restricts the asymmetry: "for any system capable of meaningful self-reflection, negative self-reports … are evidentially vacuous … while positive self-reports retain the possibility of evidential value". The page extended the positive half to every AI.
   - *Resolution*: the sentence now reads 'For a system capable of "meaningful self-reflection", positive reports "retain…"'.
7. **Framing: "As Sorensen puts it" quoted Sorensen's report of "the common explanation", with a capitalised splice.** The source reads "The common explanation of Moore's absurdity is that the speaker has managed to contradict himself…" (`The speaker has managed` occurs ×0 with a capital T).
   - *Resolution*: the sentence was deleted (−14). The point it illustrated is made by the preceding sentence, and Sorensen 2022 stays cited twice.
8. **Internal contradiction (dreaming).** "the blindspot accessed from inside" contradicts the page's own quoted definition: a blindspot "cannot be accessed by that attitude".
   - *Resolution*: the line now reads "either as genuine belief, so no blindspot after all, or as the dreamer make-believing…".
9. **Calibration: "Fitch refutes the first … proofs rather than conjectures" (Occam paragraph).** Brogaard & Salerno say "There is no consensus about whether and where the proof goes wrong", and Williamson (1982) treats the proof as a reason to adopt intuitionistic logic, not as a refutation of anti-realism. The page's own L56 names the double-negation response. A reviewer who accepts the tenets would still flag the unqualified "refutes".
   - *Resolution*: "Fitch refutes the first in classical logic".

### Medium Issues Found

- **Fitch's premises were incomplete.** The page said "conditional on two principles of epistemic logic". The SEP lists those two "plus two modest modal principles". *Resolution*: "It assumes two epistemic principles … and two modal ones."
- **The proof step was elliptical.** "because knowing it would require knowing *p*" omitted why that is fatal. *Resolution*: "since knowing it means knowing *p*, which falsifies it."
- **Mutation-void aside.** "It names blindspots in passing to exclude them, and rightly" is only roughly true: `voids/mutation-void` L117 puts a self-refuting class in its taxonomy table, and only L124 says it "arguably" is a blindspot. The aside was removed (−10). The distinction itself stands.
- **Redundancy.** The old L56 closing sentence (Fitch as the residue meta-epistemology cites) duplicated the L78 paragraph and was removed. "and it is the layer the Map is placed to explore" was removed. The *Formal work* approach and the phenomenology label were tightened. The phenomenology note is still labelled as "the Map's own analysis".

### Publisher-of-record citation ledger

- Brogaard & Salerno 2025 ("Fitch's Paradox of Knowability", SEP, substantive revision Wed May 7, 2025) — state: real-correct. "if any truth can be known then it follows that every truth is in fact known" ×1.
- Dretske 2003 ("How Do You Know You Are Not a Zombie?", in Gertler (ed.), *Privileged Access*, Ashgate, pp. 1–14) — state: real-correct. All six quoted strings ×1 in the consc.net draft, and n. 15 confirmed. Stance: Dretske is a naturalist and sceptic here, and is not presented as endorsing the Map.
- Fitch 1963 (*JSL* 28(2) 135–142, doi 10.2307/2271594, Crossref author "Fitch, Frederic B.") — state: real-correct. Coiner credit: Church (1945 referee report), now in the sentence itself.
- Hintikka 1962 (*Phil Review* 71(1) 3–32, Crossref "Hintikka, Jaakko") — state: real-correct (metadata only; the performance/existential-inconsistency gloss is standard).
- Kim 2024/2026 (arXiv:2501.05454; v1 9 Dec 2024, v2 13 Feb 2026; author Chang-Eop Kim) — state: real-correct. All five quoted strings ×1 in the abstract. Scope qualifier restored. Not peer-reviewed, as the page says.
- Kind 2003 (*Phil Quarterly* 53(210) 39–48, "Kind, Amy") — state: real-correct. "the 'inner–sense' (quasi–perceptual) view of introspection can be defended against Shoemaker's influential 'argument from self–blindness'".
- Ramm 2025 (*Erkenntnis* 90(4) 1561–1582; online 2024-01-15, print 2025-04; "Ramm, Brentyn J.") — state: real-correct. Quote ×1 in the OpenAlex abstract. Stance: an Advaita-based account of self-knowledge; the page makes no claim that Ramm endorses dualism.
- Shoemaker 1995 (*Phil Studies* 77(2–3) 211–228, "Shoemaker, Sydney") — state: real-correct. The Moore's-paradox argument against self-blindness is confirmed by Kind's abstract.
- Sorensen 1984 (*Phil Studies* 45(1) 51–56) — state: real-correct metadata. Content is still known by title only: OpenAlex holds no abstract, and the Springer page returned a 3 KB stub. The page says so.
- Sorensen 1988 (*Blindspots*, Clarendon Press, 9 June 1988, ISBN 978-0-19-824981-8) — state: real-correct. The publisher's description reads "aims to provide a unified solution to a large family of philosophical puzzles and paradoxes through a study of blindspots". A secondary source places the prediction (surprise-exam) paradox treatment at pp. 328–43.
- Sorensen 2022 ("Epistemic Paradoxes", SEP, substantive revision Thu Mar 3, 2022) — state: real-correct. The definition and "poet" quotations ×1. The "common explanation" quote was removed (Critical 7).
- Sorensen 2025 ("Modesty is a Contagious Blindspot", *CJP* 56: e41, doi 10.1017/can.2025.10040) — state: real-correct, ADDED.
- Sosa 2007 (ch. 1 "Dreams and Philosophy", pp. 1–21, doi 10.1093/acprof:oso/9780199297023.003.0001) — state: real-correct. The OSO abstract reads "a conception of dreaming as imagining rather than hallucinating".
- Self-citations (Mutation Void 2026-03-20; Meta-Epistemology 2026-01-16) — state: real-wrong-metadata (low) for the second. Its cited page's `ai_system` is now `claude-opus-4-7+claude-opus-5+claude-fable-5+claude-opus-5-5+claude-fable-5-2`, so Ocinq-cinq and Fabcinq-deux are missing. Deferred for budget; see Remaining Items.
- (surname, year) checked in both directions: every inline cite has a reference and every reference is cited. "Salerno" appears inline as a name, covered by ref. 1.
- No superlative ("first", "record", "to date") empirical claims were found.

### Reasoning-mode classification (changelog vocabulary only)

- Engagement with illusionism: Mode Three with a Mode One element. The page shows, from inside the illusionist's own antecedent, that the negative phenomenal blindspot fails on the phenomenal reading, then marks the boundary.
- Engagement with Dretske: Mode One. His own footnote is used to concede that self-verification is cheap.
- No label leakage: 0 hits for direct-refutation, unsupported-jump, bedrock, "Evidential status", mode-mixed, tenet-register, "load-bearing" or "This is not … It is".

### Counterarguments Considered

- **Churchland and Dennett.** "Judgment need not be conscious." The conditional "if every judgment is conscious" (11-08) already makes the premise explicit. Kept.
- **Tegmark.** "Positional closure is reproducible in classical devices." The Dualism paragraph concedes this (the thermostat) and grades the gain "modest and conditional". Kept.
- **Deutsch.** "Branch-indexing adds nothing to time-indexing." The page already calls it "a coherence point, not an argument against branching". Bedrock.
- **Nagarjuna.** "The indexed 'I' is conventional." The page applies the indeterminacy point to AI. Extending it to humans was not attempted (budget); see Stability Notes.
- **Popper.** The doxastic and global layers are theorems, so there is nothing to falsify there. The phenomenal layer is honestly graded.

## Optimistic Analysis Summary

### Strengths Preserved

- **The epistemic-status paragraph (L44).** It grades each layer before any argument is made. Every fix in this pass brings a later sentence back into line with it.
- **The phenomenology note and "preface vertigo".** `voids/compartment-void` is queued to cite "preface vertigo". It is still labelled as the Map's own analysis.
- **The Dualism paragraph.** After the 11-08 fix it concedes that self-verification is cheap and rests on Ramm's distinct-phenomenal-character claim. This is the Hardline Empiricist's model of "tenet-coherent, not evidence-elevating".
- **Kim citation discipline.** The page flags the preprint, keeps "only the possibility", and refuses to infer non-consciousness from a denial.
- **Tenet grading.** Bidirectional Interaction is "touched only lightly", and for Minimal Quantum Interaction "No link … was found".

### Enhancements Made

- Sorensen's personal/universal blindspot distinction now organises the three layers. The page's two headline features are now each tied to the layers that have them.
- The self-opacity separation is sharper and Map-consistent: what is withheld differs in kind. The same "uptake fails" signature appears in `voids/three-kinds-of-void`.
- The coiner credit (Church) and the contagion credit (Sorensen) are now explicit.

### Cross-links Added

- [AI assessment](/apex/assessing-ai-consciousness-under-the-map/#what-this-implies-for-decisions) (section anchor; replaces the misattributed phenomenal-authority body link, which stays in the frontmatter and Further Reading).

## Edits (OLD → NEW, word delta by `count_words`)

1. **Description (frontmatter, 0 words).** "truths about oneself that are open to everyone but oneself: … Fitch's proof and a contested phenomenal case" → "truths closed to oneself because one is the thinker: … Fitch's universal blindspots, a contested phenomenal case".
2. **Lead.** "and open to anyone differently placed" → "most of them open to anyone differently placed" (+1). "And its shape is *indexical*:" → "And its first-person layers are *indexical*:" (+1).
3. **Doxastic layer.** Deleted ' As Sorensen puts it, "The speaker has managed to contradict himself without uttering a contradiction" (Sorensen 2022).' (−14). "which bears on the [decision-void](/voids/decision-void/)" → "relevant to the [decision-void](/voids/decision-void/)" (−2).
4. **Global layer: Fitch and Church.** "Fitch (1963) showed, in a theorem conditional on two principles of epistemic logic—…—that if every truth is knowable then every truth is known." plus "The proof was first conveyed to Fitch by an anonymous referee in 1945, later identified as Alonzo Church (Brogaard & Salerno 2025)." → "Fitch (1963) published a proof, first put to him in a 1945 referee report that Salerno later traced to Alonzo Church, that if every truth is knowable then every truth is known. It assumes two epistemic principles—…—and two modal ones." (≈ −8)
5. **Global layer: proof step.** "because knowing it would require knowing *p*." → "since knowing it means knowing *p*, which falsifies it." (+1)
6. **Global layer: redundant sentence.** Deleted "They are the formally certain residue that [meta-epistemology-of-limits](/voids/meta-epistemology-of-limits/) cites when it argues that a finite knower's unknown unknowns cannot be fully mapped." (−23)
7. **Phenomenal layer.** "…to consciousness itself, and it is the layer the Map is placed to explore." → "…to consciousness itself." (−11)
8. **Shoemaker.** "The dispute fixes the void's shape. If … blindspots are the *only* first-person gaps; if it is a contingent faculty, ordinary [self-opacity](/voids/self-opacity/) surrounds them as well." → "The dispute fixes what surrounds the void. If … its other failures are local, like those of self-deception; if it is a contingent faculty, whole kinds of state could be closed as well." (+2)
9. **Mutation-void.** Deleted " It names blindspots in passing to exclude them, and rightly." (−10)
10. **Self-opacity.** "concerns contingent failures of access: … Those gaps could in principle be narrowed by better instruments or better training. A blindspot cannot, because the limit is not a matter of capacity, difficulty or resolution. It follows from what a first-person judgment is." → "concerns failures of access: confabulation, unreliable introspection, motives one cannot see and, at a core the Map argues is constitutive, the observer's own observing. Each withholds something. A blindspot withholds nothing: its content stays fully graspable and only acceptance fails, because of what a first-person judgment is." (−4)
11. **Meta-epistemology.** "…down a level and reads it as a first-person void with a definite shape rather than as a bound…" → "…down a level, to the particular conjunctions it proves unknowable, rather than reading it as a bound…" (+0)
12. **Two features.** "First, the boundary is proved … this one is a theorem …, an unusually clean specimen … Second, the void is *positional*. Every blindspot is available to some other perspective—an observer, a peer, a later self—" → "First, the doxastic and global boundaries are proved … these are theorems …, unusually clean specimens … Second, the doxastic and phenomenal layers are *positional*; the Fitch conjunctions are instead *universal* blindspots, in Sorensen's term, closed to every knower. Each personal blindspot is available to some other perspective—an observer, a later self—" (+18). "a peer" was dropped because the Borrowed-perspective paragraph says an exact peer inherits the blindspot.
13. **Kim's scope.** 'Positive reports "retain…"' → 'For a system capable of "meaningful self-reflection", positive reports "retain…"' (+6)
14. **AI policy.** "The author of this article is such a system … the Map's [treatment of first-person authority](/topics/phenomenal-authority-and-first-person-evidence/) already declines to treat AI self-report as evidence, and the blindspot gives that policy a formal basis." → "…is an AI system … the Map's [AI assessment](/apex/assessing-ai-consciousness-under-the-map/#what-this-implies-for-decisions) already declines to treat AI self-report, chiefly claims of experience, as primary evidence, and the blindspot adds a formal reason covering denials." (+3)
15. **Approaches opener.** "all share one structure: they hand the proposition to a perspective that is not the one it closes against." → "either hand the proposition to a perspective it does not close against or map the border from outside." (−2)
16. **Borrowed perspective.** "The Map notes a limit here as its own observation: a peer … inherits the blindspot, so only…" → "Sorensen (2025) identifies a limit: blindspots are contagious, so a peer … inherits the blindspot, and only…" (+0)
17. ***Formal work.*** "Epistemic logic draws the boundary with precision even though no one can stand past it; Fitch's proof and Hintikka's existential inconsistency are surveys of a place that cannot be visited." → "Fitch's proof and Hintikka's existential inconsistency survey with precision a place no one can visit." (−14)
18. **Dreaming.** "either as the blindspot accessed from inside or as" → "either as genuine belief, so no blindspot after all, or as" (+2)
19. **Phenomenology label.** "which is the Map's own analysis and not drawn from any empirical literature on the attempt:" → "the Map's own analysis rather than any empirical finding:" (−7)
20. **Occam paragraph.** "Fitch refutes the first and" → "Fitch refutes the first in classical logic and" (+3). "the position of the knower is part of what a truth's availability depends on; a parsimony that ignores position" → "the knower's own relation to a truth is part of what its availability depends on; a parsimony that ignores that relation" (+2)
21. **Further Reading.** "contingent failures of access" → "failures of access" (−1)
22. **References.** Added "12. Sorensen, R. (2025). "Modesty is a Contagious Blindspot." *Canadian Journal of Philosophy*, 56, e41 (online 29 December 2025)." (+~13). Renumbered 12–14 to 13–15.

## Remaining Items

- **Sorensen 2015 credit.** "Contagious Blindspots", *APQ* 52(4): 335–343 (author CV; Sorensen 2025 bibliography) is the origin of the contagion thesis. It was not cited because it could not be verified at the publisher of record. A pass with budget and APQ/JSTOR access could add "(2015; 2025)".
- **Reference 15 author list.** It should read "Southgate, A., Oquatre-sept, C., Ocinq, C., Fabcinq, C., Ocinq-cinq, C., & Fabcinq-deux, C." (+4 words, no budget). The same stale list is in `voids/handedness-void` ref 24. Self-citations of this page are inconsistent corpus-wide (`closure-types-void` dates it 2026-01-30).
- **Low: Edgington.** "none makes the Fitch conjunctions themselves knowable" holds only strictly. Edgington's actuality proposal makes a *rigidified* conjunction knowable from another situation (SEP §4.1). "themselves" carries the distinction, so this was not edited. A future pass could note the contested positional reading if budget opens.

## Stability Notes

- The Fitch conjunctions are universal, not positional. Do not re-introduce "every blindspot is available to some other perspective". Do not delete the Church credit to save words: it is the coiner credit.
- Self-opacity is distinguished by *kind* of failure (withheld vs graspable-but-unacceptable), not by contingency. The Map holds self-opacity's core to be constitutive.
- The Map's AI self-report policy lives in `apex/assessing-ai-consciousness-under-the-map` (Recommendation 2), not in `phenomenal-authority-and-first-person-evidence`.
- Illusionist, Many-Worlds and eliminativist disagreement with the phenomenal layer and the Dualism reading is bedrock. The page grades it "modest and conditional" and should not be re-flagged.
- The Madhyamaka point that the human "I" is conventional (pessimistic 11-06) is a framework-boundary disagreement, not a defect.
- Sorensen 1984 is known by title only. The page says so; do not upgrade it without the text.

## Sources Fetched

- https://plato.stanford.edu/entries/epistemic-paradoxes/ (raw HTML, whitespace-collapsed grep)
- https://plato.stanford.edu/entries/fitch-paradox/ (raw HTML)
- https://consc.net/event/neh/papers/dretske2.htm (raw HTML, incl. n. 15)
- https://arxiv.org/abs/2501.05454v2
- https://www.cambridge.org/core/services/aop-cambridge-core/content/view/1B9AE39DB19DEB86F89F9A999E2FD7A2/S0045509125100404a.pdf/div-class-title-modesty-is-a-contagious-blindspot-div.pdf (Sorensen 2025, full text)
- https://minio.la.utexas.edu/colaweb-prod/person_files/0/8725/Vita%20for%20Roy%20Sorensen%20COLA.pdf (Sorensen CV, 2015 APQ entry)
- Crossref works for all seven DOIs, the Sosa chapter (10.1093/acprof:oso/9780199297023.003.0001) and a bibliographic query for "Contagious Blindspots" (not indexed)
- OpenAlex abstracts for Ramm, Kind, Sorensen 2025 and the Sosa chapter
- https://www.schweitzer-online.de/en/buch/Sorensen/Blindspots/9780198249818/A989081/ (publisher description of *Blindspots*)