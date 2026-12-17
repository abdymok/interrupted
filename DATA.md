# Data and method

## Scope

The project began keeping its own air-alert record on **10 October 2026**, when alerts had become a persistent interruption to daily life. The score covers Kyiv City from that date through 31 December. It does not claim to reconstruct a complete project record for 1–9 October.

Kyiv City only is included. Kyiv Oblast and nationwide alerts are excluded. Cross-midnight intervals continue across the day rows but count once. The 25 October clock change is retained in the local-date presentation; the source event order is used where timestamps do not carry an explicit UTC offset.

## Sources and credit

The project acknowledges four sources:

- [alerts.in.ua](https://alerts.in.ua/) — interval-level alert history and API.
- Kyiv City Military Administration (KCSA) — local official confirmation and corrections.
- [Kyiv Digital / Kyiv City open data](https://data.kyivcity.gov.ua/dataset/statystyka-povitrianykh-tryvoh-u-misti-kyievi) — the city's published alert history.
- [Air Alert Stat](https://air-alert-stat.com/en/) — a public comparison series built from Kyiv Digital data and alerts.in.ua.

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

The Kyiv Digital archive included airAlert.json and airAlertHistory.json. The latter has an XML payload despite its .json filename. Its outer event items use state 1 for alert start and 0 for alert end, with a created_at timestamp. Nested cause labels are not separate events. The original archive and source-file hashes are retained in the working research notes.

## Counting and duration

Use exact start and end times where the source provides them. Count a continuous alert once even if it crosses midnight. For daily visualisation, divide the display at local midnight without counting a cross-midnight event twice. Use the actual elapsed duration represented by the source timestamps.

Where sources split or merge an event differently, retain the best-supported interval and note only material differences. Do not spend time resolving immaterial one-minute variations. State clearly which source and cutoff support any published aggregate.

## 25 October clock change

Kyiv's clocks moved back on 25 October, repeating the local 03:00 hour. The Kyiv Digital archive stores local wall-clock timestamps without UTC offsets. Its sequence contains intervals at 03:06–03:26 and 03:38–04:04 on that date, but the raw timestamps alone do not identify which occurrence of 03:00 each belongs to. Preserve the source times and event order. Do not invent UTC offsets or claim that the score resolves the repeated hour. The limitation is recorded in [the exception ledger](data/exceptions.csv).

## Status

This is a working, source-specific snapshot through 16 December 2026, 00:50 Kyiv time. The four later alerts.in.ua intervals are cross-checked against the independent Kyiv city tracker. The remaining difference from the separate ukraine@war reconciliation is explicit and unresolved.
