# Kyiv, Interrupted

## The Sound of the Sirens

A day-by-day field of Kyiv City air-alert records. Each row represents one local calendar day. Every elapsed hour is shown from left to right, including hours with no alert. Alert segments occupy their actual position within each hour rather than being packed against the left edge. The repeated hour on the 25 October clock change is retained, giving that day 25 cells.

The homepage loads a compact local interval file at `data/intervals.json`, derived from the supplied Kyiv City Open Data Portal archive. The archive contains `airAlert.json` (3,002 interval records through 6 December) and `airAlertHistory.json` (6,107 state changes through 12 December at 11:35:51). The latter has an XML payload despite its .json filename. The dataset is administered by the Department of Municipal Safety and sourced from the Kyiv Digital information system. The local file is derived from that source alone.

The record covers 1 October 2026 at 00:00 Kyiv time to 12 December 2026 at 11:35:51 Kyiv time. It contains 475 alert intervals. Their reconstructed total is approximately 385–386 hours, or about 22% of the elapsed period. The source stores local timestamps without UTC offsets, and one alert begins at 03:38:32 on 25 October, during the repeated 03:00 hour. Reading the history in event order places this interval in the second 03:00 hour, from 03:38:32 to 04:04:06, or 26 minutes. This is an interpretation, not a distinction resolved by the timestamp itself. Under that interpretation, the reconstructed total is 385 hours 3 minutes. The alternative placement would add one hour. The page identifies the uncertainty rather than presenting false precision.

Yellow marks yellow-level alerts. Red marks red-level alerts. An outlined off-white segment marks an alert whose level is not recorded in the matching interval resource. Black marks time with no recorded alert. The visual distinguishes unknown level from a third severity. In the 1 October–12 December 2026 history, all 475 alert starts are represented. The 450 with exact matches in `airAlert.json` retain their recorded yellow or red levels. The other 25 have no matching level record and remain unknown. The history contains no direct active-to-active state transition during this period.

Only Kyiv City is in scope. The page filters territorial codes for Kyiv where the source provides them. It does not combine the official resource with other alert trackers or reconstructed records.

The previous interval calendar is preserved as [calendar.html](calendar.html). Background documentation from the earlier working dataset remains in [DATA.md](DATA.md) and [RECONCILIATION.md](RECONCILIATION.md).
