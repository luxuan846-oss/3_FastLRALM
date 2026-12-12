"""Ablation figures and table from the r8 result files.

Usage (from the repository root):  python3 experiments/ill/plot_r8_mech.py [--eps 1e-05] [--sigma 1e-03] [--fallback 1e-05_tuned]

Reads   experiments/ill/results/illcond_1e-03_r8_mech_eps{eps}_L{1..8}.npz/.json
Writes  experiments/ill/results/r8_mech/ablation_params_eps{eps}.pdf/.png
            fixed algorithm, varied parameters: one column per algorithm
        experiments/ill/results/r8_mech/ablation_algos_eps{eps}.pdf/.png
            fixed parameters (fixed rho, large s), varied algorithm
Prints  one table row per line: oracle calls to reach eps, final stationarity, feasibility and objective.
Rows of both figures: stationarity residual and feasibility residual.
Each curve is the mean over the five initial points; the band is the min-max range.
"""
import argparse
import json
from pathlib import Path

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

RESULTS = Path(__file__).resolve().parent / "results"
ROWS = [("stat", "Stationarity residual"), ("viol", "Feasibility residual")]
C_DEF, C_SFIX, C_RBIG = "#c0392b", "#7f8c8d", "#e67e22"
# Figure A: (column title, [(line, legend label, color, linestyle, linewidth)])
PARAM_COLUMNS = [
    ("Linearized ALM", [(1, r"constant $\rho$", C_DEF, "-", 2.2),
                        (2, r"large $\rho$", C_RBIG, "--", 1.9)]),
    ("LRALM", [(3, r"constant $\rho$, large $s$", C_DEF, "-", 2.2),
               (4, r"constant $\rho$, constant $s$", C_SFIX, ":", 2.1),
               (5, r"large $\rho$, large $s$", C_RBIG, "--", 1.9)]),
    ("Fast LRALM", [(6, r"constant $\rho$, large $s$", C_DEF, "-", 2.2),
                    (7, r"constant $\rho$, constant $s$", C_SFIX, ":", 2.1),
                    (8, r"large $\rho$, large $s$", C_RBIG, "--", 1.9)]),
]
# Figure B: (line, legend label, color, linestyle, linewidth)
ALGO_LINES = [(1, "Linearized ALM", "#8e44ad", "-.", 1.9),
              (3, "LRALM", "#1f4fd6", "--", 1.9),
              (6, "Fast LRALM", "#c0392b", "-", 2.4)]

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "Times", "DejaVu Serif"],
    "mathtext.fontset": "stix",
    "font.size": 11,
    "axes.linewidth": 0.8,
    "legend.frameon": True,
    "legend.fancybox": False,
    "legend.edgecolor": "black",
    "legend.fontsize": 10.5,
})


def load(tag):
    data = {}
    for i in range(1, 9):
        f_npz, f_json = RESULTS / f"{tag}_L{i}.npz", RESULTS / f"{tag}_L{i}.json"
        if not (f_npz.is_file() and f_json.is_file()):
            print(f"[warn] line {i} missing: {f_npz.name}")
            continue
        with open(f_json) as f:
            data[i] = (np.load(f_npz), json.load(f))
    return data


def curves(D, i, seeds, key):
    """Calls, mean and min-max band over the initial points; omit exact zeros on log plots."""
    calls = D[f"L{i}|{seeds[0]}|calls"]
    ys = np.array([np.nan_to_num(D[f"L{i}|{sd}|{key}"].astype(float), nan=np.inf, posinf=np.inf) for sd in seeds])
    ys = np.where(ys > 0, np.minimum(ys, 1e6), np.nan)
    with np.errstate(all="ignore"):
        m = np.nanmean(ys, axis=0)
        lo = np.nanmin(ys, axis=0)
        hi = np.nanmax(ys, axis=0)
    return calls, m, lo, hi


def draw(ax, data, lines, key, eps):
    for i, label, col, ls, lw in lines:
        if i not in data:
            continue
        D, S = data[i]
        x, m, lo, hi = curves(D, i, S["seeds"], key)
        ax.plot(x, m, color=col, linestyle=ls, linewidth=lw, label=label)
        ax.fill_between(x, lo, hi, color=col, alpha=0.12, linewidth=0)
    ax.axhline(eps, color="black", linestyle="--", linewidth=0.9)
    ax.set_yscale("log")
    ax.grid(True, which="major", linewidth=0.4, alpha=0.5)


def load_with_fallback(sig_tag, eps_tag, fallback):
    data = load(f"illcond_{sig_tag}_r8_mech_eps{eps_tag}")
    if fallback:
        fb = load(f"illcond_{sig_tag}_r8_mech_eps{fallback}")
        for i in fb:
            if i not in data:
                data[i] = fb[i]
                print(f"[{sig_tag}] L{i} taken from {fallback}")
    return data


def _format_sigma_tex(sig_tag):
    exp = sig_tag.replace("1e-0", "-").replace("1e-", "-")
    return rf"\sigma_{{\min}} = 10^{{{exp}}}" if sig_tag.startswith("1e") else sig_tag


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--eps", default="1e-05")
    ap.add_argument("--sigma", default="1e-03")
    ap.add_argument("--pair-sigma", default=None,
                    help="second sigma tag to produce a combined 2x2 ablation_algos figure")
    ap.add_argument("--fallback", default=None,
                    help="eps tag whose files fill the lines missing from --eps, e.g. 1e-05_tuned")
    args = ap.parse_args()
    eps_tag, sig_tag = args.eps, args.sigma
    out_mid = "" if sig_tag == "1e-03" else f"_{sig_tag}"
    data = load_with_fallback(sig_tag, eps_tag, args.fallback)
    if not data:
        raise SystemExit(f"no result files illcond_{sig_tag}_r8_mech_eps{eps_tag}_L*.npz in {RESULTS}")
    eps = next(iter(data.values()))[1]["eps"]
    out = RESULTS / "r8_mech"
    out.mkdir(parents=True, exist_ok=True)

    fig, axes = plt.subplots(2, 3, figsize=(10.2, 4.8), sharex=True, sharey="row")
    for c, (title, lines) in enumerate(PARAM_COLUMNS):
        for r, (key, ylabel) in enumerate(ROWS):
            ax = axes[r, c]
            draw(ax, data, lines, key, eps)
            if r == 0:
                ax.set_title(title)
                ax.set_ylim(bottom=1e-14)
                ax.legend(loc="lower left", fontsize=9.2, handlelength=1.25,
                          handletextpad=0.45, borderpad=0.25, labelspacing=0.22, frameon=True)
            else:
                ax.set_xlabel("Oracle calls")
            if c == 0:
                ax.set_ylabel(ylabel)
    fig.tight_layout()
    for ext in ("pdf", "png"):
        fig.savefig(out / f"ablation_params{out_mid}_eps{eps_tag}.{ext}", dpi=200, bbox_inches="tight")
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(9.2, 3.5), sharex=True)
    for ax, (key, ylabel) in zip(axes, ROWS):
        draw(ax, data, ALGO_LINES, key, eps)
        ax.set_xlabel("Oracle calls")
        ax.set_ylabel(ylabel)
    axes[0].legend(loc="upper right")
    fig.tight_layout()
    for ext in ("pdf", "png"):
        fig.savefig(out / f"ablation_algos{out_mid}_eps{eps_tag}.{ext}", dpi=200, bbox_inches="tight")
    plt.close(fig)
    print("saved", out / f"ablation_params{out_mid}_eps{eps_tag}.pdf", "and", out / f"ablation_algos{out_mid}_eps{eps_tag}.pdf")

    if args.pair_sigma:
        data2 = load_with_fallback(args.pair_sigma, eps_tag, args.fallback)
        if data2:
            fig, axes = plt.subplots(2, 2, figsize=(9.2, 4.6), sharex=True)
            for row, (st, d_row) in enumerate(((sig_tag, data), (args.pair_sigma, data2))):
                sig_tex = _format_sigma_tex(st)
                for col, (key, ylabel) in enumerate(ROWS):
                    ax = axes[row, col]
                    draw(ax, d_row, ALGO_LINES, key, eps)
                    if row == 0:
                        ax.set_title(ylabel)
                    if row == 1:
                        ax.set_xlabel("Oracle calls")
                    if col == 0:
                        ax.set_ylabel(rf"${sig_tex}$")
            axes[0, 0].legend(loc="upper right", fontsize=10.5, frameon=True)
            fig.tight_layout()
            for ext in ("pdf", "png"):
                fig.savefig(out / f"ablation_algos_combined_eps{eps_tag}.{ext}", dpi=200, bbox_inches="tight")
            plt.close(fig)
            print("saved", out / f"ablation_algos_combined_eps{eps_tag}.pdf")

    print("\nline | label | calls to eps (mean over seeds that reach eps; reached/total) | stationarity | feasibility | objective")
    for i in sorted(data):
        S = data[i][1]
        hits = [v for v in S["calls_to_eps"]["values"] if np.isfinite(v)]
        calls = f"{np.mean(hits):.0f} ({len(hits)}/{len(S['seeds'])})" if hits else f"not reached (0/{len(S['seeds'])})"
        print(f"L{i} | {S['label']} | {calls} | {S['stat']['mean']:.2e} | {S['viol']['mean']:.2e} | {S['obj']['mean']:.5f}")


if __name__ == "__main__":
    main()
