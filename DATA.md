# Data and method

## Scope

The project began keeping its own air-alert record on **10 October 2026**, when alerts had become a persistent interruption to daily life. The score covers Kyiv City from that date through 31 December 2026. It does not claim to reconstruct a complete project record for 1–9 October.

Kyiv City only is included. Kyiv Oblast and nationwide alerts are excluded. Cross-midnight intervals continue across the day rows but count once. The 25 October clock change is handled using Europe/Kyiv local time and the source's event order where timestamps do not carry an explicit UTC offset.

## Sources and credit

The project acknowledges four sources:

- [alerts.in.ua](https://alerts.in.ua/) — interval-level alert history and API.
- Kyiv City Military Administration (KCSA) — local official confirmation and corrections.
- [Kyiv Digital / Kyiv City open data](https://data.kyivcity.gov.ua/dataset/statystyka-povitrianykh-tryvoh-u-misti-kyievi) — the city's published alert history.
- [Air Alert Stat](https://air-alert-stat.com/en/) — a public comparison series built from Kyiv Digital data and alerts.in.ua.

The project also credits its own contemporaneous record-keeping. Its notes and snapshots are part of the provenance of this work.

These sources have different coverage, update schedules and counting conventions. Their totals need not match exactly. The aim is a faithful, traceable account, not artificial agreement.

## Current working data snapshot

The current data/intervals.json and score.svg were initially assembled from the Kyiv Digital archive supplied for the project. That exploratory snapshot begins on 1 October and therefore does **not** define the project's coverage period. It must be filtered/rebuilt from 10 October and checked against the agreed sources before the score is treated as the measured project record.

The earlier Kyiv Digital snapshot contained 475 intervals through 12 December 2026 at 11:35:51, with an endpoint-derived duration of 16 days, 1 hour, 2 minutes and 44 seconds. Those figures describe that source snapshot only. They are not the project's final count or duration and should not be presented as such.

The Kyiv Digital archive included airAlert.json and airAlertHistory.json. The latter has an XML payload despite its .json filename. Its outer event items use state 1 for alert start and 0 for alert end, with a created_at timestamp. Nested cause labels are not separate events. The original archive and source-file hashes are retained in the working research notes.

## Counting and duration

Use exact start and end times where the source provides them. Count a continuous alert once even if it crosses midnight. Where sources split or merge an event differently, retain the source representation used for the score and note only material differences. Do not spend time resolving immaterial one-minute variations.

Use the alert interval's actual elapsed duration. For daily visualisation, divide the display at local midnight without counting a cross-midnight event twice. State clearly which source and cutoff support any published aggregate.

## Status

This is a working branch, not a publication. The current graphic and interval file remain provisional until the 10 October start and the source hierarchy above are reflected in the data. No merge or deployment has been made.
