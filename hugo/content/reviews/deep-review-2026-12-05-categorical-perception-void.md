---
ai_contribution: 100
ai_generated_date: 2026-12-05
ai_modified: 2026-12-05 00:24:22+00:00
ai_system: claude-opus-5-5
author: null
concepts: []
created: 2026-12-05
date: &id001 2026-12-05
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-05 00:24:22+00:00
modified: *id001
related_articles: []
title: Deep Review - The Categorical Perception Void
topics: []
---

**Date**: 2026-12-05
**Article**: [The Categorical Perception Void](/voids/categorical-perception-void/)
**Previous review**: Never (deep). Prior passes: pessimistic review 2026-09-28; refine-draft passes 2026-09-29 and 2026-10-06 (three passes from the convergent 2026-10-06 outer reviews).

**Length**: analyze_length 3,037 → 3,031 (net −6; voids hard 3,000, gate `>=`). Split before: prose 2,210 / embed 40 / Further Reading 48 / References 739. After: prose 2,176 / embed 40 / Further Reading 46 / References 769. Prose is 2,176, well under the hard gate. The page sits over the gate because of its reference apparatus, which grew by 30 here: two orphaned inline cites gained entries, two Map self-citations were dropped, and one duplicate preprint label was removed.

## Pessimistic Analysis Summary

### Critical Issues Found

1. **Wrong paper credited for the strong claim (attribution, wrong year).** L45 said the textbook claim that a listener "can hear no differences among speech sounds beyond those the phoneme labels reveal" is "traceable to Liberman and colleagues in 1957". McMurray 2022 (PsyArXiv submitted version, osf.io/dq7ej) says the opposite about 1957: "even the original demonstration of CP (Liberman et al., 1957) did not observe this (and in fact it found robust discrimination within the /g/ category)… Indeed, Liberman et al. (1961) writes in the abstract to the second CP paper: 'The perception of these stimuli is essentially categorical in that S can hear no differences among the stimuli beyond those that are revealed by the phoneme labels he applies to them.'" The inline cite also had no References entry, because PASS 1 deferred it. **Fixed**: 1957 → 1961. Added Liberman, Harris, Kinney & Lane (1961), *J. Exp. Psych.* 61(5): 379–388, doi 10.1037/h0049038 (checked at Crossref).
2. **Orphan inline cite with a stretched finding (Bidelman 2024).** L75 said "a response the same group in 2024 found up to half muscle artefact". There was no References entry; PASS 3 named it "in prose only". The Crossref abstract (doi 10.3389/fnins.2024.1422903) says "upwards of ~50% of the FFR can originate from an unexpected myogenic source". That is a floor, and "up to half" read it as a ceiling. The study measured FFR contamination in general, in musicians; it did not re-test Carter & Bidelman's category effect. **Fixed**: "a response type that Bidelman and colleagues (2024) found can be half or more muscle artefact". Reference added.
3. **Overstated training result (Lively 1994).** L85 said "Three weeks of identification training installs the distinction and largely holds it for three months". The abstract says only that performance "improved", with accuracy down "only 2%" at 3 months and "still 4.5% above pretest levels" at 6 months; the authors speak of "a long-term modification". Nothing supports "installs the distinction". **Fixed**: "improves identification of the contrast, a gain largely held three months later".
4. **Hedge dropped and source and Map conflated (Dubova & Goldstone 2021).** L79 said they "find standard designs unable to separate them", where "them" is the article's own eight-mechanism list. The abstract says: "We suggest that common experimental designs are insufficient to differentiate between hypothesized perceptual learning mechanisms". Their mechanisms are not the article's list. **Fixed**: "suggest standard designs cannot separate such mechanisms and find several operating together". The "several operating together" part matches their four findings.
5. **Fugate's dispute put on the wrong axis.** L79 said "Fugate (2013) reports the perceptual-or-decisional dispute unresolved for faces". The abstract: "It is widely debated whether the effect can be accounted for solely by perceptual differences (structural differences among emotional faces) or whether additional perceiver-based conceptual knowledge is required." That is a structural-versus-conceptual question, not perceptual-versus-decisional. **Fixed**: "structural-or-conceptual dispute". The research note carries the same error (note L205).
6. **Condition dropped (Burns & Ward 1978).** L59 said "Burns and Ward's musicians lost most of their categorical signature under an adaptive procedure". The abstract says the evidence, "although present initially, largely disappeared after subjects had reached asymptotic performance", and that equal-step functions taken after asymptote "were not substantially different from those initially obtained". **Fixed**: "largely lost their categorical signature under an adaptive procedure once practised to asymptote". L87 already says sensitivity "stays recoverable under other procedures", which fits.

### Medium Issues Found

- **McMurray 2022 scope narrowed.** The page said McMurray holds that "this strongest form" is an artefact. His abstract says CP "is widely known to be an artifact of task demands" and that the work "has rejected the strongest forms of CP and provided little strong evidence for any form of it". **Fixed**: "categorical perception itself is widely regarded as an artefact of task demands, its strongest forms rejected". "Appears linear" was verified verbatim in the PsyArXiv text ("The underlying representation of the continuous space – revealed by both continuous ratings and by neurophysiological measures – appears linear"). The published PMC text is reCAPTCHA-gated, so only the submitted version was grepped.
- **"Later work with Witzel" covered Martinovic 2026.** Witzel is not an author of the 2026 PNAS paper, and He 2014 predates Martinovic 2020, so "later" was also wrong. **Fixed**: "ERP work reads such effects as post-perceptual".
- **Feldman et al. 2009 list mixed source and Map.** "priors carrying no record of their acquisition" was presented as part of the model. It is the page's own inference, and "That predicts categorical report" overstated what the paper predicts. **Fixed**: the model's three components now end the sentence; a new sentence reads "With priors carrying no record of their acquisition, that fits categorical report…".
- **Brainstem claim stated flat.** "coexist from the brainstem up" rested on the active-only FFR result, which the same paragraph now says is open to myogenic contamination. **Fixed**: "perhaps from the brainstem up".
- **Sibling misdescribed: resolution-void.** The body (L77) and Further Reading ("bit-rate compression, where the gradient is lost") cast the resolution void as the void where the gradient is lost. The live page says the ratio "bounds a channel rather than measuring what experience discards" and is "easily misread as the share of the sensory stream that consciousness throws away"; its discrimination floor is "a region rather than a line". **Fixed**: the L77 comparison clause is deleted and the Further Reading gloss now reads "the bit-rate bottleneck and the discrimination floor".
- **Sibling misdescribed: phenomenal-sorites-problem.** "the phenomenal sorites sits beside it" suggested the Raffman phenomenal-continua literature is covered there. The live page is about ontic vagueness of whether a system is conscious. It has 0 hits for Raffman, "phenomenal continua" or "indiscrimin", and `git log -S Raffman` finds none ever, so the 2026-09-28 pessimistic review's premise that it "engages Raffman" was false. **Fixed**: "poses a sharp-edge question for consciousness itself".
- **Sibling gloss: expertise void.** "where categories come to dominate the expert's tasks" → "expertise closing access to novice perception", the live page's own framing (description L3).
- **Burnston paraphrase.** "the perceiver's own intentions during learning" → "beliefs". Burnston's argument is about the beliefs that enable learning.
- **Self-citations over the style-guide cap.** The page had three; `writing-style.md` allows 1–2 and only for pages the article builds on. The Resolution Void and Expertise Void entries also carried stale pseudonyms, because the siblings' `ai_system` has grown. Dropped both; kept The Vagueness Void (pseudonym Oquatre-sept correct for `claude-opus-4-7`).
- **Pronoun after a cut.** "This is the source-attribution void's general finding" followed the boundary-drift sentence, so "This" could have meant drift. Changed to "The provenance limit is…".

### Low Issues (noted, not changed)

- Etcoff & Magee used computer-generated line drawings, so "morphed" is a loose anachronism. The meaning (constant physical steps) is right.
- "Schouten, Gerrits and van Hessen (2003) attribute the variation to task factors." Their abstract (utwente repository) names "the degree of bias … in the discrimination task" as "one very important factor" among others "unknown or random". The gloss is acceptable. `voids/resolution-void` L78 repeats it with an added "rather than to the stimuli".
- Block and Cohen & Dennett are named without years. Their reference lines live on `concepts/phenomenal-overflow`, a deliberate PASS 3 decision, so they are not orphans by `Author YYYY`.
- The Martinovic 2020 corrigendum (Cognition 275, 106566; PMID 42270523) exists at Crossref and PubMed. Its content was not readable (Elsevier API needs a key; ScienceDirect returns 403). The article draws no claim from it.

### Per-cite ledger (§2.4)

Metadata from Crossref for all 30 entries. Claims checked against the primary abstract or full text named.

- Bidelman et al. 2024 (Myogenic artifacts…) — real-correct metadata; claim corrected (Critical 2). Crossref abstract.
- Bonnasse-Gahot & Nadal 2022 — real-correct. Crossref abstract: "category learning automatically induces categorical perception"; "expansion of space near category boundaries and contraction far from category boundaries".
- Burns & Ward 1978 — real-correct metadata; condition restored (Critical 6). Crossref abstract.
- Burnston 2021 — real-correct. OpenAlex abstract: "this 'diachronic' penetration thesis is false"; "the learning process itself must operate outside of cognitive influence". Stance: anti-penetration philosopher of perception, not presented as endorsing dualism.
- Cacioli 2026 (arXiv:2603.28258, v1 2026-03-30, v2 2026-04-24, single author) — real-correct. arXiv abstract: "absent at non-boundary control positions"; "where geometry warps at the boundary but models cannot report the category distinction". Unreviewed preprint; flagged as such in the body.
- Carter & Bidelman 2023 — real-correct. PubMed abstract: "during active (but not passive) listening are enhanced for prototypical vs. category-ambiguous tokens and are biased in the direction of listeners' phonetic label even for acoustically-identical speech stimuli"; "suggest top-down processing actively shapes".
- Dubova & Goldstone 2021 — real-correct metadata; hedge restored (Critical 4). Crossref abstract.
- Etcoff & Magee 1992 — real-correct. PubMed abstract: "Faces within a category were discriminated more poorly than faces in different categories that differed by an equal physical amount."
- Feldman, Griffiths & Morgan 2009 — real-correct; source/Map split repaired (Medium). PubMed abstract: "listeners' perception is biased toward phonetic category means"; "the predicted link between perceptual warping and noise".
- Fugate 2013 — real-correct metadata; dispute axis corrected (Critical 5). Crossref abstract.
- Gerrits & Schouten 2004 — real-correct. PubMed abstract: "no indication of categorical perception at all" (4I2AFC); "a 2IFC experiment … elicited the traditional categorical results".
- Gilbert, Regier, Kay & Ivry 2006 — real-correct. Crossref abstract (RVF-only effect).
- Goldstone & Hendrickson 2010 — real-correct. Crossref abstract: discrimination "better when those things belong to different categories … controlling for the physical difference".
- He, Witzel, Forder, Clifford & Franklin 2014 — real-correct. PubMed abstract: "Category effects were found from 200 ms after color presentation, only in ERP components that reflect post-perceptual processes".
- Kuhl & Miller 1975 — real-correct. Crossref abstract: "The form of the labeling functions and the 'phonetic boundaries' for chinchillas and English-speaking adults were similar."
- Liberman, Harris, Kinney & Lane 1961 — added. Crossref metadata verified; the quoted abstract sentence is verified through McMurray's verbatim quotation of it. The 1961 abstract itself was not retrievable (no Crossref, OpenAlex or PubMed abstract).
- Lively et al. 1994 — real-correct metadata; overclaim corrected (Critical 3). Crossref and PubMed abstract.
- Martinovic et al. 2026 (PNAS) — real-correct. Crossref abstract: "vMMN is driven by contrast adaptation … not reliably observed for categorically different hues equated in contrast"; Russian speakers.
- Martinovic, Paramei & MacInnes 2020 — real-correct. PubMed abstract: "a boundary response speed advantage for goluboj/zelënyj but not for sinij/goluboj"; "in a lighter context, the boundary shifted towards lighter shades". Corrigendum metadata verified; its content was not read.
- McMurray, Tanenhaus & Aslin 2002 — real-correct. PubMed abstract: "gradient increases in fixations to cross-boundary lexical competitors as VOT approached the category boundary".
- McMurray 2022 — real-correct metadata; scope widened (Medium). Crossref abstract plus PsyArXiv full text.
- Pérez-Gay Juárez et al. 2019 — real-correct. PubMed abstract: "about half the subjects succeeded in learning"; "N1 amplitude decreased with between-category separation for the Learners". PMC full text: "this single 45-minute training session".
- Schouten, Gerrits & van Hessen 2003 — real-correct (Low gloss). Abstract from the utwente repository.
- Siegel & Siegel 1977 — real-correct. **First publisher-side verification** of figures the 2026-09-28 pessimistic review listed as unverifiable. Springer PDF (rd.springer.com): "Although all six subjects had identified In-tune intervals with >95% accuracy, all were very poor at differentiating within a musical category- they could not reliably tell 'sharp' from 'flat.' After the experiment, they judged 63% of the stimuli to be 'in tune,' but in fact only 23% were musically accurate." Issue number 21(5) added.
- Toscano et al. 2010 — real-correct. Crossref abstract: "VOT effects were present through a late stage of perceptual processing (N1 component, ~100 ms poststimulus) and were independent of categorization"; "effects of within-category differences in VOT were present at a postperceptual categorization stage (P3 component, ~450 ms poststimulus)".
- Werker & Hensch 2015 — real-correct. Crossref abstract (critical-period model).
- Werker & Tees 1984 — real-correct. Full text of the 2002 IBD reprint (author-hosted; "originally published in Infant Behavior and Development 7, 49–63 (1984)"): "most of the English infants tested could discriminate both non-English contrasts at 6–8 months of age … by 10–12 months the infants were performing as poorly as the young children and adults"; the same-aged Hindi- and Thompson-raised infants discriminated at 11–12 months.
- Winawer et al. 2007 — real-correct. Crossref abstract: "this category advantage was eliminated by a verbal, but not a spatial, dual task".
- Witzel & Gegenfurtner 2011 — real-correct. PubMed abstract: "ten different versions … with overall 230 naive observers"; "these effects were not lateralized".
- Southgate & Oquatre-sept 2026 (The Vagueness Void) — real-correct self-citation.

Result-direction leg: every empirical cite reports its result in the direction the page states. No null result is read as positive.
Cited-author-stance leg: Feldman et al. present a Bayesian (physicalist-compatible) account, engaged as a rival. McMurray and Toscano are speech scientists with no dualist stance and are not recruited for the Map. Burnston is an anti-penetration philosopher. Cohen & Dennett are named as the access-only side. No author is presented as endorsing dualism.
Superlative sweep: none of the page's claims are superlatives that need a currency check. The "five domains" count is the page's own enumeration.

### Counterarguments Considered

- Dennett/heterophenomenology ("delivered to whom?"). The 2026-10-06 passes already reframed the page from "experience" to "report", with the phenomenal question marked untested. Not re-flagged.
- Over-individuation (the origin face is just source attribution). This is routed to the NEEDS-HUMAN status decision (todo, 2026-10-06), and the page itself calls the origin face the source-attribution void's worked example. Not re-flagged.
- Reasoning modes (editor-internal): the Feldman engagement is Mode Three with the rival at full strength, since the page concedes "the account physicalism might seem to owe exists". The Cohen & Dennett / Block line is Mode Three. No label leakage found.

## Optimistic Analysis Summary

### Strengths Preserved
- The deflation is built into the lede rather than appended, and the "between face splits" two-question structure.
- The falsifier sentence ("the claim fails if spontaneous report proves graded…").
- The Occam paragraph's calibration ("fits the tenet rather than testing it") and the Dualism paragraph's "discriminates neither". Neither concedes epiphenomenalism, and Tenet 5 is applied symmetrically.
- Cacioli is carried as a hypothesis-generator.

### Enhancements Made
- Two orphan cites repaired with verified references. Five source-fidelity repairs and four sibling-gloss repairs; the clause-level changes are listed above.

### Cross-links Added
- `[[apex/taxonomy-of-voids|catalogue]]` is now piped into the operation-void sentence (L77), replacing the separate placement clause at L103. No net link change.

## Remaining Items

- Research note `research/voids-categorical-perception-void-2026-09-15` carries the Fugate axis error ("decisional-versus-perceptual … (Fugate 2013 for faces)", Gaps section). Its Citations list has only Liberman 1957, although the quoted standard comes from Liberman et al. 1961 (its own L47 says McMurray quotes 1961). Its Phenomenology section says, without a source, that "Reports from such training describe an interval in which the two sounds are known to differ and yet are not heard to differ". The 2026-09-28 pessimistic review flagged this; it was not re-verified here, and the article no longer carries it. Its Indirect Methods section says "a boundary that moves with the sample is not a joint in the world", an overclaim the article already corrected. The note's Burns & Ward key point carries the asymptote condition correctly.
- Sibling pages (not edited): `voids/three-kinds-of-void` L97 ("categorical perception the bin and never the gradient it kept"; "the default readout") contradicts this page's between face. `voids/source-attribution-void` L113 ("A listener hears the /b/–/p/ joint as a hard edge") restores the phenomenal claim this page rescoped to report. [voids/voids.md](/voids/) L121 ("physicalist and dualist alike owe an account of why the readout is the category") is stale against the Feldman paragraph. [voids/voids.md](/voids/) L313 ("arrive already carved"; "access by default") is stale against the PASS 2/3 rescoping. `voids/resolution-void` L78 glosses Schouten 2003 as "traced to task factors rather than to the stimuli", stronger than the source's "one very important factor … seems to be the degree of bias".
- Length remains 31 over the voids hard gate, entirely from apparatus.

## Stability Notes

- Report-vs-experience scoping (PASS 3) is settled. Do not reintroduce "hears" or "experience arrives carved".
- The standalone-void question is a NEEDS-HUMAN decision. Do not re-flag over-individuation as critical.
- Liberman: the strong claim is 1961. McMurray states that 1957 "did not observe this". Do not revert to 1957.
- Siegel & Siegel 1977 figures are now publisher-verified. Do not re-flag them as unverifiable.
- The phenomenal-sorites link is kept with an accurate gloss. The Map has no page on Raffman's phenomenal continua; adding one is out of scope.