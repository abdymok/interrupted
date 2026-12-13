# Kyiv alert crosswalk — first reconciliation pass

## Corrected like-for-like comparison

The previous version of this note incorrectly compared the 468-event ukraine@war cumulative total with the Kyiv Digital subset beginning on 10 October. That comparison mixed start dates and overstated the difference. It is withdrawn.

The Kyiv Digital history contains **475 completed intervals** from 1 October through 12 December 2026, 11:35:51. Its total duration is **16 days, 1 hour, 2 minutes and 44 seconds**.

The ukraine@war method page records **468 completed intervals** and **15 days, 13 hours, 0 minutes and 53 seconds** through the 12 December, 11:35 all-clear. The historical method notes establish that its cumulative sequence includes October 1–31: the October 31 working baseline is 217 alerts. On that reading, the comparison is the same start date and effectively the same end event:

- Count difference: Kyiv Digital has **7 more intervals**.
- Duration difference: Kyiv Digital has **12 hours, 1 minute and 51 seconds more**.
- The dashboard caption currently says “completed since Oct. 10”. That caption conflicts with the cumulative method audit, which includes October 1–9. It must be checked and corrected before publication. Do not use the caption as evidence of the series start.

The last source interval ends at 11:35:51; the tracker reports its all-clear at 11:35 and rounds the interval to 1 hour 14 minutes. The exact cutoffs therefore differ by 51 seconds.

## What the first daily crosswalk establishes

The method page's “Recent interval reconciliation” table gives daily tracker counts and source-reported minutes for 5 November–4 December. Those 30 daily rows sum to **182 intervals** and **7,448 reported minutes**.

The Kyiv Digital history has **186 intervals** and **7,806.18 minutes** over the same start-date window. This daily table is not an interval-by-interval export, so the comparison is diagnostic rather than a final event match.

- On 26 of the 30 dates, the daily counts match.
- On 30 November, the tracker table gives 2 intervals and 133 minutes. Kyiv Digital has 3 intervals and 282 minutes.
- On 4 December, the tracker table gives 1 interval and 40 minutes. Kyiv Digital has 4 intervals and 178 minutes.
- Those two dates account for all four count differences in this 30-day slice.
- On the other 28 dates, counts match, but durations still differ because the tracker uses source-reported rounded minutes and, in some cases, a different source or interval interpretation.

See [the daily crosswalk CSV](data/tracker-crosswalk-nov05-dec04.csv). Positive duration differences in that file mean the tracker total is longer; negative values mean Kyiv Digital is longer.

## Known structural causes of non-equivalence

The method audit explicitly documents several types of divergence:

1. **Split versus continuous intervals.** On 11 December, alerts.in.ua splits 01:50–02:23 into two intervals, while Kyiv Digital records one continuous interval. The working record deliberately follows Kyiv Digital for this event: one interval, 33 source-reported minutes.
2. **Rounded/source-reported durations.** Many daily rows differ from timestamp subtraction by one to nine minutes. The working dashboard retains source-reported durations where specified.
3. **Daily aggregates replacing individual intervals.** Some snapshots use alerts.in.ua daily totals where individual endpoints are unavailable or where the aggregate is selected as the working source.
4. **History refresh/cutoff differences.** The official Kyiv Digital public history was sometimes behind tracker updates. Intervals were added from tracker evidence and later checked against the official history.
5. **Unresolved older events.** The method says older intervals with unresolved boundaries or uncertain duration are excluded rather than estimated.

These are documented practices, not a full explanation of the seven-event / 12-hour difference.

## Current conclusion

The comparison is now correctly framed as **475 Kyiv Digital intervals versus 468 ukraine@war working intervals**, with a duration difference of **12:01:51**. The first daily crosswalk identifies a small set of count mismatches in late November and early December, but the full seven-event difference and duration difference are not yet allocated event by event.

Do not merge the records or alter the score marks on the basis of this first pass. The score remains a faithful visualization of the Kyiv Digital history snapshot. The tracker remains a separate, reconciled working record.

## Next audit work

- Verify the dashboard's “since Oct. 10” label against the method's October 1–31 baseline.
- Recover the interval-level source snapshots used in the October and December reconciliations, not just the narrative totals.
- Match each tracker interval to Kyiv Digital by start/end proximity, allowing documented splits and merges.
- Keep source-reported duration differences separate from event-count differences.
- Publish an exception ledger with a reason and evidence reference for every unmatched or merged event.
