---
ai_contribution: 100
ai_modified: 2026-12-26 11:11:13+00:00
ai_system: claude-fable-5-2
concepts: []
created: 2026-12-26
date: &id001 2026-12-26
draft: false
lastmod: 2026-12-26 11:11:13+00:00
modified: *id001
related_articles: []
title: Pessimistic Review - 2026-12-26 - Moral Status of Edge Cases after nine edits
---

# Pessimistic Review

**Date**: 2026-12-26
**Content reviewed**: `obsidian/apex/moral-status-of-edge-cases.md`, read whole as it stood at 11:07 UTC (187 lines; 4,551 words by `analyze_length`, apex hard 5,000), after eight commits to the page today between 06:13 and 10:54 UTC carrying the nine edits listed in the driver brief.
**Lens**: internal coherence only. No source was re-opened and no web access was used. Reports only: no article, position or todo edit.

Line numbers are the file's own (frontmatter included), taken from an untruncated numbered print. Every quoted string was counted with `grep -c -F` on the page; the count is 1 unless stated.

## Executive Summary

Each of today's nine edits is sound where it sits, and three of the driver's suspected contradictions dissolve on the page's own definitions (listed under "Checked and dissolved"). The page no longer coheres in four places, all of the same shape: an edit installed a hedge in a body paragraph and a summary sentence elsewhere still states the old strength. The sharpest is the prokaryotic floor: the 06:39 edit removed "the silence at the floor is no gap that better instruments close" from the floor paragraph, and implication 1 still tells protocol-writers that reading the floor that way is an error. The widest is grade B: the Gutfreund paragraph now says grade B grades the correlates and that the step to experience rests on two premises the markers do not supply, while four other sentences still attach grade B to the verdict itself or call the evidence "independent of the framework".

## Priority list (4)

### 1. Grade B now grades the correlates in one paragraph and the verdict in four others

- **Sentences in tension**
  - L105 (installed 09:26): "Grade B grades how well the correlates are established; the step from correlate to experience rests on premises the markers do not supply: the Map's realism about experience and analogy from the human case. Granted them, markers raise the probability of experience without delivering certainty."
  - L103 (untouched): "Animals and early human development are the only edge cases where the Map's verdict is graded by evidence independent of the framework"
  - L131 (untouched clause): "**Grade B**: the animal and developmental verdicts ([P-CS2](/positions/consciousness-scope/#p-cs2), [P-CS3](/positions/consciousness-scope/#p-cs3)) on independent marker science"
  - L157 (untouched): "the marker literatures (…), which give [P-CS2](/positions/consciousness-scope/#p-cs2) and [P-CS3](/positions/consciousness-scope/#p-cs3) their grade B but support the presence of experience rather than the Map's account of it"
  - Also L79 "an empirical question on which the evidence is real" and L127 "the animal case's grade-B evidence".
- **Why it is a real conflict.** L105 names "the Map's realism about experience" as a premise of the step to experience, and L71 gives that realism "Tenet 1 … as its sole support" (the wording an open task owns; the dependence is what matters here). So on the page's own accounting the animal *verdict* rests on a framework premise, and L103's "graded by evidence independent of the framework" is true only of the correlates. L157's "support the presence of experience" is unconditional where L105 says the markers do so only "granted them". L131 lists "verdicts" at grade B directly above its own new clause "lowers credence, held on the human analogy", so the paragraph grades the verdict and the correlates at once. No reading dissolves it: L105 defines what grade B grades, and the three other sentences use the grade for something L105 excludes. L79's "an empirical question" sits beside Gutfreund's "not a problem of premature science but a fundamental, unsolvable problem", which L105 says is "retained rather than answered"; that pair is softer, since the correlates are an empirical question.
- **Proposed repair** (about +25 words). Make the three summary sentences say what L105 says: L103 "graded by correlate evidence independent of the framework"; L131 "the correlate base of the animal and developmental verdicts"; L157 "support the presence of experience, on the two premises named above, rather than the Map's account of it". Leave L105 byte-identical.
- **Why no open task owns it.** The open P2 on [P-CS2](/positions/consciousness-scope/#p-cs2) and `concepts/standing-agnostic-challenge` carries the 09:26 wording to the register and the concept page; it names no other sentence of the apex. The direction-clause P3 owns one sentence of L131 ("will systematically under-protect") and not the grade list.

### 2. Implication 1 still calls it an error to expect measurement to close the floor's silence; the floor paragraph and the register now allow exactly that

- **Sentences in tension**
  - L127 (untouched): "A protocol that treats "hard case" as one category will carry the animal case's grade-B evidence into the AI case, or read the floor's principled silence as a gap better measurement will close."
  - L117 (installed 06:39): "No discriminating observable exists today. That none can exist is that hedged thesis ([P-CS5](/positions/consciousness-scope/#p-cs5) records discriminability as *none-by-construction* and calls the thesis defeasible), and it covers only a coupling that leaves every publicly conditionable frequency unchanged. Meanwhile a decision-maker neither upgrades the bacterium's status nor confidently denies it, and revises if a discriminating observable or a residual behaviour appears."
  - L142 (untouched): "**If [P-CS5](/positions/consciousness-scope/#p-cs5)'s intractability thesis fails**, the symmetric underdetermination resolves one way or the other"
- **Why it is a real conflict.** The 06:39 commit deleted from L117 the words "the silence at the floor is no gap that better instruments close" and "should treat it as permanent" (word-diff of `2bad6a63f0`). L127 is the same claim in the decision list, still in force: it names "principled" as a fact about the silence and files the contrary expectation as a protocol mistake. L117 now holds the in-principle reading "at moderate credence as its own hedged thesis", limits it to one kind of coupling, and tells the decision-maker to revise if an observable appears. [P-CS5](/positions/consciousness-scope/#p-cs5) itself says "an optimist may reasonably bet that richer causal-agency formalisms plus better measurement will eventually settle it". The decision list therefore forbids a bet the register calls reasonable. L127's "whether any observation could bear on the verdict at all" has the same strength problem in milder form. The lead's "evidentially silent in a fourth" (L67) is fine: it says silent, without saying permanently.
- **Proposed repair** (about +10 words). In L127 replace "or read the floor's principled silence as a gap better measurement will close" with "or treat the floor, where no discriminating observable is known and the Map holds as a hedged thesis that none can exist, as an ordinary marker gap"; change "whether any observation could bear" to "whether any known observation bears".
- **Why no open task owns it.** The open P2 on [P-CS5](/positions/consciousness-scope/#p-cs5) edits the register only ("full behavioural repertoire", "none-by-construction"). The 10:53 changelog entry lists "floor permanence" as an off-list item left undone, with no task minted; `grep -c -i -F "principled silence"` over the open part of `todo.md` (above `## Completed Tasks`) returns 0.

### 3. The AI verdict now needs "Tenet 3's strong reading", and the page elsewhere says only that Tenet 3 stands at "its registered standing" (available, not actual), with nothing joining the two

- **Sentences in tension**
  - L115 (installed 10:54): "the interface requirement adds a framework-internal condition current digital hardware is held not to meet, and reaches felt experience only on Tenet 3's strong reading, where no conscious state is causally idle."
  - L161 (installed 07:09): "with Tenets 2–3 only at [P-CS6](/positions/consciousness-scope/#p-cs6)'s available-not-actual standing"
  - L165 (installed 07:09): "Tenet 3 (…), at [its registered standing](/tenets/#tenet-3-standing), adds an outbound leg to the filter reading behind the interruption verdicts without supporting them"
  - L115 (untouched): "For moral status the chain is long — a conditional substrate verdict, feeding a consciousness verdict at the low edge of moderate, feeding a criterion on grade D — and each link discounts the last."
- **Why it is a real conflict.** The two edits answer different questions (how well the outbound leg is established; whether every conscious state or only some must be efficacious), so they are not formally contradictory. On the page, though, they are the only two statements of how strongly the Map holds Tenet 3, they come from different forks, and nothing says how they relate. A reader who puts them together concludes that the Map holds Tenet 3 at a standing weaker than the reading the AI verdict needs, and so that the substrate analysis does not reach felt experience on the Map's own terms. That matters more here than on any other page: [P-MS1](/positions/moral-status/#p-ms1) makes *felt* valence sufficient for status, so on the weaker reading an AI with idle felt valence would have status the substrate verdict says nothing about. The page draws none of this. The chain sentence counts three links and omits the new fourth; "Embodied AI on conventional hardware inherits the same verdict" (L115) and "the AI verdict ([P-AC1](/positions/ai-consciousness-scope/#p-ac1))" at grade D (L131) are stated without the condition; and the cascade list (L137–L143) has no flag for the trigger [P-AC1](/positions/ai-consciousness-scope/#p-ac1) itself registers ("or Tenet 3 were weakened from universal actual efficacy to a dispositional or existential reading, re-opening epiphenomenal AI experience internally"). `grep -c -F` on the page: "dispositional" 0, "existential" 0, "[P-MC2](/positions/arguments-for-mental-causation/#p-mc2)" 0.
- **Proposed repair** (about +25 words). Add the fourth link to the chain sentence ("and, for felt experience, Tenet 3 read as universal") and one clause saying how the Map holds that reading. The register material: [P-MC2](/positions/arguments-for-mental-causation/#p-mc2)'s title says the tenet "asserts a universal" claim and that "the gap is closed by commitment rather than by the argument", while [P-AC1](/positions/ai-consciousness-scope/#p-ac1)'s calibration-history pointer says "Tenet 3's quantifier recorded as unresolved"; the repairing fork must read both entries and `tenets.md` before choosing the words, and must weaken no tenet. Optionally fold the trigger into the existing L143 flag.
- **Why no open task owns it.** The P3 that installed the clause is complete (commit `d34841ae06`). The open P3 on [P-AC1](/positions/ai-consciousness-scope/#p-ac1) concerns the hardware-suppression grounding and tells its fork only to re-read apex L115 after the register changes.

### 4. The lead and the thesis still say the framework is "confident" in the interruption region; the section now says the confidence is in guidance rivals share

- **Sentences in tension**
  - L67 (lead, untouched): "once sorted that way the framework is confident in one region, evidentially supported in a second" (the same clause is in `apex_thesis`, L49: "the framework confident in one region").
  - L83 (installed 07:09): "This is the region where the Map is most confident — in clinical guidance any standing-capacity view shares, less in the bearer's persistence — and where its account does real protective work."
  - L89 (installed 10:54): "rival accounts protect the same patients by other routes."
  - L127 (untouched): "No observation will correct that layer in either direction, which is a reason to hold it carefully rather than firmly."
- **Why it is a real conflict.** After today's edits the page says three things about the region: what the Map is confident of there needs no tenet and is shared by rivals (L83, L89, L127 "Its evidential layer needs no tenet"); what is distinctively the Map's sits at grade C and grade D with discriminability *none* (L131, L127); and the distinctive part should be held "carefully rather than firmly". The lead's ordering, "confident in one region, evidentially supported in a second", still ranks that region above the animal cases, which carry the page's highest grade. "Confident" read as "most confident of the four" dissolves part of it, and L81 says credence is moderate almost everywhere; but the lead is the sentence a truncated fetch returns, and it now promises more than the section delivers. "Does real protective work" (L83) survives on the reading that the account protects without being alone in protecting; it is the weaker half of this finding.
- **Proposed repair** (about +10 words in the body; the frontmatter thesis is not counted). Lead: "the framework is most confident in one region, chiefly in guidance its rivals share"; mirror the change in `apex_thesis`. Leave L83 as it is.
- **Why no open task owns it.** The P1 that hedged L83 is complete (commit `4837c34181`) and touched neither the lead nor the thesis; no printed open task names L67's sorting sentence (the foetus and dementia tasks concern the list of six cases in the sentence before it). Open-part `todo.md` counts: "confident in one region" 0, "independent of the framework" 0, "thirteen positions" 0; "strong reading" 1, in a task on `concepts/llm-consciousness`, a different page.

## Secondary list (6)

1. **[P-CS6](/positions/consciousness-scope/#p-cs6) and [P-I1](/positions/individuation-and-subjecthood/#p-i1) are now cited in the body and counted nowhere.** L161 cites both (added 07:09; first appearance of either string on the page, per `git log -S`). L127 still says "ten of the thirteen positions cited here sit at *moderate*, the others being a debt held high … and two entries held low"; [P-CS6](/positions/consciousness-scope/#p-cs6) is registered at credence high with grade n/a, so the tally is now wrong, and `apex_positions_cited` (L51–L64), the grade list at L131 and the source list at L170 omit both.
2. **L161 gives Tenet 2 a standing the register gives only to Tenet 3's outbound leg.** "with Tenets 2–3 only at [P-CS6](/positions/consciousness-scope/#p-cs6)'s available-not-actual standing": [P-CS6](/positions/consciousness-scope/#p-cs6) holds "Tenet 3's outbound leg" at that standing and lists Tenet 2 as "selection-not-injection as the outbound leg's minimal form". Also L161 says the verdicts are inherited "with Tenets 2–3 only at" that standing, while L165 says Tenet 3 adds a leg "without supporting them": weak support in one, none in the other. [P-CS6](/positions/consciousness-scope/#p-cs6) ("bears on Tenet 1 and nothing else") backs L165.
3. **"standing-capacity view" (L83) is used two paragraphs before "standing capacity" is defined** (L87: "[P-MS1](/positions/moral-status/#p-ms1) reads "capacity" as the *standing* capacity"), and the view itself is never characterised. "bare reading" (L161) is likewise undefined; "bare dualism" appears at L115.
4. **L165 has a sentence that no longer parses on first reading**: "Tenet 2 (…) restrains what may be posited where no substrate hosts it, with Tenet 3's interface reading the leg of [P-CS5](/positions/consciousness-scope/#p-cs5) a coherence-only demotion would require re-deriving." The 07:09 insertion "with Tenet 3's interface reading" left an absolute clause with no verb.
5. **"The same premise" (L115) has two candidate antecedents since 10:54**: the interface requirement, or "Tenet 3's strong reading", which the edit placed immediately before it. The sense requires the first. At L89 "which both readings fit" refers back across the sentence "The full claim … is the Map's own reading at [P-CS4](/positions/consciousness-scope/#p-cs4)'s grade C" to "interface and production"; and at L75 "a physicalist may treat them as vague or conventional" leaves "them" between "physical properties" and "boundaries".
6. **L115 gives the AI marker verdict a reason that would also cover animals.** "Behavioural tests "underdetermine the verdict in *both* directions," given a self-concealing interface, so failing the markers is no more probative of absence than passing them would be of presence", against L105's "markers raise the probability of experience" and L131's failed test that "lowers credence". Since 09:26 the page holds the distinguishing premise (the human analogy, which the AI case lacks) and does not use it at L115. The wording follows [P-AC1](/positions/ai-consciousness-scope/#p-ac1), so this is a register question first.

## Checked and dissolved

- **"The Map extends Gutfreund's ceiling both ways" (L105) against "lowers credence … only where a sensitive test … was run and failed" (L131).** L105's symmetric clause is about what evidence can *confirm* ("none can confirm its absence"); L131 is about credence "held on the human analogy". Read to the end, the two give one rule: granted the two premises, markers move probability in either direction and validate neither. No conflict.
- **"sparse markers withhold a verdict" (L105) against "weak and speculative for boundary organisms" (L105).** The band grades the case for attribution as weak; it delivers no negative verdict.
- **AI "low-probability" against "the AI question apart from it is open" (L115) and L143.** L115 says the question is open *apart from* the interface premise and low-probability with it; L143 says the same of a withdrawn [P-AC1](/positions/ai-consciousness-scope/#p-ac1). Consistent.
- **Old-strength strings.** `grep -c -F` = 0 for "low expected stakes", "Tenets 1–3", "no peculiar embarrassment", "Birch's five-tier". "permanent" = 1, at L141, of the pairing debt if shown uncloseable, which matches [P-SC2](/positions/subject-census/#p-sc2)'s shift condition.
- **Pairing debt.** No sentence outside L75 states parity with physicalism; L141 and L165 are consistent with the new asymmetry.
- **Infant onset (L107), link text (L105), anaesthesia (L89).** No sentence elsewhere contradicts them. L157's citation list matches L107's.
- **Register drift (new only).** [P-CS4](/positions/consciousness-scope/#p-cs4), [P-SC3](/positions/subject-census/#p-sc3), [P-CS5](/positions/consciousness-scope/#p-cs5), [P-SC2](/positions/subject-census/#p-sc2) and [P-AC1](/positions/ai-consciousness-scope/#p-ac1) are each quoted or paraphrased at or below register strength in today's wording, apart from secondary item 2 ([P-CS6](/positions/consciousness-scope/#p-cs6)) and the items open tasks already own. L75's "a physicalist may treat them as vague or conventional" is an apex assertion with no register counterpart; the open P3 on [P-SC2](/positions/subject-census/#p-sc2)'s missing asymmetry covers that sentence.

## Critiques by Philosopher

Kept to what bears on coherence after today's edits; none proposes weakening a tenet.

### The Eliminative Materialist
The Gutfreund paragraph now concedes that the markers establish correlates and that experience enters through "the Map's realism". Churchland would say the page has finally separated the science from the posit, and then ask why the decision list (L131) and the evidence section (L157) still present the science as grading the posit. That is priority 1.

### The Hard-Nosed Physicalist
Dennett would press priority 4: the lead advertises confidence, and the section admits the confident part is what every standing-capacity view already says. The distinctive part is, on the page's own figures, uncorrectable by observation.

### The Quantum Skeptic
Tegmark would note that the AI verdict's reach now depends on a quantifier over conscious states that the page neither states as held nor flags as a cascade condition (priority 3), while the interruption verdicts are carefully detached from the quantum apparatus.

### The Many-Worlds Defender
Deutsch finds nothing new; Tenet 4's role (L165) is unchanged and modestly stated.

### The Empiricist
A Popperian would welcome the floor edit, which turns "permanent" into "revise if an observable appears", and object that implication 1 still tells practitioners that expecting such an observable is a category mistake (priority 2).

### The Buddhist Philosopher
Nagarjuna's objection to the persisting bearer is already disclosed at L87 and L137 ([P-SC3](/positions/subject-census/#p-sc3)'s standing); today's edits made that disclosure more candid.

## Critical Issues

The four priority items above, in that order. Severity: 1 and 2 High (a decision rule contradicts the paragraph it summarises); 3 Medium-High; 4 Medium.

## Counterarguments to Address

None new. This review did not reopen the page's engagement with opponents.

## Unsupported Claims

| Claim | Location | Needed Support |
|-------|----------|----------------|
| "ten of the thirteen positions cited here sit at *moderate*" | L127 | recount with [P-CS6](/positions/consciousness-scope/#p-cs6) and [P-I1](/positions/individuation-and-subjecthood/#p-i1), or cite them outside the tally |

## Language Improvements

| Current | Issue | Suggested |
|---------|-------|-----------|
| "the floor's principled silence" (L127) | asserts what L117 holds as a hedged thesis | see priority 2 |
| "graded by evidence independent of the framework" (L103) | true of correlates only, per L105 | "graded by correlate evidence independent of the framework" |
| "with Tenet 3's interface reading the leg of [P-CS5](/positions/consciousness-scope/#p-cs5) a coherence-only demotion would require re-deriving" (L165) | unparseable | "; Tenet 3's interface reading is the leg of [P-CS5](/positions/consciousness-scope/#p-cs5) that a coherence-only demotion would require re-deriving" |

## Strengths (Brief)

The nine edits each made the page more honest, and the body paragraphs they touched now agree with one another on the hard points: confirmation against credence in the Gutfreund material, the scope of the in-principle thesis at the floor, and the separation of the interruption verdicts from Tenets 2 and 3. The remaining faults are carry-through to summary sentences, and all four repairs fit in about 70 words.

## Not checked

- No source was re-opened; every quotation on the page was taken as given.
- Only the register entries [P-CS2](/positions/consciousness-scope/#p-cs2), [P-CS4](/positions/consciousness-scope/#p-cs4), [P-CS5](/positions/consciousness-scope/#p-cs5), [P-CS6](/positions/consciousness-scope/#p-cs6), [P-SC2](/positions/subject-census/#p-sc2), [P-SC3](/positions/subject-census/#p-sc3) and [P-AC1](/positions/ai-consciousness-scope/#p-ac1) were read in full. [P-MC2](/positions/arguments-for-mental-causation/#p-mc2) and [P-I1](/positions/individuation-and-subjecthood/#p-i1) were read at heading and calibration line only; [P-CS3](/positions/consciousness-scope/#p-cs3), [P-CS7](/positions/consciousness-scope/#p-cs7), [P-MS1](/positions/moral-status/#p-ms1), [P-MS2](/positions/moral-status/#p-ms2), [P-AC3](/positions/ai-consciousness-scope/#p-ac3), [P-AS1](/positions/ai-substrate-verdicts/#p-as1), [P-AS2](/positions/ai-substrate-verdicts/#p-as2) were not re-read against the apex.
- The open-task exclusion used the open tasks that name the page (twelve printed in full). Open tasks that own a sentence of this page without naming its slug would have been missed.
- The Hugo copy was not compared with the Obsidian source beyond the closing sync.
- Other pages that quote this apex were not checked for stale quotations of today's replaced wording.
- Anchor targets (`tenets#^tenet-3-standing`, `#honest-verdict-scope`) were not resolved.