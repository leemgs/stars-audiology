# Cover Letter — Biomedical Signal Processing and Control (BSPC)

**December 23, 2026**

To the Editor-in-Chief
*Biomedical Signal Processing and Control*

**Re: "A Deterministic Referral-Safety Contract for Medical-LLM Extraction of Time-Critical Otologic Symptoms: An Open Benchmark Evaluation" — Full paper (Elsevier Transfer; originally JBI-26-4966, now BSPC-S-26-28109)**

Dear Editor,

I submit the above manuscript to the *Biomedical Signal Processing and Control* (BSPC) through the Elsevier Transfer Your Manuscript service (previously JBI-26-4966; BSPC manuscript number BSPC-S-26-28109). It was declined without external review by the *Journal of the American Medical Informatics Association* and then by the *Journal of Biomedical Informatics*, which cited lack of sufficient novelty; the present version is a substantially strengthened revision. I request consideration under the subscription route (no article publishing charge).

The manuscript studies a decision-driving safety contract for a clinical data stream. A schema-constrained extractor maps a free-text symptom narrative to a small boolean risk-feature vector; a deterministic gate then forces urgent referral whenever any guideline rule fires, regardless of any probabilistic score. We make four contributions: (i) a formal account of the contract—override soundness, monotonicity, order invariance, and an explicit extraction bound—verified exhaustively over all 256 feature vectors and all 5,040 rule permutations; (ii) an open two-level benchmark (71 author-curated or synthetic cases, no patient data) on which end-to-end recall was 56%, 78%, and 100% for a naive rule extractor, `google/medgemma-4b-it`, and an in-sample tuned reference; (iii) rule-design and robustness diagnostics—enumeration of 127 rule subsets and tinnitus-rule relaxations, decision-boundary margins, and eight deterministic perturbation stress tests—showing, for example, that four to five rules suffice on this benchmark, that relaxing the combined tinnitus-with-asymmetry rule lowers structured specificity from 100% to 87%, and that one unrelated "History of..." sentence cuts document-level v2 recall to 39% while a clause-scoped probe holds 100%; and (iv) clinical-translation analysis, including measured deterministic-layer latency (about 4 microseconds per note), alert-burden bounds, zero-miss sample-size planning, and structural verification of three explicitly unevaluated portability specifications for neurology, emergency and non-urgent outpatient ENT.

Relative to the JBI submission, this revision adds the formal guarantee account, the exhaustive rule-design enumeration, decision-boundary and error-propagation analyses, the perturbation stress-test suite (new Figure 2), the analytic independence check, the workflow/alert-fatigue/regulatory discussion, the portability analysis, and a transparent statement of scope relative to biosignals.

I should be explicit about scope. The evaluated input is clinical text rather than an acoustic, electrophysiological or imaging biosignal: no audio, EEG, ECG or imaging recordings were collected or processed, and no claim is made about biosignal algorithms. The contract is deliberately a data-stream interface that accepts any boolean feature vector, so features derived from biosignal pipelines—for example audiometric threshold asymmetry, automated otoacoustic-emission or auditory-brainstem-response screening outputs, or EEG/ECG-based detectors—could feed the same gate; that integration would require separate validation. This framing connects the work to BSPC's interest in extracting actionable information from biomedical data streams and driving decisions, feedback and clinical systems, without overstating what was evaluated.

All limitations are stated in the manuscript: the cases are author-curated, there is no clinician adjudication, one 4B open model and one prompt were evaluated, and the benchmark is small and English-language. Reporting follows TRIPOD+AI and TRIPOD-LLM; the benchmark, contract engine, extractors, harness, tests, archived result files and analysis scripts are open at <https://github.com/leemgs/stars-audiology>. A companion STARS survey study shares no data, participants or results with this work, and this manuscript is not under consideration elsewhere. The author declares no competing interests and no specific funding.

Thank you for considering this manuscript for *Biomedical Signal Processing and Control*.

Sincerely,

**Geunsik Lim, Ph.D.**
College of Information and Communication Engineering, Sungkyunkwan University, Republic of Korea
leemgs@g.skku.edu — ORCID: [0000-0003-1845-7132](https://orcid.org/0000-0003-1845-7132)
