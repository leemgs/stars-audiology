# Zero-fee SCIE medical/health-informatics journal selection for Paper B

Verified on **2026-12-22** against each publisher's official journal page / Guide
for Authors and (for Elsevier titles) the official APC price list (prices as of
2026-12-02, <https://legacyfileshare.elsevier.com/els_com_pricing/article-publishing-charge.xlsx>).
User requirement: a **medical / health-informatics SCIE (SCI) journal whose
standard subscription (non-OA) route costs ₩0 at acceptance**; Gold OA journals
and journals with mandatory APC/page charges are excluded.

## Verification table

| Journal (publisher; ISSN) | SCIE / indexing | Subscription route fee | Optional OA APC (official) | Review model | Key format rules (official guide) | Fit for Paper B and main risk | Verdict |
|---|---|---|---|---|---|---|---|
| **Journal of Biomedical Informatics (JBI)** — Elsevier; 1532-0464 | SCIE; IF 5.9 (2025); CiteScore 10.8; AMIA-endorsed | **₩0** (hybrid; subscription route no APC; no page/colour charge listed in guide; colour figures free online) | USD 3,550 / EUR 3,240 / GBP 2,840 / JPY 462,320 (excl. tax) | **Single anonymized** | Research Paper: abstract ≤300 (Objective/Methods/Results/Conclusion); body ≤6,000 words (Introduction, Related Work, Methods, Results, Discussion, Conclusion); ≤8 figures+tables; Statement of Significance (≤150 words); graphical abstract required; cover letter; Declaration of Competing Interest; title page; LaTeX template encouraged; Option C data deposit (GitHub accepted); numbered refs in square brackets; AI declaration before references | Best scope match: "premier methodology journal in biomedical informatics"; topics include clinical decision support, patient safety, NLP, AI/ML. Methodological contribution (contract decomposition + benchmark + ablations) fits; risk: guide says "involvement of healthcare professionals in … evaluation is expected" and we have no clinician involvement; expects comparison with state of the art (we compare rule v1/v2 + MedGemma; no clinician/human comparator) | **1st choice (recommended)** |
| **Computer Methods and Programs in Biomedicine (CMPB)** — Elsevier; 0169-2607 | SCIE; IF 6.4 (2025); CiteScore 11.9 | **₩0** (hybrid; subscription route no APC; no page charge listed; colour free online) | USD 3,320 / EUR 3,030 / GBP 2,660 / JPY 432,370 (excl. tax) | **Single anonymized** | Original research: abstract ≤350 (Background and Objectives, Methods, Results, Conclusions); body ≤3,500 words excluding abstract; refs ≤50; no specific table/figure limit; cover letter with four required points; optional highlights; Option B data; structured sections Introduction/Methods/Results/Discussion/Acknowledgements incl. declarations | Scope explicitly covers computing methodology and software systems for biomedical research and medical practice, including medical informatics, diagnosis and medical record processing. Risk: **3,500-word body limit** (current manuscript is 5,534 words — would need moving detail to supplement); broad engineering audience may see a 37-note author-curated benchmark as narrow; no clinician-involvement requirement (lower desk-reject risk than JBI on that point) | **Alternative 1** |
| **Journal of Medical Systems (JOMS)** — Springer Nature; 0148-5598 | SCIE; IF 8.8 (2025); JCR Q1 Health Care Sciences & Services (7/194) and Medical Informatics (3/54); median 76 days submission→acceptance (journal page) | **₩0** (hybrid; "subscription publishing model (no APC charges apply)"; colour illustrations free of charge) | USD 5,290 / EUR 4,090 / GBP 3,290 (current official page) | **Double anonymous** (publisher site) → requires masked build | Research: main text ≤4,000 words; abstract 150–250 words (submission-guidelines section; types table says ≤300 — keep ≤250); keywords 4–6; TRIPOD+AI checklist; Data Availability Statement required; AI/ML reporting (provenance, labels, splits, baselines, calibration, reproducibility); screenout of "narrow algorithm X vs Y on dataset Z" without real deployment constraints | High visibility and fast median acceptance; fit is clinical informatics systems. Risk: editorial screening prioritizes papers "used in real clinical settings" and explicitly lists narrow "algorithm X vs Y on dataset Z" as a common desk-reject reason — our benchmark-only study is close to that risk; double-anonymous requires masked PDF (we have `main_blinded.pdf`) | **Alternative 2** |
| International Journal of Medical Informatics (IJMI) — Elsevier; 1386-5056 | SCIE; IF 5.0 (2025) | ₩0 (hybrid; subscription route no APC) | USD 3,450 / EUR 3,150 / GBP 2,760 / JPY 449,300 (excl. tax) | Single anonymized | Original research: abstract ≤300; body ≤3,000 words; ≤4 figures; ≤5 tables; IJMI Machine Learning checklist; TRIPOD+AI etc.; single anonymized | **Scope conflict (2026 guide):** "Studies focusing solely on AI, ML, deep learning, or large language models will only be considered when integrated into clinical systems demonstrating impact by robust external validation and comprehensive clinical outcome evaluation." Out of scope: technical model performance without prospective clinical deployment, validated patient/provider outcomes, or a documented Clinical Translation Roadmap; methodological studies without clinical implementation/patient impact. Our study has no deployment/outcomes. Could be reconsidered only after the prospective clinical phases | **Excluded for now (scope)** |
| Artificial Intelligence in Medicine (AIIM) — Elsevier; 0933-3657 | SCIE; IF 7.8 (2025) | ₩0 (hybrid) | USD 3,440 / EUR 3,140 / GBP 2,750 / JPY 448,000 (excl. tax) | Single anonymized | Abstract ≤250; highlights 3–5 bullets ≤85 chars; no fixed body limit listed; LaTeX accepted; Option B data | Scope requires "strong novelty of method and theory related to AI and computer science" and high medical impact; "mere application of well-known … algorithms … is not original research". Our contribution is a safety architecture/benchmark, not a new AI algorithm; clinical assessment of usefulness "strongly recommended" (none here) | **Not shortlisted (novelty risk)** |
| Computers in Biology and Medicine (CBM) — Elsevier; 0010-4825 | **WoS Core Collection coverage discontinued 2025-11-17** (on Hold since April 2024; content after Vol 172 (2024) not indexed — stated on the journal's own 2026 guide page) | n/a | USD 3,080 (excl. tax) | Single anonymized | — | **No longer current SCIE** — fails the user's SCIE requirement | **Excluded (not SCIE)** |
| Methods of Information in Medicine (Thieme; 0026-1270) | SCIE; IF 2.4 (2025) | ₩0 (hybrid; subscription route no APC) | USD 3,620 / EUR 3,390 (optional OA; excl. tax) | Per Thieme policy | Author instructions PDF; ICMJE recommendations; methods in health informatics; lower IF | Good scope fit (methods in health informatics), low fee risk; lower impact and small annual volume; useful safety-net fallback if JBI/CMPB/JOMS all decline | **Fallback** |
| Journal of Healthcare Informatics Research (Springer; 2509-4971) | **ESCI, not SCIE** | ₩0 subscription | USD 3,590 | — | — | Excluded: does not meet SCIE requirement | **Excluded (not SCIE)** |
| Health Informatics Journal (SAGE; 1460-4582) | SCIE | Gold OA only | USD 2,400 | — | — | Excluded: Gold OA APC, not ₩0 | **Excluded (APC)** |
| JMIR / npj Digital Medicine / BMC Medical Informatics and Decision Making / Informatics in Medicine Unlocked | SCIE/ESCI | Gold OA only (APCs) | — | — | — | Excluded: mandatory APC | **Excluded (APC)** |

## Official sources (accessed 2026-12-22)

- JBI Guide for Authors: https://www.sciencedirect.com/journal/journal-of-biomedical-informatics/publish/guide-for-authors
- JBI aims & scope / editorial: https://www.sciencedirect.com/journal/journal-of-biomedical-informatics/about/aims-and-scope
- CMPB Guide for Authors: https://www.sciencedirect.com/journal/computer-methods-and-programs-in-biomedicine/publish/guide-for-authors
- JOMS submission guidelines: https://link.springer.com/journal/10916/submission-guidelines
- JOMS how to publish (subscription/no APC, OA APC): https://link.springer.com/journal/10916/how-to-publish-with-us
- IJMI Guide for Authors: https://www.sciencedirect.com/journal/international-journal-of-medical-informatics/publish/guide-for-authors
- AIIM Guide for Authors: https://www.sciencedirect.com/journal/artificial-intelligence-in-medicine/publish/guide-for-authors
- CBM Guide for Authors (WoS discontinuation notice): https://www.sciencedirect.com/journal/computers-in-biology-and-medicine/publish/guide-for-authors
- Methods of Information in Medicine author guidelines: https://connect.thieme.com/en/journals/methods-of-information-in-medicine/author-guidelines
- Elsevier APC price list (official, 2026-12-02): https://legacyfileshare.elsevier.com/els_com_pricing/article-publishing-charge.xlsx

## Recommendation

**1순위: Journal of Biomedical Informatics (JBI).** It is the only examined
journal whose stated identity is a *methodology* journal in biomedical
informatics, explicitly lists clinical decision support, patient safety, and
natural language processing among its topics, offers a genuine ₩0 subscription
route, uses single-anonymized review (no masked build needed), and permits
6,000 words and 8 displays — enough room for the new verification, ablation and
failure-mode analyses without cutting the manuscript. Its main risk is the
Guide's statement that healthcare-professional involvement in evaluation is
expected; the manuscript addresses this transparently with its limitations and
the staged clinical-translation roadmap rather than claiming clinical validation.

**Alternative 1: Computer Methods and Programs in Biomedicine (CMPB).** Broad
computing-methodology/software scope with no clinician-involvement expectation
and ₩0 subscription route; requires cutting the body to 3,500 words (move
derivation/details to the supplement) and a four-point cover letter.

**Alternative 2: Journal of Medical Systems (JOMS).** Highest IF/Q1 and fast
median acceptance, ₩0 subscription route, but double-anonymous review and an
explicit editorial screen against narrow "algorithm X vs Y on dataset Z"
papers; the existing `main_blinded.pdf` supports its review format.

**Fallback: Methods of Information in Medicine** (SCIE, hybrid ₩0, methods in
health informatics, lower IF 2.4).

## Post-JBI transfer to BSPC (2026-12-23)

JBI declined `JBI-26-4966` on 2026-12-23 (desk reject without external review:
"lack of sufficient novelty" and no in-depth generalizability/clinical-practice
analysis). Through Elsevier's Transfer Your Manuscript service the manuscript
was transferred to **Biomedical Signal Processing and Control (BSPC)** — the
*only* offered suggestion that gives a **Subscription ₩0** route
(ISSN 1746-8094; WoS SCIE; Scopus Q1, CiteScore 13.0; IF 5.7; first decision
median ~10 days; subscription publishing, optional OA APC USD 3,470). The draft
is **BSPC-S-26-28109** (Incomplete Submissions; not yet submitted).

- BSPC Full paper: normally about 5,000 words (current body 5,508); abstract
  fewer than 250 words (244); keywords 1–7; **required highlights** 3–5 bullets
  ≤85 characters; single anonymized review; graphical abstract encouraged.
- Scope risk: BSPC is centred on biomedical signal/image processing. The
  revision adds an explicit "Scope relative to biomedical signals" subsection
  (text-based benchmark, no audio/EEG/ECG/imaging data; contract as a
  data-stream interface that can accept biosignal-derived feature vectors) and
  a BSPC-specific cover letter; no biosignal claim is made.
- See `BSPC_SUBMISSION_CHECKLIST.md` for the item-by-item status.
