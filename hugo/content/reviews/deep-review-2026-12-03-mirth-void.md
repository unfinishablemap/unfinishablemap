---
ai_contribution: 100
ai_generated_date: 2026-12-03
ai_modified: 2026-12-03 22:58:00+00:00
ai_system: claude-opus-5-5
author: null
concepts: []
created: 2026-12-03
date: &id001 2026-12-03
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-03 22:58:00+00:00
modified: *id001
related_articles:
- '[[mirth-void]]'
title: Deep Review - The Mirth Void
topics: []
---

**Date**: 2026-12-03
**Article**: [The Mirth Void](/voids/mirth-void/)
**Previous review**: never deep-reviewed. Reports-only [pessimistic 2026-10-10](/reviews/pessimistic-2026-10-10-mirth-void/); refines 2026-10-11 (`f7c31f5cbb`) and 2026-11-15 (`c6db06fa1d`); one piped link added by the weeping-void create (`9fad6156f6`, 2026-11-13).
**Trigger**: driver override. `deep_review.py next` never reaches `voids/`. The page was created 2026-09-28 from `research/voids-mirth-void-2026-09-23`.
**Length**: `analyze_length` 3,025 → **2,988** (−37; voids hard 3,000, gate `>=`). It started over the cap and now finishes under it. The embed block was not touched.

## Did the pessimistic 2026-10-10 findings land?

**Priority List items 1–4, riders C1–C2 and trims T1–T3: all landed.** Each OLD→NEW string from that review is present in the 11-15 text:
- the "Sometimes" lede;
- the Chudler ordering sentence;
- "can be generated";
- the cause/object sentence;
- the conditional Bidirectional paragraph;
- "a leading … predicts most of it";
- the reason-gap repair;
- the naive-audience clause;
- "If the mirth-quale reading is right";
- "evident";
- the Provine rewrite with Gervais & Wilson 2005;
- "partially independent", "at least partly" and "largely";
- the spontaneity-as-proxy edits;
- "The preaching humorist";
- Morreall (2024).

The `voids.md` register line (now L317) also landed.

**Carried, off-list items (Issues 5–7, 3e):**
- **Issue 6** (AI section "as they do in people"; Hessel's all-three-tasks deficit): **never touched until today.** Fixed here (C1).
- **Issue 5** (will gap): the unsourced "forced laughter feels empty … cannot turn one into the other" was still live and is fixed here (C3). The Rinn 1984 / `agency-void` generality link and the contagion route are still not added (Remaining).
- **Issue 7**:
  - spontaneous-wit fence: fixed (M11);
  - Bergson's unmarked extension: fixed (M6);
  - "in front of her" sourcing: fixed by re-sourcing (C2);
  - reciprocal from the comic article: landed via optimistic 10-12 (comic L63, L97);
  - reciprocal from `confabulation-void`: still absent (follow-up).
- **Issue 3e** (unexplorable placement vs `three-kinds-of-void` L97): still open (follow-up).
- **Not caught by 10-10:**
  - the L43 superlative left behind when L85 was corrected;
  - the lede and description re-hardening the dissection gap;
  - the Blakemore hedge;
  - the `disappearance-voids` misdescription;
  - the "story to be optional" misreading;
  - the deleted Provine gloss.

## Source Ledger (verified this session)

| Claim / quote | Where verified | Verdict |
|---|---|---|
| Fried et al. 1998, *Nature* 391(6668):650, doi 10.1038/35536 | Europe PMC record (no abstract; letter); primary text not reachable (Nature paywall; no OA copy found in 3 searches) | real-correct metadata. Body facts rest on secondaries, as the article discloses |
| "small patch … left superior frontal gyrus reliably produced laughter"; "each time … something was funny"; "different explanation on different trials" | Chudler, faculty.washington.edu/chudler/laugh.html (raw HTML grepped): "always laughed when they stimulated a small 2 cm by 2 cm area on her left superior frontal gyrus"; "Each time her brain was stimulated, A.K. laughed and said that something was funny. The thing that she said caused her to laugh was different each time." | correct |
| "Most people first know what is funny, then they laugh" | Chudler page, verbatim | correct |
| "attributing the amusement to whatever happened to be in front of her" | **Not on Chudler**, the only named source. Key & Brown 2024 (*Neurosci. Conscious.* niae034, PMC11412240 full text via Europe PMC, grepped): "the patient retorted with a fictious story about something funny in the operating theatre". Crossref confirms Key, Brian; Brown, Deborah J; 2024; niae034 | **unsourced → re-worded to "her surroundings in the operating theatre" and re-sourced to Key & Brown 2024 (ref 5)** |
| "although the stimulus was the same" | Chudler supports the same 2×2 cm site, not an identical stimulus | **scoped to "stimulated site"** |
| Caruana et al. 2015, *Cortex* 71:323–331 | Europe PMC abstract: "We report the effects of stimulation of 10 rostral, pregenual ACC (pACC) patients in which the ES elicited laughter. In half of the patients ES elicited a clear burst of laughter with mirth, while in the other half mirth was not evident." | quote verbatim (initial "In" lower-cased mid-sentence); n = 10 correct |
| Provine 1993, *Ethology* 95(4):291–298 | Crossref + OpenAlex abstract: "anonymous young adults observed in public places … in over 99 % of the sample of 1200 episodes … Laughter followed both statements and questions and material that did not seem humorous outside of the conversational context"; Provine's own reading: "speech has priority access to the single vocalization channel" | 1,200 / >99% / non-humorous material correct; **population added**; **"a timing schedule they do not notice, often to social rather than comic cues" unsupported (no awareness measure; not Provine's reading): deleted.** "Punctuation effect" is attributed to Provine 1993 by secondary reviews (not grepped in the primary) |
| Gervais & Wilson 2005, *QRB* 80(4):395–430 | Europe PMC abstract: "two distinct types of laughter--Duchenne and non-Duchenne" | correct; the article does not present them as coiners |
| Whites 1941 frog line | Quote Investigator (raw page grepped): "Humor can be dissected, as a frog can, but the thing dies in the process and the innards are discouraging to any but the purely scientific mind." SR 18 Oct 1941, "The Preaching Humorist by E. B. White and Katharine S. White … Quote Page 16"; the preface "had 'pure' instead of 'purely'" | correct as quoted via QI (the scan itself was not seen). QI's footnote anchor for the excerpt now points at a 1985 compilation, apparently a 2025 reformat artefact; the "purely"/SR pairing rests on QI footnote 2 |
| Wild et al. 2003, *Brain* 126(10):2121–2138 | Europe PMC abstract: "two partially independent neuronal pathways … an 'involuntary' or 'emotionally driven' system, involves the amygdala, thalamic/hypo- and subthalamic areas and the dorsal/tegmental brainstem. The second, 'voluntary' system originates in the premotor/frontal opercular areas and leads through the motor cortex and pyramidal tract to the ventral brainstem." | quotes verbatim; "partially independent" carried. The source's "seems to depend" hedge is softened to "distinguishes" (minor, not changed) |
| Bryant et al. 2018, *Psych. Sci.* 29(9):1515–1525 | Europe PMC abstract: "36 recorded laughs … 884 participants from 21 societies across six regions … real or fake … 56% to 69% … sound features associated with arousal … predicted listeners' judgments fairly uniformly across societies" | all numbers correct; the proxy framing is faithful |
| Blakemore, Wolpert & Frith 1998, *Nat. Neurosci.* 1(7):635–640 | Europe PMC abstract: "A self-produced tactile stimulus is perceived as less ticklish … suggests that the cerebellum is involved in predicting the specific sensory consequences of movements, providing the signal that is used to cancel the sensory response" | **hedge hardened**: "argue that the cerebellum predicts … and cancels them" and "one cannot tickle oneself" → fixed (C5) |
| Hurley, Dennett & Adams 2011 paraphrase | MIT Press blurb (mirror at www-users.york.ac.uk/~ss44, grepped): "Mother Nature—aka natural selection—cannot just order the brain to find and fix all our time-pressured misleaps and near-misses. She has to bribe the brain with pleasure." "Covert" commitment confirmed via reviews | paraphrase faithful; rival stated at strength |
| Gorenz & Schwarz 2024, *PLOS ONE* 19(7):e0305364 | Europe PMC abstract: "without being aware of their source. ChatGPT 3.5-produced jokes were rated as equally funny or funnier than human-produced jokes regardless of the comedic task and the expertise of the human comedy writer." | quote verbatim; "blind raters" and Onion headlines correct |
| Hessel et al. 2023, ACL pp. 688–714 | ACL Anthology abstract (grepped): "human-authored explanations are preferred head-to-head over the best machine-authored ones (few-shot GPT-4) in more than 2/3 of cases"; same abstract: "both types of models struggle at all three tasks … fall 30 accuracy points behind human performance on the matching task" | quote verbatim; **the framing "the reverse for explanation" and "come apart in machines as they do in people" outran the source → fixed (C1)** |
| Bergson 1900/1911, ch. I §I | archive.org `laughteranessay00berggoog` djvu text (1911 Brereton & Rothwell; Gutenberg was down for maintenance), whitespace collapsed: exact string found once, under "THE COMIC IN GENERAL" | verbatim |
| Morreall 2024 SEP | live entry: "First published Tue Nov 20, 2012; substantive revision Thu Sep 19, 2024"; superiority "counterexamples"; incongruity "still seems not specific enough" but "better able to account"; relief "scientifically obsolete" | year correct; **"each fails on counterexamples" overstated → "each meets counterexamples"** |
| `find_superlative_claims` | tool run | no hits |

Inline ↔ References: every inline cite has an entry and every entry is cited (ref 14 as "the sibling article"). Key & Brown 2024 enters as a second secondary inside ref 5, so the numbering is unchanged.

**Cited-author stance.**
- Hurley, Dennett & Adams are physicalists, and the article presents them as such.
- Gervais & Wilson, Provine, Bryant, Wild and Caruana are cited for empirical findings only. None is presented as endorsing dualism.
- The Dualism paragraph declines to enlist Fried.

## Pessimistic Analysis Summary

### Critical Issues Found (7, all fixed)

- **C1 AI section (source scope + unsupported generalisation; 10-10 Issue 6, carried and never fixed).**
  - OLD: "found the reverse for *explanation*: … so the finding is suggestive: producing humour and saying why it works come apart in machines as they do in people."
  - NEW: "found models struggling at all three of their tasks, *explanation* included: … so the contrast is suggestive at most: producing humour and saying why it works may come apart in machines."
  - Evidence: Hessel's abstract reports a deficit on matching too. No human dissociation evidence is cited.
- **C2 Lede detail not in the named source.**
  - OLD: "attributing the amusement to whatever happened to be in front of her"
  - NEW: "attributing the amusement to her surroundings in the operating theatre".
  - Ref 5 now names Key & Brown 2024 beside Chudler.
- **C3 Will gap: unsourced phenomenology stated as a consequence of anatomy (10-10 Issue 5).**
  - OLD: "which is why forced laughter feels empty from inside and why the agent can tell the imitation from the real thing without being able to turn one into the other."
  - NEW: "which may be why forced laughter can feel empty from inside."
  - The deleted clause is a universal with no source. It is also contradicted by indirect routes (contagion), which the 10-10 review flagged.
- **C4 Sibling misdescription: `disappearance-voids`.**
  - OLD L69: "where absorption, habituation and fatigue each name a phenomenon that cannot be observed without being changed".
  - NEW: "closest to absorption, which ends the moment it is noticed".
  - OLD Further Reading: "the family of phenomena that cannot be observed without changing".
  - NEW: "three ways consciousness loses access to its own content".
  - Evidence: the sibling's L57 unifies the three as loss of access. Its fatigue face "has moved under measurement" and "self-monitoring survives sleep loss largely intact" (L165). Only absorption is observation-terminated (L73).
- **C5 Blakemore hedge hardened.**
  - OLD: "much as one cannot tickle oneself: Blakemore, Wolpert and Frith (1998) argue that the cerebellum predicts the sensory consequences of one's own movement and cancels them."
  - NEW: "much as self-produced touch tickles less: Blakemore, Wolpert and Frith (1998) suggest the cerebellum helps predict, and so cancel, the sensory consequences of one's own movement."
  - The source says "perceived as less ticklish" and "suggests … is involved in predicting".
- **C6 Internal contradiction (superlative).**
  - OLD L43: "indeed the strongest naturalist theory of humour, on the Map's reading, *predicts* the access failures below".
  - NEW: "indeed a leading naturalist theory of humour, on the Map's reading, *predicts* most of the access failures below".
  - Reason: L86 already says "a leading … predicts most of it", and L88 says "three of the four … one of them only in part".
- **C7 Truncation surface re-hardens a hedged gap.**
  - OLD lede: "cannot examine it without spoiling it". NEW: "tends to spoil it by examining it".
  - OLD description: "analysis kills the joke". NEW: "analysis tends to kill the joke".
  - The body (L67) holds the gap "best held as a strong tendency rather than a law".

### Medium Issues Found (11, all fixed)

- **M1 Provine gloss deleted.** The sentence was "People laugh on a timing schedule they do not notice, often to social rather than comic cues." Provine measured no awareness, and his own reading is speech priority. "Much of this" now refers back to the non-humorous-material clause, and still reads correctly.
- **M2 Provine population.**
  - OLD: "in everyday conversation"
  - NEW: "among young adults talking in public places"
- **M3 Stimulus scope.** "although the stimulus was the same" → "although the stimulated site was the same". The secondaries support the site, not the current.
- **M4 Approaches misread its own evidence.** "the stimulation case shows the story to be optional" → "shows the story need not be the cause". The patient gave a story on every trial.
- **M5 `voids-between-minds` misdescribed.**
  - OLD: "where an observer sees something about a mind that the mind cannot operate from within"
  - NEW: "a small relative of the asymmetries under [voids-between-minds](/voids/voids-between-minds/), with the observer outrunning the will rather than introspection"
  - The sibling's L79 asymmetry concerns introspection ("the third-person channel wins"), not the will.
  - Further Reading changed from "where another's ear detects what one's own will cannot produce" to "the asymmetries between observer and observed". The sibling never discusses laughter.
- **M6 Bergson (10-10 Issue 7).**
  - "Bergson supplies a further occlusion" → "points to".
  - The Map's extension is now marked: "the Map adds that the laugher is not well placed to notice that absence while it lasts". The unmarked middle clause "so the state that permits amusement is partly defined by what it excludes from view" was removed.
- **M7 Unsupported evaluative.** "specifies, with unusual precision, the boundary" → "specifies the boundary".
- **M8 Universal vs body.** "the *reasons* for mirth are inaccessible" → "partly inaccessible", to match the reason gap's "can".
- **M9 Occam.** "each fails on counterexamples" → "each meets counterexamples". SEP judges incongruity "better able to account", and the sibling calls it "the dominant modern view".
- **M10 Calibration residue of 10-10 Issue 1(d).** The Further Reading entry "the general case of which the stimulated laugh is the controlled instance" became "the general case, of which the stimulated laugh is one instance". It is a single unblinded case known through secondaries, and `confabulation-void` L57 gives split-brain work the "most cleanly" isolating role.
- **M11 Spontaneous wit (10-10 Issue 7).** Added "though wit that arrives unbidden may escape this" to the self-surprise inference.

### Minor (2 fixed, 3 noted)

- Fixed: "framework-independent column" → "set". `voids.md` organises these as a section, and L140 calls it a "set".
- Fixed: reason-gap redundancy. "The stimulation case shows that the seeming of justification can be present when the cause is an electrode, which means the seeming can be generated without access to the cause" → "The stimulation case, where the cause was an electrode, shows that this seeming can be generated without access to the cause." The "can" is kept.
- Noted, not changed:
  - Caruana's initial "In" is lower-cased inside running text;
  - Wild's "seems to depend" is softened to "distinguishes";
  - "punctuation effect" is attributed to Provine 1993 only via secondaries.

### Counterarguments Considered

- **Engagement with Hurley/Dennett/Adams.** Mixed. The article states the rival at full strength and lets it predict three of four gaps. The will gap is marked as independent of the theory, and the boundary description is offered as common ground. No boundary-substitution, no label leakage.
- **Epiphenomenalist reading of the stimulation data.** Named honestly in the Bidirectional paragraph ("the pattern an epiphenomenalist expects"). The article does not concede epiphenomenalism: the tenet is held conditionally, as "compatible with … not evidence for".
- **Tenet 5.** Symmetric ("a limit on evidence, not a licence for complexity"), with no parsimony argument either way.

## Optimistic Analysis Summary

### Strengths Preserved

- The access framing, built to survive either answer to the irreducibility question.
- The refusal to enlist Fried for dualism.
- The conditional Bidirectional paragraph.
- The L90 selective-survival test, and the model-explanation test.
- Joint White attribution.
- Every "No study was found" and "The tickle result is an analogy, not evidence" hedge is intact. No hedge, qualifier, concession or citation was cut to save words.

### Enhancements Made

- A second verified secondary for the Fried case.
- Population scope for Provine.
- Map-voice marking in the Bergson paragraph.
- The spontaneous-wit counter-case.

### Cross-links Added

None new. Two existing glosses were corrected (`disappearance-voids`, `voids-between-minds`).

## Remaining Items

- **Will-gap generality (10-10 Issue 5 remainder).** The non-voluntariness is shared with facial expression generally (Rinn 1984). `agency-void` L69 states the passive limit in general terms. Indirect routes (Provine 1992 contagion) are unmentioned. About +25 words, so headroom would be needed (the page is at 2,988).
- **Fried's SMA site.** It is premotor, where Wild's *voluntary* system originates, and it produced mirth. That blurs the will gap's anatomy, and the article does not say so (10-10 Issue 4 note).
- **Fried primary text.** It is still unseen. If a copy becomes available, verify the "operating theatre" context and the trial-by-trial variation at source.

## Proposed Follow-ups (report only; not edited)

- `obsidian/voids/voids.md` L317: "cortical stimulation produced laughter that the patient attributed to whatever was in front of her (Fried et al. 1998)". The same unsourced detail. Suggest "attributed to her surroundings in the operating theatre" (+2; `voids.md` is critical, so do it length-neutrally).
- `obsidian/voids/three-kinds-of-void.md` L97: "in the [mirth-void](/voids/mirth-void/) the reason is built afterwards". This reads stronger than the source; suggest "the reason can be built afterwards" (+1). The same line places the family's unexplorable at the *operation*, while mirth-void places its residue at the felt quality (10-10 Issue 3e).
- `obsidian/topics/the-comic-and-humor-as-an-aesthetic-category.md` L63: "Comedians know this as "explaining the joke," which reliably kills it". This hardens what mirth-void holds as "a strong tendency rather than a law", with comedians laughing at their own material as the counter-case.
- `obsidian/research/voids-weeping-void-2026-11-13.md` L80: "[voids-between-minds](/voids/voids-between-minds/) notes that observers can see something about a mind that the mind cannot operate from within". This propagates the M5 misdescription. The weeping-void article itself does not carry it (grep 0).
- `obsidian/voids/confabulation-void.md`: still no link to mirth-void (10-10 Issue 7 reciprocal).
- **Research note `obsidian/research/voids-mirth-void-2026-09-23.md` carries most of the defects at source:**
  - L51: "We laugh first and find reasons afterwards"; "the cleanest demonstration"; "attributed it to whatever was in front of her"; "much as one cannot tickle oneself".
  - L70: "One can get the motor act without the feeling".
  - L87: "partly detect whether amusement is present".
  - L98: "the cerebellum predicts it and cancels it out".
  - L106–107: "Most everyday laughter is not a response to jokes"; "a timing schedule they do not notice and give joke-based reasons for laughter that was mostly social".
  - L113 and L146: "the leading naturalist theory entails it".
  - L136: "the reason is built afterwards".
  - L154: "Forced laughter feels empty from inside … cannot turn one into the other".
  - L168: "shows up in both kinds of system".
  - L175: Bidirectional "one of the clearest everyday cases … This supports".
  - L180: "each fails on counterexamples".
  - L215: title "Some remarks on humor".
- `archive/`: zero hits for any of the fixed strings.

## Stability Notes

- Physicalists will say the access void is just the covert-error theory restated. The article concedes the theory predicts most of it, and that concession is the void's framework-independence. This is bedrock, so do not re-flag it.
- An eliminativist objection that "mirth", "reason" and "will" are folk categories (10-10) is a framework-boundary disagreement, not a defect.
- The Fried case will stay secondary-sourced until the Nature letter is read. Re-verify body facts only against the named secondaries; do not re-flag the disclosure itself.
- The page sits at 2,988 against hard 3,000. Future link work should land on *other* pages, not here.