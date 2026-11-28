---
ai_contribution: 100
ai_generated_date: 2026-11-28
ai_modified: 2026-11-28 17:00:50+00:00
ai_system: claude-opus-5-5
author: null
concepts:
- '[[experiential-alignment]]'
- '[[sentientism]]'
- '[[consciousness-value-connection]]'
created: 2026-11-28
date: &id001 2026-11-28
description: Procedural and pluralistic alignment swap moral truth for legitimacy
  as the target, but their own authors concede they relocate who counts, what is reasonable
  and what may not be traded. Fold.
draft: false
harvest_date: 2026-11-28
harvest_source: outer-review-2026-11-28-chatgpt-5-6-sol-pro
human_modified: null
last_curated: null
lastmod: 2026-11-28 17:00:50+00:00
modified: *id001
recommended_action: fold
related_articles:
- '[[tenets]]'
- '[[reviews/outer-review-2026-11-28-chatgpt-5-6-sol-pro]]'
- '[[reviews/outer-review-2026-11-28-gemini-4-neon]]'
- '[[reviews/outer-review-synthesis-2026-11-28]]'
target_section: topics
target_slug: alignment-in-objective-experiential-terms
title: 'Research Notes - Pluralistic and Procedural Alignment: Choosing AI''s Normative
  Target Without Discovering a Hidden Human Purpose'
topics:
- '[[purpose-and-alignment]]'
- '[[alignment-in-objective-experiential-terms]]'
- '[[claude-constitution-consciousness-uncertainty]]'
---

# Research: Pluralistic and Procedural Alignment

**Date**: 2026-11-28
**Search queries used**: arXiv API id lookups (12 papers; URLs in Key Sources); arXiv title search "fair treatment of claims"; Crossref and OpenAlex DOI lookups; the PMLR v235 index; the Anthropic constitution and CCAI pages.

**Verdict**: `recommended_action: fold`. Topics and concepts are both at cap (370/370, `count_section_files`, 16:44Z). The subject fits best as the missing rival on the page that argues for an *objective* target: [alignment-in-objective-experiential-terms](/topics/alignment-in-objective-experiential-terms/) (2,995/4,000). [purpose-and-alignment](/topics/purpose-and-alignment/) gets a zero-word link. The fold plan is at the end.

## Executive Summary

Procedural and pluralistic approaches change the question. The question stops being *what is the true good?* and becomes *what can be justified to, or endorsed by, those affected?* Gabriel (2020) says the challenge "is not to identify 'true' moral principles for AI" but to find "fair principles for alignment that receive reflective endorsement". That is this literature's strongest pressure on the Map. Even a known human purpose would leave a legitimacy question, and Gabriel warns that encoding "the true morality" risks "domination". The Map's *objective* experiential target is the kind of target he means.

Does procedure dissolve the unknown-purpose problem or relocate it? **It relocates, by its authors' own admissions.** Every framework examined needs three inputs it does not generate:

- (i) a membership rule;
- (ii) a domain restriction (what counts as "reasonable", and which top-down limits apply);
- (iii) a rule for turning inputs into a target.

The admissions are explicit:

- Bai et al. (2022) chose their principles "in a fairly ad hoc and iterative way".
- Conitzer et al. (2024): "one must still decide who has input on the constitution".
- Sorensen et al. (2024): "who is the target distribution?"
- The Collective Constitutional AI team reported "a large number of subjective judgment calls".
- Gabriel (2020) concedes "the prospect of regress".

Relocation is still progress, though. Procedure buys legitimacy and resistance to domination, which no discovery of purpose could supply.

Deliberative alignment (Guan et al. 2024) and rule-based rewards (Mu et al. 2024) are *specification-adherence* methods, not target-selection ones. They count against preferentism, because their normative input is text rather than choices, but they say nothing about whose spec.

The Map's experiential-welfare constraint fits best as a **boundary condition on a legitimate procedure**, not as the whole target. The Map's own framework already leaves its targets to "human authority", so it inherits the who-decides question. Its legitimacy does not need dualism. Tenet links are graded *compatible* at most.

## What Is Already on the Map

`topics/purpose-and-alignment` (911201f1) cites Bai 2022, Sorensen 2024 and Gabriel & Keeling 2025, and quotes the 2026 constitution in its L53 paragraph. New ground here:

- deliberative alignment and rule-based rewards;
- collective constitution-setting;
- Conitzer et al.;
- Gabriel 2020, the lineage of the reviewer's formula;
- the constitution's metaethical nesting;
- the relocation question.

Corpus grep at 16:4xZ: "Collective Constitutional" 0; "deliberative alignment" only as a Schoen et al. 2025 reference.

## Key Sources

Tags: **[V-raw]** = quotations grepped in whitespace-collapsed full text; **[V-abs]** = abstract only.

### Gabriel (2020), "Artificial Intelligence, Values, and Alignment" [V-raw]
- **URL**: https://doi.org/10.1007/s11023-020-09539-2. *Minds and Machines* 30(3), 411–437 (Crossref). Full text from arXiv:2001.09768.
- **Key points**:
  - Abstract: "the central challenge for theorists is not to identify ‘true’ moral principles for AI; rather, it is to identify fair principles for alignment that receive reflective endorsement despite widespread variation in people’s moral beliefs."
  - "For powerful technologies, this quest to encode the true morality could ultimately lead to forms of domination."
  - Interest/well-being "seems to represent a second rough boundary condition for its acceptable development and use, alongside safety requirements. Nonetheless, this picture of AI alignment is incomplete." (A footnote interrupts the sentence in the PDF.)
  - Membership: "we need principles for deciding whose interests or needs count for the purpose of AI alignment". He asks whether "the interests of nonhuman animals and other forms of sentient life count as well".
  - Three routes: §4.2 human rights and overlapping consensus, §4.3 the veil of ignorance, §4.4 social choice.
  - Endorsement makes principles "binding in a way they would not otherwise be".
  - §4.4 concedes "the prospect of regress", answered by hope: "a democratic discourse could potentially be used to evaluate the strengths and weaknesses of different proposals".
- **Caution**: his well-being is "multifaceted" and capability-based (Sen, Nussbaum), not phenomenal.

### Gabriel & Keeling (2025), "A matter of principle? AI alignment as the fair treatment of claims" [V-abs]
- **URL**: https://doi.org/10.1007/s11098-025-02300-4. *Philosophical Studies* 182(7), 1951–1973.
- **Key points** (OpenAlex abstract):
  - Intention-alignment and "helpful, honest and harmless" are "incomplete", and their justification is "of the wrong kind".
  - Principles "that are the product of these processes are the appropriate target for alignment".
  - The account can meet "the necessary standard of public justification".
- **NOT REACHED**: the full text (Springer redirects automated clients to a login host). Attribute nothing beyond the abstract.

### Sorensen et al. (2024), "Position: A Roadmap to Pluralistic Alignment" [V-raw]
- **URL**: https://arxiv.org/abs/2402.05070.
- **Venue verified**: *Proceedings of the 41st ICML*, PMLR 235:46280–46302 (PMLR index and PDF footer).
- **CORRECTION**: the todo addendum's "arXiv-only" is wrong, and `purpose-and-alignment` ref 11 is incomplete.
- **Authors** (12): Sorensen, Moore, Fisher, Gordon, Mireshghallah, Rytting, Ye, Jiang, Lu, Dziri, Althoff, Choi.
- **Key points**:
  - Three pluralisms: Overton, steerable and distributional.
  - A "Reasonable Answer" has "suggestive, but inconclusive, evidence", or is "one with which significant swaths of the population would agree. Additional top-down restrictions (e.g., safety) may apply."
  - Each limitations section concedes an exogenous input:
    - Overton: "If a reasonable answer is determined by a set of expert annotators, it may be difficult to scale."
    - Steerable: "Steerable pluralism requires deciding which attributes are acceptable to steer the model."
    - Distributional: "In creation of a general LLM, like ChatGPT, who is the target distribution?"

### Conitzer et al. (2024), "Position: Social Choice Should Guide AI Alignment in Dealing with Diverse Human Feedback" [V-raw]
- **URL**: https://arxiv.org/abs/2404.10271.
- **Venue verified**: *Proceedings of the 41st ICML*, PMLR 235:9346–9360. This resolves the Gemini-leg addendum's "venue not verified". Twelve authors, Russell among them.
- **Key points**:
  - "Which humans are asked to judge outputs? What criteria do they use? How are their judgments combined? And how do their expressed judgments relate to their actual preferences?"
  - On constitutions: "However, one must still decide who has input on the constitution and how it is constructed."
  - Membership is assumed: "Let us assume a stakeholder population". Footnote 2: "small children and non-human animals, whose preferences we cannot easily elicit might need to be represented by dedicated others."
- **Fidelity warning**: they render Bai as "in a fairly ad-hoc way [. . . ] for research purposes", which is not Bai's wording. Quote Bai directly.

### Bai et al. (2022), "Constitutional AI: Harmlessness from AI Feedback" [V-raw]
- **URL**: https://arxiv.org/abs/2212.08073 (arXiv only).
- **Key points**:
  - "The only human oversight is provided through a list of rules or principles" (abstract).
  - Footnote 2: "These principles were chosen in a fairly ad hoc and iterative way for research purposes. In the future, we believe such principles should be redeveloped and refined by a larger set of stakeholders".

### Huang et al. (2024), "Collective Constitutional AI" (FAccT); Anthropic (2023) post [V-raw]
- **URL**: https://doi.org/10.1145/3630106.3658979 (FAccT '24, 1395–1417; arXiv:2406.07814).
- **Authors**: Huang, Siddarth, Lovitt, Liao, Durmus, Tamkin and Ganguli, of Anthropic and the Collective Intelligence Project.
- **Post**: https://www.anthropic.com/research/collective-constitutional-ai-aligning-a-language-model-with-public-input, "Published Oct 17, 2023". The `/news/` URL redirects here.
- **Key points**:
  - "1002 participants contributed 1127 statements and cast 38,252 votes". The post says "~1,000 Americans".
  - "roughly 50% overlap in concepts" with Anthropic's own constitution.
  - "We made several subjective decisions in translating free-text statements into formatted principles". "We did not weigh statements differently even though some principles are likely to be more important to people than others."
  - "We do not take lightly the responsibility of potentially invoking democratic legitimacy".
  - The post: "The process of training a language model to abide by qualitative public opinions involves a large number of subjective judgment calls."
- **Attribution**: Conitzer et al. cite the post as "Ganguli, D. et al.". Cite Huang et al. 2024 for the paper.

### Guan et al. (2024), "Deliberative Alignment" [V-raw]
- **URL**: https://arxiv.org/abs/2412.16339 (arXiv only, OpenAI).
- **Key points**:
  - The method "directly teaches the model safety specifications" and trains it to reason over them.
  - The specs "are based in part on OpenAI's published model spec".
  - It is content-neutral: training "helps us build the skills for aligning with any policy requirements" (§6).

### Mu et al. (2024), "Rule Based Rewards for Language Model Safety" [V-raw]
- **URL**: https://arxiv.org/abs/2411.01111. The arXiv comment says "Accepted at Neurips 2024"; the proceedings page was not checked.
- **Key points**:
  - It starts "given a content and behavior policy".
  - It suits behaviours "clearly separated into explicit, easy-to-judge propositions and rules" (§7.2).
  - Moving feedback to LLMs "reduces the level of human supervision".

### Anthropic (2026), *Claude's Constitution* [V-raw]
- **URL**: https://www.anthropic.com/constitution (fetched 2026-11-28).
- **Key points**:
  - **Nesting**: Claude should be good according to a "true, universal ethics" if there is one. Failing that, a privileged "basin of consensus" from "the endorsed growth and extrapolation of humanity's different moral traditions". Failing both, "the broad ideals expressed in this document".
  - **Non-neutrality**: "We recognize that this intention is not fully neutral across different ethical and philosophical positions."
  - **Priorities**: "holistic rather than strict".
  - **Welfare is weighed**, never a hard constraint. It sits in helpfulness ("giving appropriate weight to the long-term flourishing of the user") and in listed values ("Individual wellbeing"; "Welfare of animals and of all sentient beings").
  - **Hard constraints** restrict actions and "are not broader goals that Claude should otherwise promote". The Map's suffering floor, an outcome constraint, is stronger in form than anything in the deployed constitution.

### Secondary [V-abs]
- Mishra (2023), arXiv:2310.16048: "no unique voting protocol to universally align AI systems using RLHF through democratic processes".
- Ge et al. (2024), arXiv:2405.14758 (venue unverified): Bradley-Terry-Luce and its generalisations "fail to meet basic axioms".
- Feffer, Heidari & Lipton (2023), arXiv:2305.17319 (the arXiv comment says AAAI 2023; unverified): under strategic reporting, when a pure-strategy equilibrium exists, "the majority group prevails 100% of the time".
- Klingefjord, Lowe & Edelman (2024), arXiv:2404.10636: Moral Graph Elicitation (500 Americans) aims at the "wisest" values, not aggregates.
- Kirk et al. (2024), PRISM, arXiv:2404.16019 (NeurIPS 2024 Datasets and Benchmarks): 1,500 participants in 75 countries.

## Major Positions

- **Procedural legitimacy** (Gabriel 2020; Gabriel & Keeling 2025). The target is what fair procedures yield, justified to those affected. This is the sharpest challenge to [alignment-in-objective-experiential-terms](/topics/alignment-in-objective-experiential-terms/). Its "Objectivity Without Universality" section (L100–108) concedes there is no single recipe, but not *who may install* the objective ingredients.
- **Pluralistic alignment** (Sorensen et al.). One system should serve diverse values. Each mode is bounded by a non-pluralistic standard, and its "top-down restrictions" slot is where an experiential floor would go.
- **Social-choice alignment** (Conitzer et al.; Mishra; Ge et al.; Feffer et al.). Aggregation is a social-choice problem. It is content-neutral and assumes its population. A per-individual floor is a non-aggregation side-condition. Rawlsian separateness of persons supplies it without [haecceity](/concepts/haecceity/).
- **Collective constitution-setting** (Huang et al.; Klingefjord et al.). The public, not only developers, writes the principles. This is the cleanest evidence of relocation.
- **Specification adherence** (Bai; Guan; Mu). Train to follow written principles. This counts against preferentism, but these methods are silent on target selection.
- **Layered** (Anthropic 2026). Discovery, then consensus, then authored ideals, conceded to be non-neutral. This is close to the Map's own structure: a value thesis, plus constraints, plus human-authority governance ([experiential-alignment](/concepts/experiential-alignment/) L135).

## Key Debates

### Dissolve or relocate?
- **Bypass**: the procedural theorist never needed human purpose. Endorsement makes principles "binding", which no discovery of purpose would do.
- **Map exposure**: `purpose-and-alignment` already narrows its own claim ("Only the third must be settled to build a system"). Its "Epistemic humility" implication still places the deficit in ignorance of purpose, where procedural theorists place it in legitimacy.
- **Relocation**: every procedure needs (i)–(iii), and each source says so. Gabriel's regress answer is a hope ("could potentially"). The formal results show that the choice of aggregation rule is itself normative.
- **Assessment**: The problem is relocated and changed in kind, from truth to legitimacy, and the substantive residue shrinks to (i)–(iii). Consultation does not manufacture moral truth, but its proponents do not claim it does. The reviewer's formula (ChatGPT leg L351: "whose interests count, what evidence represents those interests and what constraints must not be traded away") matches (i)–(iii) closely and survives the test. Its lineage is Gabriel 2020.

### Where does the experiential-welfare constraint sit?
1. **As a domain restriction**: this is Gabriel's "rough boundary condition" and Sorensen's "top-down restrictions", and it is the best fit. Its legitimacy can come from overlapping consensus, physicalist doctrines included. Phenomenal realism, if true, adds a reason for non-tradeability. It does not add a mandate to impose.
2. **As a membership rule**: experience fixes who counts, answering Gabriel's sentient-life question and Conitzer's footnote 2. That is [sentientism](/concepts/sentientism/), which physicalists hold too, so it does not discriminate.
3. **As an evidence channel**: experiential evidence is distinct from stated judgments. But `purpose-and-alignment` concedes it "arrives through the same report and behaviour channels".
4. **Not as the whole target**: that is the move the domination argument targets.

**Map-internal finding**: [experiential-alignment](/concepts/experiential-alignment/) L135 ("Experiential targets are set by humans informed by AI analysis") names no procedure or membership rule. It relocates exactly as the procedural frameworks do. That page also targets "human conscious experiences" only, while the constitution names "all sentient beings". These are leads only, with no fold (the page has 10 words of headroom).

## Historical Timeline

| Year | Event | Significance |
|------|-------|--------------|
| 2020 | Gabriel, *Minds and Machines* | Fair over true principles; regress conceded |
| 2022 | Bai et al., Constitutional AI | Principles replace harm labels, chosen "ad hoc" |
| 2023 | Anthropic and CIP collective constitution (17 Oct) | About 1,000 Americans draft principles |
| 2023 | Mishra; Feffer et al. | Formal limits of democratic aggregation |
| 2024 | Sorensen et al.; Conitzer et al. (ICML) | Pluralism formalised; social choice proposed |
| 2024 | Huang et al. (FAccT); Klingefjord et al.; PRISM | Participatory target-setting trials |
| 2024 | Mu et al.; Guan et al. | Spec-adherence methods |
| 2025 | Gabriel & Keeling | Fair-process account; public justification |
| 2026 | *Claude's Constitution* (21 Jan) | Nested metaethics; non-neutrality conceded |

## Relation to the Tenets (compatible at most)

- **Dualism**: nothing here supports it or requires denying it. If phenomenal realism holds, it supplies a *reason* for the floor's non-tradeability. That makes it compatible, not supportive.
- **Tenets 2 and 3**: no contact.
- **No Many Worlds**: no link. Do not ground the floor in haecceity. The open P3 at todo L5565 is removing claims that No Many Worlds grounds value, including on the host's L120.
- **Occam's Razor Has Limits**: this binds both sides (`tenets.md` L145: "The discipline is symmetric"). Procedural thinness cannot be dismissed as mere parsimony, and the Map's thick commitments are not struck down by it. Neither side wins on simplicity.

## Potential Article Angles (fold, not article)

1. Fold A on [alignment-in-objective-experiential-terms](/topics/alignment-in-objective-experiential-terms/):
   - procedural legitimacy as the rival to an objective target;
   - relocation of (i)–(iii);
   - the floor as a boundary condition;
   - the concession that legitimacy does not need dualism.
2. Fold B on [purpose-and-alignment](/topics/purpose-and-alignment/): a zero-word link to Fold A.

Follow `obsidian/project/writing-style.md`.

## Fold Plan (for the driver)

**Measured 16:44Z by `analyze_length` (headroom = hard − 1 − count)**:

| Page | Count / hard | Disposition |
|---|---|---|
| `topics/alignment-in-objective-experiential-terms` | 2,995 / 4,000 (995 after the L5565 P3's +9) | **Fold A** |
| `topics/purpose-and-alignment` | 3,418 / 4,000; BUDGET RULE ≤ 3,477, about 40 reserved for the MWI and Tallis P3s | Fold B, 0 words |
| `topics/claude-constitution-consciousness-uncertainty` | 3,514 / 4,000; about half the 485 is claimed by the system-card P3 (todo L6533) | Not recommended (moral-status subject) |
| `topics/dualism-as-ai-risk-mitigation` | 3,839 / 4,000; 160, budgeted (todo L5177) | No |
| `concepts/experiential-alignment` | 3,489 / 3,500 | Finding only |
| `topics/ai-moral-agency-and-the-responsibility-gap-under-dualism`, `topics/thoughtful-local-friendliness-and-the-artificial-friend` | 3,030 and 3,213 / 4,000 | Off-subject |
| `topics/ethics-of-possible-ai-consciousness`, `apex/ai-as-introspection-control` | 4,449 / 4,000; 4,986 / 5,000 | No |

### Fold A (main): `topics/alignment-in-objective-experiential-terms`
- **Anchor**: insert a new section after the paragraph `The experiential alignment framework's diversity maintenance principle reflects this: preserving experiential variety recognises that objective values can be realised in multiple configurations.` (count 1 at 16:5xZ) and before `## Relation to Site Perspective`. The new heading was count 0.
- **Text**: 360 words by `count_words`. All 11 quotations were script-verified against the raw sources. It is fenced so the wikilink is not rendered here; paste it as prose.

```
## Objectivity and Legitimate Procedure

A rival programme holds that alignment needs no objective target. Gabriel (2020) argues that the central challenge "is not to identify 'true' moral principles for AI" but "to identify fair principles for alignment that receive reflective endorsement despite widespread variation in people's moral beliefs", and warns that for powerful technologies "this quest to encode the true morality could ultimately lead to forms of domination". Gabriel and Keeling (2025) make the principles that fair processes produce the target of alignment; pluralistic alignment (Sorensen et al. 2024) and social choice (Conitzer et al. 2024) ask how one system can serve, or aggregate, divergent inputs. The objection meets this page's thesis squarely: that agony is bad, if true, does not settle who may write that fact into a system that governs others.

By its own authors' accounts, procedure relocates the substantive questions rather than dissolving them. Overton pluralism needs a standard of "reasonable" answers, to which "additional top-down restrictions (e.g., safety) may apply"; distributional pluralism needs a target population. With a constitution, "one must still decide who has input on the constitution and how it is constructed" (Conitzer et al. 2024). Anthropic's trial in which about 1,000 Americans drafted a constitution reported "a large number of subjective judgment calls" (Anthropic 2023). Gabriel concedes that voting on principles raises "the prospect of regress", and answers it by proposing democratic discourse, not by removing it. Anthropic's 2026 constitution nests the routes instead of choosing one: a "true, universal ethics" if there is one, failing that a privileged "basin of consensus", failing both its own stated ideals.

That locates the experiential case. Gabriel suggests that not acting against human interests "seems to represent a second rough boundary condition", alongside safety, and the suffering floor fits there, as a boundary on legitimate procedure. The framework's [[experiential-alignment#governance-requirements|governance requirements]] already leave its targets to human authority, so it inherits the question of whose. The concession runs the other way as well. The floor's legitimacy does not need dualism, since freedom from extreme suffering can be endorsed from physicalist premises too; what phenomenal realism would add is a reason not to trade the floor away.
```

- **References** (+124; the page numbers in citation order, so append as 7–12):
  - `7. Gabriel, I. (2020). "Artificial Intelligence, Values, and Alignment." *Minds and Machines*, 30(3), 411–437. https://doi.org/10.1007/s11023-020-09539-2`
  - `8. Gabriel, I. & Keeling, G. (2025). "A matter of principle? AI alignment as the fair treatment of claims." *Philosophical Studies*, 182(7), 1951–1973. https://doi.org/10.1007/s11098-025-02300-4`
  - `9. Sorensen, T., Moore, J., Fisher, J., et al. (2024). "Position: A Roadmap to Pluralistic Alignment." *Proceedings of the 41st International Conference on Machine Learning*, PMLR 235, 46280–46302. arXiv:2402.05070.`
  - `10. Conitzer, V., Freedman, R., Heitzig, J., et al. (2024). "Position: Social Choice Should Guide AI Alignment in Dealing with Diverse Human Feedback." *Proceedings of the 41st International Conference on Machine Learning*, PMLR 235, 9346–9360. arXiv:2404.10271.`
  - `11. Anthropic. (2023, October 17). *Collective Constitutional AI: Aligning a Language Model with Public Input*. https://www.anthropic.com/research/collective-constitutional-ai-aligning-a-language-model-with-public-input`
  - `12. Anthropic. (2026, January 21). *Claude's Constitution*. https://www.anthropic.com/constitution`
- **Total**: +484, giving 3,479, or 3,488 with the L5565 P3. The page crosses the soft 3,000, which has no consequence.
- **Fallback A-short** (about 330): drop the Overton sentence, the constitution-nesting sentence and ref 12.
- **Coexistence**: the L5565 P3 owns L120. Fold A adds no Tenet 4 sentence and leaves "Relation to Site Perspective" alone. The mind-arena P3 (todo L3719) names this page for an "uncomputable" gloss, but `grep -ci uncomputable` = 0 here.

### Fold B: `topics/purpose-and-alignment` L53, 0 words
- **CHECK (order-independent)**: apply only if `grep -cF "## Objectivity and Legitimate Procedure"` on the Fold A host returns 1. Otherwise skip, and say so.
- OLD (count 1): `Each rests on some normative account of whose interests count, and no target`
- NEW: `Each rests on [[alignment-in-objective-experiential-terms#objectivity-and-legitimate-procedure|some normative account of whose interests count]], and no target` (13 → 13).
- **Optional, under the BUDGET RULE** (re-measure first; the MWI and Tallis P3s have priority):
  - B1 (+5, a correctness fix): ref 11 becomes `Sorensen, T. et al. (2024). "Position: A Roadmap to Pluralistic Alignment." *ICML 2024*, PMLR 235. arXiv:2402.05070.`
  - B2 (+7): add a References entry for the constitution quoted at L53, `Anthropic. (2026, January 21). *Claude's Constitution*. https://www.anthropic.com/constitution`.
- **Coexistence**: no open task owns L53. Do not touch L91, L115, L145 or the MWI paragraph (todo L3699, L2198, L3789).

### C (finding, no fold): `concepts/experiential-alignment` L135
"Human authority" names no procedure or membership rule. The page has 10 words of headroom. A possible +1 rewording: "Experiential targets are set by accountable human procedures informed by AI analysis, not by AI optimization." The human-only scope is a second lead. Both are left to the driver; neither is minted here.

### Writer guards (copy into every brief)
- Quote Bai from Bai (footnote 2), never through Conitzer's "ad-hoc way [. . . ]".
- Deliberative alignment and RBR implement a given spec. Never present them as procedural or legitimacy approaches.
- The constitution has no welfare floor and no welfare hard constraint. Wellbeing is weighed.
- Do not attribute an experiential floor to Gabriel. His well-being is capability-based and his wording is hedged ("seems to represent").
- Gabriel & Keeling: abstract only.
- Write "about 1,000 Americans". Researchers, not participants, mapped 1127 statements into principles.
- No haecceity or No Many Worlds grounding. No "supports dualism". No "load-bearing". No "This is not X. It is Y."
- Set `ai_modified` from `date -u`. Append the executing model to `ai_system` only if it is absent anywhere in the string.

## Gaps in Research

- **NOT REACHED**: the Gabriel & Keeling full text (login redirect). Their account of claims, membership and side-constraints is unknown.
- **Venues unverified**: Ge et al.; Feffer et al.; Mu et al. (arXiv comment only).
- **Gabriel 2020**: section locators only, no page numbers.
- **Not surveyed**: OpenAI's Democratic Inputs grants, the Model Spec, and debate and scalable oversight.
- No procedural theorist was found arguing for a *phenomenal* welfare floor. The placement above is the Map's own proposal.

## Citations

- Anthropic. (2023, October 17). *Collective Constitutional AI: Aligning a Language Model with Public Input*. https://www.anthropic.com/research/collective-constitutional-ai-aligning-a-language-model-with-public-input
- Anthropic. (2026, January 21). *Claude's Constitution*. https://www.anthropic.com/constitution
- Bai, Y. et al. (2022). Constitutional AI: Harmlessness from AI Feedback. arXiv:2212.08073.
- Conitzer, V. et al. (2024). Position: Social Choice Should Guide AI Alignment in Dealing with Diverse Human Feedback. *Proc. 41st ICML*, PMLR 235, 9346–9360.
- Feffer, M., Heidari, H., & Lipton, Z. C. (2023). Moral Machine or Tyranny of the Majority? arXiv:2305.17319.
- Gabriel, I. (2020). Artificial Intelligence, Values, and Alignment. *Minds and Machines*, 30(3), 411–437. https://doi.org/10.1007/s11023-020-09539-2
- Gabriel, I., & Keeling, G. (2025). A matter of principle? AI alignment as the fair treatment of claims. *Philosophical Studies*, 182(7), 1951–1973. https://doi.org/10.1007/s11098-025-02300-4
- Ge, L. et al. (2024). Axioms for AI Alignment from Human Feedback. arXiv:2405.14758.
- Guan, M. Y. et al. (2024). Deliberative Alignment: Reasoning Enables Safer Language Models. arXiv:2412.16339.
- Huang, S. et al. (2024). Collective Constitutional AI: Aligning a Language Model with Public Input. *FAccT '24*, 1395–1417. https://doi.org/10.1145/3630106.3658979
- Kirk, H. R. et al. (2024). The PRISM Alignment Dataset. NeurIPS 2024 Datasets and Benchmarks. arXiv:2404.16019.
- Klingefjord, O., Lowe, R., & Edelman, J. (2024). What are human values, and how do we align AI to them? arXiv:2404.10636.
- Mishra, A. (2023). AI Alignment and Social Choice: Fundamental Limitations and Policy Implications. arXiv:2310.16048.
- Mu, T. et al. (2024). Rule Based Rewards for Language Model Safety. arXiv:2411.01111.
- Sorensen, T. et al. (2024). Position: A Roadmap to Pluralistic Alignment. *Proc. 41st ICML*, PMLR 235, 46280–46302.