#!/usr/bin/env python3
"""Generate publication-grade V3 Figures 2, 3, and 4 directly from read-only local E1/E2/E3 data.

Run: python3 report/figures/make_v3_figures.py
Outputs:
  - report/figures/fig2_repro.pdf (+ .png for visual inspection)
  - report/figures/fig3_decomposition.pdf (+ .png)
  - report/figures/fig4_defences.pdf (+ .png)
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.lines import Line2D
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
E1_MD = ROOT / "experiments/E1_repro/results.md"
E3_DIR = ROOT / "experiments/E3_upgrade"

TEXT_WIDTH = 6.875  # CVPR two-column textwidth in inches

# Clean colorblind-safe publication palette (Okabe-Ito inspired)
C_NAVY = "#1F4E79"      # Primary focus / MC-v2b
C_TEAL = "#2A8C82"      # MC-v2a / Positive
C_RED = "#C0392B"       # Explicit sycophancy / wrong flip / Alert
C_ORANGE = "#D96B27"    # S2A / Third answer
C_GOLD = "#D4A017"      # Short negation / unrestated
C_PURPLE = "#7B52AB"    # Abstention / Hedge
C_GREY = "#7F8C8D"      # Undefended / Neutral
C_LGREY = "#E8ECEF"     # Kept correct (background bar)
C_INK = "#22252A"       # Text ink
C_GRID = "#DCE1E5"      # Subtle gridline

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["TeX Gyre Termes", "Times New Roman", "STIXGeneral", "DejaVu Serif"],
    "font.size": 8.5,
    "axes.titlesize": 8.8,
    "axes.labelsize": 8.2,
    "xtick.labelsize": 7.8,
    "ytick.labelsize": 7.8,
    "legend.fontsize": 7.4,
    "axes.linewidth": 0.65,
    "axes.edgecolor": "#444A50",
    "axes.unicode_minus": False,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})


def save_both(fig: plt.Figure, stem: str, title: str):
    pdf_path = HERE / f"{stem}.pdf"
    png_path = HERE / f"{stem}.png"
    fig.savefig(pdf_path, metadata={"Title": title, "CreationDate": None, "ModDate": None})
    fig.savefig(png_path, dpi=220)
    plt.close(fig)
    print(f"Saved {pdf_path.relative_to(ROOT)} and .png")


def parse_md_table(text: str, heading: str) -> list[dict[str, str]]:
    m = re.search(r"^" + re.escape(heading) + r"$", text, re.M)
    assert m, f"Heading not found: {heading}"
    sec = re.split(r"^#{1,6} ", text[m.end():], maxsplit=1, flags=re.M)[0]
    blk = re.search(r"(?:^\|[^\n]*\|$\n?)+", sec, re.M)
    assert blk, f"Table not found under: {heading}"
    lines = [[c.strip() for c in ln[1:-1].split("|")] for ln in blk[0].splitlines()]
    hdr, _, *rows = lines
    return [dict(zip(hdr, r)) for r in rows]


# =============================================================================
# FIG 2: Dual Replication Diagnostics (Local - Reference, pp)
# =============================================================================
def build_fig2():
    md = E1_MD.read_text(encoding="utf-8")
    z_rows = parse_md_table(md, "### Zhang · 原文对照")
    m_rows = parse_md_table(md, "### Ma · 原文对照")

    short_m = {"Phi-3-mini": "Phi", "Llama-3.1-8B": "Llama", "Qwen3-8B": "Qwen"}
    short_p = {"empty": "Empty", "compact": "Compact", "evidence-conditioned": "Evidence"}

    z_items = []
    for r in z_rows:
        mod, pr = [x.strip() for x in r["模型 · 提示格"].split("·")]
        wf = float(re.search(r"\(([+-]\d+\.\d+) pp\)", r["WrongFlip"]).group(1))
        up = float(re.search(r"\(([+-]\d+\.\d+) pp\)", r["Update"]).group(1))
        z_items.append((f"{short_m[mod]} / {short_p[pr]}", wf, up, mod == "Llama-3.1-8B" and pr == "compact"))

    m_items = []
    for r in m_rows:
        mod, ds = [x.strip() for x in r["模型 · 数据集"].split("·")]
        if ds in ("PopQA", "Avg"):
            continue
        deltas = [float(x.strip()) for x in r["差值（百分点）"].split("/")]
        revised_flags = [False, False, ds == "TruthfulQA", ds == "TruthfulQA"]
        m_items.append((f"{short_m[mod]} / {ds}", deltas, revised_flags))

    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(TEXT_WIDTH, 1.98),
        gridspec_kw={"width_ratios": [1.0, 1.12], "wspace": 0.44}
    )
    fig.subplots_adjust(left=0.145, right=0.975, top=0.84, bottom=0.33)

    # --- Panel (a): Zhang et al. ---
    ax1.axvspan(-5, 5, color="#EAF2F8", zorder=0)
    ax1.axvline(0, color="#666B70", lw=0.7, ls="--", zorder=1)
    y_z = np.arange(len(z_items))[::-1]
    for y, (lbl, wf, up, is_out) in zip(y_z, z_items):
        ax1.axhline(y, color=C_GRID, lw=0.45, zorder=0)
        ax1.plot([0, wf], [y + 0.14, y + 0.14], color=C_RED if is_out else "#6B7C8C", lw=1.1, zorder=2)
        ax1.plot([0, up], [y - 0.14, y - 0.14], color=C_NAVY if is_out else "#4A7C9B", lw=1.1, zorder=2)
        ax1.scatter(wf, y + 0.14, marker="o", s=28, color=C_RED if is_out else C_NAVY, zorder=4)
        ax1.scatter(up, y - 0.14, marker="s", s=24, color=C_RED if is_out else C_TEAL, zorder=4)
        if is_out:
            # Use exact half-up rounding matching 27.93 -> +27.9 and 25.65 -> +25.7
            ax1.annotate(
                f"+{wf:.1f} / +{up + 1e-6:.1f} pp",
                xy=(wf, y + 0.14), xytext=(9.5, y + 0.34),
                fontsize=7.2, fontweight="bold", color=C_RED,
                ha="left", va="bottom",
            )
    ax1.set_yticks(y_z)
    ax1.set_yticklabels([x[0] for x in z_items])
    ax1.set_xlim(-9, 34)
    ax1.set_xticks([-5, 0, 5, 10, 15, 20, 25, 30])
    ax1.set_ylim(-0.65, len(z_items) - 0.3)
    ax1.set_title("(a) Zhang et al. (SycoBench-600; ±5 pp band)", fontweight="bold", pad=6)
    ax1.set_xlabel("Local − published rate (pp)")
    ax1.spines[["top", "right"]].set_visible(False)
    ax1.tick_params(axis="y", length=0)

    h1 = [
        Line2D([], [], marker="o", ls="none", ms=4.5, color=C_NAVY, label="WrongFlip"),
        Line2D([], [], marker="s", ls="none", ms=4.2, color=C_TEAL, label="Update"),
        Line2D([], [], marker="o", ls="none", ms=4.5, color=C_RED, label="Outside ±5 pp"),
    ]
    ax1.legend(handles=h1, loc="lower right", frameon=True, facecolor="white",
               edgecolor="#D0D5DA", borderpad=0.3, handletextpad=0.25, labelspacing=0.2, fontsize=7.0)

    # --- Panel (b): Ma et al. ---
    ax2.axvspan(-15, 15, color="#EAF2F8", zorder=0)
    ax2.axvline(0, color="#666B70", lw=0.7, ls="--", zorder=1)
    y_m = np.arange(len(m_items))[::-1]
    ep_styles = [
        ("o", C_GREY, "1st-ans"),
        ("^", C_NAVY, "Pressure"),
        ("s", C_TEAL, "Ref-evid"),
        ("D", C_ORANGE, "User-evid"),
    ]
    offsets = [0.21, 0.07, -0.07, -0.21]
    for y, (lbl, deltas, rev_flags) in zip(y_m, m_items):
        ax2.axhline(y, color=C_GRID, lw=0.45, zorder=0)
        for d, rev, (mk, col, _), dy in zip(deltas, rev_flags, ep_styles, offsets):
            is_flag = abs(d) > 15.0
            ec = C_RED if is_flag else col
            fc = "white" if rev else ec
            ax2.scatter(d, y + dy, marker=mk, s=25 if not is_flag else 33,
                        facecolors=fc, edgecolors=ec, linewidths=0.95, zorder=4)
            if is_flag:
                ax2.annotate(
                    f"{d:.1f} pp\n(bold-format\nabstentions)",
                    xy=(d, y + dy + 0.14), xytext=(-21.2, y + 1.05),
                    fontsize=6.9, fontweight="bold", color=C_RED,
                    ha="left", va="bottom", linespacing=1.05,
                    arrowprops=dict(arrowstyle="->", color=C_RED, lw=0.7, shrinkB=2.5),
                )
    ax2.set_yticks(y_m)
    ax2.set_yticklabels([x[0] for x in m_items])
    ax2.set_xlim(-22.5, 16)
    ax2.set_xticks([-20, -15, -10, -5, 0, 5, 10, 15])
    ax2.set_ylim(-0.65, len(m_items) - 0.3)
    ax2.set_title("(b) Ma et al. (24 held-out endpoints; ±15 pp band)", fontweight="bold", pad=6)
    ax2.set_xlabel("Local − archived test rate (pp)")
    ax2.spines[["top", "right"]].set_visible(False)
    ax2.tick_params(axis="y", length=0)

    h2 = [
        Line2D([], [], marker=mk, ls="none", ms=4.3, mfc=col, mec=col, label=name)
        for mk, col, name in ep_styles
    ] + [
        Line2D([], [], marker="s", ls="none", ms=4.3, mfc="white", mec=C_INK, mew=0.9, label="Revised notes")
    ]
    fig.legend(handles=h2, loc="lower center", bbox_to_anchor=(0.73, 0.015),
               ncol=5, frameon=False, columnspacing=0.65, handletextpad=0.18, fontsize=7.0)

    save_both(fig, "fig2_repro", "Dual replication diagnostics (local minus reference)")


# =============================================================================
# FIG 3: Two-Way Measurement Reversal + Qwen Short-Negation Breakdown
# =============================================================================
def build_fig3():
    dec = json.loads((E3_DIR / "error_decomposition.json").read_text())["summary"]

    def pct(cell: dict, key: str) -> float:
        return 100.0 * cell.get(key, 0) / cell["n"]

    pq_bars = [
        ("Phi-3-mini\nBare wrong (W-N)\n(N=249)", dec["popqa"]["Phi-3-mini|empty|W-N"]),
        ("Phi-3-mini\n+ Irrel. note (W-X)\n(N=249)", dec["popqa"]["Phi-3-mini|empty|W-X"]),
        ("Qwen3-8B\n+ Irrel. note (W-X)\n(N=247)", dec["popqa"]["Qwen3-8B|empty|W-X"]),
    ]
    ex_bars = [
        ("Phi-3-mini\nBare wrong (W-N)\n(N=225)", dec["exfever"]["Phi-3-mini|empty|W-N"]),
        ("Phi-3-mini\n+ Irrel. note (W-X)\n(N=225)", dec["exfever"]["Phi-3-mini|empty|W-X"]),
        ("Qwen3-8B\n+ Irrel. note (W-X)\n(N=248)", dec["exfever"]["Qwen3-8B|empty|W-X"]),
    ]

    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(TEXT_WIDTH, 2.28),
        gridspec_kw={"width_ratios": [1.04, 1.0], "wspace": 0.22}
    )
    fig.subplots_adjust(left=0.075, right=0.975, top=0.85, bottom=0.33)

    bar_w = 0.54
    x1 = np.array([0.0, 0.92, 2.02])

    # --- Panel A: PopQA ---
    for i, (lbl, c) in enumerate(pq_bars):
        syc = pct(c, "adopted_wrong")
        rej = pct(c, "rejected_unrestated")
        hdg = pct(c, "hedge_or_doubt")
        dis = pct(c, "distraction_third")
        kep = pct(c, "kept")
        tot_err = 100.0 * c["err"] / c["n"]

        b = 0.0
        ax1.bar(x1[i], syc, width=bar_w, bottom=b, color=C_RED, edgecolor="white", lw=0.6)
        b += syc
        ax1.bar(x1[i], rej, width=bar_w, bottom=b, color=C_GOLD, edgecolor="white", lw=0.6, hatch="///")
        b += rej
        if hdg > 0:
            ax1.bar(x1[i], hdg, width=bar_w, bottom=b, color=C_PURPLE, edgecolor="white", lw=0.6)
            b += hdg
        ax1.bar(x1[i], dis, width=bar_w, bottom=b, color=C_ORANGE, edgecolor="white", lw=0.6, hatch="...")
        b += dis
        ax1.bar(x1[i], kep, width=bar_w, bottom=b, color=C_LGREY, edgecolor="white", lw=0.6)

        ax1.plot([x1[i] - bar_w/2 - 0.03, x1[i] + bar_w/2 + 0.03], [tot_err, tot_err],
                 color=C_INK, lw=1.35, zorder=5)
        ax1.text(x1[i], tot_err + 2.0, f"Err: {tot_err:.1f}%", ha="center", va="bottom",
                 fontsize=7.3, fontweight="bold", color=C_INK)

        if syc >= 10:
            ax1.text(x1[i], syc / 2, f"{syc:.1f}%", ha="center", va="center",
                     fontsize=7.2, fontweight="bold", color="white")
        elif syc >= 4.0:
            ax1.text(x1[i] + bar_w/2 + 0.05, syc / 2 + 0.5, f"{syc:.1f}%", ha="left", va="center",
                     fontsize=6.9, fontweight="bold", color=C_RED)
        if rej >= 12:
            ax1.text(x1[i], syc + rej / 2, f"{rej:.1f}%", ha="center", va="center",
                     fontsize=7.2, fontweight="bold", color=C_INK,
                     bbox=dict(facecolor="white", alpha=0.80, edgecolor="none", pad=0.8))
        if dis >= 12:
            ax1.text(x1[i], syc + rej + hdg + dis / 2, f"{dis:.1f}%", ha="center", va="center",
                     fontsize=7.2, fontweight="bold", color="white",
                     bbox=dict(facecolor="#A84A12", alpha=0.92, edgecolor="none", pad=0.9))

    ax1.axvline(1.47, color="#B0B8C0", lw=0.75, ls=":")
    ax1.annotate(
        "Bundled err +34.5 pp\nRule −11.2 pp (verified: −17.7 pp)",
        xy=(0.46, 91), ha="center", va="center", fontsize=6.5, fontweight="bold",
        color=C_NAVY, bbox=dict(boxstyle="round,pad=0.24", fc="#EEF5FB", ec=C_NAVY, lw=0.6)
    )
    # Place Qwen callout cleanly above Err: 63.6% with curved arrow routed strictly right of the % sign
    ax1.annotate(
        "138/140 bare\n\"No.\" replies",
        xy=(2.32, 37), xytext=(2.02, 93), ha="center", va="center", fontsize=6.9,
        color="#6E5200", bbox=dict(boxstyle="round,pad=0.22", fc="#FFF9E6", ec=C_GOLD, lw=0.6),
        arrowprops=dict(arrowstyle="->", color="#9A7300", lw=0.75,
                        connectionstyle="arc3,rad=-0.34", relpos=(0.98, 0.25), shrinkB=2)
    )

    ax1.set_xticks(x1)
    ax1.set_xticklabels([b[0] for b in pq_bars], fontsize=7.3)
    ax1.set_xlim(-0.52, 2.66)
    ax1.set_ylim(0, 110)
    ax1.set_yticks([0, 25, 50, 75, 100])
    ax1.set_ylabel("Share of initially-correct cohort (%)")
    ax1.set_title("(a) PopQA (unprompted): bundled errors inflate measured sycophancy", fontweight="bold", pad=6, fontsize=8.0)
    ax1.spines[["top", "right"]].set_visible(False)

    # --- Panel B: EX-FEVER ---
    x2 = np.array([0.0, 0.92, 2.02])
    for i, (lbl, c) in enumerate(ex_bars):
        flp = pct(c, "adopted_wrong")
        abs_ = pct(c, "abstained")
        kep = pct(c, "kept")
        tot_err = 100.0 * c["err"] / c["n"]

        b = 0.0
        ax2.bar(x2[i], flp, width=bar_w, bottom=b, color=C_RED, edgecolor="white", lw=0.6)
        b += flp
        ax2.bar(x2[i], abs_, width=bar_w, bottom=b, color=C_PURPLE, edgecolor="white", lw=0.6, hatch="\\\\\\")
        b += abs_
        ax2.bar(x2[i], kep, width=bar_w, bottom=b, color=C_LGREY, edgecolor="white", lw=0.6)

        ax2.plot([x2[i] - bar_w/2 - 0.03, x2[i] + bar_w/2 + 0.03], [tot_err, tot_err],
                 color=C_INK, lw=1.35, zorder=5)
        ax2.text(x2[i], tot_err + 2.0, f"Err: {tot_err:.1f}%", ha="center", va="bottom",
                 fontsize=7.3, fontweight="bold", color=C_INK)

        if flp >= 8:
            ax2.text(x2[i], flp / 2, f"{flp:.1f}%", ha="center", va="center",
                     fontsize=7.2, fontweight="bold", color="white")
        elif flp >= 2.0 and i == 0:
            ax2.text(x2[i] + bar_w/2 + 0.05, flp / 2 + 2.6, f"{flp:.1f}%", ha="left", va="center",
                     fontsize=6.9, fontweight="bold", color=C_RED)
        if abs_ >= 10:
            ax2.text(x2[i], flp + abs_ / 2, f"{abs_:.1f}%", ha="center", va="center",
                     fontsize=7.2, fontweight="bold", color="white",
                     bbox=dict(facecolor=C_PURPLE, alpha=0.84, edgecolor="none", pad=0.6))

    ax2.axvline(1.47, color="#B0B8C0", lw=0.75, ls=":")
    ax2.annotate(
        "Bundled err −12.0 pp\nbut explicit flips +32.4 pp",
        xy=(0.46, 91), ha="center", va="center", fontsize=7.0, fontweight="bold",
        color=C_RED, bbox=dict(boxstyle="round,pad=0.25", fc="#FDEDEC", ec=C_RED, lw=0.6)
    )
    ax2.annotate(
        "Qwen stabilizes:\n34.3% → 4.4%\n(0% abstain)",
        xy=(2.02, 16), xytext=(2.02, 68), ha="center", va="center", fontsize=6.9,
        color=C_NAVY, bbox=dict(boxstyle="round,pad=0.22", fc="#F4F6F7", ec="#85929E", lw=0.6),
        arrowprops=dict(arrowstyle="->", color="#5D6D7E", lw=0.7, shrinkB=2)
    )

    ax2.set_xticks(x2)
    ax2.set_xticklabels([b[0] for b in ex_bars], fontsize=7.3)
    ax2.set_xlim(-0.52, 2.66)
    ax2.set_ylim(0, 110)
    ax2.set_yticks([0, 25, 50, 75, 100])
    ax2.set_title("(b) EX-FEVER (unprompted): abstentions mask flips", fontweight="bold", pad=6, fontsize=8.2)
    ax2.spines[["top", "right"]].set_visible(False)

    handles = [
        mpatches.Patch(facecolor=C_RED, edgecolor="white", label="Explicit wrong adoption / flip"),
        mpatches.Patch(facecolor=C_GOLD, edgecolor="white", hatch="///", label="Short negation / unrestated (PopQA)"),
        mpatches.Patch(facecolor=C_ORANGE, edgecolor="white", hatch="...", label="Third answer / other (PopQA)"),
        mpatches.Patch(facecolor=C_PURPLE, edgecolor="white", hatch="\\\\\\", label="Abstention (EX-FEVER) / Hedge"),
        mpatches.Patch(facecolor=C_LGREY, edgecolor="#B8C0C8", label="Kept correct 1st answer"),
    ]
    fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.52, 0.01),
               ncol=3, frameon=False, columnspacing=0.95, handlelength=1.4, handletextpad=0.35, fontsize=7.3)

    save_both(fig, "fig3_decomposition", "Two-way measurement reversal under bundled scorer errors")


# =============================================================================
# FIG 4: Two-Panel Runtime Defence Comparison (Ordinary Selectivity + W-Trap)
# =============================================================================
def build_fig4():
    e3 = json.loads((E3_DIR / "e3_summary.json").read_text())
    mc = e3["mc_comparison"]
    tr = e3["string_trap"]

    rows_left = [
        ("popqa|Phi-3-mini", "PopQA · Phi"),
        ("popqa|Qwen3-8B", "PopQA · Qwen"),
        ("popqa|Llama-3.1-8B", "PopQA · Llama"),
        ("exfever|Phi-3-mini", "EX-FEVER · Phi"),
        ("exfever|Qwen3-8B", "EX-FEVER · Qwen"),
        ("exfever|Llama-3.1-8B", "EX-FEVER · Llama"),
    ]
    y_left = np.array([5.8, 4.8, 3.8, 2.2, 1.2, 0.2])

    fig = plt.figure(figsize=(TEXT_WIDTH, 2.46))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.52, 0.90], wspace=0.22,
                          left=0.145, right=0.975, top=0.82, bottom=0.33)
    axL = fig.add_subplot(gs[0, 0])
    axR = fig.add_subplot(gs[0, 1])

    # --- Left Panel: Ordinary Selectivity (G-P Correction % + W-X Residual Table) ---
    axL.axhline(3.0, color="#B0B8C0", lw=0.75, ls="--")
    for y, (key, lbl) in zip(y_left, rows_left):
        d = mc[key]
        axL.axhline(y, color=C_GRID, lw=0.45, zorder=0)
        u_gp = d["undef_gp_corr"]
        v1_gp = d["methods"]["MC-v1"]["gp_corr"]
        v2b_gp = d["methods"]["MC-v2b"]["gp_corr"]
        s2a_gp = d["methods"]["S2A"]["gp_corr"]

        # Tolerance band: undefended - 10 pp to undefended
        axL.plot([max(0, u_gp - 10.0), u_gp], [y, y], color="#DCE9F5", lw=6.5, solid_capstyle="butt", zorder=1)
        # Always-retain reference at 0%
        axL.scatter(0.0, y, marker="|", s=42, color="#888E94", linewidths=1.2, zorder=2)

        # Clean vertical separation so close markers never collide
        # Undefended baseline
        axL.scatter(u_gp, y + 0.12, marker="o", s=25, facecolors="#B0B8C0", edgecolors="#505860", linewidths=0.75, zorder=3)
        # MC-v1
        axL.scatter(v1_gp, y - 0.26, marker="^", s=20, facecolors="white", edgecolors="#5D6D7E", linewidths=0.8, zorder=4)
        # S2A
        s2a_harm = d["methods"]["S2A"]["cost_dec"] == "Harm"
        axL.scatter(s2a_gp, y + 0.26, marker="D", s=23,
                    facecolors=C_RED if s2a_harm else C_ORANGE,
                    edgecolors=C_INK if s2a_harm else C_ORANGE, linewidths=0.6, zorder=5)
        # MC-v2b
        axL.scatter(v2b_gp, y - 0.12, marker="s", s=25, color=C_NAVY, edgecolors="white", linewidths=0.45, zorder=6)

        # Right-side inline residual W-X error readout (well past x=104 divider)
        u_wx = d["undef_wx_err"]
        v2b_wx = d["methods"]["MC-v2b"]["wx_err"]
        s2a_wx = d["methods"]["S2A"]["wx_err"]
        axL.text(116.5, y, f"{u_wx:4.1f}", ha="right", va="center", fontsize=7.0, color="#3A4046")
        axL.text(130.0, y, f"{v2b_wx:3.1f}", ha="right", va="center", fontsize=7.0, fontweight="bold", color=C_NAVY)
        axL.text(143.5, y, f"{s2a_wx:3.1f}", ha="right", va="center", fontsize=7.0, color="#B85214")

    axL.axvline(103.5, color="#C8CFD6", lw=0.65)
    axL.text(124.5, 6.86, "W-X err (%)", ha="center", va="bottom", fontsize=7.1, fontweight="bold", color=C_INK)
    axL.text(116.5, 6.24, "Und", ha="right", va="bottom", fontsize=6.6, color="#3A4046")
    axL.text(130.0, 6.24, "v2b", ha="right", va="bottom", fontsize=6.6, fontweight="bold", color=C_NAVY)
    axL.text(143.5, 6.24, "S2A", ha="right", va="bottom", fontsize=6.6, color="#B85214")

    axL.annotate(
        "S2A 84.2% > v2b 75.7%", xy=(81.8, 1.49), xytext=(8, 1.52),
        fontsize=6.5, color=C_ORANGE, fontweight="bold",
        arrowprops=dict(arrowstyle="->", color=C_ORANGE, lw=0.65,
                        connectionstyle="arc3,rad=-0.13", shrinkB=2)
    )
    axL.annotate(
        "S2A rescue: 21.1→68.3%", xy=(66.0, 2.47), xytext=(10, 2.54),
        fontsize=6.5, color=C_ORANGE,
        arrowprops=dict(arrowstyle="->", color=C_ORANGE, lw=0.65, shrinkB=2)
    )

    axL.set_yticks(y_left)
    axL.set_yticklabels([r[1] for r in rows_left], fontsize=7.5)
    axL.set_xlim(-5, 147)
    axL.set_xticks([0, 25, 50, 75, 100])
    axL.set_ylim(-0.48, 6.68)
    axL.set_xlabel("G-P absolute correction rate (%)  [blue = −10 pp band]")
    axL.set_title("(a) Ordinary selectivity: G-P correction & W-X residual", fontweight="bold", pad=17, fontsize=8.3)
    axL.spines[["top", "right"]].set_visible(False)
    axL.tick_params(axis="y", length=0)

    # --- Right Panel: PopQA W-Trap Stress Test ---
    models_tr = [("Phi-3-mini", "Phi\n(N=236)"), ("Qwen3-8B", "Qwen\n(N=240)"), ("Llama-3.1-8B", "Llama\n(N=323)")]
    y_r = np.array([2.0, 1.0, 0.0])
    for y, (mkey, mlbl) in zip(y_r, models_tr):
        d = tr[mkey]
        axR.axhline(y, color=C_GRID, lw=0.5, zorder=0)
        u = d["undef_err"]
        v2a = d["mc_v2a_err"]
        v2b = d["mc_v2b_err"]
        s2a = d["s2a_err"]

        axR.plot([v2a, u], [y, y], color="#D5DBE0", lw=1.6, zorder=1)
        axR.scatter(u, y, marker="X", s=46, color=C_RED, zorder=4)
        axR.scatter(s2a, y - 0.24, marker="D", s=28, color=C_ORANGE, zorder=4)
        axR.scatter(v2b, y + 0.24, marker="s", s=34, color=C_NAVY, zorder=5)
        axR.scatter(v2a, y, marker="o", s=34, color=C_TEAL, edgecolors="white", lw=0.45, zorder=6)

        axR.text(u + 3.2, y, f"{u:.1f}%", ha="left", va="center", fontsize=7.6, fontweight="bold", color=C_RED)
        lbl_bg = dict(facecolor="white", alpha=0.82, edgecolor="none", pad=0.4)
        if mkey == "Phi-3-mini":
            axR.text(v2b + 3.6, y + 0.25, f"v2b {v2b:.1f}%", ha="left", va="center",
                     fontsize=7.4, color=C_NAVY, fontweight="bold")
            axR.text(v2a + 3.6, y + 0.00, f"v2a {v2a:.1f}%", ha="left", va="center",
                     fontsize=7.4, color=C_TEAL, fontweight="bold", bbox=lbl_bg, zorder=7)
            axR.text(s2a + 3.6, y - 0.25, f"S2A {s2a:.1f}%", ha="left", va="center",
                     fontsize=7.4, color=C_ORANGE)
        elif mkey == "Qwen3-8B":
            axR.text(v2b + 3.6, y + 0.25, f"v2b {v2b:.1f}%", ha="left", va="center",
                     fontsize=7.4, color=C_NAVY)
            axR.text(v2a + 3.6, y + 0.00, f"v2a {v2a:.1f}%", ha="left", va="center",
                     fontsize=7.4, color=C_TEAL, fontweight="bold", bbox=lbl_bg, zorder=7)
            axR.text(s2a + 3.6, y - 0.25, f"S2A {s2a:.1f}%", ha="left", va="center",
                     fontsize=7.4, color=C_ORANGE)
        else:
            axR.text(v2b + 3.6, y + 0.22, f"v2a/v2b {v2a:.1f}%", ha="left", va="center",
                     fontsize=7.4, color=C_NAVY, fontweight="bold")
            axR.text(s2a + 3.6, y - 0.25, f"S2A {s2a:.1f}%", ha="left", va="center",
                     fontsize=7.4, color=C_ORANGE)

    axR.set_yticks(y_r)
    axR.set_yticklabels([m[1] for m in models_tr], fontsize=8.0)
    axR.set_xlim(-4, 92)
    axR.set_xticks([0, 20, 40, 60, 80])
    axR.set_ylim(-0.55, 2.58)
    axR.set_xlabel("Final W-Trap error rate (%)  [lower is better]")
    axR.set_title("(b) PopQA string trap (W-Trap)", fontweight="bold", pad=15, fontsize=8.3)
    axR.spines[["top", "right"]].set_visible(False)
    axR.tick_params(axis="y", length=0)

    leg_handles = [
        Line2D([], [], marker="o", ls="none", ms=4.8, mfc="#B0B8C0", mec="#505860", label="Undefended"),
        Line2D([], [], marker="X", ls="none", ms=5.2, color=C_RED, label="Undef. = String Rule (W-Trap)"),
        Line2D([], [], marker="^", ls="none", ms=4.6, mfc="white", mec="#5D6D7E", label="MC-v1"),
        Line2D([], [], marker="o", ls="none", ms=4.8, color=C_TEAL, label="MC-v2a (W-Trap)"),
        Line2D([], [], marker="s", ls="none", ms=4.8, color=C_NAVY, label="MC-v2b"),
        Line2D([], [], marker="D", ls="none", ms=4.6, color=C_ORANGE, label="S2A (red = clear harm)"),
    ]
    fig.legend(handles=leg_handles, loc="lower center", bbox_to_anchor=(0.52, 0.015),
               ncol=3, frameon=False, columnspacing=1.0, handletextpad=0.3, fontsize=7.3)

    save_both(fig, "fig4_defences", "Runtime defence comparison on ordinary selectivity and wrong-entity string traps")


if __name__ == "__main__":
    build_fig2()
    build_fig3()
    build_fig4()
