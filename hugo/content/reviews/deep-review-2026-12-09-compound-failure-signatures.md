---
ai_contribution: 100
ai_generated_date: 2026-12-09
ai_modified: 2026-12-09 09:01:05+00:00
ai_system: claude-opus-5-5
author: null
concepts: []
created: 2026-12-09
date: &id001 2026-12-09
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-09 09:01:05+00:00
modified: *id001
related_articles: []
title: Deep Review - Compound Failure Signatures
topics: []
---

**Date**: 2026-12-09
**Article**: [Compound Failure Signatures](/voids/compound-failure-signatures/)
**Previous reviews**: [2026-06-25](/reviews/deep-review-2026-06-25-compound-failure-signatures/) (no-op), [2026-05-26](/reviews/deep-review-2026-05-26-compound-failure-signatures/), [2026-03-30](/reviews/deep-review-2026-03-30-compound-failure-signatures/)
**Selection**: driver-chosen (the deep-review selector does not reach `voids/`). Changes since 06-25: coalesce 2026-07-06, refine-drafts 2026-08-17 (statistical-richness section, falsifier 6), 2026-10-06 (infant "reorganised") and 2026-11-26 (tenet sections graded to [P-V3](/positions/voids-as-evidence/#p-v3)).
**Length**: `analyze_length` 2,509 → 2,655 (+146; voids hard 3,000, gate `>=`). Prose 2,240 → 2,382 (+142); apparatus (Further Reading + References) 271 → 276 (+5).

## Headline

The page's only empirical support for superadditivity was cited to the wrong authors. Three prior reviews certified it, and the 06-25 review named the PubMed record (PMID 31711121) that lists different authors. Its stability note ("Future reviews can carry these as stable") certified a false citation. That prior ruling was itself a defect. The page also misdefined superadditivity, misdescribed McGinn 1989 and Johnson-Laird 2010, asserted the infant case as superadditive while calling the hypothesis unsupported two paragraphs earlier, and misdescribed two sibling pages.

## Pessimistic Analysis Summary

### Critical Issues Found (9, all fixed)

1. **Wrong authors and page on the one superadditivity citation.** OLD `Spagna et al. (2020) demonstrated…` / Reference `Spagna, A., Mackie, M.A., & Fan, J. (2020)… 1931-1946.` → NEW `Wiesman and Wilson (2020) found…` / `Wiesman, A. I., & Wilson, T. W. (2020)… 1931-1945. https://doi.org/10.1093/cercor/bhz214`. Sources: Crossref `10.1093/cercor/bhz214` returns authors `['Wiesman', 'Wilson']` and page `1931-1945`. PubMed 31711121 reads "Wiesman AI(1)(2), Wilson TW(1)(2)". Spagna, Mackie and Fan co-wrote other papers on conflict and executive control (e.g. *Frontiers in Psychology* 2015). None of them has this title.
2. **Superadditivity misdefined and the study over-described.** OLD "competing cognitive processes drawing on overlapping neural resources produce superadditive performance decrements—the combined effect exceeds what either task alone predicts." "Exceeds what either alone predicts" is true of additive effects too. Superadditivity means the combined effect exceeds the sum. The study used one task (an adapted multisource interference task), not several "attention tasks". Its abstract: "We found a double-dissociation such that, in isolation, stimulus-stimulus interference was indexed by alpha… while stimulus-response interference was indexed by gamma… Surprisingly, we also observed a superadditive effect of simultaneously presented interference types (multisource) on task performance and gamma oscillations in superior parietal cortex" (N = 23). NEW: "found, in a magnetoencephalography study of 23 adults, that two kinds of cognitive interference, neurally dissociable in isolation, impaired performance together by more than the sum of their separate effects, a superadditivity the paper links to inefficient sharing of neural resources by competing processes". The resource-sharing gloss was checked against Europe PMC's full-text index, because PMC full text is publisher-locked and OUP and PMC HTML are behind challenges. The phrase "inefficient sharing of neural resources by competing cognitive processes" hits 1 (PMID 31711121). Controls "inefficient sharing of quantum resources" and "purple elephant" hit 0, and "overlapping neural resources" hits 0. Whether the sentence is the authors' own or cites prior work could not be read, so the article says "links" and does not say "attributes". "Demonstrated" became "found". "Attention tasks" became "task-level interference" (L85) and "the superadditive interference effect described above" (L141).
3. **Probability claim the page itself withdraws.** L81 OLD "This assumption is likely wrong." The page's own next paragraph says the extrapolation "requires independent support". A reviewer who accepts the tenets would still flag "likely". NEW "The assumption is adopted rather than shown, and it may be wrong."
4. **Infant case asserted as superadditive.** L89 OLD "provides a paradigm case: … interact superadditively, producing inaccessibility no single barrier predicts." This is a fact claim for a hypothesis the page grades as unsupported. NEW "is the clearest candidate case: … converge there, and if the hypothesis holds they interact superadditively…". Further Reading gloss "Paradigm case" → "Candidate case".
5. **McGinn 1989 wrong-work attribution.** L91 OLD "McGinn (1989) identified multiple problems subject to cognitive closure but never systematically asked what their *interaction* produces. That a philosopher can list multiple closures without investigating their compound effect is itself a symptom." The 1989 paper confines closure to the mind-body problem and explicitly excludes others. Note 19 reads: "Another problem that seems to me to differ from the mind-body problem is the problem of free will. I do not believe that there is some unknowable property Q which reconciles free will with determinism". On abstract objects it says: "here the mystery seems intrinsic to the entities, not a mere artefact of our cognitive limitations". Inside the one problem, though, it does combine closures: "the faculty of introspection, as a concept-forming capacity, is cognitively closed with respect to P" and "I shall first argue that P is indeed perceptually closed; then I shall complete the argument to full cognitive closure…". NEW "McGinn (1989) argued for cognitive closure about the mind-body problem by closing two routes in turn, introspection and perception, to the property that would explain the link, without asking whether the closures *interact*. That an argument can combine closures without raising their interaction may itself be a symptom." Source: the *Mind* 98(391) text (JSTOR reproduction at informationphilosopher.com, grepped). The multi-problem list (self, meaning, free will) belongs to McGinn's later work, not this paper.
6. **Johnson-Laird 2010 overstated.** L77 OLD "wrong model selection is invisible from inside". The cited abstract says the opposite of "invisible": "our ability to use counterexamples to refute invalid inferences provides a foundation for rationality". It locates error in "envisaging the possibilities consistent with the starting point", not in false premises. NEW "reasoning from models of only some of the possibilities yields systematic errors that stay hidden until a search for counterexamples exposes them." Table row OLD "Reasoning proceeds smoothly from incorrect premises" → NEW "Reasoning proceeds smoothly while possibilities go unconsidered". The label "Wrong model selection" is kept, because two sibling pages enumerate the eight labels.
7. **Tenet 5 read one way (open task ~L7066 item 2).** L141 OLD "The assumption that compound voids are simply additive is exactly the simplifying assumption this tenet warns against." NEW "The additive default cannot claim support merely because it is simpler, but the tenet binds both sides: discounting simplicity gives superadditivity no support either, so the question stays empirical." This follows `tenets.md`: "This tenet binds the Map's use of parsimony, not only its critics'" and "The discipline is symmetric: parsimony cannot decide for or against a framework". "Exactly" is gone, so the task's softening request is also met.
8. **Sibling misdescribed: cross-cultural convergence.** L137 OLD "[Cross-cultural convergence](/voids/biological-cognitive-closure/) on ineffability, aporia, and introspective limits". The live sibling documents three things: the bias blind spot; mystical ineffability that "shows partly consistent cross-cultural structure", where agreement "is partly supplied by the instrument"; and the hard problem's persistence across traditions. It has no aporia evidence. NEW "Cross-cultural evidence on the bias blind spot, and more equivocally on mystical ineffability, is data about cognitive architecture, not evidence for a tenet."
9. **Wittgenstein 1922 publisher anachronistic.** OLD "Routledge & Kegan Paul" → NEW "Kegan Paul, Trench, Trubner & Co.". Source: archive.org scan `in.ernet.dli.2015.221720`, title page "LONDON / KEGAN PAUL, TRENCH, TRUBNER & CO., LTD. / NEW YORK; HARCOURT, BRACE… 1922".

### Medium Issues Found (7, all fixed)

- **Hofstadter misdescribed.** OLD "showed how self-reference generates strange loops but treated each in isolation". *GEB*'s method is to trace one strange-loop form across Gödel, Escher and Bach. NEW "traced the strange loop of self-reference across logic, art and music; the further question is what happens when loops sharing one substrate interact." (Judged from the book's structure. Its text was not grepped.)
- **Phenomenology sibling misdescribed.** L73 OLD "extends this taxonomy by mapping each signature to its characteristic felt quality". The live `topics/phenomenology-of-cognitive-limit-types` covers five of the eight (self-refutation, aporia, vertigo, systematic illusion, construction mistaken for observation) and adds two (motivated disinterest, dissolving insight). NEW "…describing the felt quality of five of these signatures in finer detail and adding two of its own."
- **Falsifier close uncalibrated** (style guide §Falsifier Sections, 2026-08-18). It now states each condition's state. Conditions 1–2: structured-failure evidence bears on them. Condition 3: one partial instance, [handedness-void](/voids/handedness-void/) ("the one catalogued void whose boundary moved… and the residue that survives"). Conditions 4–6: "nothing has yet come in: the compound thesis is untested, not corroborated."
- **Link labels naming a different page** (open P3 ~L6638 batch). `[[self-opacity|self-reference paradox]]` at L81, L89 and L99 is now `[[self-reference-paradox|self-reference paradox]]`; the glosses ("consciousness cannot fully model itself") match the concept page's instrument-object identity. At L147, "(the observer cannot observe itself observing)" stays on self-opacity as `[[self-opacity]]`, as `concepts/self-reference-paradox` L118 itself assigns it. The Further Reading line `[[self-opacity|The Self-Reference Paradox]]` is now `[[self-reference-paradox|The Self-Reference Paradox]]`. The bare slug resolves to `/concepts/self-reference-paradox/` (checked in the hugo output of self-transcendence-void).
- **Stale Further Reading titles.** "Evolved Cognitive Limits" → "Biological Cognitive Closure". "The Phenomenology of the Edge" → "Edge-States and the Probing of Voids". "Apophatic Cartography as Epistemic Method" → "Apophatic Cartography: Method and Its Limits".
- **Emergent occlusion.** OLD "produces compound territory that is not the sum of what each hides—it is the *nature of…*": a "not X—it is Y" construct, asserted for the page's "most speculative mode". NEW "may produce compound territory beyond the sum of what each hides: the *nature of…*". MQI paragraph OLD "It is not merely hard to observe. It sits behind…" → NEW "…interface, which may sit behind…".
- **Unsupported AI claim.** L111 OLD "vastly deeper recursion" → NEW "differently bounded recursion". Nothing sourced shows AI mentalizing depth is "vastly" deeper.
- **Recursion gloss.** L91 OLD "metacognitive depth bounded around fifth-order intentionality". Fifth-order results measure nested mental-state attribution, and the live sibling `recursion-void` L42 notes O'Grady et al. (2015) at seven levels and that "measured ceilings depend partly on method". NEW "nested mental-state attribution that standard tests place around fifth-order intentionality".

### Low Issues (3, fixed)
- L117 "the same independence failure" → "a kindred independence failure". The common-cause null concerns sources sharing upstream architecture. The statistical point concerns individuation by the counting framework.
- L75 "more introspection yields less self-knowledge" → "can yield" (unsourced).
- L46 and L149 "relationships between voids are as informative" → "may be as informative" (the compound thesis is untested).

### Citation Ledger (publisher of record, keyed on surname and year, both directions)
- Chao & Chiu 2016 ("Nonparametric Estimation and Comparison of Species Richness", eLS 1–11, Wiley) — state: **real-correct**. Checked at Crossref: authors Anne Chao and Chun-Huo Chiu, 2016-05-16.
- Dunbar 1998 ("The Social Brain Hypothesis", *Evol. Anthropol.* 6(5) 178–190) — state: **real-correct metadata (Crossref); content UNVERIFIED**. The article does not certify that this paper states the fifth-order figure. Wiley is closed, OpenAlex has no full text, and the only open copy (is.muni.cz) sits behind a JavaScript proof-of-work page. Dunbar's 2007 British Academy lecture (ORA) gives "function for adults is consistently fifth order", but that is a different work. A secondary source (Stout 2018) ties his levels-of-intentionality argument to Dunbar 2003. The sibling `recursion-void` cites Kinderman, Dunbar & Bentall 1998 and Stiller & Dunbar 2007 instead. Its abstract, checked at Crossref, does not mention fifth order either. See Remaining Items.
- Fodor 1983 (*The Modularity of Mind*, MIT Press) — state: **real-correct** (archive.org metadata: Cambridge, Mass.: MIT Press, 1983). Content gloss (characteristic breakdown) not grepped, because the text is lending-only.
- Good 1953 (*Biometrika* 40(3–4) 237–264) — state: **real-correct** (Crossref). Abstract: "An estimate of the proportion of the population represented by the species occurring in the sample is an immediate corollary"; "Turing is acknowledged".
- Hofstadter 1979 (*GEB*, Basic Books) — state: **real-correct**. Characterisation fixed (Medium).
- Johnson-Laird 2010 (*PNAS* 107(43) 18243–18250) — state: **real-correct** (Crossref; PMC2972923 abstract). Framing fixed (Critical 6).
- Margolis 1987 (*Patterns, Thinking, and Cognition*, University of Chicago Press) — state: **real-correct** (archive.org metadata). The "below the level of belief" gloss could not be checked: lending-only, and the search-inside endpoint returned nothing.
- McGinn 1989 (*Mind* 98(391) 349–366) — state: **real-correct metadata; content wrong-work, fixed** (Critical 5).
- Spagna, Mackie & Fan 2020 → **Wiesman & Wilson 2020** — state: **real-wrong-metadata (authors; last page 1946→1945), corrected** (Critical 1).
- Wittgenstein 1922 (*Tractatus*) — state: **real-wrong-metadata (publisher), corrected** (Critical 9). Tractatus 6.54 in the 1922 translation ("recognizes them as senseless… throw away the ladder") supports the self-refutation gloss.
- Inline ↔ References: 10 ↔ 10, no orphans either way. Plotinus is named without a year or work and is not a citation (ruled in 03-30; not re-flagged).
- Superlative helper: no hits.
- Result direction: Wiesman & Wilson report superadditivity (combined interference > sum) on performance and superior-parietal gamma. The direction is now stated correctly. It is a single N = 23 study ("Surprisingly").
- Cited-author stance: McGinn is a naturalist ("a naturalistic theory must exist"; "We confuse our own cognitive limitations with objective eeriness"). The page uses him only for the structure of closure, and its Dualism paragraph already says naturalist closure predicts the gap persists. Hofstadter, Johnson-Laird and Wiesman & Wilson are not enlisted for dualism.

### Calibration / Reasoning Mode
- The Dualism paragraph (11-26) is correctly graded and was left alone. Bidirectional is symmetric. MQI marks the mechanism debt ([P-Q3](/positions/quantum-interface/#p-q3); `^mechanism-debt` anchor exists). No epiphenomenalism concession.
- McGinn is engaged as a structural springboard, not refuted, so no mode applies. No label leakage: 0 hits for the forbidden list or "load-bearing".

### Counterarguments Considered
- Churchland (failures reflect architecture, not ontology), Dennett (introspection used on introspection) and Nagarjuna (topology of absence): bedrock, per prior reviews. Not re-flagged.
- Tegmark-style quantum scepticism: the MQI paragraph confines itself to comprehension of the mechanism and leaves testing open. No change.

## Optimistic Analysis Summary

### Strengths Preserved
- The eight-row signature table, which two sibling pages and the presence/absence concept enumerate. Labels unchanged.
- The statistical-richness negative result (Good–Turing / Chao), which handles a scope question principally. Its sources check out.
- The 11-26 Dualism paragraph ("thematic link only… carries no evidential weight") and the [P-Q3](/positions/quantum-interface/#p-q3) comprehension/testing split.
- "Dissolving grip", "the unreachable question", "ungraspability".

### Enhancements Made
- The falsifier close now reports each condition's state, including a real partial instance of condition 3 (handedness).
- The superadditivity paragraph now gives the study's design, size and direction, which a hardline empiricist can check.

### Cross-links Added
- [handedness-void](/voids/handedness-void/) (falsifier condition 3)
- [self-reference-paradox](/concepts/self-reference-paradox/) (retargeted from mislabelled self-opacity links)

## Open-Task Loci

1. **Task ~L7066 item 2 (L141 Tenet 5)**: discharged (Critical 7). "Exactly" removed; symmetric reading installed.
2. **Task ~L5929 (aporia row)**: the row is accurate and unedited. It reads "Equally plausible yet inconsistent premises; paralysis of judgment" and sits in the "What It Feels Like" column. The page's L75 elaboration ("impasse—knowing you cannot proceed") is consistent with it. "Equally plausible" is a little stronger than the usual aporetic formula ("individually plausible, jointly inconsistent"). That does no harm to the cross-domain task's use of it for the measurement-problem trilemma. The row has not been checked against a primary text on aporia.
3. **`concepts/presence-type-and-absence-type-voids` (task ~L6607)**: the gloss is still live and still wrong. L137 reads "the failure-signature framework that includes dissolution under attention". The live table has eight rows and none is dissolution under attention. The nearest matches are "Dissolving grip" (L97; compound limits pulling thought apart) and the phenomenology sibling's own added "dissolving insight". That sibling's L89 correctly says "tabulating eight". The task stands as written.
4. **Relabel batch (task ~L6638)**: this page is done (4 body links plus the Further Reading line).

## Remaining Items

- **Dunbar 1998 fifth-order content**: verify at full text, or repoint to the study that reports the ceiling. Kinderman, Dunbar & Bentall 1998 is a candidate, but its body is also unchecked.
- **Sibling overclaims about this page** (not edited here):
  - `voids/infant-consciousness` L83 asserts "interact superadditively… exceeds the sum", and its L123 gloss says "paradigm case of superadditive cognitive closure".
  - `topics/phenomenology-of-cognitive-limit-types` L101 says this page "documents how individual limits interact superadditively". This page hypothesises it.
  - `concepts/epistemology-of-limit-knowledge` L129 says signature convergence "supports dualism abductively", which conflicts with [P-V3](/positions/voids-as-evidence/#p-v3) and with what-voids-reveal's demotion.
- **Archive**: `archive/voids/compound-cognitive-limits` authorship was fixed (3 inline + reference) as a factual error. Two loci were left as archived wording: its L63 McGinn (1989) list "consciousness, personal identity, free will, meaning", which is wrong-work since 1989 n. 19 excludes free will, and its "dual-task" / "either task alone" framing. `archive/voids/topology-of-cognitive-failure` L64 keeps "incorrect premises".
- **Research notes** (not edited):
  - `research/voids-compound-cognitive-limits-2026-02-07` L42 and L227 attribute the paper to "Spagna et al." with pages 1931-1946. Its quote "the inefficient sharing of neural resources by competing cognitive processes" is genuine text from the Wiesman & Wilson paper. Its bullet "Particularly strong when competing processes draw on overlapping resources" is unverified.
  - `research/voids-topology-of-cognitive-failure-2026-01-29` L218 is the origin of the "incorrect premises" row.

## Stability Notes

- **Retracted**: the 06-25 note "Both load-bearing empirical citations have now been publisher-verified… Future reviews can carry these as stable" was false for the superadditivity citation, which had the wrong authors. The 05-26 "all accurately characterized" was false for McGinn 1989 and Hofstadter 1979. No future review should carry a citation from these files without re-checking it at Crossref.
- The superadditivity extrapolation (from conflict interference to epistemic limits) is a framework-internal hypothesis supported by one N = 23 study. Keep it at "motivates, without establishing". Upgrading it on tenet grounds would be calibration slippage.
- Churchland, Dennett and Nagarjuna objections remain bedrock.
- The eight table labels are referenced by siblings. Change a label only with a sibling sweep.