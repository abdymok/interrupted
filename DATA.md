# Data and method

Source: Kyiv City open-data portal, dataset **Статистика повітряних тривог у місті Києві**, resource `airAlert.json` (ID `5e4fb8a8-f0c8-4a12-885f-192d1f0dba75`). The resource is supplied by the Kyiv Digital mobile-services information system and administered by the Kyiv Department of Municipal Security.

- [Dataset page](https://data.kyivcity.gov.ua/dataset/statystyka-povitrianykh-tryvoh-u-misti-kyievi)
- [Resource download](https://data.kyivcity.gov.ua/dataset/bb0f27d3-00e2-414a-9d6e-a8b6633f8a2a/resource/5e4fb8a8-f0c8-4a12-885f-192d1f0dba75/download/airalerts.json)
- Resource modified: 7 December 2026, 08:00 Kyiv time.
- Archive generated: 13 December 2026, 02:07 (as recorded in the structure file).
- Original ZIP SHA-256: `62918f0345c074953e26f646acaff66270ac45b49884e0f2d97b7f3dc40e62dc`.
- Original airAlert.json SHA-256: `4b5e16a605d1eed130ad85fbfd426f9f109e3696325f26caa87083cc436c0326`.

## Scope and results

The score starts at 00:00 on 1 October 2026 and runs through the portal's 7 December 08:00 update. It uses only Kyiv City territorial code `UA80000000000093317`. The last recorded interval ended on 6 December at 22:18:17. The 7 December row is partial.

The snapshot contains 450 intervals: 224 beginning in October, 192 in November and 34 in December 1–6. Their cumulative duration is 15 days, 10 hours, 57 minutes and 54 seconds, equal to 22.94% of the 67-day, 9-hour elapsed measurement window. Thirteen intervals cross midnight. They are split visually across two rows but counted once. No duplicate IDs, duplicate interval tuples or overlapping consecutive intervals were found.

All 450 start/end pairs match the paired state transitions in the bundled `airAlertHistory.json`. This is an internal cross-check between two resources from the same Kyiv Digital source, not independent source validation.

## Clock change

The source timestamps are local date-time strings without UTC offsets. On 25 October 2026, Kyiv clocks moved back from 04:00 EEST to 03:00 EET. Both resources list the early intervals in this order: 03:06:37–03:20:43, then 03:38:32–04:04:06. The second is interpreted as occurring in the repeated (second) 03:00 hour. Durations use displayed local-clock differences, consistent with this chronology. The source does not encode an offset or fold marker, so the interpretation is documented rather than written into source values.

## Compact interval data

`data/intervals.json` contains the 450 selected records as arrays:
`[source_uid, start_day_index_from_2026-10-01, start_seconds_after_local_midnight, end_day_offset, end_seconds_after_local_midnight]`.
Values are Kyiv local clock times. This compact representation retains each source UID and the exact second-level start/end times. The original downloaded source file remains unchanged and is identified by the SHA-256 above.

The complete period is 92 calendar days, not 90. This is the first measured snapshot, not the final December record.
