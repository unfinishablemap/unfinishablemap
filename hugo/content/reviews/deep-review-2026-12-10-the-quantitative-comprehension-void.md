---
ai_contribution: 100
ai_generated_date: 2026-12-10
ai_modified: 2026-12-10 18:30:57+00:00
ai_system: claude-opus-5-5
author: null
concepts: []
created: 2026-12-10
date: &id001 2026-12-10
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-10 18:30:57+00:00
modified: *id001
related_articles: []
title: Deep Review - The Quantitative Comprehension Void (Primary-Source Fidelity
  Pass)
topics: []
---

**Date**: 2026-12-10 18:30 UTC
**Article**: [The Quantitative Comprehension Void](/voids/the-quantitative-comprehension-void/)
**Previous review**: [2026-07-14](/reviews/deep-review-2026-07-14-the-quantitative-comprehension-void/) (orthogonal-lens no-op; it skipped the publisher verify because the References block was unchanged)
**Word count** (`analyze_length`, body-only): 2,427 → 2,749 (+322; soft_warning; voids hard limit 3,000)

## Scope and premise

This was a driver-selected primary-source pass. Earlier reviews had certified citation metadata only. The 07-14 pass found "no exposure" on quote fidelity because the page quotes no source sentences, and it skipped the 06-03 ledger. That ledger had group-confirmed 14 of 17 cites without checking a single claim against its source. This pass checked every attributed claim and number against the cited work. Sources were the publisher or open full text where reachable, and otherwise the abstract from Crossref, OpenAlex or PubMed. Authors were printed from Crossref for every reference. It also re-read every repair commit since the coalesce (`git log -p --follow`: 545abbcd6d, 5765755fc0, 5884116e3b, 8a70c2ceac, a29194122e, 025fbaf1da).

**Stability notes do not exempt empirical-support claims.** The 06-03 and 07-14 stability notes protect two qualifiers, "dialectical, not knockdown" and "consistent with ... post-hoc framing". Both are preserved verbatim. They did not shield any cite from re-checking.

## Pessimistic Analysis Summary

### Critical Issues Found (9, all fixed)

1. **Lead (L51), wrong scientific claim.** The lead said "Probabilities below ~0.01 or above ~0.99 collapse into 'won't happen' and 'certain'". It was uncited, and the work the page already cites contradicts it. Kahneman (2011) says rare events are "either ignored or overweighted", and that "outcomes that are almost certain are given less weight than their probability justifies" (the certainty effect), which is the opposite of collapsing into "certain". **Fix**: the lead now says that small probabilities blur together, quoting TFS ("A cancer risk of 0.001% is not easily distinguished from a risk of 0.00001%"), and that near-certainties are weighted as less than certain (Kahneman, 2011). **Seed**: the claim was installed when the quantitative-intuition-void coalesce created its page on 2026-04-24 (archive QIV L57). No research note contains it.
2. **Probability ¶, dropped qualifier on Tversky & Kahneman (1974).** The page said the heuristics "distort probabilistic judgement as default cognitive operations". The paper says "In general, these heuristics are quite useful, but sometimes they lead to severe and systematic errors" and that they are "highly economical and usually effective, but they lead to systematic and predictable errors". **Fix**: the page now quotes the abstract sentence, and "anchoring" is corrected to "adjustment from an anchor". **Seed**: archive PIV L47 ("not occasional slips but default cognitive operations") and QIV L79.
3. **Probability ¶, apophenia credited to the wrong work.** Haselton & Buss (2000) is about cross-sex mind reading. A grep of the full text (Buss lab PDF) finds no apophenia, random patterns or predator example. Blain et al. (2020) is the source of "apophenia can be seen as synonymous with a disposition toward Type I errors" and of the threat-avoidance rationale. The coalesce cited "(Haselton & Buss, 2000; Blain et al., 2020)". **The condense 5765755fc0 dropped Blain and left Haselton & Buss as the only support.** **Fix**: the claim is now cited to Blain et al. (2020) with their "can be seen as" hedge kept. Haselton & Buss is removed from References and Blain et al. is added.
4. **Magnitude ¶, "subjective present" credited to Husserl.** The page said "Husserl's 'subjective present' extends only seconds (Husserl, 1991)". Husserl does not quantify the living present in seconds. The seconds-scale "subjective presence" belongs to Pöppel's empirical work. **Fix**: "Experienced time integrates over windows of roughly two to three seconds (Pöppel, 2009)". This is verified at the PMC abstract (PMC2685817: "pre-semantic integration in the temporal range of approximately 2–3 s ... 'subjective presence'"). Husserl 1991 is removed from References. **Seed**: research scale-void L131, an IEP "Phenomenology and Time-Consciousness" card whose key point and its quote "In the object there is duration, in the phenomenon, change" are **absent from the live IEP article**. The grep was 0 for "subjective present", "milliseconds", "few seconds" and the quote; the page was fetched today. Also research scale L172.
5. **Magnitude ¶, the number-line finding misattributed and its source's inference replaced.** Two problems:
   - The 50% figure is uncited on the page, and the next sentence credits Resnick et al. (2017) with "the brain processes large numbers categorically rather than quantitatively". The figure comes from Landy, Silbert & Goldin (2013), whose abstract says: "about half of people did estimate numbers linearly ... nearly all the remaining participants placed 1 million approximately halfway between 1 thousand and 1 billion". The population was adult Americans, not "educated adults". The authors' explanation is that the number words behave like "a uniformly spaced count list" and that "the surface structure of number words can heavily influence" the judgement. That is a linguistic account, not an account of how "the brain processes" numbers.
   - Resnick et al. (2017) report that a hierarchical-alignment activity "was successful in increasing accuracy" and that "participants possess different categorical information for these scales". That is categorical knowledge used in estimation, not categorical processing in place of quantity.

   **Fix**: the paragraph is rewritten around Landy et al. (added to References) with their hedge quoted, and Resnick et al. is cited for the training result. The Shared Signature item "'million' and 'billion' register as 'very big'" now reads "are treated as neighbouring steps rather than a thousandfold apart", which is Landy's finding. **Seed**: research scale L74–80 and L150. That card is titled with Resnick's paper but carries Landy's finding. Its "Quote" ("Roughly 50 percent of people place [one million] somewhere in the middle...") is press wording, which NPR's 2024 piece reports per a web search, and it appears in neither paper's abstract.
6. **Abstract ceiling ¶, Aflalo & Graziano (2008) inference reversed.** The page said participants "could learn to navigate four-dimensional virtual mazes only by relying on general spatial heuristics. The failure is ours". The PubMed abstract (PMID 18823195) says subjects "were able to learn the spatial geometry of the 4-dimensional maze as measured by their ability to perform path integration". It offers as "one interpretation" that the navigation substrate "may be better described as a set of general rules ... applied with practice to a diversity of spatial frameworks". That is a positive finding with an explanation, not a fallback heuristic. **Fix**: the paragraph now reports the success and keeps their "one interpretation" hedge. It notes that path integration is not imagery, so the imagery failure stays as the Map's phenomenological claim. **Installed by a repair**: refine-draft f4b139a889 (2026-03-15) added Aflalo as "corroborating peer-reviewed evidence" with the wording "success relied on general spatial heuristics rather than genuine four-dimensional intuition". Condense 5765755fc0 then hardened it to "only by relying on". Neither research note has an Aflalo entry.
7. **Abstract ceiling ¶, Boolean Pythagorean Triples size.** The page said "a search certificate exceeding hundreds of gigabytes". The arXiv abstract (1605.00723) says the DRAT proof is "almost 200 terabytes" and the compressed certificate is "68 gigabytes". The certificate is therefore not "hundreds of gigabytes", and the proof is about three orders of magnitude larger, an error that matters on a page about magnitude. **Fix**: "a proof of almost 200 terabytes (Heule, Kullmann & Marek, 2016)", with Heule et al. added to References (Crossref: LNCS SAT 2016, pp. 228–245). **Installed by a review repair**: the 04-30 deep-review (5884116e3b, its "Issue 9") replaced the correct "200-terabyte proof" with this phrase to drop the "all human literature" comparison.
8. **Dualism ¶, calibration error (possibility/probability slippage).** The page said the dissociations "all suggest phenomenal grasp is a distinct conscious operation rather than a downstream function of computation", and that "the cap is at the phenomenal-perception level, not information-theoretic carrying capacity". A reviewer who accepts the tenets would still flag both:
   - A physicalist architecture of separate mechanisms predicts the same dissociations, as the sibling apex [phenomenal-output-causal-machinery-dissociation](/apex/phenomenal-output-causal-machinery-dissociation/) L109 says.
   - Trick & Pylyshyn (1994), cited on this page, explain the cap as "a limited-capacity parallel mechanism for item individuation". The page's claim about the cap contradicted its own source.

   **Fix**: the paragraph now says Dualism "receives illustration, not evidence", says the dissociations do not favour dualism, and keeps the interface reading as the Map's interpretation. **Seed**: research numerosity L194 and archive numerosity L96.
9. **Cardinality floor, cited-author stance.** The tracking/cardinality dissociation was offered against attentional bandwidth with no mention that Trick & Pylyshyn tie subitizing to "the FINST mechanism, associated with the multiple target tracking task". **Fix**: one clause records their unified-mechanism view next to the Map's reading, and the "dialectical, not knockdown" qualifier is preserved. "We cannot witness the FINST allocation" now reads "the operation that delivers it, FINST indexing or otherwise", because the sibling apex records the mechanism as contested.

### Medium Issues Found (8, all fixed)

1. **Gigerenzer & Hoffrage (1995), driver item (4).** The page used "natural frequencies"; the paper's term is **"frequency formats"**. "Natural frequencies" occurs 0 times in the full text (UCSD-hosted copy, 18,799 words). The size is verified: in Study 1, 60 students "none ... familiar with Bayes' theorem", and "Probability formats ... elicited 16%" against "46% in the standard menu" for frequency formats. The evolutionary framing is G&H's stated assumption ("We assume that as humans evolved, the 'natural' format was frequencies"), which the page had stated as fact. **Fix**: the page now says "frequency formats" ("10 out of 1,000", from G&H's Table 1 note), gives the population and 16% → 46%, and adds "on their evolutionary argument". "What Would Challenge" now reads "problems that cannot be cast as frequencies". **Seed**: research PIV L64–72, a card titled "Gigerenzer – The Natural Frequency Hypothesis". It points to a 2014 *Mind & Society* paper, not G&H 1995. Its "76-92%" figure is unverified and unsourced in the note.
2. **Kant (§26), a conflated pair.** The page said "mathematical *apprehension* extends to infinity while aesthetic *comprehension* reaches a maximum". Kant pairs (a) mathematical estimation, which has "no maximum (for the power of numbers extends to infinity)", against aesthetic estimation, and (b) apprehension, which "can go on *ad infinitum*", against comprehension, which "soon attains to its maximum". Apprehension is an operation of the imagination, not a "mathematical" one. This was verified in the Bernard translation (Gutenberg #48433) because the cited Pluhar translation is not openly available. No Pluhar wording is quoted. **Fix**: both pairs are stated correctly. **Seed**: research scale L55 and research math L108 and L173 (UW course-notes card).
3. **Tymoczko (1979), "coined 'non-surveyable proof'".** The idea credited to Tymoczko is a namer/originator problem: the surveyability requirement (*übersichtlich*/*übersehbar*) is Wittgenstein's, and "coined" rests on Wikipedia. The primary (JSTOR) was unreachable. **Fix**: "argued that such a proof is not *surveyable*, since no human can check it step by step", which claims no coinage. **Seed**: research math L53 (a Wikipedia card) and archive math L86. The 07-14 review saw this and left it as LOW.
4. **Appel & Haken, "1,936 special cases".** This figure was not found in any source reached. Current sources give 1,834 reducible configurations reduced to 1,482 (Wikipedia, citing Appel & Haken 1989), or 1,476 (Robertson et al. and Steinberger, per search). **Fix**: "well over a thousand configurations", which is true on every count. **Seed**: archive math L84.
5. **Nevins, Pesetsky & Rodrigues (2009) presented as contesting the Pirahã number evidence.** The abstract (OpenAlex and lingbuzz) disputes Everett's (2005) grammatical "gaps", quantifiers and the "immediate experience" principle. It says nothing about the Frank et al. (2008) number experiments, on which Everett is a co-author. The body was unreachable (MIT DSpace and lingbuzz PDF returned 403/405). **Fix**: "the Pirahã case (Frank et al., 2008) is convergent, though Everett's wider claims of Pirahã exceptionality are disputed". **Installed by a review repair**: 04-30 deep-review 5884116e3b ("Issue 4") added it "as the standard methodological challenge to the Pirahã interpretation".
6. **Mundurukú.** "Perform like French controls on approximate tasks" could not be checked against the full text: the Science, PhilArchive and HAL copies were all blocked. **Fix**: the page now uses the abstract's verified wording ("lack words for numbers beyond 5", "compare and add large approximate numbers", "fail in exact arithmetic with numbers larger than 4 or 5"). The phrase "cultures whose languages have no exact-number words above three" was wrong for the Mundurukú, who have words up to five, and is now "few or no exact number words". "Hard ceiling" became "ceiling", because the sibling apex records the four-to-five transition as graded (Piazza et al. 2011).
7. **Mislabelled links.** `[[intrinsic-nature-void|hard problem]]` pointed the anchor text "hard problem" at the page on matter's intrinsic nature; it now points to `[[hard-problem-of-consciousness|hard problem]]`. `[[biological-cognitive-closure|evolutionary mismatch]]` was unlinked because that page never discusses mismatch ("mismatch" grep: 0); the page stays in Further Reading. The Further Reading gloss for [noetic-feelings-void](/voids/noetic-feelings-void/) quoted "'just there' answers", a phrase absent from that page (grep: 0); the entry was dropped as a duplicate of a body link.
8. **Calibration of the mismatch sentence and the Tenet 3 / Tenet 2 tension.** "Number-processing systems evolved for counting prey, tracking alliances..." was stated as fact, contradicting the page's own "post-hoc framing, not an independent prediction". It is now a conditional ("If number-processing systems were shaped for ..."). Li et al. 2018 is a general mismatch review whose abstract does not discuss number. The Bidirectional sentence "rather than interacting with randomness at all" contradicted the Minimal Quantum Interaction paragraph (consciousness biasing distributions). It now reads "may meet randomness only through pattern, selecting among outcomes it cannot represent as distributions".

### Low / noted, not changed

- "A subject tracking five moving objects does not arrive at 'there are five'": an uncited phenomenological claim, installed at numerosity-void creation (archive numerosity L58), with no research-note seed. It is now framed against T&P's stance but still has no cite.
- "The ceiling replicates across labs, ages, neural-imaging modalities": uncited. Infants' small-number limit is about 3 (FDS 2004 secondary).
- The AI section ("do not exhibit the elbow at four"): uncited and unchanged.

### Per-cite ledger (§2.4)

Authors were printed from Crossref for each entry.

- Aflalo & Graziano 2008: **real-wrong-metadata**. The venue was truncated to "*Journal of Experimental Psychology*" and is corrected to *J Exp Psychol: Human Perception and Performance*. The result direction was **reversed** (critical 6). Authors T. N. Aflalo, M. S. A. Graziano.
- Blain et al. 2020: **added**, real-correct. Authors Blain, Longenecker, Grazioplene, Klimes-Dougan, DeYoung; *J Abnorm Psychol* 129(3):279–292. Quote checked against PMC7112154 full text.
- Cowan 2001: **real-correct**; subtitle restored.
- Feigenson, Dehaene & Spelke 2004: **real-correct** at the PubMed abstract (two core systems: "large, approximate numerical magnitudes" and "precise representation of small numbers of individual objects"). The capitalised system names are the field's labels; the full text was unreachable (Harvard 404, ScienceDirect 403).
- Frank, Everett, Fedorenko & Gibson 2008: **real-wrong-metadata**. The title was truncated ("Evidence from Pirahã"); the full title adds "language and cognition". The claim was verified in the full text ("number words ... are a cognitive technology for keeping track of the cardinality of large sets").
- Gigerenzer & Hoffrage 1995: real, **subtitle restored** ("Frequency formats"). The term was corrected (medium 1).
- Haselton & Buss 2000: **removed**. Metadata is real (title was truncated), but the paper does not make the apophenia claim it was cited for (critical 3).
- Heule, Kullmann & Marek 2016: **added**, real-correct (Crossref 10.1007/978-3-319-40970-2_15; arXiv abstract).
- Husserl 1991: **removed** (critical 4).
- Kahneman 2011: **real-correct**. The "minimal protection" claim was verified in the archive.org full text: 85% of Stanford decision-science doctoral students "all of whom had taken several advanced courses in probability, statistics, and decision theory" ranked "feminist bank teller" above "bank teller". The new lead quote and the certainty-effect claim were grep-verified in the same text.
- Kant 1790 / Pluhar 1987: **real-correct** metadata. The content was fixed (medium 2).
- Landy, Silbert & Goldin 2013: **added**, real-correct (Crossref; abstract quoted).
- Li, van Vugt & Colarelli 2018: **real-correct**. Online 2017-12-19, print 27(1) 2018. Subtitle restored.
- Nevins, Pesetsky & Rodrigues 2009: real-correct metadata; the scope of its dispute was overstated (medium 5).
- Pica, Lemer, Izard & Dehaene 2004: **real-wrong-metadata**. The title said "indigenous", and the published title is "Amazonian **Indigene** Group". Claims were narrowed to the abstract.
- Pöppel 2009: **added**, real-correct (Crossref; PMC abstract).
- Resnick, Newcombe & Shipley 2017: real-correct metadata (online 2016, 41(4) 2017). It was **cited for a claim it does not make** (critical 5).
- Trick & Pylyshyn 1994: **real-correct**; subtitle restored. The author's stance is now recorded (critical 9).
- Tversky & Kahneman 1971: **real-correct** (full text: a questionnaire to "professional psychologists" at Mathematical Psychology Group and APA meetings).
- Tversky & Kahneman 1974: real-correct metadata; a qualifier had been dropped (critical 2).
- Tymoczko 1979: real-correct metadata (Crossref). The "coined" claim was removed (medium 3). The primary was not reached.

**Result-direction leg.** Aflalo (reversed, fixed). Landy (the mechanism had been replaced, fixed). Resnick (the training *improved* estimates, now stated). G&H (direction correct; term and hedge fixed). Kahneman lead (the extremes are overweighted or underweighted, not collapsed, fixed).

**Cited-author-stance leg.** Trick & Pylyshyn hold one indexing mechanism for subitizing and tracking (now recorded). Landy et al. give a linguistic account of the number-line error (now recorded). Blain et al. treat apophenia within personality and psychopathology. Their "can be seen as" hedge is kept, and they are not presented as endorsing any Map conclusion. Aflalo & Graziano conclude that 4D spatial learning is possible (now recorded).

**Sibling-page checks.** These pages' descriptions match their content:

- [numbing-void](/voids/numbing-void/) ("registers *that* someone suffers and loses resolution about *how many*")
- [conjunction-coalesce](/apex/conjunction-coalesce/) L92/L124 (the architectural seam-type wording)
- [phenomenal-output-causal-machinery-dissociation](/apex/phenomenal-output-causal-machinery-dissociation/) ("perception, cognition, agency, and memory")
- [compound-failure-signatures](/voids/compound-failure-signatures/) (general compound interaction)
- [three-kinds-of-void](/voids/three-kinds-of-void/)

The mislabels fixed under medium 7 were the only failures. No other Map page is quoted verbatim on this page.

## Optimistic Analysis Summary

### Strengths Preserved
- The front-loaded symbol/grasp dissociation and the three-faces architecture.
- Both condense-protected qualifiers, verbatim.
- The honest Mode Three functionalist standoff. Editor's classification: engagement with the functionalist is Mode Three, declared bedrock in natural prose, with no label leakage.
- The Introspective Ceiling section, untouched so the decomposition-void fold P3 can add its optional sentence there.
- The falsifiers section.

### Enhancements Made
- The page now carries the actual findings, which serve the Map better than the defects did. Landy's linguistic account and Resnick's training result support a sharper, honest distinction: **placement is correctable, felt magnitude is not**. The Aflalo correction does the same for 4D: navigation competence improves, while imagery is a separate question. These give the "symbolic success without phenomenal access" signature real empirical contrast instead of overclaimed failure.
- Pöppel's 2–3 s window gives the deep-time sentence a measurable anchor.

### Cross-links Added
- [hard-problem-of-consciousness](/topics/hard-problem-of-consciousness/) (correct target for the "hard problem" anchor)

## Remaining Items

None on this page. Follow-ups for the driver to mint are in the changelog entry and the report: defects surviving in the 5 archive pages and 4 research notes.

## Stability Notes

- All prior bedrock disagreements stand: eliminativist, heterophenomenology, Madhyamika, MWI and functionalist.
- **New**: the Dualism paragraph's "illustration, not evidence" is a calibration fix, not a style choice. Do not restore "suggest ... rather than a downstream function of computation". Physicalist modular accounts predict the same dissociations, and T&P's own mechanism is a capacity limit.
- **New**: do not restore "natural frequencies" for G&H 1995, "hundreds of gigabytes", "1,936", "coined", the Husserl seconds claim, or Haselton & Buss as the apophenia source. Each was checked against its source on 2026-12-10.
- **Unverified at primary, to re-check if access opens**: Pica et al. full text (French-controls comparison), Nevins et al. body (any number discussion), Tymoczko 1979 (surveyability wording), and the Appel & Haken 1977 configuration count.