# Kyiv alert crosswalk — first reconciliation pass

## Corrected like-for-like comparison

The previous version of this note incorrectly compared the 468-event ukraine@war cumulative total with the Kyiv Digital subset beginning on 10 October. That comparison mixed start dates and overstated the difference. It is withdrawn.

The Kyiv Digital history contains **475 completed intervals** from 1 October through 12 December 2026, 11:35:51. Its total duration is **16 days, 1 hour, 2 minutes and 44 seconds**.

The ukraine@war method page records **468 completed intervals** and **15 days, 13 hours, 0 minutes and 53 seconds** through the 12 December, 11:35 all-clear. The historical method notes establish that its cumulative sequence includes October 1–31: the October 31 working baseline is 217 alerts. On that reading, the comparison is the same start date and effectively the same end event:

- Count difference: Kyiv Digital has **7 more intervals**.
- Duration difference: Kyiv Digital has **12 hours, 1 minute and 51 seconds more**.
- The dashboard caption currently says “completed since Oct. 10”. That caption conflicts with the cumulative method audit, which includes October 1–9. It must be checked and corrected before publication. Do not use the caption as evidence of the series start.

The last source interval ends at 11:35:51; the tracker reports its all-clear at 11:35 and rounds the interval to 1 hour 14 minutes. The exact cutoffs therefore differ by 51 seconds.

The October 31 method-audit baseline is **217 tracker intervals** and approximately **184 hours, 23 minutes**. Kyiv Digital has **224 intervals** and **194 hours, 53 minutes, 23 seconds** in October. The October count gap is therefore 7 intervals, and the duration gap is approximately 10 hours, 30 minutes. From November 1 through December 12, both cumulative records add 251 intervals (468−217 for the tracker; 475−224 for Kyiv Digital). The total seven-event difference is therefore already present at the October 31 baseline, although daily differences later in the period offset one another.

Using 184:23:00 as the rounded October tracker duration for an indicative decomposition, the remaining-period durations are 188:37:53 for the tracker and 190:09:21 for Kyiv Digital, a further difference of 1:31:28. This is approximate because the October tracker baseline is stated in rounded hours and minutes.

## What the first tracker table actually establishes

The method page's “Recent interval reconciliation” table contains rows dated 5 November–4 December. It is a historical audit snapshot, not a complete, consistently cut-off daily export. Some rows are additions after an earlier cumulative cutoff, while earlier intervals are already included in the baseline. Its rows cannot safely be summed and compared with the complete Kyiv Digital calendar-day totals.

Two examples show why:

- **30 November:** the table's 2 intervals and 133 minutes are the additions after a previously established 06:05 all-clear baseline. The earlier 03:37–06:05 interval is already included in the cumulative baseline. Kyiv Digital has 3 intervals starting on 30 November. The apparent one-event difference disappears when the baseline is respected.
- **4 December:** the table's 1 interval and 40 minutes corresponds to 03:12–03:52. The later method narrative then lists three more intervals at 10:07, 19:43 and 21:20, but labels them as December 5. Kyiv Digital timestamps those three intervals on December 4. This is a one-day dating discrepancy that needs interval-level source verification, not an extra-alert count.

The raw table values have been preserved in [the tracker audit-table snapshot](data/tracker-audit-table-snapshot-nov05-dec04.csv). The CSV includes the Kyiv Digital full-day values alongside the historical table values for reference only. Its naïve differences are deliberately labelled as invalid daily comparisons. No valid 30-day total or count difference is inferred from this table.

## Known structural causes of non-equivalence

The method audit explicitly documents several types of divergence:

1. **Split versus continuous intervals.** On 11 December, alerts.in.ua splits 01:50–02:23 into two intervals, while Kyiv Digital records one continuous interval. The working record deliberately follows Kyiv Digital for this event: one interval, 33 source-reported minutes.
2. **Rounded/source-reported durations.** Many daily rows differ from timestamp subtraction by one to nine minutes. The working dashboard retains source-reported durations where specified.
3. **Daily aggregates replacing individual intervals.** Some snapshots use alerts.in.ua daily totals where individual endpoints are unavailable or where the aggregate is selected as the working source.
4. **History refresh/cutoff differences.** The official Kyiv Digital public history was sometimes behind tracker updates. Intervals were added from tracker evidence and later checked against the official history.
5. **Unresolved older events.** The method says older intervals with unresolved boundaries or uncertain duration are excluded rather than estimated.

These are documented practices, not a complete event-by-event explanation of the duration difference. The method's October 31 cumulative baseline is 217 tracker alerts, against 224 in Kyiv Digital. From that baseline to December 12, both records add 251 intervals, so the seven-event gap is already present by October 31. The dashboard's stated October 10 start remains inconsistent with the method's October 1 baseline.

## Current conclusion

The comparison is now correctly framed as **475 Kyiv Digital intervals versus 468 ukraine@war working intervals**, with a duration difference of **12:01:51**. The first audit-table comparison is not a valid daily crosswalk because its rows are incremental snapshots rather than complete daily totals. The full seven-event difference and duration difference are not yet allocated event by event.

Do not merge the records or alter the score marks on the basis of this first pass. The score remains a faithful visualization of the Kyiv Digital history snapshot. The tracker remains a separate, reconciled working record.

## Next audit work

- Verify the dashboard's “since Oct. 10” label against the method's October 1–31 baseline.
- Recover the interval-level source snapshots used in the October and December reconciliations, not just the narrative totals.
- Match each tracker interval to Kyiv Digital by start/end proximity, allowing documented splits and merges.
- Keep source-reported duration differences separate from event-count differences.
- Publish an exception ledger with a reason and evidence reference for every unmatched or merged event.
