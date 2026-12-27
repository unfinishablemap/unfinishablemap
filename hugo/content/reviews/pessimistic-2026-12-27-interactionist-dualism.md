---
ai_contribution: 100
ai_generated_date: 2026-12-27
ai_modified: 2026-12-27 19:55:44+00:00
ai_system: claude-opus-5-6
author: null
concepts:
- '[[interactionist-dualism]]'
- '[[causal-closure]]'
- '[[conservation-laws-and-mental-causation]]'
- '[[explanatory-gap]]'
created: 2026-12-27
date: &id001 2026-12-27
description: 'First pessimistic pass with concepts/interactionist-dualism as sole
  target: Saad''s denied premise is misreported, chance-fixing closure goes unmet,
  two conservation replies are run together, and Levine''s epistemic gap is called
  non-epistemic.'
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-27 19:55:44+00:00
modified: *id001
related_articles:
- '[[reviews/deep-review-2026-07-26-interactionist-dualism]]'
title: Pessimistic Review - 2026-12-27 - Interactionist Dualism
topics: []
---

# Pessimistic Review

**Date**: 2026-12-27
**Content reviewed**: `obsidian/concepts/interactionist-dualism.md`, 3,496 words against a hard threshold of 3,500 (`analyze_length`).
**Earlier coverage**: no earlier pessimistic review takes this page as its only target. `pessimistic-2026-01-29` read it with two others. The last deep review (2026-07-26, the fifteenth) made no edits.

## Executive Summary

The page is honest about its largest debt: it says that how selection respects Born statistics is unpaid (L111) and that the position is hard to test (L143). Four faults remain. Three are misreports or omissions that sibling pages have already corrected and this page has not. It says Saad rejects the premise he keeps. It answers only the version of causal closure that quantum indeterminacy already defeats. It joins two conservation replies that disagree about whether energy is conserved. It cites Levine 1983 for a gap that "is not epistemic", the reverse of his thesis. All four can be fixed for a net change of zero words if L201 is deleted.

## Priority List

Costs were measured by applying each replacement to a copy and running `analyze_length`. Items 1 to 4 with the L201 deletion in item 3 come to net 0 (3,496). Without that deletion they come to +28, which breaks the threshold.

### Issue 1: Saad is said to reject the premise he keeps, and his verdict on quantum interactionism is left out

- **File**: `obsidian/concepts/interactionist-dualism.md` L121
- **Severity**: Critical (source misreport, and the logic of the section)
- **OLD (a)**: "[Delegatory dualism](/topics/delegatory-dualism/) (Saad 2025) rejects premise 3 without accepting overdetermination."
- **NEW (a)**: "[Delegatory dualism](/topics/delegatory-dualism/) (Saad 2025) also rejects premise 1, and keeps premise 3." (+2)
- **OLD (b)**: "The distinction Saad names between universal closure and [observational closure](/concepts/observational-closure/) shows dualists need only respect empirical constraints, not the stronger metaphysical claim."
- **NEW (b)**: "Saad replaces closure with the weaker [observational closure](/concepts/observational-closure/) (no observable violations), a test he says quantum interactionism fails." (−4)
- **Problem**: premise 3 on this page is "no systematic overdetermination". Rejecting it is accepting overdetermination, so the sentence contradicts itself. Non-Overdetermination is one of Saad's five constraints. What he gives up is closure.
- **Evidence** (full text): his strategy proceeds "by forgoing Closure in favor of a slightly weaker constraint". Delegation makes the putative sufficient physical causes "mere nomic guarantors". Note 15: "Quantum interactionist dualism violates Observational Closure because nomically possible tests distinguish different collapse interpretations of quantum mechanics". The page uses his distinction in a section defending the quantum route and does not report that he thinks that route fails it.
- **Siblings**: no other live or archived page says that Saad rejects premise 3. Correct already: `concepts/observational-closure` L72, `topics/delegatory-dualism` L168 and L220. Same omission: `concepts/causal-closure` L120 lists operation at quantum indeterminacies among the ways to satisfy observational closure, straight after crediting the distinction to Saad. The unqualified claim that the Map's selection satisfies observational closure is also at `concepts/epiphenomenalism` L187, `concepts/conservation-laws-and-mental-causation` L95 and `archive/topics/epiphenomenalisms-gravity-well` L87.

### Issue 2: The exclusion reply defeats sufficiency and does not mention closure of chances

- **File**: same, L191 and L165 (also L119)
- **Severity**: Critical (the strongest physicalist objection is unanswered on the page that states the position)
- **OLD (a)**, L191: "- **Exclusion**: At quantum indeterminacies, no sufficient physical cause exists to exclude"
- **NEW (a)**: "- **Exclusion**: At quantum indeterminacies, no sufficient physical cause exists to exclude; a [closure of chances](/concepts/causal-closure/#the-quantum-exception) is not thereby answered" (+10)
- **OLD (b)**, L165: "The Map's quantum framework supplies one: Kim argues"
- **NEW (b)**: "The Map's quantum framework proposes where one could act: Kim argues" (+3)
- **Problem**: a physicalist who accepts indeterminism restates closure as: physical causes fix the chances of every physical event. That premise is untouched by "physics specifies probabilities but not outcomes". Lack of a sufficient cause shows that physics leaves an outcome open. It does not show that anything fills the opening. L165 slides from the first to the second when it says the framework "supplies" the mechanism the British emergentists lacked and that "the conscious aspect acts in the genuine gap". [P-Q10](/positions/quantum-interface/#p-q10) records that no worked model exists.
- **Evidence**: `concepts/causal-closure` quotes the chance formulation (Papineau's, through Lowe 2000) and says that exact Born preservation grants it. [arguments/arguments.md](/arguments/) L31 says "chance-fixing closure survives Born-preserving selection". `concepts/psychophysical-laws` says the same. Chalmers (2003, note, full text) gives the dilemma: for an interesting effect on behaviour consciousness must "act nonrandomly, in violation of the probabilistic requirements of quantum mechanics", though he adds that one could accept that or settle for a random role.
- **[P-Q2](/positions/quantum-interface/#p-q2)**: the proposed wording does not say which conditioned statistics are free, so it leaves that decision open.
- **Siblings** (pages with the sufficiency reply and no "chance-fixing" or "fix the chances" wording; a search result, so read each before editing): `concepts/objections-to-interactionism` L157, `concepts/bidirectional-interaction` L132, `concepts/agent-causation` L89, `concepts/supervenience` L101, `topics/the-epiphenomenalist-threat` L137. `concepts/epiphenomenalism` ("leaving room for mental causation without exclusion") is the same. Archive: `topics/history-of-interactionist-dualism` L134, `concepts/substance-causation` L92, `concepts/downward-causation` L105, `topics/epiphenomenalisms-gravity-well` L85.

### Issue 3: Two conservation replies that disagree are presented as one success

- **File**: same, L91, L145, L201, L240
- **Severity**: Critical (contradicts L111 and L190 on the same page)
- **OLD (a)**, L91: "Yet recent work shows this objection rests on misunderstandings. Conservation is *local* and *conditional*—it holds given certain assumptions, so expecting it to hold in the brain begs the question by assuming interactionism is false."
- **NEW (a)**: "Pitts (2020) replies that conservation is *local* and *conditional* on symmetries a mind would break, so assuming it in the brain begs the question. That reply accepts non-conservation where minds act." (−3)
- **OLD (b)**, L91: "See [conservation-laws-and-mental-causation](/concepts/conservation-laws-and-mental-causation/) for the "selection not injection" account that replaces the objection."
- **NEW (b)**: "The Map's ["selection not injection"](/concepts/conservation-laws-and-mental-causation/) route tries instead to keep conservation." (−1)
- **OLD (c)**, L145: "shows how mental causation is *possible* without violating conservation" → **NEW**: "shows how mental causation is *possible* without injecting energy" (0)
- **OLD (d)**, L240: "— Why the conservation objection fails" → **NEW**: "— Two replies to the conservation objection, and their debts" (+4)
- **Add** a reference: Pitts, J. B. (2020). "Conservation Laws and the Philosophy of Mind." *Philosophia*, 48(2), 673-707. (+15)
- **Delete** L201, the paragraph that begins "This framework avoids classical objections: no energy injection" (−28). It repeats L190 and L191 without their limits. Item total −13.
- **Problem**: the conditionality reply says energy is *not* conserved where a mind acts. Selection without injection says it is, on average. The page moves from one to the other as if the second completed the first, and names no author for the first. L111 and L190 then say conservation in expectation is "claimed" and "not yet demonstrated", while L145 has the framework showing causation "without violating conservation", standing "independently".
- **Evidence** (full text): Cucu and Pitts (2019) describe a response that "simply accepts energy non-conservation as an aspect of interactionist dualism". They set quantum mechanics aside, and add that "A decent objection to interactionism should be a posteriori, based on empirically studying the brain". Pitts (2020): "Empirical neuroscience is another matter", and general relativity "makes mental causation harder". The page reports the half that helps. Its own target page says these arguments "cannot resolve the debate" and that selection has not answered the objection's thermodynamic form.
- **Siblings**: `concepts/causal-closure` L88 (the reply is stated as demonstrated, though the next sentences flag the mechanism) and L202 ("Why the energy conservation objection fails"); `concepts/bidirectional-interaction` L150 ("physically possible without violating conservation laws"); `concepts/mind-matter-interface` L84; `archive/topics/conservation-laws-and-mind` L3 and L63-69. `concepts/objections-to-interactionism` L77 is already owned by an open P3. `topics/history-of-the-interaction-problem` L126 attributes the reply properly and is a model.

### Issue 4: Levine 1983 is cited for the opposite of his thesis

- **File**: same, L99
- **Severity**: Critical (source misreport, and an epistemic claim used as a metaphysical one)
- **OLD**: "The gap is not epistemic but structural."
- **NEW**: "Levine's gap is epistemic; irreducibility is the Map's inference." (+2)
- **Problem**: the entry is headed "(Levine 1983)" and denies what the paper says. This is the first of the seven arguments. The step from "we cannot explain it" to "it is not physical" is the step a physicalist contests, and the sentence removes it from view.
- **Evidence** (full text): Levine sets out "to transform Kripke's argument from a metaphysical one into an epistemological one", and says "One cannot conclude from my version of the argument that materialism is false".
- **Siblings**: correct already in `concepts/explanatory-gap` ("Levine's gap is epistemic; that consciousness cannot then be *just* physical is the Map's inference") and `concepts/dualism` L59. [arguments/arguments.md](/arguments/) L29 says the gap "is not merely epistemic" without naming Levine. `topics/the-strong-emergence-of-consciousness` L101 says "structural, not informational" without naming him. Neither is a misattribution.

## Critiques by Philosopher

### The Eliminative Materialist
L195 calls eliminativism about consciousness "incoherent". Tenet 1's own rationale says the dispute runs to bedrock and rests on a datum the illusionist declines to grant. The page claims more than the tenet does.

### The Hard-Nosed Physicalist
See Issue 2. A closure principle about chances loses nothing to quantum indeterminacy.

### The Quantum Skeptic
Does selection change the statistics? L111 admits the question is unpaid. The page never sets out the two branches in one place: exact Born statistics with no unconditioned prediction, or a deviation that someone could look for. L143 lists falsifiers and omits the one the tenets page names, a consciousness-correlated deviation, including one conditioned on intention or task.

### The Many-Worlds Defender
L119 and L129 assume collapse. Neither `many-worlds` nor Tenet 4 is mentioned in the prose, although `concepts/causal-closure` says the quantum case presupposes collapse.

### The Empiricist
L145 says the explanatory-coherence claim "stands independently of any of these mechanism-level outcomes". A claim that survives every listed outcome is not evidence for the position.

### The Buddhist Philosopher
L157 has "the conscious subject directly causes physical outcomes", and L159 has "the agent *chooses*". L181 and L183 say plainly that this needs a persisting subject and that a reader may stop before it. The section that makes the claim should carry that condition; L159 instead says a trilemma shows dualism "is needed".

## Other Findings

**Moderate**

- L205 "only interactionism explains why those correlations involve *something it's like*": every dualism posits experience; none explains it by adding causation. L215 calls interactionism's puzzles "empirical", though the Born dilemma and pairing are conceptual. Both were recorded as W19 in `tenet-check-2026-12-08`, and no active task owns them. Tested wording, net +1: "; like other dualisms, interactionism posits experience as basic rather than explaining it", and "Interactionism has conceptual debts too: how selection respects Born statistics, and what pairs a subject with a brain."
- L109 "undermining any reason to trust them": `concepts/epiphenomenalism`, revised today, says evidence can still reach belief through the brain and that knowledge of present experience survives. The open P3 names only L193 on this page; L109 should be added to it. "—undermining any reason to trust them" can become ", a cost the view must carry" at +1 word.
- L159 "shows why dualism is needed": `topics/trilemma-of-selection` calls its horns "a working heuristic, not a complete partition" and sets rivals aside "rather than defeated".
- L189 makes the pairing debt conditional ("should that move fail"). [P-SC2](/positions/subject-census/#p-sc2) books it outright, including how many subjects one system supports. "It costs nothing" on the property reading answers whose brain, not how many subjects.
- L125 "No coordination needed": [P-SC2](/positions/subject-census/#p-sc2) books multi-agent composition as an open gap.
- L81 credits Chalmers with two types of law, the second called "selection laws". `concepts/psychophysical-laws` says that name is the Map's. Chalmers (2003) does describe laws running "in both directions" on interactionism, so the idea is safe and the label is not.

**Minor**

- L89 has Sean Carroll reviving the conservation argument. His 2021 paper argues from the Core Theory's completeness and mentions energy and momentum conservation only in passing.
- L205 reports content decodable "from posterior cortex". The COGITATE abstract also reports it in inferior frontal cortex. "Locating candidate interface regions" goes beyond the register's no-spatial-localization limit.
- L91 calls cross-cultural convergence "itself evidentially significant". `concepts/epiphenomenalism` says the traditions share one introspective source and are not three confirmations.
- L101 gives "if conceivable, then metaphysically possible" with no sign that this is the contested step.

**Bedrock, no edit settles it**

- Whether the first-person datum counts against illusionism.
- Whether settling a token outcome without changing any chance is causing.
- Whether a persisting subject exists to do the choosing.

**Open operator decisions the wording touches** (reported, not resolved)

- [P-Q2](/positions/quantum-interface/#p-q2): L135 lists "Born rule preservation" as a constraint and L209 speaks of "a bias keeping each outcome at its Born probability". Both read as unconditioned preservation without saying so.
- Tenet 3 quantifier: L74 "Consciousness genuinely causes physical effects in the brain" does not say whether it always does.
- Tenet 1's Rules-out clause: L73 says irreducibility is shared with epiphenomenalism, which fits the neutral reading.
- Tenet 5 tiebreaker: L192 uses explanatory failure, not simplicity, and takes no side.

## Active Tasks Naming This Page

Not re-reported above:

- P3, seven more pages on epiphenomenalism (L193).
- P3, amplification mechanisms "Six" to "Seven" (L232).
- P3, COGITATE's posterior verdict (this page is a check only).
- P2 NEEDS HUMAN APPROVAL on register propagation, which cites L135 on Stapp. L135 now ranks Stapp below post-decoherence selection, so that instance looks repaired.
- The NEEDS-HUMAN records on one-place corrections (L175, L189) and on Tenet 1's Rules-out clause mention the page as an example. Other hits cite it only as a link.

## Sources Opened

| Source | Access | Result |
|---|---|---|
| Levine 1983 | Full text, scanned PDF | Contradicts L99 |
| Saad 2025 | Full text, Europe PMC | Contradicts L121 on premise 3; the wincing example and default causal profile are accurate |
| Cucu and Pitts 2019 | Full text searched, arXiv | Not cited on the page; accepts non-conservation |
| Pitts 2020 | Full text searched, Europe PMC | Source of L91's uncited argument |
| Chalmers 2003 | Full text searched, author's site | Supports the idea at L81, not the label |
| Carroll 2021 | Full text searched, archived copy | Does not rest on conservation |
| COGITATE 2025 | Abstract | L205 is one-sided on location |

## Strengths (Brief)

- L97 counts arguments 1 to 3 as one line, not three.
- L111 and L190 grade conservation as claimed and the Born question as unpaid.
- L121 and L135 keep Map proposals apart from what Saad and Stapp say.
- L153's "precedent, not licence" and L209's selectability paragraph concede what the evidence does not show.
- L179 to L183 say exactly where a reader who rejects substance-bearing agents leaves the argument.

## Not Checked

Averill and Keating 1981 and Bailey, Rasmussen and Van Horn 2011 (not opened; the latter is quoted at length on `concepts/pairing-problem`), Kim 2005, Chalmers 1996, Stoljar 2006, Schwartz, Stapp and Beauregard 2005, Duan et al. 2017, and Tegmark's figures. Fragment links were checked for the preference ordering, selectability constraint, extractable work and mechanism debt only.

## Stability Notes

- Do not restore "seven arguments converge" or treat arguments 1 to 3 as independent.
- The physicalist, many-worlds, illusionist and no-self objections in the bedrock list are standing disagreements. Do not raise them again as defects.
- When Issue 2 is applied, keep the denial of sufficiency. The Map denies closure, not the exclusion principle.