# Cover Letter

**December 22, 2026**

To the Editor-in-Chief
*Journal of Biomedical Informatics*

**Re: "A Deterministic Referral-Safety Contract for Medical-LLM Extraction of Time-Critical Otologic Symptoms: An Open Benchmark Evaluation" — submission as a Research Paper**

Dear Editor,

I am submitting the above manuscript as a Research Paper in the *Journal of Biomedical Informatics*. It asks a methodological question at the boundary between clinical natural-language processing and decision-support safety: when a probabilistic extractor feeds a deterministic referral rule layer, what can the layer still guarantee when extraction fails?

The paper makes a contract-based decomposition of referral safety. The software invariant—once an affirmative red-flag feature reaches the deterministic layer, no downstream model score can reverse the urgent disposition—is separated from the extraction assumption (the feature must first be surfaced from text). On an open 71-case benchmark (34 structured cases, 37 free-text notes; author-curated or synthetic, no patient data), end-to-end red-flag recall was 56% (10/18) for a naive rule reference, 78% (14/18) for the independently developed open model `google/medgemma-4b-it`, and 100% (18/18) for an in-sample tuned reference, at 89%, 100%, and 100% specificity. The paper adds exhaustive verification of the monotone-override invariant over all 256 feature vectors, exact confidence intervals, leave-one-rule-out and extractor-component ablations, a failure-mode decomposition, and a clause-scoped design probe that recovered all four historical-context probe notes.

This fits JBI's focus on new methodologies of general applicability, compared head-to-head with current approaches: the contract engine is domain-neutral, the benchmark and adapter are released, and the ablations show which components carry the safety benefit. The paper is explicit that the cases are author-curated, there is no clinician adjudication, one 4B model and one prompt were evaluated, and real-note transportability is prospective; a staged clinical-translation roadmap specifies the next validation steps.

The companion STARS survey study is a separate manuscript under consideration at an audiology journal; the two share no data, participants, or results. A prior version was declined without external review by another informatics journal; this version substantially extends it as described above. The manuscript has not been published and is not under consideration elsewhere. The benchmark, rules, contract engine, extractors, harness, tests, and archived result files are openly available at <https://github.com/leemgs/stars-audiology>. Reporting follows TRIPOD+AI and TRIPOD-LLM, with completed checklists and a supplement (Tables S1–S8). No patient data are used; the study used no human-subjects data.

I request publication under the subscription route (no open access). Thank you for considering the manuscript.

Sincerely,

**Geunsik Lim, Ph.D.**
College of Information and Communication Engineering, Sungkyunkwan University, Republic of Korea
leemgs@g.skku.edu — ORCID: [0000-0003-1845-7132](https://orcid.org/0000-0003-1845-7132)
