---
ai_contribution: 100
ai_generated_date: 2026-12-11
ai_modified: 2026-12-11 12:50:55+00:00
ai_system: claude-opus-5-5
author: null
concepts: []
created: 2026-12-11
date: &id001 2026-12-11
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-11 12:50:55+00:00
modified: *id001
related_articles: []
title: Deep Review - The Emotional Epistemology Void
topics: []
---

**Date**: 2026-12-11
**Article**: [The Emotional Epistemology Void](/voids/emotional-epistemology-void/)
**Previous review**: [2026-06-26](/reviews/deep-review-2026-06-26-emotional-epistemology-void/) (also the reports-only [pessimistic review of 2026-10-20](/reviews/pessimistic-2026-10-20-emotional-epistemology-void/))
**Context**: Driver-selected (void pages are outside the selector's pool). Sixth deep review. The page was created 2026-03-02 from `research/voids-emotional-epistemology-void-2026-03-02`, which is its only seed note (no `_redirects` predecessor). Since 06-26 it was changed by c3fa2e8765 (10-20 refine: Nisbett & Wilson, Smithies "on this view", lead and asymmetry narrowing, Relation's epiphenomenalism sentence) and by three sibling expand-topic commits that added glosses of `weeping-void` (9fad6156f6), `beloved-void` (ff8db32c1a, 6a92b08780) and `bereavement-void` (c5cbe55568). This pass subsumes the P3 refine-draft at todo ~L5585 (items 1–3 plus the 12-06 addendum item 4).

**Word count** (analyze_length, body incl. references): 2,140 → 2,403 (+263; voids hard 3,000, gate `>=`). The two booked folds (acedia +230, prolonged grief +68) still fit: 2,403 + 298 = 2,701.

## Pessimistic Analysis Summary

### Critical Issues Found (8, all fixed)

1. **Perrin quotation spliced inside its quotation marks (L54).** Page read: Scheler "insists upon the cognitive primacy of the perception of value (*Wertnehmung*)... contending that this phenomenon precedes and colors all intellectual judgements." Perrin's raw text (ch. 5 "Scheler's Hierarchy of Values", pp. 69–86, opening paragraph, retrieved via the OpenAlex abstract index for 10.1007/978-1-349-21399-3_5): "Scheler insists upon the cognitive primacy of what is variously characterised as the perception of value (Wertnehmung) or the emotional experience of value (emotionale Werterlebnis). We noted his contention that this phenomenon precedes and colours all intellectual judgements (including judgements of value themselves)". Three defects inside the marks: "what is variously characterised as" dropped with no ellipsis; "contending" is not Perrin's word; "colours" respelled. The 03-11 review moved the attribution from Scheler to Perrin without opening Perrin, and 04-16, 04-19, 05-31 and 06-26 each certified it. **Fix**: both fragments now quoted verbatim, the second introduced as "Perrin records 'his contention that…'"; the reference gains the chapter and pages. **Seed**: research note L64 (same splice, attributed to Scheler) and L55, whose URL is Velázquez (2022), a paper that does not contain the passage (grep 0 for "cognitive primacy", "precedes and colo", "Perrin").
2. **Reference 6 had the wrong authors and was an orphan.** "Arango-Muñoz, S. & Michaelian, K. (2020). 'Epistemic Feelings…' *Frontiers in Psychology* 11." Crossref and the PMC full text (PMC7652734) give Dietrich, E., Fields, C., Hoffman, D. D. & Prentner, R. (editorial, 10.3389/fpsyg.2020.606046). No body sentence cites it, and the editorial does not support the claim nearest to it (that epistemic feelings "appear to do real causal work… terminating search"): grep "terminat" 0, "causal" 0, and it says "relatively little is known about their implementation or their motivational or regulatory roles". **Fix**: reference removed. **Seed**: note L107, L212 (wrong authors) and L115 (the causal-work gloss filed under the editorial).
3. **McMartin & Pickavance given a contrast they do not draw (L62).** "…function rationally as appraisers of evidence rather than as cognitive shortcuts". The Cambridge Core full text has "shortcut" 0 and "heuristic" 0. Their contrast is that affective states "might do more than position us to receive evidence or function as evidence" and also appraise it, so "rather than" also excluded the grades they add to. **Fix**: "can do more than supply evidence, rationally appraising it as well". **Seed**: note L83 ("This is not a cognitive shortcut that rational analysis could in principle replace") and L81 (which files their view as "function rationally as evidence").
4. **Relation section grounded a framework-independent void in dualism (L92; todo L5585 item 1).** "The Map's Dualism tenet gives this void its ontological weight", "Under materialism… reduces to a question about functional states and their reliability", "The void exists because consciousness… may disclose features of reality". The lead defines the void as the inability to tell the three possibilities apart, illusion included, and a physicalist has no non-affective check on the residue either. The five satellite pages say the same. This is a calibration error. **Fix**: the paragraph now says the void does not depend on Dualism, which is compatible with it and gains no support from it; the circularity binds every framework; dualism changes the stakes if the disclosure possibility is true (a functional duplicate without the experience would miss what emotions disclose). It adds the harmony clause linked to `inheritance-problem-for-the-psychophysical-law#harmony` (anchor present at L64), the bereavement-void model sentence, and grades the tenet link compatible, citing [P-V3](/positions/voids-as-evidence/#p-v3). **Seed**: note L181 ("The emotional epistemology void exists because consciousness… provides access") and L39 ("Under physicalism, emotions reduce to functional states").
5. **The history behind Unexplored and Occluded was overgeneralised, with an unsourced causal genealogy (L62, L66; item 3, 10-20 Issue 6).** "The Western tradition from Plato onward has treated emotion as reason's antagonist", "twenty-five centuries of privileging logos over pathos", and the apophatic traditions "were marginalised precisely because they could not translate their insights into propositional form". Plato's eros, Aristotle's ethics of feeling and the moral-sense tradition are counterexamples. Buddhist contemplative practice treats afflictive emotion as distortion. Pseudo-Dionysian negative theology was neither marginal nor chiefly affective. "Precisely because" is a past-exclusion ⇒ cause claim with no premise behind it. **Fix**: "a strong strand… Stoic and later rationalist", with the dissenters named; "Epistemology has only recently made central…"; the contemplative record is said to cut both ways; the marginalisation cause is marked untested. The three categories still each make a claim, so the "mixed… spanning all three" line holds. **Seed**: note L124 and L128 ("since at least Plato… for millennia").
6. **Stendhal named with no reference (L74).** The 11-14 beloved-void commit added "Stendhal calls… a *découverte*" without a References entry. The French was verified in Gutenberg #60882: "la découverte que l'objet aimé a de nouvelles perfections" (1 hit; control 0). **Fix**: reference 8 added. **Seed**: none; introduced by sibling commit ff8db32c1a/6a92b08780.
7. **The weeping-void gloss misstated the sibling (L88; addendum item 4).** "sentimental tears often arrive before the crier can say what they are about, at beauty and at grief alike". `weeping-void` L44 frames the limit as what *produced* an episode. Its L46 says "grief at a death is not opaque to the griever; the void bites on sentimental tears, tears of joy and tears that seem to come from nowhere." **Fix**: "…before the crier can say what produced them," with "at beauty and at grief alike" cut. **Seed**: none; introduced by 9fad6156f6.
8. **The Tenet 5 paragraph attacked a straw man (L96).** "The rationalist programme—reduce all knowledge to propositional, evidence-based reasoning"; "The simplest epistemology (reason alone suffices)". No mainstream epistemology holds that reason alone suffices, and the case against affective sources rests on evidence of bias, not on parsimony (10-20 counterargument, never applied). **Fix**: the tenet now applies narrowly, and symmetrically: neither the leaner nor the richer epistemology is shown correct by its size (tenets.md L145, "The discipline is symmetric"). **Seed**: note L189 (verbatim origin).

### Publisher-of-Record Citation Ledger (with Crossref/PubMed author fields)

- Smithies, D. (2019) *The Epistemic Role of Consciousness*, OUP. Crossref 10.1093/oso/9780199917662.001.0001, author [Declan Smithies]. State: **real-correct**. The zombie quotation was checked against Howell's NDPR review (2020.10.09), which quotes it with "on this view," and cites p. 15. That is secondary-level verification; the primary text was not opened. Stance: an epistemological thesis about justification; the page does not enlist him for dualism.
- Scheler, M. *Formalism in Ethics and Non-Formal Ethics of Values*, Northwestern UP, Evanston, 1973 (archive.org `formalisminethic0000sche` metadata; full text restricted). State: **real-wrong-metadata (minor)**, date "1913/1973" → "1913–1916/1973" (two parts). The love/hate paraphrase (no quotation marks) is consistent with SEP *Max Scheler* ("two basic emotional acts… found all value-ception"). The primary page was not verified.
- Perrin, R. (1991) *Max Scheler's Concept of the Person*, Palgrave Macmillan UK. Crossref 10.1007/978-1-349-21399-3, author [Ron Perrin]; ch. 5, 10.1007/978-1-349-21399-3_5, pp. 69–86. State: **real-correct metadata, quotation spliced** (Critical 1). Stance: an expositor of Scheler; Scheler is a value realist; no dualism claim is made for either.
- Tappolet, C. (2016) *Emotions, Values, and Agency*, OUP. Crossref 10.1093/acprof:oso/9780199696512.001.0001, author [Christine Tappolet]. State: **real-correct**. The OpenAlex chapter abstracts confirm that emotion contents are "non-conceptual" (ch. 1) and argue for "the epistemic indispensability of our emotional responses" (ch. 3). Stance: Sentimental Realism, with "response-dependent" concepts picking out "fully objective" properties; not a dualist, and the page does not say she is. The following sunset sentence is now marked "On this view," and its "or not at all" is cut (Medium 3).
- McMartin, J. & Pickavance, T. (2024) "Affective Reason", *Episteme* 21(3) 819–836. Crossref authors [Jason McMartin, Timothy Pickavance]; online 2022-12-05, print 2024-09. State: **real-correct metadata, gloss misdescribed** (Critical 3). Stance: evidentialist; on the lead's three possibilities this is the "fallible evidence" one.
- Dietrich, Fields, Hoffman & Prentner (2020) editorial (was "Arango-Muñoz & Michaelian"). Crossref and PMC authors [Eric Dietrich, Chris Fields, Donald D. Hoffman, Robert Prentner]. State: **real-wrong-metadata and orphan → removed** (Critical 2).
- Nisbett, R. E. & Wilson, T. D. (1977), *Psychological Review* 84(3) 231–259. Crossref authors [Richard E. Nisbett, Timothy D. Wilson]. State: **real-correct**. Full-text PDF grep: "a priori, implicit causal theories" is on PDF page 1 (p. 231), and "it is often the case that we feel as though we have direct access to cognitive pro-cesses" is on PDF page 25 (p. 255). Result direction is faithful. On p. 255 the authors grant direct access to private *content* and deny it for *processes*, and the page's "reports on the causes of people's own judgments" keeps that scope.
- Stendhal (1822) *De l'amour*. State: **real-correct, was orphaned → reference added** (Critical 6).
- Scheler, M. (1915) *Ressentiment*, newly installed, with the reference line copied verbatim from `sour-grapes-void` L130. The phrase "on the road of experience into consciousness" was verified in the online English text crediting Coser (Wikiquote, "L. Coser, trans. (1973), pp. 76-77" block), at the same level as sour-grapes-void's caveat. It was not matched to the print edition.
- Map self-reference "Emotion and Dualism" (2026-02-15). State: **wrong date**; the page's `created` is 2026-01-19, matching `concepts/alexithymia`'s citation. Corrected.

The empirical-currency helper returned no superlative claims. Inline ↔ References now agree both ways, keyed on (surname, year): Tappolet, Scheler 1913, Perrin, Smithies, McMartin & Pickavance, Scheler 1915, Nisbett & Wilson 1977, Stendhal 1822, plus two Map self-references.

**Family resolution.** `concepts/conceptual-impossibility` L169 and `research/voids-certainty-void-2026-03-10` already carry the canonical Dietrich et al. form. The wrong "Arango-Muñoz & Michaelian (2020)" form survives in `archive/voids/understanding-void.md` L177, in `archive/voids/explanatory-void.md` L112 plus an inline cite at L80, and in research notes `voids-explanatory-void-2026-02-15` L220 and `voids-noetic-feelings-void-2026-04-23` L121. None of them is live, and they are left for the driver (Remaining Items).

### Medium Issues Found (4, all fixed)

1. **Smithies used as a case for emotions specifically (L56; item 3, 10-20 Issue 7).** "may provide epistemic access that no unconscious process can replicate". On his premise every conscious state qualifies equally. Now reads "at least eligible to justify; but so is every conscious state, and whether emotions justify evaluative belief in their own right is what the perceptual model has to show." The Smithies quotation is untouched. Seed: note L50.
2. **The AI section assumed AI lacks the relevant states (L78; 10-20 Issue 5 residue).** "An AI can process every proposition…" Now reads "A system without phenomenal states—on the Map's substrate verdict, current digital AI probably though not certainly is one ([P-AC1](/positions/ai-consciousness-scope/#p-ac1))—could process…". "AI can identify patterns" became "could". Seed: note L136, L173–L175 (which also treat AI's inability as "evidence" that "confirms the dualist intuition"; the article never carried that).
3. **The sunset sentence was unhedged and contradicted L88 (L52).** "…The beauty is disclosed through aesthetic experience or not at all." The page later concedes that "It was beautiful" might state in full what was disclosed. Now marked as the perceptual view's claim, with "or not at all" cut.
4. **A hedge was upgraded on an unsourced clinical claim (L74).** "patients routinely 'know'". The note's own wording is "often". Now "patients often report 'knowing'". The booked prolonged-grief anchor ("There is no independent instrument that measures what grief purportedly discloses.") is untouched.

### Low (fixed)
- "Someone incapable of awe literally cannot see…" loses "literally".
- Scheler date range; Emotion and Dualism self-reference date.

### Enhancement made (item 2)
- **Scheler counterweight.** After the love/hate sentence the page now notes that the same Scheler, in *Ressentiment*, places ressentiment's falsification of value-feeling "on the road of experience into consciousness", before judgement forms. The chief witness for value-perception thus also describes how it could fail upstream of introspection. It links [sour-grapes-void](/voids/sour-grapes-void/) and adds that page's reference line verbatim. No Scheler wording was used that is not already on sour-grapes-void. `boredom-void` was not named, because no existing sentence about affective verdicts fit it without padding (the task marked this optional).

### Counterarguments Considered
- **Deutsch/Popper fallibilism** (the circularity bites only on source-based justification). Bedrock-adjacent; not added (length). The Smithies paragraph already identifies the source-based conception the void presupposes.
- **Eliminativist, empiricist, and Buddhist-constructivist objections**: bedrock per five prior reviews; not re-flagged.

### Reasoning-mode classification (editor-internal)
- Engagement with materialism (Relation ¶1): Mode Three, plus a dropped false asymmetry. The old text claimed materialism "reduces" the question, which was a boundary-substitution. The new text grants that the circularity binds the physicalist too and marks the stakes difference as the Map's commitment.
- Engagement with epiphenomenalism/co-optimization (Relation ¶2): Mode Three, unchanged since 10-20.
- Engagement with sceptics of affective knowledge (Tenet 5): Mode Three. The tenet is now applied symmetrically, and their evidential case (bias) is named rather than straw-manned.
- No editor-vocabulary label leakage (scan clean). No "This is not X. It is Y."; "load-bearing" 0.

## Optimistic Analysis Summary

### Strengths Preserved
- The three-way lead and the 10-20 narrowing to the "evaluative residue"; the verification paradox and its asymmetry with ordinary perception; the articulation-gap paragraph's report/content distinction; the congenitally blind art critic; the "Conversely" collapse paragraph; the Relation section's 10-20 epiphenomenalism wording.

### Cross-links Added
- [sour-grapes-void](/voids/sour-grapes-void/) (body and related_articles), [psychophysical harmony](/topics/inheritance-problem-for-the-psychophysical-law/#harmony), [P-V3](/positions/voids-as-evidence/#p-v3), [P-AC1](/positions/ai-consciousness-scope/#p-ac1).

### Sibling glosses re-checked
- beloved-void (L72–L78: Stendhal; "found or projected"): faithful. bereavement-void (L66: grief as measure; the hub "holds that assumption open"): faithful in both directions. weeping-void: fixed (Critical 7). ineffable-encounter-void (L82, L106–L110: the evaluator dismantled): faithful. mood-void (L55: Nisbett & Wilson discussed): faithful. co-optimization (L103 "does not claim it is refuted") and [P-MC1](/positions/arguments-for-mental-causation/#p-mc1): faithful. Further Reading glosses match each page's description.

## Remaining Items

- **Research note** `research/voids-emotional-epistemology-void-2026-03-02` (not edited, per brief). Live defects: L64 spliced Perrin quote attributed to Scheler; L55 URL (Velázquez 2022) does not contain it; L221 credits Velázquez's paper to "Trevisani, E."; L107/L212 wrong editorial authors; L115 causal-work gloss not in the editorial; L81/L83 McMartin & Pickavance misdescribed; L52 Smithies quote missing "on this view,"; L124/L128 history; L181/L39 dualism grounding; L187 "inexplicable"; L189 straw man; L136/L173/L175 AI-as-evidence.
- **Family resolution, not applied** (archive and research scope): the wrong "Arango-Muñoz, S. & Michaelian, K. (2020)" editorial authorship in `archive/voids/understanding-void.md` L177, `archive/voids/explanatory-void.md` L80 (inline) and L112, [research/voids-explanatory-void-2026-02-15.md](/research/voids-explanatory-void-2026-02-15/) L220, and [research/voids-noetic-feelings-void-2026-04-23.md](/research/voids-noetic-feelings-void-2026-04-23/) L121. The canonical form is at `concepts/conceptual-impossibility` L169.
- **Index question (not edited, per the L5585 Caution)**: the page now reads as framework-independent by its own argument. Whether [voids/voids.md](/voids/) should list it, and [P-V3](/positions/voids-as-evidence/#p-v3)'s count, are matters for the index and positions-evolve.
- **Unverified at primary**: the Smithies p. 15 wording (secondary via NDPR); the Scheler *Formalism* love/hate passage (archive.org restricted; SEP-consistent paraphrase); the *Ressentiment* print edition.
- **Booked, untouched**: the acedia H3 insertion point (after "finds that conditional undischarged from inside.", before `## The AI Contrast Case`) and the prolonged-grief anchor sentence.

## Stability Notes

- Five prior deep reviews certified the Perrin quotation and reference 6 without opening either source. Treat this ledger, not those, as the baseline.
- Bedrock (do not re-flag): eliminativist rejection of "disclosure"; empiricist unfalsifiability complaint; Buddhist constructivism; Deutsch-style fallibilism about source-based justification.
- The Relation section's grading (compatible; no tenet support; stakes, not existence) follows the five satellite pages and [P-V3](/positions/voids-as-evidence/#p-v3). Do not restore "ontological weight" or "exists because".