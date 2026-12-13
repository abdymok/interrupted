# Kyiv alert crosswalk — reconciliation status, 13 December 2026

## Scope and current totals

The Kyiv Digital archive contains **475 completed Kyiv City intervals** from 1 October through 12 December 2026, 11:35:51. Its endpoint-derived total is **16 days, 1 hour, 2 minutes and 44 seconds**.

The latest cumulative figure in the ukraine@war Method page is **468 completed alerts** and **15 days, 13 hours, 0 minutes and 53 seconds** through the 12 December, 11:35 all-clear. The two cutoffs differ by 51 seconds.

The arithmetic difference is seven events and 12 hours, 1 minute and 51 seconds. This is an aggregate comparison, not yet a fully demonstrated like-for-like interval crosswalk. Both series must remain intact.

## Start-date issue — unresolved, not a settled caption error

The live chronology dashboard labels its air-alert count “completed since Oct. 10”. The Method page says the separate Kyiv air-alert series begins on October 10, when the dashboard was first published.

The same Method page's historical alert audit, however, explicitly describes an **October 1–31 working total of 217 alerts and approximately 184 hours, 23 minutes**. It then adds 251 alerts between that October 31 baseline and the December 12 total of 468. Its arithmetic therefore carries the 217-alert October baseline into the 468 total.

Those statements describe two potentially different things — the public dashboard's launch date and a later retrospective working baseline — but the page does not explain the relationship clearly enough to establish the exact scope of the 468 total. It is not safe to say either that the “since Oct. 10” label is simply wrong or that 468 is demonstrably an Oct. 10–Dec. 12 count. The start-date definition needs a dated dashboard snapshot or an explicit clarification in the tracker audit.

The 217 figure is a published October 1–31 working baseline. Kyiv Digital records 224 intervals beginning in October. The seven-event difference at that monthly boundary is a valid comparison only if both October totals cover the same calendar dates and apply the same event inclusion rules. The Method page's wording points to an October 1–31 tracker baseline, but its separate statement that the alert series begins October 10 leaves that scope unresolved.

From the published October baseline to December 12, both arithmetic sequences add 251 events (468−217 and 475−224). This establishes how the totals were carried forward in the Method notes. It does not, by itself, prove that every event in the two source lists has been matched.

## The live chronology page is behind the Method page

The live chronology dashboard currently shows 467 alerts and 15 days, 11 hours, 46 minutes and 53 seconds through December 11 at 22:07. Its update note is dated December 12 at 08:09.

The Method page contains a later December 13, 01:49 update adding the December 12 interval from 10:21 to 11:35, reported as 1 hour 14 minutes. That produces 468 alerts and 15 days, 13 hours, 0 minutes and 53 seconds. The Method page and live chronology dashboard are therefore at different cutoffs. The 468 figure should not be described as the current visible dashboard figure until the chronology page is updated.

## What the November 5–December 4 table establishes

The Method page's “Recent interval reconciliation” table is a historical audit snapshot, not a complete, consistently cut-off daily export. Its rows cannot safely be summed and compared with complete Kyiv Digital calendar-day totals.

Two examples illustrate the problem:

- **November 30:** the table reports two intervals and 133 minutes after a previously established 06:05 all-clear baseline. The 03:37–06:05 interval is already in that baseline. Kyiv Digital has three intervals starting on November 30. Comparing the table row with the full Kyiv Digital day creates a false one-event difference.
- **December 4–5:** the table lists one December 4 interval, 03:12–03:52. The later narrative says that three intervals at 10:07, 19:43 and 21:20 were added after the December 4, 03:52 cutoff, but labels the update “On Dec. 5” and gives a cumulative cutoff of December 4, 22:18. The date labels and cutoff are internally inconsistent. Kyiv Digital timestamps for the corresponding clock-time events place them on December 4. This needs the original tracker snapshot to settle; it is not safe to allocate these events by the prose date alone.

The raw table values are preserved in [the tracker audit-table snapshot](data/tracker-audit-table-snapshot-nov05-dec04.csv). Its naïve daily differences are deliberately labelled invalid. No 30-day total or event-count difference is inferred from that table.

## Known interval-level differences and duration practices

1. **Split versus continuous interval, December 11.** alerts.in.ua lists 01:50–02:17 and 02:19–02:23 as two alerts. Kyiv Digital and the independent Kyiv tracker list one continuous 01:50–02:23 interval. The ukraine@war working count deliberately follows Kyiv Digital for this event: one interval, 33 source-reported minutes.
2. **Start-time differences.** The Method notes record alerts.in.ua at 09:00 and Kyiv Digital at 08:59 for the December 2 alert. They are treated as one event, with the one-minute discrepancy retained.
3. **Other endpoint differences.** The Method page records several one-minute start/end differences and daily-duration differences of up to several minutes. Its working totals often use source-reported minutes or a daily aggregate rather than recalculating from displayed endpoints.
4. **Daily aggregates.** Some tracker snapshots provide a daily count and duration but not individual interval endpoints. Those aggregates can support a cumulative total but cannot support an interval-by-interval match.
5. **History refresh and cutoff differences.** The Method notes document occasions when the Kyiv Digital public history had not yet advanced to the latest tracker interval, and occasions when an independent tracker snapshot was older than the check time.
6. **Unresolved older intervals.** The Method says intervals with unresolved boundaries or uncertain duration are excluded rather than estimated.

These practices explain why durations can differ without implying a different number of events. They do not yet explain the aggregate 12:01:51 duration difference or allocate the seven-event count difference.

## Current conclusion

- Kyiv Digital: **475 intervals**, **16d 1h 2m 44s**, 1 October–12 December 11:35:51.
- ukraine@war Method page: **468 intervals**, **15d 13h 0m 53s**, through 12 December 11:35.
- Aggregate arithmetic difference: **7 intervals**, **12h 1m 51s**.
- Like-for-like start-date status: **unresolved**, because the Method page says the alert series begins October 10 while its retrospective audit uses an October 1–31 baseline.
- Live chronology dashboard: still displays 467 through December 11, 22:07; it has not yet incorporated the Method page's December 12 update.

Do not merge the records, alter the score marks, or claim that the two totals have been reconciled. The score remains a visualization of the Kyiv Digital archive snapshot. The tracker remains a separate working record.

## Next audit work

- Recover dated tracker snapshots for October 1–9 and the October 31 cumulative baseline. Establish whether the 217 October total is retrospective from October 1 or begins with the dashboard's October 10 launch.
- Recover the original alerts.in.ua interval snapshots used for the December 4–5 entries and the cumulative total of 468.
- Match tracker intervals to Kyiv Digital by start/end proximity, allowing documented splits and merges.
- Keep event-count differences separate from source-reported duration differences.
- Build an exception ledger with a reason and evidence reference for every unmatched, split, merged or date-shifted event.
