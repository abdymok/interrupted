# Kyiv air alerts, Oct. 1 - Dec. 16, 2026

Run `python3 plot.py` (pandas, matplotlib). It reads `../herewego.csv` without changing it
and writes the PNG, SVG and `kyiv_alerts_daily.csv`.

## Totals

| Period | Alerts | Hours | Alerts per day | Hours per day |
|---|---|---|---|---|
| October | 224 | 194.9 | 7.23 | 6.29 |
| November | 192 | 138.2 | 6.40 | 4.61 |
| Dec. 1-15 | 62 | 53.5 | 4.13 | 3.56 |
| Oct. 1 - Dec. 15 (76 complete days) | 478 | 386.6 | 6.29 | 5.09 |
| Dec. 16 to 03:54 (partial) | 1 | 0.6 | - | - |
| Oct. 1 - Dec. 16, 03:54 | 479 | 387.2 | - | - |

First full week (Oct. 1-7): 7.7 alerts and 5.0 hours a day. Latest (Dec. 9-15): 2.9 alerts and 1.8 hours a day.

## Method

- Red marks the Dec. 15 ballistic missile strike (at least 7 killed). Record:
  https://abdymok.github.io/40/articles/critical-infrastructure-damage.html#2026-12-16-kyiv-ballistic-strike-seven-killed

- An alert counts on the Kyiv calendar day it starts. Hours are the file's daily union of alert intervals.
- Seven-day averages are trailing, use complete days only and start Oct. 7. Dec. 16 is excluded.
- Status and source for Dec. 13-16 come from `../alert-graph/dec13-16_supplement.csv`.

## Discrepancies and limits

- Dec. 15: the file has 61 minutes (9 + 52). The alerts.in.ua daily aggregate recorded in the supplement is 62.
- The file's Oct. 1-6 `7day_mean` values use shorter windows (1 to 6 days). The graph omits them.
  From Oct. 7 its means match a recalculation.
- `../alert-graph/README.md` reports a separate cumulative audit of 472 completed alerts and about 375.2 hours
  from an Oct. 10 baseline. This file gives 408 alerts and 328.7 hours for Oct. 10 - Dec. 16.
  The two are not reconciled.
- Oct. 1 - Dec. 12 rows carry no row-level source or status. They match the file as first uploaded
  (commit 9cb1add). The daily file holds no intervals, so those values cannot be checked from it.
