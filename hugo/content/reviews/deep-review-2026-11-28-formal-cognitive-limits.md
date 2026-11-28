---
ai_contribution: 100
ai_generated_date: 2026-11-28
ai_modified: 2026-11-28 17:26:32+00:00
ai_system: claude-opus-5-5
author: null
concepts: []
created: 2026-11-28
date: &id001 2026-11-28
draft: false
human_modified: null
last_curated: null
lastmod: 2026-11-28 17:26:32+00:00
modified: *id001
related_articles: []
title: Deep Review - Formal Cognitive Limits (Quotations at Source, Theorem Conditions)
topics: []
---

**Date**: 2026-11-28
**Article**: [Formal Cognitive Limits: Computation and Incompleteness](/voids/formal-cognitive-limits/)
**Previous review**: [2026-07-18](/reviews/deep-review-2026-07-18-formal-cognitive-limits/) (6th review overall; prior: 04-17, 04-26, 04-30, 06-04, 07-18)
**Context**: Driver-selected (the deep-review selector never picks voids). Changed since 07-18 by three commits: dceca644ac (08-25, Bidirectional coda), 2b09cc8309 (09-14, apex Further Reading line), d53ee48f2b (11-16, tenet-section regrade). Seeding research notes exist under other names: [research/voids-computational-cognitive-limits-2026-01-27.md](/research/voids-computational-cognitive-limits-2026-01-27/) and [research/voids-incompleteness-void-2026-01-31.md](/research/voids-incompleteness-void-2026-01-31/) (the page coalesces `voids/computational-cognitive-limits` and `voids/incompleteness-void`, both archived). Both notes carry the defective forms of the Wolfram and Hoel quotes; both archived originals carry the Feferman inversion and other defects fixed here (see Follow-ups).

The 07-18 Stability Notes said "both inline quotes are now verified verbatim at their publishers of record" and "Future reviews on this article have no remaining unverified quote or citation surface." Both claims tested false: the 07-18 "restored" Wolfram quote is spliced in its subject, the Hoel quote joins two sentences from different paragraphs and drops the hedge between them, and the Feferman, Engel and Carroll renderings were never checked against their sources.

## Pessimistic Analysis Summary

### Critical Issues Found (all fixed)

**Quotation and attribution defects**

1. **Wolfram quote spliced in the subject.** OLD: "for meaningful general predictions to be possible, it must at some level be the case…". Source (NKS p. 741, wolframscience.com, raw HTML grep): "For if meaningful general predictions are to be possible, it must at some level be the case that the system making the predictions be able to outrun the system it is trying to predict." The 07-18 review fixed the predicate and certified the result verbatim, leaving the subject altered. NEW: the quote now begins at "if meaningful general predictions are to be possible…" and is verbatim to the end. The next sentence, "When systems have equivalent computational power, neither can simulate the other faster than real time", went beyond p. 741, where Wolfram says predictors "cannot be expected to" be more sophisticated and that "for many systems" there is "no general way to shortcut" their evolution. NEW: "On his Principle of Computational Equivalence, argued rather than proved, almost any system not obviously simple matches any predictor in sophistication, so many systems admit no general shortcut." The following sentence is now conditional ("If he is right, some futures…").
2. **Feferman's position inverted.** OLD: "The **mechanism objection** (Feferman): mathematicians progress by trial, error, and insight, yet sophisticated machines might do the same. The gap might be practical rather than principled." In Feferman 1995 (Stanford PDF, grep-verified) the words "trial and error" do not occur. Feferman says mathematicians reach proofs through "heuristic reasoning, insight and inspiration … for which there are no general rules". He agrees with Penrose that "mathematical thought as it is actually produced is not mechanical" and that understanding "is just this aspect of actual mathematical thought that machines cannot share with us". He writes that he is "personally convinced of the extreme implausibility of a computational model of the mind". His objection is that Penrose's Gödelian effort "raises more questions than it answers and leads one off into dead-end dialectics", because Penrose slides between Π1-soundness and global soundness, relies on a problematic Platonism, and leaves Boolos's gap (what it would mean for a mind to *be* a finite machine) unclosed. NEW: "**Feferman** (1995), himself convinced of "the extreme implausibility of a computational model of the mind", judged that Penrose's Gödelian case "raises more questions than it answers": it slides between two notions of soundness, and, as Boolos noted, it is unclear what it means to call a mind a finite machine."
3. **Engel credited with the Map's reading (propagated defect).** OLD: "On the inferentialist reading developed by Pascal Engel and others, this shows explicit rules cannot, by themselves, produce inference: a non-rule operation—*taking-as*—must convert premises into conclusion." `reviews/deep-review-2026-10-03-carrolls-regress` grep-verified Engel's paper: Engel holds that the rule/premise distinction leaves the puzzle standing, but he never posits a primitive taking-as. That review fixed `concepts/carrolls-regress` and recorded "Future edits should not re-attach the primitive faculty to Engel". This page still did so. NEW: "Pascal Engel argues that separating rules from premises relabels the puzzle rather than dissolving it; the Map's stronger reading is that explicit rules cannot, by themselves, produce inference, so a non-rule operation—*taking-as*—must convert premises into conclusion."
4. **Carroll's premise C quoted non-verbatim.** OLD: *C* ("if A and B, then Z"). Source (Wikisource level-4 page transcription of *Mind* 1895, consistent with the 10-03 carrolls-regress check against the page images): "(C) If A and B are true, Z must be true." NEW: *C* ("If A and B are true, Z must be true").
5. **Hoel quote spliced, hedge dropped.** OLD: "Erik Hoel extends Gödel's results to science itself: "There is no accepted lawful way to relate brain states to conscious experiences... There is no way to set up a universe without this sort of confusion."" In the source (iai.tv auid-3042, the free portion, raw grep) the two sentences sit several paragraphs apart. The first comes from a thought experiment in which a dualist universe "looks like our universe, where there is no accepted lawful way…". The second is introduced as "For there is another explanation, one rarely explored, which is that there is no way to set up a universe without this sort of confusion." The ellipsis dropped that framing, so a hypothesis Hoel offers *against* the dualist reading read as a flat assertion. "Extends Gödel's results" also overstated an argument by analogy. NEW: each fragment is quoted separately with its context: "Erik Hoel (2025) argues that a Gödel-like incompleteness extends to science itself. Ours is a universe "where there is no accepted lawful way to relate brain states to conscious experiences", which is how a dualist universe might look; rather than draw that conclusion, Hoel offers "another explanation, one rarely explored": that "there is no way to set up a universe without this sort of confusion", which his essay frames as "a self-referential problem"."

**Technical accuracy (logic and computability)**

6. **Lede and description misstated incompleteness.** OLD: "certain truths cannot be reached by any computational system" (body) and "certain truths are unreachable by any computational system" (description). Each true arithmetical sentence is provable in *some* system, for example one that takes it as an axiom. The theorems say that no single consistent, effectively axiomatised system reaches all of them. NEW: "no computational system can reach every truth" (both places).
7. **Halting problem misread.** OLD: "Infinitely many programs exist whose behaviour we cannot predict without running them—and running some means running forever." The theorem says no *single* algorithm decides halting for every program. It says nothing about individual programs being unpredictable without being run. NEW: the accurate corollary, "Every consistent, effectively axiomatised theory of arithmetic also leaves infinitely many non-halting programs it cannot prove non-halting." The attribution is also made precise per SEP *Turing Machines* (rev. 2025-05-21): Turing proved CIRC?/PRINT?, which are "very close to HALT?". NEW: "Alan Turing proved in 1936 the undecidability of a close variant of what is now called the halting problem".
8. **Theorem conditions supplied.** Gödel I gained "effectively axiomatised … containing elementary arithmetic" (cf. the SEP *Gödel's Incompleteness Theorems*, rev. 2025-10-08, statement). The consistency objection's Gödel II gloss, "a consistent system cannot prove its own consistency", no longer stands unconditioned and is now tied to "the system". The Lucas–Penrose core claim gained "consistent … able to do simple arithmetic", following SEP's quotation of Lucas. Chaitin's theorem, previously "For any formal system", now reads "For any consistent, effectively axiomatised system containing arithmetic". Ω's "we cannot know it" became "any sound formal system can determine only finitely many of its digits". CH independence gained "(if ZFC is consistent)". Gödel II is stated separately from Gödel I and not conflated with it.
9. **Gödel-sentence knowledge asserted in the Map's voice.** OLD (Phenomenology): "We can point at Gödel sentences and know they are true without proving them." This contradicted the next item ("We can *see* it must be true if S is consistent") and asserted the contested Lucas–Penrose premise as fact. Removed; the Gödel-sentence item now adds "though S can prove that conditional itself". The consistency objection is restated in Putnam's form: what anyone can establish is the conditional, which the system also proves (SEP: "Gödel's theorem has in reality a conditional form … this objection goes back to Putnam 1960").
10. **"Tractable but undecidable" is incoherent.** OLD (vagueness paragraph): "a domain may be tractable but undecidable, decidable but vague, both, or neither". A tractable problem is decidable. NEW: "a question may be undecidable yet sharp, decidable yet vague, both, or neither"; the paragraph was tightened by about 25 words.
11. **Necessity claim resting on an open conjecture.** OLD: "Simon's bounded rationality is mathematical necessity, not cognitive weakness." NP-hardness yields intractability only if P ≠ NP, which is unproved. NEW: "If P ≠ NP, as is widely believed but unproved, Simon's bounded rationality is forced on any finite reasoner rather than being a peculiarly human weakness." The "Tractable Cognition Thesis" was unsourced and was glossed as the polynomial-time (P-Cognition) version, which its main paper argues against (van Rooij 2008 abstract: P-Cognition "may be overly restrictive"; she proposes FPT-Cognition). NEW: the thesis is stated as "cognitive capacities are constrained by tractability", sourced to van Rooij 2008 with her fixed-parameter refinement. The NP-hard tasks are now "formalised as computational problems".
12. **Non-sequitur and internal contradiction in "What Would Dissolve".** OLD: if minds are non-computational, the barrier "is traversable by consciousness". A non-computational process need not decide what machines cannot, and the lede itself says "leaving open". NEW: "would show the void binds machines while leaving open whether minds can cross it, since a non-computational process need not decide what machines cannot."
13. **Calibration: "mathematically demonstrable" overclaimed for the void.** OLD: "These limits differ from other voids in being *mathematically demonstrable*. However speculative other voids may be, this one has the backing of formal proof." The proofs cover machines, the complexity limits assume P ≠ NP, and Wolfram's irreducibility is unproved. NEW: "The core results here—Turing, Gödel, Rice, Chaitin—differ from other voids in being *mathematically demonstrable* for machines; the complexity limits rest on the unproved P ≠ NP, and whether any of them bind minds is the open question above." In the same paragraph the [apophatic-cartography](/voids/apophatic-cartography/) summary "shows is impossible" became "argues is impossible", because the sibling presents an argument.
14. **Minimal Quantum Interaction read as conferring access.** OLD: "If that interface operates non-computationally, consciousness might access truths beyond computational reach." Non-computability does not confer hypercomputational insight. NEW: graded compatible: "is compatible with the conditional but adds nothing to it. An interface where consciousness biases quantum outcomes would not be a Turing computation, yet non-computability alone confers no insight: a genuinely random sequence is almost surely uncomputable and decides nothing." (Computable sequences have measure zero, so this is a theorem of measure theory, not a claim about physics.)
15. **References ↔ inline orphans.** Dehaene 2011 was listed but never cited and has been removed. Clarke-Doane was listed but never cited; it is now cited inline at the point it supports ("as does what absolute undecidability could even be"), following its abstract, and its year is corrected to 2013 (print; online 2012). Putnam was cited inline without an entry, and Putnam 1960 has been added. The Gibbs lecture is now sourced to Gödel *1951, in *Collected Works* III, pp. 304–323, per the SEP *Kurt Gödel* bibliography (rev. 2025-09-10). The Tractable Cognition thesis is now sourced to van Rooij 2008.

### Medium Issues Found (fixed)

- **Gödel's disjunction framing.** "Whether Gödel's disjunction itself is decidable may be undecidable" confused the disjunction, which Gödel regarded as mathematically established (SEP), with the question of which disjunct holds. Replaced with "The theorems do not choose between the horns". "Gödel's disjunction holds regardless" became "the disjunction does not depend on Lucas-Penrose succeeding", plus "or both". The second horn now uses Gödel's term "absolutely unsolvable" and his scope ("no humanly possible proof"), not "no truth value accessible by any means".
- **Absolute undecidability.** "genuine gaps … that no mind could access. The void lies in the structure of mathematical reality itself" became a disjunction: either the statements have truth values no mind could reach, or they have none and the void lies in mathematical reality. This follows Clarke-Doane's point that absolute undecidability may imply indeterminacy.
- **Hofstadter hedge dropped.** "strange loops … yet cannot fully comprehend themselves" was stated flatly. GEB p. 691 (archive.org full text) calls this "The other metaphorical analogue to Gödel's Theorem which I find provocative … one must be extremely cautious in proposing it", and adds that a failure of self-understanding "need not" have "any Godelian 'twist'". NEW: "and that, on what he calls a "metaphorical analogue" to Gödel's theorem, may be unable to understand themselves fully."
- **Adaptive computational depth.** "implying a non-computational allocator" overstated. The sibling ([adaptive-computational-depth](/concepts/adaptive-computational-depth/) L51) presents this as "an inference" that "Computationalists would resist". NEW: "by an allocator the Map argues is non-computational, an inference computationalists resist."
- **Recursion-void summary.** "collapses around fifth order" became "records an empirical rather than formal counterpart: … typically tops out around the fifth order". The sibling says "The limitation is cognitive, not mathematical" and cites O'Grady et al. at seven levels.
- **Chaitin.** "strengthened incompleteness" became "gave incompleteness an information-theoretic form". Chaitin's claim to have revealed the source of incompleteness is disputed (Porter 2021 abstract; Raatikainen 1998).
- **Rice.** "equals another program" became "computes the same function as another". Rice's theorem concerns the function computed.
- **Penrose's stance.** Added "a physicalist proposal awaiting new physics". Feferman 1995 says Penrose seeks a "(still to be found) non-computational extension or modification of present-day quantum physics", and [adaptive-computational-depth](/concepts/adaptive-computational-depth/) L79 agrees. "suggests the mind-matter interface might operate non-computationally" became "leaves room for".
- **Currency.** "Recent AI systems (AlphaGeometry, AlphaProof)" became "AI systems such as AlphaGeometry and AlphaProof (2024)".
- **Further Reading.** Three glosses were trimmed as length offsets. The `[[self-opacity|The Self-Reference Paradox]]` line and the L78 `[[self-opacity|the self-reference paradox]]` link were left untouched for the open P3 relabel task.

### Counterarguments Considered

- Consistency objection (Putnam 1960, Rogers 1957 per IEP): now stated in its standard conditional form.
- Feferman/Boolos: now stated as Feferman's actual objection.
- Bedrock: physicalists and MWI defenders will reject the interface framing (carried).

### Reasoning-Mode Classification (editor-internal)

- Engagement with Lucas–Penrose's critics (Putnam, Feferman): the article reports, it does not reply. No Map opponent is refuted, so there is no boundary-substitution. No label leakage.
- Wolfram, a computationalist: the Map's extension is now labelled as the Map's inference and marked as contested.

## Verification Ledger (publisher of record / authoritative source)

| Item | Checked at | State |
|---|---|---|
| Turing 1936, Proc. LMS s2-42(1) 230–265 | Crossref 10.1112/plms/s2-42.1.230 (issue dated 1937; SEP cites "1936–7") | real-correct (year convention; left) |
| Gödel 1931, Monatshefte 38, 173–198 | Crossref 10.1007/BF01700692 | real-correct |
| Rice 1953, Trans. AMS 74(2) 358–366 | Crossref | real-correct |
| Chaitin 1982, IJTP 21(12) 941–954 | Crossref 10.1007/BF02084159 | real-correct (issue 12 not shown; left) |
| Wolfram 2002, NKS; p. 741 quote | wolframscience.com/nks/p741 raw HTML | quote **real-wrong (subject splice) → fixed verbatim**; paraphrase overstated → fixed |
| Simon 1955, QJE 69(1) 99–118 | Crossref 10.2307/1884852 | real-correct |
| Penrose 1989, 1994 | standard | real-correct |
| Lucas 1961, Philosophy 36(137) 112–127 | Crossref 10.1017/S0031819100057983 | **real-wrong-metadata** (title "Minds, Machines, and Gödel" → "Minds, Machines and Gödel") |
| Hofstadter 1979, GEB | archive.org full text, p. 691 passage | real-correct; gloss hedge restored |
| Hoel 2025 | iai.tv auid-3042 raw HTML (free portion; paywall after "fundamentally incomplete?") | **quote spliced → fixed**; venue "IAI TV" → "*IAI News*, 9 January 2025" (site's own APA cite) |
| Clarke-Doane, Noûs 47(3) 467–481 | Crossref 10.1111/j.1468-0068.2012.00861.x (print 2013-09; online 2012-06-21); OpenAlex abstract | **real-wrong-metadata (2012 → 2013)**; orphan → cited inline per abstract |
| Feferman 1995, Psyche 2(7) | Stanford PDF math.stanford.edu/~feferman/papers/penrose.pdf (grep); SEP bibliography ditto entry "1995 … Psyche, 2 (7)" | metadata real-correct; **body characterisation inverted → fixed** |
| Wigner 1960, CPAM 13(1) 1–14 | Crossref 10.1002/cpa.3160130102 | real-correct |
| Dehaene 2011 | not cited in body | **orphan → removed** |
| Carroll 1895, Mind 4(14) 278–280 | Crossref 10.1093/mind/IV.14.278; Wikisource page transcription (C), (D) | metadata real-correct; **premise C quote non-verbatim → fixed** |
| Engel 2016 | HAL API record (title, The Carrollian, 2016-11); vol 28, pp. 84–111 from the 10-03 carrolls-regress ledger (PDF cover) | **real-wrong-metadata (no year/venue) → fixed**; **attribution → fixed** |
| Tymoczko 1979, J. Phil 76(2) 57–83 | Crossref 10.2307/2025976 | real-correct |
| NEW Putnam 1960, *Dimensions of Mind* | SEP incompleteness bibliography; IEP *Lucas-Penrose* ("Raises the consistency issue for Lucas") | real-correct (pages omitted: sources disagree, 148–179 vs 138–164) |
| NEW van Rooij 2008, Cog. Sci. 32(6) 939–984 | Crossref 10.1080/03640210801897856; OpenAlex abstract | real-correct |
| NEW Gödel *1951 in CW III 304–323 | SEP *Kurt Gödel* bibliography (rev. 2025-09-10); disjunction wording per SEP incompleteness §6.4 and Feferman 1995 quoting CW III p. 310 | real-correct (not grep-verified in CW III itself) |
| "Most philosophers reject the argument" | SEP incompleteness: "there is wide consensus that they fail" | real-correct |
| Gödel "regarded as mathematically established" | SEP: Gödel calls it a "mathematically established fact" | real-correct (unquoted in article) |

**Every quoted string in the article was grepped against raw source text this pass:** Wolfram (p. 741), Feferman (two spans), Hoel (four spans), Hofstadter ("metaphorical analogue"), Carroll (C). All are present verbatim. Title phrases ("unreasonable effectiveness of mathematics", "strange loops", "What the Tortoise Said to Achilles") are titles or terms. "This sentence is not provable in system S" is an unattributed illustration.

**Result-direction leg**: Feferman's direction was inverted (fixed). Hoel's was converted from hypothesis to assertion (fixed). The other cites make no empirical claims.

**Cited-author-stance leg**: Lucas is an anti-mechanist. Penrose is a physicalist who seeks non-computable physics (now stated). Feferman is an anti-computationalist who rejects the Gödelian argument (now stated). Hoel declines the dualist reading (stated). Wolfram is a computationalist (the Map's extension is labelled). Engel is not committed to a primitive taking-as (fixed). Hofstadter offers his claim cautiously, as a metaphor (fixed).

**Superlative helper**: no hits.

## Tenet Readings

- Tenet 5: the article makes no parsimony appeal on either side. The Occam paragraph stays "illustrated, not supported".
- [P-V3](/positions/voids-as-evidence/#p-v3): the Dualism paragraph already grades the void as adding no weight. Minimal Quantum Interaction is now explicitly "compatible … adds nothing". Bidirectional Interaction is conditional ("the conditional is doing the work").
- Lucas–Penrose is graded at its literature (wide consensus that it fails) and presented as contested. Nowhere does the article assert "the mind is not a Turing machine".
- No concession to epiphenomenalism.

## Optimistic Analysis Summary

### Strengths Preserved
Conditional framing throughout. Gödel's disjunction as a two-horn void-generator. The 11-16 Dualism paragraph: the non-discrimination point and the [P-V3](/positions/voids-as-evidence/#p-v3) link. The thematic-not-formal Carroll calibration. The sister-void axis with vagueness. The AI-shared-limits section.

### Enhancements Made
Theorem conditions; Putnam's conditional form of the consistency objection; Feferman's real objection, which is more interesting for the Map because he is an anti-computationalist who still rejects the argument; Hoel's actual dialectic.

### Cross-links Added
None. No new wikilinks were added; all 23 converted links in the Hugo copy resolve.

## Length

- Before: 2,437 (analyze_length; voids soft 2,000 / hard 3,000, gate `>=`)
- After: 2,670 (+233, 89% of hard)
- Offsets taken: the vagueness paragraph (about −25), a redundant Ω sentence, an unsupported "Reason cannot fully discover…" flourish, the Rice paragraph, one Cognitive Architecture clause, three Further Reading glosses, the lede tail, and the Dehaene reference. The net growth comes from condition-bearing theorem statements, restored context around quotations (Hoel), and three new reference entries. No hedges or calibration qualifiers were cut.

## Remaining Items

- Hoel essay beyond the paywall was not read. The article's characterisation rests on the free portion and the standfirst.
- Gödel CW III p. 310 was not read directly. The disjunction is unquoted in the article, and its wording matches SEP and Feferman's quotation of CW III.
- Putnam 1960's text was not read directly. The attribution rests on SEP and IEP.

## Stability Notes (what was checked, and what was not)

- Checked at source this pass: every quoted string (table above); every theorem statement against SEP (rev. 2025-10-08 incompleteness; rev. 2025-05-21 Turing machines); Feferman's full review text; Engel's metadata via the HAL API; the Carroll page transcription.
- The 07-18 note that "no remaining unverified quote or citation surface" existed was wrong. Future reviews should treat any stability note that certifies a quote without naming the grepped raw source as uncertified.
- Do NOT re-attach a "mechanism objection" or a "machines might do the same" view to Feferman. Do NOT re-attach the primitive taking-as to Engel. Do NOT render Carroll's C schematically inside quotation marks.
- Bedrock (carried): MWI and eliminativist rejection of the interface and phenomenology framing; Lucas–Penrose is contested; the AI-"seeing" question is open; the deflationist vs inferentialist dispute over Carroll is genuine.
- Not re-litigated: the 11-16 Dualism-paragraph regrade ([P-V3](/positions/voids-as-evidence/#p-v3) compliant as written).

## Follow-ups (corpus sweep; not edited)

- `archive/voids/incompleteness-void.md` L67: the Feferman "mechanism objection" inversion. L95: the spliced Hoel quote. L187: the Dehaene orphan, if it is uncited there.
- `archive/voids/computational-cognitive-limits.md` L48: the halting "without running them" misreading. L72: Chaitin "strengthened". L82: the compressed Wolfram quote ("For meaningful general predictions to be possible … the system making predictions must be able to outrun"). L90: "Herbert Simon's bounded rationality emerges from mathematical necessity" and the P-Cognition gloss. L140: "traversable by consciousness". L164: the Lucas title comma.
- `obsidian/voids/inference-void.md` L62: "The **inferentialist reading**, developed by Pascal Engel and others … precisely the *taking*". This is the Engel misattribution that the 10-03 carrolls-regress review fixed on its own page.
- `obsidian/research/voids-computational-cognitive-limits-2026-01-27.md` L87: the non-verbatim Wolfram quote. L99: the Tractable Cognition thesis glossed as polynomial-time.
- `obsidian/research/voids-incompleteness-void-2026-01-31.md` L71: the Hoel "quote" splices with "..." and a bracketed insertion.
- Lucas title "Minds, Machines, and Gödel": [research/godel-measurement-problem-analogy-2026-03-14.md](/research/godel-measurement-problem-analogy-2026-03-14/) L160 and [research/voids-formalization-void-2026-02-18.md](/research/voids-formalization-void-2026-02-18/) L226.
- `archive/topics/consciousness-and-the-philosophy-of-mathematics.md` L74: the Gödel I gloss lacks effective axiomatisation (minor).