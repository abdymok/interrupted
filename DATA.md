# Data and method

## Source

Kyiv City open-data portal, dataset **Статистика повітряних тривог у місті Києві**. The dataset is supplied by the Kyiv Digital mobile-services information system and administered by the Kyiv Department of Municipal Security.

- [Dataset page](https://data.kyivcity.gov.ua/dataset/statystyka-povitrianykh-tryvoh-u-misti-kyievi)
- [airAlert.json resource download](https://data.kyivcity.gov.ua/dataset/bb0f27d3-00e2-414a-9d6e-a8b6633f8a2a/resource/5e4fb8a8-f0c8-4a12-885f-192d1f0dba75/download/airalerts.json)
- Resource modified: 7 December 2026, 08:00 Kyiv time.
- Archive generated: 13 December 2026, 02:07 (as recorded in its structure file).
- Original ZIP SHA-256: `62918f0345c074953e26f646acaff66270ac45b49884e0f2d97b7f3dc40e62dc`.
- Original `airAlert.json` SHA-256: `4b5e16a605d1eed130ad85fbfd426f9f109e3696325f26caa87083cc436c0326`.

The archive contains both `airAlert.json` and `airAlertHistory.json`. The latter has an XML payload despite its `.json` filename. Its `state` field uses 1 for alert start and 0 for alert end, with a `created_at` timestamp. The parser uses only outer event items with `created_at`; nested `<causes><item>` values are cause labels, not separate events. The 53 irregular start/end state sequences in the archive occur in older 2022 data, outside this score's period. The selected 2026 sequence has no such irregularities.

## Scope and results

The score starts at 00:00 on 1 October 2026 and ends at the last available history transition, 12 December 2026 at 11:35:51. It includes Kyiv City territorial code `UA80000000000093317` only. No Kyiv Oblast or nationwide alerts are included.

The combined Kyiv Digital snapshot contains 475 intervals: 224 beginning in October, 192 in November and 59 in December 1–12. The total duration is 16 days, 1 hour, 2 minutes and 44 seconds. The measurement window is 72 days, 12 hours, 35 minutes and 51 seconds, including the 25-hour day on 25 October. Time under alert is 22.12% of the elapsed window. There are 14 intervals crossing midnight. They continue across two score rows but count once. No duplicate interval pairs or overlapping consecutive intervals were found.

The 450 intervals in `airAlert.json` all match the paired start/end transitions in `airAlertHistory.json`. The history resource supplies 25 later intervals not present in the weekly chronology file. These are two resources from the same Kyiv Digital platform, not independent sources.

## Important discrepancy with the ukraine@war tracker

For a like-for-like period beginning 10 October and ending 12 December at 11:35:51, the Kyiv Digital history yields **404 intervals** and **13 days, 14 hours, 35 minutes and 9 seconds** under alert.

The ukraine@war chronology dashboard records **468 completed intervals** and **15 days, 13 hours, 0 minutes and 53 seconds** through the 12 December, 11:35 all-clear. The difference is **64 intervals** and **1 day, 22 hours, 25 minutes and 44 seconds**.

This is substantial and unresolved. The dashboard is a separate compiler/tracker reconciliation using alerts.in.ua and source-reported durations in some cases. The two totals must remain separate until the interval-level differences are reconciled. This score currently visualizes the Kyiv Digital record, not the ukraine@war dashboard total.

## Clock change and duration method

Source timestamps are local date-time strings without UTC offsets. On 25 October 2026, Kyiv clocks moved back from 04:00 EEST to 03:00 EET. Both resources list the early intervals in this order: 03:06:37–03:20:43, then 03:38:32–04:04:06. The second interval is interpreted as occurring in the repeated (second) 03:00 hour. The sequence of state transitions supports this interpretation, but the source does not encode an offset or fold marker.

Cumulative alert duration is the sum of displayed local timestamp differences, consistent with that chronology. The elapsed measurement window is calculated in `Europe/Kyiv`, including the 25-hour day on 25 October.

## Compact interval data

`data/intervals.json` stores the 475 intervals as arrays:
`[uid_offset_or_minus_one, start_day_index, start_seconds, end_day_offset, end_seconds]`.

For non-negative UID offsets, add the file's `uid_base` value (2553) to recover the original `airAlert.json` UID. A value of -1 means the interval is present only in `airAlertHistory.json`, which does not supply a unique interval ID. Times are Kyiv local clock times, to the second.

The full period is 92 calendar days, not 90. This is a measured snapshot through 12 December, not the final quarter record.
