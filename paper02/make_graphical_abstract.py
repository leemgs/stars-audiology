#!/usr/bin/env python3
"""Build the JBI submission graphical abstract (PNG + PDF).

Factual content only: the pipeline and the three measured end-to-end recall
values (56%, 78%, 100%) on the 37 author-curated free-text cases. Requires
matplotlib. Output: graphical_abstract.png (1600x900 px) and .pdf.
"""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

HERE = Path(__file__).resolve().parent

fig = plt.figure(figsize=(16, 9), dpi=100)
fig.patch.set_facecolor("white")
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 16)
ax.set_ylim(0, 9)
ax.axis("off")

# Title
ax.text(0.5, 8.45, "A Deterministic Referral-Safety Contract for Medical-LLM Extraction",
        fontsize=27, fontweight="bold", ha="left", va="center", color="#102a43")
ax.text(0.5, 7.9, "SAFE-EAR  |  Open benchmark: 71 author-curated cases (34 structured, 37 free text), no patient data",
        fontsize=16, ha="left", va="center", color="#486581")

# Pipeline boxes (left side)
def box(x, y, w, h, title, sub, fc="#f0f4f8", ec="#334e68", bold=True):
    p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.08,rounding_size=0.18",
                       linewidth=2, edgecolor=ec, facecolor=fc)
    ax.add_patch(p)
    ax.text(x + w / 2, y + h * 0.63, title, ha="center", va="center",
            fontsize=14.5, fontweight="bold" if bold else "normal", color="#102a43")
    if sub:
        ax.text(x + w / 2, y + h * 0.28, sub, ha="center", va="center",
                fontsize=11.5, color="#334e68")

def arrow(x1, y1, x2, y2):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>",
                                 mutation_scale=22, linewidth=2.2, color="#334e68"))

box(0.5, 5.55, 2.55, 1.45, "Clinical / free-text note", "\"my right ear stopped working\"")
box(3.45, 5.55, 2.75, 1.45, "Schema-constrained", "extractor (rule or LLM)")
box(6.6, 5.55, 2.35, 1.45, "Typed fields +", "8 red-flag features")
box(9.35, 5.55, 2.75, 1.45, "Deterministic layer", "7 guideline rules\n(logical OR)")
arrow(3.05, 6.28, 3.45, 6.28)
arrow(6.20, 6.28, 6.60, 6.28)
arrow(8.95, 6.28, 9.35, 6.28)

box(12.55, 6.85, 3.0, 1.05, "URGENT referral", "rule fires; overrides\nANY model score",
    fc="#ffe3e3", ec="#c92a2a")
box(12.55, 4.85, 3.0, 1.05, "Routine (research only)", "no rule fires; clinician review",
    fc="#e3fafc", ec="#0b7285")
arrow(12.10, 6.55, 12.55, 7.25)
arrow(12.10, 6.05, 12.55, 5.35)
ax.text(11.95, 6.95, "rule fires", fontsize=10.5, color="#c92a2a", ha="right")
ax.text(11.95, 5.55, "no rule", fontsize=10.5, color="#0b7285", ha="right")

# Key results (bottom)
ax.text(0.5, 4.15, "Extraction, not the rule layer, governs end-to-end safety",
        fontsize=20, fontweight="bold", ha="left", va="center", color="#102a43")
ax.text(0.5, 3.72, "End-to-end red-flag recall on identical 37 free-text notes (18 urgent, 19 benign)",
        fontsize=13.5, ha="left", va="center", color="#486581")

labels = ["Rule-based v1\n(naive)", "MedGemma-4B\n(open LLM)", "Rule-based v2\n(in-sample tuned)"]
values = [56, 78, 100]
colors = ["#f76707", "#1e3a8a", "#2b8a3e"]
xs = [0.9, 4.7, 8.5]
for x, lab, val, c in zip(xs, labels, values, colors):
    ax.add_patch(FancyBboxPatch((x, 0.95), 3.15, 2.25 * val / 100,
                                boxstyle="round,pad=0.02,rounding_size=0.10",
                                linewidth=0, facecolor=c))
    ax.text(x + 1.575, 0.95 + 2.25 * val / 100 + 0.25, f"{val}%",
            ha="center", va="bottom", fontsize=22, fontweight="bold", color=c)
    ax.text(x + 1.575, 0.50, lab, ha="center", va="center", fontsize=12.5, color="#102a43")

# Right-side key facts panel
ax.add_patch(FancyBboxPatch((12.55, 0.95), 3.0, 3.25, boxstyle="round,pad=0.08,rounding_size=0.18",
                            linewidth=2, edgecolor="#334e68", facecolor="#f8f9fa"))
ax.text(12.75, 3.82, "What the contract\nguarantees", fontsize=12.5, fontweight="bold", color="#102a43", va="top")
facts = [
    "• Fired rule cannot be\n  suppressed by any score",
    "• Monotone override verified\n  over all 256 feature vectors",
    "• Structured coverage:\n  19/19 urgent, 15/15 benign",
    "• Combined tinnitus+asymmetry\n  rule prevents over-referral",
    "• 4/18 MedGemma misses show\n  residual risk sits in extraction",
]
y = 3.18
for f in facts:
    ax.text(12.75, y, f, fontsize=10.8, color="#243b53", va="top")
    y -= 0.44

ax.text(0.5, 0.16, "Author-curated/synthetic benchmark; no patient data. Reported numbers are descriptive, in-sample, and not a deployment guarantee.",
        fontsize=10.5, color="#627d98", ha="left", va="center")

fig.savefig(HERE / "graphical_abstract.png", dpi=100)
fig.savefig(HERE / "graphical_abstract.pdf")
print("wrote graphical_abstract.png and graphical_abstract.pdf")
