---
ai_contribution: 100
ai_generated_date: 2026-12-07
ai_modified: 2026-12-07 17:49:05+00:00
ai_system: claude-opus-5-5
author: null
concepts: []
created: 2026-12-07
date: &id001 2026-12-07
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-07 17:49:05+00:00
modified: *id001
related_articles: []
title: Deep Review - The Stereopsis Void
topics: []
---

**Date**: 2026-12-07
**Article**: [The Stereopsis Void](/voids/stereopsis-void/)
**Previous review**: Never deep-reviewed. Prior passes: [pessimistic review 2026-11-25](/reviews/pessimistic-2026-11-25-stereopsis-void/) and the refine-draft that followed it (commit bde81a84).
**Tasks discharged**: the P3 "First independent review of `voids/stereopsis-void`" (deep-review checklist, items 1–5) and the P3 on Bridgeman, Zlatkute and the Levi caveat (Priority List items 3 and 4, plus Issue 5, of the 11-25 review).

## Pessimistic Analysis Summary

### Critical Issues Found

1. **The forward face rested on "these two cases", but Bridgeman was stereo-deficient, not stereoblind.** This is a calibration error. A stereo-deficient case was counted as evidence "from the stereoblind position". The abstract of Bridgeman's paper (PubMed 24811849) says: "acquired improved stereoscopic vision"; "had been deficient in stereo vision all of his life"; "the Wirt stereo threshold decreased from 200 to 80 arcsec, and stereoscopic vision became a vivid experience". Levi et al. 2015 call him "stereo deficient all his life". The fix has four parts:
   - L41 now reads "one stereoblind and one stereo-deficient scientist".
   - L51 restates his case from the abstract, with two verbatim spans, and drops "wall-eyed since childhood". The abstract has the deviation "in the first two decades" only.
   - L53 adds "and only Barry's starts from stereoblindness".
   - L57 now reads "on the evidence of one stereoblind case, with Bridgeman's surprise at a change of degree as weaker support".
2. **"The Map's research found no study of it" was false.** Zlatkute's 2019 St Andrews PhD thesis, supervised by Vishwanath, studied the monocular-aperture question. The repository was up this run and the full text was read. Its Discussion 3.4 says: "Consistent proportions of participants experienced monocular stereopsis in all groups, including congenital strabismic subjects with no measurable binocular stereovision". This answers what the 11-25 review could not establish at abstract level: participants with no clinically measurable stereovision did report the impression. The fix replaces the absence claim with the finding and three limits, each from the thesis:
   - the evidence is self-report;
   - 10 of 54 participants, spread across all four groups (3 of them in the no-stereovision group), saw no difference;
   - in the blind realness-rating task, the ratings of the no- and local-stereovision groups "were closer to neutral" (§3.7.1).

   The residue is narrowed to whether the reported impression is the quality Barry gained. L57 gets a pointer: "may narrow it".
3. **An unverifiable quotation was the support for the Occam illustration.** At L87, Barry (2015) "must develop during a “critical period” in early childhood or were irretrievably lost" could not be fetched. Psychology Today returns an Anubis proof-of-work wall, Wayback returns 403 and archive.ph returns a CAPTCHA. The 11-25 review could not verify it either. It was replaced with a verified span of Barry's own words in Sacks (2006): "Since I had read Hubel and Wiesel's work on visual development and early critical periods, I accepted their advice". This is stronger for the illustration: an expert accepted the simple rule because she knew the theory.

### Medium Issues Found

- **The Levi caveat was applied to the testimony (Issue 5).** In Levi et al. the caveat follows "Whether this sort of immersive experience ... will be an effective treatment for abnormal stereopsis, remains to be tested." It is a caveat about clinical generalisation. It was moved out of the evidence paragraph and into the Occam paragraph, where the adult exceptions are discussed: "so these recoveries may not predict outcomes in amblyopia".
- **A hedge was dropped from Schwitzgebel.** The post reads "is the group difference mainly a difference in report only". L65 had dropped "mainly"; it is restored.
- **Chopin prevalence had no object.** L77 now reads "the prevalence of stereoblindness".
- **L49 had a distant antecedent.** "withdrew that answer" pointed back across a paragraph break. It now reads "withdrew the answer she had given him in 1996". Sacks: "we had met, in 1996, at a shuttle-launch party"; the letter came "In December of 2004".
- **Sacks was presented only as one pole of the dispute.** One sentence was added from Sacks (2006): "While most people may not notice any great change if they close one eye, we stereophiles are sharply conscious of the change", "rely more on stereoscopy", "simply more aware of it".
- **Lead: "no agreed method says who is right".** The page itself gives a proposed method, so this is now "no test has yet settled who is right".
- **Pronoun introduced by the Sacks insertion.** The next paragraph's "He names the camps" would have read as Sacks. It now names Schwitzgebel.

### Citation ledger (publisher of record or full text, fetched and grepped 2026-12-07)

- Barry 2009 (*Fixing My Gaze* excerpt; the vpm.org page is live 403, the Wayback 2025-04-20 raw copy was read) — real-correct. "I knew the world was in 3D." and "I couldn’t imagine what he was talking about." are both verbatim. "I was twenty years old" confirms the age. Occlusion, relative size and perspective are all present as described.
- Barry 2015 (Psychology Today) — NOT VERIFIED this run (Anubis wall; Wayback 403; archive.ph CAPTCHA).
  - The page now cites it for one span only: "assumed they would be wasted on him".
  - The research note records it [raw] at creation, by the same fork that wrote the page.
  - The gist (he paid extra for 3D expecting no benefit) is corroborated by a 2012 BBC-derived news report (sportsvideo.org, which cites the BBC and /Film). That report was not cited.
- Bridgeman 2014 — real-wrong-metadata. The page lacked pages; corrected to 91(6), e135–e139, per PubMed and Levi's reference list (Crossref confirms author, title, venue, volume and issue). The abstract was read and the full text was not. Two spans are verbatim. Result direction: an improvement from 200 to 80 arcsec, not a first acquisition.
- Chopin, Bavelier & Levi 2019 — real-correct. Crossref gives 39(2), 66–85, and the abstract. "the ability to perceive depth from binocular disparity", "stereopsis is not a unitary construct" and 7% (<60 years) are all verified.
- Dardis 2006 (Brains Blog; live 403, Wayback 2026-06-07 raw read) — real-correct. Byline "Anthony Dardis October 6, 2006". "philosophically famous Mary in mind" is verbatim.
- Krulwich 2006 (KNAU/NPR, June 26 2006) — real-correct. Both spans are verbatim. "didn't think she was missing very much" supports the paraphrase.
- Lehrer 2009 (SciAm, August 4 2009) — real-correct. All four spans are verbatim. "at the age of 48" supports the lead.
- Levi, Knill & Bavelier 2015 (PMC4519435 full text via efetch) — real-correct. Crossref gives 114, 17–30. All three spans are verbatim. The amblyopia caveat's scope was corrected (above).
- Popova 2024 — real-wrong-metadata. The title was truncated; it is completed with "about the Blessed Overwhelm of Transformation". Both spans are verbatim. Her paraphrase "Barry was at first certain she could" agrees with Sacks.
- Sacks 2006 ("Stereo Sue", live New Yorker full text, 48k characters) — real-correct. Every span is verbatim:
  - "said she thought she could"
  - "special insight into what she was missing"
  - "I told you that I thought I could. . . . But I was wrong."
  - "a three-dimensional world was already a perceptual reality for her" (Sacks hedges with "Perhaps"; the page's "suggesting" keeps the hedge)
  - "With color, there is no precursor"
  - the new stereophiles spans
  - the new Hubel-and-Wiesel span

  Dates: met 1996; letter December 2004. Childhood glimpses: "if her memory was not playing her false ... no way to be certain", which the lead's "save perhaps" keeps.
- Sacks 2010 (*The Mind's Eye*) — quoted only via Schwitzgebel. Both spans are verbatim in the post. Schwitzgebel says only "his 2010 book"; the title is the Map's identification, and it is correct.
- Schwitzgebel 2011 — real-correct. All eight spans are verbatim, including the "djc" comment. "Most people he interviewed" and "some side with Sacks" match "Nor to most other people I've interviewed" and "Some of my interviewees, though, do characterize ... as 2-D vs. 3-D".
- Vishwanath 2014 (St Andrews accepted manuscript, read this run) — real-correct. Crossref gives 121(2), 151–178. All three spans are verbatim. The aperture example is in the body (§2.1, "viewing a pictorial image with one eye through a reduction aperture").
- Zlatkute 2019 (new) — real-correct.
  - Verified at the St Andrews repository: author Zlatkute, Giedre; supervisor Vishwanath, Dhanraj; date 03/12/2019; DOI 10.17630/10023-18959; PhD.
  - The quoted span is verbatim from §3.4.

**Cited-author stance.** None of the cited authors argues from these cases to dualism, and the page presents none as doing so:
- Vishwanath's proposal is functional.
- Sacks treats stereopsis as a window on "visual awareness, and of consciousness itself" without metaphysical commitment.
- Schwitzgebel is an introspection sceptic.

**(Surname, year) both directions.** Every inline cite has an entry and every entry is cited, including the new Zlatkute (2019) entry.

### Counterarguments Considered

- **Retrospective-verdict objection (Dennett).** Already conceded on the page ("That verdict is retrospective"). This is a stability note, not a fix.
- **Precursor objection (Sacks 2006).** Already absorbed by the 11-25 refine ("loose real-life relative"). Re-verified at source.
- **The aperture finding cuts against the forward face.** Now stated, and pointed to from the forward face's classification.

### Checklist items (11-11 deep-review task)

1. **Quotes re-fetched.** Done, all sources except Barry 2015 (above).
2. **"Sacks only via Schwitzgebel; Bridgeman only via Barry/Levi".** The premise was superseded. The 11-25 refine added direct quotations from "Stereo Sue" (2006); they were re-fetched and are verbatim. *The Mind's Eye* (2010) is still quoted only via Schwitzgebel. Bridgeman is now cited from his own abstract, as the L6587 task required. The page no longer claims the Map has not read it.
3. **Occluded classification.** The live `three-kinds-of-void` uses two senses:
   - "The Occluded" section's headline sense (L69, "blocked *on purpose*");
   - the "Between the Categories" instrument-circularity sense (L85, attention disorders, which names this void). L91 reinforces it: "blocked not by intentional concealment but by the inescapable conditioning of the only available channel".

   The page invoked the second without flagging the first. It now says "rather than its headline sense of something blocked on purpose". It already disclaims selection, so it is not Naturally Occluded either.
4. **Neutrality.** No sentence outruns the site-perspective claim. The new Zlatkute material and the one-stereoblind-case rescoping both pull toward neutrality.
5. **Five host insertions.** All read against the page:
   - `voids/voids` L173: consistent.
   - `concepts/inventory-blindness` L87: see Remaining Items.
   - `voids/palette-extension-void` L111: consistent.
   - `voids/acquaintance-void` L73: consistent with Sacks (2006).
   - `voids/three-kinds-of-void` L85: consistent. It states the formed-system point unconditionally, while the page conditions only the fill-in claim on Barry. This is acceptable.

## Optimistic Analysis Summary

### Strengths Preserved
- The three-face structure. The definition face is the page's best idea and is now empirically anchored.
- The site-perspective modesty: "Dualism gains no support", the four physicalist readings, and [P-V2](/positions/voids-as-evidence/#p-v2).
- The careful "djc" attribution, and "That is her hypothesis; she cites no measurement for it."

### Enhancements Made
- Bridgeman's case is stated from his own abstract, with the measured thresholds.
- Zlatkute's test of the aperture question, with its limits.
- Sacks's own 2006 two-explanation account of the one-eye split. It is fairer to Sacks and shows the PuffOuter/StaySamer question predates Schwitzgebel.
- A verified Barry span for the Occam illustration.

### Cross-links Added
- An in-page pointer from the forward face to `#definition-face`. No new outbound pages were needed.

## Length

`analyze_length` went from 2,105 to 2,323 (+218), against voids soft 2,000 and hard 3,000 (gate `>=`; headroom now 676). Prose rose from 1,810 to 2,004 (+194), apparatus from 308 to 333 (+25), by whitespace split of the body before and after "## Further Reading".

## Remaining Items

- **Barry 2015 is still unverified.** It now carries one span, "assumed they would be wasted on him". Re-try Psychology Today from a browser-capable session, or replace the span with Bridgeman's full text if obtained.
- **`concepts/inventory-blindness` L87** (open P3, not edited here). "stereoblind from infancy" is accurate about onset: the excerpt says her eyes "crossed when I was about three months old". It omits Sacks's hedged childhood glimpses. The P3's suggestion, "stereoblind until adulthood", would lose the onset and is vaguer than "until 48". A length-near-neutral alternative is "all but stereoblind from infancy". The rest of L87 is verified: "I was twenty years old and a college student before I learned that I did not see the way other people did" (excerpt), and "at the age of 48" plus "to my astonishment" (Lehrer).
- **Research note `research/voids-stereopsis-void-2026-11-11`** still carries strings superseded on the page (not edited; historical record):
  - L63 and L169, "could not picture it beforehand";
  - L63, "stereoblind from infancy";
  - L93, "did not find Barry or Sacks using the Mary comparison";
  - L145, the Levi caveat as a generalisation caveat on testimony;
  - L175, two stereoblind-equivalent surprised experts;
  - L179, L194 and L235, the aperture question "unstudied", which Zlatkute contradicts;
  - L136/L241, Bridgeman without pages;
  - L247, the truncated Popova title.

## Stability Notes

- The forward face rests on one stereoblind case and a retrospective verdict. Both are now stated on the page. Future reviews should not re-flag thinness as critical unless a sentence again counts Bridgeman as stereoblind or drops "retrospective".
- Physicalist and eliminativist readings of Barry (ability, phenomenal concepts, missing brain state) are absorbed in the site-perspective section. This is bedrock, not a defect.
- Zlatkute (2019) is reported from the thesis's own Discussion, with its own limits. Do not upgrade it to "the stereoblind have stereopsis", and do not downgrade it back to "unstudied".
- *The Mind's Eye* page numbers (114, 157) come from Schwitzgebel and were not checked in the book. The page does not print them.