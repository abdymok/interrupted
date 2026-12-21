# Data and method

## Scope

The project began keeping its own air-alert record on **10 October 2026**, when alerts had become a persistent interruption to daily life. The score covers Kyiv City from that date through 31 December. It does not claim to reconstruct a complete project record for 1–9 October.

Kyiv City only is included. Kyiv Oblast and nationwide alerts are excluded. Cross-midnight intervals continue across the day rows but count once. The 25 October clock change is retained in the local-date presentation; the source event order is used where timestamps do not carry an explicit UTC offset.

## Sources and credit

The project acknowledges four sources:

- [Kyiv Data Portal — Kyiv air-alert dataset](https://data.kyivcity.gov.ua/dataset/statystyka-povitrianykh-tryvoh-u-misti-kyievi) — primary source for new collection: public `airAlert.json` and `airAlertHistory` JSON resources, retrieved without authentication.
- Kyiv City Military Administration (KCSA) — local official confirmation and corrections.
- alerts.in.ua — retained only as the historically attributed source for four intervals in the earlier 408-record score; those four are corroborated by the city's history feed. No API token is used and the service is not an operational dependency.
- Air Alert Stat — retained as a historical comparison reference only; it is not used for new collection.

The project also credits its own contemporaneous record-keeping. Its notes and snapshots are part of the provenance of this work.

These sources have different coverage, update schedules and counting conventions. Their totals need not match exactly. The aim is a faithful, traceable account, not artificial agreement.

## Current working snapshot

The score contains **425 intervals** from the agreed project start of **10 October 2026** through the **09:39:13 all-clear on 20 December 2026**. The original base contains 404 intervals from the Kyiv Digital archive through 12 December at 11:35:51. Four later completed intervals originally attributed to alerts.in.ua remain attributed to that source and are corroborated by the city's current history feed to the minute. Fifteen further completed intervals, from Dec. 16–20, are reconstructed from the public city `airAlertHistory` JSON resource. No completed citywide interval is recorded on Dec. 13.

Summing displayed endpoint differences gives **14 days, 1 hour, 25 minutes and 57 seconds** under alert. The elapsed measurement window is **71 days, 9 hours, 39 minutes and 13 seconds**, including the 25-hour day on Oct. 25. Time under alert is **19.69%** of the elapsed window. The 425-interval set has 12 intervals crossing midnight and no overlapping intervals. Forty city-history-derived intervals have no matching `airAlert.json` UID; they remain explicitly identified by source class in the CSV.

The later intervals retain both displayed endpoints and source-reported durations. For Dec. 15, 10:52–11:02, the source reports 9 minutes while the displayed endpoints span 10. For Dec. 16, 00:11–00:50, the source reports 38 minutes while the displayed endpoints span 39. The score uses endpoint differences for its cumulative duration and bar lengths. The source-reported values are retained in the interval notes.

The earlier, unfiltered Kyiv Digital snapshot contained 475 intervals from 1 October through 12 December. Filtering out the 71 intervals that began before 10 October leaves the original 404-interval base. The earlier 475-interval total and its 16-day, 1-hour, 2-minute, 44-second duration must not be presented as the project's figures.

## Comparison with the ukraine@war working reconciliation

An earlier comparison in these notes used a 408-interval score through Dec. 16, 00:50 and a 472-alert ukraine@war aggregate beginning Oct. 1. Those are historical checkpoints, not the current score. The current interval score covers 10 October through Dec. 20 at 09:39:13 and contains 425 intervals. The ukraine@war series has a different start date, cutoff and record-level methodology. No exact event-level reconciliation has been established. Do not infer missing records from the aggregate difference or blend the datasets.

The separate daily aggregate in this repository covers Oct. 1–Dec. 18 and now totals 487 starts. Its Oct. 10–Dec. 19 subtotal is 418; the 416th interval in the score starts on Dec. 18 and is included in that graph's date range. The daily graph retains its own duration convention: for Dec. 16 it uses the earlier interval's 38 source-reported minutes plus the exact endpoint spans of the four newly added city-history intervals, for 2.1472 hours. The score instead uses displayed endpoint differences for all five Dec. 16 intervals, retaining the one-minute difference for the earlier alert. The two presentations are intentionally not forced into identical duration totals. The Oct. 1–9 interval-level reconstruction in the 40 notes remains incomplete. Do not infer interval identities from monthly totals or blend the datasets.

`data/intervals.csv` is the flat, reproducible export of the 413 records in `data/intervals.json`. It preserves source record class, local endpoints, endpoint span, and separately available source-reported durations. `data/daily-score.csv` groups interval starts and their full endpoint durations by start date and provides cumulative totals; it is not a per-calendar-day union-duration series. Neither file adds the missing Oct. 1–9 intervals.

The earlier Kyiv Digital archive used in the original score included airAlert.json and an airAlertHistory.json file whose payload was XML despite its filename. The Dec. 17, 2026 public Kyiv Data Portal retrieval separately preserved the current `airAlert.json` and `airAlertHistory` JSON download. The latter contains an `items` array; each item uses state 1 for alert-on and 0 for alert-off, with a `created_at` timestamp. Consecutive same-state events occur (47 consecutive state-1 updates and six consecutive state-0 updates in the Dec. 17 snapshot), so this is a state-change log, not a ready-made interval list. The original raw responses, metadata and SHA-256 checksums are preserved in the [ukraine@war city-source archive](https://github.com/abdymok/40/tree/kyiv-city-alert-snapshots/data/kyiv-city-alert-snapshots).


## Dec. 17, 2026 city-history reconciliation

The first unauthenticated retrieval of the city's public `airAlertHistory` JSON resource contains 6,125 state-change items from Feb. 25, 2022, 07:19:07 through Dec. 20, 2026, 09:39:13. Its state counts are 3,083 alert-on and 3,042 alert-off records. The separate public `airAlert.json` contains 3,027 interval rows; its last downloaded interval ends Dec. 12 at 11:35:51 even though the portal's dataset period label runs through Dec. 14.

For the existing score's common period, all 404 intervals in the original Kyiv Digital base match the Dec. 17 city history exactly to the second. The four later records originally attributed to alerts.in.ua match the city history to the minute; their original provenance is retained. The city history then supplies five completed intervals after the existing Dec. 16, 00:50 cutoff: Dec. 16 at 04:07:13–04:19:05, 12:19:08–12:54:46, 15:50:25–16:17:46 and 22:49:31–23:05:30; and Dec. 17 at 04:04:06–04:13:57. Their endpoint spans total 1 hour, 40 minutes and 41 seconds. The nine-item reconciliation is in [the city-history addendum](data/city-history-reconciliation-2026-12-17.csv).

The original eight city-history intervals remain records 409–416; two alerts.in.ua-attributed intervals remain records 417–418; seven further city-history intervals are records 419–425. Their original city timestamps are retained to the second and their source class is `kyiv_city_history_json`. The four Dec. 16 additions, the Dec. 17 interval and the three Dec. 18 intervals are reflected in the separate daily aggregate graph through Dec. 18. The earlier 408 records and their original source attribution are unchanged.

## Counting and duration

Use exact start and end times where the source provides them. Count a continuous alert once even if it crosses midnight. For daily visualisation, divide the display at local midnight without counting a cross-midnight event twice. Use the actual elapsed duration represented by the source timestamps.

Where sources split or merge an event differently, retain the best-supported interval and note only material differences. Do not spend time resolving immaterial one-minute variations. State clearly which source and cutoff support any published aggregate.

## 25 October clock change

Kyiv's clocks moved back on 25 October, repeating the local 03:00 hour. The Kyiv Digital archive stores local wall-clock timestamps without UTC offsets. Its sequence contains intervals at 03:06–03:26 and 03:38–04:04 on that date, but the raw timestamps alone do not identify which occurrence of 03:00 each belongs to. Preserve the source times and event order. Do not invent UTC offsets or claim that the score resolves the repeated hour. The limitation is recorded in [the exception ledger](data/exceptions.csv).

## Status

This is a working, source-specific snapshot through 20 December 2026, 09:39:13 Kyiv time; the page was updated on December 21. The four earlier alerts.in.ua-attributed intervals are corroborated by the city history feed to the minute; 15 completed intervals are reconstructed from the public city JSON; the two Dec. 18 tracker-attributed intervals retain their original provenance. No tracker-only report after the city-history cutoff is included without city confirmation. The separate ukraine@war reconciliation remains independent and is not blended into this score.


## 18 December 2026 city-source update

Three additional completed intervals were added from the public Kyiv city `airAlertHistory` JSON resource: 06:11:30–06:25:05, 07:44:00–08:18:38 and 10:02:40–10:18:57. They add 3 intervals and 1 hour, 4 minutes and 30 seconds by displayed endpoints. The updated score contains **418 intervals** and **13 days, 20 hours, 30 minutes and 20 seconds** through the 23:48 all-clear. The Dec. 18 daily aggregate contains five completed intervals totalling 2 hours, 3 minutes and 30 seconds; the Dec. 19 row is zero as of the update cutoff. The three additions are itemised in [the Dec. 18 city-history reconciliation](data/city-history-reconciliation-2026-12-18.csv). Existing source attribution and the 25 October repeated-hour caveat are unchanged.


## 19 December 2026 update

Two further completed Kyiv City intervals on Dec. 18 are added from alerts.in.ua Kyiv history: 15:24–15:38 (14 minutes) and 23:03–23:48 (45 minutes). They add 59 minutes by displayed endpoints, bringing the score to **418 intervals** and **13 days, 20 hours, 30 minutes and 20 seconds** through the 23:48 all-clear. One independent tracker lists the first interval's all-clear at 15:39; the alerts.in.ua endpoint is retained and the one-minute discrepancy documented. The Dec. 19 coverage label denotes the latest update date; no alert after the Dec. 18 23:48 all-clear is included.


## 21 December 2026 city-history reconciliation

A preserved Kyiv City open-data snapshot retrieved at 2026-12-20 10:07:05 UTC contains 6,125 `airAlertHistory` state-change items through 09:39:13 Kyiv time on Dec. 20. Reconstructing the next state=1 alert-on event and following state=0 alert-off event, after collapsing consecutive same-state updates, adds seven completed intervals after the previous Dec. 18 23:48 cutoff:

- Dec. 19, 07:25:34–07:47:29 (21m 55s)
- Dec. 19, 15:15:21–15:50:44 (35m 23s)
- Dec. 19, 23:51:39–Dec. 20, 00:48:22 (56m 43s)
- Dec. 20, 01:49:56–03:16:51 (1h 26m 55s)
- Dec. 20, 04:49:25–05:19:43 (30m 18s)
- Dec. 20, 05:40:27–06:10:04 (29m 37s)
- Dec. 20, 09:04:27–09:39:13 (34m 46s)

The seven intervals add 4h 55m 37s. The score now contains **425 intervals** and **14 days, 1 hour, 25 minutes and 57 seconds** through the Dec. 20 09:39:13 all-clear. The source snapshot and the seven-row [Dec. 20 reconciliation addendum](data/city-history-reconciliation-2026-12-20.csv) are preserved. Reports after 09:39:13 are not added unless confirmed by the city history.
