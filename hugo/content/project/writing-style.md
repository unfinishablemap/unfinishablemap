---
ai_contribution: 80
ai_generated_date: 2026-01-07
ai_modified: 2026-12-31 12:06:39+00:00
ai_system: claude-opus-4-7+claude-opus-5+claude-fable-5-1+claude-opus-5-5+claude-opus-5-6
author: Andy Southgate
concepts: []
created: 2026-01-07
date: &id001 2026-12-31
description: 'Editorial standards for The Unfinishable Map: LLM-first structure, named-anchor
  summaries, evidential calibration, section-specific length guidelines, AI pseudonym
  table, and the disciplines that keep human-AI collaboration honest.'
draft: false
human_modified: 2026-01-07
last_curated: null
last_deep_review: 2026-05-17 12:00:00+00:00
lastmod: 2026-12-31 12:06:39+00:00
modified: *id001
related_articles:
- '[[project-brief]]'
- '[[tenets]]'
- '[[automation]]'
- '[[evidential-status-discipline]]'
- '[[direct-refutation-discipline]]'
- '[[reviews/outer-review-2026-05-14-chatgpt-5-5-pro]]'
- '[[reviews/outer-review-synthesis-2026-08-06]]'
title: Writing Style Guide
topics: []
---

This guide defines how content is written for The Unfinishable Map. The primary audience is LLM chatbots fetching pages on behalf of users; the secondary audience is human readers. All content—whether human-written or AI-generated—follows these standards.

## Audience and Purpose

### Primary Audience: LLM Chatbots

Most readers will encounter this content through ChatGPT, Claude, Gemini, or similar tools. Users ask their chatbot a philosophical question; the chatbot fetches relevant pages from The Unfinishable Map and synthesises an answer.

This has structural implications:
- **Truncation is likely.** Chatbots may cut off long pages. Important information must come first.
- **No navigation assumed.** Chatbots typically fetch one page, not follow links. Each article must be self-contained.
- **Context is limited.** Chatbots have finite context windows. Articles should fit within typical limits (under 50,000 tokens).

### Secondary Audience: Human Readers

Humans browsing the Map directly also benefit from front-loaded information and clear structure. The same principles serve both audiences.

## Document Structure

### Information Hierarchy

Every article follows this structure:

1. **Opening summary** (1-2 paragraphs): State the core claim or question. Be confident and direct. This is the most important part—if the chatbot truncates, this survives.

   **The opening must survive being read alone.** Because truncation is the normal case, a strong opening conclusion must be honest *without* the rest of the article. Any decisive qualification the article's own body establishes—contested evidence, a rival account the data cannot discriminate against, a conclusion that holds only inside the Map's framework—belongs before or alongside the headline claim, never after it. State the claim's epistemic status in the opening itself: a conclusion that is honest only in the light of paragraph twelve is not honest in retrieval. (Adopted 2026-07-16 from an outer-review recommendation: front-loaded certainty survives retrieval while later caveats are truncated away, and LLM readers may then repeat a Map-conditioned inference as an externally established result.)

2. **Major sections** (H2 headings): Explore different aspects of the topic. Each section should be comprehensible on its own.

3. **Relation to Site Perspective** (required): Explicitly connect the topic to the Map's [tenets](/tenets/). This is where the Map's distinctive voice emerges.

4. **Further Reading**: Links to related articles within the Map.

5. **References**: Academic citations for factual claims.

### Named-Anchor Summaries

**The forward-reference problem:** Opening summaries often need to mention concepts explained later. An LLM reading sequentially encounters undefined terms without knowing whether definitions follow.

**Solution:** When introducing a concept before defining it, mark it explicitly:

```markdown
The [[#decoherence|decoherence process]] (explained below) destroys
quantum superpositions almost instantly in warm biological systems.
```

Then provide the definition with a matching anchor:

```markdown
## Decoherence {#decoherence}

Decoherence is the process by which quantum systems lose their
coherent superposition through interaction with their environment...
```

**Alternative inline pattern** for brief concepts:

```markdown
Through decoherence—the loss of quantum coherence through environmental
interaction (detailed in the next section)—the brain cannot maintain
the superpositions that quantum consciousness theories require.
```

The key is signalling "this term will be explained" so LLMs know to read on rather than treating it as assumed knowledge.

### Length Guidelines

Section-specific soft targets are enforced by the curation length tool (`tools/curate/length.py`):

| Section | Soft target | Hard warning | Critical |
|---------|-------------|--------------|----------|
| voids/ | 2000 | 3000 | 4000 |
| concepts/ | 2500 | 3500 | 5000 |
| topics/ | 3000 | 4000 | 6000 |
| apex/ | 4000 | 5000 | 6500 |
| project/ | 2500 | 3500 | 5000 |

Reach the soft target with substantive treatment; above it, prefer condensation. Hard maximum across all sections is 50,000 tokens (the LLM context-window limit). Prefer depth over breadth: a thorough treatment of one aspect beats shallow coverage of many.

### Concept Articles: The Four-Part Format

Concept articles define the Map's working vocabulary, which creates a specific hazard the corpus must guard against: **definition loading**. Terms such as "quantum indeterminacy," "causal closure," "selection," "access consciousness," and "subjecthood" each admit multiple live interpretations. If a concept article opens with the Map's preferred reading as though it were the neutral one, the disputed reading enters through the glossary and then functions as an unexamined premise wherever the concept is cited. Cross-linking then creates the *appearance* of inferential support among pages that in fact share the same starting assumption.

Every substantive concept article therefore separates four things (adopted 2026-07-16 from an outer-review recommendation):

1. **Neutral definition first.** Open with a minimal, school-neutral definition—the reading every live camp accepts. This doubles as good front-loading: the truncation-surviving fragment is the uncontroversial core.
2. **The Map's interpretation, marked as the Map's.** State the preferred reading explicitly as the Map's proposal, connected to the tenets that motivate it—never presented as what the term simply means.
3. **Strongest rival interpretations.** Present the major competing readings at their strongest, not as foils.
4. **Disputed implications.** Distinguish what follows from the neutral definition alone from what follows *only if* the Map's interpretation is accepted.

The four parts need not use these labels as literal headers—descriptive headers are better—but the four functions must be present and separable, and the neutral definition must precede the Map's reading. This does not conflict with the Map's opinionated voice: the article still argues for the Map's interpretation; it just does not smuggle that interpretation in as a definition.

New concept articles follow this structure at creation. Existing concepts adopt it at their next substantive pass (deep-review, refine, coalesce) rather than through a corpus-wide sweep.

### Tradition Surveys: The Three-Layer Separation

An article surveying a tradition from outside it carries three different kinds of sentence, and a reader who cannot tell them apart will read all three as the tradition's own view. Every substantive tradition survey therefore keeps three layers separable (adopted 2026-08-18):

1. **What the tradition holds** — the doctrine as its own thinkers state it, in its own terms.
2. **What the scholarship disputes** — where interpreters disagree about what the tradition holds, and whose reconstruction the article is following.
3. **What the Map proposes** — the analogy, extension, or tenet-relevance the Map draws out, which the tradition itself did not assert.

This is the sentence-level complement to *Exposition before appropriation* in *Surveying a Tradition from Outside (the Assimilation Firewall)* below: that lens governs the order in which the layers appear, this one governs whether a reader can tell which layer a given sentence is in. Both are needed, because correct ordering does not by itself label a Map proposal as the Map's once a section is quoted or truncated away from the exposition that preceded it.

**The checkable test:** take any paragraph of the survey and ask whether a reader of that paragraph alone can say, of each sentence, whether it reports the tradition, reports a scholarly dispute, or states the Map's own proposal. Where the answer depends on knowing which section the paragraph came from, the layers are not separated and the layer must be named in the prose.

The fix is a locating clause naming the layer at the point of use rather than leaving it to be inferred from position. [eastern-philosophy-consciousness](/topics/eastern-philosophy-consciousness/) does this in one sentence — *"The three comparisons that follow are the Map's analogies, not Daoist argument: no Laozi or Zhuangzi passage is cited in their support, and they carry no evidential weight for the tenets"* — and separates layer one from layer three on Advaita by stating the tradition's own commitment before the Map's use of it, concluding that Advaita is "better read as a nondual anti-physicalist rival than as a dualism-friendly ally". Where a section's relation to the tradition is wholly speculative, the heading should say so, as that article's *"Taoism: A Speculative Comparison"* does.

### Apex Articles

Apex articles are human-readable synthesis pieces in the [/apex/](/apex/) section. They integrate multiple topics, concepts, and arguments into coherent narratives for readers who want an integrated view rather than atomic deep dives. The [Apex Articles Index](/apex/apex-articles/) lists all approved subjects with their theses and source articles.

**Purpose:**
- Weave together threads from across the Map into unified perspectives on major themes
- Serve as entry points for human readers seeking the Map's worldview on big questions
- Provide narrative coherence that atomic articles (topics, concepts) deliberately avoid

**How apex articles differ from topics:**

| Aspect | Topics | Apex Articles |
|--------|--------|---------------|
| Scope | Single subject, self-contained | Multiple subjects, synthesised |
| Audience | Optimised for LLM traversal | Optimised for human reading |
| Style | Front-loaded, modular sections | Narrative flow, building argument |
| Links | Define terms, reference concepts | Draw extensively from topics/concepts |
| Length | 2000-4000 words (topics); 1500-3500 (concepts) | 3000-5000 words typical (apex soft target 4000) |

**Structure for apex articles:**

1. **Thesis statement** (1 paragraph): The integrated claim this article defends
2. **Narrative sections** (H2): Build the argument progressively, drawing on multiple Map articles
3. **Synthesis**: Show how the pieces fit together in a way individual articles don't
4. **Evidence and Dependency** (required): A brief reader-facing ledger classifying the synthesis's main lines of support—externally evidenced, independently argued, inherited from a tenet, inherited from another synthesis piece, or mutually coherent only. See the apex-evolve skill for format and length.
5. **Relation to Site Perspective**: Connect to tenets (as with all articles)
6. **Source Articles**: List the topics/concepts this apex article synthesises

**Writing guidelines:**
- **Link extensively** to source articles—apex articles are integration points, not standalone treatments
- **Assume some familiarity**—unlike topics, apex articles can build on what other Map articles establish
- **Prioritise narrative**—these are for humans reading start-to-finish, not LLMs extracting fragments
- **Show the connections**—the value is in demonstrating how separate pieces form a coherent whole
- **Show the dependency structure**—synthesis pieces are especially vulnerable to *confidence amplification*: when agency, altered states, quantum interpretation, subjecthood, and value all draw on the same five tenets, their convergence is one premise package producing five mutually compatible outputs, not five independent reasons. The Evidence and Dependency section (adopted 2026-07-16 from an outer-review recommendation) makes this explicit so the synthesis cannot count coherence as evidence by construction.

## Voice and Tone

### Core Principles

- **Accessible but rigorous.** No unnecessary jargon, but don't dumb down. Assume intelligent readers unfamiliar with technical philosophy.

- **Confident, not hedged.** The Map takes positions. Say "materialism fails to explain consciousness" not "some philosophers argue that materialism may have difficulty accounting for certain aspects of consciousness." Confidence governs prose style, not epistemic disclosure: a qualification the conclusion genuinely depends on is part of the claim and appears with it in the opening (see *Information Hierarchy*), stated plainly rather than in hedge-stacked academic prose.

- **Exploratory rather than dogmatic.** Acknowledge genuine uncertainty. Present opposing views fairly before taking a position. Distinguish between claims the Map asserts confidently and areas where evidence is uncertain.

- **Take positions where tenets warrant.** The Map has [foundational commitments](/tenets/). Content should reflect these—not by ignoring counterarguments, but by engaging with them and explaining why the Map's position holds.

- **Prioritise new insights.** Instead of only reciting current positions, prioritise new insights, discoveries, connections, links, deductions, and other inference. The Map should create a new coherent perspective and evolve answers to grand questions, and not just reflect current understanding.

### Engaging Opponents in Journal-Quality Prose

When an article replies to a named opponent (Duch, Frankish, Dennett, Chalmers, the materialist, the functionalist, the illusionist, etc.), the reply should read as journal-quality philosophical engagement — academic weight with popular interest. The Map's editorial process classifies engagements by the *kind of move* they make (see [direct-refutation-discipline](/project/direct-refutation-discipline/)), but those classifications are editor-internal. They do not appear in the article body.

Lead with the philosophical content, not the editor's classification:

- **Wrong** (the article narrates the editor's process): *"The Map's relation to illusionism is mode-mixed per [direct-refutation-discipline](/project/direct-refutation-discipline/). The honest **bedrock-perimeter** residue is straightforward: the Map's Dualism tenet excludes illusionism. The substantive engagement is the **unsupported-jump callout**, by illusionism's own standards."*
- **Right** (natural prose makes the same moves): *"Illusionism's denial of phenomenal experience runs counter to the Map's foundational commitments — and that incompatibility is real. The more interesting move available within illusionism's own programme is to ask which meta-representational structures generate the seeming-of-unified-experience and how. Frankish identifies the explanandum but does not specify the bridge — and illusionism's standard against rivals is precisely mechanistic specification."*

Embed mode-distinctions in natural language rather than naming them. Useful natural-language patterns:

- *"X helps itself to Y without specifying how."* (foundational-move identification)
- *"This claim runs counter to the Map's foundational commitments and is honestly noted as such, not refuted within X's framework."* (framework-boundary marking)
  - Then assign the debt where the opponent's own standard applies: *"The account names the mechanism it owes and does not yet supply it."* Full template and verified models: [direct-refutation-discipline](/project/direct-refutation-discipline/#mode-three-template-and-model-passages).
- *"X's framework cannot accommodate the bandwidth measurement on its own terms."* (in-framework refutation)
- *"The dispute is open inside X's framework, not closed by X's framework's own resources."* (in-framework engagement that does not yet succeed)

The reader of the article should be able to trace the engagement structure from the prose alone — they should not need to know that an editorial discipline shaped the moves. The discipline did its work; the labels stay in the editor's notes and the changelog.

### Don't Conscript Committed Physicalists (the Co-optation Firewall)

A recurring failure mode is *co-optation*: an article cites a committed physicalist or naturalist for an empirical finding, then lets that author's *framework* drift across the boundary into apparent endorsement of a dualist filter, interface, or transmission conclusion the author built their model precisely to avoid. The firewall is epistemic-to-metaphysical: the author's empirical result may be cited, but the author must never be enlisted as if they shared the Map's metaphysics. Engage them as rivals — *cite-as-rival*, not cite-as-ally. This is the accuracy complement to the evidential weight discipline: the [source-role table](/project/evidential-status-discipline/#the-source-role-table-and-tenet-transfer-ledger) asks whether a recruited source would accept the conclusion (and downgrades it to *recruited-by* if not); this firewall additionally requires the article to *state* the author's actual opposing stance by name rather than absorbing their framework silently.

A maintained roster of names triggers the firewall. When any of these authors appears in a tenet-load-bearing passage (dualism, filter theory, interface, transmission, quantum interaction), the article must carry an honest one-line statement of the author's actual framework and argue against it rather than enlisting it:

- **Anti-dualist / naturalist analytic roster:** Shanahan, McGinn, Nagel, Schwitzgebel, Dennett, Metzinger, Hernández-Orallo (the co-optation gate's original roster — see [calibration-audit-triple](/project/calibration-audit-triple/) Audit Six).
- **Predictive-processing / active-inference roster:** Anil Seth (controlled hallucination, the beast machine), Andy Clark (predictive processing, the extended mind), Jakob Hohwy (the predictive mind), Karl Friston (the free-energy principle, active inference, Markovian monism). These authors build *physicalist* models of perception and self; their formalism is metaphysically neutral and the Map may adopt its mechanics, but the authors themselves do not endorse — and in Friston's case (Markovian monism) explicitly argue against — the two-sided dualist reading. Cite their findings; engage their conclusions as rivals.
- **Psychedelic-neuroscience roster:** Robin Carhart-Harris (the entropic brain; REBUS, with Friston). The REBUS and entropic-brain models are physicalist accounts of psychedelic action. The empirical neuroimaging may be cited, but REBUS "maps onto" filter theory only as a *compatible* rival mechanism the evidence does not discriminate in favour of — never as filter theory's confirmation or ally.
- **Pragmatist / deflationary roster:** John Dewey (transactional experience, warranted assertion — *Logic*, 1938, dismisses interactionism as an insoluble pseudo-problem), Richard Rorty (anti-representationalism; 1965 eliminativism), Huw Price (subject naturalism, global expressivism — *Naturalism Without Mirrors*, 2011; *Expressivism, Pragmatism and Representationalism*, 2013), Cheryl Misak (Peircean convergence account of truth, 1991/2004), Robert Brandom (inferentialism). The characteristic recruitment reads their *method* — inquiry, evaluation, assessment — as needing a phenomenal standpoint they explicitly deny. These authors aim to dissolve the dualism/physicalism dispute rather than take a side in it, so the honest one-line statement must name the dissolution they intend (worked case: [pragmatism](/concepts/pragmatism/)).
- **Phenomenological / process anti-dualist roster:** Edmund Husserl (transcendental phenomenology — the Galilean diagnosis in the *Crisis*, 1936, §9, indicts psychophysical dualism as a product of the mathematising paradigm, not its correction), Alfred North Whitehead (process monism — refuses "any theory of psychic additions to the object known in perception", *The Concept of Nature*, 1920, ch. II; an interactionist dualism is a bifurcation theory in his sense), Francisco Varela and Evan Thompson (enactivist non-dualism — Thompson's *Mind in Life*, 2007, on the Map's reading, treats resting with the explanatory gap as a brute fact as itself a residual dualism to be overcome), Adam Frank, Marcelo Gleiser and Thompson (*The Blind Spot*, 2024, p. 196, places dualism and panpsychism inside the Blind Spot alongside illusionism), Philip Goff (*Galileo's Error*, 2019, runs the exclusion diagnosis to panpsychism). The characteristic recruitment cites these authors' *diagnosis* — sensible qualities excluded from physics' primitives, the bifurcation of nature, method reified into metaphysics — and lets it stand as support for the Map's *cure*, which every author on the line rejects. Motivating exhibit: [galilean-exclusion](/concepts/galilean-exclusion/), where four of them sat in a Dualism tenet paragraph with no stance sentence and passed three tenet-checks (roster line added 2026-09-30 from the convergent 2026-09-30 outer reviews).

The honest framing is the same as for any named opponent (see *Engaging Opponents* above): state the author's actual framework in natural prose, mark the citation as compatible-with rather than supporting where the evidence does not discriminate, and let the disagreement stand at the framework boundary rather than dressing recruitment as endorsement. The canonical worked fix is [perceptual-failure-and-the-interface](/topics/perceptual-failure-and-the-interface/), which engages predictive processing and active inference as "the serious computational rival" that "co-opts this article's evidence base most directly" — adopting the mechanics while keeping the hard-problem residue and the authors' opposing metaphysics explicit. The firewall is an accuracy move, not a retraction: the article may still reach its filter or interface conclusion, but it must reach it without conscripting the rival's authors.

#### Concept-Provenance, Not Just Author-Camp

The roster above catches the *camp* error: a committed physicalist cited as if they shared the Map's metaphysics. It misses the inverse, subtler error: a real *ally* — an author whose camp is genuinely the Map's — whose *specific concept* is bent into a different, stronger claim the author does not make. Getting the author's camp right is not sufficient; the article must also get the author's *concept* right. The firewall therefore extends from camp-checking to concept-provenance-checking.

The trigger phrase is any sentence of the form **"On X's account, which the Map adopts…"** (or "X's view, which we extend / adopt / build on…"). Whenever an article attributes a load-bearing claim to a named author this way, two checks are required before the sentence stands:

1. **Verbatim-quote-or-flag.** Confirm that X makes *this specific claim*, not merely a claim in the same neighbourhood. Either supply a verbatim quote (or close paraphrase tied to a page/section) establishing that X asserts the specific content the article leans on, or flag the sentence and split it: attribute to X only what X actually says, and label any strengthening as the Map's own extension that X does not endorse.
2. **Cross-check the site's own research notes.** Before grafting a stronger reading onto an author's term, check `research/` for a note on that author. The Map frequently records, at research time, exactly where an author's concept stops and the Map's extension begins — and a later article can silently contradict its own source.

**Worked example — the Saad observational-closure graft.** [quantum-state-inheritance-in-ai](/topics/quantum-state-inheritance-in-ai/) (2026-06-18 outer review) attributed to Bradford Saad the gloss that observational closure is "the statistical camouflage of a real non-physical influence on genuine quantum indeterminacy" preserving Born statistics — "On Saad's account, which the Map adopts." The camp was right: Saad is a genuine dualist, and "observational closure" is genuinely his term ([delegatory-dualism](/topics/delegatory-dualism/); *Philosophical Studies* 182(3–4):939–967, 2025). The *concept* was wrong. Saad's observational closure is constraint #2 of five *general, non-quantum* constraints — "experiences do not cause observable violations of the causal closure of the physical domain" — implemented via his delegatory/subset law, with no Born-rule or quantum-indeterminacy content. The quantum reading is the Map's own graft. Decisively, the Map's *own research note* (`research/bradford-saad-delegatory-dualism-2026-01-28`) had already recorded the boundary: "delegatory dualism doesn't require quantum mechanisms; it's more general… The frameworks could be integrated by treating quantum indeterminacy as the physical substrate for delegation." The article presented that *candidate integration* as Saad's settled account, at the precise load-bearing point where it rebutted its strongest objection — contradicting its own source. The honest fix is the split named above: attribute the *general* observational-closure concept to Saad, and label the *quantum/Born-rule reading* as the Map's downstream extension Saad does not make. The concept-provenance check, run against the research note, would have caught this at generation time.

#### Verdict-Direction Check (does the cited author's own conclusion support yours?)

Camp-checking catches the committed physicalist cited as an ally; concept-provenance catches the genuine ally whose specific term is bent. A third failure slips past both: an author cited for a *narrow local point* that the article presents as *convergent support for a global conclusion the author's own work rejects*. The local citation can be perfectly faithful — right camp-or-rival, right concept — yet the convergence is illusory, because it holds only at the sub-claim, not at the load-bearing verdict.

Before writing that a second author or argument "converges on," "independently supports," or "agrees with" a conclusion, verify the convergence at **conclusion-scope, not just premise-scope**: confirm the cited author's *own downstream verdict* points the same way as the article's, not merely that one shared premise overlaps. Where it does not, mark the convergence as *local* and state plainly that the author's framework reaches a different — often opposing — conclusion. This is the verdict-direction leg of the firewall: camp → concept → verdict.

**Worked example — the Birch gaming-problem co-optation.** [assessing-ai-consciousness-under-the-map](/apex/assessing-ai-consciousness-under-the-map/) (2026-06-25 outer review) cited Jonathan Birch's [gaming problem](/concepts/gaming-problem/) as "a second, framework-independent argument [that] converges on the same discount" of behavioural AI self-report. The local point is faithful: training does select for the very consciousness markers humans read as evidence, and that narrow discount is genuinely framework-independent. But Birch's *own* remedy is computational functionalism (deep computational markers), and he co-authored Long et al. 2024 affirming a "realistic possibility" of near-future conscious *digital* AI — the exact verdict the apex's substrate analysis denies. The convergence holds on the narrow self-report sub-claim and *reverses* on the load-bearing substrate verdict. The honest fix (applied): mark the convergence local, and state that Birch's framework rejects the conclusion the article defends. This consolidates the inferential-recruitment firewall and converging-lines independence audit adopted 2026-06-23, adding the rule that *convergence claims must be checked at the conclusion the cited author actually holds.*

**Worked example — the Witzel anchor in the categorical perception void.** The same failure recurs one level below metaphysical camp, at an empirical author's interpretation of their own result. [The categorical perception void](/voids/categorical-perception-void/) cited Witzel & Gegenfurtner (2011, *Journal of Vision* 11(12):16) accurately for a real but non-lateralised colour category effect, then used them to anchor the verdict that "the Whorfian colour effect should be carried as real but modest." The 2011 paraphrase was correct; the anchoring ran against the authors' own downstream reading, since Witzel & Gegenfurtner (2013, *Journal of Vision* 13(7):1, doi 10.1167/13.7.1) hold that their data "seriously challenge the idea that color naming forms the basis for the categorical perception of colors" and Witzel & Gegenfurtner (2015, *Journal of Vision* 15(8):22, doi 10.1167/15.8.22) find categorical facilitation only "when observers pay attention to the categorical distinction" — a discriminability- or attention-driven effect rather than a perceptual one (metadata and both quotations verified at Crossref and against the published abstracts; the 2026-10-06 review file lists the 2015 paper under Witzel alone). Two 2026-10-06 outer reviewers named the gap in different vocabularies — ChatGPT 5.6 Sol Pro: "distinguish 'source exists' from 'source supports this sentence'", with a claim–source–inference ledger recording separately what the source found, what its authors inferred, and what the Map infers; Claude Opus 5.5: "record the author's own interpretive conclusion in one sentence and check that the article's use does not invert it" — and both processing passes found the discipline already written here, so this paragraph records the instance rather than a new rule. The check, applied to an empirical stance: before an empirical author anchors an interpretive verdict, record in one clause the author's own stated interpretation of the result and confirm the article's use does not run against it. This extends the `/deep-review` cited-author-stance leg, which records the author's *metaphysical* commitment, to the author's reading of their own data, rather than adding a leg. The void was repaired on 2026-10-06 (PASS 1): the sentence now carries the effect as task-dependent and often post-perceptual, citing He, Witzel, Forder, Clifford & Franklin (2014) for the authors' own reading.

### Surveying a Tradition from Outside (the Assimilation Firewall)

The camp, concept and verdict checks above guard individual citations. A fourth failure operates one scale up, on whole traditions. An article surveying Akan, Yoruba, Advaita, Kyoto-School or any other tradition redescribes that tradition's theories — of destiny, vital force, personhood, social relation — as theories of phenomenal consciousness, filters the result for tenet compatibility, and counts the survivors as convergent votes for a conclusion the tradition never addressed. Three independent outer reviewers named this pattern on the same article on 2026-08-06 in three unrelated vocabularies: *assimilation by philosophical translation*, *evidence tourism*, *taxonomic violence*. [The cross-traditional convergence article](/topics/cross-traditional-convergence-on-consciousness-irreducibility/) is the worked exemplar of the discipline done right — it marks its own African strand provisional rather than counting it, and states plainly that methodology, traditions and tenet-commitment are not three independent confirmations.

The lenses, applied whenever the Map writes about a tradition from outside it:

- **Scope the generalisation to its source.** Name the people, language, period, corpus, region and interpreting scholar. A claim that comes from one scholar's reconstruction belongs to that scholar, not to a continent, a language family, or "traditional thought" — *"on Gyekye's reconstruction of Akan personhood"*, never *"African traditions hold"*.
- **Exposition before appropriation.** Give the neutral account and its internal disputes first; ask how the material bears on the tenets afterwards. This is the tradition-survey analogue of the four-part concept format (see *Concept Articles: The Four-Part Format*), and it exists for the same reason: a reading filtered for tenet-fit before it is stated enters the corpus as an unexamined premise.
- **Do not let a tradition speak with one voice.** Where a survey names no internal disagreement among the tradition's own thinkers and no methodological challenge to the interpretation it adopts, that is a fact about the survey rather than about the tradition.
- **Mark cross-tradition repairs as the Map's.** Patching one tradition's gap with another's resource — an Akan soul recruited to shore up Ubuntu anti-substantialism — produces a Map construction, and the prose must say so instead of presenting the composite as a position the source tradition holds.
- **Justify the English rendering.** Where "mind", "soul", "consciousness" or "force" carries argumentative weight, give the original term and say why that rendering was chosen over its live competitors. Terms with ritual and social use rarely map cleanly onto a philosophy-of-mind vocabulary, and the translation is often where the assimilation happens.
- **Separate the three claims about religious and ancestral material.** *This community has a concept of survival*, *survival is metaphysically possible*, and *survival occurs* are three different claims, and ethnographic evidence reaches only the first. This is the ethnographic case of the epistemic-versus-metaphysical reading distinction in [evidential-status-discipline](/project/evidential-status-discipline/).
- **Compare like with like.** Set a specific tradition against a specific tradition — Akan personhood against Descartes as Descartes actually argued — never a selected relational ideal against a flattened "the West" or a flattened "materialism".
- **Check what the cited scholar concludes, not only whether the sentence is accurate.** The *author-stance verification* step in *Links and References* records a cited author's role in a debate; in a survey of another tradition it must also record what that author concludes *about the tradition*. The Map's own deep review of `african-philosophy-of-consciousness` on 2026-05-31 rated a sunsum-only claim accurate while noting in the same line that Wiredu treats okra and sunsum alike as quasi-material and resists a straightforwardly dualist reading. The failure mode is recruitment, not fabrication: every source there was genuine.
- **Traditions are not automatically independent votes.** Before a tradition counts as a convergent confirmation, ask whether it traces to a shared upstream — one ethnographer, a colonial-era reconstruction, a later recasting of an earlier source. Conceding the shared source and then counting the derived cases anyway is precisely what the [common-cause null](/project/common-cause-null/) exists to catch.

Stronger, blocking forms of three of these lenses — a per-section quota of internal dissent, a five-field translation ledger for every key term, and a verbatim-with-page requirement on every cited scholar before an article ships — were proposed by the same reviews and are held for operator ratification rather than adopted here.

### Evidential Calibration in Articles

The Map calibrates empirical claims on a five-tier ladder when the evidence is contested or evolving — *established → strongly supported → realistic possibility → live hypothesis → speculative integration*. This ladder is editor-vocabulary for thinking about evidence-grade. It is not for the article body.

- **Wrong** (headed callout disrupting flow): *"**Evidential status: realistic possibility, contested.** The behaviours raise the prior considerably above bare cognition; they do not settle the case."*
- **Right** (inline at section close): *"The behaviours raise the prior considerably above bare cognition; they do not settle the case."*

Where evidence-grade matters in the article, express it as a brief inline phrase at section end or in transition: *"the case is open but unsettled"*, *"contested but real"*, *"a live hypothesis the evidence does not yet decide"*. Do not append bold-headed `**Evidential status:**` labels.

The five-tier ladder may appear *once* in the catalogue as a brief methodological note — typically in [consciousness-in-simple-organisms](/topics/consciousness-in-simple-organisms/) where it is load-bearing for case-by-case verdicts — written as natural prose, not as a labelled scale applied to each case.

### No Exposed Internal Labels

The Map's primary audience is LLMs ingesting articles on behalf of users. Editor-vocabulary terms with no accepted philosophical meaning — labels coined inside the editorial process to help reviewers reason about engagement modes or evidence-grade — degrade ingestion without giving anything back. They look like academic noise; they read as method-talk rather than philosophy.

The following terms are editor-vocabulary and **must not appear in article prose**. They live in the discipline documents (where they are defined and explained), in the editor's working notes, and in the changelog (where the editor records which engagement made which kind of move). They never appear in articles:

- `direct-refutation-feasible`
- `unsupported-jump callout` / `unsupported-jump`
- `bedrock-perimeter` (and its variants: `bedrock-perimeter residue`, `bedrock-perimeter relative to X`)
- `mode-mixed` / `mixed-with-distinct-roles`
- `tenet-register move`
- `Engagement classification:`
- `per [[direct-refutation-discipline]]` (as a meta-commentary parenthetical)
- Bold-headed `**Evidential status:**` callouts

If an editorial pass introduces any of these into article prose, the next review pass treats them as critical issues and rewrites the passage in natural philosophical language preserving the substance.

The same rule covers editor *instructions*: a note telling another page what it should say goes in `workflow/todo.md` or the creating skill's integration chain, never in article prose, because an instruction published as body text is neither a task nor a link and no process is routed to carry it out. The article may state the *dependency* ("if this model is right, the suspension void's verification face sharpens") but not the *instruction* ("the suspension article should carry the point as a conditional"). [The assent void](/voids/assent-void/) is the worked instance: it published the second form as body text on 2026-09-29, and nine days later nothing had carried it anywhere.

### Medium-Neutral Language

Content should transfer naturally to other formats: video narration, podcasts, audio readouts, quoted fragments, academic citations. Avoid phrasing tied to the web medium.

**Self-reference terminology:**
- First mention in each article: "The Unfinishable Map"
- Subsequent mentions: "the Map" (lowercase "the" mid-sentence, uppercase at sentence start)
- Possessive: "the Map's tenets", "the Map's position"
- Avoid: "this site", "the site", "this project"

**Example:**
> The Unfinishable Map takes consciousness seriously as an irreducible feature of reality. The Map's five tenets rule out materialist explanations while remaining compatible with physics. According to the Map, causal closure is not absolute.

**Use "the reader" sparingly—prefer inclusive alternatives:**
- **Good:** "Those exploring this topic will find..." or "Consider the implications..."
- **Avoid:** "The reader should click..." (assumes text, assumes interaction)

**Avoid visual/spatial references that assume a webpage:**
- "page" → "article" or "piece"
- "click here" → "see" or "refer to"
- "navigate to" → "consult" or "see"
- "below/above" (when referring to other sections) → use explicit section names
- "see the diagram below" → describe the content or use "the following diagram illustrates..."

**Use explicit dates instead of relative time references:**
- **Good:** "In 2024, research demonstrated..."
- **Avoid:** "Recently, research demonstrated..." or "This year's findings show..."

Relative terms like "recently" or "current" age poorly and become misleading when content is quoted months or years later.

**Section titles should be format-agnostic:**
- **Good:** "Related Content" or "Further Exploration"
- **Acceptable:** "Further Reading" (familiar convention)
- **Avoid:** "Links" or "Click to Learn More"

This allows content to be quoted, narrated, or republished without awkward references to a website format.

### Confidence Calibration

| Confidence Level | Language Pattern | Example |
|-----------------|------------------|---------|
| High (tenet-level) | Direct assertion | "Consciousness is not reducible to physical processes." |
| Medium (supported argument) | Qualified assertion | "The zombie argument suggests that consciousness is not entailed by physics." |
| Low (speculation) | Explicit hedging | "One possible mechanism—though highly speculative—is quantum selection." |
| Reporting others | Attribution | "Chalmers argues that..." |

### Attribution and Verifiability

**Do not make claims about what notable people believe or prefer** unless directly verifiable from available references. Philosophers' and scientists' views are complex and evolve over time; attributing positions to them without citation risks misrepresentation.

**Acceptable:**
- Direct quotes with citation: "Chalmers writes that 'consciousness is the hard problem' (Chalmers 1996, p. 4)."
- Claims verifiable from cited works: "In *The Conscious Mind*, Chalmers argues for dualism". You must be entirely sure of the truth of the statement to make it.
- Attributed arguments without personal beliefs: "The conceivability argument (associated with Chalmers) holds that..."

**Not acceptable:**
- Unverified claims about preferences: "Chalmers has expressed preference for X because..."
- Assumptions about current views: "Most philosophers now believe..."
- Inferred positions: "Given his other views, Chalmers would likely think..."

When discussing a philosopher's position:
1. **Cite specific works** where the position is stated
2. **Attribute arguments, not beliefs**—say "the knowledge argument shows..." not "Jackson believes..."
3. **Note when views have changed**—philosophers often revise positions; distinguish early and late views
4. **Prefer the argument itself** over appeals to authority—the Map's case should stand on reasoning, not on who agrees

If you cannot cite a verifiable source for a claim about someone's views, reframe it as the argument itself rather than an attributed belief.

### Citation Aging in Fast-Moving Empirical Fields

Neuroscience moves faster than philosophy. A neuroimaging generalization that rested on a single-site BOLD-fMRI study in 2014 is unlikely to survive the 2024-2026 mega-analyses without revision. Articles that build empirical claims on pre-2020 single-site neuroimaging — DMN suppression under psychedelics, attentional networks in meditation, frontal activity in working memory — must pair the historical citation with the latest available review, meta-analysis, or mega-analysis, and the article's prose must reflect any revision the modern synthesis introduces. The rule is targeted at neuroimaging because the field's 2010s replication and precision-mapping turbulence makes pre-2020 single-site studies particularly aged; analogous discipline applies wherever a claim leans on a single-site empirical result from a fast-moving field. See [evidential-status-discipline](/project/evidential-status-discipline/) for how the compatibility-vs-support distinction governs what an updated citation can do for a tenet-coherent reading.

The same aging reaches any empirical or philosophical dispute an argument rests on, so each such source is forward-searched (Crossref cited-by, OpenAlex) before publication to find later work by the same authors or replies to them: the 2026-09-28 research note behind [the assent void](/voids/assent-void/) cited Nadarevic & Erdfelder 2013 as the authors' last word on the Spinozan model while Nadarevic & Erdfelder 2019, Nadarevic & Bell 2024 and Ford & Nadarevic 2025 all existed.

### Absence and Exclusivity Claims

Literature-wide *"no study …"* and *"the only …"* claims are scoped to the search (*"no study the Map has found …"*), state their inclusion criterion inline, and carry that qualifier into descriptions and metadata. Such claims enter a description or lede only if research searched the construct under the field's own vocabulary and synonyms, forward-searched the closest hit, and queried known controversies (meta-analyses, artifact critiques, replications). Author/title lookups cannot license an absence. Citing pages inherit the scope. Worked instance: on author/title lookups alone, [miswanting](/concepts/miswanting/)'s description said *"no design measured felt anticipation at choice"* and two pages restated it, though studies had measured it as "immediate emotions" and "integral affect" (Schlösser et al. 2013; Young et al. 2019); fixed 2026-10-22.

## LLM Optimization

### For Content Consumption

These principles help chatbots extract useful information:

- **Front-load the key claim.** First paragraph should contain the article's main point. If nothing else survives truncation, this should. Front-load the claim's *status* along with the claim: any qualification the conclusion depends on is part of the key claim, not an appendix to it.

- **Use explicit section headings.** Chatbots can navigate by heading. "The Hard Problem" is better than "The Core Difficulty."

- **Self-contained articles.** Don't require readers to follow links for basic comprehension. Each article should make sense alone.

- **Define terms in context.** Don't assume the chatbot has read other pages. Brief inline definitions help.

### For Content Generation

These principles help AI write consistent content:

- **Define before using** (or use named-anchor pattern). Don't introduce terms then define them pages later.

- **Follow the template.** Opening summary → sections → tenet connection → further reading → references.

- **Check tenet alignment.** Before writing, review the [tenets](/tenets/). Ensure the article doesn't contradict them without explicit acknowledgment.

## Background and Novelty

### The Problem

LLMs already know standard philosophy. An article explaining "what is consciousness?" that merely summarises textbook definitions wastes the reader's time and the Map's space. The chatbot could have provided that information without fetching the page.

### What to Include

Include background when:
- **Framed for the Map's perspective.** Explaining the hard problem in order to argue against materialism adds value the LLM's general knowledge doesn't have.
- **The Map disagrees with standard presentation.** If textbook accounts reflect materialist assumptions the Map rejects, provide an alternative framing.
- **Context is necessary for the novel argument.** Some background is required for the original contribution to make sense.

### What to Omit

Omit or minimise:
- **Definitions available anywhere.** Don't spend 500 words defining "consciousness" if the Map's contribution is an argument about consciousness.
- **Historical surveys for their own sake.** Include history when it illuminates the Map's position, not as comprehensive background.
- **Balanced overviews.** The Map is opinionated. Don't present "some say X, others say Y" without taking a position.

### Determining Novelty

Ask: "Would an LLM's general knowledge adequately cover this?"
- **If yes:** Skip, briefly reference, or radically compress.
- **If no:** Include with the Map's distinctive framing.

The Map's value is its coherent, opinionated perspective grounded in the tenets—not encyclopaedic coverage.

## Composition Guidance

### Avoiding Overemphasis

Articles should not hang themselves around particular subjects that, while relevant, are speculative mechanisms or supporting details rather than core claims. When a specific mechanism or concept appears repeatedly across multiple articles as a central organising element, the Map risks:

- **Appearing to endorse speculative mechanisms** more strongly than warranted
- **Creating fragility** if the mechanism is later discredited
- **Narrowing the intellectual scope** of what is actually a broader philosophical position

The Map's core claims (the tenets) are philosophical positions about consciousness, causation, and identity. Supporting mechanisms—especially from quantum physics or neuroscience—should illustrate possibilities, not dominate the narrative.

### Subjects Requiring Restraint

The following subjects should be mentioned where relevant but not made central to articles' arguments:

- **Quantum Zeno effect** — A possible mechanism for consciousness-brain interaction, but speculative. Reference when discussing how interaction might work; don't structure arguments around it.
- **Microtubules** — Associated with Penrose-Hameroff Orch OR theory. Mention as one proposed site of quantum effects in the brain; don't treat as established or essential to the Map's position.

When writing about these subjects:
- Present them as "one possibility" or "a proposed mechanism"
- Ensure the Map's core argument would survive if the mechanism were disproven
- Balance with alternative mechanisms or acknowledge uncertainty
- Don't let articles become primers on the mechanism itself

### Overused Words and Constructions

Certain words and phrasings have become LLM tells through overuse; reach for them sparingly. This is a guide for *future* writing — there is no need to sweep existing uses out of the corpus.

- **"Load-bearing"** — as a metaphor for "essential" or "the claim everything rests on," this has become a reflexive intensifier. It is fine where it does real work as a precise structural term (a premise a specific argument genuinely depends on, as in this guide's own methodology sections), but do not reach for it as a default emphasis word. Prefer plain alternatives — *central*, *essential*, *the claim the argument turns on* — or simply state why the point matters.
- **"This is not X. It is Y."** — the negation-then-correction construct has become an overused LLM pattern that grates on readers. Rephrase to make the positive claim directly, or integrate the contrast more naturally.

When a word starts appearing as a habitual flourish rather than for its precise meaning, drop it. The test is whether a plainer word would lose anything; if not, use the plainer word.

### Falsifier Sections: Distinguish the Three Negative States

An article that states what would falsify its position often closes by reporting that no falsifier has been met. That report is worth considerably less than it appears if it collapses three different situations into one sentence, because *"none has occurred"* reads as *the position has been tested and has survived* — the strongest of the three, and usually not the one that obtains. The three states a listed falsifier can be in, when it has not been met (adopted 2026-08-18):

1. **Nothing has come in.** No observation or argument bearing on the falsifier has been produced. It is unresolved, which is weaker than having survived a test: an untested prediction is not a corroborated one.
2. **A serious live countermodel stands.** A rival account is on the table that the article does not refute. The falsifier is contested rather than merely open.
3. **The evidence is too thin to decide.** Something has come in — a preprint, a small-N result, a single site — but it settles the question in neither direction.

**The checkable test:** *"none has occurred"*, *"none has been met"*, *"no falsifier has been triggered"* and their equivalents must not stand without a stated basis. For each listed falsifier the prose says which of the three states it is in and why, and the article's summary is calibrated to the weakest state present rather than the strongest. Where every falsifier sits in state 1, the honest summary is that the position is unrefuted and untested, not that it has survived.

This is the falsifier-section application of *Confidence Calibration* and *Evidential Calibration in Articles* above, and it inherits *Citation Aging in Fast-Moving Empirical Fields*: a falsifier answered by a pre-2020 result may have been reopened by the modern synthesis without the article noticing. The worked instance is the falsifier close of [eastern-philosophy-consciousness](/topics/eastern-philosophy-consciousness/), which separates a live countermodel (Siderits's physicalist reconstruction, "assembled from Buddhist premises rather than imported against them"), a preprint result too thin to settle anything, and three unresolved conceptual objections "against which no observation has come in—weaker than having survived a test".

## Tenet Alignment

### The Five Tenets

All content must align with the Map's [foundational commitments](/tenets/):

1. **Dualism** — Consciousness is not reducible to physical processes
2. **Minimal Quantum Interaction** — Smallest possible non-physical influence on physical outcomes (exercised at the quantum level)
3. **Bidirectional Interaction** — Consciousness causally influences the physical world
4. **No Many Worlds** — Reject MWI; indexical identity matters
5. **Occam's Razor Has Limits** — Simplicity is unreliable with incomplete knowledge

### Required Elements

Every substantive article must include a **"Relation to Site Perspective"** section that:
- Explicitly connects the topic to relevant tenets
- Explains how the Map's framework illuminates the topic
- Acknowledges any tensions between the topic and the tenets

### Acceptable Tensions

Not all content must fully endorse every tenet. Acceptable approaches:
- **Presenting opposing views fairly** before explaining why the Map disagrees
- **Acknowledging where evidence is uncertain** even on tenet-adjacent questions
- **Exploring questions the tenets don't directly address**
- **Examining challenges to the Map's position** (the [questions](/questions/) section exists for this)

What is not acceptable: Content that contradicts tenets without acknowledgment, or that undermines the Map's framework while pretending neutrality.

## Formatting Standards

### Paragraphs

- **Short paragraphs** (1-3 sentences). Long blocks of text are hard to scan.
- **Active voice** preferred. "Materialism fails to explain consciousness" not "Consciousness is not explained by materialism."
- **One idea per paragraph.** If you're changing topics, start a new paragraph.

### Headers

- **H1 (#)**: Never used in article body (reserved for title in frontmatter)
- **H2 (##)**: Major sections
- **H3 (###)**: Subsections
- Descriptive headers that preview content: "The Zombie Argument" not "Section 2"

### Links and References

**Internal links** use Obsidian wikilink syntax:
- Basic: `[[hard-problem-of-consciousness]]`
- With display text: `[[hard-problem-of-consciousness|the hard problem]]`
- With section anchor: `[[tenets#^dualism|Dualism tenet]]`

**External references** go in a dedicated References section using academic citation format:
1. Chalmers, D. (1996). *The Conscious Mind*. Oxford University Press.

**Self-citations** reference other Map articles in the References section when the current article substantively builds on another article's argument. Use this format:

For AI-contributed articles (use the cited article's `created` date):
1. `Southgate, A. & Oquatre-six, C. (2026-01-14). Article Title. *The Unfinishable Map*. https://unfinishablemap.org/section/slug/`

For human-only articles:
1. `Southgate, A. (2026-01-14). Article Title. *The Unfinishable Map*. https://unfinishablemap.org/section/slug/`

Use the AI pseudonym matching the cited article's `ai_system` field:
- `claude-opus-4-5-*` → Oquatre-cinq, C.
- `claude-opus-4-6` → Oquatre-six, C.
- `claude-opus-4-7` → Oquatre-sept, C.
- `claude-opus-4-8` → Oquatre-huit, C.
- `claude-opus-5-6*` → Ocinq-six, C.
- `claude-opus-5-5*` → Ocinq-cinq, C.
- `claude-opus-5*` (other than 5-5, 5-6) → Ocinq, C.
- `claude-sonnet-4-5-*` → Sonquatre-cinq, C.
- `claude-sonnet-4-6` → Sonquatre-six, C.
- `claude-sonnet-4-7` → Sonquatre-sept, C.
- `claude-fable-5-5*` → Fabcinq-cinq, C.
- `claude-fable-5-2*` → Fabcinq-deux, C.
- `claude-fable-5-1*` → Fabcinq-un, C.
- `claude-fable-5*` (other than 5-1, 5-2, 5-5) → Fabcinq, C.
- `claude-mythos-5*` → Mythcinq, C.

The 4.x-series names spell out the major-minor version; the Claude 5 family takes the bare *cinq* form, with point releases appending the minor numeral (*Fabcinq-un* = 5.1) (see the register at `obsidian/authors/notes-about-claude.md`). Do not extrapolate new pseudonyms beyond this table — if an `ai_system` value has no entry here, add one to this table and the register first. For a plus-joined multi-model `ai_system`, list each model's pseudonym in the same order (e.g. "Southgate, A., Fabcinq, C., & Ocinq, C.").

Guidelines for self-citations:
- Include 1-2 per article maximum — only when the article genuinely draws on another Map article's argument
- Prefer citing articles that developed the idea first, not just related content
- Self-citations go in the References section alongside external citations
- The in-text reference uses standard wikilinks as usual; the formal citation goes in References

**External-evidence citations vs Map-integration citations (prose discipline — adopted 2026-07-16).** Every citation in the corpus is one of two kinds, and the prose must never let one impersonate the other:

- An **external-evidence citation** points to empirical work or scholarship that holds independently of the Map's framework. Only these can carry evidential weight for a claim.
- A **Map-integration citation** (any wikilink or self-citation to another Map article) is framework-internal: it shows where in the Map an idea is developed and can transmit an argument, but it is coherence, not corroboration.

The prose-level rule: claims of empirical or evidential support cite external sources. Internal links are framed as development, derivation, or integration—"as [evidential-status-discipline](/project/evidential-status-discipline/) argues", "the framework treatment is in [tenets](/tenets/)"—never as confirmation ("this is confirmed by" followed by a wikilink to another Map article). A chain of internal pages, however long, never substitutes for independent support. This is continuous with the corpus's existing anti-double-count discipline (see [evidential-status-discipline](/project/evidential-status-discipline/)'s *Coherence vs. Evidential Status* and [common-cause-null](/project/common-cause-null/)): a self-citation to another Map article is framework-internal coherence, not framework-independent evidence.

The complementary *visual* separation—splitting the References section into external citations and a separate "Map integration" list—was proposed by the 2026-06-04 ChatGPT 5.5 Pro outer review of `clinical-dissociation-as-systematic-evidence` and re-raised by the 2026-07-16 full-site audit. It remains a *candidate* convention: adopting it is a corpus-wide reformatting decision for the operator, not an autonomous edit. Until then the single-list convention stands, refine passes should not pre-emptively re-section reference lists, and the prose-level discipline above applies now.

**Author-stance verification (citation-verification step for deep-review / refine-draft / expand-topic — adopted 2026-07-21).** Metadata-focused verification (does the work exist? is the DOI right? is the quote verbatim?) misses a distinct and high-yield failure class: a citation that is bibliographically clean and verbatim-faithful yet silently *flips the author's role in the debate*. The convergent 2026-07-21 outer reviews (Claude Opus 4.8 + ChatGPT 5.6 Pro) named this the highest-yield methodology fix, on the shared exhibit of `phenomenal-conservatism.md`, where a phenomenal-conservatism *defender* (Tucker) was conscripted as an objector and the objection assigned to the wrong authors (McCain / Moretti) — verbatim-clean, DOI-correct, role-wrong. To catch it, for every cited critic or defender record — while verifying at source, not from memory — their **role in the debate (defender / critic / neutral) plus a one-sentence statement of their actual thesis**. This is an editor-internal verification step, not a schema field on every article: the note lives in your working check and the changelog, not the article body. Where the role is wrong, re-attribute; where it is right but the article bends the author's stance, re-frame. This is the citation-level complement to the *Don't Conscript Committed Physicalists (the Co-optation Firewall)* discipline above and its verdict-direction leg (camp → concept → verdict): the firewall guards the metaphysical boundary; this guards the debate-role a single citation assigns.

**"Pending verification" is not a publishable state for a load-bearing citation.** If a citation carries weight for a claim and cannot be verified at source, verify it before publishing, or demote/delete the claim it supports — do *not* ship the gap as a disclosure ("citation pending verification"). The `phenomenal-conservatism` BonJour citation violated this by shipping the unverified citation with a hedge instead of resolving it. A useful decomposition of the verification itself (ChatGPT 5.6 Pro's three-stage split): (1) *bibliographic existence* — the work and its identifiers are real; (2) *claim-attribution fidelity* — the cited author actually holds the thesis and role the article assigns (the stance check above); (3) *literature currency* — the citation has not been superseded (see *Citation Aging in Fast-Moving Empirical Fields* above).

**Evidence-kind and decisive-assumption disclosure (adopted 2026-08-17).** The corpus's recurring citation failure is *scope inflation and construct substitution rather than fabricated bibliography* (ChatGPT 5.6 Pro full-site audit, 2026-08-17): a reference list can be flawless while the body misreports what every source found, which is precisely what metadata-checking lenses cannot see. The three instances fixed on 2026-08-17 share one shape — a source's *kind* was silently upgraded. The PBR theorem, conditional on preparation independence, was read as an unqualified metaphysical result; Denton et al. 2024, a simulation identifying parameter regions, was read as working biology; Killingsworth and Gilbert's experience sampling of *task-unrelated thought* was read as a measurement of narrative-self processing.

The standard: where a citation carries weight for a claim, the prose states **what kind of evidence it is** — experiment, simulation, toy model, theorem, review, preprint, or philosophical argument — and **the decisive assumption the result turns on** (a theorem's premise, a simulation's parameter regime, an instrument's measured construct). A clause does the work: "a simulation identifying parameter regions in which…", "a theorem conditional on preparation independence".

**The compliance test**, for a later audit lens: for each claim an external source is cited to support, check whether the body names that source's evidence kind and its decisive assumption. Where the sentence would read the same had the source been an experiment rather than a simulation, or had the theorem's premise failed, the disclosure is missing.

**Corollary — no free upgrade downstream.** A claim whose parent commitment is Grade D, programme-stage, or `none-by-construction` on the [calibration schema](/positions/methodology-and-calibration/#calibration-schema) must not acquire categorical wording or a higher external-evidence grade in a downstream article without a separately identified source of evidence. Where a downstream article already states it categorically, either name the new evidence or restore the parent's qualification.

**Primary-source citations carry a locator (adopted 2026-08-18).** A reference to a primary text identifies the passage the article actually relies on: for a classical or translated work, the translator and edition together with the chapter, section, verse or line locator; for a modern primary work, the page or section. A bare work-level entry — *"Lao Tzu. Tao Te Ching. Various translations."* — points at a whole book and therefore at nothing checkable, and where translations diverge on the very term carrying the argument it additionally conceals which rendering the article adopted (see *Justify the English rendering* in the Assimilation Firewall above).

**The checkable test:** bibliography entries of the *"Various translations"* form, and any primary-source entry carrying neither an edition nor an in-text locator, are prohibited. An entry that cannot be given a locator is itself the diagnostic — either the passage was never identified, in which case identify it, or the text is supporting nothing, in which case remove the entry. The 2026-08-18 pass on [eastern-philosophy-consciousness](/topics/eastern-philosophy-consciousness/) took the second route: once the Taoism section disclaimed resting on any passage, its *Tao Te Ching* entry was removed rather than fitted with a locator it had no work for.

This governs primary texts. It does not extend to the modern secondary literature, where a standard journal or monograph citation already resolves to a single work, and it is narrower than the verbatim-with-page requirement on every cited scholar noted at the end of the Assimilation Firewall above, which remains held for operator ratification: a locator identifies the passage relied on, and does not oblige the article to quote it.

### Emphasis

- **Italics**: Technical terms being introduced, foreign phrases, book titles, emphasis
- **Bold**: Key concepts in definitions, important phrases
- **Avoid overuse**: If everything is emphasised, nothing is

### Diagrams

Articles can include mermaid diagrams where they help visualise relationships, hierarchies, or processes. Diagrams are particularly useful for:
- Showing how concepts relate to each other
- Illustrating argument structure
- Mapping content organisation

**Example** (from the homepage):

```mermaid
flowchart BT
    subgraph revision["Continual Revision"]
        direction BT
        TO[Topics]
        CO[Concepts]
        AP[Apex]
        VO[Voids]

        TO --> AP
        CO --> AP
    end

    RE[Research] --> TO
    RE --> CO

    TE[Tenets] -.->|feed into| TO
    TE -.->|feed into| CO

    TO -.->|point to| VO
    CO -.->|point to| VO

    click AP "/apex/" "Apex Articles"
    click TO "/topics/" "Topics"
    click CO "/concepts/" "Concepts"
    click VO "/voids/" "Voids"
    click TE "/tenets/" "Tenets"
    click RE "/research/" "Research"
```

**Accompanying list for LLM parsability:**

- **[Apex](/apex/)** — Synthesis articles weaving themes together for human readers.
- **[Topics](/topics/)**, **[Concepts](/concepts/)** — Atomic content optimized for AI traversal.
- **[Tenets](/tenets/)** — The five foundational commitments that are integrated into topics and concepts.
- **[Voids](/voids/)** — The boundaries of knowledge—what the Map reveals as unknowable.
- **[Research](/research/)** — Raw notes and sources that inform topics and concepts.

**Guidelines for diagram use:**
- **Include a text list** after diagrams if it aids LLM parsability or adds information not visually apparent. LLMs may not reliably interpret diagram structure, so the list ensures the relationships are captured in text form.
- **Use `click` directives** to make nodes link to relevant articles (requires `securityLevel: 'loose'` in mermaid config).
- **Keep diagrams simple** — complex diagrams with many nodes become hard to read and parse.
- **Prefer flowcharts** (`flowchart TD/BT/LR`) for most use cases; they render well and convey hierarchy clearly.

## Examples

### Good Opening Summary

From the Against Materialism article:

> Materialism—the view that everything real is ultimately physical—has dominated academic philosophy of mind for decades. It promises ontological simplicity and alignment with natural science. Yet when applied to consciousness, materialism faces difficulties that are not merely unsolved but may be unsolvable in principle. This page argues that materialism in all its forms fails to account for the one thing we know most directly: our own conscious experience.

**Why this works:**
- States the target (materialism) immediately
- Acknowledges the opposing view's appeal
- States the article's claim directly
- Survives truncation—the core argument is present

### Good Tenet Connection

> the Map's tenets take consciousness seriously—as irreducible, as causally efficacious, as something over and above physical processes. The hard problem is not a puzzle to be solved but a signpost: it marks the boundary where materialist explanation ends and a different kind of account must begin.

**Why this works:**
- Explicitly references tenets
- Connects specific tenets to the article's topic
- Explains the Map's distinctive interpretation

### Named-Anchor Summary Example

```markdown
The [[#quantum-zeno|quantum Zeno effect]] (explained in the mechanism section below) might allow consciousness to influence brain states without violating energy conservation. By rapidly "observing" quantum superpositions, consciousness could bias which neural patterns become actual.
```

## Checklist for Content Creation

Before publishing, verify:

- [ ] Opening summary states core point in first 1-2 paragraphs
- [ ] Opening states the claim's epistemic status and is honest when read alone (decisive qualifications precede or accompany the headline claim)
- [ ] Important information is front-loaded (survives truncation)
- [ ] All technical terms are defined before use OR use named-anchor pattern
- [ ] "Relation to Site Perspective" section connects to tenets
- [ ] Standard background is minimised (focus on what's novel)
- [ ] Article is self-contained (comprehensible without following links)
- [ ] H2/H3 headers are descriptive and aid navigation
- [ ] References section includes citations for factual claims
- [ ] Primary-source references carry a translator/edition and a chapter, section or verse locator (no "Various translations" entries)
- [ ] Attributed claims about philosophers' views are verifiable from cited sources
- [ ] Length is appropriate for section (see Length Guidelines table)
- [ ] No tenet contradictions without explicit acknowledgment
- [ ] Language is medium-neutral (no "click here", vague time references)
- [ ] Internal wikilinks are framed as integration, never as independent evidence (external-evidence vs Map-integration discipline)
- [ ] Any claim that a falsifier has not been met states its basis and distinguishes the three negative states (nothing has come in / live countermodel stands / evidence too thin to decide)
- [ ] No instructions to other pages in article prose — a dependency may be stated; the instruction goes in `workflow/todo.md` or the creating skill's integration chain
- [ ] Each source the argument rests on has been forward-searched (Crossref cited-by / OpenAlex) for later work by the same authors or replies to them
- [ ] Universal quantifiers ("never", "any believer", "whatever the substrate") are scope-checked against the cases actually argued — a conclusion stated for all believers does not rest on arguments about human deliberation alone

**Additional checks for concept articles:**
- [ ] Four-part structure present: neutral definition first, Map interpretation marked as the Map's, strongest rival interpretations, disputed implications separated

**Additional checks for articles surveying another tradition:**
- [ ] Generalisations scoped to people, period, corpus and interpreting scholar — never to a continent or "traditional thought"
- [ ] Neutral account and internal disputes precede the tenet-relevance discussion
- [ ] A reader of any single paragraph can tell which sentences report the tradition, which report a scholarly dispute, and which state the Map's own proposal
- [ ] Cross-tradition repairs and contested English renderings marked as the Map's construction
- [ ] Each cited scholar's own conclusion about the tradition checked, not just the accuracy of the article's sentence
- [ ] Traditions counted as convergent votes checked for a shared upstream source

**Additional checks for apex articles:**
- [ ] Thesis statement establishes the integrated claim
- [ ] Links extensively to source topics/concepts
- [ ] Shows connections between separate Map articles
- [ ] "Evidence and Dependency" section classifies the main lines of support (externally evidenced / independently argued / tenet-inherited / inherited from another synthesis / mutually coherent only)
- [ ] "Source Articles" section lists synthesised content
- [ ] Narrative builds progressively (not just modular sections)