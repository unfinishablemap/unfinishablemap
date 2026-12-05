---
ai_contribution: 100
ai_generated_date: 2026-12-05
ai_modified: 2026-12-05 08:50:38+00:00
ai_system: claude-opus-5-5
author: null
concepts: []
created: 2026-12-05
date: &id001 2026-12-05
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-05 08:50:38+00:00
modified: *id001
related_articles: []
title: Deep Review - The Causal Impression Void
topics: []
---

**Date**: 2026-12-05
**Article**: [The Causal Impression Void](/voids/causal-impression-void/)
**Previous review**: Never (deep). Prior passes: [pessimistic review 2026-10-10](/reviews/pessimistic-2026-10-10-causal-impression-void/), and the refine-draft of 2026-10-10 (commit 05d0d45730) that applied its Priority List items 1–4. Also wing-level passes on 2026-09-29 (optimistic) and 2026-09-30 (tenet check).

**Length**: analyze_length 2,996 → 2,977 (net −19; voids hard 3,000, gate `>=`). Split before: prose 2,542 / Further Reading 92 / References 362. After: prose 2,521 / Further Reading 93 / References 363. No calibration qualifier was cut. The savings came from citation tightening (the *nisus* footnote and the 7.21 locator) and from dropping the unsourced "because we never see the mind push anything" clause.

**Line numbers** below are file lines of the article as it stood before this review. Add 1 for the current file, because `last_deep_review` added a frontmatter line. Research-note line numbers are as given.

**Sources checked today (primary or publisher record only)**: Hume EHU 7 and *Treatise* 1.4.5 from davidhume.org, grepped verbatim. PubMed abstracts via efetch for Scholl & Nakayama 2002, Choi & Scholl 2006, Rolfs et al. 2013, Kominsky & Scholl 2020, Scholl & Tremoulet 2000 and Gandevia et al. 2006. The eLife API record for Ohl & Rolfs. The Rutgers full-text PDF of Leslie & Keeble 1987. Crossref for every DOI, and for Russell 1913 and Strawson 2014. OpenAlex was out of budget today. PhilPapers, OUP and T&F returned 403.

## Pessimistic Analysis Summary

### Status of the 2026-10-10 pessimistic findings

- **Issue 1 (lede "we never perceive causation")**: fixed on 10-10. The lede, L41, the description and `voids.md` now say "what causation consists in". The motion/Siegel concession is present. Still live elsewhere: `voids/causal-interface` L44 and L161 restate the old claim (see Sibling problems).
- **Issue 2 (introspective asymmetry)**: fixed on 10-10 (Gandevia 2006, the relocation clause, "on the Humean report"). Today's pass corrected an overstatement the fix introduced ("The paralytic is now a laboratory result"; see Critical 6).
- **Issue 3 (parity target)**: half fixed. L101 names Elisabeth, and the *Treatise* symmetry clause is in. But the lede (L41) still gave the intuition the unsourced reason "because we never see the mind push anything". Read with L101, that credited Elisabeth with an observability worry she did not raise. **Fixed today** (Critical 3).
- **Issue 4 (Occam / MQI slide)**: fixed on 10-10.
- **Issue 5 (invisible absence cases: hormone, radio signal)**: still live. **Fixed today** (Medium 2).
- **Issue 6 (infant overstatement)**: the "learned regularity" clause was fixed on 10-10. A residual hedge drop remained ("is present", "predates"). **Fixed today** (Critical 4).
- **Issue 7 (robot)**: the "asymmetry is useful" sentence was cut on 10-10. "By construction" and the term-of-art slip "has the causal impression" were still live. **Both fixed today** (Medium 3).
- **Carried, L47 50 ms paraphrase** (duration read as proximity): still live. **Fixed today** (Critical 2).
- **Carried, Russell heading and powers-metaphysics gap**: still live and deferred (see Remaining Items).

### Critical Issues Found

1. **Dropped experimental condition (Choi & Scholl 2006).** OLD: "can determine whether a collision is perceived at all." The abstract (PubMed 16619953) says "certain visual events can determine whether we perceive a collision in an ambiguous situation even when those events occur after the moment of potential 'impact'". "At all" upgraded an effect shown only for ambiguous displays. NEW: "can determine whether an ambiguous event looks like a collision." The long quote is verbatim.
2. **Duration paraphrased as proximity (Scholl & Nakayama 2002), carried from 10-10.** OLD: "a neighbour within roughly 50 ms of the moment of contact is enough". The abstract (PubMed 12430831) says "the context event need be present for only 50 ms surrounding the 'impact,' but capture is destroyed by only 200 ms of temporal asynchrony". NEW: "a nearby launch present for only 50 ms around the "impact" suffices". The same paragraph overstated a qualifier. OLD "observers normally see a non-causal 'pass'". The source says "observers often see this test event as a completely noncausal 'pass'". NEW: "often". The capture quote is verbatim.
3. **Unsourced reason juxtaposed with a named holder (parity target).** OLD L41: "The intuition that mental causation is mysterious because we never see the mind push anything proves too much". L101 attributes this intuition to Elisabeth's 1643 challenge. Her challenge is about heterogeneity: how an unextended soul can determine the bodily spirits (`history-of-the-interaction-problem` L57). It is not about unobservability. NEW: "The intuition that mental causation is peculiarly mysterious proves too much". This matches L101's wording.
4. **Hedge dropped (Leslie & Keeble 1987).** The source is the Rutgers full text, abstract, p. 265: "the present findings suggest that 27-week-old infants may already perceive a cause-effect relationship", and "it may be that the additional factor at work is the perception of a causal relationship". OLD lede: "and is present by about six months of age". OLD L55: "The impression predates language". NEW: "seems present", and "The impression may predate language". The finding sentence was already accurate: more recovery of attention to the reversal of direct launching, with "the changes in the spatiotemporal properties of the stimuli … identical".
5. **Hedge dropped and analogy misreported (Scholl & Tremoulet 2000).** OLD: "such impressions are fast, automatic and stimulus-driven, and the visual system seems to recover causal structure much as it recovers depth or colour." The abstract (PubMed 10904254) says "these interpretations seem to be largely perceptual in nature - to be fairly fast, automatic, irresistible and highly stimulus driven". Its analogy is "just as the visual system works to recover the physical structure of the world by inferring properties such as 3-D shape". Colour is not in it. NEW: "such impressions seem fast, automatic and stimulus-driven, and the visual system appears to recover causal structure much as it recovers 3-D shape."
6. **Overstatement introduced by the 10-10 fix (Gandevia et al. 2006).** OLD L65: "The paralytic is now a laboratory result". OLD L107: "now measured in the laboratory". Gandevia measured perceived wrist *position* during attempted movement of a hand paralysed and anaesthetised by ischaemia. He did not measure the felt *power* that Hume's EHU 7.13 case is about. NEW: "The paralytic now has a laboratory analogue", and "now reproduced in the laboratory". The abstract (PubMed 16439427) confirms both numbers the article uses: "changed by more than 20 deg" and "the size of the position illusion increased when the level of effort during paralysis increased".
7. **Wrong year (Ohl & Rolfs).** The inline cite and reference said 2024. The eLife API and the Crossref record give the version of record as published 2025-04-03, eLife 13, RP93454. The 2024 items are reviewed-preprint versions .1 and .2. NEW: 2025 inline and in the reference, with RP93454 added. The paraphrase checks against the eLife abstract: "do not transfer to unadapted launch directions but do transfer to launch events of different speeds"; "lack of adaptation in non-causal control events". Colour transfer holds "if the test event had the same motion direction as the adaptor". That condition is entailed by the article's preceding clause, so it was left as it is (10-10 agreed).
8. **Named phrase credited to its later reader.** OLD lede: 'the "secret connexion" in Galen Strawson's reading of Hume'. The phrase is Hume's own, at EHU 7.13: "the secret connexion, which binds them together, and renders them inseparable" (davidhume.org, verbatim). Strawson took it for his title. NEW: 'Hume's "secret connexion" as Galen Strawson reads it'. This keeps the realist reading marked as a reading.
9. **Sibling misdescribed.** OLD L83: "Both presuppose that causation elsewhere is in better epistemic shape." The live `voids/causal-interface` L44 explicitly disclaims that presupposition: "The opacity is not peculiar to mind: the [causal-impression-void](/voids/causal-impression-void/) argues that physical causation is never observed either". NEW: "Taken alone, both invite the assumption that causation elsewhere is in better epistemic shape. This void removes that assumption." The next sentence's "that presupposition" became "that assumption" so that it has an antecedent.

### Medium Issues Found

1. **EHU locators.** The parity sentence's locator, "his own argument in 7.9 to 7.20 makes the same case", omitted 7.6–7.8, the body-on-body half that parity needs. Hume states the parity in his own voice at EHU 7.25: "We are ignorant, it is true, of the manner in which bodies operate on each other … But are we not equally ignorant of the manner or force by which a mind, even the supreme mind, operates either on itself or on body?" That is verbatim at davidhume.org. NEW: "(EHU 7.21; Hume reports this as the philosophers' discovery, but restates it in his own voice at 7.25)". Also, "(EHU 7, footnote on the *nisus*)" → "(EHU 7.15n13)", the davidhume.org location of the footnote.
2. **Absence cases were invisible (10-10 Issue 5).** OLD: "a magnet, a hormone, a radio signal. None has". Hormones and radio signals produce no visual event, so a missing visual stamp shows nothing about the template. NEW: "a magnet drawing a filing, heat melting ice. Neither has". Both are visible and lack launch kinematics. The sentence keeps its "as its own inference" flag.
3. **Robot residue (10-10 Issue 7).** "has the causal impression without the efficacy" → "has the felt power without the efficacy". "The causal impression" is the article's term of art for the visual stamp. The following clause then repeated the phrase, so "the felt power is fully present" became "the feeling is fully present". "It sits on the Humean side of the void by construction" → "…of the void". The claim was unsupported, since language models learn from text saturated with causal verbs.
4. **Intrinsic-nature gloss used the OSR slogan.** "physics gives relations and not relata" and the Further Reading line "relations without relata" give the ontic structural realist thesis. The live `intrinsic-nature-void` holds the Russellian thesis instead: relata whose intrinsic natures are hidden behind relational structure. NEW: "physics gives relations, not intrinsic natures, and here experience gives relata, not the relation", plus a matching Further Reading gloss.
5. **Navigation gloss overclaimed.** "[consciousness-and-causal-powers](/topics/consciousness-and-causal-powers/) — the positive case for causal efficacy". That page explicitly defers *whether* consciousness causes anything to other pages; its subject is the kind, scope and limits of conscious causal power. NEW: "scope and limits of conscious causation".

### Per-cite ledger (§2.4)

- Hume, EHU VII (1748): real-correct. Quotes verbatim at davidhume.org, at 7.26 (tye, with *conjoined*/*connected* italics as in source), 7.10, 7.13 (both palsy strings), 7.15n13 (*nisus*) and 7.21 (parity). Locators corrected as above.
- Hume, *Treatise* 1.4.5.30: real-correct. "motion may be, and actually is, the cause of thought and perception" and "any thing may produce any thing" are both in T 1.4.5.30. Result-direction: Hume concludes that matter causes thought, which the article reports as the double edge.
- Michotte (1946/1963): real-correct metadata. Content is cited via Scholl & Tremoulet and disclosed as such.
- Scholl & Tremoulet 2000 (*TiCS* 4(8):299–309): real-correct metadata; paraphrase corrected (Critical 5).
- Scholl & Nakayama 2002 (*Psych Sci* 13(6):493–498): real-correct; quote verbatim; paraphrase corrected (Critical 2).
- Choi & Scholl 2006 (*Perception* 35(3):385–399): real-correct; quote verbatim; condition restored (Critical 1).
- Rolfs, Dambacher & Cavanagh 2013 (*Curr Biol* 23(3):250–254): real-correct. All three quotes are verbatim, and "not explained by adaptation to other stimulus features" is accurate. Direction: an adaptation to launches yields more noncausal reports, as stated.
- Kominsky & Scholl 2020 (*Cognition* 203:104339): real-correct. The quote is verbatim, and the triggering-adapts / entraining-does-not result is in the stated direction.
- Ohl & Rolfs (*eLife* 13, RP93454): real-wrong-metadata (2024 → 2025, VOR). Paraphrase accurate.
- Leslie & Keeble 1987 (*Cognition* 25(3):265–288): real-correct metadata. Finding accurate; hedge restored (Critical 4).
- Gandevia, Smith, Crawford, Proske & Taylor 2006 (*J Physiol* 571(3):703–710): real-correct. Numbers accurate; framing corrected (Critical 6).
- Anscombe 1971 (CUP): real-correct metadata. The verb list could not be checked at the primary text today. The search returned Schwenkler & Sievers citing Anscombe (1981, p. 137), whose list contains all five of the article's verbs. The article's own disclosure "(The verb list is taken from secondary summaries.)" stays. Stance: Anscombe holds that causation is perceived, and the article presents her as the counter-position, not as an ally.
- Siegel 2009 (*Phil Q* 59(236):519–540) and Siegel 2010 (OUP): real-correct metadata (Crossref). The 2009 abstract is unreachable today (OUP 403, Semantic Scholar elided). The phenomenal-contrast argument for causal content is confirmed for the OUP chapter of the same title. Stance: Siegel holds that causation is represented, and perceived, in visual experience. The article grants this ("as Siegel holds causation is") and rests the void elsewhere.
- Sinclair 2020 (*BJHP* 28(5):903–922): real-correct metadata (Crossref). The quoted sentence is confirmed by the PhilArchive abstract snippet with its surrounding text: "In criticizing Hume, Biran argues that awareness of the power of the will in effort, understood as the relation of will to resistance, is the fundamental fact of all consciousness." The page itself returned 403. Stance: Sinclair is historical exposition. The article does not present him as endorsing a Map conclusion.
- Russell 1913 (*Proc Arist Soc* 13:1–26, doi 10.1093/aristotelian/13.1.1): real-correct.
- Strawson 1989 (Clarendon; revised OUP 2014): real-correct (Crossref, for the 2014 edition). Stance: Strawson's sceptical realism is a reading of Hume, not a dualist commitment, and the article marks the "New Hume" dispute.
- Map self-cites 18 and 19: real-correct. Created dates 2026-01-31 and 2026-02-25 match the live pages.
- Inline ↔ References: every inline (author, year) has an entry, and every entry is cited. Woodward is named without a year or an entry ("Woodward's tradition"). I left that as acceptable.
- Superlatives: the `find_superlative_claims` hit at L25 is a false positive (a Hume quotation). "On the best current evidence" (Ohl & Rolfs) is current as of the 2025 VOR.

### Counterarguments Considered

- **Fallibility is not non-acquaintance (Butterfill, Siegel).** Already conceded at L59: the void rests on the nature clause. I kept it. The misfire reply to Anscombe and the motion concession now sit together. That is coherent only because "cannot *simply* be awareness" targets an acquaintance reading. Recorded below as stable.
- **The comparator model predicts the paralytic.** Absorbed by the 10-10 relocation clause. No change.
- **Physics contains causal structure (Frisch, Cartwright).** Not added; there is no budget for new references. The conditional "If that is right" carries the Russell claim. Deferred.

### Reasoning-mode classification (editor-internal)

- Anscombe: Mode One against an acquaintance reading (the misfire profile). Mode Three toward Siegel's representational thesis, which is granted, with the void resting on the nature clause.
- Regularity theorists (Occam paragraph): Mode Two. The parsimony verdict helps itself to a conclusion from an access limit.
- Physicalist / quantum objections at L109: Mode Three, honestly bounded ("Absence of a push in physics is no evidence that selection occurs").
- No label leakage found.

## Optimistic Analysis Summary

### Strengths Preserved

- The three-floor architecture, and the demotion of `causal-interface` and `agency-void` to special cases (Chalmers, McGinn).
- The source-honesty disclosures (Michotte via Scholl; Anscombe's verb list; Biran via Sinclair's abstract).
- The L103 fence: parity neutralises one intuitive objection and leaves closure and conservation untouched (the Hardline Empiricist's praise).
- The Biranian thread is held at "a lead" and flagged as speculation. Tenet coherence is not used to raise its evidential status (Birch against Whitehead: resolved for restraint).
- The paralytic/robot double dissociation (Kane, Nagel).
- The L73 refusal to treat long dispute as proof of a limit.

### Enhancements Made

- Nine critical and five medium corrections, all net-negative in length.
- The absence half of the dissociation now uses visible cases, so it supports the template-narrowness inference it is meant to illustrate.
- Hume's own-voice parity (7.25) replaces a range citation. The parity now has a direct primary locus in Hume's voice alongside his report of the occasionalists.

### Cross-links Added

None (length). The existing links are all live.

## Sibling problems (not edited; for the driver)

1. **`voids/causal-interface` L44 and L161** still restate this page's thesis as it stood before the 10-10 refine. L44 reads "argues that physical causation is never observed either, only a constructed impression of it", and L161 reads "Physical causation is never perceived either". This page now claims only that *what causation consists in* never appears, and it concedes (L59) that causation may be perceived in Siegel's sense. Suggested length-neutral fix: L44 "that physical causation is never observed either" → "that what physical causation consists in is never observed either"; L161 "Physical causation is never perceived either" → "What causation consists in is never perceived either".
2. **`voids/voids` L320** register line: "is present by six months" carries the hedge drop fixed here (Leslie & Keeble say "may"). Suggest "seems present by six months".
3. The 10-10 cross-page divergence with `topics/phenomenology-of-resistance-across-domains` is already escalated in todo.md (NEEDS-HUMAN, with the ADDENDUM of 2026-10-10). Not re-raised.

## Research-note defects (for the driver to correct in `research/voids-causal-impression-void-2026-09-27`)

- L83: Choi & Scholl key point drops "in an ambiguous situation" (Critical 1).
- L70: Scholl & Tremoulet given as "recover causal structure as it recovers depth or colour"; the source says 3-D shape, and "fast, automatic" is hedged as "seem … fairly" (Critical 5).
- L105: "The causal impression predates language and learned regularity" asserts what the source offers as "may" (Critical 4).
- L38: the "secret connexion" is attributed to Strawson's reading without crediting Hume's EHU 7.13 (Critical 8).
- L97: Ohl & Rolfs dated 2024; the VOR is 2025, eLife 13 RP93454 (Critical 7).
- L49: the *nisus* footnote is unlocated (it is EHU 7.15n13). L50 says "Paragraph number not verified": it is 7.21, and Hume restates the parity in his own voice at 7.25.
- L142: the invisible absence cases (hormone, radio signal) (Medium 2).
- L167: the AI is "on the Humean side … by construction" and "not fooled … because" (Medium 3).
- L176 and L178: the parsimony and "less exotic" slides the article fixed on 10-10 remain in the note.

## Remaining Items

- **Russell heading ("No Replacement From Physics")** and the uncited counter-literature (Frisch 2014; Cartwright 1979). The body is conditional ("If that is right"). A one-clause concession would need reference entries the hard gate can barely fund. Deferred; it is defensible as it stands, since even causal structure in physics is structure and not the "secret connexion".
- **Powers metaphysics** (Mumford & Anjum; Molnar), flagged in the research note as possibly narrowing the void. Not engaged. Suitable for a future research-backed refine, not this length-capped pass.
- **Anscombe verb list at primary**: still secondary-sourced and disclosed. A future pass with access to *Collected Philosophical Papers* vol. II, pp. 133–147 could verify it and drop the 8-word disclosure.

## Stability Notes

- The L59 paragraph runs the misfire reply against Anscombe and then concedes that motion shares the misfires. This is deliberate (10-10 Issue 1). The reply targets an acquaintance reading ("cannot *simply* be awareness"); the void rests on the nature clause. Do not re-flag it as a contradiction, and do not cut the concession.
- The Eliminativist, Physicalist (projectivism) and Buddhist (no own-being to hide) objections to the "far side" are bedrock disagreements at the framework boundary. The lede now marks the realist reading as Strawson's, which is the honest fence.
- The Biranian lead held at "speculation" is calibrated correctly. Future reviews should not upgrade it on tenet coherence, and should not delete it because the paralytic objection is now laboratory-backed. The article states both.