# stars-audiology docs

> Supporting documentation for the two STARS manuscripts in this repository. Today it holds one reference audit that tells authors and reviewers whether every citation in Paper A (`paper/`) and Paper B (`paper02/`) is real, correct and in sync.

![STARS reference audit dashboard: 51 entries checked, 49 verified unchanged, 2 fixed, 0 fabricated or retracted](figures/reference-audit-dashboard.svg)

<sub>📊 Reference-audit dashboard (<a href="figures/make_figures.py"><code>figures/make_figures.py</code></a>): KPIs quoted from the audit §1; breakdowns 산출 from its §3 rows. Per-entry status: <a href="reference_audit_2026-12-31.md#status-board--every-entry-grouped-by-outcome">status board</a>.</sub>

## At a glance

| Item | Value | Source |
|---|---|---|
| Documents | **1** (reference audit) | this folder |
| Date covered | 2026-12-31 | file name / audit header |
| References checked | **51** (Paper A 18 + Paper B 33) | audit §1 |
| Fixed | **2** entries (Paper A) | audit §1, §2 |
| Fabricated / retracted | **0 / 0** | audit §1 |
| Status | ✅ all entries verified; ⚠️ 6 author-decision notes open (산출) | audit §3, §5 |

## Structure map

```mermaid
flowchart LR
    PA["paper/<br/>Paper A - STARS<br/>references_manual.tex + references.bib"] --> AUD["docs/reference_audit_2026-12-31.md"]
    PB["paper02/<br/>Paper B - SAFE-EAR<br/>main.tex thebibliography"] --> AUD
    AUD --> FIX["§2 fixes<br/>mirrored in both Paper A files"]
    AUD --> NOTES["§5 author-decision notes"]
    FIX --> BUILD["§6 rebuild + PDF diff"]
```

## Document catalog

| Document | What it contains | Date | Read it when |
|---|---|---|---|
| [reference_audit_2026-12-31.md](reference_audit_2026-12-31.md) | Live Crossref / OpenAlex / doi.org / PubMed check of all 51 entries, before/after table for the 2 fixes, citation-sync and build verification, open author notes | 2026-12-31 | before submission or revision, or when a reviewer questions a citation |
| [figures/reference-audit-dashboard.svg](figures/reference-audit-dashboard.svg) | One-picture dashboard of the audit (KPI cards, outcome donut, per-paper bars, identifier and live-check counts); regenerate with [`make_figures.py`](figures/make_figures.py) | 2027-01-02 | for a 10-second status check, or to reuse in slides |

## Where to start

1. **Quick status** — read the *At a glance* table and pie chart at the top of the audit.
2. **What changed** — §2 lists the two Paper A edits with before/after text and evidence.
3. **Still open** — §5 lists the notes that need an author decision (e.g., online-first entries to re-check before submission).
4. **Look up one reference** — expand the §3 tables and search for the bib key.
5. **Check the build** — §6 gives the build command, page counts and PDF diff result.
