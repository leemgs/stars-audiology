# Cover Letter

**December 18, 2026**

To the Editor-in-Chief
*Journal of the American Medical Informatics Association*

**Re: "A Deterministic Referral-Safety Contract for Medical-LLM Extraction of Time-Critical Otologic Symptoms: An Open Benchmark Evaluation" — Manuscript ID amiajnl-2026-021972 (resubmission after return for author attention)**

Dear Editor,

I am resubmitting the above manuscript (manuscript ID amiajnl-2026-021972) after
the editorial office returned it for author attention on 18 December 2026. I
have addressed each requested point without beginning a new submission:

1. **Title page.** The title page now states the author's highest academic
   degree (Ph.D.) and identifies the corresponding author with full contact
   details: name, affiliation, postal address, e-mail address, and telephone
   number.
2. **Main manuscript file.** The main manuscript is uploaded as the compiled
   PDF (`main.pdf`), together with the raw LaTeX source files as supplementary
   files, as permitted by the editorial office for LaTeX submissions.
3. **Generative-AI disclosure.** The expanded statement is included in the
   submission system metadata, in this cover letter, and in the
   Acknowledgements section of the main manuscript. It states the exact tool
   and model version, how the tool was used, and my role in directing,
   reviewing, and verifying the AI-assisted output.
4. **Corresponding-author e-mail.** The corresponding author's e-mail address in
   the main document (byline, title page, and Declarations) now reads
   leemgs@gmail.com, exactly matching the e-mail address declared for the
   corresponding author in the submission system.

The manuscript is submitted for consideration as a Research and Applications
article. SAFE-EAR examines a narrow safety-engineering question: how can a
probabilistic text extractor be composed with a deterministic rule layer so that
an extracted red flag cannot subsequently be suppressed by a reassuring model
score?

The main contribution is a contract-based decomposition. The software invariant
(a fired rule forces the urgent path) is evaluated separately from the extraction
assumption (the relevant feature must first be represented correctly). This
prevents perfect execution of rule logic from being reported as complete
end-to-end safety. In the 37 author-curated free-text cases, recall was 56%
(10/18) for a naive rule extractor, 78% (14/18) for MedGemma-4B, and 100%
(18/18) for an explicitly in-sample tuned rule reference. All systems used the
same schema, adapter, final rules, and metrics. A post hoc probe reported in the
manuscript and the supplement shows that both rule references also fail when a
note combines past history with an acute symptom, which is the failure class a
single-concern benchmark cannot expose.

The manuscript may interest JAMIA readers because it provides an executable
method for localizing safety failures at the boundary between clinical language
understanding and auditable decision logic. The benchmark, rules, adapter,
metrics, tests, and model runner are released at
<https://github.com/leemgs/stars-audiology>.

I have deliberately bounded the claims. The 71 cases are author-curated or
synthetic, not patient records; there was no independent clinical adjudication;
only one medical-LLM checkpoint and 18 urgent text cases were evaluated; and the
tuned rule extractor is not an external comparator. Accordingly, the paper makes
no clinical-effectiveness, transportability, fairness, or model-superiority
claim. Its proposed next step is a locked pilot on consecutively sampled,
deidentified notes with two clinical annotators and adjudication. Reporting
follows TRIPOD+AI, and the completed item-by-item checklist is supplied with the
submission as an online-only file.

The manuscript is 3,493 words of main text with a 174-word structured abstract,
4 tables, 1 figure, and 14 references, within the Research and Applications
limits. An online-only supplement provides the rule specification (Table S1),
per-feature metrics for all three systems (Table S2), the exact extraction prompt
and target schema (Table S3), and the post hoc historical-context probe
(Table S4). I request publication under the standard subscription licence and do
not request open access.

**Related manuscript.** The companion STARS survey analysis that motivates this
paper is a separate manuscript for an audiology journal. The two papers share no
data, participants, or results; this manuscript cites the companion study only as
motivation, and the safety component reported here was not evaluated there. I can
make the companion manuscript available to the editor on request.

This computational study used no human-subjects data. I am the sole author, have
approved the manuscript, and accept responsibility for its content. I declare no
competing interests and no external funding. The manuscript is original and is
not under consideration elsewhere.

**Generative AI disclosure.** During the preparation of this manuscript I used
Claude Code (Anthropic), an AI coding assistant running the Claude Sonnet 5.5
model, for three purposes: (1) language editing and copy-editing of the
manuscript text; (2) LaTeX typesetting, reference formatting, and preparation of
the manuscript files; and (3) drafting and scaffolding of the evaluation code,
unit tests, and documentation. I conceived and designed the study, directed all
use of the tool, reviewed and verified all AI-assisted text, code, tables, and
results, and I take full responsibility for the content of the manuscript and
the integrity of the work. No AI-generated text was used as data, as a label, or
as independent annotation. The same statement appears in the Acknowledgements
section of the manuscript.

Thank you for considering the manuscript.

Sincerely,

**Geunsik Lim, Ph.D.**
College of Information and Communication Engineering
Sungkyunkwan University, Republic of Korea
leemgs@gmail.com
ORCID: [0000-0003-1845-7132](https://orcid.org/0000-0003-1845-7132)
