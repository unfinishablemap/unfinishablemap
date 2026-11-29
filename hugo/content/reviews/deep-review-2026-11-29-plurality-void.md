---
ai_contribution: 100
ai_generated_date: 2026-11-29
ai_modified: 2026-11-29 04:05:21+00:00
ai_system: claude-opus-5-5
author: null
concepts: []
created: 2026-11-29
date: &id001 2026-11-29
draft: false
human_modified: null
last_curated: null
lastmod: 2026-11-29 04:05:21+00:00
modified: *id001
related_articles: []
title: Deep Review - The Plurality Void
topics: []
---

**Date**: 2026-11-29
**Article**: [The Plurality Void](/voids/plurality-void/)
**Previous review**: [2026-07-18](/reviews/deep-review-2026-07-18-plurality-void/) (prior: [2026-06-04](/reviews/deep-review-2026-06-04-plurality-void/), [2026-04-28](/reviews/deep-review-2026-04-28-plurality-void/), [2026-03-10](/reviews/deep-review-2026-03-10-plurality-void/); also [pessimistic 2026-06-04](/reviews/pessimistic-2026-06-04-plurality-void/))

## Context

The driver chose this page; `deep_review.py` never selects voids. It belongs to the February cohort (created 2026-02-24 from `research/voids-plurality-void-2026-02-24`). Since the 2026-07-18 review the body has changed substantively in four commits: the manyism link (10-07), the Schechter role fix plus the partial-unity fold plus the Relation rewrite (10-26, `2fe31c3881`), the [P-V3](/positions/voids-as-evidence/#p-v3) calibration of the Dualism paragraph (11-15), and the Coleman quotation fix (11-18). The July Stability Notes ("converged", "citations verified 06-04") were therefore treated as claims to test, not as exemptions.

**Length**: 2,513 → 2,800 (`analyze_length`; voids soft 2,000 / hard 3,000, so 199 words of headroom under the `>=` gate). By section (whitespace split, so not identical to `analyze_length`): prose 2,098 → 2,235 (+137, after four trims that recovered about 40), Further Reading unchanged at 86, References 330 → 480 (+150; six entries added and three annotated). The page was in soft warning before the review. The growth is almost all source corrections (James, Nagel, de Haan, DID) and the reference entries those corrections need. Superlative sweep (`find_superlative_claims`): no hits.

## Verification ledger (publisher of record or primary text, 2026-11-29)

Method: raw text fetched with curl or WebFetch, whitespace collapsed, then grepped (`grep -F` or Python `str.count`). "Primary" means the cited work's own text was searched.

### Quotations

| Quoted string (article) | Source checked | State |
|---|---|---|
| "Consciousness is a singular of which the plural is unknown." | Schrödinger, *What is Life?* full text, archive.org `what-is-life-erwin-schrodinger` (CUP 1962 reprint; contains no *Mind and Matter* text) and `WhatIsLife-EdwinSchrodinger` (Canto). Primary. | **Verbatim, but in the wrong work.** The passage is in the Epilogue "On Determinism and Free Will" of *What is Life?* (first published 1944), next to "Consciousness is never experienced in the plural, only in the singular". The References entry gave *Mind and Matter* (1958). Corrected. The 04-28 and 06-04 reviews "verified" *Mind and Matter*; `topics/open-individualism-and-the-de-combination-problem` already cites *What is Life?* 1944, so this page was the corpus outlier. |
| "Experience excludes, as well as includes" (Coleman 2014, §5) | Coleman's submitted manuscript, UHRA eprint 3664 PDF. Primary. | Verbatim, count 1, inside §5 "Subjects do not Combine". Real-correct. |
| "both your experiences to the exclusion of all other experiences and my experiences to the exclusion of all other experiences" / "seems flatly contradictory" | SEP "Panpsychism" (Goff, Seager & Allen-Hermanson; substantive revision Fri 13 May 2022), raw HTML. | Both verbatim, count 1 each. Real-correct (the 11-18 fix holds). |
| "there is nothing that would even count as successfully imagining what it is like to have a partially unified consciousness" | SEP "The Unity of Consciousness" §3.1.4 (substantive revision Mon 21 Apr 2025), raw HTML. | Verbatim, count 1, attributed there to Schechter 2014. The chapter was not reached, and the page already says it quotes via the SEP. The surrounding paraphrase had widened Schechter's claim: "no contender can be rejected on a priori grounds alone" versus the SEP's "unacceptable … to reject all contenders but the single stream view on purely a priori grounds". **Qualifier restored.** |
| "absolute insulation, irreducible pluralism, is the law" | James, *Principles*, ch. IX "The Stream of Thought", psychclassics.yorku.ca. Primary. | Verbatim, vol. 1 p. 226. Real-correct. Page added to the reference. |
| "two separate spheres of conscious awareness... running in parallel in the same cranium" | Primary NOT reached. Secondary sources: Marks, *Routledge Encyclopedia of Philosophy* "Split brains" (1998), and the Berkeley Scientific Journal PDF (eScholarship qt7mw2m9ft), which gives "…we deal with two separate spheres of conscious awareness, i.e., two separate conscious entities or minds running in parallel in the same cranium…". | The ellipsis is a fair elision of ", i.e., two separate conscious entities or minds". The quote had **no citation and no References entry**. Added Sperry (1968), *Harvey Lectures* 62: 293–323 (pages from rogersperry.org; Nagel 1971's notes list the same lecture), flagged as uncollated. The assignment to the 1968 lecture rests on the BSJ reference list alone, and `voids/boundary-and-projection` cites Sperry 1984 for the same words (see follow-ups). |
| "a non-whole number of conscious agents" | de Haan et al. 2020, PMC7305066 full text via efetch. Primary. | Verbatim, but it is **de Haan et al.'s gloss** ("some philosophers have suggested … (Nagel, 1971; Perry, 2009), for instance one and a half first-person perspectives"), and the article printed it with no source. Now attributed to de Haan et al. and set against Nagel's own wording (next row). |
| (new) "there is no whole number of individual minds that these patients can be said to have" | Nagel 1971, *Synthese* scan with text layer (neuroteoretica.org PDF, page headers 397–413 checked). Primary. | Verbatim, p. 409. |
| (new) "does not supply us with understanding" | Same. Primary. | Verbatim, p. 407. It replaces the paraphrase "found a poorly integrated single mind unintelligible": Nagel's word "intelligible" is applied to temporal alternation ("it would be intelligible, though mysterious"), and he never calls the one-mind hypothesis unintelligible. |
| (new) "explains nothing"; "by the presence of a numerically single subject is an illusion" | Same. Primary. | Both verbatim, p. 410. The closing hedge ("we shall be unable to abandon the idea") is on p. 411. |
| (new) "unfounded in principle"; "the logic"; "fairly, squarely, and irrevocably" | James, *A Pluralistic Universe* (Longmans 1909), archive.org `pluralisticunive00jameuoft` djvu text. Primary. | All verbatim: "give up the logic, fairly, squarely, and irrevocably" in Lecture V (pp. 211–212), and "our old objection to the self-compounding of states of consciousness … is unfounded in principle" in Lecture VII (pp. 285–286). |
| "an air of suspicion" (Bayne 2010, p. 46) | Not re-reached today: Google Books returned "automated queries" and exact-phrase web search gave 0. | **Carried, not re-verified.** It rests on the 2026-10-26 research note's Google Books snippet (p. 46, with control queries). Same status for "weakly inconceivable" (p. 44 snippet). |
| Hurley "being partially unified isn't the sort of thing there could be anything it is like to be" (as quoted by Bayne & Chalmers 2003) | consc.net `unity.pdf`. Primary for the quoting work. | Verbatim in Bayne & Chalmers, cited "(Hurley, 1998, p165)". The article's paraphrase is faithful. |
| Lockwood 1994, unable to project himself | British Academy PDF 83p089. Primary. | "Like Nagel (1979, pp. 160,163), I am still unable to project myself into the position of a subject with a partially unified and partially disunified consciousness." Faithful. |

### Citation metadata

- Schrödinger (1958) *Mind and Matter*: **real-wrong-metadata** (wrong work). Changed to *What is Life?* (1944), Epilogue.
- Brook, Raymont & Masrour (2025) SEP: **real-wrong-metadata** (author order). SEP's own citation is "Masrour, Farid, Andrew Brook, and Paul Raymont … (Summer 2025 Edition)", revision 21 April 2025. Corrected and re-alphabetised.
- Hurley (1998) as the source of the *weak unity* label: **real-wrong-metadata** (year and work). Hurley 1994, "Unity and Objectivity", *Proc. British Academy* 83: 49–77 (British Academy PDF 83p049, grep: "a distinction between strong unity and weak unity of consciousness"; Lockwood 1994 p. 91 quotes her p. 68). The body now reads "(1994)" and the reference is added. Hurley 1998 stays for the reply via Bayne & Chalmers.
- Lockwood (1989, ch. 6): the chapter number could not be checked (the archive.org item is access-restricted). Lockwood 1994 p. 92 gives "pp.87-94", so the body now cites the pages.
- Nagel 1971: Crossref 10.1007/BF00413435 gives *Synthese* 22(3–4): 396–413, and the reference read 22(3). Corrected.
- de Haan et al. 2020: Crossref 10.1007/s11065-020-09439-3, *Neuropsychology Review* 30(2): 224–233. Real-correct metadata, but **the claim cited to it was wrong**: the paper never names "Two-Streams, Switch, and Partial Unity" (full-text counts: "switch" 0, "Two-Streams" 0, "viable" 0). Its abstract reports "the body of evidence is insufficient to answer this question" and that "intermediate conceptualizations need to be considered". The sentence was rewritten to what the paper says, and the switch model is now credited to Bayne (SEP note 32: "the most prominent contemporary advocate is Bayne (2008, 2010)"). The 04-28 ("verified against the cited paper") and 06-04 ("VERIFIED venue/vol/pages/models") certifications were false. Note that de Haan et al. 2020 is a collective review whose co-authors include Bayne and Schechter.
- Coleman 2014: Crossref 10.1007/s10670-013-9431-x, *Erkenntnis* 79(1): 19–44. Real-correct.
- Schechter 2014: Crossref DOI ending .003.0015 (MIT Press), pp. 347–374. Real-correct.
- Schechter 2018: SEP §3.1.5 confirms that her view is two minds or subjects in a single person. Real-correct.
- Lopez 2025: Crossref 10.1007/s11098-025-02339-3, *Phil. Studies* 182(8): 2159–2190. Real-correct. The LMU open-access PDF has "a partial rather than total kind of unity" and "global layer of experience".
- Saunders 2010: Crossref, *Many Worlds?* pp. 181–205. Real-correct.
- Lockwood 1994: British Academy PDF, pp. 89–95. Real-correct.
- Bayne & Chalmers 2003, Bayne 2010, Dennett 1991, Goff 2017, Hurley 1998, Wallace 2012, Schechter 2018: standard book metadata, consistent with the SEP bibliography and the 10-26 research note. Not re-fetched.
- Added: Pinto et al. 2017 (Crossref 10.1093/brain/aww358; *Brain* 140(5): 1231–1237 per de Haan's reference list), Reinders et al. 2012 (Crossref 10.1371/journal.pone.0039279, *PLoS ONE* 7(6): e39279), Roelofs 2019 (OUP; matches `concepts/manyism` ref 1), James 1909, Hurley 1994, Sperry 1968.

### Result direction, cited-author stance, inline ↔ References

- **Reinders et al. 2012** (OpenAlex abstract): DID patients' identity states "were not convincingly enacted by DID simulating controls". The abstract also calls DID "a disputed psychiatric disorder". Direction matches the article. The article had said "DID demonstrates … centres of experience". It now reads "a disputed diagnosis, presents … identity states".
- **de Haan et al. 2020**: reports an open question, not a model inventory (see above).
- **Pinto et al. 2017**: cited only as the paper that reopened the question. Its title ("divided perception but undivided consciousness") was checked at Crossref.
- **Author stances**: Nagel's own diagnosis is deflationary about a numerically single subject (p. 410). The page now says so, instead of recruiting his no-whole-number verdict for the void without that context. Lockwood, Bayne, Schechter, Hurley and Lopez are not enlisted for dualism. Schrödinger's monism is acknowledged in the lead. Coleman, Goff and Roelofs are panpsychist-side authors and appear only as reporters of the combination difficulty. Dennett is a physicalist and is marked as such by his position.
- **Inline ↔ References**: every inline (surname, year) now has an entry, and every entry is cited. Sperry, Pinto, Reinders, Roelofs, Hurley 1994 and James 1909 were added; Sperry and Roelofs had appeared inline with no entry at all. The keys were checked by surname and year in both directions.

## Pessimistic Analysis Summary

### Critical issues found and fixed (8)

1. **Schrödinger quote credited to the wrong work.** OLD ref "Schrödinger, E. (1958). *Mind and Matter*" → NEW "Schrödinger, E. (1944). *What is Life? …* (Epilogue, 'On Determinism and Free Will')".
2. **James's resolution reversed.** OLD "He spent two decades attempting to reconcile this with the apparent need for consciousness to compose, without resolution. The problem has outlived every proposed solution since." → NEW "In 1909 he withdrew his old objection to the self-compounding of states of consciousness as 'unfounded in principle', but only by giving up 'the logic' of identity 'fairly, squarely, and irrevocably' (*A Pluralistic Universe*, Lectures V and VII). No account of compounding since has won general assent." James did resolve the tension on his own terms. The "never resolved" line came from the seeding note (L116, L149) with no source.
3. **de Haan et al. credited with a model trichotomy they do not give.** OLD "De Haan et al. (2020) note that competing models—Two-Streams, Switch, and Partial Unity—remain viable." → NEW "A collective review by de Haan et al. (2020), written as Pinto et al. (2017) reopened the question, reports a consensus that the evidence is insufficient and that the answer may be intermediate. The philosophical contenders include two streams, a single stream switching between hemispheres (Bayne 2010), and partial unity."
4. **A gloss printed as a quotation with no source, standing in for Nagel's view.** OLD "Some philosophers have suggested split-brain may involve 'a non-whole number of conscious agents'—one and a half perspectives, perhaps. The very incoherence of fractional consciousness points to the void. … yet the empirical evidence refuses to yield a whole number." → NEW "Nagel's own verdict was not two minds but that 'there is no whole number of individual minds that these patients can be said to have' (1971, p. 409); de Haan et al. (2020) push the thought further, to 'a non-whole number of conscious agents', one and a half perspectives perhaps. The apparent incoherence … yet the evidence has not settled on a whole number." The fix also removes an internal tension: the previous paragraph treats a non-whole count as the partial-unity model's coherent payload, so "the very incoherence" contradicted it. "Refuses to yield" overstated the evidence.
5. **Nagel paraphrase hardened.** OLD "Thomas Nagel (1971) found a poorly integrated single mind unintelligible" → NEW "Nagel (1971) judged that a single but dissociated mind 'does not supply us with understanding' (p. 407)".
6. **Hurley's label misdated.** OLD "Susan Hurley (1998) labelled the result *weak unity*." → NEW "Susan Hurley (1994) …", with a reference added. As it stood, the page had Hurley coining in 1998 a term that Lockwood 1994, cited in the same paragraph, already quotes from her.
7. **DID empirical overclaim, plus a contradiction with [P-I3](/positions/individuation-and-subjecthood/#p-i3).** OLD "DID demonstrates that one brain can sustain multiple operationally distinct centres of experience … even distinct physiological markers. Neuroimaging further indicates …" plus "The plurality exists but is not experienced as plural …" plus "DID splits consciousness without …" → NEW "DID, a disputed diagnosis, presents one brain sustaining multiple operationally distinct identity states, each with its own personality and sense of identity. The identity states differ in regional cerebral blood flow and psychophysiological response in ways that simulating controls do not reproduce (Reinders et al. 2012)—evidence against mere role-play, though it does not resolve how many consciousnesses are present." plus "Whatever plurality exists …" plus "If DID splits consciousness, it does so without … the split would create multiple singularities …". The old text asserted a plurality of subjects in the same paragraph that said the count is unresolved, and [P-I3](/positions/individuation-and-subjecthood/#p-i3) (updated 2026-10-08) says DID "fixes the subject count neither way".
8. **Mis-sourced tenet reading in the Dennett reply, with a calibration overclaim.** OLD "The Map resists this move: the singularity of experience is among the most certain deliverances of introspection, and explaining it away requires trusting third-person theory over first-person evidence—precisely the strategy the [dualism tenet](/tenets/#dualism) rejects." → NEW "The Map's resistance holds only at the framework boundary: [Posit One](/tenets/background-commitments/) takes subject individuation as primitive, prior to any functional criterion, which is what both deny, and the Map holds it as a posit rather than a result." The Map's commitment to a determinate subject is Posit One (`tenets/background-commitments` L30–36; `tenets.md` L121, L184), not the dualism tenet, whose "rules out" line covers illusionism about consciousness and not deflation of the subject. "Among the most certain deliverances of introspection" would be flagged by a reviewer who accepts the tenets, given the corpus's own introspective-opacity voids. Nagel's p. 410 deflation was added to the same paragraph as the stronger half of the opposition (see Counterarguments).

### Medium issues found and fixed (7)

- **Unsourced Sperry quotation.** Citation added (ledger above).
- **Goff hedge hardened.** OLD "Philip Goff's conceivability argument shows that we can coherently imagine …, suggesting that …" → NEW "Philip Goff (2017) argues that we can conceive of …, so that, if conceivability here licenses possibility, …". The SEP has "he argues" and "If we can infer from the conceivability to the possibility".
- **Combination-problem verdict hardened.** OLD "No adequate account of how consciousness composes has been produced despite decades of work by sophisticated philosophers." → NEW "(… cosmopsychism, manyism) each face serious objections, and none has won general acceptance." Roelofs 2019 claims a solution, so "no adequate account" was the Map's verdict presented as a fact.
- **MWI paraphrase.** OLD "(Saunders, Wallace): branching is fission, and each successor truly says 'I' of its own branch" → NEW "(Saunders, Wallace): each post-branching observer truly says 'I' of its own branch". Saunders 2010 (abstract) argues that branching involves genuine *uncertainty*, and the linked `concepts/many-worlds` reply says nothing about fission. The flat "branching is fission" was not attested in the cited works at the level checked.
- **Schechter qualifier and role.** "the strongest form" → "the stronger form" (SEP: "A more promising version"); "The void keeps her datum" → "The void keeps the datum", because the datum is the objection's, which she states in order to answer; plus the a priori qualifier (ledger).
- **Tenet 5 symmetry.** Added "By the same tenet, the Map's own picture of one subject per brain earns no credit from its simplicity" (`tenets.md` L145: "The discipline is symmetric"). "All fail" became "have not survived scrutiny".
- **Hedges in the lead and description.** "The limit is structural, not a failure of imagination" → "The limit appears structural rather than a failure of imagination"; "We cannot determine" → "We cannot currently determine"; "Some report approaching … triggers" (an unsourced report) → "Approaching … can trigger". Description: "we cannot conceive" → "we cannot imagine …, though that need not make plurality impossible". This matches the body's L53 and L65 and Bayne's weak-inconceivability verdict. Split-brain: "after seven decades" → "after more than six decades" (Gazzaniga, Bogen & Sperry 1962), and "severing the connection" → "the main connection" (de Haan stresses the spared subcortical commissures).

### Low (fixed)

- Nagel issue number. Lockwood chapter → pages. The partial-unity payload is now "the count of streams", because Lockwood's model has one subject. Roelofs is cited, with "his view" → "that view" (Roelofs's pronouns not verified; `concepts/manyism` uses "his") and "share" → "can share".

### Counterarguments considered

- **Nagel's deflation (new to the page).** Nagel holds that a subject containing the mental life is complex, an extensionless one "explains nothing", and the belief in a numerically single subject is "an illusion". This is the strongest internal objection to reading singularity as a datum, and the earlier page cited Nagel only on the other side. It is now stated alongside Dennett, with Nagel's own p. 411 hedge. The reply is boundary-marking (Posit One) and does not claim a refutation.
- **Dennett (multiple drafts)**: bedrock, as before. The reply now names the actual commitment.
- **MWI / Wallace**: bedrock ([P-I5](/positions/individuation-and-subjecthood/#p-i5)). The paraphrase was corrected and the stance is unchanged.
- **Physicalist individuation (organisms, storms)**: already conceded at the Dualism paragraph (11-15). Not re-flagged.

### Reasoning-mode classification (editor-internal)

- Dennett and Nagel: Mode Three. Boundary marking is now honest about which commitment carries it (Posit One), and nothing is dressed as an in-framework refutation.
- Everettians (Saunders, Wallace): Mode Three per [P-I5](/positions/individuation-and-subjecthood/#p-i5), unchanged.
- Coleman and Goff (combination): reported, not replied to; no mode.
- Label leakage grep (direct-refutation, unsupported-jump, bedrock-perimeter, mode-mixed, Engagement classification, `**Evidential status:**`): 0.

### Tenet readings ([P-V3](/positions/voids-as-evidence/#p-v3), Tenet 4, epiphenomenalism)

- [P-V3](/positions/voids-as-evidence/#p-v3): the Dualism paragraph is already graded "offered without evidential weight", and the void is not presented as evidence for dualism. Unchanged.
- Tenet 4: "The plurality void does not refute that answer". The void is not offered as evidence against many-worlds. Unchanged apart from the paraphrase fix.
- Epiphenomenalism: never conceded (grep 0).
- Tenet 5: now symmetric (above).

## Optimistic Analysis Summary

### Strengths preserved

- "The Phenomenology of Trying" (recursive collapse, conceptual emptiness, vertigo): kept apart from one redundant sentence.
- The partial-unity paragraph from 10-26: kept. Its sources (SEP notes 49–50, Lockwood 1994, Bayne & Chalmers 2003) re-verified as above.
- The Coleman / SEP split from 11-18: verified and kept.
- The calibrated Dualism and No Many Worlds paragraphs (10-26, 11-15): kept.
- The Hardline Empiricist praises the DID fix and the de Haan correction: the page now reports the field's stated consensus rather than an invented model inventory.

### Enhancements made

- Nagel's actual verdict and diagnosis, quoted at source (pp. 407, 409, 410, 411).
- James's 1909 reversal, quoted at source.
- The Dennett reply re-anchored on Posit One.
- Six reference entries added.

### Cross-links added

- [Posit One](/tenets/background-commitments/) (piped, bare slug).
- One redundant `[[voids]]` mention removed from "What AI Might See"; the page still links it twice.
- The boundary-and-projection sentence condensed with its link kept.

## Remaining Items

- Bayne 2010 pp. 44 and 46 were not re-reachable today (Google Books block). They carry the 10-26 snippet verification only.
- The Sperry lecture text was not reached, and which Sperry work carries the sentence is unresolved: 1968 here, 1984 on `voids/boundary-and-projection`.
- The Lockwood 1989 chapter number was not verified (the page now cites pp. 87–94).
- Corpus follow-ups (not edited, per brief): see the changelog entry.

## Stability Notes

What was checked on 2026-11-29, for future reviews to rely on:

- **Verified at primary text today**: Schrödinger (*What is Life?* Epilogue), Coleman manuscript §5, SEP Panpsychism (2022 rev.), SEP Unity of Consciousness §3.1.4 and notes 32, 34, 48–50 (2025 rev.), James 1890 p. 226 and 1909 Lectures V and VII, Nagel 1971 pp. 407/409/410/411, Lockwood 1994 pp. 91–95, Hurley 1994 (weak/strong unity), Bayne & Chalmers 2003 (the Hurley quotation), de Haan et al. 2020 full text, Lopez 2025, and the Reinders 2012 abstract.
- **Not verified at primary**: Sperry's wording (secondary only), Bayne 2010 (snippet of 10-26), Schechter 2014 (via SEP only, and the page says so), Lockwood 1989 (via Lockwood 1994), and Schechter 2018 (via SEP §3.1.5).
- The earlier "verified" ledgers (04-28, 06-04) passed two false attributions: Schrödinger to *Mind and Matter*, and the model trichotomy to de Haan. Do not cite those ledgers as evidence.
- Bedrock, do not re-flag: Dennett and Nagel deflation versus Posit One; MWI branch-relative indexicality versus the indexical objection ([P-I5](/positions/individuation-and-subjecthood/#p-i5)); Buddhist no-self is out of scope.
- Do not restore "branching is fission", "the strategy the dualism tenet rejects", "DID demonstrates", or "James … without resolution".
- Length: 2,800 of the 3,000 gate. Further additions must be offset.