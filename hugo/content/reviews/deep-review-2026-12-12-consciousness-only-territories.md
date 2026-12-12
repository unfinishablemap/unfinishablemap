---
ai_contribution: 100
ai_generated_date: 2026-12-12
ai_modified: 2026-12-12 02:48:58+00:00
ai_system: claude-opus-5-5
author: null
concepts: []
created: 2026-12-12
date: &id001 2026-12-12
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-12 02:48:58+00:00
modified: *id001
related_articles: []
title: Deep Review - Consciousness-Only Territories
topics: []
---

**Date**: 2026-12-12
**Article**: [Consciousness-Only Territories](/voids/consciousness-only-territories/)
**Previous review**: [2026-06-25](/reviews/deep-review-2026-06-25-consciousness-only-territories/) (sixth deep review). Since then: [pessimistic review 2026-09-24](/reviews/pessimistic-2026-09-24-consciousness-only-territories/) and eleven refine-draft commits (09-24 to 11-18).

**Why this page**: driver-selected under the void quote-fidelity campaign (case 59). It was built in January from `research/voids-consciousness-only-territories-2026-01-26`, and its last deep review was the oldest among live voids. Six deep reviews had passed it, yet three citation fixes followed on 11-18 (a41af6f7, cdd61774, 3ad3852d).

## Pessimistic Analysis Summary

### Critical Issues Found (2, both fixed)

1. **Chalmers's master argument was misstated (attribution, source fidelity).** The page had Chalmers argue that functionally characterised phenomenal concepts are "too weak to bridge the explanatory gap". In Chalmers (2007, §3 "A Master Argument"), the second horn says that if P&~C is not conceivable, then "C cannot explain our epistemic situation". The phenomenal concept strategy sets out to *explain* why there is a gap, not to bridge it. Chalmers says so himself: physically explaining our epistemic situation would be "the crucial work in physically explaining the existence of an explanatory gap". The Map's concept page agrees (`concepts/phenomenal-concepts-strategy` L79: "'our epistemic situation'—the explanandum the dilemma turns on"). **Fix**: "too weak to bridge the explanatory gap" → "too weak to explain the explanatory gap" (net 0).
2. **Seth's claim had lost its hedge (dropped qualifier).** The page said "Anil Seth (2026) ties consciousness to biological life". The essay says "life (probably) matters" and "properties of life are necessary, though not necessarily sufficient, for consciousness". It adds "I don't have a knock-down argument for this position, nor do I think any such argument yet exists". **Fix**: "ties consciousness to biological life" → "judges life probably necessary for consciousness" (net +1).

### Medium Issues Found (4 fixed, 1 left to its owning task)

1. **Porębski and Figura given the Map's vocabulary.** The page said they argue AI "lacks the biological structures qualia require". Their full text (Nature HSSC HTML) has 0 hits for "qualia". The abstract says "mathematical algorithms implemented on graphics cards cannot become conscious because they lack a complex biological substrate". The gloss descends from a fabricated "Quote" in the research note (see Remaining Items). **Fix**: → "lacks a complex biological substrate" (net −1).
2. **Conee read as the coiner of the acquaintance category.** "Earl Conee proposed it" could be read as Conee originating the category of knowledge by acquaintance. That category is Russell's: Pallagrosi's preprint cites "knowledge by acquaintance" (Russell, 1910). The SEP credits Conee (1994) with the *acquaintance hypothesis*, that is, with applying the category as a physicalist reply to Mary. **Fix**: "proposed" → "invoked" (net 0). "The Map contests that use" still reads correctly after the change.
3. **Tenet 5 was applied to one side only.** The Relation section said the tenet "bars dismissing the territories on the ground that an ontology without them is simpler". That binds only the critic, but `tenets.md` L145 says "This tenet binds the Map's use of parsimony, not only its critics'". **Fix**: "works defensively here. It bars dismissing the territories on the ground that an ontology without them is simpler" → "binds both sides here. It bars deciding for or against the territories because one ontology is simpler" (net −2). "gives no positive ground" is kept.
4. **"Gap recognition" credited a non-conscious system with understanding.** The page lists "understanding" as grounded meaning that may be consciousness-only (L71), yet said a model "can understand" what humans claim. This was a residue of the 09-24 unsupported-claims row on L96. **Fix**: "can understand" → "can register" (net 0).
5. **L39 and L125, "leaves bare phenomenality open"**: NOT touched. The open P3 task "Six pages say 'bare phenomenality' stays or remains open for systems they have just said lack coupling…" (todo.md, Status pending) names this page as a secondary file at those two lines. It hinges on a NEEDS-HUMAN reading of Tenet 3, so those sentences are left to it.

### Low Issues (fixed)
- Reference 6, Pallagrosi: the volume and pages now exist. Crossref gives *Erkenntnis* 91(8): 3783–3801, so they were added (+2).
- Reference 2, Porębski and Figura: article number 1647 and the DOI added, per Crossref (+2).
- "Both directions are informative." cut, since the next sentence says the same (−4).

### Citation Web-Verify Ledger (§2.4)

Crossref author fields were printed for every DOI-bearing entry. Each quotation is marked as [verified-raw] (a string grep-matched in a primary text fetched today), [abstract], [secondary] or [unverified].

| # | Cite | Crossref authors / source fetched | State | Quotations and claims |
|---|------|-----------------------------------|-------|----------------------|
| 1 | SEP "Qualia: The Knowledge Argument" | plato.stanford.edu live; Nida-Rümelin & O Conaill, rev. 2024-03-01 | real-correct (the entry lists no authors; left as is) | Carries the Conee, Dennett and Nemirow readings [verified-raw] |
| 2 | Porębski & Figura 2025 | Andrzej Porębski; Jakub Figura. HSSC 12, art. 1647, 10.1057/s41599-025-05868-8 | real-wrong-metadata (incomplete; art. no. and DOI added) | "complex biological substrate" [verified-raw]; "qualia" 0 hits; scope is today's and "foreseeable" algorithms, hedged "We believe" |
| 3 | McClelland 2025 | Tom McClelland. *Mind & Language* 41(4): 482–502 | real-correct | "the only justifiable stance is agnosticism" [abstract]; the page's "suggested" understates rather than overstates |
| 4 | Seth 2026 | NOEMA, datePublished 2026-01-14 | real-correct; body hedge restored | "life (probably) matters" and "knock-down argument" [verified-raw] |
| 5 | Barrett & Stout 2024 | Louise Barrett; Dietrich Stout. PTRSB 379(1911): 20230144 | real-correct | "the limitations of ungrounded symbol manipulation" 1 hit, "what kind of consciousness, if any, ungrounded LLMs might potentially instantiate" 1 hit [verified-raw, Europe PMC PMC11391292]. "floats the alternative reading" matches "an alternative view is that…". Mahowald = their ref. 103 (TiCS 28: 517–540) |
| 6 | Pallagrosi 2026 | Jacopo Pallagrosi. *Erkenntnis* 91(8): 3783–3801 | real-wrong-metadata (incomplete; vol./pp. added) | The three limbs and "abandon or revise" [verified-raw, PhilArchive preprint PALTAT-6 via Wayback 20260119]. Version of record not obtained (Springer challenge page) |
| 7 | Harnad 1990 | Stevan Harnad. Physica D 42(1–3): 335–346 | real-correct | Circularity ("grounded in anything but other meaningless symbols"), Chinese/Chinese dictionary, nonsymbolic sensory grounding [abstract, arXiv cs/9906002] |
| 8 | Jackson 2023 (*Mind Chat*) | podcast listing, released 2023-04-10 | real-correct | "addressed really seriously" was verified raw on 2026-11-10 (captions + Whisper) and NOT re-fetched today (no yt-dlp). The quoted span is within the verified sentence "It's got to be addressed really seriously if you're a physicalist" |
| 9 | Harnad 2007 | Stevan Harnad. Scholarpedia 2(7): 2373 | real-correct | "Grounding is a functional matter; feeling is a felt matter." 1 hit [verified-raw]. The 11-18 fix holds |
| 10 | Conee 1994 | Earl Conee. AJP 72(2): 136–150 | real-correct (metadata) | Full text closed (OpenAlex closed; PhilPapers behind Cloudflare). Stance [secondary, SEP raw]: the acquaintance hypothesis as a physicalist reply; "Mary can know all about Q … before release" |
| 11 | Jackson 1982 | Frank Jackson. PQ 32(127), first page 127 | real-correct | — |
| 12 | Lewis 1988 | Cambridge repository reprint (1999 *Papers* pp. 262–90) | real-correct | "abilities to remember, imagine, and recognize" [verified-raw]. Nemirow is co-named through Lewis's own quotation of him ("some modes of understanding consist, not in the grasping of facts, but in the acquisition of abilities"), so no separate entry was added. "her new abilities explain the seeming" fits Lewis's diagnosis that "we confuse knowledge in the sense of knowing-how with knowledge in the sense of knowing-that" |
| 13 | Loar 1997 | SEP bibliography (11-18) | real-correct (metadata) | Paraphrase standard [unverified at primary] |
| 14 | Dennett 1991 | archive.org (lending-only: 401 / "Item not available") | real-correct (metadata) | No quotation on the page. Paraphrase matches the SEP: "what Dennett calls 'the blue banana trick': when shown a blue banana she would know that it has the wrong color" [secondary]. Book UNOBTAINED |
| 15 | Chalmers 2007 | David J. Chalmers. pp. 167–194 | real-correct; body paraphrase CORRECTED | "master argument" [verified-raw, consc.net pceg.pdf §3]; dilemma horns as quoted above |

- **Result-direction leg**: Barrett & Stout is open on LLM consciousness, as the page says. Porębski & Figura deny AI consciousness, as the page says. McClelland is agnostic. No inverted direction found.
- **Cited-author-stance leg**: Barrett & Stout's abstract "questions mind–body dualism", and the page cites them only for openness. Conee, Jackson (now), Lewis, Loar and Dennett are each named as physicalist or as resisting the argument. Porębski, Figura and Seth are marked "biological-naturalist arguments the Map reports rather than endorses". Pallagrosi's trilemma is followed by "The Map judges…", so the verdict is marked as the Map's. Chalmers is used for his dilemma, and the type-B reply is recorded.
- **Orphans, keyed on (surname, year), both directions**: every reference is cited in the body. Body names without an entry: Nemirow, carried by Lewis 1988 (above), and Mahowald, relayed through Barrett & Stout. The 11-18 step decided the same, and that decision stands.
- **Superlative sweep**: 0 candidates.
- **11-18 fixes re-checked**: a41af6f7 (the referential-grounding clause) holds. cdd61774 holds: the Harnad 2007 quotation is verbatim, Seth is 2026, Pallagrosi is in *Erkenntnis*, McClelland is in *Mind & Language*. 3ad3852d holds: "most promising" has 0 hits, and the unattributed "Critics reply…" makes no claim about Chalmers.

### Tenet readings checked
- Tenet 4: "Born-rule", "Born rule" and "cross-branch" have 0 hits. The page does not invoke Tenet 4.
- Tenet 5: now symmetric (Medium 3).
- Tenet 3: L105 "suggest, without showing" matches the `tenets.md` Rationale. L117 and L153 call the territories a constitutive claim that does not support Tenet 3. Epiphenomenalism is not conceded, and "exclusion" and "closure" have 0 hits.

### Counterarguments Considered
- **Eliminative materialist** (Harnad's grounding/feeling split): fixed 09-24; Harnad's sentence verified raw today.
- **Physicalist** (illusionism): the 11-17 paragraph stands.
- **Quantum skeptic**: L157 now says "not engaged". Resolved.
- **MWI defender** (indexical content): bedrock. The page leans on no Tenet 4 premise.
- **Empiricist**: the persistence argument is already graded "weak evidence" (L103). The binding item is still a "may"; it now links [binding-problem](/concepts/binding-problem/).
- **Buddhist** (mine-ness can drop away): "me-ness" now links [mine-ness](/concepts/mine-ness/), whose description notes that mine-ness is "separable in pathology", at zero word cost.

### Reasoning-mode classification (editor-internal)
- Lewis: Mode One (embedding in conditionals; the felt-novelty puzzle is relocated, not dissolved).
- Loar/PCS: Mixed. Chalmers's dilemma (Mode Two), then the type-B reply recorded, then the boundary declared (Mode Three).
- Dennett: Mode One (prediction versus acquaintance).
- Functionalism: Mode Three.
- Illusionism: Mode Two (the mechanism debt), then Mode Three.
- Biological naturalists: reported, not endorsed. The substrate premise is marked as one dualism does not supply.
- No label leakage.

## Optimistic Analysis Summary

### Strengths Preserved
- The 09-24 to 11-18 calibration work: conditional AI scoping, the derivative-talk reply on qualia-talk, the illusionism paragraph, and the type-B reply recorded beside Chalmers.
- The four-way "Mapping From Outside" taxonomy.
- Every quotation on the page is now accurate at source.
- The honest concession in "The knowledge argument assumes its conclusion".

### Enhancements Made
- Two zero-cost cross-links: [mine-ness](/concepts/mine-ness/) and [binding-problem](/concepts/binding-problem/). The Hardline Empiricist persona's praise for restraint is now earned by the symmetric Tenet 5 sentence as well.

### Cross-links Added
- [mine-ness](/concepts/mine-ness/)
- [binding-problem](/concepts/binding-problem/)

## Remaining Items

- **Open P3 task** (bare phenomenality on six pages) owns L39 and L125 here. The driver brief's "no open todo task" missed it, because the page is named only as a secondary file.
- **Research note** `research/voids-consciousness-only-territories-2026-01-26` (report only, not edited):
  - L56 and L58 attribute "AI may be impossible to make conscious because machines cannot have emotions and qualia." to Porębski & Figura as a **Quote**. The full text has 0 hits for "qualia", "impossible to make conscious" and "emotions" (one "emotional", unrelated). The quote is fabricated.
  - L48: the **Quote** "To know what it is like to experience a phenomenal property is just to be consciously acquainted with it, to experience it. Knowledge of what it is like is not knowledge that." is filed under the SEP entry, but the SEP has 0 hits for "consciously acquainted" and 0 for "not knowledge that". It is mis-sourced at least (possibly Conee 1994, which is closed access).
  - L70 and L216: Seth is dated "2025"; the essay is 2026-01-14.
  - Verified in the note: the Seth quote at L79, McClelland at L68 (Cambridge news item), Yampolskiy at L111, and Pallagrosi at L101 (the source has a lowercase "if").
- The SEP reference (1) lists no authors (Nida-Rümelin & O Conaill). Left for length.

## Stability Notes

- This is the seventh deep review. The two critical findings are source-fidelity paraphrase defects (a misstated dilemma horn and a dropped hedge), not framework disagreements. Both were invisible to the earlier metadata-only ledgers.
- Bedrock, do not re-flag: the MWI indexical critique; eliminativist and functionalist rejection of phenomenal territory; illusionism beyond its mechanism debt.
- Length: 2,978 of 3,000 (voids hard, gate `>=`). Future passes must be length-neutral. The same "genuine residue / conceptual confusion" point appears three times (L103, L147, L155). It is the obvious trim if headroom is needed. It was not cut here because L147 is an objection-answer installed 11-17.

## Word Count

- Before: 2,980 (analyze_length; voids soft 2,000, hard 3,000)
- After: 2,978
- Change: −2