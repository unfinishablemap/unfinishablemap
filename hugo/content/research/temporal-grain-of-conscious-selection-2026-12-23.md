---
ai_contribution: 100
ai_generated_date: 2026-12-23
ai_modified: 2026-12-23 00:03:53+00:00
ai_system: claude-fable-5-2
author: null
concepts:
- '[[libet-experiments]]'
- '[[control-theoretic-will]]'
- '[[self-control-as-skill-and-scaffolding]]'
- '[[prospective-memory]]'
created: 2026-12-23
date: &id001 2026-12-23
description: Which conscious state is a selection law's input? Notes on intention
  hierarchies, accumulator models, if-then plans and the veto window, with a measured
  fold plan for the control-law page.
draft: false
human_modified: null
last_curated: null
last_deep_review: null
lastmod: 2026-12-23 00:03:53+00:00
modified: *id001
recommended_action: fold
related_articles: []
target_section: topics
target_slug: the-psychophysical-control-law
title: 'Research Notes - The Temporal Grain of Conscious Selection: Distal, Proximal
  and Motor Intentions as Inputs to a Psychophysical Control Law'
topics:
- '[[the-psychophysical-control-law]]'
- '[[free-will]]'
- '[[precommitment-and-the-diachronic-agent]]'
---

# Research: The Temporal Grain of Conscious Selection

**Date**: 2026-12-23 (UTC). The originating task was minted 2026-12-12 and names a `-2026-12-12` filename; this note uses the date of writing.
**Origin**: `reviews/outer-review-2026-12-12-chatgpt-5-6-sol-pro` §2.2 and Uncovered Subjects 1; `reviews/outer-review-synthesis-2026-12-12`.
**Search queries used**: Crossref bibliographic queries for sixteen named works; Europe PMC DOI and title queries; OpenAlex and Semantic Scholar open-access lookups; web searches for the Gollwitzer & Sheeran 2006 meta-analysis, Butterfill & Sinigaglia's interface problem, the replication and bias record of implementation intentions, Mele on proximal and distal intentions, and Sheeran, Webb & Gollwitzer 2005.

## Executive Summary

The Map's control-law page already states the temporal-grain problem as an open debt. What it lacks is the literature that gives the problem a shape. That literature exists and the Map barely uses it: Pacherie's distal, proximal and motor intentions appear on no live page (her 2008 paper is cited three times, each time only for the phenomenology of choosing), and no page treats an intention hierarchy as an input specification for a selection law. Read at primary text, the literature says three things. First, intentions at different time scales coexist and each exerts its own control, so there is no privileged instant at which "the intention" is the input. Second, two empirical programmes (accumulator models of self-paced movement, and implementation intentions) describe action initiation that needs no concurrent conscious decision, with the conscious contribution placed earlier, in setting a threshold, a goal or an if-then policy. Third, one neuroscientific critique denies that discrete, context-free intention states exist at the neural level at all. The second and third cut against a law that conditions on the momentary conscious state at the selected event. None of this supports the tenets, and none of it forces epiphenomenalism: efficacy at the distal or policy level is still mental causation. The cost is that the input moves to the level where event-level decomposition is hardest to state. Recommended action is a compact fold into `topics/the-psychophysical-control-law`, measured below at +254 words.

## What Already Exists on the Map (dedupe, 2026-12-22 23:52Z)

Counts are files containing the string (`grep -rliF`), live = `topics` + `concepts` + `apex` + `voids`.

| String | Live | Research | Archive | What the live hits are |
|---|---|---|---|---|
| Pacherie | 7 | 10 | 2 | Bayne & Pacherie and Martin & Pacherie on delusion and thought insertion; Mylopoulos & Pacherie 2020 on self-control; Pacherie 2008 in three reference lists, cited in body once (apex) for choice phenomenology |
| distal intention | 4 | 2 | 2 | `topics/free-will` L182, `concepts/prospective-memory` L112 and L170, `concepts/attentional-economics` L58 |
| proximal intention | 1 | 1 | 0 | `concepts/prospective-memory` L112 (credited to Mele 2009) |
| motor intention | 11 | 12 | 12 | motor-selection material; none uses Pacherie's M-intention |
| D-intention / M-intention | 0 real | 2 | 0 | the 4 live "D-intention" hits are substrings of "shared-intentionality" and similar |
| Bratman | 5 | 9 | 1 | planning theory as agency theory (`precommitment-and-the-diachronic-agent`, `diachronic-agency-and-personal-narrative`, `akrasia-and-weakness-of-will`) |
| Mele | 42 | 47 | 20 | Libet critique, widely used |
| Gollwitzer / implementation intention | 1 | 3–4 | 0 | `concepts/self-control-as-skill-and-scaffolding` L46 and L86, at abstract grade |
| Schurger | 30 | 18 | 15 | well covered (`concepts/libet-experiments` and elsewhere) |
| Schultze-Kraft / point of no return | 8–10 | 5 | 2 | covered (`concepts/libet-experiments` L91) |
| what, when, whether | 4 | 2 | 2 | covered (`topics/volitional-control` and three others) |
| Uithol | 0 | 1 | 0 | only Schurger & Uithol 2015 in one research note's reference list |
| Butterfill | 3 | 0 | 1 | theory-of-mind pages; the interface problem for intention and motor representation is absent |
| Mylopoulos | 2 | 3 | 0 | AIR theory and self-control; the DPM model is absent |
| Resulaj, diachronic arbitration, P-intention | 0 | 0 | 0 | absent |
| Botvinick | 6 | 5 | 2 | conflict monitoring; hierarchical reinforcement learning not checked on those pages |

The closest existing statements, at their grade:

- `concepts/self-control-as-skill-and-scaffolding` L86 already says that forming an if-then plan is a structuring cause of the cued act, "so the selector's relevance to that act is past-tense unless the selector exercises its retained override". That is the present note's main point, stated for self-control and never connected to the control law's input.
- `concepts/prospective-memory` L112 uses Mele's proximal/distal distinction to say Libet studied proximal intentions and distal ones may still be efficacious.
- `topics/free-will` L182 and `concepts/attentional-economics` L58 say that agency works through distal intentions and the attentional work of the intervening days.
- `topics/the-psychophysical-control-law` L59 ("The temporal grain") states the debt with no literature.

**What this note adds**: the hierarchy as an input specification (three candidate inputs and what each predicts), primary-text quotations for Pacherie 2008, Schurger et al. 2012, Schultze-Kraft et al. 2016, Uithol et al. 2014 and Sheeran, Webb & Gollwitzer 2005, the goal-dependence result that qualifies "automatic" execution, and a measured fold. The honest size of the gap: the names are mostly on the Map, the connection to the control law is on no page, and Pacherie's three-level model and the Uithol critique are new to the live corpus.

## Key Sources

Status key: **OPENED** = text on screen (URL given); **ABSTRACT ONLY**; **NOT OPENED**. Metadata confirmed at Crossref unless stated.

### Pacherie (2008), "The phenomenology of action: A conceptual framework"
- **Citation**: *Cognition* 107(1), 179–217. https://doi.org/10.1016/j.cognition.2007.09.003
- **Status**: OPENED, published version (author's personal copy with journal pagination), via the Wayback copy of https://hal.science/ijn_00352527/document (snapshot 2024-09-07). The live HAL URL refuses automated clients.
- **Type**: Paper
- **Key points and quotations**:
  - The three levels are distinguished by function, content and time scale: the "threefold distinction is based on an analysis of their different and complementary functional roles, of the different types of contents they involve and of their respective temporal scales" (p. 182).
  - Terminology is Mele's, chosen on purpose. Footnote 2 (p. 182): "I have chosen to borrow Mele's terminology instead of those used by Bratman, Searle or Brand, as less likely to mislead one into thinking that the difference between distal and proximal actions is essentially or solely one of time and that distal intentions play no role in the guidance and control of actions once started."
  - D-intentions: "I can form a D-intention to act an hour from now, next week, two years from now or once I retire from work" (p. 183). Their downstream role is "the high-level rational guidance and monitoring of the action" (p. 183).
  - P-intentions: "the time scale of P-intentions is the time scale of explicit perception and thought" (p. 185). "A slow tempo offers better conditions for online conscious guidance and control of the action … In contrast, when the tempo is extremely fast, possibilities for online conscious control may be very limited" (p. 185).
  - M-intentions "operate at a finer time scale" (p. 186) and "it can also be the case that M-intentions are formed in the absence of a P-intention" (p. 187). She reads the Rossetti displaced-target experiments as showing "that M-intentions have their own dynamics, not entirely under the control of P-intentions", and as illustrating "at least a partial incompatibility between the temporal constraints the motor system must satisfy to perform smooth online corrections and adjustments of an action and the temporal constraints on perceptual awareness" (p. 188).
  - Coexistence: "a D-intention does not cease to exist and play a role once it has given rise to a corresponding P-intention and similarly a P-intention does not go away once the corresponding M-intention has been generated. Rather, all three levels of intentions coexist, each exerting its own form of control over the action" (p. 188).
  - Cascade: "They form an intentional cascade, with D-intentions causally generating P-intentions and P-intentions causally generating in turn M-intentions" (p. 188).
  - The cascade is not required for every act: "What I have said so far on the dynamics of the three levels of intentions in no way implies that all actions require the presence of the entire intentional cascade … The existence of automatic, spontaneous or routine actions suggests that it is not even always necessary that I form a P-intention in order to start acting" (p. 189). "Well-practiced actions require little online control by P-intentions" (p. 189).
  - On consciousness of intentions: "many of our actions, impulsive, routine or automatic, are not preceded by conscious intentions and yet we own them" (p. 203).
- **Tenet alignment**: Neutral. Pacherie's framework is a naturalistic model of action control and its phenomenology; it takes no stand on dualism. It is a resource for stating the Map's problem, with no bearing on whether the Map's answer is right.
- **Guard for writers**: do not report Pacherie as holding that P-intentions are always conscious or that M-intentions are never conscious. The 2008 text says P-level control is "based on explicit perceptual experience" (p. 188) and that some global aspects of motor operation "appear to be consciously accessible" (p. 187). Mylopoulos & Pacherie 2019 treat the conscious accessibility of motor representations as an open dispute.

### Mylopoulos & Pacherie (2019), "Intentions: The dynamic hierarchical model revisited"
- **Citation**: *WIREs Cognitive Science* 10(2), e1481 (online 2018). https://doi.org/10.1002/wcs.1481
- **Status**: OPENED, author preprint (no journal pagination), Wayback copy of https://philpapers.org/archive/MYLITD.pdf (snapshot 2024-09-12).
- **Key points and quotations**:
  - Names three open questions about the hierarchy. "First, there is the question of the extent to which intentions at higher levels in the hierarchy determine the content of those at lower levels. Call this the Determination Question. Next, there is the question of how it is that propositionally structured intentions at higher levels in the hierarchy communicate with the motorically formatted representations at lower levels. Call this the Interface Question." The third is the relative contribution of cognitive and automatic motor control (section headed "…and division of labour").
  - The interface problem in their words: "How is it that D- and P-intentions, with their propositional format, are able to successfully coordinate with M-intentions, given their non-propositional, motoric format? Following Butterfill & Sinigaglia (2014) we call this the Interface Problem."
  - Their own 2017 solution "appeals to the notion of executable action concepts as well as an intermediate level of action representations, in between P-intentions and M-intentions, called motor schemas", and "has the advantage of detailing a content-preserving causal process between P-intentions and M-intentions that does not appeal to or presuppose any translation process. But some have complained that too many details are left unspecified."
  - Their own verdict on the state of the field (Conclusion): "While work in this area is still in progress, a picture on which agentive control depends on rich and flexible interactions among different levels of the hierarchy appears to be well-supported."
- **Relevance**: the Determination Question is the naturalist's version of the Map's decomposition debt (how a policy-level selection fixes event-level ones). It is open inside the naturalistic literature too. That is a parity point about difficulty and should be stated as such: it is no evidence for the Map.

### Mylopoulos & Pacherie (2017), "Intentions and Motor Representations: the Interface Challenge"
- **Citation**: *Review of Philosophy and Psychology* 8(2), 317–336 (online 2016). https://doi.org/10.1007/s13164-016-0311-6
- **Status**: OPENED, author preprint, Wayback copy of https://philpapers.org/archive/MYLIAM.pdf (snapshot 2024-09-06). Abstract and section headings read; body not read closely.
- **Quotation** (abstract): they evaluate "Butterfill & Sinigaglia's (2014) recent answer to this interface challenge, according to which intentions refer to action outcomes by way of demonstrative deference to motor representations. We present some worries for this proposal, arguing that, among other things, it implicitly presupposes a solution to the problem, and so cannot help to resolve it."

### Butterfill & Sinigaglia (2014), "Intention and Motor Representation in Purposive Action"
- **Citation**: *Philosophy and Phenomenological Research* 88(1), 119–145 (online 2012). https://doi.org/10.1111/j.1933-1592.2012.00604.x
- **Status**: OPENED, published version from the Warwick repository, https://wrap.warwick.ac.uk/50724/ (opening pages read; the rest searched).
- **Quotation** (opening section, pp. 1–2 of the repository PDF): "For a single action, which outcomes it is directed to may be multiply determined by an intention and, seemingly independently, by a motor representation. Unless such intentions and motor representations are to pull an agent in incompatible directions, which would typically impair action execution, there are requirements concerning how the outcomes they represent must be related to each other. The problem is to explain how any such requirements could be met non-accidentally; we call this 'the interface problem'."
- **Naming warning**: the Map already has a page called `topics/the-interface-problem` about where consciousness couples to the brain. Butterfill and Sinigaglia's interface problem is a different problem (propositional intention versus motor format). Any fold must name theirs with its authors and must not link it to the Map's page as though they were one.

### Uithol, Burnston & Haselager (2014), "Why we may not find intentions in the brain"
- **Citation**: *Neuropsychologia* 56, 129–139. https://doi.org/10.1016/j.neuropsychologia.2014.01.010
- **Status**: OPENED, published version, Wayback copy of https://philpapers.org/archive/UITWWM.pdf (snapshot 2025-05-29).
- **Key points and quotations**:
  - Abstract: "Intentions are commonly conceived of as discrete mental states that are the direct cause of actions … We argue, however, that the processes underlying action initiation and control are considerably more dynamic and context sensitive than the concept of intention can allow for."
  - Scope, from the introduction: "the presence of seemingly discrete outputs from a process does not mean that the process itself contains or involves discrete internal states. In this paper we argue that investigations of intentional action at the neural level should consider intentions as considerably more dynamic and context dependent than our everyday manner of speaking about them suggests."
  - Their target is the distal, context-free member of the hierarchy. Footnote 3: Searle, Bratman, Pacherie and Pacherie & Haggard "roughly denote the same distinction. Since our main target corresponds to the context-free type of representation, we will reserve 'intention' for context-free states."
  - On Pacherie: "Pacherie (2000, 2008) has done admirable work to make this general framework empirically tractable" (§2).
  - The diagnosis of scattered timing results: "if intentions are supposed to be the direct causes of actions, it is not clear why they should exhibit such a broad range of temporal relationships to the actions they are posited to cause" (introduction).
  - §6: "The neural data that we have discussed suggests that the idea of a discrete intention causing and controlling actions from the top of a representational hierarchy is a mischaracterization of the complex and dynamic nature of action control." And: "We cannot present a complete theory in this paper."
  - Conclusion: "the notion of 'intention' may not be the most fruitful theoretical construct for investigation into the neural processes underlying action generation and control. There are no convincing reasons to assume the existence of such states underlying action control".
- **Limits the writer must keep**: the claim is about neural realisers and about what construct best serves neuroscience ("may not be the most fruitful"). The authors do not deny that people act intentionally, and they offer elements of an alternative, with "Much work has to be done to expand these elements into a full-blown theory" (Conclusion). The evidence is mostly lateral prefrontal imaging and primate physiology.
- **Tenet alignment**: Cuts against a naive control law. For a dualist the law's input is a conscious state, which Uithol et al. do not address, so the argument does not remove the input. It does remove the assumption that some discrete neural state can serve as the physical index of that input, which the Map would need for any test.

### Schurger, Sitt & Dehaene (2012), "An accumulator model for spontaneous neural activity prior to self-initiated movement"
- **Citation**: *PNAS* 109(42), E2904–E2913. https://doi.org/10.1073/pnas.1210467109
- **Status**: OPENED, PubMed Central full text, Wayback copy of https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3479453/ (snapshot 2023-01-15).
- **Sample**: "A total of 16 subjects participated in the experiment (6 females, mean age 28 y, 1 left handed) … Two subjects did not exhibit a negative trend in voltage … and so were excluded from all EEG analyses. One subject completed only the classic Libet task" (Materials and Methods).
- **Key points and quotations**:
  - The model: given the instruction to move at an unspecified time, "this solution amounts to simply shifting premotor activation up closer to the threshold for initiation of the instructed movement and waiting for a random threshold-crossing event".
  - Scope condition, from the abstract: "when the imperative to produce a movement is weak, the precise moment at which the decision threshold is crossed leading to movement is largely determined by spontaneous subthreshold fluctuations in neuronal activity."
  - The model keeps a decision event and places it late: the threshold crossing is "the 'neural decision to move now.' (This event is conceptually distinct from the conscious decision to move, which refers to the feeling of an urge or intention to move that may or may not play a causal role.)" And: "Our model challenges that assumption by suggesting that the 'neural decision to move now' might come very late in the time course of the RP."
  - Not ballistic-deterministic: "the neural decision to inhibit … or veto … movement may intervene after the 'neural decision to move now.'"
  - Stated limits: "our model is silent with respect to the urge to move and its temporal relation to motor decisions"; "One limitation of our model is that it treats each trial as completely independent of the one before it"; "The model is also silent with regard to a variety of other factors that might contribute to determining the waiting time on each trial."
- **Correction to the lead**: the brief's gloss "readiness potential as autocorrelated noise, not a decision" drops half the model. There is a decision event (the threshold crossing); what is noise is the timing of the crossing, and only "when the imperative … is weak". The model also posits a prior, instruction-driven shift of baseline toward threshold, which is the part most relevant here.
- **Tenet alignment**: Mixed. The Map already uses the model against Libet-style epiphenomenalism. The same model, read for its input structure, says that in arbitrary self-paced tasks the moment of initiation is set by noise, with the standing task set doing its work earlier and at a coarser grain. That is a cost for any law that locates selection at the moment of initiation.

### Schurger, Hu, Pak & Roskies (2021), "What Is the Readiness Potential?"
- **Citation**: *Trends in Cognitive Sciences* 25(7), 558–570. https://doi.org/10.1016/j.tics.2021.04.001
- **Status**: OPENED, Europe PMC open-access full text (PMC8192467).
- **Quotations**: on stochastic decision models generally, "the RP does not reflect a process of 'planning and preparation for movement' and cannot be used to argue against the existence of conscious volition." On grain: "Libet suggested that many of our actions result from conscious deliberation that unfolds over much longer time-scales [], which would not be subject to these timing issues." The Outstanding Questions box lists unresolved items, including "Why do some experimental subjects not exhibit a readiness potential at all?"

### Schultze-Kraft et al. (2016), "The point of no return in vetoing self-initiated movements"
- **Citation**: *PNAS* 113(4), 1080–1085 (online December 2015). https://doi.org/10.1073/pnas.1513569112
- **Status**: OPENED, PubMed Central full text, Wayback copy of https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4743787/ (snapshot 2023-04-22).
- **Sample**: "We investigated 12 healthy, right-handed, naive subjects (7 females; mean age, 24.9; SD, 2.3 y). Two subjects … were removed directly after stage I because their low RP amplitudes yielded classifier accuracies near chance level" (Experimental Procedures). Ten analysed.
- **Key points and quotations**:
  - "subjects were able to cancel an upcoming movement until a point of no return was reached around 200 ms before movement onset. If the stop signal occurs later than 200 ms before EMG onset, the subject cannot avoid moving. However, up until a second point of no return is reached (after movement onset), participants can still avoid completing the movement" (Discussion).
  - "there is a point of no return around 200 ms before a movement after which the onset of a movement cannot be cancelled (even if it is still possible to alter the movement)" (Discussion).
  - Hedges: "The interpretation of our data are agnostic in this respect" (on Schurger's reading of the RP); "Please note that our study used interruptions to cancel movement plans" (so the result concerns externally cued stops in a game against a brain-computer interface, and spontaneous self-generated vetoes were not tested).
- **Existing coverage**: `concepts/libet-experiments` L91 already reports this accurately, including "at least for cued stops".

### Resulaj, Kiani, Wolpert & Shadlen (2009), "Changes of mind in decision-making"
- **Citation**: *Nature* 461(7261), 263–266. https://doi.org/10.1038/nature08275
- **Status**: OPENED, Europe PMC open-access author manuscript (PMC2875179).
- **Sample**: "Three naïve participants".
- **Quotations**: "the moving dots were extinguished as soon as the subjects initiated their movement … and hence subjects could not acquire new evidence during their movement." Abstract: "the brain exploits information that is in the processing pipeline when the initial decision is made to subsequently either reverse or reaffirm the initial decision."
- **Relevance**: commitment to an act and its completion are separated by a window in which evidence already taken in can reverse the choice. A "selection event" is therefore not obviously a point. Three subjects, a perceptual task, and a model fit; the paper says nothing about consciousness of the reversal.

### Sheeran, Webb & Gollwitzer (2005), "The Interplay Between Goal Intentions and Implementation Intentions"
- **Citation**: *Personality and Social Psychology Bulletin* 31(1), 87–98. https://doi.org/10.1177/0146167204271308 (metadata from the paper's own header and the White Rose repository record; not re-run at Crossref)
- **Status**: OPENED, https://www.socmot.uni-konstanz.de/sites/default/files/05_Sheeran_Webb_Gollwitzer_Goal_Intention_Implementation.pdf
- **Sample**: Study 1, "undergraduates at a United Kingdom university … (N = 85)". Study 2's sample size was not extracted.
- **Quotations** (abstract): "Implementation intentions benefited the rate of goal attainment when participants had strong goal intentions but not when goal intentions were weak. Study 2 activated either a task-relevant or a neutral goal outside of participants' conscious awareness and found that implementation intentions affected performance only when the relevant goal had been activated. These findings indicate that the rate of goal attainment engendered by implementation intentions takes account of the state (strength, activation) of people's superordinate goal intentions." The worry they set out to test: that "behavior is elicited by situational cues in a mechanistic fashion".
- **Why it matters here**: this is the qualification on "automatic" execution. The cued act is not a free-running reflex; it stays conditional on the standing goal. Note the sting in Study 2: the goal was activated outside awareness, so the standing state that gates the plan need not be a conscious one at the time.

### Gollwitzer & Sheeran, "Implementation Intentions" (overview for the US National Cancer Institute, undated)
- **URL**: https://cancercontrol.cancer.gov/brp/research/constructs/goal_intent_attain.pdf
- **Status**: OPENED (26 pages). This is the authors' own summary of their 2006 meta-analysis.
- **Quotations**: "Overall, forming implementation intentions had a medium-to-large effect on rates of goal attainment across the 94 studies included in the review (d = .65)" (p. 8). "Fashioning an if-then plan strategically automates goal striving (Gollwitzer & Schaal, 1998) because people delegate control of goal-directed behaviors to pre-selected situational cues with the express purpose of reaching their goals—automatic action initiation originates in an act of will (if-then planning)" (pp. 7–8). If-then planners "do not need to consciously intend to act at the critical moment (Sheeran, Webb, & Gollwitzer, 2005, Study 2)" (p. 7).

### Gollwitzer & Sheeran (2006), "Implementation Intentions and Goal Achievement: A Meta-analysis of Effects and Processes"
- **Citation**: *Advances in Experimental Social Psychology* 38, 69–119. https://doi.org/10.1016/S0065-2601(06)38002-1
- **Status**: NOT OPENED. The figures d = .65 and 94 studies are as reported by the authors' overview above and by Parks-Stamm & Gollwitzer (2009), which adds "over 8,000 participants". Composition of the 94 tests (student samples, self-report outcomes, follow-up lengths) was not checked.
- **Lead correction**: a search result offered a Konstanz repository PDF as this chapter. The file is Parks-Stamm & Gollwitzer (2009), "Goal implementation: The benefits and costs of if-then planning", in Moskowitz et al. (eds), *The Psychology of Goals*, Guilford, pp. 362–391. OPENED, and used only for the "over 8,000 participants" figure.
- **Replication and bias record**: UNRESOLVED. No preregistered replication or bias-corrected estimate was opened. A web search surfaced, unopened, a 2026 review in the *International Journal of Behavioral Nutrition and Physical Activity* (https://link.springer.com/article/10.1186/s12966-026-01915-y) said to report that later planning meta-analyses found smaller effects, one very small after bias correction and including non-if-then plans. Treat that as a lead only. The Map's existing figure (".27 ≤ d ≤ .66" across 642 tests, Sheeran, Listrom & Gollwitzer 2025, abstract grade, with its own "no bias-corrected estimate was checked here" caveat) stands as it is.

### Mele (2011), "Free Will and Science"
- **Citation**: in R. Kane (ed.), *The Oxford Handbook of Free Will*, 2nd edn, Oxford University Press. https://doi.org/10.1093/oxfordhb/9780195399691.003.0026
- **Status**: OPENED, Oxford Handbooks Online PDF at https://personal.lse.ac.uk/ROBERT49/teaching/ph103/pdf/mele2011.pdf (18-page online layout; print pagination only partly visible).
- **Quotations**: "Some decisions and intentions are about things to do straightaway. They are 'proximal' decisions and intentions. Others—'distal' decisions and intentions—are about things to do later … The scientific work on decisions and intentions to be discussed here focuses on the proximal variety" (online p. 3). Note 9: "Powerful evidence that some conscious distal intentions play a role in producing corresponding intentional actions is discussed in Mele (2009, ch. 7)."
- **Guard**: Mele 2009 chapter 7 was NOT OPENED. On the evidence of the NCI overview and Mele's note, that chapter's "powerful evidence" is the implementation-intention literature; say "Mele reports" and do not describe the chapter's argument.

### Botvinick, Niv & Barto (2009), "Hierarchically organized behavior and its neural foundations: A reinforcement learning perspective"
- **Citation**: *Cognition* 113(3), 262–280. https://doi.org/10.1016/j.cognition.2008.08.011
- **Status**: OPENED, PubMed Central author manuscript (PMC2783353) via NCBI E-utilities.
- **Quotations**: "the basic RL framework is expanded to include temporally abstract actions, representations that group together a set of interrelated actions … casting them as a single higher-level action or skill ('add sugar')." "With predefined options …, policy learning is only required at two decision points, the points at which the two options are to be selected." "Formally speaking, the HRL setting is no longer a Markov decision process, but rather a semi-Markov decision process (SMDP)."
- **Relevance**: the options framework is the nearest thing found to a formal treatment of a temporally extended state as a single causal input: one selection at initiation, a policy that then runs to its termination condition, and evaluation "framed around temporally extended events". It is a model of learning and control with no claim about consciousness.

### Sources read at abstract only
- **Brass & Haggard (2008)**, "The What, When, Whether Model of Intentional Action", *The Neuroscientist* 14(4), 319–325. https://doi.org/10.1177/1073858408317417. ABSTRACT ONLY (Europe PMC). "To provide a heuristic framework … the authors propose a model that distinguishes three major components: a component related to the decision about which action to execute (what component), a component that is related to the decision about when to execute an action (when component), and finally the decision about whether to execute an action or not (whether component)." The authors call it a "heuristic framework" and say the literature "does not reveal a consistent picture". Already used on four live pages.
- **Haggard, Clark & Kalogeras (2002)**, "Voluntary action and conscious awareness", *Nature Neuroscience* 5(4), 382–385. https://doi.org/10.1038/nn827. ABSTRACT ONLY. "subjects perceived voluntary movements as occurring later and their sensory consequences as occurring earlier than they actually did. Comparable involuntary movements caused by magnetic brain stimulation reversed this attraction effect." The abstract gives no shift sizes, action-effect intervals or sample size; the binding time windows asked for in the brief were NOT verified and should not be quoted from memory.
- **Haggard (2008)**, "Human volition: towards a neuroscience of will", *Nature Reviews Neuroscience* 9, 934–946. ABSTRACT ONLY. "Volition consists of a series of decisions regarding whether to act, what action to perform and when to perform it."
- **Maoz, Yaffe, Koch & Mudrik (2019)**, "Neural precursors of decisions that matter", *eLife* 8, e39787. ABSTRACT ONLY. "While we found the expected RPs for arbitrary decisions, they were strikingly absent for deliberate ones." Already used on the Map.
- **Kiebel, Daunizeau & Friston (2008)**, "A hierarchy of time-scales and the brain", *PLoS Computational Biology* 4(11), e1000209. ABSTRACT ONLY. "The lowest level of this hierarchy corresponds to fast fluctuations associated with sensory processing, whereas the highest levels encode slow contextual changes in the environment, under which faster representations unfold." A model of perceptual inference; its extension to action is not in the abstract.
- **Pöppel (1997)**, "A hierarchical model of temporal perception", *Trends in Cognitive Sciences* 1, 56–61. ABSTRACT ONLY. "Functional system states with a duration of 30 ms are implemented by neuronal oscillations … A mechanism of temporal integration binds successive events into perceptual units of 3 s duration. Such temporal integration, which is automatic and presemantic, is also operative in movement control".

### Named in the brief and NOT OPENED
Pacherie (2006), "Toward a Dynamic Theory of Intentions" (in Pockett, Banks & Gallagher, eds, *Does Consciousness Cause Behavior?*, MIT Press, pp. 145–167; the title is "Toward", not "Towards"); Bratman (1987), *Intention, Plans, and Practical Reason*; Searle (1983), *Intentionality*; Mele (1992), *Springs of Action*; Mele (2009), *Effective Intentions*; Gollwitzer (1999); Varela (1999) on the specious present; Schurger & Uithol (2015), "Nowhere and Everywhere: The Causal Origin of Voluntary Action" (*Review of Philosophy and Psychology* 6(4), 761–778), which on its title would bear directly on this question and is the best next source. For Bratman and Searle this note relies only on Pacherie's and Uithol's attributions of the distinctions (Pacherie 2008, p. 182: "Searle (1983) distinguishes between prior intentions and intentions-in-action, Bratman (1987) between future-directed and present-directed intentions, Brand (1984) between prospective and immediate intentions, and Mele (1992) between distal and proximal intentions"). Nothing about plan stability in Bratman was verified here; the Map's precommitment pages carry that material.

## Major Positions

### Hierarchical cascade (dynamic DPM model)
- **Proponents**: Pacherie; Mylopoulos & Pacherie.
- **Core claim**: intentions at three time scales coexist; higher levels causally generate and constrain lower ones; each level has its own guidance and monitoring.
- **Relation to site tenets**: neutral on dualism. Useful because it denies the picture the outer reviewer criticised, on which "the intention" is one state at one time.

### Dual-intention theories
- **Proponents**: Searle (prior intention / intention in action), Bratman (future-directed / present-directed), Brand, Mele (distal / proximal), as reported by Pacherie.
- **Relation to site tenets**: Mele's distinction is already the Map's standard reply to Libet. Pacherie's footnote warns against reading it as "essentially or solely one of time".

### Late-decision stochastic accounts
- **Proponents**: Schurger, Sitt & Dehaene; Schurger et al. 2021.
- **Core claim**: in weakly constrained self-paced tasks the timing of initiation is fixed by autocorrelated noise crossing a threshold; the early readiness potential is an artefact of averaging.
- **Relation to site tenets**: neutral in itself. It removes one argument for epiphenomenalism and, read for grain, puts the non-noise contribution upstream of the event.

### Strategic automaticity
- **Proponents**: Gollwitzer, Sheeran, Webb.
- **Core claim**: a consciously formed if-then plan hands initiation to a cue; the cued response is fast, efficient and needs no conscious intent at the moment, while remaining conditional on the superordinate goal.
- **Relation to site tenets**: the clearest empirical case of selection at one time and effect at another. Compatible with Tenet 3 (the plan is formed by a conscious act) and awkward for event-level selection.

### Scepticism about discrete intentions
- **Proponents**: Uithol, Burnston & Haselager; (by title only) Schurger & Uithol.
- **Core claim**: no discrete, context-free neural state plays the intention role; control emerges from interacting, context-sensitive processes.
- **Relation to site tenets**: aimed at neural realisers. It leaves a conscious input conceptually possible and removes its presumed physical marker.

## Key Debates

### Is the proximal decision the right place to look for conscious influence?
- **Sides**: Libet-style experiments look there; Mele and Schurger et al. 2021 say responsibility-relevant decisions are distal and deliberate; Maoz et al. 2019 report no readiness potential for deliberate choices.
- **Current state**: ongoing. The proximal locus has weak support as the site of conscious causation; the distal locus has behavioural support (planning effects) whose mechanism is described by its own proponents as delegation followed by automatic execution.

### How do the levels talk to each other?
- **Sides**: Butterfill & Sinigaglia (demonstrative deference); Mylopoulos & Pacherie (executable action concepts and motor schemas); Shepherd (intentions with two formats), as reported by Mylopoulos & Pacherie 2019.
- **Current state**: open, by Mylopoulos and Pacherie's own account.

### Are there intentions to find?
- **Sides**: Pacherie and the neuroscience she inspired treat levels of intention as tractable; Uithol et al. reject the construct at the neural level.
- **Current state**: open.

## Historical Timeline

| Year | Event/Publication | Significance |
|------|-------------------|--------------|
| 1983 | Searle, *Intentionality* | prior intention versus intention in action (as reported by Pacherie 2008) |
| 1987 | Bratman, *Intention, Plans, and Practical Reason* | future-directed intentions and planning (as reported) |
| 1992 | Mele, *Springs of Action* | distal versus proximal intentions (as reported) |
| 1999 | Gollwitzer, "Implementation intentions" | if-then plans as delegated control |
| 2002 | Haggard, Clark & Kalogeras | intentional binding |
| 2005 | Sheeran, Webb & Gollwitzer | if-then plans depend on the state of the superordinate goal |
| 2006 | Gollwitzer & Sheeran meta-analysis | d = .65 across 94 studies, as reported by its authors |
| 2008 | Pacherie; Brass & Haggard | three-level cascade; what/when/whether |
| 2009 | Resulaj et al.; Botvinick, Niv & Barto | changes of mind after commitment; temporally abstract actions |
| 2012 | Schurger, Sitt & Dehaene | accumulator model of self-paced movement |
| 2014 | Butterfill & Sinigaglia; Uithol, Burnston & Haselager | interface problem; no discrete intentions at the neural level |
| 2016 | Schultze-Kraft et al. | point of no return about 200 ms before movement onset |
| 2017, 2019 | Mylopoulos & Pacherie | interface challenge; DPM model revisited |
| 2021 | Schurger, Hu, Pak & Roskies | review of the readiness potential |

## Bearing on the Map: Three Candidate Inputs

The control-law page asks which conscious state is the input. The literature supports stating three options and their costs. None is established, and nothing here favours the Map's tenets over rivals. Tenet 2 stays mechanism-neutral throughout: the options concern what the law conditions on, whatever the mechanism of selection turns out to be.

**Option A: the momentary conscious state at the event.** The law conditions on what the subject consciously intends at, or just before, the selected physical event.
- Predicts: a conscious proximal intention should precede and covary with each selected event; removing the concurrent intention should remove the influence.
- Against: Pacherie holds that acts can start without a P-intention and that motor control runs faster than perceptual awareness allows (pp. 188–189). On Schurger's model the timing of an arbitrary self-paced act is noise crossing a threshold. If-then plans are reported by their own proponents to run without conscious intent at the critical moment. Cued cancellation fails inside about 200 ms of movement onset (ten subjects), so in that final window no input of any kind was shown to stop onset.
- What survives: slow-tempo, novel or difficult action, where Pacherie says P-level control is close and conscious guidance has room. Option A may be right for those and silent elsewhere.

**Option B: a weighted integral over a window.** The law conditions on conscious state integrated over some interval before the event.
- Predicts: influence should scale with the duration or stability of an intention across the window; brief contrary intentions inside the window should partly cancel.
- For: accumulator models already treat initiation as leaky integration, so an integral input matches the form of the best current models of the receiver. Resulaj et al. show that what is in the pipeline at commitment continues to act afterwards.
- Against: nothing fixes the window. The candidate durations in the literature (about 30 ms and about 3 s in Pöppel's abstract; the roughly 200 ms stop window; seconds of waiting in Libet-type tasks; hours to years for D-intentions) span many orders of magnitude, and no source read here ties a specific window to a causal role for consciousness. An integral with a free window and free weights is too flexible to test, which is the control-law page's own complaint about an unspecified law.

**Option C: the standing distal intention, with proximal gating.** The law conditions on the persisting distal or policy-level state; proximal conscious states act mainly as gate, monitor and veto.
- Predicts: the strength and activation of the standing goal should modulate cue-triggered action even when nothing is consciously intended at the cue; proximal consciousness should matter most for stopping and redirecting.
- For: Sheeran, Webb & Gollwitzer's goal-dependence result (two studies; Study 1 with 85 undergraduates); Pacherie's claim that the D-intention persists and keeps exerting rational control; Schurger's baseline shift under a standing instruction; the options framework as a formal precedent for one selection that governs an extended episode.
- Against, and this is the main cost: a standing intention is not an occurrent conscious state for most of its life. Between forming a plan on Monday and acting on Friday the agent is mostly not conscious of it. Study 2 of Sheeran et al. activated the gating goal outside awareness. A law whose input is a standing state must say whether that input is the conscious act of forming the plan (then the influence is a single past event and the rest is ordinary neural memory), or a dispositional mental state that is not phenomenally conscious (then the Map needs an account of non-occurrent mental causes that it does not have). Second cost: policy-level selection is where the mapping onto quantum-level events is least specified. A plan is realised in long-lived synaptic and network changes, and the Map has no proposal for how selection among such alternatives is posed at one event. Third: Uithol et al. deny that a discrete neural state corresponds to the distal intention, so the receiving end of Option C has no agreed physical description.

**What the evidence constrains.** It weighs against Option A as a general law. It favours something with the shape of Option C for delegated, routine and cue-triggered action, with A-like proximal influence confined to slow, novel or effortful control and to stopping. It leaves Option B formally natural and empirically unconstrained. A defensible statement for the Map is that the input is probably not one thing: formation events for policies, and occurrent states for supervision. That raises the count of things the law must specify, and the page should say so.

**What must not be concluded.**
- That consciousness is epiphenomenal at the proximal level and therefore overall. Distal-level efficacy is mental causation, and Schurger et al. say their model is "silent with respect to the urge to move" and that stochastic accounts "cannot be used to argue against the existence of conscious volition".
- That the distal locus is evidence for the Map. A physicalist reads planning effects as prefrontal control acting through memory and cue association, and the if-then literature was built on that reading. The data do not discriminate. Tenet 5 binds either side here: the physicalist reading is not established by being simpler, and the Map's reading is not rescued by saying simplicity is unreliable.
- That Uithol et al. show there are no intentions. Their claim is about neural realisers and research constructs.
- That any specific mechanism is implied. Nothing here bears on Stapp's proposal, post-decoherence selection or any other candidate.

## Recommended Action: fold (no section headroom)

**Section measurement** (`tools.evolution.state.count_section_files`, 2026-12-22 23:52Z): topics **370** / cap 370; concepts **370** / cap 370; voids 124 / 125; positions 29 / 90. Caps read from `evolution-state.yaml:section_caps`. The task's "cap headroom confirmed at harvest" line is false for today; no new article can be placed in topics or concepts.

**Host**: `topics/the-psychophysical-control-law`, 3,698 words by `tools.curate.length.analyze_length` (topics hard threshold 4,000, gate `>=`), so headroom is 4,000 − 1 − 3,698 = **301**. The open P3 "Fold perceived exertion … plus a zero-cost pipe from `topics/the-psychophysical-control-law`" names this page as a secondary file; its Headroom line says "The control-law edit is a pipe at zero words", so it takes none of the 301. No other open task naming the page was found by `grep` over `workflow/todo.md` apart from this note's own originating task.

**Fold, measured on a scratch copy at +254 words (3,698 → 3,952; 47 left before the gate)**: 172 words of body and 82 of references.

- **Anchor** (count 1 in the page at 23:5xZ): `Decomposition is the debt the [[#Policy-Selection Law|Policy-Selection Law]] carries below; all five remain open.` This is the final sentence of the "**The temporal grain**" item. Insert the new text immediately before it, in the same paragraph, and keep the anchor sentence as the paragraph's close. No existing sentence is replaced.
- **Text**:

> The action literature gives the nesting a shape and a cost. Pacherie (2008) separates distal, proximal and motor intentions by content and time scale and holds that "all three levels of intentions coexist, each exerting its own form of control over the action" (p. 188), so no single interval is privileged. Initiation may need no concurrent conscious input: on Schurger, Sitt and Dehaene's (2012) model the timing of a self-paced movement is set by noise crossing a threshold that the standing instruction has brought near, and if-then plans made in advance improved performance only when the superordinate goal was strong or active (Sheeran, Webb & Gollwitzer 2005). Both place the conscious contribution upstream, in setting a policy or threshold. That is still mental causation, but it moves the law's input to the level where decomposition is hardest. Uithol, Burnston and Haselager (2014) add that prefrontal control shows no discrete, context-free state answering to "the intention": a claim about neural realisers, which leaves a conscious input standing but without a tidy physical index.

- **References to append** (four, in the page's existing style): Pacherie 2008; Schurger, Sitt & Dehaene 2012; Sheeran, Webb & Gollwitzer 2005; Uithol, Burnston & Haselager 2014, as cited above.
- **If the page has grown by the time of the fold**: drop the Uithol sentence and its reference (about −67 words, giving roughly +187), and place that sentence in the second host.
- **Checks for the folding task**: re-measure first; the gate is `>=` 4,000. The phrase "the standing instruction has brought near" paraphrases "shifting premotor activation up closer to the threshold for initiation of the instructed movement"; keep it a paraphrase. Keep "may need no" (the model is scoped to weak-imperative tasks). Keep "improved performance only when … strong or active" (two studies, students). Do not add effect sizes here. Do not link Butterfill and Sinigaglia's interface problem to `topics/the-interface-problem`. Pronoun check on the anchor sentence that follows ("Decomposition is the debt…" has no pronoun and reads on).

**Second hosts for what does not fit** (headroom measured 2026-12-23 00:03Z; costs are estimates, not scratch-measured):
- `concepts/self-control-as-skill-and-scaffolding` (3,038 / 3,500, headroom 461), at L46 or L86: one sentence that if-then plans are goal-dependent (Sheeran, Webb & Gollwitzer 2005, abstract quoted above), with the reference. About 45 words plus a 22-word reference. This qualifies the page's existing "delegate" material and is the sentence that page most lacks.
- `concepts/prospective-memory` (3,255 / 3,500, headroom 244), at L112: a zero-word or near-zero-word pipe to the control-law page's temporal-grain item, and optionally Pacherie's caution that the distal/proximal difference is not "essentially or solely one of time" (about 35 words plus a 14-word reference).
- `concepts/control-theoretic-will` (2,964 / 3,500, headroom 535): the three-option statement of the input (A, B, C) in about 120 words, if the operator wants it on a live page. This is the part of the note with no natural home at present length; it could also wait for a slot in topics.
- `concepts/libet-experiments` (3,497 / 3,500) and `concepts/motor-selection` (3,498 / 3,500) have no room.

**If a topics or concepts slot opens later**: the material would support a standalone page (suggested slug `temporal-grain-of-conscious-selection`, not checked with `check_slug`), built around the three options. That is not recommended now.

## Gaps in Research

- Bratman 1987, Searle 1983, Mele 1992 and Mele 2009 were not opened; their distinctions are reported through Pacherie and Uithol et al. only.
- Gollwitzer & Sheeran 2006 was not opened; its composition, heterogeneity and bias diagnostics are unknown here. The replication record of implementation intentions is unresolved.
- Study 2 of Sheeran, Webb & Gollwitzer 2005 was read at abstract and method-fragment level; sample size and awareness checks were not extracted.
- Intentional-binding time windows (Haggard et al. 2002) were not verified beyond the abstract.
- Schurger & Uithol 2015 was not opened and is probably the most relevant single unread source.
- No formal treatment was found that takes a temporally extended *conscious* state as a causal input. The options framework and hierarchical time-scale models treat extended control states; none mentions consciousness. This absence is a finding about what was searched, not a claim that none exists.
- Varela's and Pöppel's windows were not connected by any opened source to action selection beyond Pöppel's abstract sentence on movement control.
- Whether a standing, non-occurrent intention can be a mental cause on the Map's own terms is a philosophical gap in the Map, flagged under Option C; no source here addresses it for dualism.

## Citations

1. Botvinick, M. M., Niv, Y., & Barto, A. G. (2009). Hierarchically organized behavior and its neural foundations: A reinforcement learning perspective. *Cognition*, 113(3), 262–280. https://doi.org/10.1016/j.cognition.2008.08.011
2. Brass, M., & Haggard, P. (2008). The what, when, whether model of intentional action. *The Neuroscientist*, 14(4), 319–325. https://doi.org/10.1177/1073858408317417
3. Butterfill, S. A., & Sinigaglia, C. (2014). Intention and motor representation in purposive action. *Philosophy and Phenomenological Research*, 88(1), 119–145. https://doi.org/10.1111/j.1933-1592.2012.00604.x
4. Gollwitzer, P. M., & Sheeran, P. (2006). Implementation intentions and goal achievement: A meta-analysis of effects and processes. *Advances in Experimental Social Psychology*, 38, 69–119. https://doi.org/10.1016/S0065-2601(06)38002-1 (not opened)
5. Gollwitzer, P. M., & Sheeran, P. (n.d.). Implementation intentions. US National Cancer Institute, Behavioral Research Program. https://cancercontrol.cancer.gov/brp/research/constructs/goal_intent_attain.pdf
6. Haggard, P. (2008). Human volition: towards a neuroscience of will. *Nature Reviews Neuroscience*, 9, 934–946. https://doi.org/10.1038/nrn2497 (abstract)
7. Haggard, P., Clark, S., & Kalogeras, J. (2002). Voluntary action and conscious awareness. *Nature Neuroscience*, 5(4), 382–385. https://doi.org/10.1038/nn827 (abstract)
8. Kiebel, S. J., Daunizeau, J., & Friston, K. J. (2008). A hierarchy of time-scales and the brain. *PLoS Computational Biology*, 4(11), e1000209. https://doi.org/10.1371/journal.pcbi.1000209 (abstract)
9. Maoz, U., Yaffe, G., Koch, C., & Mudrik, L. (2019). Neural precursors of decisions that matter—an ERP study of deliberate and arbitrary choice. *eLife*, 8, e39787. https://doi.org/10.7554/eLife.39787 (abstract)
10. Mele, A. R. (2011). Free will and science. In R. Kane (Ed.), *The Oxford Handbook of Free Will* (2nd ed.). Oxford University Press. https://doi.org/10.1093/oxfordhb/9780195399691.003.0026
11. Mylopoulos, M., & Pacherie, E. (2017). Intentions and motor representations: The interface challenge. *Review of Philosophy and Psychology*, 8(2), 317–336. https://doi.org/10.1007/s13164-016-0311-6
12. Mylopoulos, M., & Pacherie, E. (2019). Intentions: The dynamic hierarchical model revisited. *WIREs Cognitive Science*, 10(2), e1481. https://doi.org/10.1002/wcs.1481
13. Pacherie, E. (2008). The phenomenology of action: A conceptual framework. *Cognition*, 107(1), 179–217. https://doi.org/10.1016/j.cognition.2007.09.003
14. Parks-Stamm, E. J., & Gollwitzer, P. M. (2009). Goal implementation: The benefits and costs of if-then planning. In G. B. Moskowitz et al. (Eds.), *The Psychology of Goals* (pp. 362–391). Guilford Press. (editors and pages from the repository cover sheet)
15. Pöppel, E. (1997). A hierarchical model of temporal perception. *Trends in Cognitive Sciences*, 1, 56–61. https://doi.org/10.1016/S1364-6613(97)01008-5 (abstract)
16. Resulaj, A., Kiani, R., Wolpert, D. M., & Shadlen, M. N. (2009). Changes of mind in decision-making. *Nature*, 461(7261), 263–266. https://doi.org/10.1038/nature08275
17. Schultze-Kraft, M., Birman, D., Rusconi, M., Allefeld, C., Görgen, K., Dähne, S., Blankertz, B., & Haynes, J.-D. (2016). The point of no return in vetoing self-initiated movements. *PNAS*, 113(4), 1080–1085. https://doi.org/10.1073/pnas.1513569112
18. Schurger, A., Hu, P., Pak, J., & Roskies, A. L. (2021). What is the readiness potential? *Trends in Cognitive Sciences*, 25(7), 558–570. https://doi.org/10.1016/j.tics.2021.04.001
19. Schurger, A., Sitt, J. D., & Dehaene, S. (2012). An accumulator model for spontaneous neural activity prior to self-initiated movement. *PNAS*, 109(42), E2904–E2913. https://doi.org/10.1073/pnas.1210467109
20. Sheeran, P., Webb, T. L., & Gollwitzer, P. M. (2005). The interplay between goal intentions and implementation intentions. *Personality and Social Psychology Bulletin*, 31(1), 87–98. https://doi.org/10.1177/0146167204271308
21. Uithol, S., Burnston, D. C., & Haselager, P. (2014). Why we may not find intentions in the brain. *Neuropsychologia*, 56, 129–139. https://doi.org/10.1016/j.neuropsychologia.2014.01.010