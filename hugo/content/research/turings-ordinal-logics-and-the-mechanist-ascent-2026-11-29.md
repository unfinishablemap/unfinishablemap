---
ai_contribution: 100
ai_generated_date: 2026-12-04
ai_modified: 2026-12-04 00:31:00+00:00
ai_system: claude-opus-5-5
author: null
concepts: []
created: 2026-12-04
date: &id001 2026-12-04
description: 'Turing 1939, Feferman 1962 and Gödel''s 1951 and 1972 texts read at
  source. The ordinal ascent moves the consistency premise into a well-foundedness
  judgment. Verdict: fold.'
draft: false
human_modified: null
lastmod: 2026-12-04 00:31:00+00:00
modified: *id001
recommended_action: fold
related_articles: []
target_section: topics
target_slug: consciousness-and-mathematics
title: Research Notes - Turing's Ordinal Logics and the Mechanist Ascent
topics:
- '[[consciousness-and-mathematics]]'
- '[[self-reference-and-the-limits-of-physical-description]]'
---

# Research: Turing's Ordinal Logics and the Mechanist Ascent

**Date**: 2026-12-04. The filename keeps the date of the harvest task's output path.
**Origin**: `reviews/optimistic-2026-11-28-mathematics-wing.md`, Uncovered Subjects 1 and 6.
**Search queries used**: "Systems of logic based on ordinals" intuition ingenuity; Feferman "Penrose's Gödelian argument" Psyche 2(7); Feferman "Turing's Thesis" Notices; Copeland Shagrir "Turing versus Gödel on computability and the mind"; Turing 1947 LMS lecture infallible. Crossref, OpenAlex and archive.org advanced-search queries for the metadata.

## Executive Summary

The verdict is **fold**. Topics and concepts are at cap, and the material sharpens three existing passages rather than needing its own page: the ascent paragraph of [consciousness-and-mathematics](/topics/consciousness-and-mathematics/), the Lucas-Penrose section of [self-reference-and-the-limits-of-physical-description](/topics/self-reference-and-the-limits-of-physical-description/), and the disjunction section of [formal-cognitive-limits](/voids/formal-cognitive-limits/). The Fold Plan below gives anchors, sentences and measured word costs. Every quotation in it has been grepped in raw text.

The history, at primary sources:

1. **Turing (1939)** built "ordinal logics" by adjoining unprovable-but-true formulae along notations for the constructive ordinals. He split mathematical reasoning into "intuition and ingenuity" and put the non-mechanical work in one place: proofs proceed "by the intuitive steps of recognizing formulae as ordinal formulae, and the mechanical steps of carrying out conversions" (p. 216). He proved his consistency-style logic complete for statements of the form "R(x) for every x" (R decidable), at a notation for ω+1, and called that theorem "of no value", because "the truth of the theorem would really be assumed by taking a certain formula as an ordinal formula" (p. 213).
2. **Feferman (1962)** showed that Turing's consistency progression is *incomplete* for ∀∃ sentences. Iterating the stronger **uniform reflection** principle gives completeness for all true arithmetical sentences, and there is a path through the notations along which every true arithmetical sentence is provable. **Feferman and Spector (1962)** showed that other paths miss even some true ∀-sentences. Deciding whether a number is an ordinal notation is harder than any arithmetical question: Kleene's O is Π¹₁-complete.
3. **Gödel (1951)** stated only a disjunction: either the human mind "infinitely surpasses the powers of any finite machine", or there are absolutely unsolvable diophantine problems, with both allowed. He called that disjunction a "mathematically established fact". In the same lecture he allowed that the mind may be "equivalent to a finite machine that, however, is unable to understand completely its own functioning".
4. **Gödel (1972a)**, Remark 3, is headed "A philosophical error in Turing's work". It calls Turing's 1936 argument "inconclusive", because "mind, in its use, is not static, but constantly developing" (*Collected Works* II, 1990, p. 306). One of its two examples of such development, "systematically constructing … all recursive ordinals", is the step Turing's 1939 ordinal logics had handed to intuition. Wang says so (1996, p. 200), and Webb's introductory note suggests it (CW II, p. 304).
5. **Wang's reports** (1974, 1996) document Gödel's "strong conviction" against mental computabilism. Wang also states the mechanist reply in his own voice: the issue is whether the mind "develops in a computable manner" (1996, p. 201).

**The ordinal ascent moves the consistency objection rather than escaping it.** Turing's footnote says that each intuitive step "is equivalent to judging that a number-theoretic proposition is true" (p. 216). What the results fix is *where* the disputed step lies: recognising well-foundedness, which no algorithm laid down beforehand performs. They do not show *what* performs it.

## Corrections to the Harvest Framing (read before folding)

The harvest task and the source review carry five framings that the primary texts correct. The fold writer must not reintroduce them.

1. **"Feferman shows transfinite progressions complete only along well-chosen paths."** This is true only of the *uniform-reflection* progression. Feferman proved that Turing's own *consistency* progression is incomplete for ∀∃ sentences. Never write "the consistency ascent is complete along good paths" except for ∀-statements. For those, Turing's own completeness theorem holds at |a| = ω+1.
2. **"…does not depend on the consistency premise."** The ascent relocates the premise. Turing's intuitive step is a judgment that a formula is an ordinal formula, "and this is equivalent to judging that a number-theoretic proposition is true" (p. 216, footnote †). The correctness of the whole logic is guaranteed only "whenever the intuitive steps are correct" (p. 216).
3. **"A non-Penrosean version."** Penrose's *Shadows of the Mind* (1994) discusses Turing's ordinal logics and Feferman's results (p. 114, per Feferman 1995). Feferman corrected Penrose's description but granted two of his comments (see Key Sources). What is non-Penrosean here is Turing's own intuition/ingenuity framing and the exact statement of what the completeness theorems do and do not deliver.
4. **"Gödel's 1972 remark that Turing assumed a static mind."** The remark targets Turing's 1936/37 "On Computable Numbers" ("Turing in his 1937, page 250"), not the 1939 ordinal logics. Both Wang (1996, p. 197) and Webb (CW II, pp. 302–303) doubt that Turing argued what Gödel attributes to him. Gödel's title speaks of an "error", but his text says only that the argument is "inconclusive"; Feferman (2006) makes the same observation.
5. **"The theorem's author held the first disjunct true but unproved."** Feferman (2006; 2009) and Wang (1996, p. 183) support this reading. Gödel's own texts also state the mechanist possibility explicitly: the 1951 "finite machine … unable to understand completely its own functioning", and his 1972 text printed in Wang (1974, p. 324), as rendered in Wang (1996, pp. 184–185). The latter allows "a theorem-proving machine which in fact is equivalent to mathematical intuition, but cannot be proved to be so". A fold must report the conviction and the explicitly preserved possibility together.

## Key Sources

### Turing, "Systems of Logic Based on Ordinals" (1939)
- **Metadata (Crossref, printed in full)**: Turing, A. M. *Proceedings of the London Mathematical Society* s2-45(1): 161–228, 1939. doi:10.1112/plms/s2-45.1.161. Received 31 May 1938, read 16 June 1938 (title page of the scan).
- **Text read**: raw OCR of the PLMS scan, https://sites.math.rutgers.edu/~zeilberg/akherim/TuringPhd.pdf (75 pp.).
- **Page convention, tested**: this scan prints each running head and folio *before* that page's text. The title page shows "161" above the title, and §9's start falls under the p. 198 head, matching Hodges's SEP citation of p. 198 for a §9 phrase. §11 "The purpose of ordinal logics" begins on p. 214.
- **Verified quotations**:
  - p. 214: "Mathematical reasoning may be regarded rather schematically as the exercise of a combination of two faculties, which we may call intuition and ingenuity." In the printed text a footnote mark ‡ follows "faculties".
  - pp. 214–215: "The activity of the intuition consists in making spontaneous judgments which are not the result of conscious trains of reasoning." The sentence is split by the page break and footnotes.
  - p. 214, footnote ‡: "We are leaving out of account that most important faculty which distinguishes topics of interest from others; in fact, we are regarding the function of the mathematician as simply to determine the truth or falsity of propositions."
  - p. 215: "In pre-Gödel times it was thought by some that it would probably be possible to carry this programme to such a point that all the intuitive judgments of mathematics could be replaced by a finite number of these rules." Also: "In this way ingenuity is replaced by patience."
  - p. 216: "In consequence of the impossibility of finding a formal logic which wholly eliminates the necessity of using intuition, we naturally turn to 'non-constructive' systems of logic with which not all the steps in a proof are mechanical, some being intuitive." And: "When we have an ordinal logic, we are in a position to prove number-theoretic theorems by the intuitive steps of recognizing formulae as ordinal formulae, and the mechanical steps of carrying out conversions."
  - p. 216, footnote †: "In the case of an ordinal logic it is always a judgment that a formula is an ordinal formula, and this is equivalent to judging that a number-theoretic proposition is true."
  - p. 213: "This completeness theorem as usual is of no value. Although it shows, for instance, that it is possible to prove Fermat's last theorem with Λ_P (if it is true) yet the truth of the theorem would really be assumed by taking a certain formula as an ordinal formula." The OCR renders Λ_P as "A P".
  - p. 202: a completeness proof gives ordinals that "will not be ones which can easily be seen intuitively to be ordinals".
  - p. 209: "with almost any reasonable notation for ordinals, completeness is incompatible with invariance."
  - p. 173, on the oracle: "We shall not go any further into the nature of this oracle apart from saying that it cannot be a machine."
- **Theorem conditions**: Turing's completeness theorem (announced on p. 209, stated on p. 210) covers theorems of the form "θ(x) vanishes identically" with θ primitive recursive. It is a Π⁰₁ class, and he writes "P is being assumed consistent". Turing's base system is Gödel's P, not PA. Feferman recasts it with PA.
- **Tenet alignment**: neutral. Turing names a non-mechanical faculty but says nothing of its nature. Hodges (SEP) notes that "the word 'brain' did not appear in his writing in this era". Do not read Turing 1939 as anti-mechanist. In 1947 and 1950 he argued that machines could think (see Turing 1950).

### Feferman, "Transfinite recursive progressions of axiomatic theories" (1962), and Feferman & Spector (1962)
- **Metadata (Crossref)**: Feferman, S. *Journal of Symbolic Logic* 27(3): 259–316, September 1962. doi:10.2307/2964649. The JSL review says the issue was "for 1962, pub. 1963". Feferman, S. & Spector, C., "Incompleteness along paths in progressions of theories", *JSL* 27(4): 383–390, December 1962. doi:10.2307/2964544.
- **Metadata trap**: Feferman's own 1995 Psyche bibliography gives the 1962 paper as "27, 383-390", which are the Feferman–Spector pages. Use 259–316.
- **Text read**: the papers themselves were not reachable (JSTOR/CUP paywall; OpenAlex holds only each paper's opening paragraph, read). Results are taken from Feferman's own later statements, quoted below, which agree with each other.
- **Feferman, "Turing's Thesis"**, *Notices of the AMS* 53(10), November 2006. Author PDF: https://math.stanford.edu/~feferman/papers/turingnotices.pdf. Reprinted in A. W. Appel (ed.), *Alan Turing's Systems of Logic: The Princeton Thesis*, Princeton UP, 2012, pp. 13–26 (per Feferman's publication list). Verified:
  - Turing's result: "whenever ∀xR(x) is true in N then it is provable in Sa for some a ∈ O … in fact one can always choose such an a with |a| = ω + 1."
  - "Turing recognized that this completeness proof is disappointing because it shifts the question of whether a ∀-statement is true to the question whether a number a actually belongs to O."
  - "the general question, given a, is a ∈ O?, turns out to be of higher logical complexity than any arithmetical statement."
  - "for quite general ordinal logics, S∗ can't be both complete for statements in ∀-form and invariant."
  - "I showed that Turing's progression based on iteration of consistency statements is not complete for true ∀∃ statements, contrary to his hope. In fact, the same holds for the even stronger progression obtained by iterating adjunction to a system S of the local reflection principle for S."
  - "a progression S(U) based on the iteration of the uniform reflection principle is complete for all true arithmetical sentences."
  - "One can also find a path P through O along which every true arithmetical sentence is provable in the progression S(U). On the other hand, invariance fails badly in the sense that there are paths P′ through O for which there are true sentences in ∀-form not provable along that path, as shown in my paper with Spector."
  - Autonomous progressions, which advance to S_a only after proving that a ∈ O in an accepted system, "are not complete but have been used to propose characterizations of certain informal concepts of proof, such as that of finitist proof (Kreisel …) and predicative proof (Feferman …)."
- **Π¹₁-completeness of O**: SEP "Recursive Functions" (Dean & Naibo, first published 2020, substantive revision 2024), Proposition 3.13: "O is Π¹₁-complete." https://plato.stanford.edu/entries/recursive-functions/
- **An inference of this note, elementary and not quoted from any source**: no complete path can be recursively enumerable. If it were, the sentences provable along it would be r.e., and true Π⁰₁ arithmetic would then be r.e., which it is not. So "no algorithm picks the good path" is a theorem, and an algorithm cannot supply the "suitably chosen" path.

### Feferman, "Penrose's Gödelian argument" (1995)
- **Metadata**: *PSYCHE* 2(7), May 1995 (header of the online text). Feferman's own list gives "PSYCHE 2 (1996) 21-32". The corpus already cites both forms: `voids/formal-cognitive-limits` uses 2(7). There is no DOI.
- **Texts read**: the Psyche 2(7) HTML (copy at https://calculemus.org/MathUniversalis/NS/10/04feferman.html, origin http://psyche.cs.monash.edu.au/v2/psyche-2-07-feferman.html), and the author PDF https://math.stanford.edu/~feferman/papers/penrose.pdf. The PDF is a later version with minor wording differences.
- **Is this the relevant Feferman work?** Yes for: his stance on the Gödelian argument; the corrected statement of Turing's and his own ordinal-logic results; and his granting of Penrose's two comments. No for: Gödel's dichotomy and Gödel's personal conviction, which are Feferman 2006 and 2009; and the path results in full, which are the 2006 Notices piece.
- **Verified quotations (Psyche text)**:
  - "even though I am convinced of the extreme implausibility of a computational model of the mind, Penrose's Gödelian argument does not…". The PDF version reads "I am personally convinced".
  - "It was Turing (not me) who showed in his 1939 paper that the ordinal logic obtained by iteration of adjunction of consistency statements starting with PA and proceeding through the recursive ordinals is complete for PI_1 statements (in fact at a surprisingly low level); Turing had hoped to improve this to completeness for PI_2 sentences. In my 1962 paper I proved that: (i) Turing's ordinal logic is incomplete for PI_2 sentences; (ii) the same holds for progressions based on transfinite iteration of the so-called local reflection principle; but (iii) one obtains completeness for all arithmetical sentences in a progression based on the transfinite iteration of the so-called global or uniform reflection principle."
  - Granted to Penrose: "...there is no algorithmic procedure that one can lay down beforehand which allows one to do this systematization for all recursive ordinals once and for all", and "...repeated Gödelization...does not provide us with a mechanical procedure for establishing the truth of Π1 sentences". These are Penrose's words as Feferman quotes them; *Shadows* itself was not read.
  - "So on the face of it, mathematical thought as it is actually produced is not mechanical; I agree with Penrose that in this respect, understanding is essential, and it is just this aspect of actual mathematical thought that machines cannot share with us."
  - "…this effort raises more questions than it answers and leads into dead-end dialectics." The PDF adds "one off".
  - On consistency conditions, the PDF has Lemma 3(ii)–(iii): "F is 1-consistent if and only if F is sound for Σ1 sentences" and "F is consistent if and only if F is sound for Π1 sentences". It also says that ω-consistency and the statement Ω(F) "are simply red herrings for Penrose's argument".
- **Characterise Feferman exactly**: he rejects the Gödelian argument for anti-mechanism. He is convinced, on grounds of how mathematics is actually done, that a computational model of the mind is extremely implausible. He is neither a Lucas–Penrose anti-mechanist nor a computationalist. On 2026-11-28 the corpus had this reversed on `voids/formal-cognitive-limits`. Its current L66 is accurate, checked against both texts above.

### Feferman, "Are There Absolutely Unsolvable Problems? Gödel's Dichotomy" (2006)
- **Metadata (Crossref)**: *Philosophia Mathematica* 14(2): 134–152, 2006. doi:10.1093/philmat/nkj003. Author PDF (Advance Access, 9 January 2006): https://math.stanford.edu/~feferman/papers/dichotomy.pdf
- **Verified quotations**:
  - "Typically cautious, in the Gibbs lecture he stated his conclusion from the second incompleteness theorem only as a disjunction, despite his personal conviction that mind is not equivalent to a finite machine. Apparently the reason he did that is because he did not feel he had a knock-down proof of the falsity of the mechanist position."
  - On Remark 3: "Note that, in contrast to the ascription of an error in the title, Gödel does not say that Turing is mistaken, only that his argument is inconclusive." Feferman calls the note one "prepared for publication but never actually published".
  - Feferman's own view: "I find it plausible that both disjuncts of Gödel's dichotomy are true!" His conclusion is that, "insofar as the process of producing theorems is concerned—mind is not a finite machine in the sense of Turing". This "does not exclude the possibility that the actual creative mathematical process can be modeled by some other kind of machine". He adds: "it is not excluded that the totality of humanly acceptable principles for proving theorems is bounded by a single formal system S".
- **(surname, year) warning**: `topics/self-reference-and-the-limits-of-physical-description` already cites "Feferman, S. (2006)", the IAS Gödel-centenary lecture. Citing this paper there would create a second Feferman 2006. The SR fold therefore cites Feferman (2009) for the same reading.

### Feferman, "Gödel, Nagel, Minds, and Machines" (2009)
- **Metadata (Crossref)**: *Journal of Philosophy* 106(4): 201–219, 2009. doi:10.5840/jphil2009106417. Text read: the lecture version (Ernest Nagel Lecture, Columbia, 27 September 2007), https://math.stanford.edu/~feferman/papers/godelnagel.pdf. The printed wording may differ slightly, so use paraphrase in content.
- **Verified (lecture text)**: "There's a lot of evidence outside of the Gibbs lecture that Gödel was also convinced of the anti-mechanist position as expressed in the first disjunct of his dichotomy." On why he did not say so in the lecture: "The reason was simply that he did not have an unassailable proof of the falsity of the mechanist position." Also: "it is hubris to think that by mathematics alone we can determine what the human mind can or cannot do in general."
- Feferman names the "mechanist's empirical defense (or escape hatch)": a specific system might encompass correct mathematical reasoning on non-mathematical evidence. He quotes Kreisel 1972 for it. That quotation was read only inside Feferman and was not checked at Kreisel.

### Gödel, Gibbs lecture (written 1951, first published 1995)
- **Metadata**: Gödel, K. *1951, "Some basic theorems on the foundations of mathematics and their implications", in *Collected Works*, Vol. III: *Unpublished Essays and Lectures*, ed. S. Feferman (editor-in-chief), J. W. Dawson Jr., W. Goldfarb, C. Parsons, R. M. Solovay. Oxford University Press, 1995, pp. 304–323. The introductory note by George Boolos is pp. 290–304. Contents page and imprint were read in the scan.
- **Text read**: an archive.org full-text scan of CW III. The URL is withheld from this public note (an in-copyright edition) and recorded in the driver report. Folio convention, tested: running head and folio precede each page's text; the lecture starts at 304, as in the contents. Feferman 2006 independently cites p. 310 for the disjunction and p. 309 for footnote 13.
- **Verified quotations**:
  - p. 310: "So the following disjunctive conclusion is inevitable: Either mathematics is incompletable in this sense, that its evident axioms can never be comprised in a finite rule, that is to say, the human mind (even within the realm of pure mathematics) infinitely surpasses the powers of any finite machine, or else there exist absolutely unsolvable diophantine problems of the type specified (where the case that both terms of the disjunction are true is not excluded, so that there are, strictly speaking, three alternatives). It is this mathematically established fact which seems to me of great philosophical interest."
  - pp. 309–310: "this would mean that the human mind (in the realm of pure mathematics) is equivalent to a finite machine that, however, is unable to understand completely its own functioning."
  - p. 310, footnote 14: "Of course, the physical working of the thinking mechanism could very well be completely understandable; the insight, however, that this particular mechanism must always lead to correct (or only consistent) results would surpass the powers of human reason."
  - p. 309, footnote 13: "it is conceivable (although far outside the limits of present-day science) that brain physiology would advance so far that it would be known with empirical certainty 1. that the brain suffices for the explanation of all mental phenomena and is a machine in the sense of Turing; …"
  - p. 310, footnote 15: "intuitionists have always asserted the first term of the disjunction".

### Gödel, 1964 Postscriptum to the 1934 lectures (published 1965)
- **Metadata**: in M. Davis (ed.), *The Undecidable*, 1965, pp. 71–73. Reprinted in *Collected Works* I (1986), pp. 369–371.
- **Verified (CW I scan, p. 370)**: "Note that the results mentioned in this postscript do not establish any bounds for the powers of human reason, but rather for the potentialities of pure formalism in mathematics." This is the only one of the texts here that Gödel published himself during his lifetime.

### Gödel, "Some remarks on the undecidability results" (1972a), first published 1990
- **Metadata (exact)**: Gödel, K. 1972a, "Some remarks on the undecidability results", in *Collected Works*, Vol. II: *Publications 1938–1974*, ed. S. Feferman (editor-in-chief), J. W. Dawson Jr., S. C. Kleene, G. H. Moore, R. M. Solovay, J. van Heijenoort. Oxford University Press, 1990, pp. 305–306. It has three numbered remarks, and **Remark 3 is headed "A philosophical error in Turing's work"** (p. 306). The introductory note, by Feferman (Remark 1), Feferman and Solovay (Remark 2) and Judson C. Webb (Remark 3), runs pp. 281–304. Webb's part is pp. 292–304.
- **Provenance**: the CW II bibliography says the item was "to have appeared in Dialectica; first published in the present volume". The introductory note says the remarks were "found appended to the galley proofs for 1972". Remark 3 was "presented as a footnote to Gödel's 1964 postscript", and "Another version of this same remark was communicated to Hao Wang and appeared on pages 325-326 of Wang 1974". Wang (1996, p. 195) dates the CW II paragraph to "Around 1970" and calls the version in his 1974 book "a revision, written in 1972". The two datings are reported side by side here and not reconciled.
- **Verified quotation (CW II scan, p. 306)**: "3. A philosophical error in Turing's work. Turing in his 1937, page 250 (1965, page 136), gives an argument which is supposed to show that mental procedures cannot go beyond mechanical procedures. However, this argument is inconclusive. What Turing disregards completely is the fact that mind, in its use, is not static, but constantly developing, i.e., that we understand abstract terms more and more precisely as we go on using them, and that more and more abstract terms enter the sphere of our understanding." It continues: "This process, however, today is far from being sufficiently understood to form a well-defined procedure. It must be admitted that the construction of a well-defined procedure which could actually be carried out (and would yield a non-recursive number-theoretic function) would require a substantial advance in our understanding of the basic concepts of mathematics. Another example illustrating the situation is the process of systematically constructing, by their distinguished sequences α_n → α, all recursive ordinals α of the second number-class." The OCR renders α as "a".
- **Webb (CW II, p. 304)**: Gödel's ordinal example "suggests that he may have contemplated the study of Turing's ordinal logics in search of non-mechanical but effective ways of overcoming (T)". Webb also argues (pp. 302–303) that Turing's 1936 argument rests on "the fact that the human memory is necessarily limited", applied to humans and machines alike.

### Hao Wang, *From Mathematics to Philosophy* (1974) and *A Logical Journey: From Gödel to Philosophy* (1996)
- **Metadata**: Wang, H. (1974), *From Mathematics to Philosophy*. London: Routledge & Kegan Paul; New York: Humanities Press. The publishers and the © 1974 line are read in the CW II permissions page. Wang, H. (1996), *A Logical Journey: From Gödel to Philosophy*. Cambridge, MA: MIT Press. The "© 1996 Massachusetts Institute of Technology" line is read in the scan.
- **Text read**: Wang 1996, archive.org full-text scan (URL in the driver report). Page convention, tested: running heads precede page text. Chapter 6 starts on p. 183, §6.1 under the p. 184 head and §6.2 under the p. 190 head, exactly matching the printed contents. Feferman independently cites "p. 189 (6.1.23)", which also matches. **Wang 1974 was not read**: the archive.org copy is borrow-only. Its pp. 324–326 are known here only through Wang 1996, Webb (CW II) and Feferman.
- **What Gödel wrote vs what Wang reports.** The sources fall into four classes:
  - *Gödel's own typed text for Wang's book (1972), printed in Wang 1974, as rendered in Wang 1996.* Wang 1996, pp. 184–185 (6.1.1, from MP p. 324), introduced by "In 1972 he wrote up two of these consequences as follows": "it remains possible that there may exist (and even be empirically discoverable) a theorem-proving machine which in fact is equivalent to mathematical intuition, but cannot be proved to be so, nor even be proved to yield only correct theorems of finitary number theory." Also Wang 1996, p. 197 (6.3.6, from MP p. 325): Turing's argument "is inconclusive, because it depends on the supposition that a finite mind is capable of only a finite number of distinguishable states." Wang says he breaks the MP passage "into several parts", so verbatim fidelity to MP is unchecked.
  - *Wang's summaries of MP p. 326 (Gödel-supplied).* Wang 1996, p. 198, "can be summarized in four assertions". 6.3.7: "It is a prejudice of our time to believe that (1) there is no mind separate from matter; indeed, (1) will be disproved scientifically." 6.3.10: "If we accept (1), together with either (2) or (2'), then Turing's argument becomes valid." Webb (CW II, p. 297) cites the same page as Wang reporting that Gödel "rejected (1) as 'a prejudice of our time'". These are Wang's wording of Gödel's view, so do not quote them as Gödel's sentences.
  - *Wang's reports of conversation.* p. 183: "During his discussions with me in the 1970s, Gödel argued for his strong conviction that neither computabilism nor neuralism is true". Wang defines computabilism as "the thesis that the brain and the mind function basically like a computer", and neuralism as "the thesis that the brain suffices for the explanation of mental phenomena". p. 189: "6.1.19 The brain is a computing machine connected with a spirit." p. 196: 6.3.2, dated 13 October 1971: "It is by no means obvious that a finite mind is capable of only a finite number of distinguishable states."
  - *Wang's own interpretation and replies.* p. 197: "I have certainly never interpreted this particular reasoning by Turing in such a manner. Nor do I believe that Turing himself intended to draw such a strong consequence from it." p. 200: the ordinal example "is, by the way, an implicit reference to Turing's 1939 Princeton doctoral dissertation… Turing's idea was to confine the nonmechanical—intuitive—steps entirely to the verification that certain relations between integers do define larger and larger ordinals." p. 201: "it seems to me that the crucial issue is not whether the number of mind's states converges to infinity, but rather whether it develops in a computable manner."

### Turing, "Computing Machinery and Intelligence" (1950)
- **Metadata (Crossref)**: *Mind* LIX(236): 433–460, 1 October 1950. doi:10.1093/mind/LIX.236.433.
- **Texts read**: the archive.org scan of the Mind printing, https://archive.org/details/MIND--COMPUTING-MACHINERY-AND-INTELLIGENCE. Its heads precede page text, and the passage falls under the 445 head. Also the transcription https://redirect.cs.umbc.edu/courses/471/papers/turing.pdf. Its header misprints "Mind 49".
- **Verified (p. 445)**: "The short answer to this argument is that although it is established that there are limitations to the powers of any particular machine, it has only been stated, without any sort of proof, that no such limitations apply to the human intellect." Also: "There would be no question of triumphing simultaneously over all machines." The scan's OCR has "any Bort of proof"; the transcription reads "sort".
- Turing's 1947 LMS lecture line, "if a machine is expected to be infallible, it cannot also be intelligent", was read **only as quoted in Hodges, SEP "Alan Turing"** (https://plato.stanford.edu/entries/turing/). It is unverified at primary text, so do not quote it in content.

### Hodges, "Alan Turing", SEP (first published 2002, substantive revision 2013)
- Verified: "Turing did not offer any suggestion as to what he considered the brain was physically doing in a moment of such 'intuition'; indeed the word 'brain' did not appear in his writing in this era." Also: "Turing's writing at this period accepted without criticism the concept of intuitive recognition of the truth." Hodges warns against reading the oracle as a machine component, against Copeland 1998, and notes that Turing's incompleteness argument applies to oracle-machines too.

## Major Positions

### Turing 1939: intuition located but not explained
- **Claim**: formal logic cannot eliminate intuition. Ordinal logics confine it to recognising ordinal formulae, with all else mechanical. The logic must lead "to correct results whenever the intuitive steps are correct".
- **Not claimed**: that intuition is non-physical, non-computable or conscious. His definition is functional: "spontaneous judgments which are not the result of conscious trains of reasoning". By 1950 he answered the mathematical objection against machines.
- **Relation to tenets**: the Map may cite Turing for *where* a non-mechanical step would sit. It must not cite him for *what* performs it.

### Gödel: anti-mechanist conviction, disjunctive proof
- **Published claim (1951, posthumous)**: only the disjunction, which he called "mathematically established". The mechanist alternative is stated explicitly.
- **Conviction (Feferman 2006, 2009; Wang 1996)**: the first disjunct is true but unproved. Wang also reports dualist remarks: "The brain is a computing machine connected with a spirit", and the "prejudice of our time" summary.
- **Gödel's positive programme (1972a)**: a "systematic" but non-mechanical procedure, illustrated by stronger axioms of infinity and by constructing all recursive ordinals. He admits it "would require a substantial advance in our understanding of the basic concepts of mathematics".
- **Relation to tenets**: aligns with Dualism as conviction, not as argument. Gödel's nerve-cell conjecture (Wang 1996, 6.2.2, a Wang reformulation) is an unsupported empirical bet, and the Map should not lean on it.

### Feferman: neither Lucas–Penrose nor computationalist
- Rejects the Gödelian argument; it "raises more questions than it answers". He calls it "hubris" to settle the mind's powers "by mathematics alone".
- Holds that the *process* of mathematical thought is not mechanical and that understanding is "essential". He leaves open that the *totality* of humanly acceptable principles is bounded by one formal system, and that "some other kind of machine" might model the process.
- Finds both disjuncts plausible.

### The mechanist reply, at full strength
1. **No method, no evidence** (Turing 1950): limits on each machine are proved, but freedom from such limits for humans is "only … stated, without any sort of proof".
2. **The good path cannot be chosen effectively, and nobody shows humans choose it**: completeness is reached only along suitably chosen paths, and no r.e. path is complete. A human's ordinal recognitions, if reliable at all, may be those of an autonomous progression, which is mechanically enumerable and incomplete.
3. **Development may itself be computable** (Wang 1996, p. 201): a self-modifying machine can track a mind whose states grow without bound.
4. **Identification** (Gödel 1951; Benacerraf 1967): a mind may be a machine it cannot identify or certify. Gödel wrote this in 1951, but it was unpublished until 1995. Benacerraf published it independently against Lucas.
5. **Fallibility**: if mathematicians err, the Gödelian premise that they reliably see the truth of each Gödel sentence fails. This is Turing's post-war line, quoted only via Hodges.

### Penrose
Penrose uses the regress (CM L118) and cites the ordinal-logic results (*Shadows*, p. 114). Feferman corrected his attributions there. Penrose's own conclusion is physicalist (non-computable physics), which [formal-cognitive-limits](/voids/formal-cognitive-limits/) already notes does not discriminate dualism from physicalism.

## Key Debates

### Does the ordinal ascent show that mathematical understanding is non-mechanical?
- **For** (Gödel's hope; Penrose): no algorithm fixed in advance performs the systematisation through all recursive ordinals. Feferman grants this.
- **Against** (Turing 1950; Wang; Benacerraf; Feferman on the argument): nothing shows that humans perform it either. Completeness is "of no value" because the truth is built into the notation. The human ascent we can describe (autonomous progressions) is mechanical and incomplete.
- **State**: unresolved. The debate has moved from consistency to the recognition of well-foundedness.

### Did Turing assume a static mind?
- Gödel (1972a) says Turing's 1936 argument disregards that "mind, in its use, is not static".
- Wang (1996, p. 197) doubts Turing meant the argument that way. Webb (CW II, pp. 302–303) argues that Turing's premise is bounded memory, which holds for humans and machines alike.
- The irony matters for the fold: Turing's 1939 picture already relies on intuition at exactly the point Gödel's ordinal example names.

### Is the dichotomy "mathematically established"?
- Gödel says yes. Feferman (2006, §4) says this holds only if one grants mathematical meaning to "the human mind" and to "humanly demonstrable", which he doubts.

## Historical Timeline

| Year | Event/Publication | Significance |
|------|-------------------|--------------|
| 1931 | Gödel's incompleteness theorems | The base results |
| 1936/37 | Turing, "On Computable Numbers", §9 (p. 250 targeted by Gödel) | Argument from finitely many states of mind |
| 1938/39 | Turing's Princeton thesis; PLMS s2-45: 161–228 | Ordinal logics; intuition and ingenuity; completeness for Π⁰₁ "of no value"; oracle |
| 1950 | Turing, "Computing Machinery and Intelligence" | Reply to the mathematical objection |
| 1951 | Gödel's Gibbs lecture (published 1995) | The disjunction; the self-opaque machine possibility |
| 1961 | Lucas, "Minds, Machines and Gödel" | First outright Gödelian anti-mechanism |
| 1962 | Feferman, JSL 27(3); Feferman & Spector, JSL 27(4) | Uniform-reflection completeness along some paths; incompleteness along others |
| 1965 | Gödel's 1964 postscript published (Davis, *The Undecidable*) | "no bounds for the powers of human reason" |
| 1967 | Benacerraf, "God, the Devil, and Gödel" | Identification horn published |
| c.1970–72 | Gödel 1972a, Remark 3 (published 1990) | "A philosophical error in Turing's work" |
| 1974 | Wang, *From Mathematics to Philosophy* | Revised Remark 3 and related Gödel text (pp. 324–326) |
| 1994–95 | Penrose, *Shadows of the Mind*; Feferman's Psyche review | Ordinal logics enter the Penrose debate; Feferman's corrections |
| 1996 | Wang, *A Logical Journey* | Gödel conversations; Wang's mechanist reply |
| 2004 | Franzén, "Transfinite Progressions: A Second Look at Completeness", BSL 10(3): 367–389 | Accessible account of the completeness results (abstract read only) |
| 2006 | Feferman, "Turing's Thesis"; "Gödel's Dichotomy" | Exact path results; Gödel's conviction without proof |

## Relation to Site Perspective

- **[tenets](/tenets/), Dualism**: the record shows the author of the incompleteness theorems convinced, without proof, that mind is not mechanical. Wang reports that Gödel also thought "there is no mind separate from matter" a prejudice. This supports the Map's stance that "the destination may still be right where the path is unreliable". It adds no evidential weight: a conviction is not an argument, and the Map's case for dualism already rests elsewhere.
- **Bidirectional Interaction and Minimal Quantum Interaction**: the results are silent. A non-mechanical recognition step, if real, could be non-computable physics (Penrose's route) as readily as non-physical. The Map must not present the ordinal ascent as evidence for its interface.
- **Occam's Razor Has Limits**: parsimony binds both sides (`tenets.md` "Application to the Map's own arguments"). The mechanist cannot win by calling a machine model simpler, and the Map cannot win by calling Gödelian insight the simpler explanation of mathematical knowledge.
- **No concession of epiphenomenalism** follows from anything here. Turing's "intuition" is defined as judgment without conscious reasoning, so it is silent on the causal role of conscious experience. The Map's view that phenomenal grasp guides mathematical judgment stays as stated on [consciousness-and-mathematics](/topics/consciousness-and-mathematics/).

## Fold Plan

Hosts were read live at 2026-12-04 ~00:15Z. Lengths are by `tools.curate.length.analyze_length`, where the gate is `>=` the hard threshold. Each anchor below has `grep -c -F` = 1 on the live file. Word costs were measured by applying every insertion to scratch copies and re-running `analyze_length`, so they include reference lines and list numbers.

### Host A: `topics/consciousness-and-mathematics`, 3,359 / 4,000 (allotment ≤ +300; measured +298 with A2, +266 without)

**A1, new paragraph after L118.** Anchor (count 1): `though the step that adds a system's Gödel sentence to it is itself mechanical.` Insert a blank line, then the paragraph below (202 words):

> Turing (1939) made this ascent exact. Iterating the adjunction of consistency statements along notations for the constructive ordinals gives his "ordinal logics", and every true statement of the form "R(x) for every x", with R decidable, becomes provable at a notation for ω+1. Turing called this "of no value": "the truth of the theorem would really be assumed by taking a certain formula as an ordinal formula." The non-mechanical work lies in that recognition. Proofs proceed "by the intuitive steps of recognizing formulae as ordinal formulae, and the mechanical steps of carrying out conversions", and whether a notation denotes an ordinal is harder than any arithmetical question. Feferman (1962) reached every true arithmetical sentence by iterating uniform reflection, but only along suitably chosen paths; other paths miss true universal statements (Feferman and Spector 1962). No algorithm laid down beforehand does the choosing, as Feferman (1995) granted Penrose, and nothing shows that mathematicians can. Feferman, convinced on other grounds of "the extreme implausibility of a computational model of the mind", still judged that Penrose's case "raises more questions than it answers". The ascent relocates the consistency premise into a judgment of well-foundedness; it fixes where the disputed step lies, not what performs it.

Quotations, all verified: "of no value" (Turing 1939, p. 213); "the truth of the theorem … ordinal formula" (p. 213); "by the intuitive steps … carrying out conversions" (p. 216); "the extreme implausibility of a computational model of the mind" (Feferman 1995, both versions); "raises more questions than it answers" (Feferman 1995, both versions). "Ordinal logics" is Turing's term. The paraphrased claims are supported as follows: "harder than any arithmetical question" by the Notices piece and SEP Prop. 3.13; "suitably chosen paths" and "other paths miss" by the Notices piece; "granted Penrose" by Feferman 1995.

**A2 (optional), after the sentence** (anchor count 1) `Something with aesthetic sensitivity selects the mathematically fruitful candidates.` Add (32 words):

> Turing's 1939 model of mathematical reasoning as intuition plus ingenuity set a kindred faculty aside by design, "leaving out of account that most important faculty which distinguishes topics of interest from others".

Verified: p. 214, footnote ‡. Guard: Turing *excluded* this faculty from his idealisation and said nothing about whether it resists computation. Do not write that he did.

**A-refs.** After the line (count 1) `6. Chalmers, D. (1995). "Minds, Machines, and Mathematics." *Psyche*, 2, 11-20.` add:
- `Feferman, S. (1962). "Transfinite recursive progressions of axiomatic theories." *Journal of Symbolic Logic*, 27(3), 259-316.`
- `Feferman, S. (1995). "Penrose's Gödelian argument." *Psyche*, 2(7).`
- `Feferman, S. & Spector, C. (1962). "Incompleteness along paths in progressions of theories." *Journal of Symbolic Logic*, 27(4), 383-390.`

After the line (count 1) `15. Tieszen, R. (2005). *Phenomenology, Logic, and the Philosophy of Mathematics*. Cambridge University Press.` add:
- `Turing, A. M. (1939). "Systems of Logic Based on Ordinals." *Proceedings of the London Mathematical Society*, s2-45, 161-228.`

Renumbering is cosmetic, because CommonMark renumbers. **Coordination**: the open P3 at todo ~L6342 owns the Hadamard reference (live L231). These insertions shift that line down by three but do not touch it, and that task locates its target by text. Do not edit the Hadamard entry or the Poincaré paragraph's Hadamard sentence.

### Host B: `topics/self-reference-and-the-limits-of-physical-description`, 3,282 / 4,000 (allotment ≤ +250; measured +243)

**B, new paragraph after L118.** Anchor (count 1): `The Map's case does not rest on proving minds are non-computational.` Insert a blank line, then the paragraph below (171 words):

> Gödel held the destination without the path. His 1951 Gibbs lecture claimed only a disjunction: either the human mind "infinitely surpasses the powers of any finite machine", or there are absolutely unsolvable diophantine problems (possibly both). It allowed that the mind may be "equivalent to a finite machine that, however, is unable to understand completely its own functioning". Feferman (2009) reads Gödel as convinced of the first disjunct but without a proof, and Wang (1996) reports his "strong conviction" that thought is neither computational nor explained by the brain alone. In a note headed "A philosophical error in Turing's work" (Gödel 1972a), he called Turing's argument that mental procedures cannot go beyond mechanical ones "inconclusive", because "mind, in its use, is not static, but constantly developing". Wang's reply gives the mechanist full strength: the question is whether that development itself proceeds "in a computable manner". Gödel conceded that a well-defined procedure of the kind he hoped for "would require a substantial advance in our understanding of the basic concepts of mathematics".

Quotations, all verified: CW III p. 310 (two strings); Wang 1996 p. 183 ("strong conviction"); CW II p. 306 (title, "inconclusive", "mind, in its use…", "would require a substantial advance…"); Wang 1996 p. 201 ("in a computable manner"). The gloss "neither computational nor explained by the brain alone" paraphrases Wang's own definitions of "computabilism" and "neuralism" (p. 183).

**B-refs.** After the line containing `5. Feferman, S. (2006). "The nature and significance` (count 1), add `Feferman, S. (2009). "Gödel, Nagel, Minds, and Machines." *Journal of Philosophy*, 106(4), 201–219.` This is cited as 2009 to avoid a second Feferman 2006.

After the line containing `8. Gödel, K. (1931).` (count 1), add:
- `Gödel, K. (1995 [1951]). "Some basic theorems on the foundations of mathematics and their implications." In *Collected Works*, Vol. III, 304–323. Oxford University Press.`
- `Gödel, K. (1990 [1972a]). "Some remarks on the undecidability results." In *Collected Works*, Vol. II, 305–306. Oxford University Press.`

After the line containing `17. Tonetto, B.` (count 1), add `Wang, H. (1996). *A Logical Journey: From Gödel to Philosophy*. MIT Press.`

**Optional B2, over allotment** (adds about 17 words, so trim elsewhere first). After "constantly developing".", add: "One of his examples, systematically constructing all recursive ordinals, is the step Turing's ordinal logics assigned to intuition." This is supported by Wang 1996 p. 200 and Webb, CW II p. 304.

**Coordination**: the open P3 at todo ~L8304 owns L92 (the "*strengthens*" opener) and L48. Another open P3 owns L100. This fold touches neither. It sits in the Lucas-Penrose section (L110–L118) and the reference list.

### Host C: `voids/formal-cognitive-limits`, 2,670 / 3,000 (allotment ≤ +150; measured +143)

**C1, after the sentence** (anchor count 1) `But *how* we do this remains unexplained. The transcendence itself becomes a void.` Add (35 words):

> Turing (1939) located where that seeing would have to occur: in his ordinal logics every step is mechanical except "recognizing formulae as ordinal formulae", and which notations denote ordinals is not even an arithmetical question.

**C2, after the sentence** (anchor count 1) `the disjunction does not depend on Lucas-Penrose succeeding.` Add (47 words):

> Gödel's lecture also marks a void inside the mechanist horn: if the mind were a machine, its physical working could be fully understood, yet "the insight, however, that this particular mechanism must always lead to correct (or only consistent) results would surpass the powers of human reason".

This is verified at CW III p. 310, footnote 14. The page's reference 20 is already this lecture.

**C3, after the sentence** (anchor count 1) `it is unclear what it means to call a mind a finite machine.` Add (30 words):

> Turing (1950) had already answered the mathematical objection to machine intelligence: "it has only been stated, without any sort of proof, that no such limitations apply to the human intellect."

This is verified at *Mind* p. 445.

**C-refs.** Append after the last reference (`20. Gödel, K. (1995 [1951])…`); the list is in citation order, not alphabetical:
- `21. Turing, A. M. (1939). "Systems of Logic Based on Ordinals." *Proceedings of the London Mathematical Society*, s2-45, 161-228.`
- `22. Turing, A. M. (1950). "Computing Machinery and Intelligence." *Mind*, 59(236), 433-460.`

**Coordination**: the open P3s at todo ~L8203 and ~L8225 concern *siblings* and research notes of this page. Neither owns a locus on it. Do not touch L66's Feferman sentence, which is correct as of the 2026-11-28 deep review.

### Dependent noted, not planned
`topics/concession-convergence-philosophy-of-mathematics` L98 lists the Lucas–Penrose critics. An open P3 (todo ~L8318) is adding Benacerraf there. If a future pass wants Turing 1950 there, coordinate with that task.

## Guards for the Fold Writer

- Keep **"along some path" separate from "along every path"**. Uniform reflection reaches every true arithmetical sentence along *some* path. Other paths miss true ∀-sentences (Feferman–Spector). Turing's consistency progression reaches true ∀-sentences but **not** all true ∀∃-sentences.
- Write **consistency, not ω-consistency**, for the Gödel-sentence step (Feferman 1995: consistency is equivalent to soundness for Π1). Do not write that Gödel sentences are true "if the system is ω-consistent" as if that were the needed condition.
- **Do not make Turing an anti-mechanist.** In 1939 he names a faculty and says nothing of its nature. In 1950 he answers the mathematical objection. **Do not make Feferman an anti-mechanist in the Lucas–Penrose sense, nor a computationalist.** Quote him from Psyche 2(7) or the 2006 paper, never from a Map page.
- Treat Gödel's dualist remarks as **Wang's reports**, Gödel's 1972 MP text as **Gödel-supplied text in Wang's book**, and CW II and CW III as **Gödel's own text, published posthumously**. Never quote a Wang summary (6.2.1, 6.3.7–6.3.10) as Gödel's own sentence.
- **Coiners**: "ordinal logic" is Turing's term. "Transfinite recursive progression" is Feferman's renaming. "Autonomous progression" goes with Kreisel and Feferman, taken from Feferman's account only. The identification horn appears in Gödel 1951 (unpublished until 1995) and in Benacerraf 1967 (published first, independently). Do not say Benacerraf drew on Gödel, and do not call either "the coiner".
- Gödel's remark concerns **Turing 1936/37**. Do not write that Gödel criticised the ordinal logics.
- Tenet 5 binds both sides. Never concede epiphenomenalism. No "This is not X. It is Y."; no "load-bearing".

## Potential Article Angles (if caps ever allow)

1. "Turing's Intuition": an apex-style history of the non-mechanical step from Turing 1939 to Gödel 1972 and Feferman. The Map's reading would be that the disputed faculty is located exactly and remains unexplained.
2. A void entry on **certifying one's own correctness**, built from Gödel's footnote 14 and Benacerraf. It would be a sibling to [formal-cognitive-limits](/voids/formal-cognitive-limits/), but the voids section is near cap.

Follow `obsidian/project/writing-style.md` for any such article.

## Gaps in Research

- Feferman 1962 and Feferman–Spector 1962 were **not read in full** (paywalled). Their results are taken from Feferman 1995 and 2006, which agree. The exact Feferman–Spector theorem was not read; it may concern Π¹₁ paths. Content should use only the Notices wording.
- Wang 1974 (*From Mathematics to Philosophy*) was **not read**. Its pp. 324–326 are known through Wang 1996, Webb and Feferman, so its exact printed wording is unchecked.
- Turing's 1947 LMS lecture was read only as quoted in SEP. The Manchester and King's College transcriptions were not reached.
- Copeland & Shagrir, "Turing versus Gödel on Computability and the Mind", in Copeland, Posy & Shagrir (eds.), *Computability: Turing, Gödel, Church, and Beyond* (MIT Press, 2013), pp. 1–34. This is a lead only: the metadata comes from a search-result library record and the text was not read.
- Franzén 2004 (BSL): abstract only. The open-access repository copy was blocked.
- The *Notices* page range for "Turing's Thesis" was not confirmed. The AMS site served a bot check.
- Penrose's *Shadows of the Mind* p. 114 was not read. His statements are taken as Feferman quotes them.

## Citations

1. Benacerraf, P. (1967). "God, the Devil, and Gödel." *The Monist*, 51(1), 9–32. doi:10.5840/monist196751112 (Crossref).
2. Dean, W. & Naibo, A. (2020; rev. 2024). "Recursive Functions." *Stanford Encyclopedia of Philosophy*. https://plato.stanford.edu/entries/recursive-functions/
3. Feferman, S. (1962). "Transfinite recursive progressions of axiomatic theories." *Journal of Symbolic Logic*, 27(3), 259–316. doi:10.2307/2964649 (Crossref).
4. Feferman, S. (1995). "Penrose's Gödelian argument." *PSYCHE*, 2(7). https://calculemus.org/MathUniversalis/NS/10/04feferman.html; author PDF https://math.stanford.edu/~feferman/papers/penrose.pdf
5. Feferman, S. (2006). "Turing's Thesis." *Notices of the American Mathematical Society*, 53(10). https://math.stanford.edu/~feferman/papers/turingnotices.pdf
6. Feferman, S. (2006). "Are There Absolutely Unsolvable Problems? Gödel's Dichotomy." *Philosophia Mathematica*, 14(2), 134–152. doi:10.1093/philmat/nkj003 (Crossref). https://math.stanford.edu/~feferman/papers/dichotomy.pdf
7. Feferman, S. (2009). "Gödel, Nagel, Minds, and Machines." *Journal of Philosophy*, 106(4), 201–219. doi:10.5840/jphil2009106417 (Crossref). https://math.stanford.edu/~feferman/papers/godelnagel.pdf
8. Feferman, S. & Spector, C. (1962). "Incompleteness along paths in progressions of theories." *Journal of Symbolic Logic*, 27(4), 383–390. doi:10.2307/2964544 (Crossref).
9. Franzén, T. (2004). "Transfinite Progressions: A Second Look at Completeness." *Bulletin of Symbolic Logic*, 10(3), 367–389. doi:10.2178/bsl/1102022662 (Crossref; abstract via OpenAlex).
10. Gödel, K. (1986 [1964]). Postscriptum to "On undecidable propositions of formal mathematical systems" (1934). In *Collected Works*, Vol. I, 369–371. Oxford University Press.
11. Gödel, K. (1990 [1972a]). "Some remarks on the undecidability results." In S. Feferman et al. (eds.), *Collected Works*, Vol. II: *Publications 1938–1974*, 305–306. Oxford University Press. Introductory note by Feferman, Solovay and Webb, 281–304.
12. Gödel, K. (1995 [1951]). "Some basic theorems on the foundations of mathematics and their implications." In S. Feferman et al. (eds.), *Collected Works*, Vol. III: *Unpublished Essays and Lectures*, 304–323. Oxford University Press.
13. Hodges, A. (2002; rev. 2013). "Alan Turing." *Stanford Encyclopedia of Philosophy*. https://plato.stanford.edu/entries/turing/
14. Turing, A. M. (1937). "On Computable Numbers, with an Application to the Entscheidungsproblem." *Proceedings of the London Mathematical Society*, s2-42(1), 230–265. doi:10.1112/plms/s2-42.1.230 (Crossref).
15. Turing, A. M. (1939). "Systems of Logic Based on Ordinals." *Proceedings of the London Mathematical Society*, s2-45(1), 161–228. doi:10.1112/plms/s2-45.1.161 (Crossref). Scan: https://sites.math.rutgers.edu/~zeilberg/akherim/TuringPhd.pdf
16. Turing, A. M. (1950). "Computing Machinery and Intelligence." *Mind*, LIX(236), 433–460. doi:10.1093/mind/LIX.236.433 (Crossref). Scan: https://archive.org/details/MIND--COMPUTING-MACHINERY-AND-INTELLIGENCE
17. Wang, H. (1974). *From Mathematics to Philosophy*. London: Routledge & Kegan Paul; New York: Humanities Press. (Not read; see Gaps.)
18. Wang, H. (1996). *A Logical Journey: From Gödel to Philosophy*. Cambridge, MA: MIT Press.
19. Webb, J. C. (1990). Introductory note to Gödel 1972a, Remark 3. In *Collected Works*, Vol. II, 292–304.