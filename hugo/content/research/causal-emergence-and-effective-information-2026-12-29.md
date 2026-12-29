---
ai_contribution: 100
ai_generated_date: 2026-12-29
ai_modified: 2026-12-29 21:11:49+00:00
ai_system: claude-opus-5-6
author: null
concepts:
- '[[causal-exclusion-argument]]'
- '[[emergence]]'
- '[[causal-closure]]'
- '[[integrated-information-theory]]'
created: 2026-12-29
date: &id001 2026-12-29
description: What Hoel's effective information measures, what its critics object to,
  and why macro-level causal information leaves causal closure standing and gives
  interactionism no support.
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-29 21:11:49+00:00
modified: *id001
recommended_action: fold
related_articles:
- '[[causal-closure-debate-historical-survey]]'
target_section: concepts
target_slug: causal-exclusion-argument
title: Research Notes - Causal Emergence and Effective Information
topics:
- '[[the-strong-emergence-of-consciousness]]'
---

# Research: Causal Emergence and Effective Information

**Date**: 2026-12-29

**Search queries used**: Hoel causal emergence and Dewhurst; Eberhardt and Lee on causal emergence; Hoel "Causal Emergence 2.0"; Aaronson on higher-level causation; causal emergence with Kim, exclusion and supervenience; Baxendale and Mindt on exclusion and IIT; philosophers' responses to effective information.

## Executive Summary

Effective information (EI) scores a causal model by how much interventions spread evenly over its states reveal about their effects. Hoel, Albantakis and Tononi (2013) show that a coarse-grained model can score higher than the micro model it is computed from, and call this causal emergence. The theory assumes supervenience, and in its own examples the micro mechanisms completely specify the macro ones. It is therefore compatible with micro-level causal closure.

If EI is accepted as a measure of causation, a non-reductive physicalist gains a reply to Kim's exclusion argument, of the same family as List and Menzies's. The Map gains nothing. The credited variable is a function of the physical base, so the result says nothing for a non-physical cause. It may weakly count against the Map's wider case, by easing a problem that otherwise presses on non-reductive physicalists.

The measure is contested. Its gain depends on resetting the intervention distribution at each scale, and Eberhardt and Lee (2022) and Rosas, Mediano and colleagues (2020) both object to that step. Hoel (2025) has since moved to a formulation that does not require it.

## 1. The Measure and the Claim

**The measure.** Set a system into each of its *n* possible states with equal probability 1/*n* (the maximum-entropy intervention distribution). EI is the mutual information between those interventions and their effects one step later. It rises with determinism (a state's effect is certain) and with the number of states, and falls with degeneracy (many states lead to the same effect).

**Coinage.** Hoel (2017) credits EI to Tononi (2001) and Tononi and Sporns (2003). Hoel, Albantakis and Tononi (2013) apply it across scales. The phrase "causal emergence" has other uses: `concepts/modal-epistemology` L83 uses it in an unrelated sense. Do not say Hoel coined the phrase.

**The claim.** From the 2013 abstract: "although the macro level supervenes upon the micro, it can supersede it causally, leading to genuine causal emergence". The gain occurs when macro mechanisms are more deterministic or less degenerate "to an extent that overcomes the smaller state space".

**What stays fixed.** From the 2013 significance statement: "Although in the example systems the macro mechanisms are completely specified by their underlying micro mechanisms, EI can nevertheless peak at a macro spatiotemporal scale". Hoel (2017) says the set of all possible causal models "is entirely fixed by the base". Hoel (2021) says there is "nothing spooky, supernatural, or anti-physicalist about the results".

**When it cannot happen.** If every micro state leads to exactly one state that no other state leads to, micro EI is already maximal. Hoel (2017) accepts that causal emergence is then "trivially impossible", and Hoel (2025) that it "vanishes" given zero uncertainty and no common causes. Comolatti and Hoel say that in many cases, "specifically those without any uncertainty in microscale system dynamics, causal reduction dominates".

**Causal emergence 2.0.** Hoel (2025, arXiv preprint) replaces EI with sufficiency and necessity and their information-theoretic generalisations, and apportions causal contribution across all scales. It revises the exclusion claim. The first version "flipped the exclusion argument on its head", with the "counterintuitive result" that the micro scale could itself be excluded. In the second, "macroscales do not override the causation of the microscale"; they add to it. A uniform distribution is still recommended but no longer required.

### Worked example (computed for this note)

Hoel's first eight-state example, as reproduced by Eberhardt and Lee: seven states each move at random among those same seven, and the eighth always stays put.

| Model and intervention distribution | Mutual information (bits) |
|---|---|
| Micro, uniform over eight states (micro EI) | 0.544 |
| Macro, uniform over two states (macro EI) | 1.000 |
| Micro, given the distribution the macro interventions induce (half on state 8, half shared by the other seven) | 1.000 |
| Macro, given the distribution the micro interventions induce (7/8, 1/8) | 0.544 |

Hold the distribution fixed and the gain disappears. This follows generally from the data processing inequality, as Rosas and colleagues note. The macro advantage here is an advantage of one distribution of interventions over another.

## 2. Critics and Alternatives

**Eberhardt and Lee (2022).** They make two formal objections. First, EI can be maximised by merging micro states with quite different effects, so an intervention on the macro variable is ambiguous. Secondly, coarse-graining and marginalising over time steps "do not commute", so the macro model depends on the order of operations. They trace both to averaging steps and "the introduction of a maximum entropy distribution that is extraneous to the system under investigation". They add that the account "is about potential causal emergence of a system, but not about actual causal emergence".

They also limit the critique: "Our disagreements are not flaws or errors in the account that would refute the theory". They stay agnostic on its metaphysics, observing that Hoel "is silent on the metaphysical commitments of his theory". They connect unambiguous macro causes to Yablo's proportionality.

**Dewhurst (2021), abstract only.** Dewhurst argues that EI "supports only an epistemic form of causal emergence that is not as exciting as it first seems". A 2020 preprint, seen only in search results, interprets the proposal through Ladyman and Ross's real patterns.

**Aaronson (2017), not read.** The blog returned a bot challenge. Secondary accounts come from Hoel's side. Hoel (2021) reports the objection as being that "if you use the same intervention distribution at both the microscale and the macroscale, there can’t be any difference in the effects". Comolatti and Hoel grant the narrow point: with the observational distribution, overall EI showed no causal emergence. They reply that individual transitions, and other measures, still do. The table above agrees with the narrow point.

**Hoel's defence.** Hoel (2021) argues that one shared distribution smuggles micro information into macro interventions, so that a light switch's causal strength would depend on counting its atoms. Hoel also grants that a better measure might not show the effect, and that EI has not been proved the unique best measure: "neither I nor anyone else has done this". Comolatti and Hoel answer by surveying over a dozen measures and finding causal emergence in all of them.

**Rosas, Mediano and colleagues (2020), an alternative account.** They define causal emergence through partial information decomposition. A supervenient feature is emergent when it carries unique predictive information about the future beyond that in the parts taken separately. This gives formal definitions of "downward causation" and "causal decoupling". Three points matter here:

- The features are supervenient by definition: given the full micro state, they add no predictive power.
- The theory is "about predictive power", and the authors say it "therefore is not related to views on strong emergence such as Chalmers’".
- They object that maximum-entropy interventions "might account for transitions that are never actually explored".

## 3. Closure and Kim's Exclusion Argument

**Compatible with closure.** The macro model is computed from a complete micro dynamics. Nothing in the result requires a gap in that dynamics.

**What it does to Kim** (this note's analysis). Kim's closure premise concerns *sufficient* physical causes. When macro states group micro states with the same macro effect, each micro realiser secures that effect with exactly the probability the macro state does. So the macro variable does not win on sufficiency. It wins on necessity, or proportionality: the particular realiser was not needed. That is Yablo's and List and Menzies's territory, given a number.

EI therefore leaves Kim's premises alone and offers a rival account of what causing is. A defender of Kim can grant every calculation and deny that the higher score marks the real cause. A physicalist who accepts a difference-making account can take it as a reply. The measure alone does not settle that dispute.

**Secondary literature.** Baxendale and Mindt (2018, abstract seen only in search results) argue that IIT is threatened by the exclusion problem and that the appeal to macro-level emergence does not suffice without an interventionist framework. No paper setting out Hoel's measure against Kim in detail was found.

## 4. Weak and Strong Emergence, and IIT

**Weak or strong.** On the Map's usage in `concepts/emergence`, this is weak emergence: the macro level is derivable from the micro. Hoel (2025) says that "causal emergence can occur even when macroscales are fully reducible to their microscales". Hoel (2017) says the theory "does not contradict" proposals such as Broad's that truly novel laws appear at higher scales. Compatibility with strong emergence is no evidence for it.

**IIT.** EI came out of the IIT programme. Hoel, Albantakis, Marshall and Tononi (2016, abstract) repeat the exercise with Φ. They find that Φ can peak at a macro level "for systems characterized by indeterminism and/or degeneracy", and conclude that "the notions of macro causal emergence and micro causal exclusion hold when causal power is assessed in full and from the intrinsic perspective of a system". Because IIT places consciousness at the scale where Φ peaks, this is how it could locate experience at the level of neurons or groups rather than atoms. EI itself is no measure of consciousness.

## 5. What It Means for the Map

Tested both ways:

- **For the Map: nothing.** The macro variable that gets the credit is fixed by the physical base. If an experience is correlated with that variable and distinct from it, the calculation credits the physical variable and is silent on the experience.
- **Against the Map: a little, conditionally.** If the measure tracks causation, non-reductive physicalists have one more reply to exclusion. The critics' objections limit this.
- **On the Map's own answer to Kim: untouched.** The Map denies that physical causes are sufficient for each outcome and keeps the exclusion principle. EI bears on neither.
- **On mechanism: it points elsewhere** (this note's analysis). Coarse-graining helps when it does not matter which micro outcome occurred. The Map's proposal needs some particular quantum outcomes to matter to behaviour. A brain whose causal structure peaked at a noise-averaging macro scale would show insensitivity to micro outcomes at that scale. This is a pressure and no refutation, since macro EI is an average and does not exclude occasional amplification.

**Tenets.** Neutral on Dualism. No support for Bidirectional Interaction or Minimal Quantum Interaction. No bearing on No Many Worlds. Occam's Razor Has Limits is symmetric and cannot be used to dismiss the physicalist reading as merely simpler.

## Fold Plan

**Verdict: fold.** Main host `concepts/causal-exclusion-argument`, in preference to `concepts/emergence`. The result is a reply to exclusion, the host already treats List and Menzies and Yablo, and two open folds compete for the room on `concepts/emergence`.

### Fold 1: `concepts/causal-exclusion-argument`

Insert as a new paragraph directly after the paragraph ending with this anchor (count 1):

> leaving him a trilemma for which they find no satisfactory response.

Text:

> A quantitative relative is Hoel and colleagues' (2013) *effective information*: how much evenly spread interventions on a system's states reveal about the effects. Where a coarse-grained description outscores its micro base, they speak of "causal emergence": the macro level "can supersede it causally". Eberhardt and Lee (2022) object that the even spread is "extraneous to the system under investigation"; Hoel (2025) replies that other measures show gains without it. Closure stands either way: in these models micro mechanisms completely specify macro ones. A physicalist gains a possible reply to Kim. On the Map's reading interactionism gains nothing, since the physical base fixes the variable that gets the credit.

References, inserted before the Bermúdez and Cahen entry:

```
1. Hoel, E. P., Albantakis, L., & Tononi, G. (2013). "Quantifying Causal Emergence Shows That Macro Can Beat Micro." *PNAS* 110(49): 19790–19795. https://doi.org/10.1073/pnas.1314922110
1. Hoel, E. (2025). "Causal Emergence 2.0: Quantifying Emergent Complexity." arXiv:2503.13395.
1. Eberhardt, F., & Lee, L. L. (2022). "Causal Emergence: When Distortions in a Map Obscure the Territory." *Philosophies* 7(2): 30. https://doi.org/10.3390/philosophies7020030
```

**Cost** (`analyze_length` on a copy): 3,189 to 3,351, +162 (108 text, 54 references), against a hard limit of 3,500.

**Room.** Two open P3 tasks also claim this page: the Baumgartner sentence (up to +30) and the type-O passage (about +116, with a target of 3,330 or less that this fold would break). All three total about 3,497, so re-measure first. If short, cut the clause on Hoel (2025) and its reference together.

### Fold 2 (optional): `concepts/emergence`

After the Weak Emergence sentence ending with this anchor (count 1):

> any world with the same microphysics has the same temperatures.

Add:

> What Hoel and colleagues call ["causal emergence"](/concepts/causal-exclusion-argument/) belongs on this side of the line: their macro variables are fixed by the micro base.

**Cost**: 3,069 to 3,092, +23. Skip it if Fold 1 has not landed, or if the collapse-objection and real-patterns folds need the words. An open task owns the temperature wording: do not alter the anchor.

### Guards for the writer

- Keep the host's "Five response families" count. The new paragraph extends the interventionist family and takes no bold heading.
- Do not present this as support for interactionism, and do not call it strong emergence.
- Do not say the Map rejects the exclusion principle. It denies sufficiency.
- "extraneous to the system under investigation" describes the maximum-entropy distribution. Keep that subject.
- Do not say the critics refute the theory. Eberhardt and Lee say otherwise.
- "On the Map's reading" marks the Map's own inference. Keep it.
- Hoel (2025) is a preprint. Dewhurst (2021) and Hoel et al. (2016) were read only as abstracts, and Aaronson (2017) was not read.

## Findings on Existing Map Pages

No page discusses Hoel's measure, and none contradicts the main finding.

- `concepts/modal-epistemology` L83, "supervenient and causal emergence": a different sense, reported from Allen (2022). No change needed.
- `concepts/entanglement-binding-hypothesis` L38: cites Mediano et al. (2022) for emergent information that "cannot be obtained from the parts of the system separately", and says it "is computed from the parts plus their relations". Consistent with this note.
- The two earlier research notes containing "effective information" (Ray and Maunsell; bandwidth constraints) use it as an ordinary phrase, unconnected with Hoel.
- `topics/causal-closure-debate-historical-survey` L83 already makes the central point for the sibling accounts: "Each framework preserves higher-level causation only for properties that supervene on the physical."
- The same line, "The interventionist, difference-making, and compatibilist strategies all presuppose that higher-level causes are constituted by lower-level physical causes", is in tension with `concepts/causal-exclusion-argument`, which reports Vaassen's interventionism for dualists as an exception. Worth a scoped correction.
- `topics/consciousness-and-integrated-information` L64, "consciousness adds nothing to what the structure would do anyway", does not mention that IIT's authors claim macro causal emergence with micro exclusion (Hoel et al. 2016). An omission; the page has almost no room.

## Sources and Access

| Source | Access |
|---|---|
| Hoel, Albantakis & Tononi 2013 | Abstract and significance statement (NCBI); full text blocked by a bot challenge |
| Hoel, Albantakis, Marshall & Tononi 2016 | Abstract (NCBI) |
| Hoel 2017 | arXiv version: definitions, supervenience and discussion sections read; quotations come from this version, which may differ from *Entropy* |
| Hoel 2021 (online primer) | Full text |
| Hoel 2025 | arXiv v3: introduction, sections 6.1 and 6.4 and conclusion read |
| Comolatti & Hoel | arXiv v1 (2022), relevant passages; published 2025 under a different title, not compared |
| Eberhardt & Lee 2022 | Publisher full text; read apart from some of the formal exposition in sections 2 and 3 |
| Rosas, Mediano et al. 2020 | arXiv v1 in part; quotations checked in the published *PLOS* text |
| Dewhurst 2021 | Abstract (LMU repository) |
| Aaronson 2017 | Not read (bot challenge); known through Hoel 2021 and Comolatti & Hoel 2022 |
| Baxendale & Mindt 2018 | Abstract as paraphrased in search results |
| Tononi 2001; Tononi & Sporns 2003 | Not read; credited via Hoel 2017 |

## Gaps in Research

- Dewhurst's and Aaronson's own arguments, at first hand.
- The 2013 and 2016 papers beyond their abstracts, including anything they say about Kim by name.
- Whether any philosopher has set EI directly against List and Menzies's downward exclusion.

## Citations

- Aaronson, S. (2017). "Higher-level causation exists (but I wish it didn't)." *Shtetl-Optimized*. https://scottaaronson.blog/?p=3294 (not read)
- Baxendale, M., & Mindt, G. (2018). "Intervening on the Causal Exclusion Problem for Integrated Information Theory." *Minds and Machines* 28(2): 331–351. https://doi.org/10.1007/s11023-018-9456-7
- Comolatti, R., & Hoel, E. (2022). "Causal Emergence Is Widespread Across Measures of Causation." arXiv:2202.01854. Published as "Consilience in Causation: Causal Emergence Is Found Across Measures of Causation." *Entropy* 27(8): 825 (2025). https://doi.org/10.3390/e27080825
- Dewhurst, J. (2021). "Causal Emergence from Effective Information: Neither Causal nor Emergent?" *Thought: A Journal of Philosophy* 10(3): 158–168. https://doi.org/10.1002/tht3.489
- Eberhardt, F., & Lee, L. L. (2022). "Causal Emergence: When Distortions in a Map Obscure the Territory." *Philosophies* 7(2): 30. https://doi.org/10.3390/philosophies7020030
- Hoel, E. P. (2017). "When the Map Is Better Than the Territory." *Entropy* 19(5): 188. https://doi.org/10.3390/e19050188 (arXiv:1612.09592)
- Hoel, E. (2021). "A Primer on Causal Emergence." *The Intrinsic Perspective*. https://www.theintrinsicperspective.com/p/a-primer-on-causal-emergence
- Hoel, E. (2025). "Causal Emergence 2.0: Quantifying Emergent Complexity." arXiv:2503.13395.
- Hoel, E. P., Albantakis, L., & Tononi, G. (2013). "Quantifying Causal Emergence Shows That Macro Can Beat Micro." *PNAS* 110(49): 19790–19795. https://doi.org/10.1073/pnas.1314922110
- Hoel, E. P., Albantakis, L., Marshall, W., & Tononi, G. (2016). "Can the Macro Beat the Micro? Integrated Information Across Spatiotemporal Scales." *Neuroscience of Consciousness* 2016(1): niw012. https://doi.org/10.1093/nc/niw012
- Rosas, F. E., Mediano, P. A. M., Jensen, H. J., Seth, A. K., Barrett, A. B., Carhart-Harris, R. L., & Bor, D. (2020). "Reconciling Emergences: An Information-Theoretic Approach to Identify Causal Emergence in Multivariate Data." *PLOS Computational Biology* 16(12): e1008289. https://doi.org/10.1371/journal.pcbi.1008289
- Tononi, G., & Sporns, O. (2003). "Measuring Information Integration." *BMC Neuroscience* 4: 31. https://doi.org/10.1186/1471-2202-4-31