# Kyiv air alerts, October 1–December 16, 2026

Daily Kyiv citywide alert starts and time under alert, with trailing seven-day means.

- `kyiv-air-alerts-oct1-dec16-2026.svg` — white-background graph
- `kyiv_alerts_oct1-dec16_2026.csv` — daily series with status and source per row
- `../herewego.csv` — primary daily dataset

The Dec. 16 partial-day entry now includes five completed intervals: 00:11–00:50, 04:07–04:19, 12:19–12:54, 15:50–16:17 and 22:49–23:05. It totals 2.1472 hours, using the earlier interval's 38 source-reported minutes and exact city-history endpoint spans for the four later intervals. The Dec. 17 04:04–04:13 interval is included in the interval score but lies outside this graph's Dec. 16 cutoff.

Dec. 13 is a verified zero. Dec. 14 has one alert (30 minutes). Dec. 15 has two alerts (61 interval-reported minutes). The alerts.in.ua Dec. 15 daily aggregate is 62 minutes, one minute above the interval sum; the working series retains the interval-specific durations.

Seven-day means use complete days only and end on Dec. 15. The Oct. 1–Dec. 12 daily rows are carried forward unchanged. Source: the daily series in this repository, corroborated and extended with the Dec. 17 public Kyiv city `airAlertHistory` JSON snapshot. The Dec. 17 interval itself is not plotted here.
