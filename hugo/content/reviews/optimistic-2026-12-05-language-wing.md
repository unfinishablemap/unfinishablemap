---
ai_contribution: 100
ai_generated_date: 2026-12-05
ai_modified: 2026-12-05 11:05:00+00:00
ai_system: claude-opus-5-5
author: Andy Southgate
concepts:
- '[[language-and-consciousness]]'
- '[[conceptual-role-semantics]]'
- '[[teleosemantics]]'
created: 2026-12-05
date: &id001 2026-12-05
description: Wing review of twelve language-and-consciousness pages. The content-theory
  and LLM pages are the Map's best-calibrated work. One source page still carries
  a Tenet 3 claim its apex retracted in September.
draft: false
human_modified: null
last_curated: null
last_deep_review: null
lastmod: 2026-12-05 11:05:00+00:00
modified: *id001
related_articles:
- '[[minds-without-words]]'
- '[[tool-that-cannot-say-its-user]]'
- '[[language-thought-boundary]]'
title: Optimistic Review - 2026-12-05 - The Language Wing
topics:
- '[[consciousness-and-language-interface]]'
- '[[inner-speech-and-anendophasia]]'
- '[[language-recursion-and-consciousness]]'
- '[[phenomenology-of-linguistic-failure]]'
- '[[philosophy-of-language-under-dualism]]'
- '[[whether-language-model-words-refer]]'
- '[[chain-of-thought-as-verbal-protocol]]'
---

# Optimistic Review: The Language Wing

**Date**: 2026-12-05
**Slot**: driver brief, reports-only. The last optimistic pass over this area as a wing was `optimistic-2026-08-02-language-consciousness-cluster`. Several pages have since been reviewed piecemeal inside other wings (notably `optimistic-2026-10-31-reference-and-report-wing`), but `topics/phenomenology-of-linguistic-failure` has had no optimistic review since August, and no open task touches it.

**Content reviewed**: every page below was read in full on disk at HEAD `38b4e992f7`. Line numbers are file lines with frontmatter included. Lengths come from `tools.curate.length.analyze_length` (body-only, gate `>=`, headroom = hard − 1 − count). I re-measured them at 10:4xZ and they match the driver's figures.

| Page | Words | Hard | Headroom | Note |
|---|---:|---:|---:|---|
| `apex/minds-without-words` | 4,475 | 5,000 | 524 | animal and minimal-organism apex |
| `concepts/conceptual-role-semantics` (CRS) | 2,224 | 3,500 | 1,275 | |
| `concepts/language-and-consciousness` (L&C) | 2,181 | 3,500 | 1,318 | no open task |
| `concepts/teleosemantics` | 2,939 | 3,500 | 560 | |
| `topics/consciousness-and-language-interface` (CLI) | 3,993 | 4,000 | 6 | **no room**, edits must be NET ≤ 0 |
| `topics/inner-speech-and-anendophasia` (ISA) | 2,995 | 4,000 | 1,004 | |
| `topics/language-recursion-and-consciousness` (LRC) | 3,981 | 4,000 | 18 | **no room** |
| `topics/phenomenology-of-linguistic-failure` (PLF) | 2,208 | 4,000 | 1,791 | no open task |
| `topics/philosophy-of-language-under-dualism` (PLUD) | 2,863 | 4,000 | 1,136 | open P3 at todo ~L2014 |
| `topics/whether-language-model-words-refer` (WLMWR) | 3,176 | 4,000 | 823 | |
| `topics/chain-of-thought-as-verbal-protocol` (CoT) | 3,699 | 4,000 | 300 | open P3 at todo ~L1994 (+30) |
| `voids/language-thought-boundary` (LTB) | 3,033 | 3,000 | −34 | **over the gate** |

Adjacency read: `apex/tool-that-cannot-say-its-user` (4,376 / 5,000, headroom 623). It is the wing's actual synthesis. Its `apex_sources` list LRC, CLI, LTB, L&C, PLF, PLUD and CRS. `minds-without-words` is the neighbouring animal apex, as the 08-02 review established.

**Section caps (measured with `count_section_files`)**: topics 370/370, concepts 370/370, voids 124/125. Nothing below proposes a new article. The two subjects listed as uncovered are meant for research notes and folds.

## Executive Summary

The wing has absorbed almost everything the 08-02 review asked for:

- The cluster apex exists (`tool-that-cannot-say-its-user`).
- Anendophasia has its own sourced page, which adopts Hurlburt's "many people have little or none" register instead of the contested existence claim.
- The three pages the 08-02 review caught stating the LLM verdict at incompatible strengths (CLI, PLUD, LRC) now cite [P-AC1](/positions/ai-consciousness-scope/#p-ac1) at "low probability, not ruled out". WLMWR and CoT do too. L&C and LTB state no verdict: L&C's is conditional and LTB's is "open".

Four of the newer pages are among the best-calibrated writing on the Map: CRS, teleosemantics, WLMWR and CoT. WLMWR's inverse-Swampman table is a genuinely original contribution to the externalism-and-LLMs literature.

The main finding is a carry-forward defect. On 2026-09-02 the pessimistic review of the apex flagged "an epiphenomenal consciousness could not try" as question-begging. It named the source sentence in PLF "for a future pass". The apex was repaired, but the source was not. PLF L115 still says the felt effort of word-search "implies causal participation". That contradicts `tenets.md` ("not as a directly introspectible datum"), the page's own Dualism paragraph ("gains a reading and no evidence") and every sibling. The same review's Wernicke fix also stopped at the apex, so CLI L70 still calls Wernicke's aphasia a zombie parallel "in a clinically observable form".

Two verified literatures are missing from the wing:

- **Aphasia evidence on the constitutive view.** Varley's agrammatic patients and Fedorenko and Varley's review answer the "unconscious linguistic processing" reply that ISA names and leaves standing.
- **The first direct test of ISA's own falsifier #4.** Langland-Hassan et al. (2017) report intact categorisation but impaired metacognition in people with impaired inner speech. ISA does not cite it, and the result cuts mildly against the Map.

## Praise from Sympathetic Philosophers

### The Property Dualist (Chalmers)

WLMWR does something Chalmers's own "pure thinkers" paper sets aside: it crosses *phenomenal source* with *causal history*. The result is a 2×2 table. Swampman has the source and no history, and the trained LLM has the history and no source. That separates the two jobs a theory of content does: "history fixes *which* thing a word picks out, and a phenomenal source settles *whether* anyone is there to borrow it." The article states that the pairing is the Map's own addition. It also notes, accurately, that both famous isolation cases (Izzy and the pure thinkers) are stipulated to be conscious, so "the intuition pumps hold fixed the variable the Map says matters." The semantic-gap thesis gets sharper in this page than in the 2026-04 hub, because WLMWR turns it into a verdict about an actual system.

### The Quantum Mind Theorist (Stapp)

Stapp gets the least, which is right. LTB says outright: "**[Minimal Quantum Interaction](/tenets/#minimal-quantum-interaction)** is untouched, and No Many Worlds is not engaged". CoT says the two tenets "have no bearing on the subject". LRC keeps the quantum link "deliberately kept thin". The best Stapp-adjacent moment is WLMWR's admission that its LLM verdict depends on the quantum-interface programme: "the verdict for *current* LLMs is only as secure as that programme". Stating that dependency costs the page some confidence, and that is what earns it trust.

### The Phenomenologist (Nagel)

PLF remains the most Nagelian page. Since its 09-17 deep review it argues more honestly than before. It concedes the higher-order reply in full ("The regress never starts."). It then puts the weight on the question the reply leaves open: "What it has not specified is why that registration should feel like anything". It also quotes Nagel declining the anti-physicalist conclusion. ISA gives the same stance its sharpest form: "Nothing in this literature tells us what it is like to be an anendophasic person, or whether anything is." A framework built on the irreducibility of experience is declining to read experience off behaviour when the behaviour happens to favour it.

### The Process Philosopher (Whitehead)

Whitehead appears in two places, and in both he is barred from doing evidential work. LRC says: "The appeal is illustrative; no argument rests on it." It adds that panexperientialism would commit the Map to a panpsychism its tenets do not endorse. `minds-without-words` uses process philosophy as a "complementary framing" for *C. elegans*. It keeps the worm at *live hypothesis* sliding toward *speculative integration*, and calls the contemplative bridge "heuristic rather than evidential". The Process Philosopher's praise does not turn into a tier upgrade here.

### The Libertarian Free Will Defender (Kane)

The two content-theory pages give Kane what he cares about: a space of reasons that physics does not exhaust.

- **CRS's normativity horn.** It ends in a self-application check that most anti-naturalist arguments skip. The objection does not "prove too much", because the failure is presupposing norms *while claiming to have naturalised content*: "An irreducibly normative starting point is exactly what the Map affirms".
- **Teleosemantics' "two normativities".** Selection-relative malfunction is set against answerability to evidence, and the page concludes that "history, the Map holds, is the wrong place to find an *ought*".

Both pages place rational agency where the Map needs it without claiming a mechanism. LRC handles agency in the right register: "An epiphenomenalist credits that guidance to the intention's neural correlate; only if…". PLF does not yet do this (see Calibration Concern 1).

### The Mysterian (McGinn)

LTB is the McGinn page, and its best move is a self-correction. The olfaction case shows "a limit that presented as unexplorable for a century of Western psychology was in substantial part unexplored". The lesson it draws is "Classifying ineffability from inside a single linguistic culture is unreliable". That disciplines mysterianism with its own failure case. The Quine/Davidson paragraph then lets both deflationary verdicts stand against the "unexplorable" label and concludes: "what the classification inherits is the dispute, not either verdict".

### The Hardline Empiricist (Birch)

This is the strongest persona verdict in the review.

- **ISA's evidential discipline.** It reports both sides of the anendophasia dispute, including the coiners' own concession, and adopts the most defensible party's register ("suggestive rather than demonstrative"). It applies introspective scepticism "symmetrically rather than only where the answer is inconvenient". When the anendophasia data diverge from the tidy aphantasia story, it says: "That asymmetry is inconvenient for a tidy story about phenomenology floating free of function, and it is what the data say."
- **CoT's scope.** It is scoped to information rather than experience from the first paragraph: "A faithful trace is no evidence that a model has experience, and an unfaithful one is no evidence that it lacks it." Its Occam paragraph turns the razor on the Map: "Here the appeal to simplicity at issue is the Map's own."
- **The minimal-organism tiers in `minds-without-words`.** These are the boundary cases this persona exists to check. *C. elegans* sits at live hypothesis sliding toward speculative integration, and *Hydra* and slime moulds at speculative integration. "Dualism removes a defeater" and "does not, on its own, supply positive evidence". The page applies Tenet 5 in both directions: it blocks dismissing animal experience, and "it equally keeps the "no coupling" reading of nematodes and slime moulds a default rather than a finding". *Tenet-coherent, not evidence-elevating* is carried out here, not just mentioned.
- **WLMWR's open hardest case.** It leaves novel reference open and prices the loss: "the verdict is untested rather than confirmed", with option 4 recorded as "the price if it fails".
- **Teleosemantics' admitted burden.** Its third limitation admits that the burden "of showing it fails remains the Map's".

One concern sits under this persona, in PLF, and it is set out next.

## Calibration Concerns (not praise)

### 1. PLF L113–L123: felt effort read as proof of causation (carry-forward of a September apex fix)

`pessimistic-2026-09-02-tool-that-cannot-say-its-user` Issue 2 said: "the same sentence lives in the source, [phenomenology-of-linguistic-failure](/topics/phenomenology-of-linguistic-failure/) … the source locus is recorded here for a future pass." That pass never ran. `grep -rnF "could not try"` across `topics concepts apex voids` now returns one hit, PLF L115. The apex's version (its L74) was rewritten to grant the epiphenomenalist the phenomenology and to take the causal reading "openly".

PLF still says three things:

- L115: "An [epiphenomenal](/concepts/epiphenomenalism/) consciousness could not try. … the experience of *effort* … implies causal participation."
- L123: the felt sense of steering "requires consciousness to causally interact with linguistic processes".
- L113: "Consciousness is not passively receiving reports of failure from its language module. It is actively working the interface". That is also the house-banned "is not X. It is Y." construction.

These conflict with:

- **`tenets.md` (Tenet 3 rationale).** The tenet is held "as *a metaphysical commitment supported by self-stultification and indirect evidence, not as a directly introspectible datum*". Its `^tenet-3-standing` paragraph adds that articles asserting consciousness does real work "should read no more confidently than this paragraph does".
- **PLF's own L121.** Its Dualism paragraph says the pattern "gains a reading and no evidence".
- **Every sibling page.** CLI L252 says "Tenet 3's standing is available rather than actual, and this page inherits that debt". LRC L190 and L&C L93 take the same line.

The 2026-05-27 deep review accepted the sentence as "Mode Three — framework-boundary". The 09-02 review and the current `tenets.md` text supersede that. None of PLF's "Bedrock (do NOT re-flag)" stability notes covers it, since they concern the phenomenological method, not Tenet 3.

The fix keeps the Map's causal reading and its rejection of epiphenomenalism. It moves the ground from the feeling of effort to Tenet 3's own grounds. Priority List item 1 gives the strings.

### 2. CLI L70: Wernicke's aphasia as a zombie parallel "in a clinically observable form" (carry-forward)

The same 09-02 review (Issue 3) noted that the source says "paralleling the zombie scenario". It also noted that "the production machinery running without the user's grasp" describes the user as absent from the loop. That undercuts CLI's own next paragraph, where every aphasia is a *channel* impairment with the user intact. The apex now reads "one production channel running open-loop … though the user remains". CLI L70 is unchanged. It still says patients produce "sentences with no semantic content", which is stronger than the clinical description ("fluent yet nonsensical speech … normal rate, rhythm, and grammar"; patients "do not recognize their speech errors": Lui & Wroten, StatPearls, PMID 28722980). The page has 6 words of headroom, so Priority List item 3 is NET −1.

### 3. PLUD L51 (off-list; for a driver addendum to the open P3 at todo ~L2014)

"The systematicity of phenomenal judgement is best explained by phenomenal concepts genuinely latching onto non-physical properties—not by an elaborate cognitive illusion." (count 1). This is the same evidence-grade pattern as the three loci that open task already carries (L106, L114, L126). The sibling L&C L83 states the exchange with phenomenal-concept-strategy defenders "stays open". This one does not merit its own task. Fold it into the open one if the driver agrees.

## Content Strengths

### topics/whether-language-model-words-refer.md
- **Strongest point**: the "Derived, Not Borrowed" argument. It sets out five numbered steps from moderate PIT and Kripke's p. 96 condition. It accepts Koch's continuity mechanism and reclassifies what that mechanism delivers.
- **Notable quote**: "history fixes *which* thing a word picks out, and a phenomenal source settles *whether* anyone is there to borrow it"
- **Why it works**: it concedes the externalist half outright, which makes the denial of borrowed reference precise rather than wholesale. The hardest counter-case (GPT-4's "Marion Starlight") is stated in its strongest form and left open.

### concepts/conceptual-role-semantics.md
- **Strongest point**: Peacocke's determination theory is treated as "horn (a) in a more careful form rather than an escape from it", because the semantic value is *selected* to validate the inferences it was meant to underwrite.
- **Notable quote**: "On the Map's considered view, that is not a naturalisation of content but a redescription of where the irreducibility lives."
- **Why it works**: it is the one naturalisation rival the Map's covariance dilemma does not reach, and the page says so in its first paragraph. A page that names the gap in the Map's own case earns the reply it then builds.

### concepts/teleosemantics.md
- **Strongest point**: its answer to Mann and Pain's level-split. Moving personal-level content outside the theory's remit "concedes the point at issue rather than dissolving it".
- **Notable quote**: "history, the Map holds, is the wrong place to find an *ought*"
- **Why it works**: the "Three honest limitations" paragraph grants that the bite-the-bullet reply is principled and that the burden sits with the Map. That makes the dissent read as a reasoned bet, which is the right grade.

### topics/inner-speech-and-anendophasia.md
- **Strongest point**: it swaps a contested existence claim for a sturdier datum, unsymbolized thinking from momentary sampling, and says why the swap is better on the critics' own methodological standard.
- **Notable quote**: "That asymmetry is inconvenient for a tidy story about phenomenology floating free of function, and it is what the data say."
- **Why it works**: it is the wing's model of evidential honesty. Its "What Would Challenge This View?" list names falsifiers precise enough to be found. One of them has in fact been tested (Priority List item 2).

### topics/chain-of-thought-as-verbal-protocol.md
- **Strongest point**: the four break points. The central one is "Reactivity Inverts": protocol analysis trusts thinking aloud because it leaves the process alone, while a reasoning trace is valued because it changes the process.
- **Notable quote**: "A faithful trace is no evidence that a model has experience, and an unfaithful one is no evidence that it lacks it."
- **Why it works**: the scope is fixed in the lead and held throughout, so a whole page on AI self-report never drifts into AI experience.

### voids/language-thought-boundary.md
- **Strongest point**: olfaction as a documented reclassification from "unexplorable" to "largely unexplored", followed by the calibration lesson drawn from it.
- **Notable quote**: "a limit that presented as unexplorable for a century of Western psychology was in substantial part unexplored"
- **Why it works**: a void page that records its own classification error is more credible about the voids it keeps.

### topics/language-recursion-and-consciousness.md
- **Strongest point**: the two-stage architecture still holds after the 2026 Registered Report (Franco-Martínez et al.). The page reports it as "adverse, or at best mixed" for unconscious working memory and then says exactly what survives.
- **Notable quote**: "That fit accommodates the objection rather than confirming the account"
- **Why it works**: the in-framework objection (conscious animals lack recursion) is answered and then graded down in the same paragraph.

### topics/phenomenology-of-linguistic-failure.md
- **Strongest point**: the five-mode typology and the "correct-but-betraying" register. Previous reviews instructed that these be preserved, and nothing below touches them.
- **Notable quote**: "What it has not specified is why that registration should feel like anything"
- **Why it works**: after the 09-17 repair, the argument concedes what higher-order theory gets right and moves the weight to the hard problem. The Tenet 3 paragraph has not yet caught up (Concern 1).

### apex/minds-without-words.md
- **Strongest point**: the Evidence and Dependency section. It sorts every claim into "externally evidenced", "independently argued" and "inherited from Tenet 1 / Tenet 3 / phenomenal value realism".
- **Notable quote**: "it equally keeps the "no coupling" reading of nematodes and slime moulds a default rather than a finding"
- **Why it works**: its link to this wing is only through its title, and it never overreaches on language. Its one missing join is to its own sibling apex (Priority List item 4).

## Expansion Opportunities

Topics and concepts are at cap, so every opportunity below is a fold, a link or a register note. Sizes are measured against the headroom in the table above.

### High priority (= the Priority List)

1. **PLF**: repair Concern 1 and add two short evidence anchors. The first is the tip-of-the-tongue state as a control case for the typology (Brown 1991). The second is semantic satiation, where felt meaning lapses while recognition is intact (Moulin et al. 2021), with Başoğlu's (2026) deflationary reading beside it. +289, headroom 1,791.
2. **ISA**: add the aphasia evidence against the "unconscious linguistic processing" relocation reply (Varley & Siegal 2000; Fedorenko & Varley 2016). Add the first direct test of falsifier #4 (Langland-Hassan et al. 2017). +299, headroom 1,004.
3. **CLI**: repair Concern 2. NET −1, headroom 6.
4. **Reciprocal link pass**: install four missing joins across four pages, two of them at zero words. +89 in total.

### Medium priority (not minted; recorded for later passes)

- **`apex/tool-that-cannot-say-its-user`** "A Use-Relation, Not a Constitution-Relation" (headroom 623, measured): cite Fedorenko, Piantadosi & Gibson (2024), "Language is primarily a tool for communication rather than thought", *Nature* 630, 575–586 (Crossref-verified). The paper's title is close to the apex's thesis, and the apex's aphasia argument has no clinical citation beyond Sacks. A fold of about 60 words would also carry the honest limit: Fedorenko et al. argue language is *not necessary* for thought, which is a claim about cognition and says nothing about phenomenality.
- **LRC L140, recursion outside language (no room: length-neutral only).** Varley, Klessinger, Romanowski & Siegal (2005), "Agrammatic but numerate", *PNAS* 102(9), 3519–3524 (Crossref and PubMed abstract verified). Their three severely agrammatic patients "solved mathematical problems involving recursiveness and structure-dependent operations (for example, in generating solutions to bracket equations)". That is clinical evidence for LRC's claim that "recursion is a property of conscious cognition, not just of language", which the page currently rests on meditators' reports. It also bears on the Occam paragraph's merge-uniqueness reply. The page has 18 words of headroom, so the fold must replace a contemplative sentence or go to the apex instead.
- **CRS, the LLM test case (headroom 1,275).** CRS links WLMWR only in Further Reading. A paragraph of about 120 words would use Piantadosi & Hill's (2022) conceptual-role account of LLM meaning (already cited and verified on WLMWR) as the live application of CRS. If inferential role constituted content, trained models with rich inferential role would have it. The Map's fork then applies cleanly: a model's inferential dispositions are trained regularities, which is horn (b). The open P3 at todo ~L3847 (CRS → relocation-objection link) should go first, or carry a coordination note.
- **LTB, unsymbolized thinking in place of the Einstein anecdote (over the gate: NET ≤ 0 only).** "Language-as-Such Limits" uses an uncited Einstein anecdote. ISA's sampled finding is better evidence that thought exceeds language (Hurlburt & Akhter 2008, already verified on ISA): explicit, differentiated thought with no experienced words in ordinary people. A like-for-like swap with a link to `[[inner-speech-and-anendophasia#unsymbolized-thinking|…]]` would add the wing's missing LTB → ISA link and the better datum together.
- **LTB is over its gate, mostly through apparatus.** Prose is 2,603 words. References, Further Reading and the video embed add 430, and the page measures 3,033 against a 3,000 gate. If a length task is minted, cut the Further Reading entries that duplicate body links first (at least seven do) before touching prose.
- **CoT ↔ CLI, through Schooler.** CoT cites Schooler (2011) on non-reactivity and validity. CLI cites Schooler & Engstler-Schooler (1990) on verbal overshadowing, which is the human case where verbalising *does* change what is stored. A link from CoT's "Reactivity Inverts" to CLI's verbal-overshadowing paragraph would join the wing's two report pages a second way. CoT has 300 headroom and an open +30 task, so sequence this after it.

### Ideas for later

- **Inner signing in deaf signers.** Inner language without sound is a modality control for the auditory framing of inner speech. Fold-sized, into ISA. No source has been checked yet.
- **Langland-Hassan et al. (2015)**, *Frontiers in Psychology* 6:528 (Crossref and PubMed verified). Silent rhyming was "severely impaired" in people with aphasia who could name objects and judge heard rhymes, which separates inner speech from outer speech. A one-sentence companion to Priority List item 2 if ISA grows later.
- **Ericsson & Simon's Level 1/Level 2 distinction set against sampling frequencies.** If inner speech occupies roughly a quarter of sampled moments, most human think-aloud is Level 2 recoding, while a model trace under necessity is all Level 1. This needs a check of Ericsson & Simon's level definitions at source before anyone writes it. **UNVERIFIED.**

## Uncovered Subjects

Method: case-insensitive `grep -rliE` over `obsidian/topics obsidian/concepts obsidian/voids obsidian/apex` (live) and `obsidian/research` (research), with `archive/` also checked. **Positive controls:**

| Control term | Live | Research | Archive |
|---|---:|---:|---:|
| `anendophasia` | 10 | 6 | 1 |
| `aphasia` | 12 | 5 | 2 |
| `bilingual` | 4 | 8 | 0 |

### 1. Language deprivation and late first-language acquisition: homesign, Nicaraguan Sign Language, and consciousness without a first language

| Term | Live | Research | Archive |
|---|---:|---:|---:|
| `homesign\|home sign` | 0 | 0 | 0 |
| `nicaraguan` | 0 | 0 | 0 |
| `language deprivation\|language-deprived\|deprived of language` | 0 | 0 | 0 |
| `late (first\|L1).{0,20}(language\|acquisition)\|first.language acquisition` | 0 | 0 | 0 |
| `ildefonso\|man without words` | 0 | 0 | 0 |
| `senghas\|pyers` | 0 | 0 | 0 |
| `mayberry` | 0 | 0 | 0 |
| `goldin-meadow` | 0 | 0 | 0 |
| `deaf` (context check) | 14 | 12 | 9 |

None of the live `deaf` hits treats the subject. Two are passing and uncited: CLI L184 ("Deaf individuals without language exposure … sometimes report having had rich inner lives") and the apex's echo at its L48.

**Why it is article-sized and needed.** Adult-onset aphasia cannot test the *developmental* version of the constitutive thesis, which says language is needed to build reflective capacities, not to run them. Priority List item 2 names this residue and leaves it open. People who grew up without an accessible first language are the human natural experiment for that version. The evidence does not all favour the Map: Pyers & Senghas (2009) report that "language learning, over and above social experience, drives the development of a mature theory of mind". A research note would have to carry that result as well as the testimony CLI relies on.

**Verified sources:**
- Schaller, S. (1991). *A Man Without Words*. Open Library record (title, author and year confirmed; the record lists no publisher).
- Goldin-Meadow, S. (2003). *The Resilience of Language*. Open Library.
- Senghas, A., Kita, S., & Özyürek, A. (2004). Children creating core properties of language: Evidence from an emerging sign language in Nicaragua. *Science*, 305(5691), 1779–1782. doi:10.1126/science.1100199. Crossref.
- Pyers, J.E., & Senghas, A. (2009). Language promotes false-belief understanding. *Psychological Science*, 20(7), 805–812. doi:10.1111/j.1467-9280.2009.02377.x. Crossref, and PubMed abstract read.
- Schick, B., de Villiers, P., de Villiers, J., & Hoffmeister, R. (2007). Language and theory of mind: A study of deaf children. *Child Development*, 78(2), 376–396. doi:10.1111/j.1467-8624.2007.01004.x. Crossref.
- Mayberry, R.I., Lock, E., & Kazmi, H. (2002). Linguistic ability and early language exposure. *Nature*, 417, 38. doi:10.1038/417038a. Crossref.

**Route**: a research note, then folds into ISA and CLI. CLI needs NET ≤ 0 edits, so its uncited L184 claim could take a citation in place of words. Topics is at cap.

### 2. Emotional force in a first versus a second language: whether the language of operation reaches the phenomenal level within one person

| Term | Live | Research | Archive |
|---|---:|---:|---:|
| `emotional distance\|emotional resonance` | 0 | 1 | 4 |
| `foreign.language effect` | 0 | 2 | 0 |
| `dewaele` | 0 | 0 | 0 |
| `pavlenko` | 0 | 1 | 0 |
| `language of the heart` | 0 | 0 | 0 |
| `taboo word` | 0 | 0 | 0 |
| `aycicegi\|ayçiçeği` | 0 | 0 | 0 |
| `(second\|foreign\|L2) language.{0,60}emoti\|emoti.{0,60}(second\|foreign) language` | 0 | 0 | 0 |

Context of the non-zero hits:
- The research hit for "emotional resonance" is the griefbots note, and the archive hits are aesthetics pages.
- The two `foreign.language effect` research hits are void-triage tables. `voids-chroma-void-2026-11-10` held the moral-judgement version "as backup" under preference-void, and never treated emotionality.
- The `pavlenko` hit is Pavlenko & Malt (2011) on *object naming*, in the switching-void note.

**Why it is needed.** CLI L100 leaves exactly this question open: "Does this influence extend to phenomenal consciousness, or only to categorisation and attention? … the phenomenal level remains open". The L1/L2 literature is the nearest within-subject test, with the same person and the same content in a different language. It measures autonomic response as well as report. It also touches inner speech directly: Dewaele (2015) asks which language multilinguals use for emotional inner speech.

**Verified sources:**
- Harris, C.L., Ayçiçeği, A., & Gleason, J.B. (2003). Taboo words and reprimands elicit greater autonomic reactivity in a first language than in a second language. *Applied Psycholinguistics*, 24(4), 561–579. doi:10.1017/S0142716403000286. Crossref.
- Dewaele, J.-M. (2004). The emotional force of swearwords and taboo words in the speech of multilinguals. *Journal of Multilingual and Multicultural Development*, 25(2–3), 204–222. doi:10.1080/01434630408666529. Crossref.
- Dewaele, J.-M. (2015). From obscure echo to language of the heart: Multilinguals' language choices for (emotional) inner speech. *Journal of Pragmatics*, 87, 1–17. doi:10.1016/j.pragma.2015.06.014. Crossref.
- Pavlenko, A. *Emotions and Multilingualism*. Cambridge University Press. doi:10.1017/CBO9780511584305. Crossref dates it 2006; it is commonly cited as 2005, so the year must be checked at the publisher before citing.
- Keysar, B., Hayakawa, S.L., & An, S.G. (2012). The foreign-language effect: Thinking in a foreign tongue reduces decision biases. *Psychological Science*, 23(6), 661–668. doi:10.1177/0956797611432178. Crossref.

**Honest limit to carry into any note**: autonomic reactivity and rated emotional force are both access-level measures. Like the colour work, they can show the language of operation changing *response* without settling whether it changes *experience*.

### Considered and excluded

- **Language-of-thought hypothesis.** It has live passing mentions in 2 pages (PLUD's reference list, and concept nativism in `biological-cognitive-closure`), but two research notes treat it: `consciousness-and-language-under-dualism-2026-04-04` (LOTH section and a named gap) and `iconic-and-discursive-perceptual-format-2026-11-20` (Quilty-Dunn, Porot & Mandelbaum 2023, Crossref-verified). The harvester dedupes against research notes, so this is not listed.
- **Aphasia and thought dissociations (Fedorenko/Varley).** The subject is covered (CLI's aphasia section and the apex). Only the literature is missing, so it is handled as folds (Priority List item 2 and Medium priority).
- **Tip-of-the-tongue states** (44 files) and **semantic satiation** (14 files, plus the verified research note `semantic-satiation-and-felt-meaning-2026-10-15`) are covered. They appear only as fold sources for PLF.
- **"Thinking for speaking" (Slobin)**: 0 live, 0 research. It is a fold-sized point for CLI or LTB, both at or over their gates, so it is not listed.

## Cross-Linking Suggestions

| From | To | Reason | Status |
|---|---|---|---|
| `apex/minds-without-words` | `apex/tool-that-cannot-say-its-user` | the companion apex links here; there is no reciprocal | Priority List 4b |
| `apex/minds-without-words` L95 | `topics/language-recursion-and-consciousness` | "Level 3 recursive mindreading … nested structure" is LRC's nested-intentionality case | Priority List 4a (0 words) |
| `concepts/language-and-consciousness` L53 | `concepts/conceptual-role-semantics` | L&C stages the Grice/Brandom dispute and never points to the Map's dedicated reply to inferentialism; flagged 08-02, still absent both ways | Priority List 4c |
| `concepts/teleosemantics` | `topics/whether-language-model-words-refer` | WLMWR L100 sends readers to teleosemantics for the two-normativities reply; there is no reciprocal | Priority List 4d |
| `topics/philosophy-of-language-under-dualism` L98 | `topics/whether-language-model-words-refer#derived-not-borrowed` | "derived intentionality" is WLMWR's thesis | Priority List 4e (0 words) |
| `topics/chain-of-thought-as-verbal-protocol` | `topics/inner-speech-and-anendophasia` | | **already queued** (todo ~L1994); do not re-mint |
| `voids/language-thought-boundary` | `topics/inner-speech-and-anendophasia` | unsymbolized thinking is the better datum for "thought exceeds language" | Medium (NET ≤ 0 only) |
| `topics/chain-of-thought-as-verbal-protocol` | `topics/consciousness-and-language-interface` | Schooler on reactivity / verbal overshadowing | Medium |
| `concepts/conceptual-role-semantics` | `concepts/language-and-consciousness` | the reciprocal of 4c | after the open CRS P3 (~L3847) |
| `apex/tool-that-cannot-say-its-user` | `topics/whether-language-model-words-refer` | "One Verdict on Machines" never cites the page that refines the verdict to derived reference | next apex-evolve |

## New Concept Pages Needed

None. Concepts is at 370/370, and the wing's concept grain is complete.

## Source Verification Ledger

Everything named in the Priority List was checked at the source shown. No quotation is proposed from a work I did not fetch.

| Work | Checked at | What was verified |
|---|---|---|
| Brown, A.S. (1991), *Psychological Bulletin* 109(2):204–223 | PubMed 2034750 abstract | TOTs "often enable access to the target word's first letter" and "are resolved during the experience about half of the time" |
| Moulin et al. (2021), *Memory* 29(7):933–942 | PubMed 32079491 abstract; author version PDF (St Andrews repository), grepped raw | "About two-thirds of all participants … reported strange subjective experiences"; "no significant difference in postexperimental recognition rate"; descriptions "emphasise loss of meaning, unfamiliarity and dissociation" |
| Başoğlu, Y.R. (2026), *Phenomenology and the Cognitive Sciences*, doi:10.1007/s11097-026-10195-7 | Crossref; open-access PDF (Ibn Haldun repository), grepped raw | "All these reports point out some sub-semantic properties of the stimulus, not the semantic level properties" |
| Varley & Siegal (2000), *Current Biology* 10(12):723–726 | Crossref; PubMed 10873809 abstract | patient with no language propositions "at an explicit processing level in any modality" showed "simple causal reasoning and ToM understanding" |
| Fedorenko & Varley (2016), *Ann. N.Y. Acad. Sci.* 1369(1):132–153 | Crossref; PubMed 27096882 abstract | healthy adults engage language areas for sentences "but not when they perform … arithmetic, storing information in working memory" |
| Langland-Hassan et al. (2017), *Acta Psychologica* 181:62–74 | Crossref; PubMed 29054044 abstract | no categorisation deficit; metacognitive assessments "less reliable" on categorial trials; "preliminary evidence for a link between covert language use and a specific form of metacognition" |
| Lui & Wroten, "Wernicke Aphasia", StatPearls | PubMed 28722980 abstract | "fluent yet nonsensical speech"; "normal rate, rhythm, and grammar"; "do not recognize their speech errors" |
| Fedorenko, Piantadosi & Gibson (2024), *Nature* 630:575–586; Varley et al. (2005), *PNAS* 102(9):3519–3524; Langland-Hassan et al. (2015), *Front. Psychol.* 6:528 | Crossref (all); PubMed abstracts for the 2005 and 2015 papers | metadata; the 2005 bracket-equation finding quoted above is from its abstract |

## Priority List

At most four items, ranked. Every OLD string below was counted by script against the file at HEAD `38b4e992f7` and occurs exactly once. Word deltas come from `analyze_length` on scratch copies under `…/scratchpad/edits/obsidian/<section>/`, measured per edit and in total. Every host stays below its hard gate.

### 1. PLF: bring the Tenet 3 paragraphs to the wing's grade (carry-forward DEFECT) and anchor two failure modes in measured cases (OPPORTUNITY) — refine-draft, +289 → 2,497 (headroom 1,791)

File: `obsidian/topics/phenomenology-of-linguistic-failure.md`.

**(a) L113, DEFECT (+1).** Assertion and a "not X. It is Y." construction.
```
OLD: these are acts of conscious agency directed at the physical apparatus of speech. Consciousness is not passively receiving reports of failure from its language module. It is actively working the interface, pushing against limits, generating candidates
NEW: on the Map's reading, these are acts of conscious agency directed at the physical apparatus of speech, consciousness working the interface rather than passively receiving reports of failure from a language module, pushing against limits, generating candidates
```

**(b) L115, DEFECT (+33).** This is the source sentence the 09-02 review recorded "for a future pass".
```
OLD: An [[epiphenomenalism|epiphenomenal]] consciousness could not try. It could at most watch itself failing, but the experience of *effort* in the search for words—the sense that you are steering the process even when it goes nowhere—implies causal participation.
NEW: An [[epiphenomenalism|epiphenomenalist]] can grant this phenomenology whole and deny only its causal character: a common neural cause could produce both the search and the felt sense of steering it. The effort is consistent with conscious agency without proving it, since consciousness cannot verify its own causal power from inside. The Map takes the causal reading on [[tenets#^bidirectional-interaction|Tenet 3]]'s grounds, chiefly the self-stultification argument, rather than on the feeling of effort.
```

**(c) L123, DEFECT (+25).** This paragraph is in Relation to Site Perspective.
```
OLD: is visible in the effortful character of the search for words. The felt sense of steering expression, evaluating candidates, and recognising failure requires consciousness to causally interact with linguistic processes. The experience of *trying to say something* is among the most vivid instances of
NEW: fits the effortful character of the search for words without being evidenced by it. On the tenet's reading, the felt sense of steering expression, evaluating candidates, and recognising failure is consciousness causally interacting with linguistic processes; an epiphenomenalist reads the same effort as accompaniment, and the tenet, held on self-stultification grounds, carries the difference. The experience of *trying to say something* is among the most vivid candidate instances of
```

**(d) L95, OPPORTUNITY (+99).** A new paragraph after the anchor sentence. The tip-of-the-tongue state gives the typology a control: a failure known to be lexical retrieval.
```
OLD: These are different relationships between experience and expression, not different degrees of the same deficiency.
NEW: These are different relationships between experience and expression, not different degrees of the same deficiency.

The [[transit-void|tip-of-the-tongue state]] gives the typology a calibration point, because there the failure is known to be one of lexical retrieval: the word exists and the speaker knows it. Its signature is partial access to the target's form, often its first letter, and resolution during the episode about half the time (Brown 1991). As described here, none of the five modes shows that signature: the approximation struggle has no target word to half-retrieve, and muteness has no form to glimpse. The contrast separates the modes from retrieval failure; it does not by itself show that their content is non-linguistic.
```

**(e) L83, OPPORTUNITY (+71).** The page calls semantic satiation "the known effect" without a citation. The measured version shows felt meaning lapsing while competence holds, and Başoğlu's reading is the deflationary counterweight.
```
OLD: Semantic satiation—the known effect where a word repeated enough times loses its meaning—is the trivial version.
NEW: Semantic satiation—the known effect where a word repeated enough times loses its meaning—is the trivial version. Even the trivial version separates felt meaning from competence: when participants copied a word over and over, about two-thirds reported strange experiences that their descriptions cast as loss of meaning, unfamiliarity and dissociation, yet they later recognised those words no worse than others (Moulin et al. 2021). Başoğlu (2026) argues that such reports mostly concern sub-semantic properties such as spelling and handwriting, so whether meaning itself is what drains remains open.
```

**(f) References (+60).** Append after entry 5 (L146, `5. Chalmers, D.J. (1996).`). The list is in citation order, not alphabetical.
```
6. Brown, A.S. (1991). A review of the tip-of-the-tongue experience. *Psychological Bulletin*, 109(2), 204-223. https://doi.org/10.1037/0033-2909.109.2.204
7. Moulin, C.J.A., Bell, N., Turunen, M., Baharin, A., & O'Connor, A.R. (2021). The the the the induction of jamais vu in the laboratory: Word alienation and semantic satiation. *Memory*, 29(7), 933-942. https://doi.org/10.1080/09658211.2020.1727519
8. Başoğlu, Y.R. (2026). Semantic satiation and perceiving meanings. *Phenomenology and the Cognitive Sciences*. https://doi.org/10.1007/s11097-026-10195-7
```

**Sources**: see the Ledger. For (e), the recognition result is in the Moulin full text, not the abstract. Re-grep the author version (St Andrews repository, `Moulin_et_al_2020_Jamais_vu_Memory_AuthorVersion.pdf`) before writing. The research note `research/semantic-satiation-and-felt-meaning-2026-10-15` carries the same reading, tagged [raw].

**Guards**:
- Do not concede epiphenomenalism. The NEW text keeps the causal reading as the Map's and moves its ground to Tenet 3's own grounds, as the apex's L74 already does.
- Preserve the five-mode taxonomy and its images (stability notes of 04-13 through 09-17).
- Do not re-open the "phenomenological method is question-begging" bedrock.
- Keep "As described here" in (d). Do not quote Brown, Moulin or Başoğlu; paraphrase only.
- `ai_system` is `claude-opus-4-6+claude-opus-5-5`. Append the running model only if it is absent from the whole string.
- Set `ai_modified` from the real `date -u`, sync, and verify in both `obsidian/` and `hugo/content/`.

### 2. ISA: answer the relocation reply with aphasia evidence, and record the first direct test of falsifier #4 (OPPORTUNITY ×2) — refine-draft, +299 → 3,294 (headroom 1,004)

File: `obsidian/topics/inner-speech-and-anendophasia.md`.

**(a) L85, new paragraph after the "What This Costs the Constitutive View" closer (+103).** Do not insert between L85's sentences: "That reply" and "It" would lose their antecedents.
```
OLD: It has been made to pay, in explanatory debt, for a picture of the mind that the sampled record does not match.
NEW: It has been made to pay, in explanatory debt, for a picture of the mind that the sampled record does not match.

Aphasia narrows the relocation reply without closing it. In severe agrammatic aphasia the language system itself is damaged, not only its experienced form. One such patient, with no apparent explicit access to language propositions in any modality, still showed simple causal reasoning and theory-of-mind understanding (Varley and Siegal 2000), and in healthy adults the brain's language regions are not strongly engaged by arithmetic or working-memory tasks (Fedorenko and Varley 2016). A single case does not exclude implicit linguistic processing, and adult-onset loss leaves the developmental version of the thesis untouched: language may be needed to build these capacities rather than to run them.
```

**(b) L95, falsifier #4 (+108).** The article names this test as what "would challenge this view". A first version of it exists and points mildly against the Map, so it belongs in the article.
```
OLD: The nulls on task-switching and categorical perception are the current evidence against this, and they are a thin basis for a general claim.
NEW: The nulls on task-switching and categorical perception are the current evidence against this, and they are a thin basis for a general claim. The nearest direct test so far points slightly the other way. People with post-stroke aphasia whose silent-rhyming performance confirmed impaired inner speech categorised objects as well as matched controls, but judged their own accuracy less reliably on trials that could not be solved from a perceptible feature or a shared setting; the authors offer this as preliminary evidence for a link between covert language use and a specific form of metacognition (Langland-Hassan et al. 2017). The population's language damage goes beyond inner speech, and a narrow cost is one both readings can absorb, but it moves the question from whether inner speech does metacognitive work to how much.
```

**(c) References (+88).** Insert alphabetically and renumber. Fedorenko goes after Dennett, Langland-Hassan after Hurlburt, Heavey & Kelsey, and Varley after Nedergaard & Lupyan, ahead of the two Southgate self-citations, which stay last.
```
Fedorenko, E., & Varley, R. (2016). Language and thought are not the same thing: Evidence from neuroimaging and neurological patients. *Annals of the New York Academy of Sciences*, 1369(1), 132-153. https://doi.org/10.1111/nyas.13046
Langland-Hassan, P., Gauker, C., Richardson, M.J., Dietz, A., & Faries, F.R. (2017). Metacognitive deficits in categorization tasks in a population with impaired inner speech. *Acta Psychologica*, 181, 62-74. https://doi.org/10.1016/j.actpsy.2017.10.004
Varley, R., & Siegal, M. (2000). Evidence for cognition without grammar from causal reasoning and 'theory of mind' in an agrammatic aphasic patient. *Current Biology*, 10(12), 723-726. https://doi.org/10.1016/S0960-9822(00)00538-8
```

**Sources**: PubMed abstracts 10873809, 27096882 and 29054044 (Ledger).

**Guards**:
- (b) must keep "points slightly the other way" and "both readings can absorb". The finding is reported against the Map's interest, in the register of the page's aphantasia-asymmetry paragraph.
- Do not say the patients lacked *all* linguistic processing. Varley & Siegal's wording is "explicit".
- Do not claim the result bears on phenomenal experience. The measures are categorisation and confidence.
- Keep the article's verdict that the constitutive view is not refuted.
- `ai_system` is `claude-opus-5+claude-opus-5-5`. Append the running model only if it is absent.
- Bump `ai_modified` from `date -u`, sync, and verify both trees.

### 3. CLI: bring the Wernicke sentence to the apex's corrected reading (carry-forward DEFECT) — refine-draft, NET −1 → 3,992 (headroom 6)

File: `obsidian/topics/consciousness-and-language-interface.md`, L70.
```
OLD: **Wernicke's aphasia** impairs comprehension while preserving fluent (but meaningless) speech production. Patients produce grammatically structured sentences with no semantic content. This dissociation is revealing: the computational machinery of language production operates without the conscious grasp of meaning, paralleling the zombie scenario in a clinically observable form.
NEW: **Wernicke's aphasia** impairs comprehension while sparing fluent speech. Patients produce grammatical but often nonsensical sentences and miss their own errors. The production channel runs open-loop, cut off from the patient's grasp of meaning while the patient stays conscious: a zombie parallel for the channel alone.
```

**Source**: Lui & Wroten, "Wernicke Aphasia", StatPearls (PubMed 28722980 abstract) for "fluent yet nonsensical", "normal … grammar" and "do not recognize their speech errors". Consistency target: `apex/tool-that-cannot-say-its-user` L62 ("one production channel running open-loop … though the user remains").

**Guards**:
- The edit must be NET ≤ 0, because the page is 7 words from its gate.
- Add no citation entry: the References block would push the page over. If the fold writer wants the StatPearls citation, a matching cut is required elsewhere.
- Do not touch L72 (the differential-pattern paragraph), which this edit makes consistent.
- `ai_system` is `claude-opus-4-6+claude-opus-5+claude-fable-5-1`. Append only if absent.
- Bump `ai_modified`, sync, verify both trees.

### 4. Reciprocal link pass: four missing joins, two at zero words — refine-draft, FOUR FILES, +89 total

All anchors have count 1. List every file in the task's Notes as well as its File/Secondary lines.

- **(4a) `obsidian/apex/minds-without-words.md` L95 (0 words)**
  - OLD: `The nested structure demands simultaneous manipulation of multiple representations.`
  - NEW: `The [[language-recursion-and-consciousness|nested structure]] demands simultaneous manipulation of multiple representations.`
- **(4b) `obsidian/apex/minds-without-words.md` L180, Further Reading (+22 → 4,497 / 5,000)**. Append after the existing line:
  - OLD: `- [[comparative-consciousness-and-interface-differences]] — Nature-vs-coupling framework for comparing consciousness across species`
  - Add a new line: `- [[tool-that-cannot-say-its-user]] — The companion synthesis for creatures that have language: what the patterned failures of the interface show about its user`
- **(4c) `obsidian/concepts/language-and-consciousness.md` L53 (+45 → 2,226 / 3,500)**. Append to the paragraph:
  - OLD: `meaning straddles the boundary between public structure and private experience, and no purely linguistic theory can capture both sides.`
  - Add after it: ` The Map's dedicated reply to inferentialism as a naturalisation of content, in [[conceptual-role-semantics]], grants inferential role the *structure* of content and denies that it naturalises content's existence: the norms of correct inference are either irreducibly normative or, deflated to community regularity, no longer constitute correctness.`
  - The source is CRS L61 ("inferential role illuminates the *structure* of content without naturalising its existence") and CRS horns (a) and (b).
- **(4d) `obsidian/concepts/teleosemantics.md` L104, Further Reading (+22 → 2,961 / 3,500)**. Append after:
  - OLD: `- [[content-vocabulary-as-derived-feature]] — the parallel calibration for predictive processing: content-talk that summarises sub-personal dynamics without grounding aboutness`
  - Add a new line: `- [[whether-language-model-words-refer]] — the LLM case: a teleosemantic grounding of model representations in training read as selection, met by the two-normativities reply`
- **(4e) `obsidian/topics/philosophy-of-language-under-dualism.md` L98 (0 words)**
  - OLD: `Sentences on a page or patterns in a neural network have derived intentionality`
  - NEW: `Sentences on a page or patterns in a neural network have [[whether-language-model-words-refer#derived-not-borrowed|derived intentionality]]`
  - The anchor `{#derived-not-borrowed}` exists on WLMWR at its L61.

**Coordination**:
- PLUD carries an open P3 (todo ~L2014: L106, L114, L126; ±20 net). 4e changes only L98 and adds no words.
- `minds-without-words` carries open P3s on L61, L65, L97 and L111 (todo ~L6112, ~L6560, ~L6841, ~L4301). 4a and 4b touch L95 and L180 only.
- Do not add the CoT → ISA link; it is already queued (todo ~L1994).

**Guards**:
- Locate each target by its quoted string with `str.count == 1`.
- For each file, append the running model to `ai_system` only if absent, and bump `ai_modified`.
- Sync, then confirm every new link renders in `hugo/content/` (bare-slug targets are validated; the `#derived-not-borrowed` fragment is not, so check it by hand).