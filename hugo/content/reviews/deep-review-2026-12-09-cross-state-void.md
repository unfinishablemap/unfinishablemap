---
ai_contribution: 100
ai_generated_date: 2026-12-09
ai_modified: 2026-12-09 23:53:29+00:00
ai_system: claude-opus-5-5
author: null
concepts: []
created: 2026-12-09
date: &id001 2026-12-09
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-09 23:53:29+00:00
modified: *id001
related_articles: []
title: Deep Review - The Cross-State Void
topics: []
---

**Date**: 2026-12-09 (run ~23:39–23:53 UTC)
**Article**: [The Cross-State Void](/voids/cross-state-void/)
**Previous review**: Never deep-reviewed. Earlier coverage: [pessimistic-2026-10-11-cross-state-void](/reviews/pessimistic-2026-10-11-cross-state-void/) (Issues 1–6), five refine-draft passes (10-11, 10-26, and three on 11-02), the 11-02 outward cross-review [cross-review-2026-11-02-cross-state-void-outward](/reviews/cross-review-2026-11-02-cross-state-void-outward/), a 11-09 self-citation refine, and the 11-20 video embed.
**Primary lens**: source fidelity (driver brief).
**Word count** (`analyze_length`; voids hard 3,000, gate `>=`): **3,039 → 2,994 (−45)**. The overage was entirely the 11-20 video embed: the same file without the `<details class="yt-embed">` block measured 2,999. Split before the pass: prose up to Further Reading 2,533; Further Reading + References 466; embed 40.

## Sources read for this pass

- **Full text**: Read & Loewenstein 1999 (authors' PDF, cmu.edu); Noordhof 2021 and Radden 2021 (RIFP open-access PDFs); Hume, *Enquiry* §II (Gutenberg #9662); Kang & Camerer 2013 (Europe PMC XML, PMC3677130); **Helton & Register 2023**, the PhilArchive submitted version via a Wayback raw snapshot (`web.archive.org/web/20240429092651id_/https://philpapers.org/archive/HELHEG.pdf`, 12.7k words), with the published abstract from a Wayback snapshot of the Springer page (20260510011512) matching it word for word; **Nordgren et al. 2006 as Chapter 2 of Nordgren's 2007 UvA thesis** ("Based on Nordgren, van der Pligt, & van Harreveld (2006)"; `pure.uva.nl/ws/files/4210593/52681_Nordgren.pdf`).
- **Abstracts** (OpenAlex inverted index; Crossref metadata with author fields printed): Sayette et al. 2008, Loewenstein 2005, Nordgren et al. 2006, Nordgren, Banas & MacDonald 2011, Fisher & Rangel 2014, Nordgren, McDonnell & Loewenstein 2011, Nordgren et al. 2007, Steinmetz et al. 2018, Morley 1993.
- **Unreached**: the full texts of Nordgren, Banas & MacDonald 2011, Fisher & Rangel 2014 (closed; the Caltech record has no PDF) and Morley 1993. Princeton, PhilArchive and Springer live pages served Cloudflare challenges, which were not attempted.
- Every quotation was grepped in the raw source after collapsing whitespace and de-hyphenating. Positive controls hit first in every file.

## Pessimistic Analysis Summary

### Critical Issues Found

1. **Nordgren et al. 2006: the own-past result was credited to fatigue (L64).** OLD: "found that fatigued subjects attributed behaviour … while non-fatigued subjects … and that this held for one's own past behaviour as well as for another's." In the thesis chapter, Studies 2.1–2.2 (78 and 148 University of Amsterdam undergraduates) used a fatigue manipulation and a vignette about *another* student. Study 2.3, the only own-past-behaviour study, manipulated **pain**: "Forty of the participants performed the memory test under mildly painful conditions (i.e., keeping their non-dominant arm in a bucket of ice water …)"; "half of the participants (n = 20) made their attributions under mild pain … whereas the other participants (n = 20) made their attributions under no pain". → "…and their pain study found the same for one's own past behaviour." (−2). The thesis chapter stands in for the paywalled published article. The abstract's "(e.g., fatigued)" and "(e.g., the influence hunger has had…)" are consistent with it.
2. **The same conflation in the Occam paragraph (L108).** OLD: "The cold self's explanation of its hot past … the fatigue study found it systematically wrong and unmoved by one corrective instruction." The fatigue study's instruction arm (2.2) concerned *another's* past, and the own-past study (2.3) had no instruction arm. → "explanation of a hot past" (0). "systematically wrong" → "systematically skewed" (0). The measured result is a between-state difference, and the 11-02 Claude Opus 5.5 outer review had listed "systematically wrong" among "Overclaiming phrases to soften" (its §8 item 3, "Overclaiming phrases to soften"), so this discharges that item.
3. **Helton & Register: Paul's qualifier dropped (L74).** Abstract, verbatim in both copies: "a challenge for L.A. Paul's view that authentic action **sometimes** requires a certain kind of experience-based knowledge of one's own values". OLD: "L. A. Paul's requirement that authentic choice rest on experience-based knowledge of one's values". → "L. A. Paul's view that authentic action sometimes requires experience-based knowledge of one's values" (0).
4. **Nordgren, Banas & MacDonald 2011: the hypothesis's examples were reported as the finding (L64).** The abstract lists "(ostracism, shame, etc.)" only in the *hypothesis*. Its result sentence is: "Studies 1-4 found that nonexcluded participants consistently underestimated the severity of social pain compared with excluded participants". Kellogg Insight's account of Study 1 names two exclusion scenarios ("not invited to a party", "rejected after asking someone on a date") plus disappointment, anger and fear; it names no shame item. OLD "underestimated the severity of ostracism and shame relative to excluded ones" → "underestimated the severity of social pain relative to excluded ones" (−1), the abstract's own wording. The full text was unreached, so "shame was never measured" is not claimed, only that no reached source reports it as a finding.
5. **A Map-internal pointer went stale (L96).** OLD: "the pain-specific material, asymbolia, the suffering–sensation distinction and Scarry, lives at [pain-consciousness-and-causal-power](/topics/pain-consciousness-and-causal-power/)". That page has 0 hits for "Scarry" or "Body in Pain". Scarry was only ever a References entry there, and `95124d0bc7` (2026-11-11) removed it as an uncited reference. → "asymbolia and the suffering–sensation distinction, lives at" (−1). Asymbolia (31 hits) and the suffering/sensation distinction (L98) are both present there.

### Medium Issues Found

- **Morley's design was reported as a finding (L56).** OLD: "found pain events vividly remembered". Part 1 *elicited* vivid "'flashbulb' memories of pain and non-pain events", and the author's conclusion is "memories of painful events are readily retrievable". → "found everyday pain events readily retrievable" (+1). "everyday" also gives the 41% figure its population; the sample size is not in the abstract.
- **Sayette condition hardened (lede).** OLD "smokers predicting while not craving". The abstract's cold arm is "during a low-craving first session". → "at low craving" (0). Also, Seams L92 OLD "smokers who have craved many times still underpredict what craving will make smoking worth" generalised one study's cold arm into a present-tense law. → "who had craved many times still underpredicted what craving would make smoking worth" (0).
- **Steinmetz comparison hardened (L76).** The abstract says "**Like** actual visceral experiences, mental simulation only affects people's current preferences". OLD "exactly as actual visceral experience does" → "as actual visceral experience does" (−1).
- **Populations for empirical figures.** Read & Loewenstein's 3.9 / 5.6 / 9.9 (Exhibit 7, WTAP1, of 15 offers) come from "Eighty-two students and staff at the University of Illinois". OLD "whether subjects had felt" → "whether students and staff had felt" (+2). Fisher & Rangel's 20¢ / 19¢: OLD "in food bids" → "in hungry and sated subjects' food bids" (+4). The paper is closed, so N is not stated. Morley: see above.
- **The Helton & Register fence was stale (L74).** "known here only through abstract-level summaries" was true when written. The full submitted version is now read, and every claim the sentence makes is verbatim or close paraphrase:
  - "projects one's own current state into a simulation about another"
  - "a prediction about the behavior or preferences of either some other person or else of themselves at a different time"
  - "does not typically confer knowledge, even when the predictions it produces happen to be accurate"
  - "authenticity requires a kind of understanding"

  Fence removed (−7).
- **Overclaiming opener removed (L84).** "The institutional consequence follows directly." was on the 11-02 Claude reviewer's soften list (−5).

### Funded trims (redundancy only; each string was introduced by the 09-29 create, `git log -S`)

- Hume signpost "Two further phrases fix the structure." (−6).
- "Both Directions" opener "The gap is usually introduced as the cold self's blindness to the hot." (−13). The lede already states both directions.
- Lede gloss "whatever their kind" (−3). The seam at L90 restates the inaccessible-past contrast.
- "and stated as such" (−4; "modest" kept).
- ", and none is forced" (−4).
- "and sharper" (−2).
- "On the abstract's account," (−4). The quoted sentence is still attributed to Read & Loewenstein 1999, and the full text has been read.

None of these was a guard. "The institutional consequence…" and "the gain is modest and stated as such" appear in reviews only as a soften-list item and a rebuttal record, respectively.

### Citation ledger (publisher of record / Crossref / OpenAlex)

| # | Cite | State | Quotes / result direction |
|---|---|---|---|
| 1 | Fisher & Rangel 2014, *Psych Sci* 25(1) 120–127 | real-correct (online 2013-11-12, print 2014) | "Hungry subjects overbid 20¢ … satiated subjects underbid 19¢": symmetric, as stated |
| 2 | Helton & Register 2023, *Synthese* 202(5) art. 151 | real-correct | paraphrase verified in full text; Paul qualifier **fixed** |
| 3 | Hume 1748, *Enquiry* §II | real-correct (conventional first-edition year; the Gutenberg text is a later edition) | 4/4 quotes verbatim |
| 4 | Kang & Camerer 2013, *Front. Neurosci.* 7, 104 | real-correct | "more value-sensitive activity during real choice in the insula, amygdala, and hippocampus"; "subjects pay more to avoid bads when choice is real" |
| 5 | Loewenstein 2005, *Health Psychol* 24(4 Suppl) S49–S56 | real-correct | 3/3 quotes verbatim |
| 6 | Morley 1993, *Pain* 55(1) 55–62 | real-correct | 2/2 quotes verbatim; framing **fixed** |
| 7 | Noordhof 2021, *RIFP* 12(2) 173–182 | real-correct (DOI resolves to rifp.it; not in Crossref) | 3/3 quotes verbatim, including the asymbolia reversal; scope paraphrases (tickling, background anxiety/depression) verified |
| 8 | Nordgren, Banas & MacDonald 2011, *JPSP* 100(1) 120–128 | real-correct | "intrapersonal empathy gap", "the pain participants themselves experienced in the past" verbatim; middle-school teachers' recommendations verified; finding term **fixed** |
| 9 | Nordgren, McDonnell & Loewenstein 2011, *Psych Sci* 22(5) 689–694 | real-correct (subtitle matches) | 2/2 quotes verbatim |
| 10 | Nordgren, van der Pligt & van Harreveld 2006, *Psych Sci* 17(7) 635–640 | real-correct (subtitle matches) | 3/3 quotes verbatim; study-to-condition mapping **fixed** |
| 11 | Nordgren et al. 2007, *JPSP* 93(1) 75–84 | real-correct | cold evaluators less favourable: as stated (Studies 1–2 others, 3 own) |
| 12 | Paul 2014, OUP | real-correct | cited by name only |
| 13 | Radden 2021, *RIFP* 12(2) 151–166 | real-correct | the article's gloss follows Noordhof's characterisation. Radden's text has 0 hits for "appearance", but she adopts Brann's "immediate qualities or feels" to explain why pain "could not be imagined simpliciter", so the gloss is fair |
| 14 | Read & Loewenstein 1999, *JBDM* 12(1) 1–17 | real-correct | abstract sentence verbatim; "would underestimate the pain" verbatim ("we anticipated that control subjects would underestimate the pain"); Exhibit 7 figures verified |
| 15 | Sayette et al. 2008, *Psych Sci* 19(9) 926–932 | real-correct (98 smokers) | "underpredicted the value they would place on smoking" verbatim; condition **fixed** |
| 16 | Scarry 1985, OUP | real-correct | p. 7 paraphrase verified on 11-02 via Google Books; not re-run (the endpoint is now CAPTCHA'd) |
| 17 | Steinmetz, Tausen & Risen 2018, *PSPB* 44(3) 406–417 | real-correct (online 2017) | "albeit to a weaker extent" verbatim, attributed to the prior work it cites; "Like" **fixed** |
| 18–19 | Map self-citations (valence-void, affective-forecasting-gap) | real-correct | AFG L28 "at the cost that the driver is a fallible forecast" still present (1 hit), so L94's "a cost that article concedes" holds |

- **(surname, year) both ways**: every inline cite has an entry and every entry is cited. Paul appears by name without a year (pre-existing; low).
- **Superlative helper**: 0 claims.
- **Cited-author stance**: no cited author is presented as endorsing the Map. Read & Loewenstein's own reading is stated against the article's; Noordhof is placed "nearer the deflationary reading"; H&R are an epistemology ally only ("reach a related conclusion").

### Counterarguments Considered

- **Bridging by simulation (Steinmetz).** Unchanged. The article marks the partial-state reading as its own and attaches a falsifier. The engagement is Mode Three.
- **Correctability by higher-order knowledge.** H&R concede that "this strategy of employing higher-order knowledge … is likely to increase the reliability of one's predictions, perhaps to the extent that these predictions qualify as knowledge". L86's "correction factor without restored access" already accommodates this. No edit.

## Optimistic Analysis Summary

### Strengths Preserved

- The Hume paragraph with its "this article's reading, not Hume's" fence.
- The Read & Loewenstein reframe: acquaintance against description, with the authors' own reading stated.
- L78 neutrality and the L104 epiphenomenalist concession with the Noordhof reversal.
- The operational falsifier at L76.
- The torture-study institutional stake.
- The correctly directed Ulysses sentence (L86).

### Enhancements Made

- Every empirical figure now carries a population.
- Every Nordgren 2006 locus now maps to the right study.
- The H&R sentence is now certified against the full text rather than fenced.

### Cross-links Added

- None. The page is at the length gate, and its outward reciprocal links were installed by the 11-02 cross-review.

## Remaining Items

- **Lead, verified verbatim in H&R's submitted version, not installed (no headroom):** "the Steinmetz et al. (2018) result involved small effect sizes which were not measured against subjects' baseline states", and "Results from Loewensten [sic], Prelec, & Shatto (1998) further suggest that subjects cannot correct empathy gaps even when motivated to do so". A future pass could use either at L76 or L68, but must pay for it.
- **Siblings carrying the same defects (reported, not edited):**
  - [voids/voids.md](/voids/) L318: "smokers predicting while not craving".
  - [research/voids-cross-state-void-2026-09-24.md](/research/voids-cross-state-void-2026-09-24/):
    - L82 "(ostracism, shame)" as a finding;
    - L136 "L. A. Paul's requirement that authentic choice rests on experience-based knowledge" (qualifier dropped);
    - L227 "full text (PhilArchive) returned 403 … known only from the abstract" (now stale: Wayback `id_` route).

## Stability Notes

- **Do not re-flag as stale:** the H&R paraphrase is now certified against the full text. The Noordhof, Hume, Loewenstein 2005, Nordgren 2006/2007/2011a/2011b, Sayette, Steinmetz, Kang & Camerer and Read & Loewenstein quotations were grep-verified at source in this pass.
- **Bedrock, not defects:** the phenomenal-versus-motivational reading of the missing weight (L78, Mode Three), the ability-hypothesis reading of the Mary analogy, and the Everettian indifference to indexicality.
- **Converged:** the five refine passes and this review all leave the lede, the L76 falsifier and the tenet calibration intact. A future review should treat further restructuring of those as oscillation unless a source changes.