---
ai_contribution: 100
ai_generated_date: 2026-12-05
ai_modified: 2026-12-05 13:52:09+00:00
ai_system: claude-opus-5-5
author: null
concepts: []
created: 2026-12-05
date: &id001 2026-12-05
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-05 13:52:09+00:00
modified: *id001
related_articles: []
title: Deep Review - The Chroma Void
topics: []
---

**Date**: 2026-12-05
**Article**: [The Chroma Void](/voids/chroma-void/)
**Previous review**: Never. There was no deep, pessimistic or optimistic single-page review. The page was created 2026-11-10 from [voids-chroma-void-2026-11-10](/research/voids-chroma-void-2026-11-10/). A same-day refine-draft (commit 318aec3294) narrowed the Wong et al. (2020) concession at L42 and L78, following [the 11-10 optimistic wing review](/reviews/optimistic-2026-11-10-perceptual-category-voids-wing/), Calibration 1.

**Length**: analyze_length 2,834 → 2,891 (net +57; voids hard 3,000, gate `>=`). Split by section, before: prose 2,435 / Further Reading + References 414. After: prose 2,483 / Further Reading + References 424. No calibration qualifier was cut. The one trim, L66, compressed a scope disclosure and kept its content.

**Line numbers** below are file lines of the article before this review. Add 1 for the current file, because `last_deep_review` added a frontmatter line.

**Sources checked today (primary or publisher record only)**:
- Crossref metadata for all 15 DOIs.
- PMC full text via `efetch db=pmc`: Kim & Knösche 2017 (PMC5649255), Malek & Sperschneider 2018 (PMC5953344), Chambers et al. 2017 (PMC5411480).
- Deutsch 1991: the full JSTOR scan (Squarespace-hosted copy), grepped after whitespace normalisation.
- Wong et al. 2020: the publisher's published-version PDF, via the Wayback snapshot of link.springer.com (20260611). The live Springer page is behind a JS challenge.
- Hedger, Heald & Nusbaum 2013: the author PDF at apexlab.uchicago.edu (the SAGE typeset version).
- Miyazaki 2019: the author PDF at niigata-u.ac.jp.
- Levitin 1994: the PubMed abstract (PMID 7984397) and the author's Cogprints HTML via a Wayback snapshot (20211028).
- OpenAlex abstracts for Repp 1994, Deutsch 1994, Schellenberg & Trehub 2003, Takeuchi & Hulse 1993, Di Stefano & Spence 2024 and Frieler et al. 2013.

The research note and other Map pages were not used as verification sources.

## Pessimistic Analysis Summary

### Critical Issues Found

1. **Wrong number for Levitin (1994) (L50)**: The page gave Levitin's result as "44% hit the original pitch on at least one of two trials", attributed to "a later replication['s]" summary. The replication's abstract does say this (Frieler et al. 2013: "Forty-four percent of participants sang the correct pitch on at least one of two trials"). Levitin's own paper reports something different: "17 subjects (40%) hit the correct tone on at least one trial. Broadening the definition of a hit, 19 subjects (44%) came within 2 semitones of the correct pitch on both trials". The PubMed abstract agrees: "Forty percent of the subjects sang the correct pitch on at least one trial". The 44% figure belongs to a different, looser criterion. **Fixed**: "40% (17 of 43) hit the original pitch on at least one of two trials". "That six-laboratory replication" became "A six-laboratory replication", since its antecedent had gone. Reference 8 lost its "(Result as reported by Frieler et al. 2013.)" note and gained the full title and issue number. The comparison "significantly smaller than Levitin's original result" stands, because it is Frieler's meta-analytic finding.

2. **Dropped hedge, Kim & Knösche (L50)**: The page said non-musicians' pitch-memory accuracy "is 'still far lower'". The source says "suggesting the accuracy of APM in non-musicians seems to be still far lower compared to that in musicians with AP". That conclusion comes from a Rayleigh's-test reanalysis of the singing data, set beside an AP test that, by the authors' own note, "was not an APM test". **Fixed**: "Reanalysing the singing data, Kim and Knösche (2017) add that the accuracy of such memory in non-musicians 'seems to be still far lower' than in musicians with absolute pitch."

3. **Subject splice, Wong et al. (L78, and L42 in narrower form)**: Since the refine, the page read: "The assumption of genuine absolute pitch 'remains an untestable hypothesis'", introduced by "the trainers explain why it is not [the natural experiment]". Both quoted predicates are verbatim. Their subject is not the trainees. At source, the trainee alternative is raised first ("participant could have generated reference tones internally in a trial and used it for subsequent trials ... 'quasi-AP'"). The authors then reply with "two points". The first is "the majority of empirical research has identified individuals as 'AP possessors' based on performance alone". The second: "it is certainly interesting and important to ask whether those identified as 'AP possessors' in most empirical studies indeed represent every pitch absolutely. However, to date there has not been an agreed upon way to ascertain whether an individual perceives every pitch in an absolute manner or not ... Without an objective way to reveal the underlying representation of pitch of 'AP possessors', the assumption of 'genuine AP', as defined by representing every pitch absolutely, remains an untestable hypothesis." The untestability is therefore a defence: the authors turn the doubt on the field's own possessors. The page had made it a concession about the trainees. L42 likewise narrowed "an individual" to "a trainee". **Fixed**:
   - L42: "no agreed test shows whether anyone, trainee or long-standing possessor, perceives every pitch absolutely".
   - L78: the trainees "may have named some pitches against internally generated references, then turn the doubt on a field that identifies possessors by performance alone: '…', so even for the possessors the field counts, the assumption of genuine absolute pitch 'remains an untestable hypothesis'".
   - L78 opener: "the trainers explain why it is not" → "the trainers' discussion shows why it is not".
   - L90: "Wong and colleagues' concession" → "point".

   This answers the brief's question about what Wong et al. 2020 actually found. Training brought 6 of 43 adults to 90% naming of all twelve pitches. The authors raise quasi-AP as an alternative reading. They reply that no agreed method can show genuine AP in *anyone*. They float fast responses as a possible marker but call the threshold search "elusive". They compare correct response times: 2,061 ms for their six, against 1,216–1,662 ms for possessors in earlier speeded tasks, with the caveat that their own participants were not asked for speed. The same-day refine's characterisation ("how pitch is represented", fast response as a sign of the absolute kind, "elusive") was accurate. Only the subject of the "untestable" sentence was wrong. The optimistic review checked Wong against preprint wording; the published text was read today.

4. **Dropped hedge, Hedger et al. (L70)**: "The authors conclude that 'the apparent stability of AP categories is conferred…'". At source: "This suggests that the apparent stability of AP categories is conferred not by early experience but rather by the cultural norms adopted for tuning music." **Fixed**: "The authors take this to suggest that…".

5. **Unsupported magnitude claim, Hedger et al. (L72)**: "The effect was modest … the categories moved, though not by 33 cents." The design used three probe versions per note: 33 cents flat, in tune and 33 cents sharp. Ratings were on a 1–3 scale, so it cannot measure a shift in cents. The post-listening data in fact show flat notes rated *above* in-tune notes ("Flat notes were heard as more in tune in the postlistening session (M = 2.31 …)"; "in-tune notes … (M = 2.16 …)"). The authors call the change "significant changes in the tuning of their note categories" and nowhere call it modest. The page also dropped a condition: the shift did not reach an unheard timbre ("judgments for piano notes did not indicate that there was an assimilative context effect"; General Discussion: "apparently not to different timbres"). **Fixed**: "On a coarse three-point scale, flat notes rose from 2.08 to 2.31, overtaking in-tune notes (2.16), while piano notes, a timbre the symphony lacked, kept the pre-listening pattern. How many cents the categories moved, the scale cannot say."

### Medium Issues Found

1. **Named idea credited to the later paper (L82)**: "the two-component ability of Levitin and Rogers (2005)". Levitin (1994) introduced it; his abstract says "a two-component theory of absolute pitch is presented, which conceives of this rare ability as consisting of a more common ability, pitch memory, and a separate, less common ability, pitch labeling". **Fixed** (length-neutral): "Absolute pitch is Levitin's (1994) two-component ability: '…' (Levitin & Rogers 2005, quoted in Kim & Knösche 2017)."
2. **Concept mislabel and epiphenomenalism exposure (L90)**: The page said that telling a heard chroma from a fast label is "an inverted-spectrum problem restricted to one dimension". Presence against absence is the *absent*-qualia case, not inversion. The page also left the "unexplorable in principle" verdict open without noting what the Map's own commitments imply. If a heard chroma made no difference that any measure could reach, it would be epiphenomenal, which the Map rejects. See [philosophical-zombies](/concepts/philosophical-zombies/) L163/L203 and [inverted-qualia](/concepts/inverted-qualia/) L175: strict behavioural identity plus a qualia difference is "physically unrealised though conceivable". **Fixed**: "an [absent-qualia](/concepts/philosophical-zombies/) problem restricted to one dimension. Holding experience causally efficacious, the Map accepts this verdict only as a limit of present measures." The Bidirectional Interaction paragraph (L108) now says "beyond the constraint on the in-principle verdict above, no further bearing", so the tenet section no longer contradicts L90. The reading is framework-conditional and upgrades no evidence. L42's "unexplorable on present methods" already matched it.
3. **Description overclaim (frontmatter)**: "Most listeners retain absolute-pitch information". The body (L50) says "*some* absolute-pitch information", and Schellenberg & Trehub's evidence is group-level ("good pitch memory is widespread"). **Fixed**: "Ordinary listeners retain some absolute-pitch information".
4. **Loose glosses**:
   - L56: "the half of the pitch-class circle her earlier study had identified". The comparison is with Deutsch, Kuyper & Fisher (1987), a co-authored study that the page does not cite. At source: "the half of the pitch-class circle containing the larger number of peak positions in the earlier study". **Fixed**: "favoured in an earlier Californian sample".
   - L60: Deutsch's reply "disputed his population, stimuli and voice-range method". The reply's second ground is that Repp "attempted to correlate the data obtained from only one of these envelopes". **Fixed**: "his populations, envelope analysis and voice-range method".
5. **Metadata** (real-wrong-metadata, fixed in place):
   - Ref 8 Levitin 1994: subtitle and issue missing.
   - Ref 4 Di Stefano & Spence 2024: subtitle "A systematic and theoretical review of the literature" missing.
   - Ref 13 Schellenberg & Trehub: issue (3) missing.
   - Ref 11 Miyazaki 2019: the author-PDF URL added.
   - Ref 16 self-citation: the pseudonym list was stale against `palette-extension-void`'s current `ai_system` (`claude-opus-5+claude-fable-5-1+claude-opus-5-5+claude-fable-5-2`), so "& Fabcinq-deux, C." was added.

### Per-cite ledger (§2.4)

- Chambers et al. 2017 (*Nat Commun* 8:15027): **real-correct**. The quote "presenting context tones before the ambiguous pair almost fully determines the perceived direction of shift" was verified verbatim (PMC5411480). The stimuli were Shepard-tone pairs "fixed at a half-octave, the ambiguous case". Result direction correct.
- Deutsch 1991 (*Music Perception* 8(4):335–347): **real-correct** after the L56 gloss fix.
  - All three quotes verified (whitespace-normalised): "listeners disagree substantially as to whether a given tone pair forms an ascending or a descending pattern", "the large majority of us exhibit a form of absolute pitch in making judgments of these patterns", and "it is only in the laboratory that we can develop a clear idea of what the listener really perceives".
  - "Twenty-one of the 24 Californian subjects … only three of the 12 English subjects" verified.
  - Pre-screen "no more than six errors out of a possible 48 in a preliminary experiment in which they judged whether sinusoidal tone pairs …" verified, so "pure-tone test" is accurate.
- Deutsch 1994 (reply to Repp, 12(2):257–263): **real-correct** after the L60 gloss fix (OpenAlex abstract).
- Di Stefano & Spence 2024 (*Cognition* 249:105805): **real-wrong-metadata** (subtitle), fixed. The quote "does indeed appear to constitute a unique kind of absolute sensory judgment in humans" was verified. The abstract compares AP with synaesthesia and eidetic memory, and "colour perception, is also discussed". The page's gloss holds.
- Frieler et al. 2013 (*Musicae Scientiae* 17(3):334–349): **real-correct** for its own result: N = 277, 25% "at least one of the two chosen songs", and "significantly smaller than Levitin's original result". Its abstract **misreports Levitin's 1994 figure** (44% for "at least one of two trials"; Levitin's own figure is 40%). The page no longer relays it.
- Hedger, Heald & Nusbaum 2013 (*Psych Sci* 24(8):1496–1502): **real-correct** metadata. The following were verified:
  - "approximately 1 out of 10,000 people in Western culture (Bachem, 1955; Takeuchi & Hulse, 1993)";
  - "Thirteen people … verified that they had the highest level of absolute pitch";
  - "approximately 2 cents per minute";
  - "33 cents below the starting pitch";
  - "approximately 30 min of music";
  - "No participant reported any detection of the pitch shift when questioned after the experiment";
  - ratings 2.08→2.31 (flat) and 2.28→2.16 (in tune).

  Two defects in the page's reading were fixed: Critical 4 (dropped "suggests") and Critical 5 (unsupported magnitude claim and a dropped timbre condition).
- Kim & Knösche 2017 (*Front Neurosci* 11:557): **real-correct** metadata. The quote's hedge had been dropped (Critical 2), now fixed. The Levitin & Rogers quotation inside it was verified verbatim. In the source it is introduced as "In one view".
- Levitin 1994 (*P&P* 56(4):414–423): **real-wrong-metadata** (title truncated, issue missing), fixed. The result figure was wrong (Critical 1), now fixed against the primary source.
- Levitin & Rogers 2005 (*TICS* 9(1):26–33): **real-correct** metadata (Crossref). The quotation is verified only at the quoting source, Kim & Knösche, as the page states. No free full text was found.
- Malek & Sperschneider 2018 (*Front Psychol* 9:677): **real-correct**. The quote "some studies failed to reveal systematic differences in subjectively highest Shepard tones for different linguistic backgrounds" was verified. Replications are counted (Dawe et al. 1998; Chalikia et al.). The psychoacoustic account ("explained the response patterns by the pitch-height ambiguity of Shepard tones (e.g., Terhardt, 1991; Malek, 2013)") is the authors' report of other work, including the first author's own.
- Miyazaki 2019 (ASJ Hearing Research Meeting, Vol. 49 No. 8, H-2019-109, 2019-12-14): **real-correct**. All five quotes were verified verbatim, and "seem" is preserved in "seem to be only weak qualia".
- Repp 1994 (*Music Perception* 12(2):227–255): **real-correct**. "There was no within-group correlation of perceptual results with individual differences in voice range" and "casts doubt on the notion of stable individual pitch templates" were verified. Dutch, British and American samples.
- Schellenberg & Trehub 2003 (*Psych Sci* 14(3):262–266): **real-wrong-metadata** (issue missing), fixed. Both quotes were verified in the abstract: "5-s excerpts", "1 or 2 semitones", "unselected college students".
- Takeuchi & Hulse 1993 (*Psych Bull* 113(2):345–361): **real-correct**. The quote was verified verbatim in the abstract.
- Wong et al. 2020 (*AP&P* 82(3):1407–1430; online 2019-11-04): **real-correct** metadata.
  - "12 to 40 hours", "gamified", three experiments and "14% of the participants (6 out of 43) were able to name twelve pitches at 90% or above accuracy" were verified.
  - The "agreed upon way", "untestable hypothesis" and "elusive" strings were verified, but the subject of the "untestable" sentence had been spliced (Critical 3).
  - Absence claim re-run on the published text: `subjective` 0, `qualia` 0, `chroma` 0, `feel` 0, `introspect` 0, `interview` 0, `sounded` 0. The `questionnaire` hits (3) concern music background only, and `phenomen` (1) is a reference title. No trainee experiential reports are collected, so "a full-text search of the paper finds no collection of trainees' reports" holds.
- Southgate et al. 2026 (self-citation, palette-extension-void): pseudonym list updated. Cited in-text by wikilink, per `writing-style.md` L546.

**Inline ↔ References**: every inline (surname, year) has an entry, and every entry is cited inline, scripted both ways. The self-citation is wikilink-cited by convention. **Superlative helper**: no hits. **Cited-author stance**: no cited author is presented as endorsing dualism, and L106 says so explicitly. Miyazaki's "qualia" is a psychologist's usage and carries no metaphysical commitment.

### Counterarguments Considered

- **Dennett / physicalist**: the "weak qualia" report is what the label model predicts. The page already concedes this at full strength (L82–L86), so this is bedrock and not re-flagged.
- **Popper's ghost**: is the core claim testable? L86 names the result that would embarrass the physicalist reading. The Tenet-3 constraint added at L90 makes the Map's own commitment testable in direction: on the Map's view, a heard chroma should leave some measurable trace.
- **Churchland**: "chroma quale" may be folk vocabulary. The page attributes "qualia" to Miyazaki's usage and the access/phenomenal framing to the Map (L86).
- **Tegmark / Deutsch (MWI)**: no quantum or many-worlds content. L108 says no bearing.
- **Nagarjuna**: the "label" and the "quality" may both be conventional designations. A bedrock framing difference, not flagged.

### Reasoning-mode classification (editor-internal)

- Engagement with the physicalist reading (L82–L86): **Mode Three**, framework-boundary marking. The page explains every datum and declines to claim refutation ("unrefuted and, on this point, untested"). No boundary substitution.
- Engagement with the Deutsch template account against Repp, Malek & Sperschneider and Chambers: empirical dispute reporting, not opponent engagement. Presented as live.
- No editor labels leak into the prose (grep: 0).

## Optimistic Analysis Summary

### Strengths Preserved

- The front-loaded opening paragraph (L40) carries all three load facts with citations, so it survives truncation.
- Calibration discipline throughout: "on the record consulted here", "one researcher's long experience", "graded by one grader with no pre-registered rubric", "That framing is the Map's, not any cited author's", and the [P-V2](/positions/voids-as-evidence/#p-v2) no-flow-back sentence. The Hardline Empiricist would praise these as tenet-as-evidence-upgrade declined.
- The physicalist section at full strength, including the embarrassment condition. The Property Dualist (Chalmers) would note that it isolates the phenomenal question cleanly.
- The template face presented with its dissent visible and a stated condition for dropping it.
- The Occam paragraph applies Tenet 5 symmetrically ("for the core question parsimony may be right"), as `tenets.md` L145 requires.
- The introspection-limit sentence (L104) binds the Map's own arguments from experience.

### Enhancements Made

- Calibration and accuracy fixes as listed above. No expansion, since the page sits above the voids soft threshold.
- The Tenet-3 framework-conditional constraint on the in-principle verdict (L90/L108) guards against an implicit epiphenomenalism concession.

### Cross-links Added

- [philosophical-zombies](/concepts/philosophical-zombies/) (as "absent-qualia", L90)

## Sibling problems (not edited; for the driver)

1. **`voids/palette-extension-void` L74**: "yet their trainers concede that genuine absolute pitch 'remains an untestable hypothesis' (Wong et al. 2020)". This is the same subject splice as Critical 3. In the source, the sentence concerns the field's performance-identified "AP possessors" and is part of the authors' defence of their trainees, not a concession about them. Suggested wording: "yet no agreed method, their trainers note, can show genuine absolute pitch even in the possessors the field already counts (Wong et al. 2020)".
2. **[voids/voids.md](/voids/) L326** (catalogue entry):
   - "a six-lab replication shrank Levitin's 44% to 25%" should read **40%**, per Levitin 1994 itself (Critical 1).
   - "adults trained to AP-level naming cannot be certified, since genuine AP 'remains an untestable hypothesis'" carries the Critical 3 splice.
3. **`voids/categorical-perception-void`** (Siegel & Siegel paragraph): the link `[[chroma-void|in tune]]` sits on musicians' judgements of *interval* tuning, which is relative pitch. The chroma void concerns a lone tone's absolute category, so the anchor text points readers to a page about a different capacity. Low severity. A pipe on "categories" or a separate clause would fit better. That page is also at 3,062 words total by section split; re-measure before any edit.
4. The other sibling summaries on this page were checked against the live pages and are accurate:
   - categorical-perception-void: categories within a heard dimension, intervals among them.
   - palette-extension-void: certifying an installed addition as new.
   - molyneux-void: "the crucial experiment was run … and each run answered a neighbouring question".
   - auditory-consciousness-and-the-interface L71: "the limited awareness of this ability"; its L73 chroma paragraph quotes Schellenberg & Trehub accurately.
   - voids-between-minds: an application, not a summary.
   - The drift void research note: "a mind cannot measure its own slow change, because the standard it would measure against moves with it".
   - The Further Reading gloss for phenomenology-of-musical-understanding ("relational hearing and scale-degree character") is loose. That page never uses "scale-degree" but does treat tonic pull and contextual note quality (L71, L73). Left as is.

## Research-note defects (for the driver to correct in `research/voids-chroma-void-2026-11-10`)

1. **L86, L120, L192**: Levitin's figure is given as 44% "on at least one of two trials", tagged [abstract, Frieler et al.]. The quote is a faithful copy of Frieler's abstract, but Frieler misreports Levitin. Levitin 1994 reports 40% (17 of 43) at least once, 12% on both trials, and 44% within two semitones on both. L192's "44% falls to 25%" should read 40%. L171 lists "Levitin (1994) full text" as unobtained: it is available via the Wayback snapshot of cogprints.org/643/1/pitch.HTM (20211028).
2. **L91, L155, L186, L194**: the "untestable hypothesis" splice (Critical 3). In the source it concerns performance-identified "AP possessors", in a reply that defends the trainees.
3. **L192, L222**: "Kim & Knösche warn that non-AP pitch memory is 'still far lower' in accuracy" and "as Kim & Knösche's accuracy data show" drop the "seems to be" hedge. L129 quotes it correctly.
4. **L89, L147**: "The categories moved; they did not move by 33 cents" is unsupported (Critical 5). The note also omits the timbre condition on the summary line (L145 has it).
5. **L251**: "the inverted-spectrum problem" should be absent qualia (Medium 2).
6. **L86, L307**: "Listeners without AP still store absolute pitch" and "nearly everyone stores absolute pitch" overstate group-level evidence. L192 calibrates this correctly.

## Remaining Items

- The "1 out of 10,000" prevalence figure is correctly attributed (Hedger et al. citing Bachem 1955 and Takeuchi & Hulse 1993) but rests on a 1955-era estimate. A currency check against post-2000 prevalence work (e.g., Deutsch et al. 2006 on conservatory populations) was not run this pass. Low priority: the page frames the figure as Hedger's citation.
- Wong et al.'s response-time comparison (trainees 2,061 ms against possessors 1,216–1,662 ms, with no speed instruction) bears on the page's "fast label" contrast. It was not added, for length.

## Stability Notes

- The physicalist dissolution (L82–L86) is bedrock. The page concedes the reading is unrefuted. Future reviews should not flag "the void is a pseudo-question" as critical.
- The template face is explicitly contested and carries a stated drop-out condition. Further dissent literature is expansion, not a defect.
- The corpus applies "occluded" loosely, to structure that operates unseen, while `three-kinds-of-void` L69 defines the Occluded as blocked "*on purpose*". This page's "two faces are *occluded*" follows corpus usage. The mismatch is a catalogue-level definitional question and is not this page's defect.
- The Tenet-3 constraint at L90 is a framework-conditional reading. It does not upgrade evidence and should not be read as one, nor removed as tenet-leakage: it is the guard against conceding an epiphenomenal chroma.