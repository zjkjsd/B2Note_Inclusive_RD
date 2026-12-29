#!/usr/bin/env python3
"""Control-region data/MC comparisons before and after the generic-BBbar tuning.

Redraws, at note size, the binned results that the analysis repository
(zjkjsd/inclusive_R_D) commits in BBbkg_weights/:
  bbbar_tuning_<TAG>_v3_bins.csv   M^2_miss and p_D + p_ell (not fitted)
  bbbar_tuning_<TAG>_terms.csv     3D fit bins in p_D, p_ell, cos(theta);
                                   projected here on each axis
Nothing is recomputed: data and predictions are the committed bin contents.
The lower panels show data/MC; the error bars are the data statistical
uncertainty only.

Usage: python3 scripts/plot_bbbar_tuning.py <path to BBbkg_weights>
Output: figures/CR_<region>-<DMsr|DMsb>_<channel>_<variable>_prePostTuning_run12.pdf
"""
import pathlib
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

TAG = "kinematic-3d_CC+WC_run1+run2_nominal_b7_pid2_trim_fdtilt_mx"
OUT = pathlib.Path(__file__).resolve().parent.parent / "figures"
INTERVALS = {"win": ("DMsr", "$D$-mass signal region"),
             "sb": ("DMsb", "$D$-mass sidebands")}
CHANNELS = {"e": "$e$", "mu": r"$\mu$"}
MONITOR = {"v3-missm2": ("mm2", r"$M^2_{\mathrm{miss}}$ [GeV$^2/c^4$]"),
           "v3-pdl": ("pDL", r"$|\vec{p}^{\,*}_D| + |\vec{p}^{\,*}_\ell|$ [GeV$/c$]")}
FITTED = {"D_CMS_p": ("pD", r"$|\vec{p}^{\,*}_D|$ [GeV$/c$]"),
          "ell_CMS_p": ("pL", r"$|\vec{p}^{\,*}_\ell|$ [GeV$/c$]"),
          "B0_CMS_cos_angle_0_1": ("cosDL", r"$\cos\theta^{*}_{D\ell}$")}
BLUE, GRAY, INK = "#2a78d6", "#7a7974", "#0b0b0b"


def draw(edges, data, before, after, xlabel, title, path):
    fig, (ax, rx) = plt.subplots(
        2, 1, figsize=(3.3, 2.9), sharex=True,
        gridspec_kw=dict(height_ratios=[3, 1], hspace=0.07))
    fig.subplots_adjust(left=0.19, right=0.97, top=0.91, bottom=0.16)
    mid = 0.5 * (edges[1:] + edges[:-1])
    ax.stairs(before, edges, color=GRAY, ls="--", lw=1.2, label="MC before tuning")
    ax.stairs(after, edges, color=BLUE, lw=1.4, label="MC after tuning")
    ax.errorbar(mid, data, yerr=np.sqrt(data), fmt="o", ms=3, lw=0.8, color=INK,
                label="Data")
    ax.set_ylim(0, 1.38 * max(data.max(), before.max(), after.max()))
    ax.set_ylabel("Candidates / bin")
    ax.set_title(title, fontsize=8, pad=4)
    ax.legend(frameon=False, fontsize=7, loc="upper right", ncol=2,
              columnspacing=1.0, handlelength=1.6)
    rx.axhline(1, color=INK, lw=0.6)
    for pred, color, marker, fill in ((before, GRAY, "x", GRAY), (after, BLUE, "o", BLUE)):
        ok = (pred > 0) & (data > 0)
        rx.errorbar(mid[ok], (data / np.where(ok, pred, 1))[ok],
                    yerr=(np.sqrt(data) / np.where(ok, pred, 1))[ok],
                    fmt=marker, ms=3, lw=0.8, color=color, mfc=fill)
    rx.set_ylim(0.2, 1.8)
    rx.set_yticks([0.5, 1.0, 1.5])
    rx.set_ylabel("Data / MC")
    rx.set_xlabel(xlabel)
    fig.align_ylabels()
    fig.savefig(path, metadata={"CreationDate": None})
    plt.close(fig)


def main(folder):
    folder = pathlib.Path(folder)
    plt.rcParams.update({"font.family": "serif", "mathtext.fontset": "cm",
                         "font.size": 8, "xtick.direction": "in",
                         "ytick.direction": "in", "xtick.top": True,
                         "ytick.right": True})
    v3 = pd.read_csv(folder / f"bbbar_tuning_{TAG}_v3_bins.csv")
    terms = pd.read_csv(folder / f"bbbar_tuning_{TAG}_terms.csv")
    n = 0
    for region in ("CC-comb", "WC-comb"):
        for iv, (iv_name, iv_label) in INTERVALS.items():
            for ch, ch_label in CHANNELS.items():
                term = f"{region}_{iv}_{ch}"
                title = f"{region}, {ch_label} channel, {iv_label}"
                stem = f"CR_{region.replace('-', '')}-{iv_name}_{ch}"
                if iv == "win":
                    for model, (name, xlabel) in MONITOR.items():
                        b = v3[(v3.model == model) & (v3.term == term)].sort_values("i0")
                        # bins with no data and no MC are absent from the CSV
                        step = b.hi0.values[0] - b.lo0.values[0]
                        origin = b.lo0.values[0] - step * b.i0.values[0]
                        b = b.set_index("i0").reindex(range(b.i0.max() + 1))
                        edges = origin + step * np.arange(len(b) + 1)
                        assert np.allclose(b.lo0.dropna(), edges[:-1][b.lo0.notna()])
                        b = b.fillna({"data": 0, "pred_before": 0, "pred_after": 0})
                        draw(edges, b.data.values, b.pred_before.values,
                             b.pred_after.values, xlabel, title,
                             OUT / f"{stem}_{name}_prePostTuning_run12.pdf")
                        n += 1
                t = terms[(terms.term == term) & terms.in_fit]
                for axis, (name, xlabel) in FITTED.items():
                    g = t.groupby([f"{axis}_lo", f"{axis}_hi"])[
                        ["data", "pred_before", "pred_after"]].sum().reset_index()
                    edges = np.append(g[f"{axis}_lo"].values, g[f"{axis}_hi"].values[-1])
                    draw(edges, g.data.values, g.pred_before.values,
                         g.pred_after.values, xlabel, title,
                         OUT / f"{stem}_{name}_prePostTuning_run12.pdf")
                    n += 1
    print(f"wrote {n} figures")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
