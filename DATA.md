# Data and method

## Homepage graphic: official source

The homepage loads the local `data/intervals.json` snapshot. It was derived from the archive supplied in this conversation, downloaded from the [Kyiv City Open Data Portal](https://data.kyivcity.gov.ua/dataset/statystyka-povitrianykh-tryvoh-u-misti-kyievi). The archive contains `airAlert.json` (3,002 interval records, latest ending 6 December) and `airAlertHistory.json` (6,107 state changes, latest at 11:35:51 on 12 December). The history resource has an XML payload despite its .json filename. The dataset is administered by the Department of Municipal Safety and sourced from the Kyiv Digital information system.

The graphic runs from 10 October 2026 at 00:00 Kyiv time to the latest history state change, 12 December at 11:35:51. The first 63 calendar days contain **1,513 elapsed hours**, not 1,512, because Kyiv's clocks moved back on 25 October and that date contained a repeated hour. The additional 11 hours, 35 minutes and 51 seconds bring the full span to **1,524 hours, 35 minutes and 51 seconds**. The final hourly position is partial. Red is proportional to the part of each position covered by an alert. The two soft smudges are placed over the two days with the greatest alert duration in this source.

The history snapshot ends at **11:35:51 on 12 December 2026**. The final mark stops at that cutoff. The page does not combine this resource with alerts.in.ua, Air Alert Stat, nationwide data or fatality figures.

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

The supplied archive's history items use state 1 for alert start and 0 for alert end, with a created_at timestamp. Nested cause labels are not separate events. The compact `data/intervals.json` file retains the 404 paired intervals used for the graphic, including the 25 history-derived periods without a matching airAlert UID. Source-local timestamps do not carry UTC offsets. On 25 October, the source event order places the 03:06 interval in the first 03:00 hour and the 03:38 interval in the repeated second 03:00 hour; the graphic preserves that ordering when positioning the marks.

## Counting and duration

Use exact start and end times where the source provides them. Count a continuous alert once even if it crosses midnight. For daily visualisation, divide the display at local midnight without counting a cross-midnight event twice. Use the actual elapsed duration represented by the source timestamps.

Where sources split or merge an event differently, retain the best-supported interval and note only material differences. Do not spend time resolving immaterial one-minute variations. State clearly which source and cutoff support any published aggregate.

## 25 October clock change

Kyiv's clocks moved back on 25 October, repeating the local 03:00 hour. The archive stores local wall-clock timestamps without UTC offsets. In the supplied history sequence, the 03:06–03:20 interval precedes the rollback and the 03:38–04:04 interval follows it. The graphic places those two intervals in the first and second 03:00 hours respectively, preserving their source order and original displayed times. This is a limited disambiguation of those two records, not a general conversion of the archive's timestamps to UTC. The limitation is recorded in [the exception ledger](data/exceptions.csv).

## Status

This is a working branch, not a publication. The calendar reflects the agreed project start and a clearly labelled Kyiv Digital snapshot, but it remains provisional pending comparison with the project's contemporaneous notes, alerts.in.ua and KCSA records. No merge or deployment has been made.


## Supplied source-file fingerprints

- `airAlert.json`: `4b5e16a605d1eed130ad85fbfd426f9f109e3696325f26caa87083cc436c0326`
- `airAlertHistory.json`: `ffa276ed13a2971096676562a902dcd29208de615f6c9932025c9f8cb897ef09`

These hashes identify the two resource files in the supplied 13 December 2026 Kyiv City Open Data archive. The homepage consumes the compact derived interval snapshot, not a browser-side request to the portal.
