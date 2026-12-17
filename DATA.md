# Data and method

## Scope

The project began keeping its own air-alert record on **10 October 2026**, when alerts had become a persistent interruption to daily life. The score covers Kyiv City from that date through 31 December. It does not claim to reconstruct a complete project record for 1–9 October.

Kyiv City only is included. Kyiv Oblast and nationwide alerts are excluded. Cross-midnight intervals continue across the day rows but count once. The 25 October clock change is retained in the local-date presentation; the source event order is used where timestamps do not carry an explicit UTC offset.

## Sources and credit

The project acknowledges four sources:

- [Kyiv Data Portal — Kyiv air-alert dataset](https://data.kyivcity.gov.ua/dataset/statystyka-povitrianykh-tryvoh-u-misti-kyievi) — primary source for new collection: public `airAlert.json` and `airAlertHistory` JSON resources, retrieved without authentication.
- Kyiv City Military Administration (KCSA) — local official confirmation and corrections.
- alerts.in.ua — retained only as the historically attributed source for four intervals added to the earlier 408-record score; those four are now corroborated by the city's history feed. No API token is used and the service is not an operational dependency.
- Air Alert Stat — retained as a historical comparison reference only; it is not used for new collection.

The project also credits its own contemporaneous record-keeping. Its notes and snapshots are part of the provenance of this work.

These sources have different coverage, update schedules and counting conventions. Their totals need not match exactly. The aim is a faithful, traceable account, not artificial agreement.

## Current working snapshot

The score contains **408 intervals** from the agreed project start of **10 October 2026** through the **00:50 all-clear on 16 December 2026**. The base set contains 404 intervals from the supplied Kyiv Digital archive through 12 December 2026 at 11:35:51. Four later completed intervals from alerts.in.ua extend the record: Dec. 14, 11:55–12:25; Dec. 15, 10:52–11:02 and 21:19–22:11; and Dec. 16, 00:11–00:50. The later intervals are cross-checked against the independent Kyiv city tracker. No completed citywide interval is recorded on Dec. 13.

Summing displayed endpoint differences gives **13 days, 16 hours, 46 minutes and 9 seconds** under alert. The elapsed measurement window is **67 days, 1 hour and 50 minutes**, including the 25-hour day on Oct. 25. Time under alert is **20.42%** of the elapsed window. The base set has 11 intervals crossing midnight and no overlapping intervals. Twenty-five history-derived intervals have no matching airAlert UID and remain explicitly marked as such in the compact file.

The later intervals retain both displayed endpoints and source-reported durations. For Dec. 15, 10:52–11:02, the source reports 9 minutes while the displayed endpoints span 10. For Dec. 16, 00:11–00:50, the source reports 38 minutes while the displayed endpoints span 39. The score uses endpoint differences for its cumulative duration and bar lengths. The source-reported values are retained in the interval notes.

The earlier, unfiltered Kyiv Digital snapshot contained 475 intervals from 1 October through 12 December. Filtering out the 71 intervals that began before 10 October leaves the original 404-interval base. The earlier 475-interval total and its 16-day, 1-hour, 2-minute, 44-second duration must not be presented as the project's figures.

## Comparison with the ukraine@war working reconciliation

The earlier comparison incorrectly described the two totals as covering the same period. They do not. The interval score in this repository begins on 10 October and contains 408 intervals through the Dec. 16, 00:50 all-clear. The 40 project's 472-alert / 15 days, 15 hours, 9 minutes and 53 seconds total is retrospective from Oct. 1, so it includes the Oct. 1–9 baseline. The 64-interval and 1 day, 22 hours, 23 minutes and 44 seconds differences are therefore a start-date scope difference in the published aggregates, not evidence of 64 missing intervals during the common Oct. 10–Dec. 16 period. They are not a record-level reconciliation of the Oct. 1–9 baseline.

The daily series in this repository totals 408 alert starts from Oct. 10 through Dec. 16, matching the interval score. The Oct. 1–9 interval-level reconstruction in the 40 notes remains incomplete. October's monthly aggregates also differ: the 40 working record reports 217 alerts and approximately 184 hours 23 minutes; Kyiv Digital's dataset reports 224 alerts and 194 hours 53 minutes 23 seconds by displayed endpoints. The seven-alert and duration differences remain localized to October, but their event-level identities and exact allocation are not established. Do not infer interval identities from monthly totals or blend the datasets.

`data/intervals.csv` is the flat, reproducible export of the 408 records in `data/intervals.json`. It preserves source record class, local endpoints, endpoint span, and separately available source-reported durations. It does not add the missing Oct. 1–9 intervals.

The earlier Kyiv Digital archive used in the original score included airAlert.json and an airAlertHistory.json file whose payload was XML despite its filename. The Dec. 17, 2026 public Kyiv Data Portal retrieval separately preserved the current `airAlert.json` and `airAlertHistory` JSON download. The latter contains an `items` array; each item uses state 1 for alert-on and 0 for alert-off, with a `created_at` timestamp. Consecutive same-state events occur (47 consecutive state-1 updates and six consecutive state-0 updates in the Dec. 17 snapshot), so this is a state-change log, not a ready-made interval list. The original raw responses, metadata and SHA-256 checksums are preserved in the [ukraine@war city-source archive](https://github.com/abdymok/40/tree/kyiv-city-alert-snapshots/data/kyiv-city-alert-snapshots).


## Dec. 17, 2026 city-history reconciliation

The first unauthenticated retrieval of the city's public `airAlertHistory` JSON resource contains 6,125 state-change items from Feb. 25, 2022, 07:19:07 through Dec. 17, 2026, 04:13:57. Its state counts are 3,083 alert-on and 3,042 alert-off records. The separate public `airAlert.json` contains 3,027 interval rows; its last downloaded interval ends Dec. 12 at 11:35:51 even though the portal's dataset period label runs through Dec. 14.

For the existing score's common period, all 404 intervals in the original Kyiv Digital base match the Dec. 17 city history exactly to the second. The four later records originally attributed to alerts.in.ua match the city history to the minute; their original provenance is retained. The city history then supplies five completed intervals after the existing Dec. 16, 00:50 cutoff: Dec. 16 at 04:07:13–04:19:05, 12:19:08–12:54:46, 15:50:25–16:17:46 and 22:49:31–23:05:30; and Dec. 17 at 04:04:06–04:13:57. Their endpoint spans total 1 hour, 40 minutes and 41 seconds. The nine-item reconciliation is in [the city-history addendum](data/city-history-reconciliation-2026-12-17.csv).

These five later intervals are candidates for the next score revision, not part of the published 408-interval graphic or the current daily aggregate. The public score is deliberately left unchanged until its compact JSON, CSV export, SVG, daily series and validation are updated together. No historical interval or source attribution is replaced.

## Counting and duration

Use exact start and end times where the source provides them. Count a continuous alert once even if it crosses midnight. For daily visualisation, divide the display at local midnight without counting a cross-midnight event twice. Use the actual elapsed duration represented by the source timestamps.

Where sources split or merge an event differently, retain the best-supported interval and note only material differences. Do not spend time resolving immaterial one-minute variations. State clearly which source and cutoff support any published aggregate.

## 25 October clock change

Kyiv's clocks moved back on 25 October, repeating the local 03:00 hour. The Kyiv Digital archive stores local wall-clock timestamps without UTC offsets. Its sequence contains intervals at 03:06–03:26 and 03:38–04:04 on that date, but the raw timestamps alone do not identify which occurrence of 03:00 each belongs to. Preserve the source times and event order. Do not invent UTC offsets or claim that the score resolves the repeated hour. The limitation is recorded in [the exception ledger](data/exceptions.csv).

## Status

This is a working, source-specific snapshot through 16 December 2026, 00:50 Kyiv time. The four later alerts.in.ua intervals are cross-checked against the independent Kyiv city tracker. The remaining difference from the separate ukraine@war reconciliation is explicit and unresolved.
