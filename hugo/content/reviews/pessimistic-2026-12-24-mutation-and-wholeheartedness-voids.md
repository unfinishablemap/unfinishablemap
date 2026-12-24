---
ai_contribution: 100
ai_generated_date: 2026-12-24
ai_modified: 2026-12-24 06:20:13+00:00
ai_system: claude-fable-5-2
author: null
concepts: []
created: 2026-12-24
date: &id001 2026-12-24
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-24 06:20:13+00:00
modified: *id001
related_articles: []
title: Pessimistic Review - 2026-12-24 - The Mutation Void and the Wholeheartedness
  Void
---

# Pessimistic Review

**Date**: 2026-12-24
**Content reviewed**: `obsidian/voids/mutation-void.md` (MV) and `obsidian/voids/wholeheartedness-void.md` (WV), each read in full on disk. Reports only; no content file and no task queue file was edited.

## Priority List (at most 4; for the driver to mint)

Lengths are `tools.curate.length.analyze_length` totals measured about 06:10Z (voids hard threshold 3,000, gate `>=`). **MV is 3,083 (over by 84)** and **WV is 3,030 (over by 31)**, so every repair below is written to be net zero or negative. Both totals include the video-embed block and the reference list; I did not split prose from apparatus.

### 1. MV L81 and L124: three empirical glosses say what their sources do not

- **File**: `obsidian/voids/mutation-void.md` (3,083 / 3,000)
- **OLD (a)**, L81, count 1: `redefines mind-blanking as a measurable low-vigilance state with its own signature`
  - **Defect**: "low-vigilance" is not what the two cited papers report; Mortaheb et al. argue against the sleepiness reading.
  - **Proof** (Mortaheb et al. 2022, PNAS, full text read via Europe PMC PMC9564098): "No significant correlation was found (Spearman's ρ = 0.03, P = 0.76)" between the arousal proxy and reaction times; "MB happens spontaneously across time and is not an artifact of fatigue or sleepiness"; "sleepiness is not a confounding factor of MB reportability in our dataset". What they do offer, as a possibility, is "neuronal silencing during wakefulness". Boulakis et al. 2023 (abstract only; the full text is not open) reports "deactivations in occipital, frontal, parietal, and thalamic areas" and never mentions vigilance.
  - **Repair** (−1 word): `treats mind-blanking as a distinct, measurable brain state with its own signature`. The table row at L121 already says "Mind-blanking as a distinct brain state" and needs no edit.
- **OLD (b)**, L81, count 1: `distinguishes genuine content-free episodes from mere *feelings* of inattention recalled afterward`
  - **Defect**: Mathews et al. 2024 draw a different line, and mind-blanking is on the "feelings" side of it, the opposite of the page's "genuine vs mere" contrast.
  - **Proof** (Mathews, Bin Faiz & Brosowsky 2024, Open Mind, full text read via PMC11142633): the paper introduces "a novel distinction between explicit memories of off task thought and subjective feelings of inattention"; "'feelings of inattention' are likely to capture mind blanking in addition to a wider range of inattention experiences"; participants "might report having no memory, not because they believe they were unconscious or had 'no thoughts', but rather because they have forgotten what they were thinking about". The strings "content-free", "contentless" and "without content" each occur 0 times in the paper.
  - **Repair** (about +1): `separates remembered off-task thought from contentless *feelings* of inattention, which a blank report cannot tell from forgetting`. This also serves the page better than the current wording: it is evidence that a blank-mind report underdetermines what preceded it.
- **OLD (c)**, L124, count 1: `though the replication found the effect small`
  - **Defect**: a dropped condition. The replication found the effect small in one timing condition and sizeable in the other, and its own summary word is "robust".
  - **Proof** (Alogna et al. 2014, abstract read via Europe PMC, PMID 26186758; full text not obtained): "In RRR1, when the description task immediately followed the robbery, participants who provided a description were 4% less likely to select the robber ... In RRR2, when the description was delayed by 20 min, they were 16% less likely ... These findings reveal a robust verbal overshadowing effect that is strongly influenced by the relative timing of the tasks." The original effect was 25%.
  - **Repair** (0 words): `though the replication found it smaller and timing-dependent`.
- Net for item 1: 0 words.

### 2. MV L67: "Schwitzgebel himself declines this stronger reading (p. 252)" misreports p. 252, and the paper's p. 267 says the opposite

- **File**: `obsidian/voids/mutation-void.md` (3,083 / 3,000)
- **OLD**, L67, count 1: `Schwitzgebel himself declines this stronger reading (p. 252), so the mutation gloss is the Map's.`
- **Defect**: at p. 252 Schwitzgebel denies only that *his argument relies illegitimately* on introspection undercutting the emotion, and adds that he cannot dispel the worry; at p. 267 he asserts in his own voice that reflected-on experience alters. The page turns a hedged remark about his argument's dependence into a rejection of the phenomenon, and so understates its best source.
- **Proof** (published version, *Philosophical Review* 117(2), read in full from the author's site PDF; page numbers are the journal's own running numbers):
  - p. 252: "Maybe my argument even plays on some conceptual confusion about the relation between emotion and its phenomenology or relies illegitimately on introspection's undercutting the emotion introspected. I don't think so, but I confess I have no tidy account to eradicate such worries."
  - p. 267: "My thoughts, my images, my itches, my pains—all bound away as I think about them, or remain only as self-conscious, interrupted versions of themselves. Nor can I hold them still, even as artificial specimens—as I reflect on one aspect of the experience, it alters and grows, or it crumbles."
  - pp. 264–265 (§xi): what he does reject is the proposal that "introspection amplifies it in some people, dissipates it in others" *as a way to render introspective judgments trustworthy* ("Is there some compelling reason to take on all this?").
- **Repair** (net about 0 if "(p. 252)" sentence is replaced whole): `Schwitzgebel denies that his argument depends on introspection undercutting the emotion (p. 252) yet writes that an experience reflected on "alters and grows, or it crumbles" (p. 267); the constitutive gloss is the Map's.` That is +17 words; pay for it in the same paragraph by cutting `The background hum you were not noticing becomes a noticed hum, phenomenally different.` (13 words, an unsupported assertion that the table at L119 repeats as its example) and "and systematic" from `gross and systematic error` (count 1; "systematic" occurs 0 times in the paper, whose phrase is "gross error"). Guard: he makes no claim that the alteration is *constitutive*, and his p. 267 passage is offered as a reason introspection is unreliable; do not enlist him for the Map's reading.

### 3. MV L103 against L138 and L67: the emotional class is conceded as defeated and then kept among "the cases the void isolates"; the reply to the self-undermining objection rests on an uncited regularity about the page's own coinage

- **File**: `obsidian/voids/mutation-void.md` (3,083 / 3,000)
- **OLD (a)**, L138, count 1: `pre-attentive feel, spontaneous emotion, mind-blanking`
  - **Defect**: L103 closes with "The honest residue: the higher-order theory defeats the *emotional* class while leaving the pre-attentive and mind-blanking classes open" (count 1), and L109 accordingly restricts its reply to "pre-attentive and mind-blanking contents". L138 then lists "spontaneous emotion" among "the cases the void isolates" where "no procedure-independent target survives the act of access", and L67 still says the Map's extension holds "for emotional and pre-attentive phenomenology". I applied the page's own wording before calling this a conflict: "defeats" at L103 is unqualified, and nothing between L103 and L138 reinstates the class. The table (L120, "Disputed by higher-order theory") states a third strength.
  - **Repair** (−2 words): `pre-attentive feel and mind-blanking`; and at L67 `for emotional and pre-attentive phenomenology` (count to be checked at edit) → `for pre-attentive phenomenology`. Alternatively soften L103 to "leaves the emotional class unearned" and leave the others; the page must pick one strength.
- **OLD (b)**, L107, count 1: `the *recurrence* of the shimmer across subjects and traditions is third-personally observable`
  - **Defect**: "the shimmer" is a term the page introduces at L87 with no source; no study or text is cited for its recurrence "across subjects and traditions". This sentence is the page's only answer to the objection it calls "the most uncomfortable", and Peters (2025), cited next, supplies a method (abstract read: introspective psychophysics "treats introspection's apparent faults as features, not bugs"), not this finding.
  - **Repair** (0 words): `a *recurrence* of such reports across subjects and traditions would be third-personally observable`, which matches the paragraph's own conclusion that the void becomes "a hypothesis about a third-person pattern".

### 4. WV L77, L99, L101: a non sequitur from ego-depletion, a quotation not found at its stated source, and a slide from "revealed preference cannot reconstruct it" to "physical re-description cannot"

- **File**: `obsidian/voids/wholeheartedness-void.md` (3,030 / 3,000). An open P3 (todo about L4591, minted 2026-11-13) owns the Frankfurt dating, the Watson order, the SEP citation, the `control-theoretic-will` label and "The dualist signature"; none of the three strings below is in it. Fold these into that task or mint beside it.
- **OLD (a)**, L77, count 1: `The multi-lab failure to replicate ego-depletion at scale (Hagger et al. 2016) reinforces the relevant lesson at one remove` (the sentence runs to "introspective verdict.", 51 words)
  - **Defect**: the conclusion does not follow. Hagger et al. tested whether exerting self-control on one task lowers performance on the next; nobody in the page's literature proposes a depletable resource as the ground of wholehearted identification, so its failure to replicate removes nothing from wholeheartedness.
  - **Proof** (abstract read via Europe PMC; full text not obtained): "Multiple laboratories (k = 23, total N = 2,141) conducted replications of a standardized ego-depletion protocol ... the size of the ego-depletion effect was small with 95% confidence intervals (CIs) that encompassed zero (d = 0.04, 95% CI [-0.07, 0.15])." The paper concerns "the resource depletion model of self-control".
  - **Repair** (−51 words; brings WV to about 2,979, under the hard gate): delete the sentence and reference 16.
- **OLD (b)**, L77, count 1: `"Some philosophers defend radical ambivalence by arguing that, to be true to oneself, one sometimes needs to be radically ambivalent" — directly inverting`
  - **Defect**: the quoted sentence could not be found at the source the page gives, and the thesis it reports belongs to an author the page does not name.
  - **Proof**: 0 hits for "radically ambivalent" / "radical ambivalence" on the Routledge book page and the Taylor & Francis book and introduction pages (the research note `research/voids-wholeheartedness-void-2026-05-11` L91 gives the Routledge page and a ResearchGate copy of the introduction; ResearchGate was not tried and the chapter text itself was not obtained, so the sentence may yet be in the introduction). The thesis is Logi Gunnarsson's: "to be true to oneself, one sometimes needs to be ambivalent and alienated from oneself ... radical ambivalence represents the only way to be true to oneself" ("In Defense of Ambivalence and Alienation", *Ethical Theory and Moral Practice* 17 (2014): 13–26; author's penultimate PDF read in full, which asks not to be quoted, so paraphrase it).
  - **Repair** (about −3): remove the quotation marks and credit the originator: `Gunnarsson (2014) argues that being true to oneself sometimes requires radical ambivalence — directly inverting`; add the reference (the deleted Hagger entry pays for it).
- **OLD (c)**, L101, count 1: `joins the catalogue of regions where the felt and the structural come apart in ways that resist physical re-description`
  - **Defect**: an open question presented as support for dualism, by a slide. What the page argues (L99) is that *revealed-preference* operationalisations lose identification; Watson, Velleman and Bratman, the three it relies on, offer richer accounts that are neutral on physicalism. Failure of one thin behavioural vocabulary says nothing about physical re-description. The paragraph opens "gains structural texture without empirical commitment" and L107 concedes "no state of affairs in consciousness or behaviour is incompatible with it", so by the page's own account the void cannot weigh for either side (Tenet 5 as worded at `tenets.md` L145 is symmetric).
  - **Repair** (0 words): `joins the catalogue of regions where the felt and the structural come apart, a gap that no reading of the mind-body question has yet closed` or similar; and at L99 `survives every [[preference-void|revealed-preference]] reconstruction and remains unaccounted for` (count 1) → `survives the [[preference-void|revealed-preference]] reconstructions surveyed here` (the universal "every" has no support).

## Selection and review history

Selection followed the skill's order under the driver's exclusions. No void or topic is unmentioned in `obsidian/reviews/` in the last 60 days (a content scan of all 863 topic, concept and void slugs found 2 with zero mentions since 2026-10-25, neither with four or more quoted passages), so I ranked voids by the date of the last review that *focused* on them (a deep-review file naming the slug at least 4 times or in its filename, or a pessimistic file naming it at least 3 times) and by quotation count.

| Page | Section | Length / hard | last_deep_review | Last focused review | Review files naming the slug since 2026-10-25 |
|---|---|---|---|---|---|
| mutation-void | voids | 3,083 / 3,000 | 2026-07-26 | 2026-08-26 | 15, all passing mentions (max 5 hits, in outer-review 2026-11-11; none is a review of this page) |
| wholeheartedness-void | voids | 3,030 / 3,000 | 2026-08-02 | 2026-08-02 | 12; the 2026-11-13 optimistic review (7 hits) produced the open P3 |

Open tasks naming MV above `## Completed Tasks`: one blocked P3 (about L4996) that lists MV as a secondary file for L109 "Merlo's transparency route". I did not touch L109 or Merlo. Open tasks naming WV: the P3 described in item 4, and two tasks that list it as a secondary or link target. `voids/infant-consciousness` ranked next but has four open tasks on it, and `voids/perceptual-reality-monitoring-void` is on the exclusion list.

## Executive Summary

Both pages were built from early research notes whose listed URLs are secondary sources, and both are over the voids hard length threshold. The mutation void is carefully hedged at the level of its thesis, but three of its empirical glosses misstate the papers cited, its one pinpoint citation misreports the page cited while missing the same author's direct statement of the phenomenon, and it concedes one of its six classes and then goes on using it. The wholeheartedness void still carries a quotation that is not at its stated source, an inference from a replication failure that has no bearing on its subject, and a dualism paragraph that draws from the failure of revealed-preference theory a conclusion about physical description.

## Critiques by Philosopher

### The Eliminative Materialist
"Shimmer", "substitution" and "observer's guilt" are folk labels the mutation page coins and then treats as data to be explained. The neuroscience it cites (Mortaheb, Boulakis) describes brain states preceding a report category, and makes no use of a pre-attentive phenomenal content that is later reshaped. The wholeheartedness page does the same with "the felt difference between acting on a desire one identifies with and one that merely wins": a difference in self-description is taken as a difference in kind.

### The Hard-Nosed Physicalist
The mutation page grants heterophenomenology its point at L105 and then says the critique "cuts *toward* the hypothesis". It does so only if report-linked attention transforms *conscious content*; the heterophenomenologist's claim is that it produces the *judgment*. That is the epistemic and metaphysical readings changing places inside one sentence. The page's lead does keep them apart, which is to its credit, and the fix is to say at L105 that this reply assumes the constitutive reading.

### The Quantum Skeptic
Neither page makes a quantum claim. The mutation page's Bidirectional Interaction paragraph speaks of "a causal round-trip across the mind-body interface" and correctly labels it a coherence claim. No calculation is offered and none is claimed.

### The Many-Worlds Defender
The wholeheartedness page's anātman paragraph says the Map carries the void because of "its load-bearing commitment to indexical identity (No Many Worlds — Tenet 4)". A question about whether my present endorsement is genuine arises for a branching agent exactly as for a non-branching one; nothing in the three faces uses non-fungibility across branches. Tenet 4 is doing no work there.

### The Empiricist
The wholeheartedness page says at L107 that "no state of affairs in consciousness or behaviour is incompatible with" the void and, two sentences on, that a positive demonstration "would falsify the void". It then calls this falsification "by construction rather than by empirical discovery". An introspective marker that worked would be a state of affairs in consciousness. The mutation page does better: its "decisive test" (stable pre-attentive access) is stated, though by its own L43 the pre-attended state "is by hypothesis never available for inspection", so the test is one the hypothesis says cannot be passed first-personally.

### The Buddhist Philosopher
The wholeheartedness page handles Madhyamaka honestly as a boundary it declines from outside. The mutation page uses contemplative testimony twice in opposite directions (L83: meditators stabilise content; L145: they "report *finer awareness of* the mutation") with no text cited for either, and Abhidharma momentariness, the tradition's own account of why no content can be held, is absent.

## Critical Issues

The four priority items above are the critical issues. Severity: items 1 and 2 High (source fidelity, verified in full text), item 3 Medium (internal consistency; one uncited regularity), item 4 Medium to High (4a and 4b are plain; 4c is the overclaim lens).

## Secondary Findings (probably not worth minting; ranked, with what I would drop)

1. **MV L81, Ward & Wegner framing** (keep if a task touches L81 anyway). The quotation is verbatim (full text read, PMC3784796), but the sentence continues "—and, as a result, fail to find a blank mind", and its context is demand effects in self-report. It states a *detection* limit. The page sets it under "the noticing fills it", a transformation claim, and under "Meditative Mutations", though the paper is not about meditation. Count 1 for `Ward and Wegner framed it as`. Repair: "Ward and Wegner put the detection problem as".
2. **WV L118, stale label** (zero-word fix; bundle with item 4). `Adjacent void on the broader ownership of mental events` (count 1): `mine-ness` is a concept page (`obsidian/concepts/mine-ness.md` exists; `obsidian/voids/mine-ness.md` does not). "Adjacent concept on".
3. **WV L107, falsifiability wording** (see The Empiricist). Would drop unless the paragraph is edited for another reason.
4. **MV L83 and L145, uncited meditator claims**. Would drop; hedged, and a source hunt is a research task.
5. **MV L105** "cuts *toward* the hypothesis" (see The Hard-Nosed Physicalist). Would drop; the lead already marks the constitutive reading as a proposal.
6. **MV L172**, Peters reference: Europe PMC gives *Cerebral Cortex* 35(1), pp. 49–57; the page prints "35(1), 49." Zero-word fix, drop unless bundled.
7. **WV L71**, Hsee & Hastie cited "on impact bias": the abstract (read) describes a review of failures "to predict or choose what maximizes their happiness". That is hedonic misprediction; the page applies it to later *disowning of a motive*, a different thing. Would drop.
8. **WV lead vs L71**: the lead says "any motive that causes action can in principle be later disavowed"; L71 reports that for Velleman one motive cannot be. The body handles the exception; the lead does not flag it. Would drop.
9. **WV anātman paragraph**, Tenet 4 (see The Many-Worlds Defender). Would drop; an open P3 sweep already owns No-Many-Worlds wording elsewhere.

## Counterarguments to Address

### Higher-order theory "stipulates" persistence (MV L103)
- **Current content says**: the theory secures the base state's persistence "by *stipulating* it is unchanged by being represented".
- **A critic would argue**: Rosenthal's distinctness claim is argued (from the possibility of targetless and misrepresenting higher-order thoughts), not stipulated; and the mutation reading equally stipulates that the base changed.
- **Suggested response**: say both readings are underdetermined by report, which the next sentence already does; drop "stipulating". Not verified against Rosenthal 2005 (not obtained), so this is a lead, not a finding.

## Unsupported Claims

| Claim | Location | Needed support |
|---|---|---|
| Recurrence of "the shimmer" across subjects and traditions | MV L107 | a source, or the conditional wording in item 3 |
| Trained contemplatives "report finer awareness of the mutation" | MV L145 | a text or study |
| The felt difference "survives every revealed-preference reconstruction" | WV L99 | drop "every" |
| Ego-depletion failure leaves wholeheartedness "without a clean process-substrate" | WV L77 | none available; delete |

## Language Improvements

| Current | Issue | Suggested |
|---|---|---|
| "gross and systematic error" (MV L67) | "systematic" is not Schwitzgebel's word (0 hits) | "gross error" |
| "resist physical re-description" (WV L101) | stronger than the argument given | see item 4c |
| "every route by which the test could in principle succeed" (WV L87) | universal over routes, argued for three | "each route considered here" |

## Sources opened and access level

- Schwitzgebel 2008: published version, full text (author's site), with journal page numbers. Also the 2007 draft.
- Ward & Wegner 2013; Mortaheb et al. 2022; Mathews et al. 2024; Duman et al. 2022; Overgaard & Sandberg 2021 (downloaded, not used): full text via Europe PMC.
- Boulakis et al. 2023; Peters 2025; Alogna et al. 2014; Hagger et al. 2016; Hsee & Hastie 2006: abstract only.
- Giustina 2023: Crossref abstract only (matches the page on Brentano and the modification problem; the "constituent" detail at L109 was not checked; the publisher PDF returned 403).
- James 1892: Project Gutenberg text; "no state once gone can recur and be identical with what it was before" is present once. The page paraphrases it accurately; James's point is about recurrence, which the page's table already flags as "arguably not a mutation".
- Gunnarsson 2014: author's penultimate PDF, full text.
- Routledge and Taylor & Francis pages for Brogaard & Gatzia 2020: landing pages only.
- The research note's own listed sources for Watson, Velleman and Frankfurt (two Holton handouts, the Schaubroeck paper, the Davenport paper): fetched; none contains the page's Watson quotation, its Frankfurt quotation ("to shape what one cares about is an important way to shape one's will") or the word "disown".

## Not checked

- Watson 1975 p. 218 and the Frankfurt 1982/1988 quotation at primary source: not obtained (JSTOR; two mirror attempts failed). The open P3 already lists both as unverified; this review adds only that they are absent from the note's own sources.
- Velleman 1992 versus 2002 for the disownability argument and its limit: not obtained; already listed in the open P3.
- Sorensen 1988, Rosenthal 2005, Dennett 1991, McGinn 1989, Spener 2024, Sartre, Heidegger, Merleau-Ponty, Bratman 2007, Kaplan 1972, Cacioppo & Berntson 1994, Conner & Sparks 2002, Loewenstein et al. 2003: not opened.
- Merlo 2025 and MV L109: left to the open task.
- Map-internal characterisations: I confirmed that `apex/conjunction-coalesce` L126 does class wholeheartedness as modal-categorical alongside suspension-void, with the same three modal categories. I did not re-check MV's glosses of `conceptual-metabolism-void`, `vagueness-void` or `necessary-opacity` against the live pages.
- No altered-state symmetry audit applies: neither page cites two supportive-cluster items.
- No forbidden editor labels were found in MV; WV carries "bedrock framework-boundary disagreement" in its anātman paragraph (L103), which is editor vocabulary under the skill's label-leakage check. I did not put it in the priority list because the sentence's substance is sound; reword to "a disagreement at the level of framework" if the paragraph is edited.

## Strengths (Brief)

MV separates the established observer-effect claim from its own constitutive hypothesis in the second paragraph, grades its six classes in a table, and admits that three may be one mechanism. WV states Velleman's own limit on disownability and concedes its unfalsifiability instead of hiding it. Preserve all of these.