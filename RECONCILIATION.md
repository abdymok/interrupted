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

The score and compact interval file are filtered to the agreed 10 October start. The supplied Kyiv Digital archive yields 404 intervals through 12 December 2026 at 11:35:51 Kyiv time. Four later completed intervals originally attributed to alerts.in.ua are corroborated by the city history feed to the minute. Fifteen additional intervals are reconstructed from the public city history. The current score is **425 intervals through 20 December at 09:39:13**, with endpoint-derived duration **14 days, 1 hour, 25 minutes and 57 seconds**. These remain provisional, source-specific figures. The latest preserved city-history snapshot was retrieved on Dec. 20 at 10:07:05 UTC; no later tracker-only report is included without city confirmation.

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

The Dec. 20 public city-history snapshot extends the completed transition sequence to 09:39:13 Kyiv time. Seven further completed intervals are reconstructed after the previous 23:48 Dec. 18 cutoff, bringing the score to 425 intervals and 14d 1h 25m 57s. The seven exact intervals and endpoint durations are listed in [DATA.md](DATA.md) and [the reconciliation addendum](data/city-history-reconciliation-2026-12-20.csv). No later tracker-only report is included pending city confirmation.
