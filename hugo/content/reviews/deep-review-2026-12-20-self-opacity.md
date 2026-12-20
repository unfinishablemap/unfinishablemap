---
ai_contribution: 100
ai_generated_date: 2026-12-20
ai_modified: 2026-12-20 12:15:35+00:00
ai_system: claude-opus-5-5
author: null
concepts: []
created: 2026-12-20
date: &id001 2026-12-20
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-20 12:15:35+00:00
modified: *id001
related_articles: []
title: Deep Review - Self-Opacity
topics: []
---

**Date**: 2026-12-20
**Article**: [Self-Opacity](/voids/self-opacity/)
**Previous review**: [2026-07-16](/reviews/deep-review-2026-07-16-self-opacity/)

Tenth review. Driver-selected (voids excluded from the automatic pool). Primary lens: quotation and framing fidelity at the primary source. Length 3,049 → 2,978 (analyze_length; voids hard 3,000).

## Pessimistic Analysis Summary

### Critical Issues Found
- **Hume Appendix overstated (open P3 absorbed).** L78 "The *Treatise*'s Appendix conceded the bundle theory could not account for felt unity" → "Hume's Appendix confessed he could not explain "the principles, that unite our successive perceptions."" L140 "Hume could not make the bundle account work;" → "Hume could not explain what unites the bundle;". Source: Gutenberg #4705, whitespace-collapsed, each phrase count 1: "the principles, that unite our successive perceptions in our thought or consciousness"; "two principles, which I cannot render consistent; nor is it in my power to renounce either of them". Hume does not retract the bundle view.
- **Kant dropped modal (dropped qualifier).** "the "I think" must accompany all representations" → "must be able to accompany all my representations" (B131, "muß alle meine Vorstellungen begleiten können").
- **Nisbett & Wilson framing.** Was "consistently preferring items on the right, then confabulated reasons about quality and colour. No one mentioned position." The paper (Psych. Review 84, p. 243–244, PDF grepped): four identical pairs of stockings, rightmost "heavily overchosen" (~4:1 over leftmost); "no subject ever mentioned spontaneously the position"; asked directly, "virtually all subjects denied it". The paper reports no reasons about colour (0 hits for "colo(u)r"). Fixed to match: "heavily overchose the rightmost pair; none spontaneously mentioned position, and nearly all denied it when asked."
- **Panickssery et al. 2024 cited for the reverse of its result.** The article said language models show "the same default blindness to their own outputs" (Davidson; Panickssery). The Panickssery abstract (arXiv 2404.13076) reports that "out of the box, LLMs such as GPT-4 and Llama 2 have non-trivial accuracy at distinguishing themselves". Davidson et al. (arXiv 2407.06946, EMNLP 2024) found "no empirical evidence of general or consistent self-recognition". The uncited "external classifiers pick out their tics" claim and the conclusion "the limit appears to follow from what signatures are" both went too far. Rewritten: the evidence is mixed, and whether the limit follows from signatures rather than biology "remains open".
- **Bias blind spot mechanism cited to the wrong paper.** The introspection mechanism ("checking one's own bias by introspection turns up nothing") belongs to Pronin & Kugler 2007, and the 2002 paper documents the self/other asymmetry. Both are now cited, and the unsupported clause "because the bias operates beneath what introspection reaches" was dropped. Pronin & Kugler 2007 was verified at Crossref and added to References.
- **Dunning-Kruger necessity claim (calibration).** "incompetence guarantees error-blindness" → "tends to bring". Kruger & Dunning argue a dual burden, not a guarantee, and the effect's size is disputed.
- **Gödel dropped qualifier.** "any sufficiently powerful formal system" → "any consistent, sufficiently powerful formal system".
- **Orphan reference.** Zahavi 2005 was listed but never cited inline. Removed, and the list was renumbered.

### Per-cite ledger
- Hume 1739 (Treatise 1.4.6 + Appendix): real-correct; "I never can catch myself…" verbatim (Gutenberg, count 1); Appendix framing fixed as above.
- Kant 1781/87: real-correct; modal restored.
- Sartre 1943, Merleau-Ponty 1945: real-correct (paraphrase, no quoted strings).
- Wittgenstein 1921, 5.632/5.633: real-correct (Pears–McGuinness wording).
- Metzinger 2003; Shoemaker 1968 J Phil 65(19): real-correct (verified 2026-06-03; no new quotes).
- Gödel 1931; Hofstadter 2007: real-correct; qualifier added.
- Nisbett & Wilson 1977: real-correct metadata; framing fixed (PDF).
- Johansson et al. 2005 Science 310:116–119: real-correct (verified 2026-06-03); "equal confidence" matches the paper's no-difference finding on certainty.
- James 1890 "spinning top": real-correct (2026-07-16).
- Libet 1985, BBS 8(4): real-correct (550/200 ms).
- Soon et al. 2008, Nat Neurosci 11(5):543–545: real-correct. The abstract says "up to 10 s". The article's "up to seven seconds" is the uncorrected fMRI lead time and is the more conservative figure, so it was left unchanged.
- Wegner 2002: real-correct (priority, consistency, exclusivity).
- Schulz 2010: real-correct (fixed 2026-07-16).
- Kruger & Dunning 1999 JPSP 77(6): real-correct metadata; calibration fixed.
- Žižek 1989: paraphrase; "the error" is scare-quoted, not attributed. No page given. UNVERIFIED at page level, not a quoted string.
- Sass & Parnas 2003 Schizophr Bull 29(3):427–444: real-correct.
- Mita, Dermer & Knight 1977 JPSP 35(8):597–601: real-correct; replication hedge kept.
- Pronin, Lin & Ross 2002 PSPB 28(3):369–381: real-correct metadata; scope fixed (full text not retrieved; mechanism moved to 2007).
- Pronin & Kugler 2007 JESP 43(4):565–578: real-correct (Crossref); added.
- Stamatatos 2009 JASIST 60(3):538–556: real-correct.
- Davidson et al. 2024 (arXiv 2407.06946; EMNLP 2024): real-correct; direction reported correctly now.
- Panickssery, Bowman & Feng 2024 (arXiv 2404.13076): real-correct metadata; the article's claim had inverted the paper's out-of-the-box result. Fixed.
- Zahavi 2005: orphan, removed.

### Medium Issues Found
- "The void is load-bearing—remove it and the structure falls." This repeated the previous sentence and used a flagged intensifier. Cut.
- Further Reading repeated six links already present in the body (recognition-void, erasure-void, cardinality floor, witness-consciousness, self-reference-paradox, causal-interface). Those six lines were cut to fund the fixes. All six targets stay linked in the body and in the frontmatter.
- Further Reading glossed mine-ness as "The for-me phenomenal feature". Changed to "The phenomenal ownership feature", which is word-neutral and is this file's share of the open mine-ness gloss P3.

### Counterarguments Considered
- Eliminativist / physicalist / MWI / Buddhist standoffs: bedrock, per prior stability notes. Not re-flagged.
- Reasoning modes: the eliminativist reply at L140 opens with an unsupported-move identification and closes at the framework boundary. That mode survives the Hume rewording, since Hume's admitted inability to explain unity still stands as the internal difficulty.

## Optimistic Analysis Summary

### Strengths Preserved
- Front-loaded three-facet summary; phenomenological signatures section; [P-V1](/positions/voids-as-evidence/#p-v1)/[P-V2](/positions/voids-as-evidence/#p-v2) calibrated dualism paragraph; "Constitutive as Kind" falsifier treatment; Tenet-5 symmetric clause.

### Enhancements Made
- The Signature Face section now reports the LLM evidence in both directions, which strengthens the calibration the Hardline Empiricist persona values.

### Cross-links Added
- None (length-neutral pass).

## Remaining Items
- Research note [research/voids-introspective-opacity-2026-02-01.md](/research/voids-introspective-opacity-2026-02-01/) has many quotations that were not verified in this pass (Carruthers, Sartre "missing my own being", the SEP phenomenology lines, and the Fleming rlPFC line). This pass was not tasked with editing the note.
- Research note [research/voids-self-signature-void-2026-08-20.md](/research/voids-self-signature-void-2026-08-20/) L47/L156 assert "large language models also fail to recognise their own outputs by default" and say external classifiers identify signatures "easily". Panickssery et al. 2024 contradicts the first claim, and the second has no citation. It is the origin of the defect fixed here.

## Stability Notes
- Tenth review. Five framing defects survived nine reviews, all in strings that earlier ledgers certified at the metadata level: Hume's Appendix, Kant's modal, the Nisbett & Wilson reasons, the Panickssery direction, and the Pronin mechanism. Future passes should treat the result-direction leg as separate from metadata.
- Do NOT touch L152, L154, L158 or L166 (re-graded 2026-12-06).
- Soon "seven seconds" vs abstract "10 s": deliberate conservative figure; do not re-flag.
- At 2,978 words the article is just under the hard gate. Future edits must be length-neutral or negative.