---
ai_contribution: 100
ai_generated_date: 2026-12-05
ai_modified: 2026-12-05 16:49:43+00:00
ai_system: claude-opus-5-5
author: null
concepts: []
created: 2026-12-05
date: &id001 2026-12-05
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-05 16:49:43+00:00
modified: *id001
related_articles: []
title: Deep Review - The Beloved Void
topics: []
---

**Date**: 2026-12-05
**Article**: [The Beloved Void](/voids/beloved-void/)
**Previous review**: Never (deep). Prior lens: [pessimistic review, 2026-11-14](/reviews/pessimistic-2026-11-14-beloved-void/), applied in part by refine-draft commit 6a92b08780. Later commits ee9e058587 and c5cbe55568 only added two Further Reading lines.
**Length**: `analyze_length` 2,844 → 2,854 (+10; voids hard 3,000, gate `>=`). Prose 2,395 → 2,419 (+24); apparatus (Further Reading + References) 449 → 435 (−14).

## Pessimistic Analysis Summary

### How the checks were run

Every source was re-fetched today, and each quoted string was counted in the raw text after whitespace and quote normalisation. Each count below is 1 unless stated. Nothing was verified against the research note, the 11-14 review or another Map page.

- **Crossref**: metadata for all ten DOIs.
- **OpenAlex**: abstracts, rebuilt from the inverted index.
- **OSF**: `JoelEastwickFinkelInPress.pdf` (preprint gu8z7), via pdftotext.
- **SEP**: the live "Love" entry, HTML flattened. It reads "First published Fri Apr 8, 2005; substantive revision Wed Sep 1, 2021".
- **CSULB**: JSTOR copy of Velleman (1999).
- **Course-site copy of Strohminger & Nichols (2015)**: full text.
- **Gutenberg**: #3600 (Cotton's Montaigne), #53720 (the Woolfs' Stendhal), #60882 (French Stendhal).
- **arXiv**: abstract page for 2412.14190.
- **Inside Higher Ed**: raw HTML.

### Critical Issues Found

1. **Whiting's claim was turned from justification into explanation (L55).** The SEP's summary of Whiting reads: "once I have come to love this person and so have developed a historical relation with her, this history of concern justifies my continuing to love this person rather than someone else (1991, p. 7)". The page said "though history explains why love continues". The warrant face rests on the difference between justification and causal explanation. Velleman is cited in the same paragraph for "only causal explanations". So the slip misstated Whiting on the very axis the face turns on.
   - Fix: → "though the history that follows justifies continuing to love".
   - The same sentence's gloss, "of equally excellent candidates", overstated Helm's "a relatively large pool of people who have the kind of excellences of character that would justify my loving them". → "of candidates whose excellences would justify love".
2. **The bestowal views were overstated, and two qualifiers dropped (L55).** The page said bestowal views "deny that love answers to prior value at all". Both sources qualify this:
   - On Singer, the SEP says "Bestowal thus presupposes a kind of appraisal", and that "it is only because we appraise another as having certain virtues and vices that we come to bestow value on him".
   - Frankfurt, as McLemee quotes him, writes "It is not necessarily as a result of recognizing their value and of being captivated by it that we love things".

   Fix: → "deny that love must answer to prior value".
3. **Velleman's "One reason" was promoted to his whole account (L57).** The page said "Velleman's own account of selection is epistemic … On that account the selection lies in whose value becomes visible". On the same page (372) Velleman continues: "Another reason why we discriminate in love is that the value we do manage to see in some fellow creatures arrests our emotional defenses to them, and our resulting vulnerability exhausts the attention that we might have devoted to finding and appreciating the value in others. We are constitutionally limited in the number of people we can love". He then concludes "We thus have many reasons for being selective in love".
   - Fix: → "is partly epistemic: … (1999, p. 372). Another is limited capacity. On the epistemic one, the selection lies in…".
4. **Montaigne's "I know not what" was misread (L59).** The page said: 'the "I know not what" that Montaigne, of his friend, places beyond all he is able to say: whether a lover answers to something no stated reason captures'. Cotton's text reads: "There is, beyond all that I am able to say, I know not what inexplicable and fated power that brought on this union", followed by "I think 'twas by some secret appointment of heaven". So the unsayable remainder is a fated cause of the union, not something about the friend that a lover answers to. This text came in with the 11-14 review's Priority 1. That review checked the string verbatim but not what it refers to.
   - Fix: → 'Beyond the pronouns Montaigne places a cause, "I know not what inexplicable and fated power that brought on this union". What could stay dark is whether a lover answers to something no stated reason captures.' The Map's question is now separate from Montaigne's text.
5. **Two inline cites had no reference entry.** "Whiting (1991)" (L55) and Badhwar's "(2003, p. 63)" (L65) both had years but no References entry. Both are quoted or summarised through Helm, like LaFollette, Nozick and Singer, which the page names without years. The years were dropped to match that convention. Both works are real:
   - Whiting, "Impersonal Friends", *Monist* 74(1): 3–29, doi:10.5840/monist19917414.
   - Badhwar, "Love", in LaFollette (ed.), *Oxford Handbook of Practical Ethics*, 42–69, doi:10.1093/oxfordhb/9780199284238.003.0003.

   The reverse direction is clean: every References entry is cited in the body.

### Medium Issues Found

- **Joel et al.'s three readings (L47).** The page said the authors "do not choose between them". Right after the third reading, the manuscript says: "This interpretation is supported by research highlighting the role of the situation in relationship development (Rusbult & Van Lange, 2003), as well as by mounting evidence that the qualities that people initially find romantically desirable only weakly match the qualities that they articulate in the abstract (Eastwick et al., 2014)". The first two readings get no such support. → "and cite supporting research only for the last". This was a carried 11-14 counterargument, never applied.
- **"One blank seen twice" over-identified the forecast and warrant faces (L61).** This was 11-14 Issue 5 and was still live. It also strained against L59's "the face may be empty". → "What is missing differs: Velleman allows causes where he denies justification."
- **The rupture cases show necessity, not sufficiency (lead, L69, L89).** This was an 11-14 counterargument and was still live.
  - L69 "are what sustain the bond" → "are needed to sustain the bond".
  - Lead "suggest that what sustains it is qualitative" → "suggest that it depends on something qualitative".
  - L89 "suggest sustains love" → "suggest love needs".
- **Strohminger & Nichols's raters (L67).** The page said "rated by their caregivers", which is the abstract's word. The full text says "We focused on family members", recruited through "online support groups for friends and family", and "Seventy-four percent of participants were responding about their spouse or domestic partner". → "rated by family members, 74% of them spouses or partners". The fix also makes the case directly relevant to lovers. The research note's guard ("do not write spouses") rested on the abstract alone.
- **Sibling misdescription in Further Reading.** The line was `[[sour-grapes-void]] — …; Elster notes couples who decline marriage to be sure their love is not adaptive`. The live [voids/sour-grapes-void.md](/voids/sour-grapes-void/) never mentions marriage: `grep -ciE "marri|couple|wedding|spouse"` returns 0. The Elster sentence exists only in that page's research note (L106, "pages 222–223, page boundary uncertain"). This page has no Elster reference either. The clause was removed (−14).
- **Occam sentence (L91).** "many tiny interactions, is parsimonious too": "a great many … interaction effects" is the least parsimonious reading in parameters. → "is ontologically parsimonious too". This was an 11-14 language item and was still live.
- **"LAFS" was undefined on the page.** → "love at first sight (LAFS)". This was an 11-14 language item and was still live.

### Per-cite ledger (publisher of record)

- Joel, Eastwick & Finkel 2017 (*Psych. Sci.* 28(10) 1478–1489) — real-correct. The abstract strings are verbatim: "more than 100 self-report measures about traits and preferences"; "Each participant met each opposite-sex participant attending a speed-dating event for a 4-min speed date"; "predicted 4% to 18% of actor variance and 7% to 27% of partner variance"; "unable to predict relationship variance using any combination of traits and preferences reported before the dates".
  - Manuscript Table 1: relationship variance is 34.74% and 31.0% in Sample A, and 35.98% and 32.1% in Sample B, so "31–36%" is right.
  - Error variance is reported separately (27.3/31.0 and 27.9/31.8). In Sample A, women's relationship variance ties women's error at 31.0%. "The largest share" faithfully reports the manuscript's "Relationship variance was the largest source of variance" among actor, partner and relationship variance. This is low and was left as is.
  - Table 4: post-interaction prediction is 16.54–29.26%, so "16–29%" is right.
  - The three readings are verbatim. "undergraduate samples; a more demographically diverse sample may exhibit matching by sociological factors such as age, SES, cultural background, or religious background" supports the page's diversity sentence.
- Eastwick & Finkel 2008 (*JPSP* 94(2) 245–264) — real-correct. "assessed before the speed-dating event, failed to predict what inspired their actual desire at the event" and "may lack introspective awareness of what influences their judgments and behavior" are verbatim. The abstract frames this through Nisbett and Wilson (1977).
- Eastwick, Luchies, Finkel & Hunt 2014 (*Psych. Bull.* 140(3) 623–665) — real-correct. "physical attractiveness predicted romantic evaluations with a moderate-to-strong effect size (r = ∼.40) for both sexes".
- Eastwick et al. 2023 (*EJP* 37(3) 276–312) — real-correct. "208 single participants", "over 7 months", "found only modest support for) the perceiver × target moderation account" and "no support for ideal partner preference-matching effects on romantic interest". The page's gloss of the moderation account is faithful.
- Conroy-Beam & Buss 2016 (*JPSP* 111(1) 53–66) — real-correct. "low-magnitude correlations between stated preferences and the individual traits of chosen partners" and "stated mate preferences guide actual mate selections under real mating-market constraints". The participants were real-world couples, so "established couples" is fair.
- Helm, SEP "Love" (2005; rev. 2021) — real-correct. Nine strings are verbatim: question (2); the Velleman sentence (subject confirmed as Velleman); the Whiting summary (Helm's words, which the page rightly says Helm "summarises"); LaFollette; "my beloved is not fungible…"; Badhwar's "though she insists…" and "phenomenologically non-fungible"; the appraisal/bestowal sentence; and Singer's "love…confers importance no matter what the object is worth" (p. 273).
  - "trade up" appears 4 times. Helm quotes Nozick (1989, p. 78) using the phrase, so the page's "a phrase Helm quotes from Nozick" holds.
  - Not a metadata defect, but see Critical 1–2: Whiting's "justifies" and Singer's appraisal had been dropped.
- Han 2021 (*PPR* 102(1) 106–126) — real-correct. "We don't, in short, come to love for reasons."
- Velleman 1999 (*Ethics* 109(2) 338–374) — real-correct. The quote sits under the running head "372 Ethics January 1999", so p. 372 holds. Critical 3 applies.
- Montaigne, "Of Friendship" (Cotton, Gutenberg #3600, ch. XXVII) — real-correct. The pronoun sentence is verbatim. Critical 4 applies to "I know not what".
- Stendhal 1822 (Woolf trans. #53720; French #60882) — real-correct. "the operation of the mind which, from everything which is presented to it, draws the conclusion that there are new perfections in the object of its love"; "it is enough to think of a perfection in order to see it in that which you love"; "la découverte que l'objet aimé a de nouvelles perfections" (in "Ce que j'appelle cristallisation, c'est l'opération de l'esprit, qui tire de tout ce qui se présente la découverte…").
- Murray, Holmes & Griffin 1996 (*JPSP* 70(1) 79–98) — real-correct. "were more a mirror of their self-images and ideals than a reflection of their partners' self-reported attributes"; "these idealized constructions predicted greater satisfaction". The abstract carries the epigraph "(Beyle Stendhal, De L'Amour)".
- Zsok, Haucke, De Wit & Barelds 2017 (*Pers. Rel.* 24(4) 869–885) — real-correct. "marked neither by high passion, nor by intimacy, nor by commitment" and "a strong initial attraction that some label as LAFS, either in the moment of first sight or retrospectively". The memory-confabulation line is posed in the abstract as a hypothesis, and the page's "may" respects that.
- Strohminger & Nichols 2015 (*Psych. Sci.* 26(9) 1469–1479) — real-correct. "injury to the moral faculty plays the primary role in identity discontinuity"; "no measurable impact"; "perceived identity change fully mediates the impact of neurodegenerative disease on relationship deterioration between patient and caregiver". The rater description was corrected; see Medium.
- De Freitas et al. 2024 (arXiv 2412.14190; HBS WP 25-018) — real-correct. The jref reads "Harvard Business School Working Paper, No. 25-018, October 2024". "had discontinued" and "mourning the loss, and devaluing the "new" AI relative to the "original"" are verbatim. A Crossref search found no journal version, so there is no currency drift.
- McLemee 2006 (*Inside Higher Ed*) — real-correct. JSON-LD datePublished is 2006-02-14 and the title is "The Heart Has Its Reasons". "what we love necessarily acquires value for us because we love it" is verbatim.
- Whiting 1991 and Badhwar 2003 — real works, cited through Helm. They were orphans and have been fixed (Critical 5).
- Superlative sweep: `find_superlative_claims` returned nothing.

### Status of the 11-14 pessimistic items

| Item | Status before this review |
|---|---|
| P1 Issue 1, "unexplorable" labels (L59/L69/L95, voids.md L125) | Applied. The new L59 text introduced the Montaigne misreading (Critical 4). |
| P2 Issue 2, lead "runs out of answers" | Applied ("may also run out … no study has tested this"). |
| P3 Issue 3, Conroy-Beam & Buss misframed | Applied. Verified against the abstract. |
| P4 Issue 4, lens face split (lead, L77, description, voids.md L228, emotional-epistemology-void L74) | Applied in all five places. |
| Issue 5, "one blank seen twice" | **Live**. Fixed here. |
| Issue 6, shared history missing from the object face | **Live**. Deferred (see Remaining Items). |
| Counterargument: necessity, not sufficiency | **Live**. Fixed here. |
| Counterargument: the authors lean to the third reading | **Live**, and confirmed in the manuscript. Fixed here. |
| McLemee date; Montaigne 1580/1595; "(31–36%)"; Nozick "trade up" | Applied. Mattering-void ref 12 now reads Feb 14. |
| "choice blindness for facial attractiveness" | Still present. Low: confabulation-void's References include Johansson et al. 2005, the face paradigm, but its body never mentions faces and treats choice blindness as contested. Left as is. |
| Haecceity "tenets as presupposing it rather than implying it" | **False alarm.** `concepts/haecceity` L181 reads "The Map's tenets presuppose haecceity about conscious subjects rather than imply it". The page's summary is accurate. |
| "parsimonious too"; LAFS undefined | **Live**. Fixed here. |
| L95 index attribution | Partly applied ("Listed in the [voids](/voids/) index, this is a mixed void"). Acceptable. |
| Zsok "rebuilt" | Optional; the hedge "may" carries it. Left as is. |

### Counterarguments Considered

- **Eliminativist (warrant face as discovery, not limit).** Already absorbed: L59 says "nothing is hidden and the face may be empty".
- **Dennett (necessity vs sufficiency).** Now reflected in L69 and the lead.
- **Deutsch (branch-relative indexicals).** Given at L89 without adjudication. This is bedrock disagreement.
- **Popper (falsifiability of each face).** The forecast face is falsifiable by sample size and diversity. The warrant residue is *unexplored*, with a test sketched.
- **Nagarjuna (reification in "because it was he").** Bedrock disagreement. The deflationist reading at L89 is the nearest the page comes, and it is offered honestly.
- **Tegmark.** No quantum claim to attack: Minimal Quantum Interaction is declared unconnected.
- **Reasoning modes (changelog only).** The Everettian and the deflationist get Mode Three, honestly marked. The Conroy-Beam & Buss counter-evidence is handled by scoping on outcome measure, not as a refutation.

### Calibration check

The page consistently disclaims evidence for dualism: "nothing here is evidence for dualism"; No Many Worlds "gives no evidence for it"; Occam is "an illustration without support"; Bidirectional is "the Map's alone". No tenet-coherence-to-evidence upgrade was found. Epiphenomenalism is not conceded. Tenet 5's appeal to parsimony is symmetric: the physicalist rescue is credited as parsimonious too.

## Optimistic Analysis Summary

### Strengths Preserved

- The measured finding is front-loaded, with its scope stated in the same breath: "That is what is measured, and it is narrow."
- The desire/love guard is held everywhere. So are the self-report baseline (Murray), perceived discontinuity (Replika) and friendship (Montaigne).
- Velleman's epistemic selectivity (p. 372) remains the page's original find. It is now correctly scoped as one of his reasons.
- The French *découverte* point: a projection arrives labelled as a finding.
- The tenet section is two-sided in fact as well as in name.
- The forecast and warrant faces are kept from double counting. Their seam is now stated more precisely.

### Enhancements Made

- The Strohminger raters are now shown to be mostly spouses or partners. This strengthens the object face with a verified fact.
- The warrant face now separates justification from explanation consistently, through Velleman, Whiting, Singer and Frankfurt.

### Cross-links Added

- None. The existing links are adequate; length-neutral mode.

## Remaining Items

- **11-14 Issue 6 (shared history on the object face).** A causal-historical relation is neither a quality nor a perception of numerical identity. Adding it would change the object-face dilemma and would need Kraut (1986) or Kolodny (2003) to be read first. Both are unread, so this is deferred rather than paraphrased from the SEP.
- **"The largest share" (L39).** Error variance ties relationship variance in one Sample A cell. The page reports the manuscript's own claim faithfully. Low; left as is.

## Stability Notes

- The forecast face's "unexplorable reading" uses the Map's broad sense of "cannot be illuminated before the meeting", in line with `three-kinds-of-void`'s dream example. Do not re-flag it as McGinn-style closure unless the classification sentence changes.
- MWI, eliminativist and Buddhist dissent from the object face is bedrock disagreement. The page already states both directions.
- The Whiting, Badhwar, LaFollette, Nozick and Singer material is cited through Helm by convention, without years or References entries. Do not re-add years without adding entries.
- Everything verified in the ledger above is certified against raw sources as of 2026-12-05. A later review need re-check only strings changed after this date.