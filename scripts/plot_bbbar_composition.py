#!/usr/bin/env python3
"""Note-sized pie charts of the generic-BBbar background composition.

Redraws, for the B2Note, the shares that the analysis repository writes to
csv_output/bbbar_composition_pie_shares_b7.csv
(scripts/tools/export_bbbar_composition.py of zjkjsd/inclusive_R_D).
The shares are pre-tuning: every B decay carries its nominal decay-table
correction c and the model parameters are at their start values.

One figure, text width of the note: columns = regions, rows = channel x side
(the B that produced the D; the B that produced the lepton), one shared legend.

Usage: python3 scripts/plot_bbbar_composition.py <path to the shares CSV>
Output: figures/CR_CCcomb-WCcomb-WCtight-SR_emu_BBbarComposition_MC_preTuning_run12.pdf (and a PNG preview, not committed)
"""
import pathlib
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402

OUT = (pathlib.Path(__file__).resolve().parent.parent / "figures"
       / "CR_CCcomb-WCcomb-WCtight-SR_emu_BBbarComposition_MC_preTuning_run12.pdf")

REGIONS = [("CC-comb", "CC, tuning region"),
           ("WC-comb", "WC, tuning region"),
           ("WC-tight", "WC, lgb_tight"),
           ("SR", "CC, lgb_tight")]
ROWS = [("e", "D", "$e$ channel\n$B$ of the $D$"),
        ("e", "ell", "$e$ channel\n$B$ of the lepton"),
        ("mu", "D", r"$\mu$ channel" "\n" r"$B$ of the $D$"),
        ("mu", "ell", r"$\mu$ channel" "\n" r"$B$ of the lepton")]
# (slice name in the CSV, legend label with the model parameter acting on it)
SLICES = [
    ("Measured hadronic", r"Measured hadronic ($c$)"),
    ("Single charm, unmeasured", r"Single charm, unmeasured ($N_1$, $\varepsilon$)"),
    ("D(*)D̄(*)K* family", r"$D^{(*)}\bar{D}^{(*)}K^{*}$ family ($N_2$, $\theta$)"),
    ("Other double charm, excl.", r"Other double charm, exclusive ($N_2$, $r_s$)"),
    ("Double charm, PYTHIA", r"Double charm, PYTHIA ($N_2$)"),
    ("D(*), D₁, D₂* ℓν (+ τ)", r"$D^{(*)}, D_1, D_2^{*}\,\ell\nu$ ($+\tau\nu$) ($r_{\mathrm{SL}}$)"),
    ("Broad D** and gap ℓν", r"Broad $D^{**}$ and gap $\ell\nu$ ($r_{\mathrm{broad+gap}}$)"),
    ("Other", "Other"),
]
COLORS = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
LABEL_MIN = 0.06  # print the percentage on slices of at least 6 %


def main(csv_path):
    df = pd.read_csv(csv_path)
    known = {s for s, _ in SLICES}
    unknown = set(df["slice"]) - known
    if unknown:
        raise SystemExit(f"slices not in the legend: {sorted(unknown)}")

    plt.rcParams.update({"font.family": "serif", "mathtext.fontset": "cm",
                         "font.size": 8})
    fig, axes = plt.subplots(len(ROWS), len(REGIONS), figsize=(6.3, 6.9))
    fig.subplots_adjust(left=0.13, right=0.99, top=0.89, bottom=0.12,
                        wspace=0.05, hspace=0.12)
    for i, (ch, side, row_label) in enumerate(ROWS):
        for j, (region, note) in enumerate(REGIONS):
            ax = axes[i, j]
            sub = df[(df.channel == ch) & (df.region == region)
                     & (df.side == side)].set_index("slice")["sum_w"]
            vals = [sub.get(s, 0.0) for s, _ in SLICES]
            total = sum(vals)
            wedges, _ = ax.pie(vals, colors=COLORS, startangle=90, counterclock=False,
                               wedgeprops=dict(edgecolor="white", linewidth=0.8))
            for w, v in zip(wedges, vals):
                f = v / total
                if f < LABEL_MIN:
                    continue
                ang = np.deg2rad((w.theta1 + w.theta2) / 2)
                ax.text(0.65 * np.cos(ang), 0.65 * np.sin(ang), f"{100 * f:.0f}%",
                        ha="center", va="center", fontsize=6.5, color="white",
                        fontweight="bold")
            ax.set_aspect("equal")
            if i == 0:
                ax.set_title(f"{region}\n{note}",
                             fontsize=8, pad=3)
            if j == 0:
                ax.text(-1.45, 0, row_label, rotation=90, ha="center", va="center",
                        fontsize=8)
    fig.text(0.56, 0.965, "Pre-tuning (nominal corrections $c$, "
             "model parameters at their start values)", ha="center", fontsize=8.5,
             fontweight="bold")
    handles = [Patch(facecolor=c, edgecolor="none", label=l)
               for c, (_, l) in zip(COLORS, SLICES)]
    fig.legend(handles=handles, loc="lower center", ncol=2, frameon=False,
               fontsize=7.5, handlelength=1.2, columnspacing=1.5,
               bbox_to_anchor=(0.56, 0.0))
    fig.savefig(OUT)
    fig.savefig(OUT.with_suffix(".png"), dpi=150)
    print(f"wrote {OUT}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
