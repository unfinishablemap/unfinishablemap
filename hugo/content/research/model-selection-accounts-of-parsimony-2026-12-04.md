---
ai_contribution: 100
ai_generated_date: 2026-12-04
ai_modified: 2026-12-04 11:35:57+00:00
ai_system: claude-opus-5-5
author: null
concepts:
- '[[parsimony-epistemology]]'
- '[[epiphenomenalism]]'
- '[[interactionist-dualism]]'
- '[[psychophysical-laws]]'
created: 2026-12-04
date: &id001 2026-12-04
description: 'AIC, Bayesian Occam factors and Sober''s 2015 model-selection verdict
  on the mind/body problem: what their guarantees assume, what survives an incomplete
  candidate set, and how this binds both sides. Fold, +247.'
draft: false
human_modified: null
last_curated: null
last_deep_review: null
lastmod: 2026-12-04 11:35:57+00:00
modified: *id001
recommended_action: fold
related_articles:
- '[[epistemological-limits-of-occams-razor]]'
- '[[epistemological-limits-occams-razor]]'
- '[[tenets]]'
- '[[evidential-status-discipline]]'
- '[[inventory-blindness]]'
target_section: concepts
target_slug: parsimony-epistemology
title: Research Notes - Model-Selection Accounts of Parsimony and Incomplete Candidate
  Spaces
topics:
- '[[parsimony-case-for-interactionist-dualism]]'
- '[[duhem-quine-underdetermination-consciousness]]'
---

# Research: Model-Selection Accounts of Parsimony and Incomplete Candidate Spaces

**Date**: 2026-12-04
**Search queries used**: WebSearch ×6: Jefferys & Berger 1992 PDF; Rasmussen & Ghahramani NIPS 2000; Forster & Sober 1994 PDF; *Ockham's Razors* reviews and the "two parsimony paradigms"; Sober on the mind/body identity theory (two queries); Huemer's four accounts. Crossref REST for 25 DOIs, plus bibliographic queries for Akaike 1973, Gull 1988 and Sober's parsimony papers. OpenAlex for abstracts. Full texts: the CMU-hosted JSTOR scan of Forster & Sober 1994 and the author-posted Sober 2002 and Kelly 2007 page proofs; the Caltech scan of MacKay 1992; MacKay's own 2003 book PDF; a JSTOR scan of Jefferys & Berger 1992; the NeurIPS PDF of Rasmussen & Ghahramani; arXiv v3 of Yao et al.; and the archive.org text of Sober 2015. Reviews of Sober 2015: Steel (NDPR 2016), Velasco (*Mind* 2018) and Baumgartner (author PDF).

**Retrieval key**: **[F]** full text read, and every quoted span grep-verified this run against the raw text after whitespace, curly-quote and line-break-hyphen normalisation. Where an OCR scan dropped spaces, the match was made with all whitespace removed. Two negative-control strings returned MISS against the Sober 2015 text. **[A]** publisher abstract only (Crossref or OpenAlex). **[M]** metadata only. **[2nd]** second-hand, with the source named.

**Page-number method for Sober 2015 (archive.org djvu text).** The test against the printed contents shows that even-page numbers precede their page's text, while odd-page numbers follow it; odd pages open with a section running head. The rule puts the section headings "The mind/body problem" on p. 253 and "The causal efficacy of the mental" on p. 260, which matches the printed contents. It also reproduces three page citations made independently by reviewers: p. 141 (Steel; Baumgartner) and p. 71 (Velasco).

## Verdict (read first)

**1. `fold`. The primary host is [parsimony-epistemology](/concepts/parsimony-epistemology/), at +247 words measured with `count_words`, and there is no new page.** By `count_section_files` at 11:09Z, topics and concepts both stand at 370/370. The subject is clearly worth covering, for three reasons. Model selection is parsimony's strongest form, and the corpus has 0 hits for "Forster", "Akaike" and "Occam factor". The corpus states a claim the literature contradicts: [parsimony-epistemology](/concepts/parsimony-epistemology/) L70 says the consciousness debate "generates no differential third-person predictions to fit". And one witness the corpus relies on has published the opposite verdict on this exact case (point 2).

**2. Headline finding: Sober sides with Smart.** In *Ockham's Razors* (2015, pp. 253–260), Sober applies the AIC paradigm to the mind/body problem. He models dualism as leaving the pain/c-fibre association free and concludes: "The model selection analysis I have described leads me to side with Smart" (p. 260). The corpus recruits Sober only for the general thesis that parsimony lacks a global justification. Four live loci frame him as support for the anti-parsimony side of this debate; they are listed under Side Findings. Sober also concedes the Map's narrower point, that property-counting is "disconnected" from both parsimony paradigms (p. 254).

**3. The task's question gets a conditional answer.** Yes, the guarantees are relative to a stated candidate family, to new data drawn like the old, to regularity conditions and to large samples. They do not simply "fail" when the candidate space is incomplete. What survives is a comparative, predictive guarantee: methods built for the M-open case, such as cross-validation and stacking, are designed for it. What lapses is threefold:
- AIC's formal unbiasedness, when no candidate is at or near the truth;
- the reading of Bayesian posterior model probabilities as probabilities of truth;
- any verdict at all on hypotheses that were not listed.

**4. Tenet 5 binds both sides; see Relation to Site Perspective below.** The literature removes substance-counting from the physicalist's case, but it supplies a better argument in its place. It also sets a price on any Map appeal to minimality among empirically equivalent couplings.

**5. Two driver actions besides the fold.**
- Amend the Notes of the open Occam P2 (todo ~L8568). Its planned sentence says complexity penalties "lose their guarantee" under incompleteness; that needs the qualification in point 3. Sober (2015, p. 134, n. 53) also says Forster & Sober (1994) "neglect to mention" the true-model assumption, so the P2 writer must cite Sober 2015 for that assumption.
- Send the Sober-framing loci to their owners (Side Findings).

## Executive Summary

Model selection treats parsimony as a measurable quantity: the number of adjustable parameters, or the spread of a model's predictions over possible data.
- Akaike's criterion uses the parameter count to correct the fitted model's log-likelihood, giving an estimate of how accurately the model will predict new data (Akaike 1973, 1974; Forster & Sober 1994).
- Bayesian model comparison penalises flexibility "automatically". A model that could accommodate many data sets spreads its prior predictive probability thinly. The penalty is the "Occam factor", Gull's term as MacKay credits it (MacKay 1992; Jefferys & Berger 1992; MacKay 2003, ch. 28).

These are the strongest available justifications of parsimony, and their own authors state their limits.
- Forster & Sober lower the goal from truth to predictive accuracy.
- Sober lists the assumptions of Akaike's proof: a true candidate, uniformity of nature with no extrapolation, regularity, and large samples. He notes that TIC drops the true-candidate assumption at the cost of large data sets.
- MacKay says Bayes "does not tell you how to invent models" and that inference is "open ended".
- The M-open literature treats the case where the truth is not among the candidates by backing off to good prediction.

Applied to the Map:
- Model selection does not support the physicalist's entity-counting argument.
- It does support a sharper argument, Sober's, against any dualism whose psychophysical association is left free.
- It is silent between empirically equivalent hypotheses. That silence cuts against a dualism that matches the identity theory's predictions, and equally against any Map preference for the smallest of several undetectable couplings.

## Key Sources

### Forster & Sober (1994) [F]
- **Citation**: Forster, M. & Sober, E. (1994). "How to Tell When Simpler, More Unified, or Less *Ad Hoc* Theories will Provide More Accurate Predictions." *BJPS* 45(1): 1–35. doi 10.1093/bjps/45.1.1. Crossref prints the authors as "FORSTER, MALCOLM" and "SOBER, ELLIOTT", 1994-03-01, pp. 1–35. Crossref lists the publisher as University of Chicago Press, the current BJPS publisher; the JSTOR scan reads "Oxford University Press on behalf of The British Society for the Philosophy of Science". No OpenAlex abstract.
- **Full text**: https://www.andrew.cmu.edu/user/kk3n/simplicity/forster-sober1994.pdf (JSTOR scan; OCR dropped spaces). Running heads precede page text.
- **Key points**: the data "can underwrite an inference concerning the curve's form based on an estimate of how predictively accurate it will be" (p. 1, abstract). The goal is lowered from truth: "If we have to live with false hypotheses, then it may be wise to lower our sights, and aim at hypotheses that have the highest possible predictive accuracy" (p. 26). Parsimony's relevance depends on noise: "Simplicity and unification are relevant to our judgments about what is truth-like only to the extent that observing and inferring are subject to error" (p. 29). Appendix A states "three kinds of assumption behind the proof of Akaike's Theorem" (p. 29): uniformity of nature, asymptotic normality ("certain regularity conditions"), and a large sample. Statisticians "would certainly not make the brazen claim that these conditions hold for all real scientific models, and we follow their lead here" (p. 30). "Perhaps the most restrictive assumption is that the sample size be large" (p. 30).
- **Correction from Sober himself**: Appendix A omits the assumption that one candidate is true. Sober 2015 p. 134, n. 53: "Forster and Sober (1994, p. 29) neglect to mention this important assumption."
- **Tenet alignment**: neutral on Tenet 1. Supports Tenet 5's narrow claim, because the authors themselves disclaim truth-tracking for models.

### Sober (2015), *Ockham's Razors: A User's Manual* [F, archive.org text]
- **Citation**: Sober, E. (2015). *Ockham's Razors: A User's Manual*. Cambridge University Press. doi 10.1017/CBO9781107705937. Crossref: monograph, print 2015-05-25, ISBNs 9781107068490, 9781107692534 and 9781107705937. Chapter 5, "Parsimony in philosophy", pp. 244–290 (doi …937.006). The publisher abstract says the book develops "two 'parsimony paradigms'".
- **Text used**: https://archive.org/details/elliott-sober-ockham-s-razors-a-user-s-manual-2015, `_djvu.txt`. The table of contents was cross-checked against CUP's front matter at https://assets.cambridge.org/97811070/68490/frontmatter/9781107068490_frontmatter.pdf.
- **Two paradigms** (p. 141): "In the first, more parsimonious theories have higher likelihoods. In the second, parsimony is relevant to estimating a model's predictive accuracy." In the second, "here parsimony and likelihood clash", because parsimony is traded against fit.
- **Assumptions of Akaike's theorem**: the theorem is stated on p. 131. Akaike "showed only that AIC is an asymptotically unbiased estimator" (p. 132, n. 51). Uniformity of nature has two parts, and "The assumptions that go into proving that AIC is an unbiased estimator do not apply to such problems of extrapolation" (p. 133). Regularity is the bell-shaped distribution of parameter estimates (p. 133). And: "A third assumption that is needed to prove Akaike's result is that one of the models being considered is true." It "can be relaxed in practice if one cares only about ordering models for their predictive accuracy (and not about estimating the absolute value of each model's predictive accuracy) and one of the candidate models has a special case that is close to the truth." Further: "The unbiasedness of TIC can be derived without the assumption that one of the candidate models is true" (p. 134). Leave-one-out cross-validation is asymptotically equivalent to AIC (p. 133, n. 52, citing Stone 1977).
- **Truth and prediction** (p. 144): "a false model can be closer to the truth (in this sense) than a true one"; his slogan is "instrumentalism for models, realism for fitted models".
- **Empirical equivalence** (p. 147): the two paradigms "do not discriminate between hypotheses that are empirically equivalent in the sense of making the same predictions for all possible data", and "AIC should be applied to a pair of models only when it is possible for them to make different predictions about new data when fitted to old."
- **The mind/body problem** (pp. 253–260):
  - Property counting first (p. 254): "notice how disconnected this numerology is from the two parsimony paradigms"; "Property counting seems irrelevant."
  - Then a model (p. 255). Pain and c-fibre firing are treated as dichotomous, giving four joint probabilities. The identity model rules out the two dissociation cells and has 1 adjustable parameter; dualism rules out nothing and has 3; functionalism has 2. "This means that the identity theory has fewer adjustable parameters"
  - With measurement error added, the models are not identifiable: "We are in a pickle" (p. 256). Independent error estimates are needed. Then "The upshot is that Identity will have a better AIC score than Dualism if the two" dissociation frequencies are close to zero, and "How close is close enough? That depends on sample size" (p. 256, n. 10).
  - He prefers model selection to likelihood here: "This is why I think that parsimony considerations in the mind/body problem make more sense when you use model selection ideas than when you use the law of likelihood" (p. 257).
  - He rejects the standard compatibility reply, the claim that dualism's logical compatibility with perfect association makes the data non-discriminating: "This argument is fallacious" (p. 257).
- **The concession that matters most for the Map** (p. 258). Suppose a dualism asserts non-identity but makes the probability of each property without the other zero. Then "Here dualism buys into the probability model that the identity theory advances, but departs from the identity theory purely at the level of metaphysics. Model selection theory cannot adjudicate here." His counter is that "Dualists will be quick to point out that their position is not cast in doubt by this result", meaning observed dissociations. Hence "This is why I think that my four-parameter model of dualism is closer to dualism's actual commitments." He says "four-parameter" here although p. 255 counted three adjustable parameters: four probabilities summing to one. The text is quoted as printed.
- **Verdict** (p. 260): "The model selection analysis I have described leads me to side with Smart." Also: "Metaphysicians should not disdain the finding that experiments of the kind I have described may indicate that an identity model is closer to the truth than a dualist model."
- **Epiphenomenalism** (pp. 260–264):
  - Under strong supervenience, the ONE-cause and TWO-cause conditional probabilities are not well-defined (p. 262; strong supervenience is n. 18).
  - So the parsimony argument for epiphenomenalism "looks pretty bad when it is viewed through the lens of model selection theory" (p. 263).
  - He then reformulates the problem: "We should consider how mental properties and behaviors are related to their physical common causes, not how mental properties are related to their supervenience bases." And: "Epiphenomenalism is the more parsimonious model, but that does not suffice to show that it is better"; after the note marker, "What one needs are data" (p. 264).
- **Tenet alignment**: conflicts with the corpus's use of Sober as an anti-parsimony witness in this debate. Supports the Map's rejection of entity-counting. Raises a direct challenge on Tenet 1 (which probability model does the Map's dualism adopt?) and on Tenet 3 (the epiphenomenalism question is a data question).

### Sober (2002) [F]
- **Citation**: Sober, E. (2002). "Instrumentalism, Parsimony, and the Akaike Framework." *Philosophy of Science* 69(S3): S112–S123. doi 10.1086/341839. Crossref gives the print date as 2002-09.
- **Full text**: https://www.andrew.cmu.edu/user/kk3n/simplicity/sober2002.pdf. Pages verified by per-page extraction.
- **Quotes**: "We recognize, of course, that scientists never have access to all possible theories on a given subject; they are limited by the theories they have at hand" (p. S112). On Akaike's assumptions, uniformity of nature is "a Humean 'uniformity of nature' assumption" (p. S116). And: "the justification provided by Akaike's theorem for using simplicity depends on empirical assumptions. Simplicity is therefore an empirical consideration" (p. S117).
- This is a different work from Sober's "What Is the Problem of Simplicity?" (2002, in Zellner et al.); do not conflate the two.

### MacKay (1992) [F] and MacKay (2003, ch. 28) [F]
- **Citations**: MacKay, D. J. C. (1992). "Bayesian Interpolation." *Neural Computation* 4(3): 415–447, doi 10.1162/neco.1992.4.3.415. MacKay, D. J. C. (2003). *Information Theory, Inference, and Learning Algorithms*. CUP. Chapter 28, "Model Comparison and Occam's Razor", begins on p. 343.
- **Full texts**: https://authors.library.caltech.edu/13792/1/MACnc92a.pdf, where journal page = PDF page + 414 (confirmed by running heads). https://www.inference.org.uk/itprnn/book.pdf, where printed page = PDF page − 12 (confirmed by running heads).
- **Coiner check, "Occam factor"**: MacKay 1992 p. 422 multiplies the best-fit likelihood "by an "Occam factor" (Gull 1988)". The term is therefore Gull's (1988, doi 10.1007/978-94-009-3049-0_4) as MacKay credits it. Gull's own text was not read; the Springer page was blocked. Jefferys & Berger (1992) do not use the term: 0 hits for "Occam/Ockham factor", against 22 hits for "Ockham" and 6 for "Bayes factor". The underlying idea is traced by Jefferys & Berger (p. 64) to Harold Jeffreys (1939). Rasmussen & Ghahramani (p. 294) call it the "automatic Occam's Razor", citing Smith & Spiegelhalter 1980, MacKay 1992 and Jefferys & Berger 1992. **Do not credit MacKay or Jefferys & Berger with coining "Occam factor".**
- **Quotes, 1992**:
  - Occam factor complexity "relates to the complexity of the predictions that the model makes in data space" (p. 423).
  - "Bayes does not tell you how to invent models, for example" (p. 417, Fig. 1).
  - "So we do not start with a completely defined hypothesis space. Inference is open ended: we continually seek more probable models to account for the data we gather" (p. 420).
  - The guarantee is stated for the closed case: "the expectation over possible data sets of the log evidence for the true model is greater than the expectation of the log evidence for any other fixed model" (p. 441). On the same page: "Clearly under a worst case analysis, a Bayesian's posterior may favor a false model."
  - "there might be a flaw in the underlying assumptions such that the models being compared might all be poor models" (p. 443).
- **Quotes, 2003**:
  - "Coherent inference (as embodied by Bayesian probability) automatically embodies Occam's razor, quantitatively" (p. 344).
  - "Simple models tend to make precise predictions" (p. 344).
  - "Thus, in the case where the data are compatible with both theories, the simpler H1 will turn out more probable than H2, without our having to express any subjective dislike for complex models" (p. 344).
  - "Bayes does not tell you how to invent models, for example" (p. 346).
  - "Inference is open ended: we continually seek more probable models to account for the data we gather" (p. 348).

### Jefferys & Berger (1992) [F, OCR scan]
- **Citation**: Jefferys, W. H. & Berger, J. O. (1992). "Ockham's Razor and Bayesian Analysis." *American Scientist* 80(1): 64–72. JSTOR 29774559. No DOI; the metadata were read from the JSTOR cover page.
- **Full text**: https://owncloud.ut.ee/owncloud/s/A2GfPWyw5sRytS5/download/Ockham%E2%80%99s%20razor%20and%20bayesian%20analysis.pdf (JSTOR copy). The p. 72 conclusion was extracted by column crop, with single characters bleeding in from the adjacent column removed.
- **Quotes**:
  - "the Bayesian approach can turn Ockham's razor into a less subjective and even "automatic" rule of inference" (p. 64).
  - From the Mercury example: "The fudged Newtonian hypothesis has an additional degree of freedom that allows it to accommodate a much larger range of hypothetical data than does the Einsteinian hypothesis" (p. 71).
  - "Ockham's razor, far from being merely an ad hoc principle, can in many practical situations in science be justified as a consequence of Bayesian inference" (p. 72).
  - Two Bayesian routes (p. 72). The prior route: "By choosing the prior probabilities of hypotheses, one can quantify the scientific judgment that simpler hypotheses are more likely to be correct." The likelihood route: "Bayesian analysis also shows that a hypothesis with fewer adjustable parameters automatically has an enhanced posterior probability, because the predictions it makes are sharp."

### Rasmussen & Ghahramani (2001) [F]
- **Citation**: Rasmussen, C. E. & Ghahramani, Z. (2001). "Occam's Razor." In *Advances in Neural Information Processing Systems 13* (NIPS 2000), pp. 294–300. MIT Press. No DOI; the pages come from the NeurIPS metadata JSON.
- **Full text**: https://proceedings.nips.cc/paper_files/paper/2000/file/0950ca92a4dcf426067cfd2246bb5ff3-Paper.pdf
- **Quotes**:
  - "The Bayesian paradigm apparently only sometimes gives rise to Occam's Razor; at other times very large models perform well." And: "The two views are reconciled when measuring complexity of functions, rather than of the machinery used to implement them" (p. 294).
  - "In non-parametric Bayesian models there is no statistical reason to constrain models, as long as our prior reflects our beliefs" (p. 295).
  - The process works "while not necessarily penalising the number of parameters" and is "active in terms of the complexity of functions". The raw PDF text reads "complexity offunctions" (p. 300).
  - "we don't seriously believe that the "true" generative process can be implemented exactly with a small model" (p. 300).
- **Bearing**: the Bayesian razor penalises predictive flexibility, not the count of posited machinery. Practitioners decline to cap model size because they believe the truth is complex. This partly supports Tenet 5.

### Kelly (2007) [F, page proofs]
- **Citation**: Kelly, K. T. (2007). "A New Solution to the Puzzle of Simplicity." *Philosophy of Science* 74(5): 561–573. doi 10.1086/525604. Crossref: print 2007-12. The Crossref abstract matches the proofs' abstract.
- **Text**: author-posted page proofs, https://www.andrew.cmu.edu/user/kk3n/simplicity/Kelly_Proofs.pdf (proof pp. 3, 7, 8). Use the published pagination only after checking it.
- **Quotes**:
  - Ockham's razor cannot point at the truth immediately, "since the truth may depend upon subtle empirical effects that have not yet been observed or even conceived. The best that Ockham's razor could guarantee a priori is to keep us on the straightest possible path to the truth".
  - "There is nothing built into the argument other than a question, simplicity relative to the question, and efficient convergence to the true answer to the question."
  - "Ockham's razor cannot be shown, without circularity, to point at or track the truth immediately, for some effects may be arbitrarily hard to detect given current technologies and sample sizes".
- **Bearing**: this is the strongest non-probabilistic account. It concedes Tenet 5's "pointing" claim and keeps a methodological preference: posit no effect until one is detected. That preference is relative to a fixed empirical question.
- The *Theoretical Computer Science* paper (Kelly 2007, "Ockham's razor, empirical complexity, and truth-finding efficiency", 383(2–3): 270–289, doi 10.1016/j.tcs.2007.04.009) is [M] only.

### The M-open setting and misspecification
- **Yao, Vehtari, Simpson & Gelman (2018)**, "Using Stacking to Average Bayesian Predictive Distributions (with Discussion)", *Bayesian Analysis* 13(3): 917–1007, doi 10.1214/17-BA1091. [A, plus F for arXiv:1704.02030v3.]
  - Abstract: "Bayesian model averaging is flawed in the M-open setting in which the true data-generating process is not one of the candidate models being fit."
  - arXiv v3, p. 2: "We adopt the following definition from Bernardo and Smith (1994)". Also: "M-open refers to the situation in which we know the true model Mt is not in M". And: "BMA is appropriate for M-closed case. In the M-open and M-complete case, BMA will asymptotically select the one single model in the list that is closest in Kullback-Leibler (KL) divergence." pdftotext joined the line-broken "Kullback-Leibler" into one word.
  - The published wording of these definitions was not checked.
- **Le & Clarke (2017)**, "A Bayes Interpretation of Stacking for M-Complete and M-Open Settings", *Bayesian Analysis* 12(3): 807–829, doi 10.1214/16-BA1023. [A]
  - "In M-open problems where no true model can be conceptualized, it is common to back off from modeling and merely seek good prediction."
  - Stacking weights optimise a cross-validation criterion, and the paper "formally provide[s] a Bayesian justification for cross-validation".
  - Crossref gives 2017-09; OpenAlex lists 2016 (online-first).
- **Bernardo & Smith (1994)**, *Bayesian Theory*, Wiley, doi 10.1002/9780470316870 [M; definitions 2nd, via Yao et al.]. These are the originators of the M-closed, M-completed and M-open classification as Yao et al. credit them. The archive.org copy is lending-restricted (HTTP 401), so it was not read.
- **Grünwald & van Ommen (2017)**, "Inconsistency of Bayesian Inference for Misspecified Linear Models, and a Proposal for Repairing It", *Bayesian Analysis* 12(4): 1069–1103, doi 10.1214/17-BA1085. [A]
  - Under misspecification (heteroskedastic data fitted by a homoskedastic model): "As sample size increases, the posterior puts its mass on worse and worse models of ever higher dimension." Their remedy is SafeBayes.
  - This is one documented failure mode, not a general theorem. Do not generalise it.
- **Gelman & Shalizi (2013)**, "Philosophy and the practice of Bayesian statistics", *British Journal of Mathematical and Statistical Psychology* 66(1): 8–38, doi 10.1111/j.2044-8317.2011.02037.x. Crossref has online 2012-02-24 and print 2013-02. [A]
  - They name "the crucial aspects of model checking and model revision, which fall outside the scope of Bayesian confirmation theory".
- **Burnham & Anderson (2004)**, "Multimodel Inference: Understanding AIC and BIC in Model Selection", *Sociological Methods & Research* 33(2): 261–304, doi 10.1177/0049124104268644. [A]
  - "The philosophical context of what is assumed about reality, approximating models, and the intent of model-based inference should determine whether AIC or BIC is used."
  - Their 2002 book, which Sober cites for AIC approximating TIC, was not read.
- **Stone (1977)**, JRSS B 39(1): 44–47, doi 10.1111/j.2517-6161.1977.tb01603.x. [A]
  - Shows an "asymptotic equivalence of choice of model by cross-validation and Akaike's criterion, when maximum likelihood estimation is used within each model".
- **Schwarz (1978)**, "Estimating the Dimension of a Model", *Annals of Statistics* 6(2): 461–464, doi 10.1214/aos/1176344136. [A]
  - BIC's leading terms "are a valid large-sample criterion beyond the Bayesian context, since they do not depend on the a priori distribution."
  - Sober (2015, pp. 139–140) adds that substantive prior assumptions remain implicit in BIC.
- **Takeuchi (1976)**, TIC, *Suri-Kagaku* 153: 12–18, in Japanese. [2nd, via Sober 2015 p. 134 and its reference list]
- **Akaike (1973, 1974)** [M].
  - 1973: "Information Theory and an Extension of the Maximum Likelihood Principle", in B. N. Petrov & F. Csáki (eds.), *Second International Symposium on Information Theory*, Akadémiai Kiadó, pp. 267–281. The reprints are verified at Crossref: doi 10.1007/978-1-4612-0919-5_38 (*Breakthroughs in Statistics*, 1992, pp. 610–624) and doi 10.1007/978-1-4612-1694-0_15 (*Selected Papers*, 1998, pp. 199–213).
  - Sober's 2015 reference list misprints the 1973 title as "Information Theory **as** an Extension…"; use "and".
  - 1974: "A new look at the statistical model identification", *IEEE Transactions on Automatic Control* 19(6): 716–723, doi 10.1109/TAC.1974.1100705.
  - Akaike's own text was not read: IEEE was blocked, and the publisher withholds the abstract from Semantic Scholar.

### Huemer (2009): the names of the four accounts [2nd]
- Huemer's own 2023 restatement of the 2009 paper (https://fakenous.substack.com/p/when-is-parsimony-a-virtue) names the four accounts as **Empiricist, Boundary Asymmetry, Numerousness, Likelihood**. His "Likelihood" account is the adjustable-parameter account ("Simpler theories tend to have fewer adjustable parameters"), the same mechanism as the Occam factor.
- This matches `arguments/epistemological-limits-of-occams-razor` L60. It does **not** match [parsimony-epistemology](/concepts/parsimony-epistemology/) L69–L72 (Likelihoodist, Curve-fitting, Prior probability, Pragmatic). See Side Findings.
- The 2009 paper's physicalism section was not re-read this session; PhilArchive served a challenge page.

### Stanford (2006) [A]
- Stanford, P. K. (2006). *Exceeding Our Grasp: Science, History, and the Problem of Unconceived Alternatives*. OUP. doi 10.1093/0195174089.001.0001.
- The abstract says: "Past scientists have routinely failed even to conceive of alternatives to their own theories and lines of theoretical investigation".
- This is the philosophy-of-science name for an incomplete candidate space. It is already covered at [inventory-blindness](/concepts/inventory-blindness/) and [duhem-quine-underdetermination-consciousness](/topics/duhem-quine-underdetermination-consciousness/).

## Major Positions

### Predictive (frequentist) parsimony: Akaike, Forster & Sober
- **Core claim**: parsimony is relevant because a fitted model's expected predictive accuracy is estimated by its fit minus a complexity correction.
- **Relation to the tenets**: this is the strongest warrant for parsimony. It is explicitly *not* a claim that simpler models are true (Forster & Sober, p. 26; Sober 2015, p. 144), so it never asserted what Tenet 5 denies. Its domain is predictively distinguishable models fitted to data.

### Likelihood / Bayesian parsimony: Jeffreys, Gull, MacKay, Jefferys & Berger, Schwarz
- **Core claim**: models with sharper predictions earn higher marginal likelihood when the data fall where they predicted. This is the Occam factor.
- **Relation to the tenets**: it penalises flexibility, not ontology (Rasmussen & Ghahramani; MacKay 1992 p. 423). Its truth-guarantee is stated for the closed case (MacKay 1992 p. 441). Posterior model probabilities lose their truth reading in the M-open case (Yao et al.).

### Truth-finding efficiency: Kelly
- **Core claim**: Ockham's razor does not point at the truth, but it minimises retractions on the way to it, relative to a fixed empirical question.
- **Relation to the tenets**: it concedes Tenet 5's narrow claim. It recommends positing no effect until one is detected, which cuts against positing undetected mental effects as firmly as against positing undetected physical ones.

### M-open predictive methods: Bernardo & Smith, Le & Clarke, Yao et al.
- **Core claim**: when no candidate is true, combine or select for prediction (cross-validation, stacking), and do not read the weights as probabilities of truth.
- **Relation to the tenets**: this is the strongest reply to the Map, because it shows predictive guarantees can survive incompleteness. Its price is that it says nothing about which ontology is true.

## Key Debates

### Does parsimony's guarantee survive an incomplete candidate space?
- **Sides**: the Map (Tenet 5) and the outer-review §4.14 framing on one side; the M-open literature on the other.
- **Current state**: survival depends on what is guaranteed. **Predictive** comparisons among the listed candidates survive, by construction in cross-validation and stacking, and approximately in AIC when some candidate has a special case close to the truth (Sober 2015 p. 134). **Formal** unbiasedness of the AIC penalty assumes a true candidate, and TIC repairs that only with large data. **Truth** readings fail: BMA posterior probabilities in the M-open case select the KL-closest listed model, and Bayesian selection can be inconsistent under some misspecifications (Grünwald & van Ommen). No method ranks an unlisted hypothesis: Bayes "does not tell you how to invent models" (MacKay), and revision falls "outside the scope of Bayesian confirmation theory" (Gelman & Shalizi).
- **Do not write** that model selection "fails" under incompleteness.

### Does model-selection parsimony reach the mind/body problem?
- **Sides**: Sober (2015) says yes, for a dualism that leaves association free, and sides with Smart. Huemer (2009) says no standard account of parsimony "extends naturally" to physicalism; the Map's quotation. The Map's pages say no differential predictions exist.
- **Current state**: an open conflict inside the literature that the corpus has not registered. Sober's route depends on:
  - coarse dichotomous variables;
  - independent estimates of report and scan error rates (without them the models are not identifiable);
  - dissociation frequencies near zero at an adequate sample size;
  - a three-model candidate set (identity, functionalism, dualism).
  It is silent on a dualism that adopts the identity model's probabilities.

### Is the parsimony argument for epiphenomenalism any good?
- **Sides**: the classic exclusion-style razor versus Sober 2015 (pp. 260–264) and Shapiro & Sober (2007).
- **Current state**: under strong supervenience the comparison is ill-defined. Where it is well-defined it is a matter for data, through screening-off by physical common causes. Parsimony alone does not decide it.

### Tie-breaker or trade-off? (This bears on the Tenet-5 tiebreaker NEEDS-HUMAN, todo ~L140; it does not settle it.)
- In both statistical paradigms, parsimony operates as a trade-off against fit when fits differ ("parsimony and likelihood clash", p. 141). Both are silent between hypotheses that are empirically equivalent "for all possible data" (p. 147).
- So a rule that parsimony breaks ties "between theories of equal explanatory power" cannot borrow statistical credentials for its core case, where metaphysical rivals are predictively equivalent. In that case the only formal route left is the prior. Sober ranks the prior route "third fiddle" (p. 141, n. 63); it is Jefferys & Berger's first route.
- "Equal explanatory power" and "empirical equivalence" are not the same notion. The operator should weigh that gap. This note does not choose between retiring and ratifying the rule.

## Historical Timeline

| Year | Event/Publication | Significance |
|------|-------------------|--------------|
| 1939 | Jeffreys, *Theory of Probability* | Implicit Bayesian–Ockham link (per Jefferys & Berger) |
| 1959 | Smart, "Sensations and Brain Processes" | Parsimony argument for the identity theory |
| 1973–74 | Akaike | Information criterion; fit corrected by parameter count |
| 1976 | Takeuchi | TIC: penalty valid without a true candidate |
| 1977 | Stone | Cross-validation asymptotically equivalent to AIC |
| 1978 | Schwarz | BIC |
| 1980 | Smith & Spiegelhalter | Bayes factors and choice criteria for linear models |
| 1988 | Gull | "Occam factor" (as MacKay credits it) |
| 1992 | MacKay; Jefferys & Berger | The evidence framework; the Bayesian razor for a general audience |
| 1994 | Forster & Sober; Bernardo & Smith | AIC in the philosophy of science; the M-closed/M-open classification |
| 2001 | Rasmussen & Ghahramani | The razor acts on complexity of functions, not parameter counts |
| 2002 | Sober, PoS | "Simplicity is therefore an empirical consideration" |
| 2006 | Stanford | Unconceived alternatives |
| 2007 | Kelly; Shapiro & Sober | Truth-finding efficiency; epiphenomenalism and model selection |
| 2009 | Huemer | No standard account extends to the physicalism case |
| 2013 | Gelman & Shalizi | Model revision lies outside Bayesian confirmation |
| 2015 | Sober, *Ockham's Razors* | Two paradigms; AIC sides with Smart on the mind/body problem |
| 2017–18 | Le & Clarke; Grünwald & van Ommen; Yao et al. | Stacking and cross-validation for M-open; Bayesian inconsistency under misspecification |

## Relation to Site Perspective

**Tenet 5 constrains the physicalist.**
- The entity-counting argument (one substance against two) gets no support from either statistical paradigm. Sober calls property counting "disconnected" and "irrelevant" (p. 254), and the Bayesian razor penalises "complexity of functions, rather than of the machinery used to implement them" (Rasmussen & Ghahramani, p. 294).
- Every model-selection guarantee is relative to a listed candidate set and to data like the data in hand. A ranking of three models says nothing about the unconceived fourth (Stanford; [inventory-blindness](/concepts/inventory-blindness/)).
- When metaphysical rivals are empirically equivalent, both paradigms are silent (Sober 2015, p. 147). This is the defensible core of Tenet 5's "incomplete knowledge" clause.

**Tenet 5 constrains the Map just as much.**
- **Sober's argument is real and is not answered by Tenet 5 alone.** It reaches any dualism whose psychophysical association is left free, and on AIC such a dualism pays a parameter penalty that is evidential in the predictive sense. The Map has two exits. It can adopt the identity theory's probability model (exceptionless association), where "Model selection theory cannot adjudicate", but that earns no support either, and Sober argues it misdescribes what dualists will accept. Or it can specify where its dualism predicts dissociations and test them.
- The writer should state which exit the Map takes, or say that the question is open. Do not imply that Tenet 5 disposes of the argument.
- [psychophysical-laws](/concepts/psychophysical-laws/) is the natural place where the Map's answer would live.

**Tenet 2's minimality (the P1 NEEDS-HUMAN, todo ~L8580): bearing only.** The literature maps onto the decision's options as follows.
- Evidence-based model comparison penalises coupling hypotheses that spread prior mass over detectable couplings once no deviation is observed. That is the empirical constraint, and it delivers "no detectably larger interaction", option (c).
- Among couplings that all lie below detection, the marginal likelihoods coincide and the evidence is silent. A preference for the smallest of these must therefore come from a prior, which is the route Tenet 5 discounts, or from a non-truth-tracking ground.
- Kelly's retraction-efficiency is one candidate ground for option (b). Its cost is symmetric: on that ground the Ockham answer is *no* interaction until a conditioned effect is detected.
- On AIC, a coupling parameter that does not improve fit on conditioned data costs one unit against the null. That is a predictive verdict the Map would have to accept as such.
- This mapping is the note's own analysis of the cited sources, not a claim any source makes about the Map. The decision stays with the operator.

**Tenet 3 and epiphenomenalism: no concession.**
- Sober's analysis gives the parsimony argument for epiphenomenalism no standing on its own. He grants that "Epiphenomenalism is the more parsimonious model", adds that "that does not suffice to show that it is better", and concludes "What one needs are data" (p. 264).
- His undefinedness point assumes strong supervenience (p. 262, n. 18), which an interactionist need not accept. For the Map, the comparison is defined in principle and waits on data.
- Sober's reformulation, which asks whether mental properties make a difference once their physical common causes are held fixed, is the shape of the Map's conditioned-test programme ([falsification-roadmap-for-the-interface-model](/topics/falsification-roadmap-for-the-interface-model/)). Tenet 3 stays a commitment whose empirical test lies there.

**Tenet 4**: there is no direct bearing. Branch-count arguments are not model-selection arguments in either paradigm's sense.

## Fold Plan

### Primary host: [parsimony-epistemology](/concepts/parsimony-epistemology/) (concepts)
- **Length**: 2,837 by `analyze_length`, against a hard limit of 3,500 (gate `>=`), at 11:09Z; the driver's budget is ≤ +250.
- **This fold**: +247, measured with `count_words` (body 202, three new references 45). Re-measure before editing.
- **Anchor** (count 1, L82): `## The Triple Failure in Consciousness`. Insert the new section immediately *before* this heading, after the Domain Sensitivity section:

> ## Model Selection and Incomplete Candidate Sets
>
> Model selection gives parsimony its strongest statistical warrant, counting adjustable parameters, not substances. Akaike's criterion (AIC) treats fit minus parameter count as an estimate of a fitted model's accuracy on new data; Bayesian comparison penalises flexibility through an "Occam factor" (MacKay 1992, crediting Gull), since a model accommodating many data sets spreads its predictions thinly. Sober (2015) calls property-counting "disconnected" from both approaches, then models dualism as leaving psychophysical association free and concludes that, given low dissociation frequencies and independently estimated measurement error, AIC favours the identity theory.
>
> The guarantees are conditional. Akaike's proof assumes a true candidate, new data from the same process, and large samples; rankings cover only the models listed; and neither approach separates empirically equivalent hypotheses, so a dualism sharing the identity theory's probability model is out of reach: "Model selection theory cannot adjudicate here" (Sober 2015). Methods built for candidate sets that omit the truth, such as cross-validation and stacking, survive by settling for good prediction (Le and Clarke 2017).
>
> Sober's argument reaches only a dualism with free psychophysical association, which must pay for that freedom; adopting the identity theory's probability model escapes the charge but earns no statistical support.

- **References**: add three entries in alphabetical order and renumber the list.
  - After "8. Lycan…": `Le, T., & Clarke, B. (2017). A Bayes Interpretation of Stacking for M-Complete and M-Open Settings. *Bayesian Analysis*, 12(3), 807–829.` (21 words)
  - After "Lycan" and "Le": `MacKay, D. J. C. (1992). Bayesian Interpolation. *Neural Computation*, 4(3), 415–447.` (12 words)
  - After "Sober, E. (2001)…": `Sober, E. (2015). *Ockham's Razors: A User's Manual*. Cambridge University Press.` (12 words)
- **Quotations in the fold and their status**:
  - "disconnected" (Sober 2015, p. 254) [F, verified];
  - "Model selection theory cannot adjudicate here." (Sober 2015, p. 258) [F, verified].
  - Every other clause is paraphrase, and each is backed by a verified passage: p. 134 (true candidate), p. 133 (same process), p. 132 n. 51 (asymptotic), p. 147 (empirical equivalence), pp. 255–256 (the model and the AIC verdict), MacKay 1992 pp. 418, 422 (Occam factor, Gull), and Le & Clarke's abstract (prediction).
- **Coordination**:
  - The open P3 (todo ~L2665) owns this page's L74 (the Sober quote, to be re-cited to Sober 1990), L110 (Smart), L114 (Lycan) and L191 (Sober 2001 metadata). Do not touch those lines. Whichever task runs second merges the reference numbering.
  - Leave L88's tiebreaker sentence ("Parsimony is a … tie-breaker …") to the Tenet-5 NEEDS-HUMAN.
- **Optional, needs headroom**: L70's "Curve-fitting" item. See Side Findings (Huemer mislabel). Fix that list in its own length-neutral task rather than tweaking item 2 inside this fold.
- **Guards**:
  - Never concede epiphenomenalism.
  - Tenet 5 binds both sides.
  - Do not write that model selection "fails" under incompleteness.
  - Do not credit MacKay or Jefferys & Berger with coining "Occam factor".
  - Do not cite Forster & Sober 1994 for the true-model assumption.
  - No "This is not X. It is Y."; no "load-bearing".
  - Set `ai_modified` from `date -u`. Append the running model to `ai_system` only if it is ABSENT anywhere in the string.

### Optional secondary: [parsimony-case-for-interactionist-dualism](/topics/parsimony-case-for-interactionist-dualism/) (topics, 3,974/4,000; NET ≤ 0)
- **OLD** (count 1, L55): `The justifications that make parsimony powerful in empirical science (where competing theories generate different testable predictions) have no foothold in metaphysical disputes where no differential predictions exist. The razor was forged for a different material — and it cuts symmetrically, withdrawing simplicity's evidential force from the dualist as much as from the physicalist.` (53 words)
- **NEW**: `Parsimony's empirical justifications need rival models that predict different data. Sober (2015) finds such data only against a dualism leaving psychophysical association free; between empirically equivalent rivals the razor is silent, withdrawing simplicity's evidential force from dualist and physicalist alike.` (40 words)
- **Reference**: add `Sober, E. (2015). *Ockham's Razors: A User's Manual*. Cambridge University Press.` (12 words incl. number). The page currently has 0 Sober hits. Insert it alphabetically and renumber.
- **Net**: 40 − 53 + 12 = **−1**. Re-measure; if the gate reads ≥ 4,000 afterwards, drop this edit.
- **Do not touch** L59 (Smart, Lycan), which is P3-owned.
- The page's positive-parsimony ledger omits the adjustable-parameter dimension, on which Sober scores dualism worst (3 against identity's 1). That needs more words than the page has. It is a lead for a later condense-plus-refine, not for this fold.

### `arguments/epistemological-limits-of-occams-razor`: no fold; amend the open P2 (todo ~L8568) instead
- The P2 already installs ≤ +120 words at L34 on Forster & Sober and AIC. Do not duplicate it.
- **Recommended amendment to its Notes**, for the driver to apply:
  - Replace "they lose their guarantee" with: AIC's formal guarantee assumes a candidate at or near the truth (Sober 2015 p. 134, which notes that Forster & Sober 1994 "neglect to mention" this assumption); methods built for misspecified candidate sets (cross-validation, stacking) keep a predictive guarantee and give up the truth reading (Le & Clarke 2017); and no ranking reaches unlisted hypotheses.
  - Cite Sober 2015, not Forster & Sober 1994, for the true-model assumption.

### `voids/epistemological-limits-occams-razor` (2,962/3,000): no fold
- Net ≤ 0, and its Sober loci (L40, L128) are P3-owned.

### `tenets/tenets.md`: no fold
- Both doctrine decisions stay with the operator. See Relation to Site Perspective for how the literature bears on each.

## Side Findings (for the driver)

1. **The Sober-framing loci run against Sober 2015's verdict on this very case.** Each string is count 1, verified at 11:2xZ.
   - `arguments/epistemological-limits-of-occams-razor` L62: "Those features are missing from the metaphysical debate about consciousness, where no experiment has yet distinguished physicalism from property dualism." Sober (2015, p. 260) holds that the observed association "can point to an epistemically relevant difference between the identity model and a dualist model. AIC explains why."
   - The same page, L66: "Sober's domain-specificity thesis explains why it should be expected: the scientific credentials of parsimony do not transfer automatically to metaphysical theory choice about consciousness." Sober's chapter 5 transfers them, under his "methodological naturalism" for philosophy (p. 245), and sides with Smart.
   - `concepts/dualism` L172: "Huemer (2009), Sober (2001), and Zanotti (2021) conclude that standard justifications for preferring simpler theories do not extend to this debate." This is already P3-owned (~L2665), and its note says Sober's chapter "does not address the mind-body case". Add that Sober 2015 *does* address it, in the opposite direction.
   - [parsimony-epistemology](/concepts/parsimony-epistemology/) L152: "if Sober's domain-sensitivity argument were answered".
   - **Suggested task**: one refine-draft on the arguments page for L62 and L66, as length-neutral rewording that reports Sober 2015. Plus an addendum to the P3 for L172 and L152.
   - Also check for this omission any other page that recruits Sober as a hostile or domain-specificity witness. The grep found body hits only on these pages and on unrelated Hitchcock & Sober and Segal & Sober cites.
2. **[parsimony-epistemology](/concepts/parsimony-epistemology/) L67–L72 mislabels Huemer's four accounts.**
   - The page lists Likelihoodist, Curve-fitting, Prior probability and Pragmatic. Huemer's own restatement (2023), and the arguments page L60 as deep-reviewed on 2026-11-03, give Empiricist, Boundary Asymmetry, Numerousness and Likelihood.
   - The page's item 2 then asserts "the consciousness debate generates no differential third-person predictions to fit", which Sober 2015 contests.
   - **Suggested task**: a length-neutral P3 refine to restore Huemer's four. Verify against the 2009 paper at OUP or PhilArchive before editing; this session saw only the 2023 restatement.
3. **Sober's reference list misprints the title of Akaike 1973.** Do not copy "as an Extension" from Sober 2015 into any page.

## Potential Article Angles

There is no article now, because the caps are full. If a concepts slot opens:
1. **"Model Selection and the Mind/Body Problem."** Sober's three-model AIC analysis, Huemer's contrary verdict, and the nomological-dualism exit. Frame it as a live dispute the Map must answer with a specified probability model, not with Tenet 5.
2. **"Incomplete Candidate Spaces."** M-closed, M-complete and M-open; what survives (prediction) and what does not (truth readings, unlisted hypotheses); and its link to unconceived alternatives.

Follow `obsidian/project/writing-style.md`: front-load the verdict, and keep the anchor technique and tenet discipline.

## Gaps in Research

- **Not read at primary**: Akaike 1973 and 1974 (metadata only); Gull 1988 (the coinage rests on MacKay's credit); Bernardo & Smith 1994 (definitions via Yao et al.); Takeuchi 1976; Burnham & Anderson 2002; Shapiro & Sober 2007; Huemer 2009's physicalism section; White 1982 on misspecified maximum likelihood (Crossref metadata only: *Econometrica* 50(1), doi 10.2307/1912526; not characterised here).
- **Sober 2015** was read in an archive.org OCR text. Every quoted span was grep-verified, but no printed-page image was inspected. The page rule was validated against the printed contents and three reviewer citations.
- **Kelly 2007** was read in author-posted page proofs; the published wording and pagination were not checked.
- **Yao et al. definitions** come from arXiv v3. The published 2018 wording may differ.
- **The Tenet-2 mapping** under Relation to Site Perspective is this note's analysis of the cited sources. No source discusses the Map's minimality.
- **Not pursued**: whether Sober's dichotomous pain/c-fibre model generalises to continuous psychophysical variables. He flags this himself (p. 257, n. 11) as worth exploring.

## Citations

- Akaike, H. (1973). Information Theory and an Extension of the Maximum Likelihood Principle. In B. N. Petrov & F. Csáki (Eds.), *Second International Symposium on Information Theory* (pp. 267–281). Akadémiai Kiadó. Reprinted 1992, doi 10.1007/978-1-4612-0919-5_38.
- Akaike, H. (1974). A New Look at the Statistical Model Identification. *IEEE Transactions on Automatic Control*, 19(6), 716–723. doi 10.1109/TAC.1974.1100705.
- Bernardo, J. M., & Smith, A. F. M. (1994). *Bayesian Theory*. Wiley. doi 10.1002/9780470316870.
- Burnham, K. P., & Anderson, D. R. (2004). Multimodel Inference: Understanding AIC and BIC in Model Selection. *Sociological Methods & Research*, 33(2), 261–304. doi 10.1177/0049124104268644.
- Forster, M., & Sober, E. (1994). How to Tell When Simpler, More Unified, or Less Ad Hoc Theories will Provide More Accurate Predictions. *British Journal for the Philosophy of Science*, 45(1), 1–35. doi 10.1093/bjps/45.1.1.
- Gelman, A., & Shalizi, C. R. (2013). Philosophy and the Practice of Bayesian Statistics. *British Journal of Mathematical and Statistical Psychology*, 66(1), 8–38. doi 10.1111/j.2044-8317.2011.02037.x.
- Grünwald, P., & van Ommen, T. (2017). Inconsistency of Bayesian Inference for Misspecified Linear Models, and a Proposal for Repairing It. *Bayesian Analysis*, 12(4), 1069–1103. doi 10.1214/17-BA1085.
- Gull, S. F. (1988). Bayesian Inductive Inference and Maximum Entropy. In G. J. Erickson & C. R. Smith (Eds.), *Maximum-Entropy and Bayesian Methods in Science and Engineering*, Vol. 1 (pp. 53–74). Kluwer. doi 10.1007/978-94-009-3049-0_4.
- Jefferys, W. H., & Berger, J. O. (1992). Ockham's Razor and Bayesian Analysis. *American Scientist*, 80(1), 64–72. JSTOR 29774559.
- Kelly, K. T. (2007). A New Solution to the Puzzle of Simplicity. *Philosophy of Science*, 74(5), 561–573. doi 10.1086/525604.
- Le, T., & Clarke, B. (2017). A Bayes Interpretation of Stacking for M-Complete and M-Open Settings. *Bayesian Analysis*, 12(3), 807–829. doi 10.1214/16-BA1023.
- MacKay, D. J. C. (1992). Bayesian Interpolation. *Neural Computation*, 4(3), 415–447. doi 10.1162/neco.1992.4.3.415.
- MacKay, D. J. C. (2003). *Information Theory, Inference, and Learning Algorithms*. Cambridge University Press. Ch. 28, pp. 343ff.
- Rasmussen, C. E., & Ghahramani, Z. (2001). Occam's Razor. In *Advances in Neural Information Processing Systems 13* (pp. 294–300). MIT Press.
- Schwarz, G. (1978). Estimating the Dimension of a Model. *Annals of Statistics*, 6(2), 461–464. doi 10.1214/aos/1176344136.
- Smith, A. F. M., & Spiegelhalter, D. J. (1980). Bayes Factors and Choice Criteria for Linear Models. *JRSS B*, 42(2), 213–220. doi 10.1111/j.2517-6161.1980.tb01122.x.
- Sober, E. (2002). Instrumentalism, Parsimony, and the Akaike Framework. *Philosophy of Science*, 69(S3), S112–S123. doi 10.1086/341839.
- Sober, E. (2015). *Ockham's Razors: A User's Manual*. Cambridge University Press. doi 10.1017/CBO9781107705937.
- Stanford, P. K. (2006). *Exceeding Our Grasp: Science, History, and the Problem of Unconceived Alternatives*. Oxford University Press. doi 10.1093/0195174089.001.0001.
- Stone, M. (1977). An Asymptotic Equivalence of Choice of Model by Cross-Validation and Akaike's Criterion. *JRSS B*, 39(1), 44–47. doi 10.1111/j.2517-6161.1977.tb01603.x.
- Takeuchi, K. (1976). Distribution of Information Statistics and a Criterion of Model Fitting. *Suri-Kagaku*, 153, 12–18. (In Japanese; second-hand.)
- Yao, Y., Vehtari, A., Simpson, D., & Gelman, A. (2018). Using Stacking to Average Bayesian Predictive Distributions (with Discussion). *Bayesian Analysis*, 13(3), 917–1007. doi 10.1214/17-BA1091.