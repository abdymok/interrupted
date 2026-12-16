#!/usr/bin/env python3
"""Kyiv air alerts, Oct 1 - Dec 16 2026. Source of truth: ../herewego.csv (read only).

Run from any directory: python3 plot.py  (needs pandas and matplotlib)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

HERE = Path(__file__).resolve().parent
PARTIAL = pd.Timestamp("2026-12-16")
INK, MUTED, BAR, GRID = "#1a1a1a", "#5c5c5c", "#b8b8b8", "#e6e6e6"
RED = "#c4161c"  # reserved for the Dec. 15 strike marker
STRIKE = pd.Timestamp("2026-12-15")

d = pd.read_csv(HERE.parent / "herewego.csv", parse_dates=["date"]).set_index("date")
assert d.index.equals(pd.date_range("2026-10-01", PARTIAL)), "missing or duplicate days"

out = d[["alerts_started", "alert_duration_hours_union"]].copy()
full = out.loc[out.index < PARTIAL]
# Full seven-day windows only: the first mean falls on Oct 7.
out["alerts_7day_mean"] = full["alerts_started"].rolling(7).mean().round(3)
out["hours_7day_mean"] = full["alert_duration_hours_union"].rolling(7).mean().round(3)

# Status and source: December additions come from the supplement in the repository.
out["status"] = "complete"
out["source_note"] = "herewego.csv (historical row, no row-level source recorded)"
sup = pd.read_csv(HERE.parent / "alert-graph" / "dec13-16_supplement.csv",
                  parse_dates=["date"]).set_index("date")
cols = ["alerts_started", "alert_duration_hours_union"]
assert (sup[cols] - out.loc[sup.index, cols]).abs().max().max() < 1e-4, "supplement differs"
out.loc[sup.index, ["status", "source_note"]] = sup[["status", "source_note"]]
out.to_csv(HERE / "kyiv_alerts_daily.csv", index_label="date", date_format="%Y-%m-%d")

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 11, "text.color": INK,
    "axes.labelcolor": MUTED, "xtick.color": MUTED, "ytick.color": MUTED,
    "svg.hashsalt": "kyiv-alerts", "hatch.linewidth": 0.8,
})
fig, axes = plt.subplots(2, 1, figsize=(12, 8.6), sharex=True, facecolor="white")
fig.subplots_adjust(left=0.055, right=0.915, top=0.825, bottom=0.125, hspace=0.24)

panels = [
    (axes[0], "alerts_started", "alerts_7day_mean", "Alerts started per day", 15.5, 3, "{:.1f}"),
    (axes[1], "alert_duration_hours_union", "hours_7day_mean", "Hours under alert per day", 14.5, 3, "{:.1f} h"),
]
for ax, daily, mean, title, top, step, fmt in panels:
    ax.bar(full.index, full[daily], width=0.72, color=BAR, linewidth=0, label="Daily, complete day")
    ax.bar([PARTIAL], [out.loc[PARTIAL, daily]], width=0.72, facecolor="white",
           edgecolor=INK, hatch="////", linewidth=0.8, label="Dec. 16, partial (to 03:54)")
    ax.plot(out.index, out[mean], color=INK, linewidth=2.2, label="Seven-day average (trailing)")
    ax.set_title(title, loc="left", fontsize=12.5, pad=8)
    ax.set_ylim(0, top)
    ax.set_yticks(range(0, int(top) + 1, step))
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.spines["bottom"].set_color(INK)
    ax.tick_params(axis="y", length=0)
    # Label the highest and latest full-week averages.
    peak = out[mean].idxmax()
    for day in (peak, pd.Timestamp("2026-12-15")):
        ax.plot([day], [out.loc[day, mean]], "o", ms=6, color=INK, mec="white", mew=1.2, zorder=5)
    ax.annotate(f"Peak average {fmt.format(out.loc[peak, mean])}", (peak, out.loc[peak, mean]),
                xytext=(peak, top * 0.95), ha="center", va="center", fontsize=10.5,
                bbox=dict(fc="white", ec="none", pad=2),
                arrowprops=dict(arrowstyle="-", color=INK, lw=0.7, shrinkB=5))
    last = out.loc["2026-12-15", mean]
    ax.annotate(f"{fmt.format(last)}\nDec. 9–15\naverage", (pd.Timestamp("2026-12-17"), last),
                xytext=(6, 0), textcoords="offset points", ha="left", va="center",
                fontsize=10.5, linespacing=1.4, annotation_clip=False)

# Dec. 15 ballistic missile strike. Marks the date, not an exact time.
# Record: https://abdymok.github.io/40/articles/critical-infrastructure-damage.html#2026-12-16-kyiv-ballistic-strike-seven-killed
for ax, daily, mean, title, top, step, fmt in panels:
    ax.bar([STRIKE], [out.loc[STRIKE, daily]], width=0.72, color=RED, linewidth=0, zorder=2)
    ax.plot([STRIKE, STRIKE], [out.loc[STRIKE, mean] + top * 0.035, top * 0.66],
            color=RED, linewidth=1.6, zorder=4)
    ax.annotate("Dec. 15 ballistic strike\nAt least 7 killed", (STRIKE, top * 0.68),
                xytext=(5, 0), textcoords="offset points", ha="right", va="bottom",
                color=RED, fontsize=10.5, linespacing=1.4)

ax = axes[1]
ticks = [pd.Timestamp(f"2026-{m}") for m in
         ("10-01", "10-15", "11-01", "11-15", "12-01", "12-16")]
ax.set_xticks(ticks, ["Oct. 1", "Oct. 15", "Nov. 1", "Nov. 15", "Dec. 1", "Dec. 16*"])
ax.xaxis.set_minor_locator(mdates.WeekdayLocator(byweekday=mdates.TH))
ax.set_xlim(pd.Timestamp("2026-09-30"), pd.Timestamp("2026-12-17"))
for a in axes:
    a.tick_params(axis="x", which="both", color=INK)
    a.tick_params(axis="x", labelbottom=True)

fig.text(0.055, 0.958, "Kyiv’s seven-day air-alert averages fall to a series low",
         fontsize=18)
fig.text(0.055, 0.922, "Citywide alerts, Oct. 1 – Dec. 16, 2026 (Kyiv time)", fontsize=12, color=MUTED)
h, l = axes[0].get_legend_handles_labels()
order = [l.index(x) for x in ("Daily, complete day", "Seven-day average (trailing)", "Dec. 16, partial (to 03:54)")]
fig.legend([h[i] for i in order], [l[i] for i in order], loc="upper left",
           bbox_to_anchor=(0.047, 0.908), ncol=3, frameon=False, fontsize=10.5)
fig.text(0.055, 0.052, "*Dec. 16 is a partial day, cut off at 03:54, and is excluded from the averages. "
         "Averages begin Oct. 7, the first full seven-day window.", fontsize=9.5, color=MUTED)
fig.text(0.055, 0.022, "Source: project dataset. "
         "An alert counts on the day it starts.", fontsize=9.5, color=MUTED)

stem = HERE / "kyiv-air-alerts-oct1-dec16-2026"
fig.savefig(f"{stem}.png", dpi=200, facecolor="white")
fig.savefig(f"{stem}.svg", facecolor="white", metadata={"Date": None})
