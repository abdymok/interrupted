# Kyiv, Interrupted

## The Sound of the Sirens

A wordless chronological field of hourly air-alert records for Kyiv City.

The homepage loads a local, compact interval file at `data/intervals.json`, derived from the supplied Kyiv City Open Data Portal archive. That archive contains `airAlert.json` (3,002 interval records through 6 December) and `airAlertHistory.json` (6,107 state changes through 12 December at 11:35:51). The latter has an XML payload despite its .json filename. The dataset is administered by the Department of Municipal Safety and sourced from the Kyiv Digital information system. The local file is derived from that source alone.

The graphic runs from 10 October 2026 at 00:00 to the archive's latest state change on 12 December at 11:35:51 Kyiv time. The first 63 calendar days contain 1,513 elapsed hours because 25 October included a repeated hour. The additional 11 hours, 35 minutes and 51 seconds bring the full span to 1,524 hours, 35 minutes and 51 seconds. The final mark is partial. Red marks the portion of an hour covered by an alert.

Only Kyiv City is in scope. The page filters territorial codes for Kyiv where the source provides them. It does not combine the official resource with other alert trackers or reconstructed records.

The previous interval calendar is preserved as [calendar.html](calendar.html). Background documentation from the earlier working dataset remains in [DATA.md](DATA.md) and [RECONCILIATION.md](RECONCILIATION.md).
