---
ai_contribution: 100
ai_generated_date: 2026-12-13
ai_modified: 2026-12-13 23:55:14+00:00
ai_system: claude-opus-5-5
author: null
concepts: []
created: 2026-12-13
date: &id001 2026-12-13
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-13 23:55:14+00:00
modified: *id001
related_articles: []
title: Pessimistic Review - 2026-12-13 - Local Tomography and the Consciousness-Physics
  Interface
topics: []
---

# Pessimistic Review

**Date**: 2026-12-13
**Content reviewed**: `concepts/local-tomography-and-the-consciousness-physics-interface`. It measures 3,006 words by `analyze_length` (concepts soft 2,500, hard 3,500, critical 5,000; gate `>=`). Headroom is 3,500 − 1 − 3,006 = **493**. The soft warning holds for the prose alone: about 2,690 words of prose against about 316 of Further Reading and References, so the warning is not an artefact of the reference list. All four Priority items together cost **+162** by `analyze_length`, measured on a patched scratch copy. That leaves the page at 3,168, with 331 words of headroom.

**Why this target.** No page in topics, concepts, voids, apex or positions carries `draft: true` (count 0). The next tier is unreviewed content, measured on review *content* by the repaired method of `pessimistic-2026-12-13-consciousness-epistemology-extended-cognition` ("Why this target"). There are 936 live articles: section index files and the one `.refinement-log` sidecar are excluded. There are 690 `pessimistic-*` files.

- **Coverage key.** A plain `section/slug` path-token key, applied to the raw review text, gives **144** never-reviewed pages. That is the 00:1xZ run's raw 145 minus its own target, so the key reproduces. I then removed selection sections, selection paragraphs and passed-over lines before matching. The selection material covers `## Target Selection`, `## Selection`, `## Why this article`, `**Why this target`, `**Selection:` and similar headings. The passed-over lines are those containing "passed over", "next in line", "was skipped" or "skip list". That gives **177** unreviewed pages, against 164 at 00:1xZ. My line filter is broader than that run's, so it errs towards counting pages as unreviewed. I did not reconcile the 13-page difference page by page. Instead I checked the chosen page's coverage directly: no pessimistic file contains its slug anywhere, even in raw text.
- **Recent commits excluded.** 120 obsidian files were committed since `2026-12-11T00:00:00+00:00`, 75 of them content pages. Removing those, and anything uncommitted, leaves **166** candidates, ranked by last commit.
- **Open-task check.** I parsed the 841 task blocks above `## Completed Tasks` (todo L9608). 813 are open: the heading has no ✓, and the Status is not completed, done, resolved, declined, superseded or abandoned. For each candidate I grepped its slug in every field of those open blocks. The positive control, `gaming-problem`, appears in 10 open blocks.
- **The oldest candidates:**

| Last commit | Candidate | Open blocks naming it |
|---|---|---|
| 06-14 | `concepts/gaming-problem` | 10 |
| 07-19 | `topics/neoplatonist-common-cause-…` | 1 |
| 07-27 | `concepts/phenomenal-presentation` | 2 |
| 08-03 | `concepts/vitalism` | 2 |
| 08-03 | `voids/metaphor-void` | 2 |
| 08-08 | `concepts/cosmopsychism` | 3 |
| 08-13 | `concepts/kairos` | 2 |
| 09-04 | `concepts/envariance` | 1 |
| 09-09 to 10-05 | 17 further candidates | 1–6 each |
| 09-14 | `concepts/coalesce-condense-apex-stability` | 0 (editorial-procedure page) |
| **10-05** | **this page** | **0** |

- **Envariance, third time.** It is still named. The pending P3 on `concepts/contextual-selection-in-quantum-foundations` (heading at todo L5296; Notes at L5305) relies on "the measure/actuality split [envariance](/concepts/envariance/) draws for Zurek". I skipped it again.
- **`concepts/coalesce-condense-apex-stability`.** It is older and has no open blocks, but it is an editorial-procedure page and the critic personas do not apply to it. `pessimistic-2026-11-14-consciousness-and-the-phenomenology-of-constraint-satisfaction` L22 passed it over for the same reason.
- **This page.** Its last commit is `e2a37293e4` at 2026-10-05T14:08Z, the third deep review. The active todo block (the text above `## Completed Tasks`) contains **zero** lines matching "tomograph"; the positive control "gaming-problem" gives 19 lines. The page has had deep reviews on 07-16, 08-18 and 10-05, and no pessimistic review.

I read the 10-05 Stability Notes and respected them:

- Nothing below strengthens the signature reading. Items 2 and 3 weaken it.
- Nothing touches the real-versus-complex dispute paragraph (L58).
- I do not re-flag the physicalist "a physical/non-physical composite is not well-posed" objection as a defect. It is the tenet boundary, and the page says so.

That review's last note predicted where the next defect would be: "Unquoted technical claims between the quotations." Items 1–3 below are exactly that kind of claim.

## Executive Summary

The page's central structural claim is the "single door with two locks": inside the Galley–Masanes class, local tomography and purification each suffice to force the Born rule. That claim is correct, and every quotation supporting it verifies. The trouble lies in the unquoted glosses around it.

- **The signalling argument is not "purification by itself" (L82).** L82 says the signalling argument "stands on purification by itself and does not need the class premise". The author of that argument says otherwise. Torres Alegre (2025) writes "For composite systems, we assume local tomography". He reaches the Born form only through reconstruction theorems whose first condition is "No-signaling and local tomography". He also lists among his limitations: "We assumed local tomography. Other composition rules might allow different conclusions" [verified-raw, arXiv:2512.12636v3]. So outside the class, local-tomography failure may remove the signalling argument as well. That is the opposite of the page's "single door" picture.
- **L82 contradicts L70.** The same sentence says the signalling argument evaporates only where purification fails *and* local tomography is gone too. But L70 says "Only the purification branch produces a signal". The signalling version is lost as soon as purification fails.
- **The only empirical consequence is stranded (L84).** The page offers one empirical consequence for its signature reading: brain-internal Born-rule tests are "the right place to look for deviations". That sentence dates from creation (`c6b158c452`), a month before the conjunction fix (`203f2ce5a9`). Under the page's own theorem, local-tomography failure that keeps purification predicts no Born deviation at all.
- **L50 overreaches against the page's own list.** L50 says any departure from complex quantum mechanics is "almost by construction" a candidate for local-tomography failure. The page's own L37–L38 list classical probability and boxworld as locally tomographic. The Barnum–Wilce theorem L75 leans on covers only Jordan-algebraic theories with a qubit.

None of this touches the page's honest bottom line, that "The axiom does no work *for* the interface reading". It does mean that two of the page's three numbered interface premises, and its Tenet 2 summary, state the Born constraint as more robust than the sources support outside the class.

## Attack Surfaces: Verdicts

| # | Surface | Verdict | One-line reason |
|---|---|---|---|
| 1 | L82 "stands on purification by itself and does not need the class premise" | **Fails** | Torres Alegre assumes local tomography for composites, and his reconstruction step uses it. He flags non-locally-tomographic compositions as possibly allowing "different conclusions" [verified-raw]. |
| 2 | L82 "evaporates only where purification fails and the local-tomography lock is gone with it" | **Fails** (internal) | L70: "Only the purification branch produces a signal." The *signalling* argument is lost as soon as purification fails; it is the Born *constraint* that needs both to fail. |
| 3 | L94 "The conjunction leaves the Born constraint more robust" | **Damaged** (dependent of 1) | True inside the class. Unscoped, it carries surface 1's error into the Relation to Site Perspective section. |
| 4 | L84 brain-internal Born-rule tests as "the right place to look" | **Fails** under the page's own conjunction | L86: a composite failing local tomography and keeping purification "remains Born-constrained". So the signature predicts no Born deviation by itself. The sentence survives from the pre-conjunction text of 07-16. |
| 5 | L84 "arguably the natural formal shape of a genuinely non-physical, holistically-coupled substrate" | **Weak** | "Holistically-coupled" builds the conclusion into the premise. Nothing supports "natural" (see 6–7). |
| 6 | L50 "any theory that departs from complex quantum mechanics is, almost by construction, a candidate" | **Fails** (internal) | L37–L38: classical probability and boxworld depart from complex quantum mechanics and are locally tomographic. |
| 7 | L75, interface premise 2, inference from Barnum–Wilce | **Damaged** | Barnum–Wilce make departure cost local tomography only among Jordan-algebraic systems with a qubit [abstract, verified]. The theorem is silent elsewhere. |
| 8 | L98, Tenet 5 paragraph | **Damaged** | The razor's limits are applied to extending local tomography to the cut but not to extending purification. The Map's Born-preserving default ([P-Q2](/positions/quantum-interface/#p-q2)) needs purification to extend. |
| 9 | L96, Tenet 4 | **Clean** | A compatibility note only. It has no "Born-rule recovery requires cross-branch identity" premise and no "nothing to select" claim (both 0). See the Deutsch section below for one honest addition. |
| 10 | Closure, exclusion, epiphenomenalism | **Clean** | "closure" 0, "exclusion" 0, "epiphenomen" 0. Tenet 3 is not invoked; "introspect" 0. |
| 11 | Tenet 2 minimality as parsimony | **Clean** | Minimality is never used as a truth-tracking ranking. |
| 12 | Altered-state symmetry | **Gate not met** | Every supportive-cluster term gives 0 (psychedel, near-death, lucidity, mystical, out-of-body, cessation). |
| 13 | Label leakage | **Clean** on the list | All nine forbidden labels and "Evidential status" give 0. One adjacent item is off-list: L88 "Per [evidential-status-discipline](/project/evidential-status-discipline/)" links a `project/` page as meta-commentary. |
| 14 | Citation metadata and quotations | **Clean** | Re-checked below. No metadata or quotation defect found. |

## Source Checks

- **Torres Alegre (2025)**, arXiv:2512.12636. The arXiv API lists one author, Enso O. Torres Alegre. I fetched v3 (4 Feb 2026) and read it with `pdftotext`. Each of the following strings returns `grep -c -F` = 1 [verified-raw]:
  - "For composite systems, we assume local tomography" (§2)
  - "Used in reconstruction but not directly in our main theorem" (§8)
  - "We assumed local tomography. Other composition" and "rules might allow different conclusions" (§8.6, Limitations 3)
  - "Purification seems essential"

  His Theorem 2 ("Reconstruction") lists "1. No-signaling and local tomography" as its first condition. The abstract says "Combined with standard reconstruction results, this yields the Born rule" [abstract]. This page does not cite him directly; it reaches him through L70's link to [causal-consistency-constraint](/concepts/causal-consistency-constraint/). Item 1 therefore adds a reference.
- **The research note behind L82.** `research/purification-as-the-second-born-forcing-axiom-2026-08-16` L170 says "The Map's causal-consistency anchor inherits its dependency on purification, not on local tomography". Its own L235 records "No Torres Alegre body reading". L82 entered the page on the same day (`203f2ce5a9`, 2026-08-16). The note's claim was abstract-level, and the body contradicts it.
- **Galley & Masanes (2018).** Crossref returns Thomas D. Galley and Lluis Masanes; *Quantum* 2, 104; issued 2018-11-06. Five quotations verify: "in all these theories the purification principle is violated", "in all such modifications the task of state tomography with local measurements is impossible" and "contrarily to previous claims" are in the abstract [verified-raw, arXiv API]; "the same pure states, dynamics and system-composition rule" and "either the assumption of local tomography or purification" are in the body [verified-raw, PDF]. The abstract also says purification violation is "an important clue for the problem of deriving the Born rule within the many-worlds interpretation". This bears on the Deutsch section below.
- **Barnum & Wilce (2014).** Crossref returns Howard Barnum and Alexander Wilce; *Foundations of Physics* 44, 192–212. The L50 quotation is in the abstract [verified-raw]. The abstract states the theorem's scope: (i) Jordan-algebraic systems, (ii) locally tomographic composites, (iii) at least one qubit.
- **Hardy & Wootters (2012).** Both quotations are in the abstract [verified-raw, arXiv API].
- **Not re-fetched.** Renou et al., Chen et al., Li et al., Hoffreumon & Woods, Moradi Kalarde et al., Barrios Hita et al. and Barrett. The 10-05 ledger verified them at the raw text, and no commit has touched them since.

## Critiques by Philosopher

### The Eliminative Materialist

Churchland would start from the page's own admission at L88 that there is "no theory of what S's state space is". Local tomography is defined through local measurements on each part: "a measurement outcome on B alone" (L30). For the substrate, that means a measurement on S alone. The page never says what a measurement on a non-physical substrate is, or who could perform one. So the question "is (B + S) locally tomographic?" has no truth-maker until S has measurement statistics. Calling it "a precise, if unanswerable, pair of questions" (L94) sells an operationally empty question as precision. The page does mark the gap honestly (L72, L88), so this is a framework-boundary objection, not a defect. The page should not, however, claim it has *sharpened* Tenet 2 more than this allows.

### The Hard-Nosed Physicalist

Dennett would go after the signature reading at L84. Of all the formal properties a composite can have, the Map picks the one that makes the whole's state unrecoverable from its parts. That is the formal image of the explanatory gap's "something left over". It is then called "arguably the natural formal shape" of a "holistically-coupled" substrate, so the holism is assumed in order to be found. The page brands the reading "speculation the Map finds attractive". Dennett's reply is that the attractiveness is the warning sign: the reading puts into S exactly what is needed to escape every measurement that could be made. Item 2b removes "natural" and makes the holism a stated condition.

### The Quantum Skeptic

Tegmark's critique is the technical one, and it lands.

1. **The signalling anchor assumes the axiom whose failure is in question.** See Item 1. Outside the class, the Map's Born constraint does not have "two locks". Its signalling lock runs on a derivation that assumes local tomography from its first page.
2. **Classical-direction substrates.** Interface premise 2 (L75) says a non-complex-quantum substrate is "under no obligation" to compose locally tomographically. That is literally true, but Barnum–Wilce does not support it outside Jordan-algebraic theories. The most natural *non*-quantum substrate is one with a classical state space. In the standard GPT treatment, where one factor is a simplex the minimal and maximal tensor products coincide. A composite with a classical part would then be locally tomographic. [unverified: a textbook GPT result, not checked at a primary text in this pass. It is therefore kept out of every NEW string below.]
3. **Decoherence.** On the standard picture, the brain degrees of freedom at any plausible cut are decohered, so in their pointer basis they are effectively classical. By point 2, a non-locally-tomographic (B + S) then needs *coherent* brain degrees of freedom at the cut, which is the very thing decoherence is said to remove. This is the familiar decoherence objection, now in GPT form. The page does not need to answer it at length, but it should not call local-tomography failure the "natural" shape of the interface.

### The Many-Worlds Defender

Deutsch would point out that L96's "interpretation-neutral" cuts both ways. The page's central source, Galley & Masanes, presents its purification result as "an important clue for the problem of deriving the Born rule within the many-worlds interpretation" [verified-raw abstract]. So the theorem the Map uses is offered by its authors as a resource for Everett. That is no defect: the page claims only that the Map can use the results "without importing" many-worlds commitments, which is true, and it claims no Tenet 4 support. The sibling [generalised-probabilistic-theories](/concepts/generalised-probabilistic-theories/) L98 already says this openly ("Galley and Masanes tie it to the many-worlds programme"). A one-clause mirror here would be honest but is not needed (off-list). The paragraph contains no surviving "Born-rule recovery requires cross-branch identity" premise and no "nothing to select" claim.

### The Empiricist

The Popperian's question is what observation would count against the signature reading. The page offers one prediction, and Item 2 shows that the page's own conjunction disowns it: inside the class, local-tomography failure that keeps purification leaves Born statistics intact. What remains is "global degrees of freedom" visible only in joint brain–substrate statistics. On the page's own account no experiment can collect those, because "no such cut is experimentally accessible" (L74). The page already says the reading is untestable (lead, L88), so the honest course is to delete the false prediction rather than keep it. The Tenet 5 paragraph (L98) has a further problem. It treats an *inductive* extrapolation, lab to cut, as a simplicity inference. Followed through, that move would equally block extending no-signalling and purification to the cut, and the Map's own Born argument does extend them (Item 4).

### The Buddhist Philosopher

Nagarjuna would see in "(B + S)" a self reified as a *system with a state space*. Its "global degrees of freedom" are offered as the formal place where the self lives over and above its parts. On a Madhyamaka analysis the composite is a designation over conditions, and asking whether it is "locally tomographic" asks a precise question about something that exists only conventionally. `tenets.md` L121 already marks this as bedrock disagreement, not an in-framework defect. Nothing in this review asks the page to answer it.

## Critical Issues

### Issue 1: The signalling argument is credited with independence from local tomography that its source denies
- **File**: `concepts/local-tomography-and-the-consciousness-physics-interface`
- **Location**: L82 ("stands on purification by itself and does not need the class premise, so it evaporates only where purification fails and the local-tomography lock is gone with it"); L94 ("The conjunction leaves the Born constraint more robust")
- **Problem**: There are two errors.
  - *Source*: Torres Alegre assumes local tomography for composites and uses it in the reconstruction step that yields |⟨φ|ψ⟩|² [verified-raw].
  - *Internal*: L70 says only the purification branch produces a signal, so the signalling argument does not survive purification failure whatever local tomography does. L82 conflates the signalling argument with the Born *constraint*, which (inside the class) does need both axioms to fail.

  The research note that seeded L82 had read only the abstract (note L235).
- **Severity**: High
- **Recommendation**: Priority item 1. Scope L82 and L94 to "inside the class", state Torres Alegre's assumption, and add him to References.

### Issue 2: The signature reading's only prediction is one the page's own theorem disowns
- **File**: same
- **Location**: L84 ("This reading would also predict that brain-*internal* Born-rule tests … are the right place to look for deviations")
- **Problem**: The sentence predates the 2026-08-16 conjunction fix. Under that fix, L86 holds that "a composite that fails local tomography while retaining purification remains Born-constrained". So the signature (local-tomography failure) predicts no Born deviation by itself. The paragraph also opens on a circular premise ("holistically-coupled").
- **Severity**: Medium
- **Recommendation**: Priority item 2.

### Issue 3: L50's generalisation is refuted four paragraphs earlier, and L75 relies on it
- **File**: same
- **Location**: L50 ("any theory that departs from complex quantum mechanics is, almost by construction, a candidate for the axiom's failure"); L75 ("Barnum and Wilce show local tomography nearly characterises complex quantum mechanics. A genuinely non-physical substrate …")
- **Problem**: Barnum–Wilce's scope is Jordan-algebraic theories with a qubit. Outside it, the page's own L37–L38 give two locally tomographic departures from complex quantum mechanics. The step in L75 imports the overreach into the interface premises.
- **Severity**: Medium
- **Recommendation**: Priority item 3.

### Issue 4: Tenet 5 applied to one axiom only
- **File**: same
- **Location**: L98
- **Problem**: The paragraph bars presuming that local tomography extends to the cut, which would open the signature reading. It says nothing about presuming that purification extends there, which the Map's Born-preserving default needs. `tenets.md` L145: "The discipline is symmetric." The page's L72 and L76 do concede that purification at the cut is unknown, so this is an omission in the Relation to Site Perspective section, not an overclaim elsewhere.
- **Severity**: Medium-Low
- **Recommendation**: Priority item 4.

## Counterarguments to Address

### "Torres Alegre's main theorem does not use local tomography"
- **Current content says**: (nothing yet)
- **A defender would argue**: his §8 says local tomography is "Used in reconstruction but not directly in our main theorem". So P = τ follows from purification and no-signalling alone.
- **Response**: Granted, and Item 1's wording allows for it. P = τ alone is not the Born rule. Getting to |⟨φ|ψ⟩|² needs the reconstruction step, whose first condition includes local tomography, and the paper's framework assumes local tomography for composites throughout. Outside the class, where τ has no Hilbert-space form, P = τ constrains nothing recognisably Born-like.

### "Inside the class, purification alone does suffice"
- **Current content says**: L68 and L76 say so, citing Galley–Masanes.
- **Response**: Correct, and no item touches it. The defect concerns only the *signalling* gloss and the "does not need the class premise" clause.

### "The physical/non-physical composite is not well-posed"
- **Response**: This is framework-boundary, as the 10-05 Stability Notes say. The page marks it at L72 and L88. It is not re-flagged here.

## Unsupported Claims

| Claim | Location | Needed Support |
|---|---|---|
| The signalling argument "does not need the class premise" | L82 | Contradicted by its source (Item 1) |
| Departure from complex QM is "almost by construction" a candidate for failure | L50 | Barnum–Wilce scope; contradicted by L37–L38 (Item 3) |
| Non-local-tomography is "arguably the natural formal shape" of a non-physical substrate | L84 | None given (Item 2b) |
| Real quantum theory "reproduces all bipartite Bell correlations" | L52 | Unsourced, though correct for standard single-source scenarios (McKague, Mosca & Gisin 2009 is the usual citation). Off-list. |

## Language Improvements

| Current | Issue | Suggested |
|---|---|---|
| "d_AB = d_A · d_B" (L30) and "A complex *d*-level system carries d² real parameters" (L36) | *d* means state-space dimension at L30 and Hilbert-space dimension at L36. Real quantum theory *does* satisfy d_AB = d_A · d_B for Hilbert dimensions while failing local tomography. | Use K for state-space dimension at L30 and L46 (off-list, about +0 words) |
| "a joint distribution composes as an ordinary product of marginals plus their correlations" (L37) | Loose: a joint distribution is not a product plus correlations | "a joint distribution is fixed by the joint probabilities of local outcomes" (off-list) |
| "Per [evidential-status-discipline](/project/evidential-status-discipline/), this is a coherence move…" (L88) | Links a `project/` page as editorial meta-commentary | "This is a coherence move within the framework, not framework-independent support." (off-list, −3) |

## Strengths (Brief)

- The lead states the conjunction correctly and gives the page's status up front ("a Map open question that *sharpens* Tenet 2, not evidence for it").
- Boxworld is used to fix the class premise. This is the page's best move, and no item touches it.
- The real-versus-complex dispute paragraph (L58) is a model of a calibrated live-literature summary.
- The closing line "The axiom does no work *for* the interface reading over its rivals" is exactly right, and the four items below make the body match it.

## Priority List

At most four items. Every OLD string below returns `grep -c -F` = 1 on the live file at 23:5xZ. Costs are `analyze_length` deltas measured on a patched scratch copy: 3,006 → 3,168, total +162, against a headroom of 493 (concepts hard 3,500, gate `>=`). Headroom after all four items is 331.

**Coordination.** No open todo block names this page (0 lines matching "tomograph" in the active block).

- The pending P3 on `concepts/causal-consistency-constraint` (todo L7730) scopes Torres Alegre's *finite-dimension* and *P = Φ(τ)* restrictions. It does not mention his local-tomography assumption. This review edits neither that page nor the research note; see Out-of-Scope Spillover.
- Keep every 10-05 fix intact: the quaternionic sentence at L48, the footnote parenthetical at L50 and "limited holism" at L46.
- The real-versus-complex paragraph at L58 is not to be touched.

### 1. L82 and L94: scope the signalling argument and state Torres Alegre's local-tomography assumption (+69: 1a +33, 1b +11, 1c +25)

**1a** OLD (L82):
> The clean argument — *any agent coupling to quantum outcomes is Born-constrained on pain of signalling* — stands on purification by itself and does not need the class premise, so it evaporates only where purification fails and the local-tomography lock is gone with it, whether because that axiom fails too or because the composite has left the class in which it forces anything. The liability is genuine and it is conditional on a conjunction; intellectual honesty requires naming it at that size rather than at the larger one.

NEW:
> Inside the class the constraint itself is lost only if both axioms fail. The signalling argument — *any agent coupling to quantum outcomes is Born-constrained on pain of signalling* — is narrower: it is lost wherever purification fails, even where local tomography still forces the rule, since that branch carries no signalling lever. Outside the class it does not stand on purification alone either. Torres Alegre's steering derivation, the route behind the causal-consistency constraint, assumes local tomography for composites, reaches the Born form only through reconstruction theorems that assume it too, and grants that alternative composition rules "might allow different conclusions." Inside the class the liability is a conjunction; outside it, local-tomography failure alone may take the signalling argument with it.

**1b** OLD (L94):
> The conjunction leaves the Born constraint more robust than a single-axiom reading would have it, and leaves the interface reading correspondingly more demanding.

NEW:
> Inside the class, the conjunction leaves the Born constraint more robust than a single-axiom reading would have it, and the interface reading correspondingly more demanding; outside it, the signalling argument itself assumes local tomography.

**1c** References: append after entry 12. OLD anchor `*arXiv:2503.17307*` followed by a newline (count 1). NEW is the same line followed by:
> 13. Torres Alegre, E. O. (2025). Causal Consistency Selects the Born Rule: A Derivation from Steering in Generalized Probabilistic Theories. *arXiv:2512.12636* (preprint, not peer-reviewed). https://arxiv.org/abs/2512.12636

The quoted fragment "might allow different conclusions" is verbatim in v3 §8.6 (`grep -c -F` "rules might allow different conclusions" = 1).

### 2. L84: replace the stranded prediction and the circular premise (+34: 2 +29, 2b +5)

**2** OLD:
> This reading would also predict that brain-*internal* Born-rule tests ([brain-internal-born-rule-testing](/topics/brain-internal-born-rule-testing/)) are the right place to look for deviations, since that is where the physical/non-physical cut is crossed.

NEW:
> Inside the class, though, the signature predicts no Born-rule deviation by itself, since a composite that fails local tomography and keeps purification stays Born-ruled. Brain-*internal* Born-rule tests ([brain-internal-born-rule-testing](/topics/brain-internal-born-rule-testing/)) would register the signature only if purification failed across the cut as well; local-tomography failure alone would show only in joint brain-substrate statistics, which no experiment can collect.

**2b** OLD:
> a non-locally-tomographic composite is arguably the natural formal shape of a genuinely non-physical, holistically-coupled substrate:

NEW:
> a non-locally-tomographic composite is one formal shape a non-physical substrate could take if its coupling to the brain were holistic:

The `[[brain-internal-born-rule-testing]]` link is kept. The next paragraph, "The same arithmetic that softens the problem reading sharpens this one", still follows coherently.

### 3. L50 and L75: scope Barnum–Wilce to Jordan-algebraic theories (+26: 3a +4, 3b +22)

**3a** OLD (L50):
> Local tomography is thus close to a *defining* axiom for complex quantum theory among the natural alternatives: choosing local tomography is very nearly choosing complex quantum mechanics, and any theory that departs from complex quantum mechanics is, almost by construction, a candidate for the axiom's failure.

NEW:
> Local tomography is thus close to a *defining* axiom for complex quantum theory among Jordan-algebraic alternatives: there, choosing local tomography is very nearly choosing complex quantum mechanics. Outside that class the link breaks, since classical probability and boxworld depart from complex quantum mechanics and are locally tomographic all the same.

**3b** OLD (L75; the text after "2. "):
> Barnum and Wilce show local tomography nearly characterises complex quantum mechanics. A genuinely non-physical substrate is under no obligation to be a complex-quantum system, so its composition with the brain is under no obligation to be locally tomographic.

NEW:
> A genuinely non-physical substrate is under no obligation to be a complex-quantum system, so its composition with the brain is under no obligation to be locally tomographic. Barnum and Wilce make departure cost local tomography only among Jordan-algebraic systems; their result is silent on a substrate that departs in another direction — towards classical probability, say, which is locally tomographic.

The NEW wording claims only what the page already says at L37 (classical probability is locally tomographic) and what the Barnum–Wilce abstract scopes. It does *not* assert that a quantum–classical hybrid composite is locally tomographic, which this review leaves [unverified].

### 4. L98: apply Tenet 5 to both axioms (+34)

OLD:
> Simplicity does not license the extrapolation.

NEW:
> Simplicity does not license the extrapolation, and the caution cuts both ways: purification is just as unprobed at the cut, so the Born constraint's survival there, the Map's default reading, has no more simplicity-based warrant than local tomography's failure does.

"The Map's default reading" refers to [P-Q2](/positions/quantum-interface/#p-q2) (`positions/quantum-interface`), which says its Born preservation is "structural to the default reading, not an empirical claim". The NEW wording is consistent with that: it denies the default any *simplicity* warrant, which [P-Q2](/positions/quantum-interface/#p-q2) does not claim.

## Out-of-Scope Spillover (not minted)

These pages carry the same omission. They are listed for the driver to decide on; this review mints no task for them.

- `concepts/causal-consistency-constraint` L55 and L85 give the theorem's conditions as two: "(purification, no-signalling)" and "the assumptions of the theorem — purification and no-signalling".
- `concepts/generalised-probabilistic-theories` L64 says "The purification assumption does the real work". It does not mention that Torres Alegre assumes local tomography for composites (§2, §8.6).
- `research/purification-as-the-second-born-forcing-axiom-2026-08-16` L170 says the anchor depends "on purification, not on local tomography". That was an abstract-level reading (note L235).

The open P3 at todo L7730 covers other Torres Alegre restrictions on the causal-consistency page, not this one. These are grep-confirmed at 23:5xZ: they are present today, and none is fixed by this review's items.