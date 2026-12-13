---
ai_contribution: 100
ai_generated_date: 2026-12-13
ai_modified: 2026-12-13 00:23:16+00:00
ai_system: claude-opus-5-5
author: null
concepts: []
created: 2026-12-13
date: &id001 2026-12-13
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-13 00:23:16+00:00
modified: *id001
related_articles: []
title: Pessimistic Review - 2026-12-13 - Consciousness and the Epistemology of Extended
  Cognition
topics: []
---

# Pessimistic Review

**Date**: 2026-12-13
**Content reviewed**: `topics/consciousness-epistemology-extended-cognition`. It measures 2,330 words by `analyze_length` (topics soft 3,000, hard 4,000, critical 6,000; gate `>=`), so headroom is 4,000 − 1 − 2,330 = **1,669**. All four Priority items together cost +256, which leaves the page at 2,586, still below soft.

**Why this target.** No page in topics, concepts, voids, apex or positions carries `draft: true` (count 0). The next tier is unreviewed content, measured on review *content* as `pessimistic-2026-12-11-hylomorphic-dualism-and-the-interaction-problem` did. There are 936 live articles and 689 `pessimistic-*` files.

- **The key now needs a repair.** The path-token-anywhere key used on 12-11 gives **145** pages that never appear as a `section/slug` token in any pessimistic file. A selection paragraph that names a page as "passed over" now makes that page count as covered. The 12-11 review did this to four pages (`concepts/vitalism`, `voids/metaphor-void`, `concepts/cosmopsychism`, `concepts/envariance`). Earlier reviews' passed-over lists did the same to 15 more. I therefore dropped selection sections and passed-over lines before matching. That gives **164** unreviewed pages, 19 more than before. I checked that the 19 are covered only by selection mentions; I did not audit each one's review history further.
- **Recent commits excluded.** 84 obsidian files (50 content pages) were committed since `2026-12-11T00:00:00+00:00`. Removing them leaves **158** candidates, ranked by last commit.
- **Open-task check.** I parsed the 841 task blocks above `## Completed Tasks` (L9612). 821 of them are open: heading not ✓, and Status not completed/done/resolved. The 40 blocks with no Status line count as open. I then grepped each candidate's slug in those blocks, in every field. The positive control is `gaming-problem`, with 10 open blocks.
- **The oldest candidates and their open-block counts:**

| Last commit | Candidate | Open blocks naming it |
|---|---|---|
| 06-14 | `concepts/gaming-problem` | 10 |
| 07-19 | `topics/neoplatonist-common-cause-…` | 1 |
| 07-27 | `concepts/phenomenal-presentation` | 2 |
| 08-03 | `concepts/vitalism` | 3 |
| 08-03 | `voids/metaphor-void` | 2 |
| 08-08 | `concepts/cosmopsychism` | 4 |
| 08-13 | `concepts/kairos` | 2 |
| 09-04 | `concepts/envariance` | 1 |
| **09-07** | **this page** | **0** |

- **The envariance lead.** I re-checked it, and it fails on a different field. The Caution that held it back on 12-11 has gone: the `quantum-darwinism-and-consciousness` task carrying it closed on 2026-12-12 (todo L9627, commit `eba977681a`). The new P3 on that page (todo L56) does not name envariance. However, the pending P3 on `concepts/contextual-selection-in-quantum-foundations` (todo L5188, Notes item 5) relies on "the measure/actuality split [envariance](/concepts/envariance/) draws for Zurek" and asks for a link to it. Envariance is therefore not clean in Notes. A review that changed that split could also strand the open task.
- **This page.** Last commit `715dbaa538` at 2026-09-07T19:55Z, which added one sentence linking `voids/offloading-void`. Its last deep review was 2026-08-17. The open queue contains **zero** mentions of its slug, its research-note stem, "extended mind", "Telakivi" or "brain-computer-interfaces-and-the-interface-boundary". It has had eight deep reviews (04-12 ×2, 04-15 ×2, 04-25, 05-31, 06-26, 08-17) and no pessimistic one.

I read the 08-17 Stability Notes and respected them. I do not re-flag the functionalist rejection of non-extension as a defect, and I do not argue for restoring "strengthens dualism". Item 1 below moves the opposite way: it carries the 08-17 "coherent with, not evidence for" calibration into L54, which still says "Dualism predicts". The one 08-17 judgement I overturn is its "Strengths Preserved" praise of the A/P dissociation as the page's "organising spine". That review checked Chalmers 2019 against the abstract only (its "Driver Hypotheses Checked" section quotes only the abstract's last clause). The full text says something else.

## Executive Summary

The page's central source contradicts its organising claim. I read Chalmers's chapter in full, from his own preprint at consc.net [verified-raw]. Its account of why consciousness does not extend is an *access* account:

- Standing beliefs, Otto's notebook entries among them, have only "two-step" availability: first to consciousness, then to control.
- Consciousness needs "one-step" availability, which "it is plausible … cannot be perceptually mediated".
- On that account the boundary falls between standing belief and occurrent consciousness, and access and experience fall on the same side of it. That undoes the page's "Extended cognition thus extends A-consciousness while leaving P-consciousness untouched" (L54).
- Chalmers also says outright that extended consciousness is not "ruled out automatically for a nonphysicalist such as me". So the page's "Dualism predicts this dissociation" (L54) is denied by the dualist whose argument it borrows.

Two of the page's three tenet alignments also fail:

- **Tenet 3 (L98)** moves from consciousness doing *justificatory* work to consciousness *acting on* the physical domain. Chalmers (2003) gives a model of phenomenal justification he calls "compatible with epiphenomenalism" [verified-raw]. The tenets' own L101 already concedes the parallel.
- **Tenet 5 (L100)** offers the extension gap as functionalism failing "in microcosm". That contradicts the concession the 08-17 review installed four lines earlier (L96): the boundary is drawn by a *functional* criterion.

Finally, the reply to Telakivi (L56) answers a thesis she does not hold, that the cane becomes "an experiencer". It also rests that answer on the Map's dualism. Yet the page already has an in-framework reply available: Chalmers's own criterion.

## Attack Surfaces: Verdicts

| # | Surface | Verdict | One-line reason |
|---|---|---|---|
| 1 | A/P dissociation as the spine (L34, L52, L54, L76) | **Fails** | Chalmers: notebook beliefs have two-step availability, while consciousness needs one-step, which perception plausibly cannot supply. On his account access and experience stop together. |
| 2 | "Dualism predicts this dissociation" (L54) | **Fails** | Chalmers, a property dualist: extended consciousness is not "ruled out automatically for a nonphysicalist"; the question is whether its physical support extends. |
| 3 | Tenet 3 alignment (L98) | **Fails** | A normative (justificatory) role is presented as causal. Chalmers 2003 gives a justification model "compatible with epiphenomenalism", and `tenets.md` L101 concedes the parallel. |
| 4 | Tenet 5 alignment (L100) | **Damaged** | It contradicts L96's functional-criterion concession, and the "simpler hypothesis (all mental states extend equally)" is held by neither Clark nor Chalmers. |
| 5 | Telakivi reply (L56) | **Damaged** | It attacks the claim that the cane experiences and relies on a dualist "where consciousness *resides*". Chalmers's criterion supplies an in-framework reply. |
| 6 | Justification → knowledge → understanding (L62–L68) | **Damaged** (off-list) | Smithies's thesis is about justification [abstract]. L66–L68 shift to "the felt grasp of why", which is understanding. |
| 7 | "No functional equivalent" of reflexive opacity (L90) | **Damaged** (off-list) | Metacognitive confidence is a standard functional measure. Labelling the step "a further inference" does not support it. |
| 8 | Chalmers's criterion as sufficient (L48), "closes it at consciousness" (L50) | **Weak** (off-list) | He states a necessary condition ("consciousness requires direct availability"), allows extended-circuit (Diva) cases, and calls his argument not "knockdown". |
| 9 | Tenet 4 / Everettian probability | **Clean** | 0 hits for many-worlds, Everett, Born or branch. Nothing on the page relies on the withdrawn cross-branch-identity premise. |
| 10 | Tenet 2 | **Clean** | One "quantum" hit (L102), marked as speculation. Minimality is not used as a parsimony ranking. |
| 11 | Closure / exclusion | **Clean** | "closure" 0, "exclusion" 0, "causal" 0. |
| 12 | Altered-state symmetry | **Gate not met** | Supportive cluster: psychedel 0, near-death 0, terminal lucid 0, cessation 0, mystical 0, out-of-body 0. The single "Alzheimer" hit is Otto's diagnosis, not altered-state evidence. |
| 13 | Label leakage | **Clean** | All nine forbidden labels and "Evidential status": 0. "consciousness" = 34 confirms the grep path works. |

## Critiques by Philosopher

### The Eliminative Materialist

Churchland would welcome the page's admission that cognition runs through notebooks and phones, then ask why "the felt quality of remembering" gets an exemption. The page's own best source explains the boundary in terms of causal-pathway length and mediation, which neuroscience can measure. The phenomenal residue does no work in Chalmers's account, so she would expect it to drop out of the page too. Her sharpest point lands on L66: "the felt grasp of why something is so" is offered as the difference between a thermostat and a knower. That runs together understanding (a cognitive achievement with a large empirical literature) and phenomenal feel. Nothing on the page shows that the feel, rather than the integrated model it accompanies, does the epistemic work.

### The Hard-Nosed Physicalist

Dennett would go straight to L54 and L96 and set them side by side. L96 now says "a functionalist can mark the same boundary without conceding that consciousness is non-functional". L54 still says "Dualism predicts this dissociation". L100 still says the gap shows functionalism failing "in microcosm". He would add that the boundary L96 concedes is not only *compatible* with functionalism; it is *drawn* by functionalism. Chalmers's direct-availability criterion is the same "global availability" that Dennett's fame-in-the-brain model and Baars's global workspace describe. On his reading, the extension debate is a functionalist success story that the page has dressed up as a dualist datum.

### The Quantum Skeptic

Tegmark has one target, L102: the features that resist extension "may be the same features through which consciousness interfaces with quantum indeterminacy in the brain". The page does mark this as speculation, and it closes the paragraph with a symmetric hedge. What he would press is that the speculation makes a prediction the page never states. A located neural interface implies that a direct brain-computer link should either support extended consciousness or decisively not. Chalmers counts brain-computer interfaces as "closer in kind to extended circuit cases" [verified-raw]. Those are the cases where, on his criterion, "there is no problem" for extended consciousness. A speculation that names no observable difference from Chalmers's purely functional account adds nothing to it.

### The Many-Worlds Defender

Deutsch has nothing to attack: the page never mentions Everett. He would say only that L102's "a specific physical interface" needs single outcomes to have anything to select, and that the page leaves this to the tenets. That is the right place for it.

### The Empiricist

Popper's ghost would ask which observation could separate the page's reading from Chalmers's. The page now concedes (L96, L102) that none can, which is honest. That makes the alignment claims weaker than their headings say. His falsifiable question goes to L64: if Smithies is right that zombies have "no epistemic justification to believe anything" [abstract], what would a behaviourally identical system do differently? Nothing, by construction. So the justification thesis is a normative claim with no empirical signature. That is exactly why L98 cannot turn it into evidence of *causal* interaction.

### The Buddhist Philosopher

Nagarjuna would accept L84's best move: the epistemically relevant boundary is "between conscious experience and everything else", not between skull and world. He would then push it further than the page does. If justification "arises when the notebook's content becomes phenomenally present", then the remembering self is no more inside the head than the notebook is: both are conditions that present content. The page's L56 still asks "where consciousness *resides*", which assumes a subject with an address. L82 has already shown that the location question is the wrong question, and L56 should take that lesson rather than restate a residence.

## Critical Issues

### Issue 1: The A/P spine and "Dualism predicts" contradict Chalmers's full text
- **File**: L52, L54, L76, and the lead L34.
- **Problem** (all quotations [verified-raw] from Chalmers's own preprint, `consc.net/papers/excexc.pdf`, §3; it matches the OUP chapter's Crossref abstract):
  - **Standing beliefs.** "standing beliefs will then involve two-step mediated availability: first availability to consciousness, then to control. It is in effect this two-step availability that is exploited in the Otto case."
  - **Consciousness.** "the one-step availability required for consciousness is more strongly constrained, and it is plausible that it cannot be perceptually mediated."
  - **Dualism is neutral.** "One might think extended consciousness is ruled out automatically for a nonphysicalist such as me … However, … one can stay neutral on issues about physicalism and dualism by requiring only that extended physical states nomologically ground (or support) consciousness … Even for a property dualist, if the core physical correlates that support consciousness in a system are extended, that will be a surprising and interesting sort of extension."
  - **Bandwidth.** "That explanation appealed to the thesis that consciousness requires high-bandwidth access … Karina Vold (2015) has argued against this explanation, and I think she is correct."
- **What follows**:
  - L52's "A-consciousness … plausibly extends. When Otto accesses his notebook, the information becomes available for global control in roughly the way internally stored beliefs are" describes standing-belief availability and calls it access consciousness. Internal standing beliefs are not occurrently A-conscious either. The Map's own `concepts/access-consciousness` L45 quotes Block's definition as "poised for … *direct* 'rational' control" [Map-internal; not checked at primary, and that page has an open P3 on L37].
  - On the source's account the boundary falls between standing belief and occurrent consciousness. Access and experience stop together.
  - L54's "Dualism predicts this dissociation … one the Map's commitments deliver directly" is contradicted by the dualist whose argument the page relies on.
  - L76's "depends on the filter's bandwidth" repeats the explanation Chalmers drops.
  - The lead's "tracing the boundary where functional analysis runs out" (L34) says the reverse of the source: a functional criterion is what traces the boundary.
- **Provenance**: research note `consciousness-epistemology-extended-cognition-2026-04-11` L94 ("Extended cognition plausibly extends A-consciousness but not P-consciousness"). It is an unsourced gloss inside a "Block, Ned — 'Two Kinds of Consciousness'" entry whose URL points to *Burge*'s 1997 paper of that title (L88). The note's L84–L85 ("Chalmers himself—a property dualist—draws the line at consciousness … Aligns with Tenet 1") is the origin of the L54 inference.
- **Severity**: High. This is the page's organising claim, and its central source contradicts it.
- **Recommendation**: Priority 1. A dependency note for the driver: `concepts/embodied-cognition` L120 ("A-consciousness extends while P-consciousness does not … borrowed as a premise") and `concepts/phenomenal-overflow` L189 (the outbound gloss "the A-consciousness/P-consciousness asymmetry exposed by overflow") both inherit the claim. No open task names either line.

### Issue 2: Tenet 3 alignment treats a normative role as a causal one
- **File**: L98.
- **Problem**:
  - "If phenomenal awareness is required for genuine justification … then consciousness is doing epistemic work … Consciousness acts on the epistemic domain just as the Map claims it acts on the physical domain."
  - Smithies's thesis is that justification *depends on* consciousness [abstract: "all epistemic justification depends ultimately on consciousness"]. Dependence of a normative property is not causal efficacy.
  - **[verified-raw]** Chalmers (2003), `consc.net/papers/belief.pdf`, §on epiphenomenalism: "the epiphenomenalist can respond … by appealing to the notion of acquaintance, and arguing that a subject's acquaintance with experience can non-causally justify a phenomenal belief … Acquaintance and constitution together enable a theoretical model of the justification of phenomenal belief …, a model that is compatible with epiphenomenalism."
  - `tenets.md` L101 already concedes that "a tight phenomenal-state-to-neural-state correlation can underwrite report-accuracy without phenomenal causation". It locates the dispute in "the causal-theory-of-knowledge premise De Brigard (2014) presses".
  - The page's alignment therefore claims more than the tenet note it serves.
- **Severity**: High. This is the equivocation check: evidence for a normative reading is recruited for a causal conclusion.
- **Recommendation**: Priority 2. Keep the alignment, but make it conditional on the causal premise, as the tenets do.

### Issue 3: The Tenet 5 paragraph reverses the concession made four lines earlier
- **File**: L100, against L96.
- **Problem**:
  - L96 (installed 08-17): Chalmers's criterion "is functional in form, so a functionalist can mark the same boundary".
  - L100: functionalism "appears to fail for consciousness … The extension gap illustrates this in microcosm: the 'simpler' hypothesis (all mental states extend equally) breaks down".
  - The 08-17 review fixed the L96 version of this argument ("Unsound conditional refuted by the article's own central citation") and left its twin at L100.
  - Nobody held the "simpler hypothesis". Chalmers [verified-raw]: "In 'The Extended Mind', Andy and I allowed that conscious experience might depend only on the internal state of the organism." Clark argued the same in print (Clark 2009, *Mind*, doi:10.1093/mind/fzp110; Crossref author "A. Clark"). The reply attacks a position its opponents never took.
  - The paragraph also applies Tenet 5 one way, against functionalist economy only. `tenets.md` L145 makes it symmetric.
- **Severity**: Medium-high. It is an internal contradiction in the page's tenet section.
- **Recommendation**: Priority 3.

### Issue 4: The Telakivi reply answers a thesis she does not hold, and leans on the Map's dualism to do it
- **File**: L56; the same move appears at L52 ("There is nothing it is like to be Otto's notebook") and L90 ("The notebook does not experience its own accuracy as questionable").
- **Problem**:
  - The reply ends: "remains a property of consciousness, not of the cane … not where consciousness *resides*. Functional integration, however deep, does not convert a tool into an experiencer."
  - Extended-consciousness theorists do not claim the tool experiences. Chalmers's neutral statement of the question [verified-raw] is "whether there are nomologically possible twin cases where internal duplicates have different states of consciousness because of differences in their environmental interaction. If there are such cases, the basis of consciousness will be extended."
  - The same argument would "show" that a hippocampus is not part of the basis of memory experience, since there is nothing it is like to be a hippocampus.
  - "Where consciousness *resides*" assumes the Map's dualism and presents it as a reply. That is boundary substitution.
  - A reply that stays inside the opponent's framework is already on the page: tactile access to the pavement through a cane is perceptually mediated, and Chalmers's criterion bars perceptually mediated availability. Chalmers also concedes that a proponent "can simply deny that direct availability is needed for consciousness" [verified-raw]. Past that point the disagreement is at the framework boundary and should be marked as such.
- **Severity**: Medium-high. Under the direct-refutation discipline, boundary substitution counts as critical.
- **Recommendation**: Priority 4 (L56). L52's notebook sentence goes in item 1b. L90 is off-list.

### Issue 5 (off-list): The epistemic argument shifts from justification to understanding
- **File**: L62–L68.
- **Problem**: L62 states Smithies's thesis about *justification*. L64 asks about *knowledge*. L66 makes the decisive difference "the felt grasp of why something is so", and L68 "the qualitative experience of grasping why something is true". Grasping why is *understanding*, a distinct epistemic standing. Smithies's thesis [abstract] does not cover it. The reliabilist objection in L66 is about justification and knowledge, so the reply answers a different question.
- **Severity**: Medium.
- **Recommendation**: In a later pass, restate L66–L68 in terms of justification, or name understanding as a further claim the Map adds beyond Smithies.

### Issue 6 (off-list): "no functional equivalent" (L90) and two internal tensions
- **L90**: "the reflexive capacity to interrogate one's own reliability has no functional equivalent in extended systems" is asserted. Calibrated confidence is a standard functional measure in metacognition research. Calling the step "a further inference" marks it but does not support it. Medium.
- **L82 vs L84**: L82 makes accessibility dispositional ("aware of (or able to become aware of)"). L84 makes it occurrent ("lacks epistemic force until it becomes phenomenally present"). On the occurrent reading, most standing knowledge is unjustified at any moment. Low-medium.
- **L102 link label**: "[a specific physical interface](/concepts/filter-theory/)" points to a page about filtering, not to a located interface. Low.

## Counterarguments to Address

### "Extended cognition extends A-consciousness but not P-consciousness"
- **Current content says**: access is functional and extends; phenomenality is not and does not (L52–L54, L76).
- **A critic would argue**: on Chalmers's account, what extends is standing-belief availability. Occurrent access needs one-step availability that perception cannot supply, so access and phenomenality stop together, and the boundary is functional.
- **Suggested response**: concede it (Priority 1) and keep the page's real point: the boundary exists and needs explaining, and dualism is compatible with it.

### "Consciousness's epistemic role supports bidirectional interaction"
- **Current content says**: if experience justifies, consciousness "acts on the epistemic domain".
- **A critic would argue**: justification is a normative dependence, which an epiphenomenalist can accept (Chalmers 2003).
- **Suggested response**: make the alignment conditional on the causal-theory-of-knowledge premise, as `tenets.md` L101 does (Priority 2).

## Unsupported Claims

| Claim | Location | Needed Support |
|---|---|---|
| "A-consciousness … plausibly extends" | L52 | None in Block or Chalmers; it is the research-note gloss (L94). Remove it (Priority 1). |
| "Dualism predicts this dissociation" | L54 | Contradicted by Chalmers [verified-raw] (Priority 1). |
| "Telakivi's own evidence—that skilled tool use produces seamless, transparent experience" | L56 | [unverified]. The research note's Telakivi entry (L66–L75) mentions no cane, transparency or seamlessness, and the publisher and PhilPapers pages blocked automated fetches. Verify at the book or soften to "the transparency of skilled tool use". |
| "Only phenomenally conscious states provide *foundational* justification" | L62 | [abstract] supports "all epistemic justification depends ultimately on consciousness". "Foundational" comes from the research note (L61). |
| "has no functional equivalent in extended systems" | L90 | An argument, or a hedge. |
| "Telakivi (2023) mounts the most sustained case" | L56 | Kirchhoff & Kiverstein's book-length *Extended Consciousness and Predictive Processing* (Routledge 2019; Crossref authors "Michael D. Kirchhoff", "Julian Kiverstein"; doi:10.4324/9781315150420) competes for the title. "A book-length case" is safe. |

## Language Improvements

| Current | Issue | Suggested |
|---|---|---|
| "a state is conscious when its content is directly available" (L48) | States a sufficient condition; Chalmers gives a necessary one ("consciousness requires direct availability") | "a state can be conscious only if its content is directly available" |
| "closes it at consciousness" (L50) | Chalmers allows extended-circuit cases and calls his argument not "knockdown" | "closes it at consciousness for perceptually mediated extension" |
| "maps cleanly onto" (L76) | Overstated, and false on the source | Priority 1d |
| "no amount of reliable external processing generates it" (L66) | Strong universal on a contested thesis | "reliable external processing does not, on this view, generate it" |

## Strengths (Brief)

- L82–L84's reframing ("the relevant sense of 'internal' is phenomenal, not spatial") is the page's best original move. It survives every critique above, and it is what Issue 4's fix should rely on.
- L96's concession that Chalmers's criterion "is functional in form" is honest. Priority 3 extends it rather than reversing it.
- L102's closing symmetry ("filter framing accommodates naturally and … production framing accommodates by parallel moves") is the right calibration.
- The 08-17 citation ledger holds. Crossref author fields re-printed this run:
  - Chalmers 2019: "David J. Chalmers", OUP, 2019, pp. 9–20; the entry could add the page range.
  - Clark & Chalmers 1998: "A. Clark", "D. Chalmers", 58(1): 7–19.
  - Smithies 2019: "Declan Smithies".
  - Telakivi 2023: "Pii Telakivi", Springer International Publishing.
  - Chalmers 2003: "David J Chalmers", pp. 220–272; volume editors "Quentin Smith", "Aleksandar Jokic"; doi:10.1093/oso/9780199241286.003.0009.
- The Smithies quotation at L62 matches the Crossref-deposited OUP abstract word for word [abstract].

## Priority List

Page measures 2,330 by `analyze_length` (topics hard 4,000, gate `>=`, headroom 1,669). Every OLD below returned `grep -c -F` = 1 and `str.count` = 1 at 2026-12-13T00:2xZ against the working tree (HEAD `a78625ae7d`; the page is unchanged since `715dbaa538`). Net costs are `split()` word deltas, the same count `analyze_length` uses. **Total +256, leaving the page at 2,586.**

**Coordination (all four items)**:
- No open task names this page, its research note, "extended mind" or "Telakivi".
- `concepts/access-consciousness` has an open P3 on its L37. Do not edit that page, and do not quote its L45 Block definition, which has not been checked at the primary text.
- The dependents `concepts/embodied-cognition` L120 and `concepts/phenomenal-overflow` L189 are out of scope for this refine. The driver may mint a follow-up after it.

### 1. Replace the A/P spine and "Dualism predicts" with what Chalmers actually argues (net +67)

- **1e** (L34, lead)
  - OLD: `is coherent with it, tracing the boundary where functional analysis runs out.`
  - NEW: `is coherent with it, though on Chalmers's account the boundary it traces is drawn by a functional criterion.`
  - Cost: +6.
- **1a** (L52)
  - OLD: `clarifies the asymmetry. A-consciousness—the availability of content for reasoning and report—plausibly extends. When Otto accesses his notebook, the information becomes available for global control in roughly the way internally stored beliefs are.`
  - NEW: `sharpens the asymmetry, but the asymmetry does not fall between A and P. What the notebook extends is the availability that standing beliefs enjoy, which Chalmers calls "two-step": first to consciousness, then to control. The "one-step" availability that consciousness requires, he argues, plausibly cannot be perceptually mediated. On his account, then, direct access stops where perception intervenes, and experience stops with it.`
  - Cost: +30.
- **1b** (L52)
  - OLD: `There is nothing it is like to be Otto's notebook. The felt quality of remembering has no external counterpart—an instance of [[phenomenal-overflow]], where conscious experience exceeds what functional access can capture.`
  - NEW: `The felt quality of remembering has no external counterpart.`
  - Cost: −22.
  - Why: overflow concerns capacity (more experienced than can be reported, per `concepts/phenomenal-overflow` L32), not location. `[[phenomenal-overflow]]` stays in Further Reading and frontmatter.
- **1c** (L54)
  - OLD: `Extended cognition thus extends A-consciousness while leaving P-consciousness untouched. Dualism predicts this dissociation: functional roles are substrate-neutral and therefore extendable, while phenomenal properties are not exhausted by functional description and therefore resist extension. The prediction is not uniquely dualist—any view on which phenomenal character outruns functional role shares it—but it is one the Map's commitments deliver directly.`
  - NEW: `Extended cognition thus extends standing belief, while occurrent consciousness, access and phenomenal alike, stays on the near side of perception. Dualism does not by itself predict this. Chalmers, a property dualist, rejects the thought that extended consciousness is "ruled out automatically for a nonphysicalist": on any view the question is whether the physical states that support consciousness can lie outside the head, and his own answer turns on a functional criterion. The boundary is compatible with the Map's commitments. The Map's own reason to expect it is the narrower, speculative interface conjecture in the Relation to Site Perspective section.`
  - Cost: +42.
- **1d** (L76)
  - OLD: `The distinction maps cleanly onto the P-consciousness/A-consciousness divide. A-consciousness—the accessibility of information for reasoning and report—depends on the filter's bandwidth and structure, which tools can expand.`
  - NEW: `The distinction does not map onto the P-consciousness/A-consciousness divide. Tools expand the information that perception can bring to consciousness, not the direct access that occurrent consciousness requires, and Chalmers himself abandons a bandwidth version of this boundary.`
  - Cost: +11.
- **Quotations**: every quoted span in the NEWs ("two-step", "one-step", "ruled out automatically for a nonphysicalist") is contiguous in Chalmers's preprint §3. Re-fetch `https://consc.net/papers/excexc.pdf` and grep before writing.

### 2. Make the Tenet 3 alignment conditional on the causal premise (net +82)

- **2** (L98)
  - OLD: `then consciousness is doing epistemic work rather than passively observing it. Consciousness acts on the epistemic domain just as the Map claims it acts on the physical domain.`
  - NEW: `then consciousness does justificatory work rather than merely accompanying belief. That work is normative, and it supports Tenet 3 only with a further premise. An epiphenomenalist can grant that experience justifies belief without causing it, at least for beliefs about experience: Chalmers (2003) offers a model of how phenomenal belief is justified that he calls "compatible with epiphenomenalism". The route to Bidirectional Interaction therefore runs through the contested causal-theory-of-knowledge premise that the [[tenets#^tenet-3-epiphenomenalism|Tenet 3 note]] already flags, not through the epistemic role alone.`
  - Cost: +55. The anchor is used 18 times in the corpus.
- **2ref** (References)
  - OLD: `6. Telakivi, P. (2023).`
  - NEW: `6. Chalmers, D. (2003). "The Content and Epistemology of Phenomenal Belief." In Q. Smith & A. Jokic (eds.), *Consciousness: New Philosophical Perspectives*. Oxford University Press, 220–272. doi:10.1093/oso/9780199241286.003.0009` followed by a newline and `7. Telakivi, P. (2023).`
  - Cost: +27.
- **2r7**
  - OLD: `7. Southgate, A. & Oquatre-cinq, C. (2026-01-14)`
  - NEW: `8. Southgate, A. & Oquatre-cinq, C. (2026-01-14)`
  - Cost: 0.
- **2r8**
  - OLD: `8. Southgate, A. & Oquatre-cinq, C. (2026-01-16)`
  - NEW: `9. Southgate, A. & Oquatre-cinq, C. (2026-01-16)`
  - Cost: 0.
- **Quotation**: "compatible with epiphenomenalism" is contiguous in `https://consc.net/papers/belief.pdf`. Re-fetch and grep before writing.
- **Guard**: never concede epiphenomenalism. The NEW says only what an epiphenomenalist *can grant*, and it leaves the tenet's stated reason (L101) untouched.

### 3. Bring the Tenet 5 paragraph into line with L96 and make it symmetric (net +40)

- **3** (L100)
  - OLD: `Third, the failure of simple functional extension aligns with **Tenet 5 (Occam's Razor Has Limits)**. The functionalist picture—cognition as substrate-neutral computation—is elegant and parsimonious. It works for information processing. It appears to fail for consciousness. The simpler theory may not be the correct one. The extension gap illustrates this in microcosm: the "simpler" hypothesis (all mental states extend equally) breaks down at exactly the point where consciousness enters.`
  - NEW: `Third, the debate bears on **Tenet 5 (Occam's Razor Has Limits)**, though it does not illustrate parsimony failing. The functionalist picture—cognition as substrate-neutral computation—is elegant and parsimonious, and it works for information processing. The extension gap does not show it failing for consciousness. Neither Clark nor Chalmers held that all mental states extend equally, and Chalmers draws the boundary with a functional criterion, as noted above. The tenet constrains both sides here. The functionalist picture's economy is no reason to think it complete while knowledge of consciousness is this partial, and the Map cannot count the boundary's fit with its own framework as a win on simplicity either.`
  - Cost: +40.
- **Basis**: "Neither Clark nor Chalmers held…" rests on Chalmers's "Andy and I allowed that conscious experience might depend only on the internal state of the organism" [verified-raw]. L94 ("converging … in three ways") still reads correctly afterwards.

### 4. Replace the Telakivi strawman with Chalmers's in-framework reply and an honest boundary marker (net +67)

- **4** (L56)
  - OLD: `remains a property of consciousness, not of the cane. Integration and transparency describe how consciousness *accesses* external resources, not where consciousness *resides*. Functional integration, however deep, does not convert a tool into an experiencer.`
  - NEW: `remains the subject's. The extended-consciousness thesis does not deny this. Its claim, in Chalmers's neutral framing, is that the physical basis of the subject's experience can include the interaction, so that internal duplicates could differ in experience. The in-framework reply is Chalmers's own: the pavement reaches the user through touch, so its availability is perceptually mediated, and his criterion says perceptually mediated availability cannot carry consciousness. A defender can reject that criterion, as Chalmers grants. At that point the disagreement with the Map's dualism sits at the framework boundary, and the Map marks it as a disagreement rather than refuting it.`
  - Cost: +67.
- **Basis**: Chalmers's twin-case framing and his concession ("Proponents of extended consciousness can simply deny that direct availability is needed for consciousness") are [verified-raw].
- **After editing**: re-read the preceding sentence ("The cane user's experience is richer because the filter has expanded, but the phenomenal character—what it is like to feel the pavement through the cane—") so that it joins the NEW cleanly. Do not touch the unverified "Telakivi's own evidence" sentence beyond this item.