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

The score contains **487 intervals** from the agreed project start of **10 October 2026** through the **16:09 all-clear on 30 December 2026**. The original 404-interval Kyiv Digital base remains unchanged. Seventy-five additional completed intervals are reconstructed from the public city `airAlertHistory` JSON resource. Eight intervals retain alerts.in.ua attribution: four earlier intervals corroborated by city history to the minute, two Dec. 18 intervals, and two provisional Dec. 30 intervals after the latest preserved municipal snapshot. The two Dec. 30 tracker intervals are 14:27–14:52 and 15:48–16:09; they are not relabelled as city-history records.

Summing displayed endpoint differences gives **16 days, 2 hours, 33 minutes and 52 seconds** under alert. The elapsed measurement window is **81 days, 16 hours and 9 minutes** from 10 October 00:00 through the Dec. 30 16:09 cutoff. Time under alert is **19.72%** of that window. The 487-interval set has **14 intervals crossing midnight** and no overlapping intervals. The latest preserved municipal snapshot (ID `20261230T115141Z`) contains 6,269 state-change items through 11:27:11 Kyiv time and was retrieved at 13:51:41; the two later tracker-attributed intervals remain provisional pending a later municipal snapshot.

The later intervals retain source attribution and source-reported durations separately. The Dec. 30 14:27–14:52 alerts.in.ua entry reports 24 minutes while its displayed endpoints span 25 minutes; the score uses the endpoint difference and preserves the source-reported 24 minutes in the CSV. The two later tracker entries are explicitly marked provisional. The score does not force the separate ukraine@war alert aggregate to match this interval-level series.
## Comparison with the ukraine@war working reconciliation

An earlier comparison in these notes used a 408-interval score through Dec. 16, 00:50 and a 472-alert ukraine@war aggregate beginning Oct. 1. Those are historical checkpoints, not the current score. The current interval score covers 10 October through Dec. 23 at 12:53:14 and contains 440 intervals. The ukraine@war series has a different start date, cutoff and record-level methodology. No exact event-level reconciliation has been established. Do not infer missing records from the aggregate difference or blend the datasets.

The separate daily aggregate in this repository covers Oct. 1–Dec. 18 and now totals 487 starts. Its Oct. 10–Dec. 19 subtotal is 418; the 416th interval in the score starts on Dec. 18 and is included in that graph's date range. The daily graph retains its own duration convention: for Dec. 16 it uses the earlier interval's 38 source-reported minutes plus the exact endpoint spans of the four newly added city-history intervals, for 2.1472 hours. The score instead uses displayed endpoint differences for all five Dec. 16 intervals, retaining the one-minute difference for the earlier alert. The two presentations are intentionally not forced into identical duration totals. The Oct. 1–9 interval-level reconstruction in the 40 notes remains incomplete. Do not infer interval identities from monthly totals or blend the datasets.

`data/intervals.csv` is the flat, reproducible export of the 440 records in `data/intervals.json`. It preserves source record class, local endpoints, endpoint span, and separately available source-reported durations. `data/daily-score.csv` groups interval starts and their full endpoint durations by start date and provides cumulative totals; it is not a per-calendar-day union-duration series. Neither file adds the missing Oct. 1–9 intervals.

The earlier Kyiv Digital archive used in the original score included airAlert.json and an airAlertHistory.json file whose payload was XML despite its filename. The Dec. 17, 2026 public Kyiv Data Portal retrieval separately preserved the current `airAlert.json` and `airAlertHistory` JSON download. The latter contains an `items` array; each item uses state 1 for alert-on and 0 for alert-off, with a `created_at` timestamp. Consecutive same-state events occur (47 consecutive state-1 updates and six consecutive state-0 updates in the Dec. 17 snapshot), so this is a state-change log, not a ready-made interval list. The original raw responses, metadata and SHA-256 checksums are preserved in the [ukraine@war city-source archive](https://github.com/abdymok/40/tree/kyiv-city-alert-snapshots/data/kyiv-city-alert-snapshots).


## Dec. 17, 2026 city-history reconciliation

The first unauthenticated retrieval of the city's public `airAlertHistory` JSON resource contains 6,125 state-change items from Feb. 25, 2022, 07:19:07 through Dec. 20, 2026, 09:39:13. Its state counts are 3,083 alert-on and 3,042 alert-off records. The separate public `airAlert.json` contains 3,027 interval rows; its last downloaded interval ends Dec. 12 at 11:35:51 even though the portal's dataset period label runs through Dec. 14.

For the existing score's common period, all 404 intervals in the original Kyiv Digital base match the Dec. 17 city history exactly to the second. The four later records originally attributed to alerts.in.ua match the city history to the minute; their original provenance is retained. The city history then supplies five completed intervals after the existing Dec. 16, 00:50 cutoff: Dec. 16 at 04:07:13–04:19:05, 12:19:08–12:54:46, 15:50:25–16:17:46 and 22:49:31–23:05:30; and Dec. 17 at 04:04:06–04:13:57. Their endpoint spans total 1 hour, 40 minutes and 41 seconds. The nine-item reconciliation is in [the city-history addendum](data/city-history-reconciliation-2026-12-17.csv).

The original eight city-history intervals remain records 409–416; two alerts.in.ua-attributed intervals remain records 417–418; seven further city-history intervals are records 419–425; and 15 further city-history intervals are records 426–440. Their original city timestamps are retained to the second and their source class is `kyiv_city_history_json`. The earlier 408 records and their original source attribution are unchanged.

## Counting and duration

Use exact start and end times where the source provides them. Count a continuous alert once even if it crosses midnight. For daily visualisation, divide the display at local midnight without counting a cross-midnight event twice. Use the actual elapsed duration represented by the source timestamps.

Where sources split or merge an event differently, retain the best-supported interval and note only material differences. Do not spend time resolving immaterial one-minute variations. State clearly which source and cutoff support any published aggregate.

## 25 October clock change

Kyiv's clocks moved back on 25 October, repeating the local 03:00 hour. The Kyiv Digital archive stores local wall-clock timestamps without UTC offsets. Its sequence contains intervals at 03:06–03:26 and 03:38–04:04 on that date, but the raw timestamps alone do not identify which occurrence of 03:00 each belongs to. Preserve the source times and event order. Do not invent UTC offsets or claim that the score resolves the repeated hour. The limitation is recorded in [the exception ledger](data/exceptions.csv).

## Status

This is a working, source-specific snapshot through 23 December 2026, 12:53:14 Kyiv time; the page is updated on December 24. The four earlier alerts.in.ua-attributed intervals are corroborated by the city history feed to the minute; 30 completed intervals are reconstructed from the public city JSON; the two Dec. 18 tracker-attributed intervals retain their original provenance. The latest preserved city-history snapshot was retrieved at 13:27:29 Kyiv time and records a new alert starting at 13:20:54; that alert was still open and is excluded from the completed-interval score. The separate ukraine@war reconciliation remains independent and is not blended into this score.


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

The seven intervals added 4h 55m 37s. At that historical Dec. 20 checkpoint, the score contained **425 intervals** and **14 days, 1 hour, 25 minutes and 57 seconds** through the 09:39:13 all-clear. The later Dec. 23 update brings the current score to 440 intervals. The source snapshot and the seven-row [Dec. 20 reconciliation addendum](data/city-history-reconciliation-2026-12-20.csv) are preserved. Reports after 09:39:13 are not added unless confirmed by the city history.



## Dec. 23, 2026 city-history reconciliation

A preserved Kyiv City airAlertHistory snapshot (ID 20261223T112729Z) was retrieved at 2026-12-23 13:27:29.967 Kyiv time. It contains 6,180 state-change items (3,111 alert-on and 3,069 alert-off), with the latest state event at 13:20:54. Consecutive same-state updates were collapsed; each state=1 alert-on was paired with the next state=0 alert-off. This yields 15 additional completed intervals after the previous Dec. 20 09:39:13 cutoff. Their exact source events and durations are in [the Dec. 23 reconciliation addendum](data/city-history-reconciliation-2026-12-23.csv).

- Dec. 20, 12:34:16–12:42:08 (7m 52s)
- Dec. 22, 10:29:45–10:47:35 (17m 50s)
- Dec. 22, 14:45:28–14:51:50 (6m 22s)
- Dec. 22, 15:16:04–15:34:13 (18m 09s)
- Dec. 22, 18:00:11–18:53:35 (53m 24s)
- Dec. 22, 19:50:29–20:06:30 (16m 01s)
- Dec. 22, 20:31:44–20:51:57 (20m 13s)
- Dec. 22, 21:09:27–21:41:31 (32m 04s)
- Dec. 22, 22:35:51–Dec. 23, 00:57:05 (2h 21m 14s)
- Dec. 23, 01:25:26–01:45:32 (20m 06s)
- Dec. 23, 02:05:11–02:29:54 (24m 43s)
- Dec. 23, 02:59:36–03:23:27 (23m 51s)
- Dec. 23, 06:43:07–06:58:27 (15m 20s)
- Dec. 23, 07:14:39–12:08:28 (4h 53m 49s)
- Dec. 23, 12:40:06–12:53:14 (13m 08s)

The 15 intervals add **11 hours, 44 minutes and 6 seconds**, bringing the score to **440 intervals** and **14 days, 13 hours, 10 minutes and 3 seconds** through the 12:53:14 all-clear on Dec. 23. There are no completed intervals on Dec. 21. The snapshot also contains a new alert beginning at 13:20:54 on Dec. 23; it was still active at retrieval and is not included until a city all-clear is recorded. The raw response, metadata and SHA-256 sidecar are preserved in the [ukraine@war city-source archive](https://github.com/abdymok/40/tree/kyiv-city-alert-snapshots/data/kyiv-city-alert-snapshots/2026/12/20261223T112729Z).


## Dec. 30, 2026 city-history and tracker update

The preserved Kyiv City airAlertHistory snapshot `20261230T115141Z` was retrieved at 2026-12-30 13:51:41.335040 Kyiv time. It contains 6,269 state-change items (3,155 alert-on and 3,114 alert-off), with the latest state event at 11:27:11 Kyiv time. After sorting the source events chronologically, collapsing consecutive same-state updates and pairing each state=1 alert-on with the next state=0 alert-off, **45 additional completed intervals** are reconstructed after the previous Dec. 23 cutoff. They are listed in [the Dec. 30 city-history reconciliation addendum](data/city-history-reconciliation-2026-12-30.csv). The latest city-confirmed interval ends at 11:27:11.

Two further Dec. 30 intervals are retained from alerts.in.ua Kyiv history: 14:27–14:52 and 15:48–16:09. They postdate the preserved municipal snapshot and remain explicitly attributed to alerts.in.ua, provisionally; they are not counted among the 45 city-history reconstructions. The first tracker entry reports 24 minutes while its displayed endpoints span 25 minutes. The score uses endpoint differences, preserving the reported duration separately.

The updated score contains **487 intervals** and **16 days, 2 hours, 33 minutes and 52 seconds** through the 16:09 all-clear on Dec. 30. The daily score contains 82 rows from Oct. 10 through Dec. 30. Dec. 24 and Dec. 25 have no completed citywide intervals in the preserved source sequence. The separate ukraine@war aggregate uses a different start date and reconciliation method and is not forced to match this score.
