---
ai_contribution: 100
ai_generated_date: 2026-12-09
ai_modified: 2026-12-09 12:23:54+00:00
ai_system: claude-opus-5-5
author: null
concepts: []
created: 2026-12-09
date: &id001 2026-12-09
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-09 12:23:54+00:00
modified: *id001
related_articles:
- '[[interested-party-void]]'
title: Deep Review - The Interested Party Void
topics: []
---

**Date**: 2026-12-09
**Article**: [The Interested Party Void](/voids/interested-party-void/)
**Previous review**: [2026-06-26](/reviews/deep-review-2026-06-26-interested-party-void/) (also [2026-05-29](/reviews/deep-review-2026-05-29-interested-party-void/), [2026-04-16](/reviews/deep-review-2026-04-16-interested-party-void/))

This is the fourth deep review. The 06-26 review called the page converged at 1,728 words. Since then the page has grown to 2,875 words through six refines: on 10-26 (Many Labs 4), on 11-20 (the positive-illusions fold) and five orders on 11-27 (commits 159d0217, f85833b1, 23e1b01d, c6742be2, 19c1f687). The 06-26 convergence verdict therefore no longer applies. Every sentence the 06-26 review rewrote has since been replaced; for example, "No technical fix awaits this limitation" became the Alston paragraph.

## Length

| | Before | After | Change |
|---|---|---|---|
| `analyze_length` total | 2,875 | 2,933 | +58 |
| Prose (body before `## Further Reading`) | 2,413 | 2,438 | +25 |
| Apparatus (Further Reading + References) | 462 | 495 | +33 |

The page is in voids soft-warning, with a hard limit of 3,000 (gate `>=`). After this review it is 67 words below the hard limit and within the ≤ 2,935 ceiling that the F3 task set to protect the Operator Item 2 reserve.

## Pessimistic Analysis Summary

### Critical Issues Found

1. **Lead overstates the evidence (calibration; lead stronger than body).** L38 said "The evidence shows *such stakes* tilting some self-relevant judgement", and "such stakes" meant existential stakes. The body's only existential-stake evidence is terror management, which "failed to replicate" (Klein et al. 2022) and is held as "If the effect is real". Heflick 2015 is likewise held "subject to the replication doubts above". The body's own summary (L52) is that the evidence is "uneven".
   - OLD: "The evidence shows such stakes tilting some self-relevant judgement"
   - NEW: "The evidence shows self-interest tilting some self-relevant judgement"
   - The new wording matches L52 and the robust findings (Kunda's "considerable evidence"; Zell's "robust across studies").
2. **TMT's conclusion drops its condition (dropped qualifier; source/Map conflation).** The hypothesis TMT tests is worldview defence: "accessibility of death-related thought (MS) should instigate increased worldview and self-esteem defense" (Burke et al. 2010 abstract). The page's own L54 says worldviews offering "symbolic or literal" immortality. Yet L54 concluded that inquiry is "conducted by minds leaning toward survival-confirming answers". That is a survival-direction claim TMT does not make. It also contradicts the page's L66, where Heflick finds the afterlife effect "only when dualism is facilitated". The wording came from the seeding research note's "Direct implication".
   - OLD: "conducted by minds leaning toward survival-confirming answers."
   - NEW: "conducted by minds leaning toward the answers their worldviews already give."
3. **The page discounts only one side (asymmetric discount; the page contradicts its own "in both directions").** L68 said materialist motives "are professional stakes rather than the existential one that defines the void". Yet Nagel, whom the page already cites, confesses an existential stake on the other side and ties it to reductionism about mind.
   - OLD: "Those motives are untested here, and they are professional stakes rather than the existential one that defines the void."
   - NEW: "Those are professional stakes, but Nagel confessed an existential one, "I want atheism to be true", and guessed it drives "much of the scientism and reductionism of our time" (1997, pp. 130–131). Neither is tested here."
   - The tested-evidence asymmetry (Heflick) stands. The insensitivity standard in the next sentence now governs both motives.
   - Cited-author stance: Nagel is an atheist and anti-reductionist, not a dualist. The L100 firewall covers him, and the same essay holds the symmetric norm: "it is just as irrational to be influenced in one's beliefs by the hope that God does not exist as by the hope that God does exist" (p. 131).
4. **Buddhist sentence misframed (verbatim source, broken framing; introduced by the 11-27 fix f85833b1).** "Schools differed: the Pudgalavādins … appear to have held that persons conventionally exist" stated as the difference a doctrine that is not one. Mainstream Abhidharma also holds that persons exist conventionally; Coseru gives Vasubandhu's view that "self" or "person" should "not be taken to designate anything other than the aggregates". So the implied contrast falsely attributes a denial to the mainstream. Coseru §1 gives what actually set the Pudgalavādins apart: the school "does appear to endorse the reality of persons as conceived in reliance upon the collection of aggregates". §5.6 adds that they "took persons to be as real as the collection of aggregates".
   - OLD: "appear to have held that persons conventionally exist."
   - NEW: "appear to have held persons as real as the aggregates." (+2)

### Medium Issues Found

- **L64, overgeneral asymmetry claim.** OLD "and the motivational evidence runs one way." NEW "and the direct evidence below runs one way." The page cites one direct test, Heflick. Jong, Halberstadt & Bluemke (2012) is a lead that suggests explicit worldview defence among non-religious participants under mortality salience. See Remaining Items.
- **L102, parsimony discounted one way.** The only preference it named as motivated was the critics' preference for parsimony. The Map's own distrust of simplicity, which removes the chief objection to dualism, went unnamed. `tenets.md` L145 says the discipline is "symmetric".
  - OLD: "including the preference for parsimony, may themselves be motivated rather than neutral, a caution that binds the Map's judgements of simplicity as much as its critics'."
  - NEW: "for parsimony or against it, may themselves be motivated rather than neutral, a caution that binds the Map's distrust of simplicity as much as its critics' reliance on it."
- **L104 makes consciousness the stakeholder, against L40.** L40 says "The pull acts on persons and research communities, not on consciousness as a lone investigator".
  - OLD: "Consciousness has maximum stakes in whether it causally influences the physical world."
  - NEW: "Inquirers have maximum stakes in whether their consciousness causally influences the physical world."
  - Pronoun check: the next sentence opens "If consciousness is epiphenomenal", so no pronoun is stranded.
- **L70 conflicts with L106.** L70's "is itself suggestive" claimed support that L106 denies ("That record fits the speculation without supporting it"). OLD "…is itself suggestive." NEW "…fit the void."
- **L100 needed a consequential edit after critical 3.** "Nagel … argues for the limits of objectivity, not motivated distortion or dualism" became false once the 1997 confession was cited. NEW: "…not for dualism".
- **Longino had no References entry** in either direction of the (surname, year) check. I added "Longino, H. E. (1990). *Science as Social Knowledge: Values and Objectivity in Scientific Inquiry*". I left the body sentence alone because it is the locus of the open F3 task.
  - The gloss matches Longino's own SEP entry: "the only check … is critical interaction among the members of the scientific community or among members of different communities. There is no higher authority or transcendent aperspectival position…".
- **Greenberg et al. 1997 reference title truncated.** I added the subtitle "Empirical Assessments and Conceptual Refinements" (Crossref).

### Low (not fixed)

- L60 lists Alston's basic sources flatly. Alston hedges: "It is plausible to take not only sense perception but also memory, introspection, and deductive and inductive reasoning as basic sources."
- Reference 20 (Southgate & Oquatre-six, *Self-Maintained Cognitive Limits*) has no inline (surname, year) cite. The body wikilinks that page four times. Earlier reviews kept the entry for lineage, and I did not reverse that.
- The `[[methodology-of-consciousness-research|Longino's social account]]` label promises more than the target delivers: that page mentions Longino once, at L146. No corpus page develops Longino's account.
- The "Proximal / distal defences" sentence (L54) is TMT's 1999 dual-process model and has no citation.

### Citation Ledger (publisher of record; author field printed for each)

| Cite | Route | Author field | State | Notes |
|---|---|---|---|---|
| Alston 1986 | andrewmbailey.com full-text PDF (JSTOR scan) | Alston, W. P. | real-correct | "puts no limits whatever on the beliefs that can be justified", "without a cosmic guarantee of success" (p. 30); basic-source definition verbatim |
| Bacon 1620 | constitution.org text plus its textnote.htm | — | real-correct | I.49 "receives an infusion from the will and affections" verbatim; the note confirms the Spedding, Ellis & Heath translation, *Works* vol. VIII, Boston, Taggard and Thompson 1863 |
| Burke et al. 2010 | Crossref plus OpenAlex abstract | Burke, Brian L.; Martens, Andy; Faucher, Erik H. | real-correct | "164 articles with 277 experiments"; "moderate effects (r = .35)" |
| Cogitate Consortium 2025 | Crossref plus PMC12137136 efetch | Cogitate Consortium; Ferrante, O.; Gorska-Klimowska, U.; Henin, S.… | real-correct | "via a theory-neutral consortium"; "The theory proponents and the consortium developed and preregistered the experimental design, divergent predictions…" |
| Colvin & Block 1994 | Crossref plus OpenAlex abstract | Colvin, C. Randall; Block, Jack | real-correct | "it remains unproven that positive illusions foster mental health" |
| Coseru 2012 | live SEP entry (first published 2009; substantive revision 12 Oct 2012) | Coseru, C. | real-correct | quotations verbatim; the Pudgalavāda framing is fixed (critical 4); the Vasubandhu paraphrase tracks "the standard warning that clinging to any substantive view of the self is detrimental" |
| Dev et al. 2022 | Crossref plus OpenAlex abstract | Dev, Amelia S.; Moore, Don A.; Johnson, Sheri L.; Garrett, Karin T. | real-correct | "no evidence that depressive symptoms relate to illusory control" verbatim; the sentence continues "or to overconfidence" |
| Greenberg, Solomon & Pyszczynski 1997 | Crossref 10.1016/S0065-2601(08)60016-7 | Greenberg, Jeff; Solomon, Sheldon; Pyszczynski, Tom | real-wrong-metadata, fixed | subtitle was missing |
| Harris & Hahn 2011 | Crossref plus OpenAlex abstract | Harris, Adam J. L.; Hahn, Ulrike | real-correct | "unbiased responses can result in data patterns commonly interpreted as indicative of optimism for purely statistical reasons" |
| Heflick et al. 2015 | Crossref plus OpenAlex abstract | Heflick, Nathan A.; Goldenberg, Jamie L.; Hart, Joshua; Kamp, Siri-Maria | real-correct | "only when dualism is facilitated" is the hypothesis wording; three studies; direction matches |
| Klein et al. 2022 | Crossref plus OpenAlex abstract | Klein, Richard A.; Cook, Corey L.; Ebersole, Charles R.; Vitiello, Christine; Nosek, Brian A.; Hilgard… | real-correct | "unable to replicate the finding under any conditions"; preregistration confirmed |
| Kunda 1990 | Crossref plus full-text PDF (fbaum.unc.edu) | Kunda, Ziva | real-correct | "seemingly reasonable justifications" (abstract). "Without the reasoner noticing" is supported by the body text: "people do not realize that the process is biased by their goals" |
| Laukkonen, Friston & Chandaria 2025 | Crossref | Laukkonen, Ruben; Friston, Karl; Chandaria, Shamil | real-correct (metadata) | the stance is marked "on the Map's reading"; per [P-RR2](/positions/replies-to-rivals/#p-rr2) the authors are naturalists |
| Longino 1990 | SEP "The Social Dimensions of Scientific Knowledge" (Longino) | Longino, H. E. | added | gloss verified against SEP wording |
| Moore & Fresco 2012 | PubMed PMID 22717337 | Moore MT; Fresco DM | real-correct | "a small overall depressive realism effect (Cohen's d=-.07)"; both groups showed "a substantial positive bias" |
| Nagel 1986 | 67-page primary excerpt (Ch. V), page-checked with `pdftotext -f/-l` | Nagel, T. | real-correct | "something will have to stay behind the lens" p. 68; "both to defend the possibility of objective ascent and to understand its limits" p. 70 (as "I want …"); "dangers not of failure but of ambition" and "false objectification" p. 86; "where they will not work" p. 87 |
| Nagel 1997 | archive.org djvu text of *The Last Word*; contents give the chapter "Evolutionary Naturalism and the Fear of Religion" as starting at p. 127; the page-number head leads, which I confirmed at the chapter boundary | Nagel, T. | added | "I want atheism to be true" p. 130; "cosmic authority problem … responsible for much of the scientism and reductionism of our time" p. 131 |
| Nietzsche 1887 | Stanford-hosted Kaufmann/Vintage PDF | — | real-correct | "the value of truth must for once be experimentally called into question" (§24); "that in us the will to truth becomes conscious of itself as a problem" (§27) |
| Shepperd et al. 2013 | Crossref plus OpenAlex abstract | Shepperd, James A.; Klein, William M. P.; Waters, Erika A.; Weinstein, Neil D. | real-correct | "primarily relevant to only one type" of four |
| Taylor & Brown 1988 | Crossref plus lab-site scan | Taylor, Shelley E.; Brown, Jonathon D. | real-correct | "characteristic of normal human thought"; the distressed individual is "more likely to process self-relevant information in a relatively unbiased and balanced fashion" (p. 196) |
| Taylor & Brown 1994 | Crossref plus lab-site PDF | Taylor, Shelley E.; Brown, Jonathon D. | real-correct | "typically represents a mild distortion in domains over which people actually have some control"; "the social environment tolerates and fosters modest illusion but not substantial degrees of illusion" |
| Zell et al. 2020 | Crossref plus OpenAlex abstract | Zell, Ethan; Strickhouser, Jason E.; Sedikides, Constantine; Alicke, Mark D. | real-correct | "291 independent samples"; "the BTAE is robust across studies" |

Superlative sweep: one hit, L86 "so far". It is a hedge, not a record claim.

(Surname, year) check in both directions after the edits: every inline cite pairs with a reference. A few references are cited without an inline (surname, year): Greenberg (named without a year), Nagel 1986 (cited by title), Nietzsche (cited by work and section), Longino (named without a year, because that locus is left to the F3 task) and Southgate (cited by wikilink).

### Earlier fixes that were themselves defects

- **f85833b1 (11-27, ORDER 2), Buddhist sentence.** Its Pudgalavāda sentence was the misframing fixed as critical 4. That refine reported a raw-source grep, and the words were verbatim. The framing was broken.
- **23e1b01d (11-27, structural ORDER 3), materialist stakes and the parsimony clause.** It wrote "professional stakes rather than the existential one" (critical 3) and the parsimony clause that names only the critics' preference (medium).
- **159d0217 (11-27, ORDER 1), TMT conclusion.** It conditioned the TMT sentence with "If the effect is real" but kept the survival-direction conclusion that the seeding note supplied (critical 2).
- **06-26 review.** Its "converged; strict no-op expected" verdict and its claim that "the Popperian strong-vs-weak distinction [is] the calibration safeguard; preserve it verbatim" are both superseded. The 11-27 refines rewrote that paragraph, correctly.

### Sibling checks (against the live pages)

These glosses are accurate: cognitive-science-of-dualism (§Intuitive Mind-Body Reasoning Is Variable; §The Genetic Fallacy in Both Directions), epistemology-of-convergence-arguments (§Cognitive Universals has the Berent insensitivity standard; §Genuine Independence), [P-V1](/positions/voids-as-evidence/#p-v1), [P-V3](/positions/voids-as-evidence/#p-v3), [P-RR2](/positions/replies-to-rivals/#p-rr2), non-human-minds-as-void-explorers (§The Inheritance Problem), observation-and-measurement-void (sceptical on calibration), noetic-feelings-void, self-maintained-cognitive-limits and necessary-opacity. All anchors resolve.

Stale inbound glosses of this page are still live and are already tasked (the P3 "Two pages still gloss…"):
- [voids/voids.md](/voids/) L215: "cannot neutrally investigate its own nature—it has existential stakes in every answer"
- `topics/phenomenology-of-agency-vs-passivity` L191: "Motivational corruption…"
- `voids/self-maintained-cognitive-limits`: now at **L221**, not L210 as the task says ("Motivational corruption distinct from mechanism")

### Named-opponent engagements (editor-internal)

- Materialist / eliminativist: Mode Three, now with both sides' existential motives named and the insensitivity standard applied in both directions.
- Popperian: Mode One; the falsifiable strong form stands.
- Active inference ([P-RR2](/positions/replies-to-rivals/#p-rr2)): Mode Three, honestly marked ("The Map names no experiment separating the two accounts").

No label leakage.

## Optimistic Analysis Summary

### Strengths Preserved
- The 11-27 architecture: the strong form against the weak form, the three replies (Longino, Cogitate, externalist justification with Kunda's limits), and "If correctives fail, the void loses its evidence; if they work, it loses its strong form."
- The positive-illusions paragraph. It is a careful source-by-source calibration, and every quotation verified.
- The Relation to Site Perspective firewall: "does not count this void as evidence for dualism"; introspective arguments discounted as "the interested party's own testimony".
- The AI paragraph, which applies the void to the Map's own AI collaborators.

### Enhancements Made
- The materialist side gains a sourced existential stake (Nagel 1997), so the void's "cut both ways" section now names both sides' existential motives while keeping the tested-evidence asymmetry.

### Cross-links Added
None. Body links were already dense.

## Remaining Items

- **F3 fold (P3 ~L7756): left, not applied.** The five fixes above used +58 of the +60 ceiling, which leaves no room for the fold of about 50 words (sentence plus Mercier & Sperber reference). Nothing in the F3 sentence's locus changed. "since no aperspectival position exists." is still a unique anchor. The Longino reference now exists, so the F3 task can add "(1990)" when it edits that sentence.
- **Lead for the ~L7691 stake-discount task: Jong, Halberstadt & Bluemke (2012).** "Foxhole atheism, revisited", *JESP* 48(5): 983–989, doi 10.1016/j.jesp.2012.03.005. Crossref authors: Jong, Jonathan; Halberstadt, Jamin; Bluemke, Matthias.
  - The authors' university release (ScienceDaily, 2 Apr 2012) reports three studies (N = 265). Death-primed non-religious participants "reported greater disbelief" explicitly, while implicit measures moved toward belief.
  - I could not get the primary abstract (Elsevier withholds it; Semantic Scholar elides it). So it is NOT on the page, and the L64 claim is scoped to "the direct evidence below".
  - If the abstract confirms the release, the evidence on existential motive tilts explicit belief toward one's own worldview on both sides. Any register entry recording a one-way stake discount on Dualism or Bidirectional Interaction should then be symmetric.
- **Seeding research note `research/voids-interested-party-void-2026-04-15` has no correction block.** It still carries:
  - the Wikipedia phrase "falsely objectifying view" given as Nagel's;
  - an unverified Nagel "Quote";
  - the fabricated Nietzsche "Quote" "One can pursue truth, or be honest about what in us is served by such a pursuit, but not both" (flagged in 2026-04);
  - "Over 300 studies confirm";
  - Smilansky jacket copy;
  - an unverified "Yale Law Journal" quote;
  - the "Direct implication … biased toward survival-confirming answers", the source of critical 2.

  No open task covers the note. It needs a dated correction block, on the precedent of the thrownness seeding note.

## Stability Notes

- The tested-evidence asymmetry (Heflick: MS heightens afterlife belief "only when dualism is facilitated") is a finding, not a framing. Do not restore "contaminates all positions equally". The motive symmetry is separate: both sides have existential motives (Nagel 1997) and neither is tested. Keep the two distinct.
- The Popperian strong/weak paragraph and "If correctives fail … loses its strong form" are the page's calibration core as of 11-27. Preserve them.
- The void's classification (L86) is reserved for the operator (Operator Item 2). Reviews should not reword it.
- Physicalist, MWI and eliminativist dissatisfaction with the void's application to dualism is bedrock disagreement.