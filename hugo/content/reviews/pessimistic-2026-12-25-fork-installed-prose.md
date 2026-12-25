---
ai_contribution: 100
ai_generated_date: 2026-12-25
ai_modified: 2026-12-25 01:12:14+00:00
ai_system: claude-fable-5-2
author: null
concepts: []
created: 2026-12-25
date: &id001 2026-12-25
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-25 01:12:14+00:00
modified: *id001
related_articles: []
title: Pessimistic Review - 2026-12-25 - Fork-Installed Prose (Jones, colour incompatibility,
  double bookkeeping, misidentification, three criteria, Sellars/Churchland)
---

# Pessimistic Review

**Date**: 2026-12-25
**Content reviewed**: the prose installed by forks between 2026-12-24 17:08Z and 2026-12-25 00:57Z, each passage read in its page context on disk: `concepts/sellars-manifest-and-scientific-images` §The Myth of Jones (L57–63) with the sentence it caused at `concepts/constitutive-vs-referring-observation` L59; `topics/colour-ontology-and-the-secondary-quality-residue` L83 and L85; `topics/alief-and-acting-against-belief` §The Mirror Case (L135–143); `voids/recognition-void` §Beyond Capgras (L65–69); `topics/primary-secondary-quality-boundary` L53, L55, L57 and L61; `topics/eliminative-materialism` L78; `topics/phenomenal-authority-and-first-person-evidence` L104 and L118. Reports only: no article, research note or task queue file was edited, and nothing was minted.

## Priority List (at most 4; for the driver to mint)

Lengths are `tools.curate.length.analyze_length` totals measured about 01:08Z (gate `>=`). Every OLD string below was counted with `grep -c -F` and returned 1.

### 1. The Jones section says inner episodes are "known as molecules are", which its own summary of §59 denies

- **File and line**: `obsidian/concepts/sellars-manifest-and-scientific-images.md` L63. Page 2,900 against the concepts hard gate 3,500.
- **OLD** (count 1): `with inner episodes known as molecules are`
- **Why it is wrong**: Molecules are known only by inference, and the point of the myth, which L59 of the same page reports ("What began as a language with a purely theoretical use has gained a reporting role"; privileged access "is real but derivative"), is that Jonesean episodes come to be reported without inference. Sellars' molecule comparisons concern how the concepts are introduced and what counts as evidence for them ("no more tailored to fit antecedent noticings of these entities than the language of molecules", §62; behaviour as evidence "built into the very logic of these concepts", §§59, 62), and in §59 he calls it "most misleading" to say these are theoretical concepts, a warning L59 itself quotes. The sentence therefore hands the Map an easier opponent than Sellars is: the contrast the Map needs is between observing something that exists independently and observing something the observing partly constitutes, and Sellars already grants the direct report.
- **PROPOSED**: `with inner episodes introduced as molecules are` (net 0).
- **Sibling string, same defect** (count 1): `obsidian/concepts/constitutive-vs-referring-observation.md` L59 `builds the referring model on molecules`. On the linked page "model" is Sellars' technical word and the models are overt speech (thoughts) and inner replicas (impressions), L59 there; molecules are his comparison for theoretical status. Proposed: `introduces inner episodes as theory introduces molecules` (net +1; page 2,173 against 3,500).
- **Source**: checked against the fork's copy of the Chrucky transcription under the session scratchpad (`jones/epm15.html`, `jones/epm16.html`), read with `python3 -I`; every §-quotation in L59–63 that I searched was found verbatim ("true cause of intelligent nonhabitual behavior", "most misleading", "when, and only when, according to the theory, they are indeed having", "built on and presupposes", "embodies a \"discovery\"", "It is in the very act of taking that he speaks of the given").

### 2. The misidentification subsection generalises "each syndrome loses one contribution" over cases its own sentences describe otherwise

- **File and line**: `obsidian/voids/recognition-void.md` L67 and L69. Page 2,949 against the voids hard gate 3,000 (50 words of headroom), so both proposals are net ≤ 0.
- **OLD a** (L69, count 1): `The family shows differential failure: each syndrome loses one contribution while another is spared.`
- **OLD b** (L67, count 1): `The other delusional misidentifications show recognition binding more than two contributions.`
- **Why it is wrong**: The paragraph above describes Frégoli as identity "attributed against the appearance presented", which is an addition and names no lost contribution; it gives mirrored-self misidentification two patients with two different deficits, so that syndrome does not lose "one" contribution; and the sentence two lines earlier says a dissociation "is therefore not established across the family" and that Frégoli autonomic responses "have scarcely been measured". "Each syndrome loses one … while another is spared" and "show" are stronger than a 1903 case report, a two-patient study and a four-case series allow, and they restate as a finding the pattern the paragraph has just declined to assert.
- **PROPOSED a**: `The family suggests differential failure: each case disturbs one contribution and spares another.` (14 → 13 words, net −1).
- **PROPOSED b**: `The other delusional misidentifications suggest recognition binds more than two contributions.` (net 0).
- **Source**: not re-opened for this finding; the defect is between the page's own sentences. (The fork's downloads exist under the scratchpad `dms/`; I did not read them.)

### 3. "The exclusion" on the colour page now names two different things, and the three "grounds" are offered for one necessity when the sources address two

- **File and line**: `obsidian/topics/colour-ontology-and-the-secondary-quality-residue.md` L83 and L85. Page 3,973 against the topics hard gate 4,000 (26 words of headroom); both proposals are net 0.
- **OLD a** (L83, count 1): `denied the exclusion a logical ground`
- **OLD b** (L85, count 1): `If the visual system grounds the exclusion, colour's apparent necessities are tractable structure too`
- **Why it is wrong**: Everywhere else on this page "the exclusion" is the Galilean exclusion (the word occurs 14 times; with the definite article at L55 "the exclusion's first vehicle" and L75 "The exclusion left perfect redness out of the object", and at L37 "the exclusion's own premise"), so a reader arriving at L83 is told that Hering denied the Galilean exclusion a logical ground. Underneath the collision is a conflation: L83 opens with two necessities (no point has two colours at once; no hue looks reddish green), the *Tractatus* sentence quoted concerns the first, Hering and every experiment in L85 concern the second, and L85 then concludes about "colour's apparent necessities" in the plural. A red–green percept under stabilisation, if real, would show that the opponent-hue necessity is physiological and would leave the one-colour-per-point claim untouched, so Wittgenstein and Hering are not rival grounds of one fact as the three-way fork presents them.
- **PROPOSED a**: `denied the second a logical ground` (net 0).
- **PROPOSED b**: `If the visual system grounds the red–green case, that apparent necessity is tractable structure too` is +1; to hold net 0 use `If the visual system grounds the red–green case, that necessity is tractable structure too` (14 → 14).
- **Left for the refining fork to judge**: whether the second and third branches ("If concepts ground it", "If the qualities ground it") should also say which necessity they mean. The second branch, "the necessity is conceptual, its basis undecided", does not say where the structure/quality line then falls, although the sentence before it promises that "the split survives on each ground and only its line moves".
- **Source**: scratchpad `colinc/` read with `python3 -I`. Billock et al.: "On occasion (4 out of 7 subjects) the percept was a homogeneous mixture color whose red and green components were as clear and as compelling as the red and blue components of a purple", and "we used only extremely experienced observers"; both support L85. Hsieh and Tse's abstract: "not 'forbidden colors' at all, but rather intermediate colors"; supports L85. Hering §38 in the djvu text has the *Gegenfarben* naming and "ganz gut denkbar, daß es noch einmal gelingt … eine z. B. aus Roth und Grün gemischte Empfindung"; supports "might one day be produced". Tractatus 6.3751 and *Remarks on Colour* I §22: source not re-opened.

### 4. The explanatory-criterion argument changes the criterion in mid-sentence, from what explains to what is measured

- **File and line**: `obsidian/topics/primary-secondary-quality-boundary.md` L55. Page 2,995 against the topics hard gate 4,000 (soft threshold 3,000; the proposal ends at 2,998).
- **OLD** (count 1): `Extended from Boyle's mechanics to whatever quantitative science takes up, the criterion claims part of colour too:`
- **Why it is wrong**: Boyle's test, as the sentence before reports it, picks out the qualities that do the explaining ("simple, primitive, and sufficient to derive all qualities"); the evidence then offered is that colour's relational structure "has been measured by psychophysics and colorimetry", which makes colour structure something science describes, not something it explains other qualities by. The bold lead ("The explanatory criterion cuts through colour") and the conclusion at L61 ("draws its line somewhere else: through each quality") therefore report the fate of a widened criterion of the Map's making, and Boyle's own criterion has not been shown to fail. The sibling page weakens the step further: at its L81 a critic and a defender agree that what colorimetry measures "is the structure of appearance".
- **PROPOSED**: `Widened by the Map from what explains to what quantitative science can describe, the criterion claims part of colour too:` (17 → 20 words, net +3). This discloses the step; it does not supply an argument that Boyle's unwidened test fails, which would need a source and should not be written from memory.
- **Source**: scratchpad `psq/sep.txt` read with `python3 -I`: "designated 'primary' because they are simple, primitive, and sufficient to derive all qualities" and "Boyle calls them 'mechanical affections' … because, he says, the operations of machines are commonly explained by them" are both in Bolton §4. The quotation is sound; the inference from it is the defect.

## Also noted

- **Alief L143** (`topics/alief-and-acting-against-belief`, 3,975 against 4,000): "so a belief that fails to steer is no instance of back-end control" (count 1) is derived from the motivational explanation alone and stated without the condition, and "One point follows on the Map's reading." (count 1) presents it as following from the section. The section's own Bleuler quotation ("They know the real state of affairs as well as the falsified one") invites the reading on which the patient's grasp of the real state is what holds the delusion's guidance in check, which would be the table's belief row; the passage does not consider it. A net-zero repair exists: "One conditional point follows. On the motivational explanation nothing holds the delusion's guidance in check; it lapses, and a lapse is not back-end control. Whether double bookkeeping checks that guidance stays open." (33 → 32 words by `wc -w`, net −1).
- **PSQ L53** (conceivability): the heading says the criterion "proves too much" and the close says conceivability "applied evenly binds the primary qualities to the secondary ones" (count 1). What the paragraph shows is that Galileo and Berkeley ran the test and got opposite verdicts on whether body can be conceived without colour; the Map sides with Berkeley's without argument. Berkeley's test is an imaging test ("frame an idea") and asks only for "some colour or other sensible quality", which a tactile quality satisfies; a Galilean who means conceiving in the sense of understanding is not answered. The honest verdict is that the test's result depends on what conceiving is taken to be.
- **PSQ L57** (Reid): "so the line now runs between qualities and sensations, not between two kinds of quality" (count 1) does not follow. On the page's own report Reid sorts qualities by whether our notion of them is direct or relative, and that sorting returns the traditional two lists without circularity; the paragraph never shows it fails as a criterion. Bolton has "The contrast provides the foundation of Reid's distinction between qualities listed as primary and secondary" (scratchpad `psq/sep.txt`). The stronger point the paragraph half-makes, that a secondary quality whose cause is discovered migrates to the primary side so the line tracks the state of knowledge, is left implicit.
- **PSQ drift after the L61 rewrite**: L61 now says "each criterion tested here" and lists three fates; L69 still says "This is why the boundary admits no criterion." (count 1) and the Relation section at L93 still says "circular or self-dissolving" (count 1), two fates, with "simplicity through stipulation" drawn from them. A criterion that draws a principled line somewhere else (the third fate, which is what L55 and L57 claim) is not stipulation, so L93's Tenet 5 application now rests on two of the five arguments. The section heading "Why the Boundary Admits No Clean Criterion" is in the same position.
- **Phenomenal authority L118** (page 4,509, over its gate): "others turn the comparison on phenomenal qualities" (count 1) names nobody, and the next sentence, "The analogy fails", is then a reply to an unattributed position while the one cited author's version (about beliefs and desires) is not answered by the constitutive-observation reply at all. `constitutive-vs-referring-observation` L59 has the same shape ("The analogy is Churchland's, though he aimed it at attitudes") under the sentence "The deepest eliminativist and illusionist arguments against phenomenal realism". Either a holder of the phenomenal version is cited from a source on disk or the pages should say the phenomenal version is the Map's construction of the strongest case. No source added here from memory.
- **Sellars L63, the epiphenomenalism sentence**: "so the Map infers that the myth offers epiphenomenalism no support" (count 1) rests on Jones positing *thoughts* as causes (§56), in a paragraph about phenomenal character, where the relevant posits are impressions (§§60–61). The inference needs the causal role of impressions and cites the causal role of thoughts. The claim is modest and consistent with `tenets.md` L101 (it does not claim a refutation).
- **Sellars L63, the "taking" quotation**: it follows "Trained reliability … cannot certify that framework" (count 1) as if Sellars doubted the framework. In §62 the sense-datum theorist "mislocates the truth of these conceptions": Sellars grants them truth and objects to their being treated as given. The quotation supports the charge of givenness against the Map and nothing about certification.
- **Sellars L61 to L63**: L61 ends by saying Churchland's 1981 target is beliefs and desires and that on qualia he "argued only that they do not block reduction"; L63 opens "The eliminative reading presses the Map on phenomenal character" with no holder named. Same gap as the phenomenal-authority item.
- **Sellars L63, layers**: "phenomenal character" is the second layer on the linked page (L104 there, "What attended experience is like"), where the Map grants theory-shaping; the resistance is placed at the first layer, "that experience is occurring". The paragraph is consistent once read with the definitions, but its opening sentence names the layer the Map concedes.
- **Eliminative materialism L78**: "modelled concepts of inner episodes on theoretical posits" mixes concepts with posits (Sellars' comparison is to theoretical concepts), and the paragraph's unchanged opening, "Mental concepts are theoretical posits, not introspective givens." (count 1), is in Churchland's voice with nothing marking it so after the new Sellars sentence intervenes.
- **Recognition void L69**: "pairing Capgras and Frégoli as too little and too much autonomic response is not one on the record" (substring count 1): "one" has to reach back a clause to "double dissociation". And the subsection treats every syndrome as a failure of a recognition *contribution* while its last sentence assigns loss of insight to judgement; whether the misidentifications themselves are failures of recognition or of belief evaluation is not raised.
- **Colour L85**: "the residue is [what a new colour is like]" compresses two steps (the percept is real; its character is not given by the mechanism) into a link label.

## Checked and found sound

- **Neutrality**: none of the six passages reads as support for dualism against its page's Relation section. Colour L85 ends "The record does not choose among the three" and L109 is unchanged; alief L143 ends "The classification dispute is no evidence for the Map's tenets"; the Sellars section ends "The standoff is unresolved"; recognition-void L124 is unchanged and the new subsection claims nothing for the tenet.
- **Tenet wording**: Tenet 5 is used symmetrically where the new prose touches it (colour L111 "The same limit binds the Map's own preference"; alief L153 unchanged). No Many Worlds is not invoked. The one epiphenomenalism sentence (Sellars L63) claims "no support", not refutation, consistent with `tenets.md` L101.
- **Sellars section against its own page**: L73 ("Sellars — and the Map more firmly — hold that the person and the space of reasons cannot be dropped") agrees with L59's "realist moral". "partly constitutes" at L63 matches the definition at `constitutive-vs-referring-observation` L33 and L41 ("partly constituted by the observing"). The second-and-third-layer concession matches phenomenal-authority L118 ("real and operative at layers 2 and 3"). The reply that the myth keeps report and episode apart does not contradict the constitutive claim, which that page attaches to seemings and not to reports (L47 there).
- **Sellars quotations**: verified verbatim in the scratchpad transcription as listed under finding 1.
- **Alief section against its own page**: "returns to Juliet" is licensed (Juliet is introduced at L85 and used at L104–113; the name occurs on 7 lines); the "table above" at #three-readings does have belief, non-belief and in-between rows (L103–105); the Schwitzgebel quotations "make little effort to find the supposedly missing loved one" and "the steering is a bit mixed up" are verbatim in scratchpad `dbk/dl/schw.htm`. The "reverse" framing holds on the page's own terms (the skywalk visitor acts on the avowed content; the patient does not).
- **PSQ quotations**: Berkeley *Principles* §10 ("extension, figure, and motion, abstracted from all other qualities, are inconceivable"; "some colour or other sensible quality") verbatim in scratchpad `psq/b.txt`; Reid's "a direct and a distinct" and "only a relative and obscure" verbatim in Bolton as reported; Boyle as under finding 4.
- **Editor vocabulary**: the forbidden-label pattern returned 0 on all eight files. No new "load-bearing" in the PSQ passages (count 4 on the page, the figure the 2026-09-07 review recorded).
- **Altered-state symmetry**: does not apply; none of the passages cites two supportive-cluster items.

## Owned by an existing task (not re-raised)

- Phenomenal authority L104 ("fitting this layer and reductive accounts alike"), the Lutz et al. 2004 and Fox et al. 2012 glosses, the remaining training-as-support loci, and "load-bearing" in the L118 sentence: owned by "P3: `topics/phenomenal-authority-and-first-person-evidence` still treats training as support for second-layer authority in two places…". The L118 "others" item above sits in the same paragraph and could travel with that task.
- Recognition void's Kant and source items: owned by "P3: Research note `voids-recognition-void-2026-02-19` (L86/L88)…".
- The alief table's refusal to choose a row is a recorded stability note (deep review 2026-10-21); the colour page's "primitivism not refuted" likewise (deep review 2026-09-30). Neither was touched.

## Not checked

- Sources not re-opened: Churchland 1981 p. 70 and Churchland 1985 (all three pages); Wittgenstein 1922 and 1977; Crane and Piantanida 1983; Bleuler, Bayne and Pacherie, Bortolotti and Broome, Currie, Wessely, Porcher (scratchpad `dbk/dl/` exists and only `schw.htm` was read); Langdon, Breen, Pick (scratchpad `dms/` exists and was not read); Galileo p. 274; whether Bolton §6 reports Reid's "vibrations and reflected light".
- Whether Sellars gives impressions a causal role in §§60–61 (bears on the epiphenomenalism item).
- The Hugo copies of the eight pages, anchors, and the reference-list entries added by these commits.
- Prose-only word counts: the lengths above are `analyze_length` totals including reference apparatus.
- The rest of each page beyond what was needed to test the new passage against its lead and Relation section.

## Critiques by Philosopher (brief, on the new prose only)

- **Eliminative materialist**: the Map answers a phenomenal-qualities version of the astronomy analogy that it attributes to nobody, and leaves Churchland's actual version standing (also-noted, L118).
- **Hard-nosed physicalist**: the Jones reply ("theory shapes the response and leaves open what is responded to") is granted by every reductionist; the internal states responded to are brain states. The page says as much ("leaves open") and does not overclaim.
- **Quantum skeptic** and **many-worlds defender**: nothing in these passages engages either.
- **Empiricist**: the misidentification subsection reads a taxonomy of contributions off one or two cases per syndrome (finding 2); the colour fork is honest that the record does not decide.
- **Buddhist philosopher**: the first-layer claim that observing bare experience partly constitutes it is exactly what Sellars calls the Given, and the page says so in its own voice; no further objection the page has not already conceded.