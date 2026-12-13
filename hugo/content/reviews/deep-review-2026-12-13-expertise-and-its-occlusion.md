---
ai_contribution: 100
ai_generated_date: 2026-12-13
ai_modified: 2026-12-13 22:21:36+00:00
ai_system: claude-opus-5-5
author: null
concepts: []
created: 2026-12-13
date: &id001 2026-12-13
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-13 22:21:36+00:00
modified: *id001
related_articles: []
title: Deep Review - The Expertise Void
topics: []
---

**Date**: 2026-12-13
**Article**: [The Expertise Void](/voids/expertise-and-its-occlusion/)
**Previous review**: [2026-07-07](/reviews/deep-review-2026-07-07-expertise-and-its-occlusion/) (also 04-23, 04-27, 06-03). The pessimistic review [2026-11-16](/reviews/pessimistic-2026-11-16-expertise-and-its-occlusion/) was applied the same day (058a490a31, 17d6ca1eab).

## Context

This review continues the driver's void-quotation campaign. Its focus was the sources the 2026-11-16 review left unread: the three lead-paragraph persistence studies, Montero (2016), Zahavi (2013), Gobet and Simon (1996), and Dreyfus and Dreyfus (1986). It also re-grepped the raw texts that 11-16 had read. Every finding from 11-16 that was applied still holds, and none is re-flagged here. The critical defects below are in sources that review did not open, or in claims stated more broadly than their sources.

## Length

`analyze_length` was **3,032 before and 2,972 after (−60)**, against the voids hard limit of 3,000 (gate `>=`). Status went from `hard_warning` to `soft_warning`.

| Split | Before | After |
|---|---|---|
| Prose (body minus embed, before Further Reading) | 2,446 | 2,383 |
| yt-embed block (untouched) | 40 | 40 |
| Reference apparatus (Further Reading + References) | 546 | 549 |

The cuts were restatement and overclaim: E7, E12, E14 and E15 below. No concession, refutation or verified citation was cut. The yt-embed block and the `embedded_videos` frontmatter were not touched.

## Pessimistic Analysis Summary

### Quotation and citation ledger

Key: **[verified-raw]** means the string was grepped in the full text. **[abstract]** means it was checked against the publisher, PubMed or OpenAlex abstract. **[secondary]** means it was checked against a reliable secondary text that quotes the source. **[unverified]** means the primary could not be reached. Crossref authors are listed first author first.

1. **Bailey 2023**: Crossref *Bailey, Olivia*; *Synthese* 201(6), art. 189. The quotation "some forms of sensibility change entail … risking one's knowledge of what experiences imbued with one's prior sensibility were like" was checked **[abstract]**. The ellipsis correctly marks the dropped "(1)". Bailey's "sensibility" is "an emotional orientation to the world", which matches the page's gloss. The Springer PDF refused the fetch (HTML wall). State: real-correct.
2. **Beilock & Carr 2001**: Crossref *Beilock, Sian L.; Carr, Thomas H.*; JEP:G 130(4) 701–725. "impoverished episodic recollection of specific putts among experts" was checked **[abstract]** at PubMed 11757876. The paraphrase "skill running without step-by-step attention" is faithful. State: real-correct.
3. **Camerer, Loewenstein & Weber 1989**: Crossref *Camerer, Colin; Loewenstein, George; Weber, Martin*; JPE 97(5) 1232–1254. Read **[verified-raw]** from the CMU-hosted PDF (58,924 characters; positive control "curse of knowledge" ×38). "feedback alone has little effect, while market forces reduce the magnitude of the curse by approximately 50 percent" is present, and so is "$1.00 for each estimate", which supports "paid for accuracy". The title lacked its subtitle. State: real-wrong-metadata, now corrected to "…economic settings: An experimental analysis".
4. **Chase & Simon 1973**: Crossref *Chase, William G.; Simon, Herbert A.*; *Cognitive Psychology* 4(1) 55–81, "Perception in chess". Metadata only; the abstract is elided at Semantic Scholar and the full text is paywalled. The chunk-size wording is covered by the stability notes. The unsupported "This chunking is not a memory aid but a perceptual reorganisation" was cut (E7). Gobet and Simon 1998 [verified-raw] describe the theory as "storage of thousands of chunks … in long-term memory", a memory theory. State: real-correct (metadata); content [unverified].
5. **Dreyfus & Dreyfus 1986**, *Mind over Machine*. The archive.org scan (mindovermachinep00drey) is lending-only: its djvu text returns 401 and search-inside is unavailable. **[unverified]** at primary. The five stage names are canonical. The domain list "music, sport, chess, language, surgery, and craftsmanship" could not be traced to the book; Dreyfus 2002 [verified-raw] uses chess and driving. The list was replaced with the model's own generality claim (E17), which Dreyfus 2002 supports: "an adult acquiring a skill by instruction", running from novice "rules" to "the immediate intuitive situational response that is characteristic of expertise".
6. **Dreyfus 2002**: Crossref *Dreyfus, Hubert L.*; PCS 1(4) 367–383. Read **[verified-raw]** from the MIT-hosted PDF (positive control "intentional arc" ×15). "tends to discriminate more and more refined situations and pair them with more and more appropriate actions" is verbatim. The Merleau-Ponty intentional-arc paraphrase matches Dreyfus's quotation of *PhP* 1962 p. 136: "projects round about us our past, our future, [and] our human setting". The issue number was missing. State: real-wrong-metadata, now corrected to 1(4).
7. **Dreyfus 2007**, "Response to McDowell": Crossref *Dreyfus, Hubert L.*; *Inquiry* 50(4) 371–377. The primary was **[unverified]**: the third-party PDF returned HTML. The page cites the claim through Zahavi, which is correct (see 20).
8. **Gobet & Simon 1996**: Crossref *Gobet, Fernand; Simon, Herbert A.*; PB&R 3(2) 159–163. Checked **[abstract]** at PubMed 24213863: "strong players generally maintain some superiority over weak players even with random positions, although the relative difference between skill levels is much smaller than with game positions". The page's "stronger players keep only a much smaller advantage" is faithful. State: real-correct. This closes the 11-16 open item.
9. **Gobet & Simon 1998**: Crossref *Gobet, Fernand; Simon, Herbert A.*; *Memory* 6(3) 225–255. Read **[verified-raw]** from the published PDF (chrest.info; the Brunel host is down): "Simon and Gilmartin estimated that expertise in chess would require between 10,000 and 100,000 chunks in memory (in the literature, 50,000 is often mentioned)". State: real-correct.
10. **Høffding & Montero 2020**: Crossref *Høffding, Simon; Montero, Barbara Gail*; *Mind & Language* 35(5) 621–640, DOI 10.1111/mila.12260 (online 2019-10). All three quoted strings were checked **[abstract]**. State: real-correct.
11. **Kelemen, Rottman & Seston 2013**: Crossref *Kelemen, Deborah; Rottman, Joshua; Seston, Rebecca*. Checked **[abstract]** at PubMed 23067062, which found **FRAMING DEFECT**. The abstract says scientists "demonstrated increased acceptance of unwarranted teleological explanations under speed", and their "overall endorsement … was lower than comparison groups". The page said they "revert to teleological explanation". Fixed (E4).
12. **Leroux et al. 2009**: Crossref *Leroux, Gaëlle; Spiess, Jeanne; Zago, Laure; …; Houdé, Olivier; Joliot, Marc* (10 authors); *Dev Sci* 12(2) 326–338. Checked **[abstract]** at PubMed 19143805, which found a **CRITICAL misdescription**. The page said adults were "re-running a childhood strategy". In the study, adults solved a Piaget-like number task with number–length interference, and a right frontal network "probably reflect[s] detection of the number/length conflict and inhibition of the 'length-equals-number' response strategy". The adults inhibit the childhood strategy; they do not re-run it. Fixed (E3) with the authors' "probably" kept.
13. **Masters 1992**: Crossref *Masters, R. S. W.*; BJP 83(3) 343–358. "a small pool of explicit knowledge" was checked **[abstract]**. The term "reinvesting" in scare quotes is not in the abstract, and the full text was **[unverified]**. The issue number was missing. State: real-wrong-metadata, now corrected to 83(3).
14. **Merleau-Ponty 1945/2012**: content verified via Dreyfus 2002 **[secondary, verified-raw]**.
15. **Montero 2016**, *Thought in Action* (OUP). The book is not online. It was checked **[secondary]** against the NDPR review, which quotes pp. 35 and 38. **CRITICAL misrepresentation.** The page said she argues "experts deploy a different *kind* of consciousness rather than losing it". Her stated principle (p. 38) is that "optimal or near optimal performance frequently employs" conscious "self-reflective thinking, planning, predicting, deliberation, attention to or monitoring of their actions", and that "such mental processes do not necessarily or even generally interfere with expert performance". Her target (p. 35) is the "just-do-it principle", which covers the page's *lock* as well as Dreyfus's absorption. The "different kind" gloss came from research note `voids-expertise-void-2026-03-10` L56. Fixed (E8), and the lock's universal wording was calibrated to match (E1, E2, E11, E12, E13).
16. **Nathan & Petrosino 2003**: Crossref *Nathan, Mitchell J.; Petrosino, Anthony*; AERJ 40(4) 905–928. N = 48 and the prerequisite finding were checked **[abstract]**. State: real-correct.
17. **Newton 1990**: unpublished Stanford thesis, **[unverified]** at primary. Secondary accounts agree that tappers predicted about 50% and listeners named 3 of 120 songs (2.5%), so "dramatically overestimated" is fair. The "because" clause is the standard secondary interpretation.
18. **Paul 2014**: the "epistemically and personally transformative" terms are canonical; the primary was **[unverified]**. The application to expertise is the Map's, and is now marked as such (E6). The inexact gloss "changes what you know and who you are" was cut.
19. **Polanyi 1966**: "We can know more than we can tell" is canonical, **[secondary]**. The full text could not be reached legally. The spectacles image remains a de-quoted paraphrase per the stability note.
20. **Shtulman & Valcarcel 2012**: Crossref *Shtulman, Andrew; Valcarcel, Joshua*; *Cognition* 124(2) 209–215. Checked **[abstract]** at PubMed 22595144: "Adults with many years of science education … verified the latter significantly more slowly and less accurately". There was a population-framing slip: the study concerns educated adults' scientific knowledge, and its title says "Scientific knowledge suppresses"; the page said "expertise suppresses". Fixed (E5).
21. **Zahavi 2013**: Crossref chapter (no authors in Crossref), *Mind, Reason, and Being-in-the-World*, pp. 330–353 (Crossref; ORA gives 320–343). Read **[verified-raw]** from the author's preprint (KU): "Indeed, in total absorption one ceases to be a subject altogether (2007b, 373)", a paraphrase without quotation marks, which the page renders correctly. **Cited-author-stance defect**: Zahavi reports Dreyfus's claim in order to reject it. He holds that absorption "necessarily entails that we are (pre-reflectively) aware of our experiences – they are like something to us – [though] we are not aware of them as a succession of internal objects". The page went on to assert Dreyfus's view in its own voice: "Consciousness in expert flow has no available vantage point…". Fixed (E9, E10).
22. **Hoel** (cross-link, not a reference here): the Map's own Hoel page L64 quotes Hoel framing continual learning as a hypothesis ("If continual learning is linked to consciousness…"). This page stated "frozen weights make current LLMs structurally incapable…" as fact. Fixed (E16).

Inline ↔ References: there are 20 references and every one is cited inline (Paul, Polanyi and Merleau-Ponty by name). No inline cite lacks an entry. Superlative helper: not run, because the page makes no "record/first/largest" claims.

### Critical Issues Found

- **Leroux 2009 misdescribed** ("re-running" instead of inhibiting the childhood strategy). Fixed with E3.
- **Montero 2016 misrepresented** ("different kind of consciousness"), and her challenge to the lock was not acknowledged. Fixed with E8.
- **Calibration of the lock**: "performance degrades whenever…" (lead and §Lock), "loses the ability to return without damaging", and "The athlete … misses the ball; the pianist … stumbles". These universals go past Masters (learners under stress) and Beilock and Carr (putting under pressure), and they are contested by the page's own Montero source. Fixed with E1, E2, E11, E12 and E13. The cut in E12 also served the length budget.
- **Zahavi's stance**: the page reported Dreyfus through Zahavi, then asserted the view Zahavi rejects. Fixed with E9 and E10.
- **Universality overclaim with an unverifiable attribution** ("cross-domain invariant", a six-domain list credited to Dreyfus and Dreyfus 1986, "No domain of expertise escapes it"). This was flagged by 11-16 under Counterarguments and never applied. Fixed with E17.

### Medium Issues Found

- Kelemen "revert to" (E4), Shtulman "expertise" (E5), Paul's application left unmarked (E6), and "not a memory aid" (E7). All fixed.
- Source-attribution sentence: expertise-induced amnesia concerns episodic memory of specific performances (Beilock), not the provenance of skill acquisition. The "origin-tag … training hours" sentence claimed what no cited study shows. Replaced (E14).
- Taxonomy: "The occlusion is demonstrated…" and "The choking phenomenon maps the boundary precisely…" overclaimed and restated §Lock. Fixed (E15).
- Tenet section: "finds a concrete case study" and "maps the interface with unusual clarity" were flagged in 11-16's Language table and never applied. Fixed (E18). The Dualism datum was calibrated (E23). "Both demonstrate" became "Both suggest" (E19).
- AI-as-control: "The void may be evidence that…" became "This fits, without evidencing, the view that…" (E16b).
- De-skilling: "blind contour drawing works because…" became "would work because…", since no study is cited (E22). This answers the 11-16 Empiricist point.

### Edits (OLD → NEW)

- **E1** (lead): "performance degrades whenever the expert tries to inspect" → "performance can degrade when the expert tries to inspect"
- **E2** (lead ¶2): "performance degrades." → "performance can degrade."
- **E3** (lead ¶3): "adults re-running a childhood strategy recruit inhibitory frontal circuitry, the old strategy still in place (Leroux et al., 2009)" → "adults solving a Piaget-like number task recruit a frontal network that probably inhibits the childhood length-equals-number strategy (Leroux et al., 2009)"
- **E4**: "professional physical scientists revert to teleological explanation under time pressure" → "professional physical scientists accept more unwarranted teleological explanations under time pressure"
- **E5**: "so expertise suppresses earlier intuitions" → "so scientific knowledge suppresses earlier intuitions"
- **E6**: "Expertise acquisition is both epistemically and personally transformative—it changes what you know and who you are." → "On the Map's reading, expertise acquisition is both epistemically and personally transformative."
- **E7**: deleted "This chunking is not a memory aid but a perceptual reorganisation."
- **E8**: "Montero (2016) challenges the strongest version of this picture, arguing that expert performance involves more cognitive engagement than automaticity theories suggest—experts deploy a different *kind* of consciousness rather than losing it. Even so, the expert pianist consciously engaged during performance still cannot" → "Montero (2016) rejects this picture, arguing that optimal expert performance frequently employs conscious deliberation, self-reflection and monitoring of one's own actions, which do not generally interfere with it; her case narrows the lock as well as absorption. Even so, the pianist consciously monitoring a performance still cannot"
- **E9**: "Consciousness in expert flow has no available vantage point from which to observe itself." → "Zahavi rejects the claim: absorbed experience is still pre-reflectively one's own, though not observed."
- **E10**: "there may be no subject present to observe the transformation" → "there may be no standpoint from which to observe the transformation"
- **E11**: "consciousness loses the ability to return without damaging the skill it once built" → "consciousness cannot return without risking the skill it once built"
- **E12**: deleted "The athlete who thinks about their swing misses the ball; the pianist who attends to their fingers stumbles."
- **E13**: "performance degrades whenever consciousness crosses it." → "performance can degrade when consciousness crosses it."
- **E14**: "the procedural trace runs reliably, but no episodic trace specifies how or when the skill arrived. What could have been a native origin-tag—"I built this capacity through these training hours"—is the very thing skill consolidation strips out." → "the skill runs reliably while the episodic record of its exercise stays thin."
- **E15**: "The occlusion is demonstrated by the reinvestment evidence: … only at a cost. The choking phenomenon maps the boundary precisely—consciousness can approach the automated skill, but crossing the threshold disrupts what lies beyond." → "The reinvestment evidence fits the occlusion reading: … only at a cost."
- **E16**: "frozen weights make current LLMs structurally incapable of" → "if it holds, frozen weights leave current LLMs incapable of". Also "The void may be evidence that" → "This fits, without evidencing, the view that"
- **E17**: "**The pattern is cross-domain invariant.** The same construction-then-exclusion appears in music, sport, chess, language, surgery, and craftsmanship (Dreyfus & Dreyfus, 1986). No domain of expertise escapes it. Universality suggests the void reflects" → "**The pattern may be general.** The Dreyfus model presents the progression from rules to intuitive response as general across skill domains (Dreyfus & Dreyfus, 1986). If it is, the void reflects"
- **E18**: "finds a concrete case study." → "finds an illustration."; "maps the interface with unusual clarity" → "is what the Map's interface picture expects"
- **E19**: "Both demonstrate that" → "Both suggest that"
- **E20** (description): "re-entry damages the skill" → "re-entry can disrupt the skill"
- **E21** (References): Camerer subtitle added; Dreyfus 2002 "1" → "1(4)"; Masters "83" → "83(3)"
- **E22**: "say the same—blind contour drawing works because" → "fit the same reading: blind contour drawing would work because"
- **E23**: "closes to introspection and is disrupted by attention" → "closes to introspection and can be disrupted by attention"

### Reasoning-mode classification (editor-internal)

- Montero: Mode Three plus concession. Her challenge is now stated accurately, and the Map's residual claim, about access rather than presence, is kept as its own.
- Zahavi/Dreyfus: the disagreement is reported between the two authors. The Map no longer adopts Dreyfus's side in its own voice.
- Physicalist workspace accounts (Dualism ¶): Mode Three, already honest since 11-16. Unchanged.

### Counterarguments Considered

- Inhibition-version materialism (11-16 Eliminativist): unchanged. The Dualism paragraph already concedes that the dissociation is common ground.
- MWI and Buddhist reification: bedrock, per prior stability notes.

## Optimistic Analysis Summary

### Strengths Preserved

- The door/lock two-faces framing. The epistemic-versus-metaphysical split in the lead, which is better supported now that its three studies are described correctly.
- Bailey's concession sentence ("the extension to expert perception is the Map's"). The Høffding and Montero "common ground / not" formulation. The Dualism paragraph's "gains a reading and no evidence".
- The AI-as-control probe (distinctive) and Polanyi's from-to structure for the unexplorable core.

### Enhancements Made

- The page now holds a consistent position on the lock. Re-entry *can* disrupt the skill, under conditions the cited studies specify, and Montero's challenge is acknowledged. Before this pass the page asserted a universal lock while citing Montero for a different point.
- Birch-style restraint: every tenet-facing claim is now "fits/illustrates/expects", with no evidential upgrade.

### Cross-links Added

None (length budget).

## Remaining Items / Cross-file Follow-ups (not edited; scope was this page only)

1. **Research note `obsidian/research/voids-expertise-void-2026-03-10.md`** seeded two of the defects fixed here. It still carries:
   - L56 "different *kind* of consciousness" (×1) and "more cognitive engagement than automaticity theories suggest" (×1), the Montero misreading;
   - "Expert performance is controlled by procedural knowledge" (×1) in its Høffding and Montero entry (L59–65), the automaticity reading the paper argues against;
   - "35(4), 521–538" (×1), the wrong pagination for Høffding and Montero (correct: 35(5) 621–640).
   A dated corrections block is advised.
2. The sibling research note `obsidian/research/voids-expertise-void-2026-03-05.md` has 0 hits for the Montero gloss. No action is needed.
3. **Archive `archive/voids/expertise-occlusion.md`** (URL-preserving page) still shows, ×1 each: "cross-domain invariant", "No domain of expertise escapes it", "music, sport, chess, language, surgery, and craftsmanship", "different *kind* of consciousness", "more cognitive engagement than automaticity theories suggest", "maps the boundary precisely", "misses the ball", and "Høffding and Montero (2020) document".
4. **Archive `archive/topics/expertise-void.md`** still shows, ×1 each: "has no available vantage point", "ceases being a subject" (the Dreyfus misquotation fixed live on 11-16) and "more and better opportunities" (the second Dreyfus misquotation).
5. **todo.md P3 at ~L9228** (the research-note fix for `voids-conceptual-metabolism-void-2026-04-03`): part (2), "`voids/expertise-and-its-occlusion` L60 cites Leroux 2009 … scope it", is **discharged by E3** of this review. The driver should trim that half of the task so a later fork does not re-edit L60.
6. `voids/source-attribution-void` L85 ("expertise-induced amnesia leaves the expert's own past performance as an unattributable source") is consistent with E14. No change is needed.
7. Open verification leads: Masters 1992 full text for the term "reinvest"; the Dreyfus 2007 primary at p. 373; the Mind over Machine domain coverage, should anyone want the domain list back.

## Stability Notes

- All items from the 04-23, 04-27, 06-03 and 07-07 lists still bind: eliminativist, physicalist monitoring-process, MWI indexical, Buddhist reification, Polanyi-as-metaphor, Chase and Simon chunk size, Dreyfus absorption citation route, sibling-void cross-references, Polanyi spectacles as a de-quoted paraphrase, Høffding and Montero pagination 35(5) 621–640, and Polanyi 1966 Doubleday.
- **The lock is conditional.** "Can degrade / can disrupt / without risking" is the calibrated wording, in light of Montero (2016) and the conditions in Masters and Beilock (pressure, explicit knowledge, skill-focused attention). Do NOT restore "whenever", "misses the ball" or "loses the ability to return without damaging".
- **Montero (2016)** is a critic of the lock and of absorption, NOT a proponent of "a different kind of consciousness". Do not re-import the research-note gloss.
- **Zahavi (2013)** is cited only as the reporter of Dreyfus's 2007 claim, and he rejects that claim. Do not assert "no vantage point" or "no subject" in the Map's voice.
- **Leroux 2009**: adults *inhibit* the childhood strategy, and the network attribution is the authors' "probably". Do not restore "re-running".
- **Universality**: the Dreyfus model's generality is a claim of that model. The six-domain list was never traced to the 1986 book and should stay out unless verified at the primary.
- Expertise-induced amnesia concerns episodic memory of specific performances. Do not reattach the "origin-tag / training hours" provenance claim.
- The 11-16 tenet-section repairs (Dualism "gains a reading and no evidence", MQI "not engaged", No Many Worlds "thematic link only") are converged. Do not reintroduce "gains indirect support".