#!/usr/bin/env python3
"""Build the Kyiv air-alert graph, Oct 1 - Dec 16, 2026.

Inputs (never modified):
  ../herewego.csv              primary daily series (Oct 1 - Dec 12)
  dec13-16_supplement.csv      Dec 13-16 from the abdymok/40 alert audit
Outputs (in this folder):
  kyiv_alerts_oct1-dec16_2026.csv, .png, .svg
Rolling means are trailing 7-day means over complete days only: they start
Oct 7 (first full window) and end Dec 15 (last complete day).
"""
import csv, pathlib, datetime as dt
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import numpy as np

here = pathlib.Path(__file__).resolve().parent
rows = []
for r in csv.DictReader(open(here.parent / "herewego.csv")):
    rows.append(dict(date=dt.date.fromisoformat(r["date"]), a=int(r["alerts_started"]),
                     h=float(r["alert_duration_hours_union"]), status="complete", src="herewego.csv"))
for r in csv.DictReader(open(here / "dec13-16_supplement.csv")):
    rows.append(dict(date=dt.date.fromisoformat(r["date"]), a=int(r["alerts_started"]),
                     h=float(r["alert_duration_hours_union"]), status=r["status"], src="abdymok/40 audit"))
rows.sort(key=lambda r: r["date"])
d0, d1 = dt.date(2026, 10, 1), dt.date(2026, 12, 16)
assert rows[0]["date"] == d0 and rows[-1]["date"] == d1
assert [r["date"] for r in rows] == [d0 + dt.timedelta(i) for i in range((d1 - d0).days + 1)]

complete = [r for r in rows if r["status"] != "partial"]
A = np.array([r["a"] for r in complete], float); H = np.array([r["h"] for r in complete], float)
def roll(x):
    out = np.full(len(x), np.nan)
    for i in range(6, len(x)): out[i] = x[i-6:i+1].mean()
    return out
rA, rH = roll(A), roll(H)
cdates = [r["date"] for r in complete]
byd = {d: (a, h) for d, a, h in zip(cdates, rA, rH)}

with open(here / "kyiv_alerts_oct1-dec16_2026.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["date", "alerts_started", "alert_hours", "alerts_7day_mean", "hours_7day_mean", "status", "source"])
    for r in rows:
        a, h = byd.get(r["date"], (np.nan, np.nan))
        w.writerow([r["date"], r["a"], f'{r["h"]:.4f}', "" if np.isnan(a) else f"{a:.3f}",
                    "" if np.isnan(h) else f"{h:.3f}", r["status"], r["src"]])

ink, mute, gold, bg = "#171717", "#777777", "#a98200", "#ffffff"
plt.rcParams.update({"font.family": "serif", "font.serif": ["Gelasio", "DejaVu Serif"],
                     "text.color": ink, "axes.labelcolor": ink, "xtick.color": mute, "ytick.color": mute})
fig, axes = plt.subplots(2, 1, figsize=(11, 8), sharex=True, facecolor=bg)
fig.subplots_adjust(left=0.08, right=0.97, top=0.82, bottom=0.17, hspace=0.12)
x = [r["date"] for r in rows]
panels = [(axes[0], [r["a"] for r in rows], rA, "Alert starts per day"),
          (axes[1], [r["h"] for r in rows], rH, "Hours under alert per day")]
for ax, vals, rm, ylab in panels:
    ax.set_facecolor(bg)
    cols = [mute if r["status"] != "partial" else bg for r in rows]
    ax.bar(x, vals, width=0.8, color=cols, edgecolor=[mute if r["status"] == "partial" else "none" for r in rows],
           linewidth=0.8, zorder=2)
    ax.plot(cdates, rm, color=gold, lw=2.2, zorder=3, solid_capstyle="round")
    ax.set_ylabel(ylab, fontsize=10)
    ax.grid(axis="y", color="#e3e3e3", lw=0.6, zorder=0)
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c8c8c8")
    ax.tick_params(length=0, labelsize=9)
    ax.set_xlim(d0 - dt.timedelta(1), d1 + dt.timedelta(1))
    ax.set_ylim(0, 15 if ylab.startswith("Alert") else 14)
    ax.axvline(dt.date(2026, 12, 16) - dt.timedelta(0.5), color="#c8c8c8", lw=0.8, ls=(0, (2, 3)), zorder=1)
# verified-zero / partial markers on the alert panel
for r in rows:
    if r["a"] == 0 and r["date"] >= dt.date(2026, 12, 13):
        for k, axx in enumerate(axes):
            axx.plot(r["date"], 0.15 if k == 0 else 0.14, marker="o", ms=4, mfc=bg if r["status"] == "partial" else ink,
                     mec=ink, mew=0.8, zorder=4, clip_on=False)
axes[1].xaxis.set_major_locator(mdates.WeekdayLocator(byweekday=mdates.MO))
axes[1].xaxis.set_major_formatter(mdates.DateFormatter("%b %-d"))
axes[1].xaxis.set_minor_locator(mdates.DayLocator())

# direct labels for the rolling mean
ax = axes[0]
ax.annotate(f"7-day mean\n{rA[-1]:.1f} on Dec 15", xy=(cdates[-1], rA[-1]), xytext=(dt.date(2026, 12, 13), 11.0), textcoords="data",
            ha="right", fontsize=9, color=gold, arrowprops=dict(arrowstyle="-", color=gold, lw=0.7))
ax = axes[1]
ax.annotate(f"7-day mean\n{rH[-1]:.1f} h on Dec 15", xy=(cdates[-1], rH[-1]), xytext=(dt.date(2026, 12, 13), 9.0), textcoords="data",
            ha="right", fontsize=9, color=gold, arrowprops=dict(arrowstyle="-", color=gold, lw=0.7))
axes[0].text(dt.date(2026, 12, 16), axes[0].get_ylim()[1] * 0.97, "Dec 16\npartial", ha="center", va="top", fontsize=8, color=mute)

fig.text(0.08, 0.93, "Kyiv air alerts, October 1–December 16, 2026", fontsize=19, ha="left")
fig.text(0.08, 0.885, "Daily observations (grey bars) with trailing seven-day mean (gold line). Citywide Kyiv alerts; "
         "an alert is counted on the day it starts.", fontsize=9.5, color=mute, ha="left")
fig.text(0.08, 0.855, "Hours are the union of alert intervals within each day.", fontsize=9.5, color=mute, ha="left")
fig.text(0.08, 0.105, "Dec 13: verified zero (filled dots). Dec 16: partial day at 03:54 Kyiv time; one alert (00:11–00:50, 38 source-reported minutes); "
         "excluded from the mean.", fontsize=8.5, color=mute)
fig.text(0.08, 0.075, "Means use complete 7-day windows only: first point Oct 7, last point Dec 15. Dec 13–16 come from the alert audit in abdymok/40; "
         "Oct 1–Dec 12 from herewego.csv.", fontsize=8.5, color=mute)
fig.text(0.08, 0.045, "Source: abdymok/interrupted herewego.csv; abdymok/40 alert audit.  Kyiv time.", fontsize=8.5, color=mute)
for ext, kw in (("png", {"dpi": 200}), ("svg", {})):
    fig.savefig(here / f"kyiv-air-alerts-oct1-dec16-2026.{ext}", facecolor=bg, **kw)

tot_a = sum(r["a"] for r in rows); tot_h = sum(r["h"] for r in rows)
print("coverage", rows[0]["date"], rows[-1]["date"], len(rows), "days")
print("total alerts", tot_a, "total hours", round(tot_h, 4))
print("Oct 1-Dec 15 complete: alerts", int(A.sum()), "hours", round(H.sum(), 4))
print("last 7d mean (Dec 9-15): alerts", round(rA[-1], 3), "hours", round(rH[-1], 3))
print("min 7d mean alerts", round(np.nanmin(rA), 3), cdates[int(np.nanargmin(rA))], "hours", round(np.nanmin(rH), 3), cdates[int(np.nanargmin(rH))])
print("max 7d mean alerts", round(np.nanmax(rA), 3), cdates[int(np.nanargmax(rA))], "hours", round(np.nanmax(rH), 3), cdates[int(np.nanargmax(rH))])
