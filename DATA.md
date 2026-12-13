# Data and method

## Homepage graphic: official source

The current homepage reads the downloadable `airAlert.json` resource directly from the [Kyiv City Open Data Portal](https://data.kyivcity.gov.ua/dataset/statystyka-povitrianykh-tryvoh-u-misti-kyievi/resource/5e4fb8a8-f0c8-4a12-885f-192d1f0dba75). The dataset is administered by the Department of Municipal Safety and sourced from the Kyiv Digital information system. The resource describes each alert with an identifier, territorial code, event type and start/end timestamps.

The graphic covers the 63-day interval from 10 October 2026 at 00:00 Kyiv time to 12 December 2026 at 00:00 Kyiv time. It contains **1,513 elapsed hourly positions**, not 1,512, because Kyiv's clocks moved back on 25 October and that date contained a repeated hour. Each square represents one elapsed hour. Red is proportional to the part of that hour covered by an alert. The two soft smudges are placed over the two days with the greatest alert duration in this source.

The portal listed the resource as updated at **08:00 on 7 December 2026**. The graphic hatches time after that publication point. Those marks mean that this release does not report the later period; they do not mean that the city was free of alerts. The page does not combine this resource with alerts.in.ua, Air Alert Stat, the project's reconstructed interval file, nationwide data or fatality figures.

## Earlier research notes

The following sections document the earlier working interval calendar and its reconciliation process. They remain in the repository for provenance, but they are not inputs to the current homepage graphic.

## Earlier calendar scope

The project began keeping its own air-alert record on **10 October 2026**, when alerts had become a persistent interruption to daily life. The calendar covers Kyiv City from that date through 31 December. It does not claim to reconstruct a complete project record for 1–9 October.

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

The calendar and compact interval file have been filtered to the agreed project start of **10 October 2026**. This working snapshot contains **404 intervals** from the supplied Kyiv Digital archive through **12 December 2026 at 11:35:51 Kyiv time**. The endpoint-derived total is **13 days, 14 hours, 35 minutes and 9 seconds**. This is a source-specific working figure, not the final reconciled project count or duration.

The earlier, unfiltered Kyiv Digital snapshot contained 475 intervals from 1 October through the same cutoff. Filtering out the 71 intervals that began before 10 October leaves 404. The earlier 475-interval total and its 16-day, 1-hour, 2-minute, 44-second duration must not be presented as the project's figures.

Basic structural checks on the filtered set find 11 intervals crossing midnight and no overlapping intervals. Twenty-five history-derived intervals have no matching airAlert UID and remain explicitly marked as such in the compact file.

The Kyiv Digital archive included airAlert.json and airAlertHistory.json. The latter has an XML payload despite its .json filename. Its outer event items use state 1 for alert start and 0 for alert end, with a created_at timestamp. Nested cause labels are not separate events. The original archive and source-file hashes are retained in the working research notes.

## Counting and duration

Use exact start and end times where the source provides them. Count a continuous alert once even if it crosses midnight. For daily visualisation, divide the display at local midnight without counting a cross-midnight event twice. Use the actual elapsed duration represented by the source timestamps.

Where sources split or merge an event differently, retain the best-supported interval and note only material differences. Do not spend time resolving immaterial one-minute variations. State clearly which source and cutoff support any published aggregate.

## 25 October clock change

Kyiv's clocks moved back on 25 October, repeating the local 03:00 hour. The Kyiv Digital archive stores local wall-clock timestamps without UTC offsets. Its sequence contains intervals at 03:06–03:26 and 03:38–04:04 on that date, but the raw timestamps alone do not identify which occurrence of 03:00 each belongs to. Preserve the source times and event order. Do not invent UTC offsets or claim that the score resolves the repeated hour. The limitation is recorded in [the exception ledger](data/exceptions.csv).

## Status

This is a working branch, not a publication. The calendar reflects the agreed project start and a clearly labelled Kyiv Digital snapshot, but it remains provisional pending comparison with the project's contemporaneous notes, alerts.in.ua and KCSA records. No merge or deployment has been made.
