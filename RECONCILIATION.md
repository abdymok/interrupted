# Source note and reconciliation policy

## Project record

Kyiv, Interrupted began keeping its own record of Kyiv City air alerts on **10 October 2026**. By then, the alerts had become a persistent interruption to daily life. The project does not claim a complete contemporaneous record for 1–9 October.

The score covers 10 October–31 December 2026. It records Kyiv City only, not Kyiv Oblast or nationwide alerts.

## Sources acknowledged

The project credits four public sources:

1. **Kyiv Data Portal / Kyiv Digital** — the public `airAlert.json` interval dataset and `airAlertHistory` JSON resource, used for new collection.
2. **Kyiv City Military Administration (KCSA)** — local official confirmation and corrections.
3. **alerts.in.ua** — retained only as the historically attributed source for four earlier intervals, now corroborated by the city history feed.
4. **Air Alert Stat** — a historical comparison reference only, not a source for new collection.

The project also credits its own contemporaneous record-keeping. Its dated notes and snapshots are retained as part of the record's provenance.

These sources are not four wholly independent measurements. Air Alert Stat explicitly combines Kyiv Digital and alerts.in.ua. Kyiv Digital and KCSA are also institutionally connected to the city's alert-information process. We credit each for the contribution it makes, without implying independence where it does not exist.

## Practical source policy

Use the city's publicly accessible `airAlert.json` and `airAlertHistory` resources for new collection. City-data requests are unauthenticated and use no city-service or third-party API token, registration or private credential. GitHub Actions uses its automatically issued short-lived repository token only to commit archived responses. Use KCSA for local official confirmation and corrections. Retain alerts.in.ua and Air Alert Stat only where needed to explain the provenance of earlier records or historical comparisons; do not use them to extend the series.

Where the sources differ slightly in start/end times, split/continuous representation or daily totals, retain the best-supported interval and record a brief note only when the difference is material. Do not force the sources to agree and do not spend disproportionate time reconciling small discrepancies.

The city source feeds have different structures and coverage. `airAlert.json` is the published interval dataset and `airAlertHistory` is a state-change log; the latter contains consecutive same-state updates and must be parsed before interval reconstruction. Preserve every raw response and its retrieval metadata. Never assume that one feed is complete merely because it is current.

## Current working snapshot

The score and compact interval file are filtered to the agreed 10 October start. The supplied Kyiv Digital archive yields 404 intervals through 12 December 2026 at 11:35:51 Kyiv time. Seventy-five additional completed intervals are reconstructed from public city history. Eight intervals retain alerts.in.ua attribution: four earlier intervals corroborated by city history to the minute, two Dec. 18 intervals, and two provisional Dec. 30 intervals after the latest preserved municipal snapshot. The current score is **487 intervals through 30 December at 16:09**, with endpoint-derived duration **16 days, 2 hours, 33 minutes and 52 seconds**. The Dec. 30 municipal snapshot was retrieved at 13:51:41 Kyiv time and contains events through 11:27:11; the two later intervals retain their alerts.in.ua attribution and are not presented as city-history reconstructions.

The earlier 475-interval snapshot began on 1 October and included 71 intervals before the project's start. It is retained here only as a record of the exploratory stage. Its total must not be used as the project's measure.


## Dec. 17, 2026 city-source reconciliation

The first unauthenticated retrieval of the public city feeds is preserved in the [ukraine@war snapshot archive](https://github.com/abdymok/40/tree/kyiv-city-alert-snapshots/data/kyiv-city-alert-snapshots/2026/12/20261217T100317Z). It contains 3,027 `airAlert.json` interval rows, with the latest ending Dec. 12 at 11:35:51, and 6,125 `airAlertHistory` state-change items through Dec. 17 at 04:13:57. The history feed has 47 consecutive state-1 updates and six consecutive state-0 updates; do not count raw state-change items as alert intervals.

The Dec. 17 history confirms all 404 intervals in the existing Kyiv Digital base exactly to the second. It also corroborates the four later alerts.in.ua-attributed intervals to the minute. Their original source attribution remains unchanged. Five additional completed intervals occur after the current score cutoff: Dec. 16, 04:07:13–04:19:05; 12:19:08–12:54:46; 15:50:25–16:17:46; 22:49:31–23:05:30; and Dec. 17, 04:04:06–04:13:57. They total 1:40:41 by displayed endpoints. See [the nine-row reconciliation addendum](data/city-history-reconciliation-2026-12-17.csv).

At the Dec. 17 checkpoint, the score contained 413 intervals through 04:13:57. Records 409–413 were attributed to the public city `airAlertHistory` JSON resource. The subsequent Dec. 18 update adds records 414–416 and extends the daily aggregate graph through Dec. 18.

## Publication standard

The published score should state its coverage dates, Kyiv City scope, source acknowledgements and measurement cutoff. Its final count and duration must be calculated from the validated interval set for 10 October–31 December. The present graphic is a working visualisation of the filtered Kyiv Digital snapshot, four historically alerts.in.ua-attributed intervals corroborated by city history, and 15 later intervals reconstructed from the public city history. The separate ukraine@war reconciliation uses its own start date, cutoff and record-level methodology. Its historical aggregate is not a like-for-like comparison with this Kyiv, Interrupted score. No event-level reconciliation has been established; do not infer missing intervals from aggregate differences or blend the datasets.

No source series is treated as infallible. No source series is silently blended into another. The purpose is a clear, honest and auditable record.

The score remains a working record, not a certified registry or final quarter total.


## Dec. 18, 2026 city-source update

The score adds three completed intervals from the public Kyiv city `airAlertHistory` JSON resource: 06:11:30–06:25:05 (13m 35s), 07:44:00–08:18:38 (34m 38s), and 10:02:40–10:18:57 (16m 17s). The added endpoint duration is 1h 4m 30s. The updated score contains 418 intervals and 13d 20h 30m 20s through the 23:48 Kyiv-time all-clear. The Dec. 18 daily aggregate is partial and excludes any later alert. No earlier source attribution has been rewritten. The three additions are itemised in [the Dec. 18 city-history reconciliation](data/city-history-reconciliation-2026-12-18.csv).


## Dec. 19, 2026 update

Two completed Kyiv City alerts on Dec. 18 are added from alerts.in.ua Kyiv history: 15:24–15:38 and 23:03–23:48. Their displayed endpoint durations add 59 minutes. Independent trackers corroborate both alerts; one reports the first all-clear at 15:39, one minute later than alerts.in.ua. We retain the alerts.in.ua endpoint and record the discrepancy. The Dec. 18 public Kyiv Digital snapshot ended with the 10:18:57 all-clear, so these two later intervals retain alerts.in.ua attribution rather than being presented as city-history reconstructions. The total is 418 intervals and 13d 20h 30m 20s through the Dec. 18 23:48 all-clear.


## Dec. 21, 2026 city-history update

The Dec. 20 public city-history snapshot extends the completed transition sequence to 09:39:13 Kyiv time and is retained as a historical checkpoint. The seven intervals from that snapshot are listed in [the Dec. 20 reconciliation addendum](data/city-history-reconciliation-2026-12-20.csv). The later Dec. 23 city-history snapshot adds 15 completed intervals; their exact endpoints and durations are listed in [the Dec. 23 reconciliation addendum](data/city-history-reconciliation-2026-12-23.csv).



## Dec. 23, 2026 city-history update

The latest preserved public city-history snapshot is 20261223T112729Z, retrieved at 13:27:29.967 Kyiv time. Its 6,180 state-change items extend through an alert-on event at 13:20:54. After collapsing consecutive same-state events and pairing each alert-on with the next alert-off, 15 additional completed intervals are reconstructed through the 12:53:14 all-clear. The 13:20:54 alert was still active at retrieval and is excluded.

The 15 intervals add 11h 44m 06s. The current score is **440 intervals** and **14d 13h 10m 03s** through 23 December at 12:53:14 Kyiv time. The daily score has 75 rows (10 Oct–23 Dec); Dec. 21 has no completed interval starts, Dec. 22 has eight and Dec. 23 has six. The separate Oct. 1 daily aggregate and Dec. 18 partial-day graph remain unchanged. See [DATA.md](DATA.md) and [the Dec. 23 city-history reconciliation](data/city-history-reconciliation-2026-12-23.csv).


## Dec. 30, 2026 city-history and tracker reconciliation

A preserved Kyiv City airAlertHistory snapshot (`20261230T115141Z`) was retrieved at 2026-12-30 13:51:41.335040 Kyiv time. It contains 6,269 state-change items (3,155 state=1 and 3,114 state=0), with the latest event at 11:27:11. After sorting events chronologically, collapsing consecutive same-state updates and pairing each state=1 alert-on with the next state=0 alert-off, 45 additional completed intervals are reconstructed after the Dec. 23 12:53:14 cutoff. Their exact endpoints, causes and source metadata are preserved in [the 45-row Dec. 30 reconciliation addendum](data/city-history-reconciliation-2026-12-30.csv).

The latest municipal-history interval ends at 11:27:11. Two later completed Dec. 30 intervals are recorded from alerts.in.ua Kyiv history: 14:27–14:52 and 15:48–16:09. Both postdate the preserved city-history snapshot and therefore retain provisional alerts.in.ua attribution; neither is silently reclassified as city-history data. The first source reports 24 minutes while its displayed endpoints span 25 minutes. As throughout the score, cumulative duration uses displayed endpoint differences, with the source-reported value retained separately.

The completed score now contains **487 intervals** from 10 October through the Dec. 30 16:09 all-clear, totalling **16 days, 2 hours, 33 minutes and 52 seconds** by endpoint differences. The 82-row daily roll-up includes no completed citywide interval starts on Dec. 24 or Dec. 25 in the preserved city-history sequence. This remains a source-specific interval score, not a forced reconciliation with the separate ukraine@war alert aggregate.
