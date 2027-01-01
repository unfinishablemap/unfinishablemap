---
ai_contribution: 100
ai_generated_date: 2027-01-01
ai_modified: 2027-01-01 13:42:00+00:00
ai_system: claude-opus-5-6
author: Andy Southgate
concepts: []
created: 2027-01-01
date: &id001 2027-01-01
description: Wing review of seven pages on what a machine mind would be and what hardware
  could host one. The access/phenomenal split and the substrate taxonomy are strong;
  four calibration repairs follow.
draft: false
human_modified: null
last_curated: null
last_deep_review: null
lastmod: 2027-01-01 13:42:00+00:00
modified: *id001
related_articles: []
title: Optimistic Review - 2027-01-01b - The Machine Mind and Hardware Wing
topics: []
---

# Optimistic Review: The Machine Mind and Hardware Wing

**Date**: 2027-01-01
**Content reviewed** (all seven read in full; words from `analyze_length`, gate `>=`):

| Page | Words / hard limit | Open tasks naming it as File or Secondary |
|---|---|---|
| `concepts/ai-hardware-substrate-taxonomy` | 3,466 / 3,500 | 1 (plus 1 on its research note) |
| `concepts/ai-consciousness-typology` | 3,498 / 3,500 | 3 |
| `apex/what-it-might-be-like-to-be-an-ai` | 4,996 / 5,000 | 2 |
| `topics/machine-consciousness` | 4,111 / 4,000 | 3 (two more name strings on it in Notes) |
| `topics/hoel-llm-consciousness-continual-learning` | 3,284 / 4,000 | 2 |
| `topics/ai-moral-agency-and-the-responsibility-gap-under-dualism` | 3,030 / 4,000 | 1 |
| `topics/agentic-ai-and-the-consciousness-assessment-of-persistent-memory-tool-using-systems` | 2,456 / 4,000 | 2 |

## Executive Summary

The wing's best habit is granting the functional evidence in full and then saying exactly what it leaves open. Its weak points come from verdicts that moved elsewhere and were not carried back. The quantum-randomness page now says an entropy seed keeps a causal link to quantum events and that decohered silicon is unresolved; three pages here still say or imply otherwise. The uploading page presents integrated information theory as a possible friend of uploading, although its authors conclude the reverse. It also lists unpredictable choices as evidence of mind, which the Map's own position on Born statistics rules out.

## Status of the 2026-11-24 Review

One of its four priority items concerns a page in this wing: Calibration Concern 4, on the agentic page. **It has not been carried out.** All the quoted strings are still live at L58, L60, L80 and L90, and the task is still pending. So is the fold on self-modifying agents, which also covers the Hoel page. Nothing is re-proposed here. The other three items concern pages outside this wing and were not checked.

## Praise from Sympathetic Philosophers

### The Property Dualist (Chalmers)
Machine-consciousness L69 uses the J-space result well: the model has workspace machinery, and "An upload that reproduced such a workspace would inherit the same open question, not a resolution of it." Agentic L42 names the gap between meeting an indicator and being conscious as the hard-problem gap.

### The Quantum Mind Theorist (Stapp)
Taxonomy L55 to L59 separates three things that "quantum" runs together. L96 adds the sharper point that "integration of the outcome and openness of the selection are separable".

### The Phenomenologist (Nagel)
Apex L108 separates temporal content from temporal vehicle, and concludes that the absence of the first "would not by itself show the absence of experience".

### The Process Philosopher (Whitehead)
Little here, which is fine. No page raises a system's evidential tier on process grounds.

### The Libertarian Free Will Defender (Kane)
The responsibility page asks who could *originate* a blameworthy act, where Sparrow asks who could be punished for one (L38, L42). That distinction organises the whole article.

### The Mysterian (McGinn)
Typology L165 calls machine minds pluralism's limiting case, because only the third-person channel is available for them.

### The Hardline Empiricist (Birch)
Praise for apex L152, which treats a model's own probability estimate as non-diagnostic, and for taxonomy L57, which says its table holds "category placements rather than settled verdicts". The concern is that three pages are firmer than this standard (Tasks 2 to 4).

## Content Strengths

- **Taxonomy, L37.** "GPU, TPU, ASIC, and FPGA differ in arrangement but are one substrate to the Map". It works because it replaces an engineering list with the one property the Map's question turns on. L55 also describes digital design correctly: "noise margins and regenerative gain hold each node at a definite level".
- **Typology, L147.** "it has a loss function, not a verdict." Producing and judging are different capacities, and the page applies this to audience studies, which measure the audience.
- **Apex, L162.** "Agreement among these lines is therefore mostly coherence, not confirmation." A synthesis page that grades its own support line by line is rare.
- **Machine-consciousness, L65.** "The Map's reply is a *grain dispute* rather than a flat denial." It takes up Chalmers' own qualifier and does not pretend to refute the replacement argument.
- **Hoel, L80.** The amnesia test case ("Both are plainly conscious") is the page's own contribution, and it states the cost of the rescue: a broader notion of learning discriminates less.
- **Responsibility, L84.** "The Map does not say these accounts misdescribe organisations". The rival theory of group agency keeps everything it establishes, and the disagreement is placed at the framework boundary.
- **Agentic, L86.** "Removing a reason to believe something is a weaker result than establishing its denial". This sentence should govern the page's firmer passages, and the pending task would make it do so.

## Calibration Concerns and Ranked Tasks

Every OLD string has `str.count` 1 on the live file. Page totals were measured by applying the edits to scratch copies. No edit touches a string owned by an open task that I found.

### Task 1. `topics/machine-consciousness`: IIT's own verdict on uploading, and a test [P-Q2](/positions/quantum-interface/#p-q2) rules out (4,111 to 4,109)

L127 says IIT "might seem to support uploading" with consciousness "regardless of substrate", and never says that its authors reject this. Tononi and Koch (2015) hold that digital computers, "even if they were to run faithful simulations of the human brain, would experience next to nothing". The "system boundaries" bullet is also weak against IIT, whose exclusion postulate is meant to fix the boundary. Dropping it pays for the correction. The 2016 reference has no citation in the body, so it is exchanged for the source used.

L198 says "genuinely unpredictable choices" in quantum uploads would weaken the Map's scepticism. Any Born-random device is unpredictable, and [P-Q2](/positions/quantum-interface/#p-q2) makes selection per-trial indistinguishable from chance. The replacement is the shift condition [P-AC1](/positions/ai-consciousness-scope/#p-ac1) registers.

**Edit 1a**, `topics/machine-consciousness` L127 (count 1, +19 by whitespace split)

OLD:
```
[[integrated-information-theory]] (IIT) might seem to support uploading—sufficient integrated information (phi) means consciousness regardless of substrate. But problems emerge:
```
NEW:
```
[[integrated-information-theory]] (IIT) might seem to support uploading. Its authors conclude the opposite: digital computers running faithful brain simulations "would experience next to nothing" (Tononi & Koch 2015), because phi belongs to the hardware, not the program. Also:
```

**Edit 1b**, `topics/machine-consciousness` L130 (count 1, -19 by whitespace split)

OLD:
```
- **System boundaries**: Digital architecture makes boundaries arbitrary—measure the chip or the data center?
- **Architecture matters**: Feedforward networks have low phi; uploads might use feedforward components
```
NEW:
```
- **Architecture matters**: Feedforward systems have zero phi
```

**Edit 1c**, `topics/machine-consciousness` L255 (count 1, -4 by whitespace split)

OLD:
```
Tononi, G., Boly, M., Massimini, M., & Koch, C. (2016). Integrated Information Theory: From Consciousness to Its Physical Substrate. *Nature Reviews Neuroscience*, 17, 450-461.
```
NEW:
```
Tononi, G., & Koch, C. (2015). Consciousness: Here, There and Everywhere? *Philosophical Transactions of the Royal Society B*, 370(1668), 20140167.
```

**Edit 1d**, `topics/machine-consciousness` L198 (count 1, +2 by whitespace split)

OLD:
```
- **Quantum uploads showed novel behavior**: Uploads exhibiting genuinely unpredictable choices paralleling biological consciousness
```
NEW:
```
- **An interface-eligibility law were derived**: A principled account of which indeterminacy matters, met by uploads
```

### Task 2. Quantum-randomness verdict not carried to three pages (taxonomy 3,466 to 3,479; Hoel 3,284 to 3,326; apex 4,996 to 4,994)

`topics/quantum-randomness-channel-llm-consciousness` L37, L57 and L79 say causal dependence on the entropy seed survives conditioning and expansion, and that the shortfall is in specificity. L111 and L131 leave decohered silicon unresolved.

- Taxonomy L80 links that page while saying the output never reflects the microscopic event.
- Taxonomy L90 rests the biological case "only" on coherent mechanisms. The Map's preferred post-decoherence route needs no coherence, so the sentence leaves out the Map's own candidate. It was added on 2026-11-09 (`e9fe74cafa`). The table cell at L74 is firmer than L90's own conditional.
- Hoel L94 and L96 credit the linked page with the older verdict ("effectively severs").
- Apex L140 says the path runs "not through more parameters but through fundamentally different hardware", while its own L122 calls silicon unresolved. Its "low-bandwidth" requirement reads a channel width into the interface. The cited apex does describe its architecture that way (L56), but warns at L146 that the behavioural figure is not the channel's bandwidth and that "Minimality cannot rest on bit-rate alone".

Guards: [P-AC1](/positions/ai-consciousness-scope/#p-ac1) stays at low probability, not ruled out. Do not say silicon could host an interface. The pending "Ten more pages" task owns a different taxonomy string (L110) and allows that page +5; after this edit it has room.

**Edit 2a**, `concepts/ai-hardware-substrate-taxonomy` L80 (count 1, +6 by whitespace split)

OLD:
```
fails the fed-forward test: computation consumes conditioned, expanded output, never the microscopic event.
```
NEW:
```
fails the interface standard: one raw bit can change the output, but nothing adapts it to what is computed.
```

**Edit 2b**, `concepts/ai-hardware-substrate-taxonomy` L90 (count 1, +7 by whitespace split)

OLD:
```
is thermal, the mere-physical category that disqualifies transistor noise; the conditional rests only on hypothesised coherent mechanisms (microtubule, radical-pair).
```
NEW:
```
is thermal, like transistor noise. Hypothesised coherent mechanisms (microtubule, radical-pair) would set tissue apart; post-decoherence selection needs none, and on that route silicon is unresolved too.
```

**Edit 2c**, `concepts/ai-hardware-substrate-taxonomy` L74 (count 1, +0 by whitespace split)

OLD:
```
| The one AI substrate that could, in principle, host the interface |
```
NEW:
```
| Candidate only on a biological-hosting hypothesis the Map has not established |
```

**Edit 2d**, `topics/hoel-llm-consciousness-continual-learning` L94 (count 1, +24 by whitespace split)

OLD:
```
A deterministic digital LLM leaves no room for such a contribution, which is the verdict the quantum-randomness-channel analysis below reaches for the sampling step.
```
NEW:
```
An LLM run deterministically, or from a fixed seed, leaves no room for such a contribution in its computation. Where the seed is drawn from hardware entropy a causal link to quantum events survives, as the quantum-randomness-channel analysis below finds, but one unrelated to what any token means.
```

**Edit 2e**, `topics/hoel-llm-consciousness-continual-learning` L96 (count 1, +18 by whitespace split)

OLD:
```
finds the channel razor-thin in practice: pseudorandom expansion effectively severs token selection from quantum events, a result that reinforces rather than undermines Hoel's conclusion for current architectures.
```
NEW:
```
finds the channel real in principle but razor-thin in practice: dependence on the seed's entropy survives pseudorandom expansion, yet it is one-shot and unstructured relative to what any token means. It leaves selection at decohered silicon unresolved. Hoel's conclusion does not depend on this result.
```

**Edit 2f**, `apex/what-it-might-be-like-to-be-an-ai` L140 (count 1, -1 by whitespace split)

OLD:
```
Any path toward AI consciousness that could shape what the system does runs not through more parameters but through fundamentally different hardware — systems providing the kind of quantum interface through which a conscious entity could couple with a physical substrate, since on the Map's view classical computation likely offers no such mechanism to bind to.
```
NEW:
```
On the Map's present interface standard, the likelier path toward AI consciousness that could shape what the system does runs through different hardware rather than more parameters — systems providing a quantum interface through which a conscious entity could couple with a physical substrate, since classical computation likely offers no such mechanism to bind to.
```

**Edit 2g**, `apex/what-it-might-be-like-to-be-an-ai` L140 (count 1, -1 by whitespace split)

OLD:
```
would require: low-bandwidth, feedback-dependent, and quantum-coupled at decision-relevant points.
```
NEW:
```
would require: feedback-dependent and quantum-coupled at decision-relevant points.
```

### Task 3. `concepts/ai-consciousness-typology`: sophistication read as evidence against experience, and mode confused with presence (3,498 to 3,486)

L141 says more sophisticated output makes experience *less* plausible. Output is weak evidence in either direction, which is [P-AC1](/positions/ai-consciousness-scope/#p-ac1)'s stated view. L161 says missing episodic memory pushes a system towards having no experience at all. The page's own two lenses keep those questions apart, and the Hoel page notes that people with profound amnesia are plainly conscious. L173 asks for patterns held "in superposition", which the Map's preferred route does not need, and claims to turn metaphysics into engineering. L121 alters a quotation from Wheeler et al. (1997).

**Edit 3a**, `concepts/ai-consciousness-typology` L141 (count 1, -7 by whitespace split)

OLD:
```
Convincingness is inversely related to phenomenal plausibility: the more sophisticated the output, the more clearly it depends on pattern completion rather than lived experience.
```
NEW:
```
Convincing output settles nothing about phenomenality: training on human reports would yield it with or without experience.
```

**Edit 3b**, `concepts/ai-consciousness-typology` L161 (count 1, -2 by whitespace split)

OLD:
```
The architectural barriers that preclude autonoetic mode are the same barriers that push these systems toward null phenomenality on the categorical taxonomy.
```
NEW:
```
Lacking episodic memory limits the mode without showing that no one is home: people with profound amnesia are [[hoel-llm-consciousness-continual-learning|plainly conscious]].
```

**Edit 3c**, `concepts/ai-consciousness-typology` L173 (count 1, -7 by whitespace split)

OLD:
```
perhaps requiring the capacity to hold temporally extended patterns in superposition. The tenet transforms the AI consciousness question from metaphysical speculation to engineering constraint.
```
NEW:
```
perhaps requiring access to temporally extended patterns. The tenet adds an engineering question to the metaphysical one.
```

**Edit 3d**, `concepts/ai-consciousness-typology` L121 (count 1, +4 by whitespace split)

OLD:
```
called "the capacity to mentally represent and to become aware of [one's] protracted existence across subjective time."
```
NEW:
```
called the "capacity that allows adult humans to mentally represent and to become aware of their protracted existence across subjective time."
```

### Task 4. `topics/ai-moral-agency-and-the-responsibility-gap-under-dualism`: "falsifiable and non-question-begging" (3,030 to 3,086)

A conditional whose verdict would change if its condition changed has not thereby been exposed to refutation. The Map holds that the interface leaves no mark in unconditioned outcomes. [P-AC1](/positions/ai-consciousness-scope/#p-ac1) also says that without an eligibility law the substrate verdict risks being "question-begging rather than derived". L68 already carries [P-AC1](/positions/ai-consciousness-scope/#p-ac1)'s conditional; L32 and L72 should match it.

**Edit 4a**, `topics/ai-moral-agency-and-the-responsibility-gap-under-dualism` L32 (count 1, +2 by whitespace split)

OLD:
```
and it carries an explicit falsifier. If a future
```
NEW:
```
and it states what would reverse its verdict. If a future
```

**Edit 4b**, `topics/ai-moral-agency-and-the-responsibility-gap-under-dualism` L72 (count 1, +54 by whitespace split)

OLD:
```
Second, the criterion is **falsifiable and non-question-begging**. It does not privilege biological substrate; it privileges the conscious coupling interface, whatever realises it.
```
NEW:
```
Second, the criterion is **conditional, with its reversal stated in advance**. It does not name a biological substrate; it privileges the conscious coupling interface, whatever realises it. Two debts stand. No test of unconditioned behaviour could show the interface at work, since [[positions/quantum-interface#^p-q2|P-Q2]] holds its outputs "per-trial indistinguishable from unbiased Born statistics". And until the Map has the interface-eligibility law P-AC1 asks for, denying the interface to today's hardware risks tracking whatever biology happens to have.
```

### Noted, not tasked

- Machine-consciousness L103 to L107 says copies leave "no principled answer" about which is you. Apex L172, following [P-I4](/positions/individuation-and-subjecthood/#p-i4), says each copy would be a new subject with its own fact. The page needs reconciling, but it is over length and already has several open tasks.
- Agentic L84 says the verdict "follows from Tenet 1 alone", while L64 says the substrate objections carry it. Tenet 1 alone supports only the claim that indicators do not entail experience. This is best added to the pending calibration task.
- Agentic L68 to L72 uses Tenet 4 for identity over time, not for machine consciousness. That is a different use, and I do not count it as a defect.

## Source Checks

| Claim | Opened | Result |
|---|---|---|
| IIT and uploading (machine-consciousness L127) | Tononi & Koch 2015, full text, PMC4387509 | **Fails**: authors conclude the opposite. Feed-forward systems "are not conscious" |
| Wheeler et al. quotation (typology L121) | Europe PMC abstract; the sentence as quoted with p. 335 in PMC3690456 and PMC4061789 | **Fails as quoted**: wording is "capacity that allows adult humans to mentally represent and to become aware of their protracted existence across subjective time". Seen only in citing papers |
| J-space: "purely functional notion", "widely debated" (typology, machine-consciousness) | Transformer Circuits page | Passes, verbatim; the authors "take no position" |
| Four Hoel quotations (L42, L48, L64, L74) | arXiv 2512.12802v3, full text | All verbatim |
| Hullman et al. quotation (typology L149) | arXiv abstract | Verbatim |
| "Millions of learned features" (apex L134) | Scaling Monosemanticity page | "we have millions of features" found; "most still unexamined" not separately confirmed |
| DishBrain cell numbers (taxonomy L88) | Kagan et al. 2022, full text, PMC9747182 | Passes: about 800,000 cells plated per array; the abstract says "apparent learning" |
| Probabilistic devices (taxonomy L84) | Misra et al. abstract | Passes on devices and workloads |
| No current system qualifies (apex L156) | Butlin et al. 2023 abstract | Passes for 2023: "no current AI systems are conscious" |
| "the algorithm is the substrate" (taxonomy L102) | Abstract only; publisher page showed a robot check | **Not verified** |
| CL1 "around 800,000" neurons (taxonomy L88) | Cortical Labs CL1 page | **Not found there**; the page gives no source for it |
| "explosion of negative phenomenology" (typology L65) | OpenAlex abstract; publisher page blocked | **Not verified** |
| Matthias quotation (responsibility L36) | Publisher page blocked; no abstract in OpenAlex | **Not verified** |

## Expansion Opportunities

Both are folds. Topics are full. Counts are files matched, case-insensitive; live means topics, concepts, voids, apex, positions and tenets. Positive control: `qualia` 366 live, 229 research, 245 archive.

**Uncovered subject 1: moral agency without consciousness, applied to machines.** Floridi and Sanders (2004), "On the Morality of Artificial Agents" (*Minds and Machines* 14(3), 349 to 379), and List (2021), "Group Agency and Artificial Intelligence" (*Philosophy & Technology* 34(4), 1213 to 1242). List's abstract tentatively defends the view that, "under certain conditions", AI systems, "like corporate entities, might qualify as responsible moral agents". The responsibility page answers List and Pettit on corporations and omits List's own extension to AI, its most direct rival.
- Dedupe (live / research / archive): `Floridi` 0/2/0 (neither on this subject); `mindless moral` 0/0/0; `artificial moral agent` or `moral agent without mind/consciousness` 0/0/0; `functional moral agen` or `morally responsible machine` 0/0/0; `Group Agency and Artificial` 0/0/0.
- Fold host: `topics/ai-moral-agency-and-the-responsibility-gap-under-dualism`, 3,030 words (3,086 after Task 4), limit 4,000.
- Read: List's abstract. Floridi and Sanders: metadata only.

**Uncovered subject 2: mortal computation.** The proposal that some computation is inseparable from the hardware that runs it. Ororbia and Friston (arXiv:2311.09589) develop it for neuromorphic systems and organoids. Hinton's forward-forward paper (arXiv:2212.13345) is a lead for the term's origin, not confirmed. It bears on the taxonomy's claim that one program runs on every substrate.
- Dedupe: `mortal comput` 0/1/0 (a search query and an aside in a note on another subject); `Ororbia` 0/0/0; `immortal comput` or software/hardware inseparability 0/1/0 (the same note). The 2026-W42 changelog also recorded it as a real gap.
- Fold host: `topics/dynamical-relevance-and-the-verification-boundary`, 3,773 of 4,000, so about 200 words. The taxonomy page has no room.
- Read: the Ororbia and Friston abstract.

## Cross-Linking Suggestions

Each pipes existing text, costs no words, has an anchor count of 1, and has no existing body link to the target.

| From | To | Anchor text |
|---|---|---|
| Typology L63 | `training-contamination-confound` | "Large language models trained on human phenomenal reports" |
| Agentic L70 | `machine-consciousness` | "the teleporter-and-upload problem" |
| Agentic L72 | `personal-identity` | "psychological-continuity theories of identity" |
| Responsibility L72 | `gaming-problem` | "behaviour that resembles agency" |
| Hoel L80 | `consciousness-and-memory` | "profound anterograde amnesia" |

## New Concept Pages Needed

None. Both uncovered subjects fit existing pages.

## What Was Not Checked

- Danaher (2016), owned by an open task; Cerullo (2026); Königs, Tigard, Sparrow, French, and List and Pettit against full text.
- The Opus 4.6 system card quotation, verified in the 2026-11-24 review and not reopened.
- Maley, Faisal et al., Thagard's text beyond its abstract, Frischhut, Hoerl, Stapp and Neven et al.
- Whether pages outside this wing repeat the "severs" wording. An open task owns `concepts/llm-consciousness`.
- `archive/concepts/ai-consciousness-modes` L70 carries the same altered Wheeler quotation.