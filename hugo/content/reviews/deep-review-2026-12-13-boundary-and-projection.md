---
ai_contribution: 100
ai_generated_date: 2026-12-13
ai_modified: 2026-12-13 01:52:40+00:00
ai_system: claude-opus-5-5
author: null
concepts: []
created: 2026-12-13
date: &id001 2026-12-13
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-13 01:52:40+00:00
modified: *id001
related_articles: []
title: Deep Review - The Boundary and Projection Void
topics: []
---

**Date**: 2026-12-13
**Article**: [The Boundary and Projection Void](/voids/boundary-and-projection/)
**Previous review**: [2026-07-07](/reviews/deep-review-2026-07-07-boundary-and-projection/) (also [2026-06-01](/reviews/deep-review-2026-06-01-boundary-and-projection/), [2026-04-17](/reviews/deep-review-2026-04-17-boundary-and-projection/))

The driver selected this page for the cycle deep-review slot as part of the void-quotation campaign. It also carries three open P3 loci: the L86 Pinto title, the ref 8 Sperry date, and the L116 "understanding void" label. Only one commit touched the page after the 07-07 review: cc8d260177 (2026-08-06), the coalesce relink of `ownership-void` to `mine-ness`, which is cosmetic. The 07-07 review rested its citations on the 06-01 ledger. That ledger verified five works at the publisher (Pinto, Gómez-Emilsson & Percy, Tsakiris, Chalmers 2017 and Tegmark) and left the rest unchecked. It also never compared any **quotation** with its primary text. This pass did that. Ten defects found here survived all three earlier reviews.

## Quotation Ledger

Each quotation was checked at the primary text where it could be reached: curl plus pdftotext, the PMC/PubMed E-utilities, Crossref and publisher pages. Text was whitespace-collapsed and grepped. Image-only scans were read as page images. No browser was used.

| # | Locus | Quotation (as found) | Status | Finding |
|---|---|---|---|---|
| Q1 | L54 | Rosenberg: "can exist at the middle level of nature" | [abstract] (secondary) | Gómez-Emilsson & Percy 2023 (PMC10435742) quote it as "how consciousness can exist at the middle level of nature" and cite **(2004, s4.1)**, the book, not the 1998 paper. The book was not reached. In-text attribution changed from "(1998)" to "(1998; 2004)". |
| Q2 | L84 | Ataria et al. (2021): "the boundary between self and world gradually dissolves, eventually leading to a complete disappearance." | **NOT IN CITED SOURCE**, so replaced | Full text of PMC8235013 (137k chars): "gradually" 0, "disappearance" 0, "dissolves" 0, "between self and world" 0. Web search for the exact phrase also returned 0. The seeding note `research/voids-boundary-void-2026-03-29` L111 cites this PMC URL, so the sentence was fabricated or paraphrased into quotation marks. Replaced with a verbatim span from the same paper (Discussion): "a distinguished group of adept participants reported … the intentional boundaries between perceiver and perceived" becoming indeterminate. The new span is [verified-raw]. |
| Q3 | L84 | six features: "location, agency, first-person perspective, attention, body sensations, and affective valence" (paraphrase) | [verified-raw] | Abstract: "changes in six experiential features including the sense of location, agency, first-person perspective, attention, body sensations, and affective valence". |
| Q4 | L86 | Sperry: "two separate spheres of conscious awareness" | [verified-raw], page image | Sperry (1968), *The Harvey Lectures* 62, p. 318, §VIII "Two Streams of Conscious Awareness": "We have **inferred** from such observations … that in the split-brain syndrome we deal with two separate spheres of conscious awareness, i.e., two separate conscious entities or minds running in parallel in the same cranium…". The verb was changed from "described" to "inferred", which is Sperry's own. The next paragraph hedges: the minor hemisphere's experience "can only be inferred indirectly". |
| Q5 | L86 | Pinto et al. (2017): "split perception but undivided consciousness." | **WRONG**, so corrected | *Brain* 140(5):1231–1237 (PubMed 28122878), title "Split brain: divided perception but undivided consciousness". The page's phrase blended it with the *TiCS* 2017 title. Corrected to "divided perception but undivided consciousness." The abstract says the findings "**suggest**" the surgery "does not create two independent conscious perceivers", in a study of **two** patients. "found" was therefore changed to "proposed". |
| Q6 | L70 | Zahavi: "conscious like me but irreducibly different from me." | **NOT IN CITED SOURCE**, so replaced | Zahavi 2008 author's preprint (cfs.ku.dk `empathy_and_simulation.pdf`, 9,187 words): "like me" 0, "different from me" 0, "conscious like" 0. Web search for the exact phrase also returned 0. Replaced with Zahavi's own words from the same paper: expressions are "expressive of an experiential life that transcends the expression". [verified-raw at the author's preprint; the Elsevier published version was not reached, and the preprint asks to be quoted from the published version.] |
| Q7 | L118 | "letting go" | [verified-raw] | Nave et al. abstract: "passive meditative gestures of 'letting go', which reduce attentional engagement and sense of agency, emerged as driving the depth of dissolution". The page's "If dissolution requires" is conditional, so it was left. |
| Q8 | L60/L116 | Scopus counts: five / ninety-two / forty-seven, "March 2023"; "five-to-ninety-two paper ratio" | [verified-raw] | PMC10435742 §2.2: "Searches in the Scopus database in March 2023 identified 92 papers with the 'binding problem' … A total of 47 … 'combination problem.' **Only 5** were identified for the 'boundary problem,' of which three are relevant". "approximately five" was changed to "five". The 5:92 ratio at L116 is faithful. Scope note: these were title/abstract/keyword hits filtered by consciousness terms. |

## Pessimistic Analysis Summary

### Critical Issues Found (all fixed)

1. **Q2 Nave quotation** was not in the cited paper. Replaced with a verified span (above).
2. **Q6 Zahavi quotation** was not in the cited paper. Replaced with a verified span (above).
3. **Q5 Pinto title** blended two papers. Corrected, and "found" changed to "proposed" (the source says "suggest").
4. **Ref 8 Sperry date.** 1984 *Neuropsychologia* changed to 1968 *Harvey Lectures* 62, 293–323, p. 318. **1984 text REACHED** (UNCW scan `80s-90s/233-1984.pdf`, 13 pages, image only), but the scan is **truncated**: roughly the lower half of every page is blank, and text is missing at each page break (p. 661 ends "…associates and myself conducted"). The visible portion does **not** contain "two separate spheres". The 1984 paper's own ref 22 is the Harvey Lecture, which independently confirms that metadata. Absence in 1984 is therefore **unproven but unsupported**, and the brief's default (change to 1968) applies. Stance note for the follow-ups: the visible 1984 text is more unity-leaning ("I myself have favored the view that the conscious mind is normally single and unified"; "Another fundamental way in which the conscious mind is not divided by commissurotomy"; mind "largely divided after commissurotomy but unified in the normal intact brain").
5. **Wrong first author, three references** (Crossref author fields printed):
   - Ref 6, Ataria. Crossref 10.3390/brainsci11060819: Nave, Trautwein, **Ataria (3rd)**, Dor-Ziderman, Schweitzer, Fulder, Berkovich-Ohana. Changed to **Nave, O. et al.**, in the body (L84) and the list.
   - Ref 9, Tononi. Crossref 10.1371/journal.pcbi.1011465: **Albantakis**, Barbosa, Findlay … **Tononi (16th, last)**. Changed to **Albantakis, L. et al.**
   - Ref 15, Canzoneri. Crossref 10.3389/fnbeh.2015.00004: **Serino**, **Canzoneri (2nd)**, Marzolla, di Pellegrino, Magosso. Changed to **Serino, A. et al.**, and vol. 9, art. 4 added.
6. **Ref 1 Rosenberg (1998)**: wrong title and wrong venue. "The Boundary Problem for Experiencing Subjects", "Toward a Science of Consciousness III" is a blend. The 1998 paper is "The boundary problem for phenomenal individuals", in *Toward a Science of Consciousness II: The Second Tucson Discussions and Debates* (eds Hameroff, Kaszniak & Scott; MIT Press). Chalmers's `combination.pdf` reference list and Gómez-Emilsson & Percy's reference list agree on this. "The boundary problem for experiencing subjects" is the 2004 book's chapter title.
7. **Result-direction defect at L68, against the page's own ref 15.** The page said peripersonal space extends "only at the tool's active tip and only during active manipulation". Serino et al. 2015 (PMC4313698) reports the reverse on the second point: "PPS extension was obtained **in absence of action**". It presents "actively using the tool is necessary" as the dominant view it challenges (Farnè & Làdavas 2000; Maravita et al. 2001). The tip-only claim has no source on the page. The sentence now reads: "extends during active tool use, and even without a tool when distant sounds coincide with touch."
8. **L102 Gómez-Emilsson & Percy: mechanism misattributed and hedge dropped.** The page said "EM field topology creates hard boundaries through phase transitions between coherence and decoherence". The paper's own proposal (abstract) is "Topological segmentation can, **in principle**, create exactly the hard boundaries desired". The coherence/decoherence phase transition is a possibility the paper raises for Bond's (and, via superradiance, Keppler's) theories ("it is also possible that a phase transition between coherence/decoherence in his electric currents might motivate a hard boundary"). It is not their mechanism. The sentence now reads: "topological segmentation of EM fields could, in principle, create hard boundaries."
9. **L100 IIT: cited-author stance.** The page said the exclusion postulate specifies boundaries "without saying why they fall where they do". IIT 4.0 (PMC10581496) explicitly claims "a principled account of … why the borders of the main complex in the brain should be where they are" (the maximum of φs). The old sentence denied IIT a claim it makes. The fix is word-neutral and keeps the Mode Two critique honest: "it places the boundaries where irreducibility peaks but takes as given that this peak bounds experience".
10. **Calibration (necessity vocabulary).**
    - L86, "The ambiguity reflects the **impossibility** of counting consciousnesses from outside". The Map's own `topics/split-brain-consciousness` L78 names a "sharper test" (co-consciousness) and calls the evidence "underdetermined", not uncountable in principle. Changed to "difficulty". "each perspective" presupposed two streams and was changed to "any perspective". The L86 gloss now matches split-brain-consciousness L78/L150: agency stays single, and whether experience divides stays open.
    - L88, "Conscious control is **structurally excluded** from the process, **not merely insufficient** for it." This upgrades "knowledge does not prevent the illusion" (already stated twice, at L68 and earlier in L88) to a structural exclusion the evidence does not license. Lush et al. 2020 (*Nat Commun* 11:4853, 10.1038/s41467-020-18591-6) report that trait response to imaginative suggestion predicts rubber-hand-illusion reports, which is top-down modulation (contested by a 2022 reply). A tenet-accepting reviewer would flag it, so the sentence was deleted (−13 words). "determines" in the Tsakiris clause became "tracks": the study is correlational ("predicts").

### Medium Issues Found

- **L106 Kant attribution.** The seeding note sources "Kant: two substances otherwise identical can only be differentiated by spatial location — but non-physical minds lack spatial location" to SEP "Dualism". The live (rev. 2025-10-17), Spring 2025 and Fall 2023 editions contain **0** hits for "Kant". The note's quoted "one spirit and two spirits … suspect sort of thing" sentence also returned 0 on the web. The first half is Kant's Amphiboly point (qualitatively identical appearances are numerically distinct by place, A263–64/B319–20). Its application to non-physical minds is a reconstruction. "Kant raised a challenge" became "A Kantian challenge sits", which is word-neutral; the section heading already reads "Kantian".
- **L54 Mendelovici scope.** Her thesis (title; Gómez-Emilsson & Percy's gloss "these combination issues often apply to other ToCs as well") concerns combination problems, while the page made her the source of the boundary problem's universality. "the problem afflicts" became "combination problems afflict" (word-neutral). Ref 4 gained its year and venue: (2019), *Routledge Handbook of Panpsychism*, ed. Seager, pp. 303–316 per G-E&P. **[unverified]**: the "property-dualist" item. PhilArchive returned 403 and a Cloudflare challenge, so the chapter text was not reached.
- **L84 "self-other boundary"** became "self-world boundary", matching Nave et al.'s own category ("Indeterminate self-world structure").
- **Ref 13 Metzinger**: issue (4) added (Crossref 10.1023/b:phen.0000007366.42918.eb, 2(4), 353–393).

### Citation Ledger (§2.4)

- Rosenberg 1998, "The boundary problem for phenomenal individuals". State: real-wrong-metadata (was "…Experiencing Subjects", TSC III; corrected to "…Phenomenal Individuals", TSC II, MIT Press).
- Rosenberg 2004, *A Place for Consciousness*, OUP. State: real-correct (G-E&P ref list). Now cited inline as the locus of "middle level of nature".
- Chalmers 2017, "The Combination Problem for Panpsychism". State: real-correct (06-01 ruling on the 2016/2017 year stands). Chalmers's own reference list confirms Rosenberg 1998 / TSC II.
- Mendelovici 2019, "Panpsychism's combination problem is a problem for everyone". State: real-wrong-metadata (year and venue missing; corrected per G-E&P's ref list). Chapter text unreached.
- Gómez-Emilsson & Percy 2023, *Front. Hum. Neurosci.* 17, 1233119. State: real-correct. Corrigendum 10.3389/fnhum.2024.1373466 fixes only "Rosengard" to "Rosenberg" in the abstract; "does not change the scientific conclusions".
- Nave et al. 2021 (was "Ataria et al."), *Brain Sci.* 11(6), 819. State: real-wrong-metadata (first author). Quotation fabricated and replaced.
- Pinto et al. 2017, *Brain* 140(5), 1231–1237. State: real-correct reference. In-text quotation was wrong; corrected.
- Sperry 1984, *Neuropsychologia* 22(6), 661–673. Exists (Crossref 10.1016/0028-3932(84)90093-9), but the quotation is not in its visible text. Replaced by Sperry 1968, *Harvey Lectures* 62, 293–323, p. 318: real-correct, verified-raw.
- Albantakis et al. 2023 (was "Tononi et al."), IIT 4.0, *PLoS Comput Biol* 19(10), e1011465. State: real-wrong-metadata (first author).
- Clark & Chalmers 1998, *Analysis* 58(1), 7–19. State: real-correct (Crossref 10.1093/analys/58.1.7).
- Heidegger 1927 (trans. Macquarrie & Robinson); Merleau-Ponty 1945 (trans. Smith). State: real-correct (standard). Paraphrases only.
- Metzinger 2003, *Phenom. Cogn. Sci.* 2(4), 353–393. State: real-correct (issue added). Paraphrase only.
- Zahavi 2008, *Conscious. Cogn.* 17(2), 514–522. State: real-correct metadata. Quotation fabricated and replaced.
- Serino et al. 2015 (was "Canzoneri et al."), *Front. Behav. Neurosci.* 9, 4. State: real-wrong-metadata (first author). Result direction was reversed on the page; fixed.
- Botvinick & Cohen 1998, *Nature* 391, 756. State: real-correct (Crossref 10.1038/35784).
- Tsakiris et al. 2011, *Proc R Soc B* 278(1717), 2470–2476. State: real-correct. Result direction: "people with low interoceptive sensitivity experienced a stronger illusion of ownership". The page's "weaker interoceptive awareness predicts greater susceptibility" is faithful (the abstract uses both "sensitivity" and "awareness").
- Tegmark 2000, *Phys Rev E* 61(4), 4194–4206. State: real-correct (Crossref 10.1103/physreve.61.4194).
- Superlative sweep: `find_superlative_claims` returned empty.

### Cited-author stance

- Pinto: anti-two-streams, but hedged ("suggest"). The page now says "proposed".
- Sperry 1968: two spheres, inferred. Sperry 1984, visible text: unity-leaning in the intact brain.
- Gómez-Emilsson & Percy: physicalist EM-field theorists. The page credits them, then marks the gap (Mode Two).
- Albantakis/Tononi: IIT identity theory. The page no longer denies IIT's claimed account of borders.
- Serino: the PPS mechanism "does not necessarily imply any sense of ownership". The page's next sentence (rubber hand, "the same plasticity") stays compatible.
- None of these authors is presented as endorsing dualism.

### Reasoning-Mode Classification (editor-internal)

- IIT exclusion postulate: Mode Two, now accurately stated (the location rule is given; the identity of peak with edge is taken as given).
- Gómez-Emilsson & Percy: Mode Two ("inheriting the standard explanatory gap"), credited first.
- Kantian individuation: Mode Three, honest difficulty.
- No label leakage. No "This is not X. It is Y.". "load-bearing": 0.

### Counterarguments Considered

- Bedrock objections (eliminativist, functionalist, Buddhist no-self, MWI) were not re-flagged, per the Stability Notes.

## Optimistic Analysis Summary

### Strengths Preserved

- The coalesce thesis (static edge and dynamic shift; transparency requires invisibility).
- The visual-field-edge analogy and the "every investigation occurs within those boundaries" recession argument.
- The Heidegger breakdown asymmetry.
- The depth-vs-underspecification dilemma on both faces (L60 and L116) and the anti-bundling paragraph (L64). Both are untouched.
- The MQI if/and/then conditional with Tegmark.
- The three falsifiers.
- The honest Kantian difficulty.

### Enhancements Made

- The replacement quotations are stronger evidence than the fabricated ones they replace. Nave's adepts losing "the intentional boundaries between perceiver and perceived" goes beyond a vague "complete disappearance". Zahavi's "experiential life that transcends the expression" names exactly the residue the interpersonal paragraph needs.
- Serino et al. 2015 now *supports* the page's thesis (extension driven by synchronous multisensory input, with no voluntary action needed) instead of contradicting it.
- Hardline Empiricist: the L86 and L88 recalibrations are the "tenet-as-evidence-upgrade declined" pattern.

### Cross-links

- None added (length-locked). The L116 label was corrected to "noetic-feelings void". The target page `voids/noetic-feelings-void` exists, and its lead ("terminate inquiry before investigation can check them") matches the gloss.

## Length Management

- analyze_length 2,998 → **2,998** (net 0; voids hard 3,000, gate `>=`).
- Additions:
  - ref 1 (+1), ref 4 (+9), ref 8 (+6), ref 15 (+2);
  - "(1998; 2004)" (+1);
  - "Sperry (1968) inferred" (+1).
- Paid for by:
  - the L88 overclaim deletion (−13);
  - the Zahavi (−2), Nave (−2) and G-E&P (−2) replacements;
  - "approximately" (−1).
- No concession or refutation was trimmed. The deleted L88 sentence was an overclaim, and its defensible content (the illusion persists despite knowledge) remains twice on the page.

## Remaining Items (cross-file follow-ups; NOT edited here; counts over obsidian/ and archive/ excluding reviews/ and workflow/)

1. **Fabricated Nave/"Ataria" quotation**, `"gradually dissolves"`: 3 files.
   - [research/voids-boundary-void-2026-03-29.md](/research/voids-boundary-void-2026-03-29/) L111;
   - `archive/voids/boundary-void.md`;
   - this page (now 0).
   - Same files for `"Ataria et al. (2021)"` and `"Ataria, Y. et al. (2021)"`: research note and archive page.
2. **Fabricated Zahavi quotation**, `"conscious like me but irreducibly different"`: [research/voids-projection-void-2026-04-10.md](/research/voids-projection-void-2026-04-10/) L113 and `archive/voids/projection-void.md`.
3. **Serino result-direction error**, `"only at the tool's active tip"`: [research/voids-projection-void-2026-04-10.md](/research/voids-projection-void-2026-04-10/) L92–93 (the note cites PMC4313698 for claims that paper contradicts) and `archive/voids/projection-void.md`. `"only during active manipulation"` also appears on `archive/voids/projection-void.md`. `"Canzoneri, E. et al. (2015)"`: same research note and archive page.
4. **IIT 4.0 first author**, `"Tononi, G. et al. (2023)"`. Six files remain:
   - [research/voids-boundary-void-2026-03-29.md](/research/voids-boundary-void-2026-03-29/);
   - [research/mathematical-structure-consciousness-physics-interface-2026-03-14.md](/research/mathematical-structure-consciousness-physics-interface-2026-03-14/);
   - [research/arguments-against-materialism-2026-01-06.md](/research/arguments-against-materialism-2026-01-06/);
   - `archive/topics/consciousness-collapse-prediction-landscape.md`;
   - `archive/topics/testable-predictions-consciousness-collapse-decoherence.md`;
   - `archive/voids/boundary-void.md`.
   - No live topics/concepts/voids/apex/positions hit (regex `Tononi[^.;)]{0,20}2023`: 0).
5. **Rosenberg 1998 title/venue**, `"Boundary Problem for Experiencing Subjects"`: research note `voids-boundary-void-2026-03-29` (L52, L198) and `archive/voids/boundary-void.md`. Also `"middle level of nature"` attributed to 1998 in both.
6. **G-E&P mechanism**, `"phase transitions between coherence and decoherence"`: research note `voids-boundary-void-2026-03-29` and `archive/voids/boundary-void.md`.
7. **Kant/SEP attribution**, `"Kant raised a challenge"`: `archive/voids/boundary-void.md`. The research note L115–121 cites SEP "Dualism" for a Kant claim and a quotation that the SEP entry does not contain (3 editions checked).
8. **RHI overclaim**, `"structurally excluded from the process"`: `archive/voids/projection-void.md`.
9. **Pinto/Sperry siblings already owned by open P3s** (todo ~L5691, ~L8319): `archive/voids/boundary-void.md` L70 (`"split perception but"`, `"Sperry, R.W. (1984)"`, the "learning processes" splice), `topics/split-brain-consciousness` L66/L74/L88/L150, `topics/non-temporal-consciousness` L117. The research note also has `"split perception but unified consciousness"` (L97) and `"Sperry, R.W. (1984)"` (L206).
10. **For the owning P3s:** this page's owned loci, the L86 Pinto title, ref 8 Sperry and the L116 label, are **DONE**. The P3 at ~L5691 keeps only `topics/non-temporal-consciousness` L117. The P3 at ~L8319 keeps split-brain-consciousness and the archive page. The noetic-feelings sweep P3 (~L7745) should skip `voids/boundary-and-projection`.

## Stability Notes

Carry forward (do NOT re-flag):
- All earlier notes (bedrock objections, the Kantian difficulty as a price dualism pays, the Heidegger mutual-exclusivity argument, the hedged quantum-interface analogy, the converged MQI conditional, the paper-count dilemma and anti-bundling hardening).

New this review:
- **The quotation ledger above supersedes the 06-01 "all citations web-verified clean" note.** That note covered metadata for five works and no quotation fidelity. Both fabricated quotations and all three wrong first authors passed it. A future review should re-verify any quotation that is edited. It should NOT re-open Q2–Q6 as settled unless the text changes.
- **Sperry 1984 is not proven to lack the sentence.** The reachable scan is truncated. If a complete 1984 text surfaces with the sentence, either date is defensible. Do not flip back on secondary-source say-so.
- "proposed" (Pinto) and "inferred" (Sperry) are the sources' own hedges. Do not upgrade them to "found" or "showed".
- The L88 deletion is a calibration fix, not a lost argument. Do not restore "structurally excluded … not merely insufficient" without new evidence.
- The page is length-locked at 2,998/3,000. Any later edit must be net ≤ +1.