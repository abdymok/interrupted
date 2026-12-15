# Kyiv air alerts, October 1–December 15, 2026

Two aligned panels: daily alert starts and hours under alert, with trailing seven-day means.

- `kyiv-air-alerts-oct1-dec15-2026.png` / `.svg` — the graph
- `kyiv_alerts_oct1-dec15_2026.csv` — the merged daily series behind it, with status and source per row
- `dec13-15_supplement.csv` — Dec 13–15 values taken from the alert audit in `abdymok/40` (`method/index.html`)
- `build_alert_graph.py` — regenerates everything: `python3 alert-graph/build_alert_graph.py`
- `../herewego.csv` — primary data, unchanged

## Method

- Oct 1–Dec 12: `herewego.csv`, 73 consecutive days, no gaps or duplicates.
- Dec 13: 0 alerts (verified zero). Dec 14: 1 alert, 11:55–12:25, 0.5 h. Dec 15: no alert verified as of the 08:12 Kyiv check; the day is **partial** and is excluded from the rolling mean.
- Rolling means are trailing seven-day means over complete days only (first point Oct 7, last point Dec 14). The means in `herewego.csv` for Oct 1–6 use shorter windows and are not drawn.
- Nothing is estimated. An alert counts on the day it starts.
