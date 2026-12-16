# Kyiv air alerts, October 1–December 16, 2026

Daily alert starts and time under alert, with trailing seven-day means. The daily series is cut off at 03:54 Kyiv time on Dec. 16.

- `kyiv_alerts_oct1-dec16_2026.csv` — merged daily series, with status and source per row
- `dec13-16_supplement.csv` — Dec. 13–16 additions from the alert audit in `abdymok/40` (`method/index.html`)
- `build_alert_graph.py` — regenerates the daily series and graph
- `../herewego.csv` — primary daily dataset, extended through Dec. 16 at 03:54 Kyiv time; Oct. 1–Dec. 12 rows retained unchanged

## Latest audited intervals

- Dec. 13: zero alerts (verified zero).
- Dec. 14: one alert, 11:55–12:25, 30 source-reported minutes.
- Dec. 15: two alerts, 10:52–11:02 (9 minutes reported) and 21:19–22:11 (52 minutes), 61 minutes total.
- Dec. 16: one alert, 00:11–00:50 (38 minutes reported); partial day at the 03:54 cut-off.

The audit retains interval-specific source durations when they differ by a minute from displayed endpoints. At 03:54, the alerts.in.ua SITREP confirms one Kyiv City alert on Dec. 16, totaling 38 minutes, and no active citywide Kyiv warning. Its Dec. 15 daily aggregate is 62 minutes, one minute above the two interval-specific durations (9 + 52 = 61 minutes); the dataset preserves the interval sum and records the discrepancy. The Dec. 15–16 intervals are also present in the independent Kyiv city tracker.

## Calculation

An alert is counted on the Kyiv calendar day on which it starts. Daily duration is the union of alert intervals within the day. Seven-day means use complete days only; the partial Dec. 16 row is excluded.

Historical rows through Dec. 12 are carried forward unchanged. The four new daily rows are appended to the root `herewego.csv` and sourced to the `abdymok/40` audit. The separate cumulative audit in `abdymok/40` reports 472 completed alerts and 15 days, 15 hours, 9 minutes and 53 seconds from its Oct. 10 baseline through the Dec. 16 00:50 all-clear. That cumulative audit is not arithmetically reconciled with the carried-forward daily CSV; the two totals must not be presented as interchangeable.
