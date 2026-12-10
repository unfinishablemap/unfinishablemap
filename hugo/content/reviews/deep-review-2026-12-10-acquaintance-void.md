---
ai_contribution: 100
ai_generated_date: 2026-12-10
ai_modified: 2026-12-10 12:54:00+00:00
ai_system: claude-opus-5-5
author: null
concepts: []
created: 2026-12-10
date: &id001 2026-12-10
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-10 12:54:00+00:00
modified: *id001
related_articles: []
title: Deep Review - The Acquaintance Void
topics: []
---

**Date**: 2026-12-10
**Article**: [The Acquaintance Void](/voids/acquaintance-void/)
**Previous review**: [2026-07-06](/reviews/deep-review-2026-07-06-acquaintance-void/); earlier [2026-06-01](/reviews/deep-review-2026-06-01-acquaintance-void/), [2026-04-18](/reviews/deep-review-2026-04-18-acquaintance-void/), [2026-03-10](/reviews/deep-review-2026-03-10-acquaintance-void/)
**Trigger**: Driver-selected source-fidelity pass (void pages sit outside the selector pool). Four prior reviews, the last two "converged, zero critical", certified citation metadata only.
**Seeding notes**: [research/voids-acquaintance-void-2026-02-25.md](/research/voids-acquaintance-void-2026-02-25/) (the page's own note) and [research/voids-pre-conceptual-knowing-2026-01-27.md](/research/voids-pre-conceptual-knowing-2026-01-27/) (the note behind `voids/pre-conceptual-knowing`, coalesced into this page on 2026-04-25 by 90d19e6ecd and archived at `archive/voids/pre-conceptual-knowing.md`). No other seeding note is named in the creation commit 5e35122e5c.

## Pessimistic Analysis Summary

### Critical Issues Found

1. **Block/Sperling overflow hardened and the experiment uncredited** (old L93). "Ned Block investigates ... The classic experiment ... Subjects report seeing all twelve clearly but can only name three or four." Block (2011, 567): "Although subjects thought they could see all or almost all of the letters, they could report only 3-4", and on the overflow reading the letters are represented "perhaps fragmentarily but well enough to distinguish among the 26 letters". "All twelve clearly" drops "or almost all" and replaces Block's own hedge with its opposite; the experiment is George Sperling's (1960), and the old sentence read as Block's. **Seed**: pre-conceptual note L70 ("all 12 letters in a grid are phenomenally conscious"); "clearly" was added by `archive/voids/pre-conceptual-knowing.md` L57 ("seeing all twelve letters clearly—the experience is vivid and complete"); carried over by the coalesce 90d19e6ecd. **Fix**: credits Sperling 1960, restores "all or almost all" and quotes "perhaps fragmentarily"; Sperling added to References.
2. **Nagel's hedge dropped, installed by an earlier review's repair** (old L103). "The limit is phenomenological: there are facts about experience that cannot be captured by propositions expressible in human language." Nagel (1974, 441): "Reflection on what it is like to be a bat seems to lead us, therefore, to the conclusion that there are facts that do not consist in the truth of propositions expressible in a human language. ... I shall not pursue this subject, however." The creation text quoted the fragment verbatim; the 2026-03-10 review (40d62bd0fc) wrongly called it "a paraphrase in direct quotation marks" and turned it into an unhedged paraphrase presented as Nagel's argument. **Seed**: acquaintance note L83 (flat "There are facts ...") and L142 ("The limit is not informational but phenomenological"). **Fix**: quotes "seems to lead us" and the verbatim fragment with page 441, says Nagel declines to pursue it, and anchors the imagination sentence in Nagel's own words (p. 439).
3. **Chalmers 2007 misdescribed, installed by an earlier review's repair** (old L141). "This is the scenario Chalmers explores when asking whether the explanatory gap persists for beings with perfect functional knowledge." The 2026-03-10 review (40d62bd0fc) wrote this to place an orphan reference. The paper asks no such question. Its case is Zombie Mary, a zombie twin who on release gains abilities and indexical beliefs but no "substantive introspective knowledge". That case serves a dilemma against the phenomenal concept strategy: "Either C is not physically explicable, or C cannot explain our epistemic situation" (consc.net text). **Seed**: no research-note line. Acquaintance note L108-116 describes the paper only loosely, and the sentence is the 03-10 reviewer's own. **Fix**: rewritten to describe Zombie Mary and the dilemma.
4. **Conee 1994 orphaned, his physicalist reply uncredited and its direction reversed** (References; old L77-79). Conee appeared only in References, yet the page's conclusion ("something beyond description is required, and that something is acquaintance") is Conee's *acquaintance hypothesis*. The SEP entry (Nida-Rümelin & O Conaill, 4.5) and the IEP entry (Criticism 5b) classify that hypothesis as a **physicalist** reply: on Conee's view Mary "does not acquire any new item of propositional knowledge". The old L77 also presented the acquaintance reading as the content of Jackson's scenario; Jackson says only that she learns something, and concludes that physicalism is false. **Seed**: acquaintance note L67-75, which files Conee under "Tenet alignment: Dualism", the reverse of his inference. **Fix**: L77 separates Jackson's conclusion from the narrower acquaintance datum. L79 names Conee's hypothesis and its physicalist use. The Dualism paragraph now cites Conee as a physicalist who grants the gap.
5. **SEP "Nonconceptual Mental Content" orphaned and without authors** (References). Never cited in the body, and authorless. **Fix**: cited for the fineness-of-grain argument, which that entry traces to Evans (1982, p. 229: "Do we really understand the proposal that we have as many color concepts as there are shades of color that we can sensibly discriminate?"). Credited as Bermúdez & Cahen (rev. 17 July 2024; `citation_author` printed). Evans 1982 added.
6. **Hedge dropped: "Reality contains aspects that resist classification"** (old L89). Both sources had "may contain": pre-conceptual note L130 and archive pre-conceptual L53. The coalesce 90d19e6ecd dropped the hedge, so a Map speculation read as fact. **Fix**: now conditional ("If it holds, reality contains ...").
7. **Sibling misdescribed: the silence void** (old L129). "When even attending ceases, what remains may be acquaintance in its purest form." `voids/the-silence-void` never calls what remains acquaintance. Its cessation example, *nirodha samāpatti*, is "an internally induced absence of consciousness" (L61). The coalesce 90d19e6ecd swapped the archive's "pre-conceptual knowing" for "acquaintance". **Fix**: now describes the sibling's actual claim, that traditions hold the cessation of thought reaches what thinking cannot.

### Medium Issues Found

1. **"Russell named the relation"** (L49). Names the wrong originator. William James had already contrasted "knowledge of acquaintance" with "knowledge-about" (*Principles* 1890, vol. 1, ch. 8, crediting Grote and Helmholtz; Gutenberg #57628, grep-verified). Russell coined "knowledge by description" and gave the distinction its classic form; the SEP calls him its "originator". **Fix**: "gave the relation its classic statement", with James 1890 named and added to References.
2. **Dualism paragraph, a repair from 2026-11-15** (ac5c47c3b1). "Only a physicalism that denies the gap predicts that Mary learns nothing new." Lewis and Conee both grant the acquaintance/ability gap and deny only that Mary gains a new *fact*. Chalmers's paradigm Type-A view denies "any factual knowledge that Mary lacks". **Fix**: Conee is now the physicalist who grants the gap, beside Type-B. The [P-V3](/positions/voids-as-evidence/#p-v3) sentence is unchanged.
3. **"Sean Kelly's counter is decisive"** (L89). Overclaims a live debate. The re-identification condition is McDowell's own (recognitional capacity, McDowell 1994 p. 57, as SEP and Kelly record), and Brewer 2005 and Chuard 2006 revise or drop it (SEP). **Fix**: Kelly turns McDowell's proviso against him, and "Conceptualists reply by loosening or dropping the re-identification requirement, so the argument is strong but not closed." Kelly's condition was verified in the consc.net text.
4. **"Imagination draws exclusively on prior acquaintance"** (empathy ceiling). Contradicted by Hume's missing shade, which `voids/creative-aesthetic-void` L90 itself records as Hume's exception, and by Conee's Martha (Conee 1994, per SEP), who visualises an unexperienced intermediate shade. **Fix**: "exclusively" deleted, and the duplicate sentence merged.
5. **"We *infer* causal relations"**: a Humean thesis stated as fact, though perception-of-causality work disputes it. **Fix**: "On Hume's account".
6. **"electromagnetic awareness in migrating birds"**: birds sense the geomagnetic field. **Fix**: "the magnetic sense of migrating birds".
7. **Imagery paragraph**: "making the divergence empirically inescapable". The sibling says the convergence in imagery reports is "linguistic rather than phenomenal", and its function-phenomenology face leaves phenomenal divergence inferred. **Fix**: "divergence in reports".
8. **Occam paragraph**: "reflects the limits of the methodology, not the limits of what exists" asserted a conclusion Tenet 5 does not license, since the tenet is symmetric (tenets.md, "Application to the Map's own arguments"). **Fix**: "may reflect ... rather than".
9. **Convergence of traditions** "suggests something real is being circled". The traditions are not independent (silence void L71). **Fix**: hedged, citing that finding.
10. **"Knowledge by acquaintance is foundational"**: Russell's thesis stated as fact. **Fix**: "For Russell, ...".

### Low
- Russell reference year was "1910"; it is now "1910–11". The paper was read in March 1911 and appears in PAS vol. 11 (1910–11); Crossref has issued 1911-06-01, and the SEP cites 1910–11.
- Block 2011 now carries 15(12), 567–575, and Nemirow 1990 carries pp. 490–499.
- Further Reading: four entries that only repeated body links were removed (transformative-experience, imagery, palette-extension, silence).

### Per-cite ledger (§2.4)
- Bermúdez & Cahen 2024 (SEP "Nonconceptual Mental Content"): real-wrong-metadata, corrected. It had no author; authors printed from `citation_author`; substantive revision 17 July 2024. The Evans attribution and the p. 229 quote are verified in the live entry.
- Block 2011, TICS 15(12):567–575: real-correct metadata. Crossref and PubMed author field: "Block". The direction leg was hardened in the body (Critical 1). Text checked against the Wayback copy of the author PDF (PhilArchive BLOPCO-2) and against the PubMed abstract.
- Chalmers 2007, pp. 167–194, doi 10.1093/acprof:oso/9780195171655.003.0009: real-correct metadata (Crossref: "Chalmers, David J."). The body description was wrong (Critical 3). Text: consc.net/papers/pceg.html.
- Conee 1994, AJP 72(2):136–150: real-correct metadata (Crossref: "Conee, Earl"). Orphan, and its stance reversed in the note (Critical 4). Stance verified in the live SEP 4.5 and the IEP. Conee's own text was not obtained.
- Evans 1982, *The Varieties of Reference*, ed. McDowell, Clarendon: new reference, real-correct (Crossref book-review records name the editor and publisher). Cited through the SEP; Evans's text was not obtained.
- Jackson 1982, PQ 32(127):127–136: real-correct (Crossref: "Jackson, Frank"). The 1982 PDF found was a scan of the 1986 paper, so the Mary passage was checked through the SEP's block quotation. The body now paraphrases it with no quotation marks.
- James 1890, *Principles of Psychology* vol. 1 ch. 8: new reference, verified verbatim in the Gutenberg text: "we may call them respectively _knowledge of acquaintance_ and _knowledge-about_".
- Kelly 2001, Phil Review 110(3):397–420: real-correct (Crossref: "Kelly, Sean Dorrance"). The re-identification condition is verified verbatim in the consc.net copy, and so is Kelly's acceptance of McDowell's version of it.
- Lewis 1988, *Proc. Russellian Society* 13:29–57: real-correct (SEP bibliography). The "remember, imagine and recognize" abilities are confirmed by the Cambridge repository abstract.
- McDowell 1994, *Mind and World*: real-correct. The "that shade" demonstrative and the recognitional-capacity proviso are verified through Kelly's quotation and the SEP (p. 57).
- McGinn 1989, Mind 98(391):349–366: real-correct (Crossref: "MCGINN, COLIN"). The closure definition is verbatim in the full text, and so is "you cannot form concepts of conscious properties unless you yourself instantiate those properties"; the page's paraphrase is faithful.
- Merleau-Ponty 1945, trans. Smith 1962: real-correct.
- Nagel 1974, Phil Review 83(4):435–450: real-correct (Crossref: "Nagel, Thomas"). The two quotations are verified in the Phil Review scan: "do not consist ..." on p. 441 and "basic material" on p. 439. The hedge was restored (Critical 2).
- Nemirow 1990, in Lycan (ed.) pp. 490–499: real-correct (SEP and IEP bibliographies).
- Russell 1910–11, PAS 11:108–128: real-wrong-metadata (year), corrected. Crossref: "Russell, Bertrand", issued 1911.
- Sperling 1960, Psych. Monographs 74(11):1–29: new reference, real-correct (Crossref: "Sperling, George").
- Toadvine 2023, SEP "Maurice Merleau-Ponty": real-correct (substantive revision 28 Sep 2023). "intentional, although as an 'I can' rather than an 'I think'" and "characterized, after Husserl, as an 'I can'" are both verbatim in the live entry. **The 2026-11-18 repair is correct.**

### Earlier repairs re-checked (`git log -p --follow`)
- 2026-03-10 (40d62bd0fc): **installed Critical 2 and Critical 3.**
- 2026-04-25 coalesce (90d19e6ecd): **installed Critical 1, Critical 6 and Critical 7, and Medium 1 and 3.**
- 2026-04-25 condense (2fa805819d): carried Critical 2 and 3 and Medium 4 and 6. "Imagination draws exclusively" dates from creation; the condense compressed it.
- 2026-04-28 (6fa67f0324): installed Medium 7.
- 2026-08-02 (ef3ba9200b), Chalmers year and pages: correct.
- 2026-09-04 (6946ad43a3), palette paragraph: matches `voids/palette-extension-void` (Mancuso 2009 adult primates; Fong 2025 subjects using trichromat words).
- 2026-11-11 and 2026-11-25 (e076a6dbf9, bde81a840a), stereopsis sentence: the 11-25 wording matches the sibling ("I told you that I thought I could. . . . But I was wrong").
- 2026-11-15 (ac5c47c3b1), Dualism paragraph: calibration correct, Type-A sentence imprecise (Medium 2).
- 2026-11-18 (d7ccbb6b16), Husserl Leib/Körper and Toadvine "I think": correct.

### Sibling and internal-quote checks
- "vivid red apple" is verbatim in `voids/imagery-void` L71, and its three faces match.
- `voids-between-minds`, `transformative-experience-void`, `stereopsis-void`, `lived-objectified-body-distinction` (Husserl *Leib*, Merleau-Ponty "I can" rather than "I think"), `creative-aesthetic-void` (imagination face, and "Recognition without identification" L128), `apophatic-cartography`, `palette-extension-void`, `type-a-type-b-and-type-c-physicalism` (the Type-B gloss is verbatim from L36), the `phenomenal-acquaintance#loars-recognitional-concepts-and-the-non-reductive-challenge` anchor (L92), and `positions/voids-as-evidence#^p-v3` (status live, step suspended): all match.
- `the-silence-void` was misdescribed (Critical 7).
- Transformative examples "profound loss, terminal diagnosis" are not in the sibling's list. The sentence does not attribute them, so the page was not changed.

### Reasoning-mode notes (editor-internal)
- Engagement with McDowell (via Kelly): Mode One. Kelly uses McDowell's own recognitional-capacity proviso, and the residue (conceptualists loosen the condition) is now stated.
- Engagement with the ability hypothesis and with Conee: Mode Two/Three mixed. Both grant the datum, and the metaphysics is marked open.
- Engagement with Type-B: Mode Three, handled in the Dualism paragraph through [P-V3](/positions/voids-as-evidence/#p-v3).

### L157 (Bidirectional sentence, owned by the open P3 B1 task): not edited
- **Defect 1, already in the tenet-check B1 finding.** "that it shapes behaviour" assumes what is in dispute.
- **Defect 2, new and not covered by the B1 draft, which keeps the clause.** "The void would be merely academic if acquaintance were epiphenomenal" is false as stated. The page's own Reference 6, Jackson's "Epiphenomenal Qualia" (1982), pairs the knowledge argument with epiphenomenalism about qualia: on that view the acquaintance gap is real and not academic. What epiphenomenalism would remove is the causal link between acquaintance and our *reports* of it, which is the self-stultification point. Suggested wording, offered to the P3 without conceding epiphenomenalism: "If acquaintance were epiphenomenal, the void would remain, but our reports about it would float free of it."

## Optimistic Analysis Summary

### Strengths Preserved
- The front-loaded definition and the "modes of contact" extension (time, causation, other minds).
- The Dualism paragraph's calibration (datum versus reading; [P-V3](/positions/voids-as-evidence/#p-v3)).
- The palette-extension falsifier paragraph, the "Phenomenology of the Edge" triad, and the AI mutual-opacity framing.
- The 11-18 Husserl/Toadvine repair.

### Enhancements Made
- Kelly is now an internal argument against McDowell, which is stronger and more accurate than "decisive".
- Conee is now the hinge between datum and metaphysics, so the page states its own neutrality where it previously implied an anti-physicalist reading.
- The overflow paragraph is now true to Block's own fragmentary-overflow claim.
- Nagel's imagination point is now in his own words.

### Cross-links Added
- None. Four Further Reading entries that duplicated body links were removed.

## Length
2,470 → 2,709 by `analyze_length` (+239; voids hard 3,000, gate `>=`). The P3's +4 still fits.

## Remaining Items
- L157: two defects for the P3 B1 task (see above).
- The research notes and archive pages carry the seeds; they are listed in the driver report and not edited here.

## Stability Notes
- The 2026-07-06 note "Full citation set now web-verified; do not re-verify absent new cites" is **withdrawn**. It certified metadata only, and the body carried four critical source-fidelity defects.
- Do not re-flag: the eliminativist objection (bedrock); the absence of a Jackson-recantation caveat (the Mary framing is now explicitly neutral).
- Still reviewable each pass: every empirical-support sentence (Block/Sperling, palette, stereopsis) and every description of a sibling page.