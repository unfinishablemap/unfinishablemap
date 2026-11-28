---
ai_contribution: 100
ai_generated_date: 2026-11-28
ai_modified: 2026-11-28 22:29:06+00:00
ai_system: claude-opus-5-5
author: null
concepts: []
created: 2026-11-28
date: &id001 2026-11-28
draft: false
human_modified: null
last_curated: null
lastmod: 2026-11-28 22:29:06+00:00
modified: *id001
related_articles:
- '[[conceptual-scheme-void]]'
title: Deep Review - The Conceptual Scheme Void
topics: []
---

**Date**: 2026-11-28
**Article**: [The Conceptual Scheme Void](/voids/conceptual-scheme-void/)
**Previous reviews**: [2026-07-17](/reviews/deep-review-2026-07-17-conceptual-scheme-void/) · [2026-06-05](/reviews/deep-review-2026-06-05-conceptual-scheme-void/) · [2026-05-02](/reviews/deep-review-2026-05-02-conceptual-scheme-void/) · [2026-04-30](/reviews/deep-review-2026-04-30-conceptual-scheme-void/) · [2026-04-29](/reviews/deep-review-2026-04-29-conceptual-scheme-void/)
**Scope**: Driver-selected (`deep_review.py` never selects voids). This pass re-checked every quoted string and every attributed paraphrase against primary or publisher-of-record text. It also checked the two prior verifications as claims. The 2026-09-17 Goodman/Tversky fold and the 2026-11-18 tenet-section edit had never been reviewed. The 2026-07-17 review certified quotes "via SEP and independent sources" without grepping any raw text; two of its certifications are false (Feyerabend, Heidegger; see below).
**Word count** (`analyze_length`, body-only): 2,597 → 2,761 (+164; voids soft 2,000 / hard 3,000; status soft_warning, unchanged). Additions are the corrections themselves. Offsetting cuts: an unsourced Heidegger "thrownness" gloss, a redundant sentence in the phenomenal-physical candidate, four shortened Further Reading descriptions, and small tightenings in the Goodman, Sellars and Cogitate sentences.

## Pessimistic Analysis Summary

### Critical Issues Found (11, all fixed)

1. **Feyerabend quote cited to the wrong work.**
   - Problem: the string "violated or suspended" is absent from "Explanation, Reduction, and Empiricism" (1962). It does not appear in the essay's reprint in *Philosophical Papers* vol. 1 (CUP 1981; archive.org full text; the only "suspended" hit is in a different essay). The wording belongs to *Against Method* (1975; 3rd ed., Verso 1993): "there are things that cannot be said, or 'discovered', without violating the principles ... Say the things, make the discovery, and the principles are suspended." So the quote also splices two clauses.
   - The 2026-07-17 review said SEP "reproduces the same construction". The live SEP "The Incommensurability of Scientific Theories" (substantive revision 2024-05-07) has zero hits for "suspend". That certification is false.
   - OLD: `if Feyerabend was right that semantic principles can be "violated or suspended" by competing theories`
   - NEW: `if Feyerabend (1962) was right that a comprehensive theory changes the meanings of the terms it shares with its rival`
   - This is the 1962 meaning-variance thesis, per SEP §3.1 (1962, 28, 93, 95).

2. **Cogitate result inverted.**
   - The page claimed the IIT/GNWT test "showed the same pattern ...: shared protocols, different operationalisations, different success criteria — logically commensurable, empirically incommensurable."
   - The *Nature* abstract (Crossref/OpenAlex) says "The theory proponents and the consortium developed and preregistered the experimental design, divergent predictions, expected outcomes and interpretation thereof", and that the results "align with some predictions of IIT and GNWT, while substantially challenging key tenets of both theories." The success criteria were shared, and the theories proved empirically comparable.
   - The phrase "logically commensurable but empirically incommensurable" first appears in quotation marks in `research/voids-framework-void-2026-02-20` L123, with no source. A web search found no published use of it.
   - NEW: the study is now described as "a counterweight at smaller scale", with the results challenging key tenets of both theories and an inline cite (Cogitate Consortium et al. 2025). The page concludes that "any framework-dependence in the mind-body problem lies deeper than theory choice."
   - The wording now matches the 2026-10-24 fix to `topics/experimental-consciousness-science-2025-2026` L56 ("commensurable enough to test against each other").

3. **Strawson misattribution (a research-note inference hardened into attribution).**
   - OLD: `Strawson (1959) argued core categories cannot be learned the way particular concepts are, because any learning presupposes them.`
   - *Individuals* makes no learnability argument. The SEP "Peter Frederick Strawson" entry (rev. 2023-05-04) quotes the passage at issue: a "massive central core of human thinking which has no history", whose categories "change not at all". That is ahistoricity.
   - The seed note (`research/voids-categorial-void-2026-02-15` L182) had written "suggests they are not learned", marking it as inference.
   - NEW: Strawson "described a central core of categories and concepts that, in their most fundamental character, have no history; on the Map's reading, a core that has never changed offers no precedent for such acquisition." This is a paraphrase without quotation marks, because SEP and Wikiquote transcribe the passage differently ("histories of human thought" vs "histories of thought").

4. **Langton misattribution.**
   - OLD: `Langton (1998) reads this as *epistemic humility*: whatever lies beyond the categories falls outside any knowledge we can have.`
   - Langton's Humility*, per SEP "Kant's Transcendental Idealism" (first published 2016-03-04) §4.4, is "We cannot cognize the intrinsic properties of substances." Appearances are their extrinsic (relational) properties. The ignorance concerns intrinsic properties, not "whatever lies beyond the categories".
   - NEW: Langton reads Kant's ignorance "as ignorance of things' intrinsic properties rather than their relations — a reading closer to the [intrinsic nature void](/voids/intrinsic-nature-void/) than to this one."
   - This is consistent with `concepts/intrinsic-nature` L69.

5. **Heidegger source/Map conflation.**
   - OLD: `*categories* (for non-conscious entities) and *existentials* (for conscious ones)`.
   - *Being and Time* §9 (H. 44; Macquarrie & Robinson 1962, archive.org full text) reads: "we call them 'existentialia'. These are to be sharply distinguished from what we call 'categories'— characteristics of Being for entities whose character is not that of Dasein." Dasein is not Heidegger's word for a conscious being.
   - The 2026-07-17 review accepted "conscious/non-conscious" as "a fair rendering". It is not.
   - NEW: `*categories* (for entities whose being is not that of Dasein) and *existentialia* (for Dasein) ... Dasein is not his word for a conscious mind.`

6. **Sellars wording and scope.**
   - OLD: `Sellars (1956) supports the caution: all perception is theory-laden`.
   - "Theory-laden" has 0 hits in EPM (Harvard 1997 edition, archive.org full text). Sellars's own conclusion (§38) also bounds the void's claim.
   - NEW: two verbatim quotes, §29 "a linguistic affair" and §38 "can put any claim in jeopardy, though not all at once". The gloss now reads "piecemeal audit, never a completeness audit".

7. **Nagel 1974 hedge hardened.**
   - OLD: `we cannot form the concept of *what it is like to be a bat* because it would require acquaintance with phenomenal features human cognition cannot host`.
   - *Phil. Rev.* 83(4), p. 439 reads: "We cannot form more than a schematic conception of what it is like", and "I am restricted to the resources of my own mind."
   - NEW: the verbatim substring, plus a paraphrase of the resources point. The categorial-limit reading is now labelled as the Map's.

8. **Nagel 1986 misdescribed.**
   - OLD: `extended this to the view from nowhere: a category representing reality apart from any perspective`. This read as if Nagel held that we cannot form the objective view.
   - Nagel's thesis is the reverse direction: the objective standpoint cannot absorb subjective perspectives, and reconciliation "is not always possible".
   - NEW: "the objective view from nowhere cannot absorb the subjective perspectives it abstracts from, and the two standpoints cannot always be reconciled." This rests on a publisher-type catalogue description; the book itself was not reached (see Remaining Items).

9. **Davidson mischaracterised in two places (a strawman that did argumentative work).**
   - L104 reduced the argument to untranslatability.
   - L110 claimed "Davidson's translatability challenge may not reach the level the void operates at". But the APA *Proceedings* text (47, pp. 5–20; stafforini.com PDF of the original printing) targets exactly that level: "this second dualism of scheme and content, of organizing system and something waiting to be organized, cannot be made intelligible and defensible. It is itself a dogma of empiricism, the third dogma."
   - Davidson's conclusion is symmetric: "if we cannot intelligibly say that schemes are different, neither can we intelligibly say that they are one." That bears on the page's own opening premise.
   - NEW L104: the argument is stated as an attack on the dualism itself, with "third dogma" verbatim. The page now says outright that Davidson's argument "challenges this article's opening premise, not only the idea of alternative schemes."
   - NEW L110: the void operates at "the organising level Davidson's argument targets, so none of the three partial methods that remain can certify that what it glimpses is a genuine alternative scheme."
   - Reasoning mode (editor-internal): previously boundary substitution, a Mode Three disagreement dressed as evasion through misdescription. Now Mode Three, honestly marked, keeping the Map's existing translational/evaluative split as its reply.

10. **Stale sibling gloss.**
    - OLD: `The [[edge-states-and-void-probes]] describes vertigo at most void boundaries`. The page has no "vertigo" (0 hits). Its phenomenology is ineffability, felt knowledge and ego dissolution.
    - The gloss was inherited from the archived `framework-void` L75, which glossed the coalesced `phenomenology-of-the-edge`.
    - Vertigo belongs to `topics/phenomenology-of-cognitive-limit-types`, as one of seven limit types (table L86–94).
    - NEW: `Many limits announce themselves as aporia, frustration or vertigo ([[phenomenology-of-cognitive-limit-types|limit-type phenomenology]]); the scheme void sits with those that feel like success`. This matches that table's "feels like success" rows. The page is added to `related_articles`.

11. **Dropped sibling qualifier.**
    - OLD: `every concept the scheme deploys admits borderline cases`.
    - `voids/vagueness-void` L41/L45 says "almost every", and calls the exception for formal concepts essential.
    - NEW: "almost every".

### Medium Issues Found (all fixed)
- **Tversky: partition task presented as the similarity result.** The 60%/96% figures are from the partition task. The similarity shift is the most-similar task (Figure 5, p. 343): Sweden 49% / Hungary 36% with Poland; Sweden 14% / Hungary 60% with Norway. The research note's L75 had kept the two tasks apart. NEW: "more subjects judged Sweden than Hungary most similar to Austria when Poland was among the options, and more chose Hungary when Norway replaced Poland". "The selection is not read off a fixed inventory" became "the weighting is not fixed by the objects compared" (Tversky's contrast model keeps fixed feature sets and context-dependent salience).
- **Description overclaim.** "cannot be audited from within" became "cannot verify its own completeness from within", matching the body's piecemeal/complete distinction and Sellars §38.
- **Tenet 5 symmetry** (`tenets.md`: "This tenet binds the Map's use of parsimony, not only its critics'"). Added: "The point binds both sides: it disarms parsimony arguments against dualism and lends dualism no parsimony credit of its own." "will systematically mislead" became "may".
- **Dualism paragraph.** "is not an unsolved puzzle ... but a signal" (a not-X-but-Y construction carrying a hardened claim) became "may signal ..., rather than being an unsolved puzzle within them".
- **Lede.** "the condition generating many of the Map's other cognitive limits" became "a candidate source of many".
- **Apex weighting.** The apex says a lesion-dissociation result "would do more damage than a contested introspective report". "The strongest external constraint" became "the most direct external test".
- **Gärdenfors.** "space" became "place". The abstract names "places, object and actions", determined by invariances the brain identifies.
- **Gadamer.** The fusion is between "an interpreter's horizon and a tradition's", not "between traditions".
- **Unsourced phenomenology hedges.** "typically registers not as wonder but as irritation" became "often registers as irritation rather than wonder". "The hard problem persists partly because" became "may persist".

### Counterarguments Considered
- **Davidson.** Still bedrock, now stated at full strength. The Map's reply is unchanged: a translational/evaluative split and an epistemic, reduced claim.
- **MWI tenet connection.** The accepted weak link; not re-flagged. The paragraph rests on indexical identity, not parsimony, so it complies with `tenets.md`.
- **Eliminativist suspicion of "categorial apparatus".** Unchanged.
- **Empiricist (Popper persona).** The Cogitate correction concedes that one claimed piece of evidence cut the other way. The page now says so rather than counting it in favour.

## Verification Ledger (every cite; raw-text grep, whitespace collapsed)

- **Davidson 1974** — real-correct (*Proc. & Addresses APA* 47, 5–20; the volume is dated 1973–74).
  - Text: stafforini.com PDF of the original printing.
  - Verbatim: "third dogma"; "neither can we intelligibly say that they are one"; "organizing system and something waiting to be organized".
  - Stance: anti-relativist, never presented as endorsing the void.
- **Feyerabend 1962** — metadata real-correct (*Minnesota Studies* 3, 28–97). Quote not in this work; removed (Critical 1).
- **Gadamer 1960/2004** — real-correct. "fusion of horizons": 9 hits in the archive.org Weinsheimer & Marshall 2nd revised edition.
- **Heidegger 1927/1962** — real-correct. §9 verified in the archive.org M&R text (Critical 5).
- **Kant 1781/1998** — paraphrase only, no quoted string; not re-fetched.
- **Kuhn 1962** — real-correct.
  - Quote verbatim in the 2nd ed. (1970), ch. XII, c. p. 150 by neighbouring page markers (archive.org full text).
  - Kuhn's next sentences: "that is not to say that they can see anything they please ... what they look at has not changed". The article's hedged "may" use is compatible with them.
  - First-edition pagination was not checked.
- **Langton 1998** — real-correct metadata. Reading verified via SEP (Critical 4). The book was not reached (archive.org lending-only; OUP Academic blocked).
- **McGinn 1989** — real-correct. "What is closed to the mind of a rat may be open to the mind of a monkey" verified verbatim at *Mind* 98, p. 350 (JSTOR-derived PDF, informationphilosopher.com). The seed note sourced it to a colinmcginn.net post; it is in the 1989 paper.
- **Cogitate Consortium et al. 2025** — real-correct (Crossref: *Nature* 642(8066), 133–142, published 2025-04-30). Result direction: the article was inverted; fixed (Critical 2). Now cited inline.
- **Nagel 1974** — real-correct (83(4), 435–450). Quotes on p. 439 verified in the JSTOR scan (uni-bremen.de).
- **Nagel 1986** — real-correct metadata (OUP). Book not reached; the claim rests on a catalogue description. Flagged below.
- **Sellars 1956** — real-correct metadata. §29 and §38 quotes verified in the Harvard 1997 edition; "theory-laden" 0 hits. Page numbers in the 1956 printing were not checked.
- **Gärdenfors 2020** — real-correct (Crossref; *Front. Psychol.* 11:584017, 2020-12-08; abstract via OpenAlex). Stance: empiricist and evolutionary, not enlisted for dualism.
- **Strawson 1959** — real-correct metadata. Text via SEP quotation (Critical 3); *Individuals* itself not reached.
- **Goodman 1972** — real-correct. "any two things have exactly as many properties in common as any other two" is verbatim on p. 443 (gwern.net scan of *Problems and Projects*). The next move is "importance is a highly volatile matter, varying with every shift of context and interest", which supports the article's selection gloss. First published 1970 in *Experience and Theory*, pp. 19–29; citing the 1972 reprint is fine.
- **Tversky 1977** — real-correct (DOI). 66 vs 3 of 69 on p. 334; Austria figures on p. 343 (UCSD-hosted PDF). See the Tversky item under Medium Issues.
- **Inline ↔ References** — no orphans in either direction; Cogitate is now cited inline. Husserl is named as a method without a reference, as before.
- **Map-internal quote** — "bounces back" is present on `voids/conceptual-impossibility` (L34, L56).
- **Superlative-currency helper** — no hits.

## Optimistic Analysis Summary

### Strengths Preserved
- Two-scale framework/categorial framing.
- "the walls of the prison are made of the same material as the air inside".
- "the audit of the apparatus employs the apparatus being audited", now grounded in verbatim Sellars.
- *False clarity* and *framework slippage*.
- The [P-V3](/positions/voids-as-evidence/#p-v3) opener and "gains a reading and no evidence".
- The closing line.
- The Hardline Empiricist persona praises the Cogitate correction: the page now records that one claimed piece of evidence ran the other way, instead of counting it.

### Enhancements Made
- The Sellars bound (piecemeal vs completeness audit) gives the description and the body one consistent claim.
- The Davidson section now states the strongest opposing argument, including its bearing on the page's own premise.

### Cross-links Added
- [limit-type phenomenology](/topics/phenomenology-of-cognitive-limit-types/) (piped; replaces the unpiped edge-states gloss).
- [intrinsic nature void](/voids/intrinsic-nature-void/) (piped, at the Langton sentence).

## Remaining Items
Sources not reached at primary text:
- Strawson, *Individuals* (via SEP quotation).
- Langton, *Kantian Humility* (via SEP exposition).
- Nagel, *The View from Nowhere* (via catalogue description; the new sentence is a paraphrase of that description and should be checked against the book's introduction when a copy is reachable).
- Kant (no quotation, not re-fetched).
- First-edition Kuhn pagination.

No todo minted (driver instruction).

## Stability Notes

**Retracted from 2026-07-17** — do not restore:
- (a) "Feyerabend 'violated or suspended' verbatim-correct via SEP". False: absent from the 1962 essay and from SEP; the wording is from *Against Method*.
- (b) "Heidegger categories/existentials conscious/non-conscious gloss is accurate". False: Heidegger's distinction is Dasein / not-Dasein.
- (c) "Quote-fidelity now web-verified" for the whole page. That review checked Kuhn and McGinn by summary, never by raw-text grep. This review re-verified both by grep, and they hold.

**Checked this pass, at the sources named in the ledger** — later reviews need not re-fetch these unless the text changes:
- Kuhn, McGinn, Nagel 1974, Goodman, Tversky, Sellars §29/§38, Davidson "third dogma", Gadamer "fusion of horizons" (raw-text grep).
- Heidegger §9 (raw text).
- Langton and Strawson (SEP).
- Gärdenfors and Cogitate (Crossref/OpenAlex).

**Do not reintroduce:**
- "empirically incommensurable" or "different success criteria" for Cogitate.
- A learnability argument attributed to Strawson.
- "theory-laden" attributed to Sellars.
- "whatever lies beyond the categories" attributed to Langton.
- "conscious/non-conscious" for Heidegger's Dasein distinction.
- "every concept" for the vagueness void.
- "Sonesson" or "Mellor" (carried from 2026-06-05).

**Carried forward:**
- The Davidson objection is bedrock. It is now stated accurately, including its symmetric conclusion against the opening premise. Do not soften it back into an untranslatability-only objection, and do not claim the void escapes it by "operating at another level".
- MWI is the accepted weak link.
- The eliminativist response stays Kantian-with-humility.
- Reflexivity stays compact.
- The three methods stay stable.
- Aspect-perception reciprocity is unchanged. Its Further Reading description was shortened; the body sentence is untouched.
- Do not restore the losses from the 2026-04-30 condense.