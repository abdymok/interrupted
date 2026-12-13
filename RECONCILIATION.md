# Kyiv alert crosswalk — reconciliation status, 13 December 2026

## Scope and current totals

The Kyiv Digital archive contains **475 completed Kyiv City intervals** from 1 October through 12 December 2026, 11:35:51. Its endpoint-derived total is **16 days, 1 hour, 2 minutes and 44 seconds**.

The ukraine@war Method page records **468 completed intervals** and **15 days, 13 hours, 0 minutes and 53 seconds** through the 12 December, 11:35 all-clear. The two cutoffs differ by 51 seconds. The aggregate arithmetic difference is seven events and 12 hours, 1 minute and 51 seconds.

The October start-date question is now substantially resolved by contemporaneous repository history. The 468-event working sequence carries an October 1–31 baseline of 217 alerts. The October 12 dashboard snapshot was labelled **OCT 1–12** and reported 91 alerts “for October”; its method note explicitly said the count covered Kyiv from October 1. The October 13 snapshot likewise described 94 alerts as the October total. The October 31 running note then states that the October 1–31 working total was 217 alerts. This establishes that the working cumulative series is retrospective from October 1, even though the dashboard itself was first published on October 10.

The live Method page's sentence saying “The separate Kyiv air-alert series begins October 10” is therefore inconsistent with its own contemporaneous dashboard history and the October 1–31 cumulative calculation. October 10 is the dashboard publication date, not the start date of the retrospective alert count. The dashboard label “completed since Oct. 10” is misleading for the 468-event cumulative total if it is built on the 217-event October 1–31 baseline. This is an evidence-based documentation correction; no change has been made to the separate ukraine@war repository.

## Important limitation in the October 1–9 baseline

Resolving the cumulative start date does **not** mean the first nine days have a complete interval-level reconstruction.

The October 9 change note says the running count was 62 but that the month-to-date tally was under review. It also says the published Kyiv open-data history then available ended on October 5, and that the October 8–9 count remained unresolved. The October 12 dashboard subsequently used a Khanoff month-to-date aggregate of 91 alerts for October and explicitly described its coverage as October 1 through the latest snapshot. The October 8 interval-by-interval list was still described as unresolved in the October 12–13 methodology notes.

Thus the October 1–31 baseline is clearly intended to be retrospective from October 1, but the source history for October 1–9 is not fully recoverable from the surviving interval notes. The count can be carried as the project's published working baseline, but it cannot yet be independently rebuilt event by event from the surviving public record. Preserve that qualification rather than treating 217 as a complete audited interval ledger.

## What the early dashboard history establishes

The original Git history preserves the following snapshots:

- The October 12 update changed the dashboard period label from “OCT 1–11” to “OCT 1–12”, and the count from 83 to 89, based on a Khanoff month-to-date snapshot.
- A subsequent October 12 update reported 91 alerts for October and listed three October 12 intervals. Its note says the Khanoff statistics page showed 91 alerts for October and 3 days 8 hours under alert, and that the count covered Kyiv from October 1.
- The October 13 update reported 94 alerts for October and 84 hours under alert, while noting that the October 8 interval-by-interval history remained unresolved.
- The October 13 later update used a mixed-time working count of 98 after adding an ongoing interval to a 97-alert Khanoff snapshot. It explicitly warned that this was not a refreshed tracker aggregate.
- The October 14 dashboard returned to a 103-alert October total from the Kyiv-specific Khanoff tracker.

These are historical tracker snapshots, not a clean, independently reconstructed interval series. The dashboard values changed as tracker snapshots and provisional additions were reconciled.

Primary archival references:
- [October 12 dashboard update, 89 alerts](https://github.com/abdymok/40/commit/c3ee11c295af479e15923ace859242a65511d29e)
- [October 12 dashboard update, 91 alerts and October 1–12 scope](https://github.com/abdymok/40/commit/6ffe223e869068f3f8c11ffb1e55ade016998d09)
- [October 13 dashboard update, 94 alerts](https://github.com/abdymok/40/commit/11bcbea4e6532e548a62b2e23b71f827e4b77e4e)
- [October 13 provisional mixed-time update](https://github.com/abdymok/40/commit/319ee58edb8e21d53fac705d26ea905756bb01b0)
- [October 14 dashboard update, 103 alerts](https://github.com/abdymok/40/commit/075853fb957bc6de7f73e8848e845efa397e1a75)

## October aggregate comparison

The Method page states that the October 1–31 working baseline was **217 alerts** and approximately **184 hours, 23 minutes**. It also records that the Kyiv Digital API-based October aggregate reported **224 alerts** and **196 hours**. The count difference is seven. The duration difference is approximately 11 hours, 37 minutes, using the Method page's rounded tracker duration.

The separate Kyiv Digital archive used for this score contains 224 October intervals with endpoint-derived duration of **194 hours, 53 minutes and 23 seconds**. The apparent duration difference depends on which Kyiv Digital duration representation is used: the Method page cites a 196-hour API aggregate, while this score sums individual interval endpoints. These are not interchangeable duration measures. Retain all three figures with their source/method labels.

## Additional external comparator: Air Alert Stat

A further public dataset is available from [Air Alert Stat's Kyiv October 2026 archive](https://air-alert-stat.com/en/stats/kyiv/2026-10) and its [open daily CSV](https://air-alert-stat.com/open-data/kyiv-city-daily.csv). Its October page reports **226 alerts** and **196 hours, 28 minutes**. It publishes daily counts and durations and says it combines Kyiv Digital open data with alerts.in.ua from 16 September 2026, merging overlapping reports of the same alert.

This is useful as a third reconciliation series, but it is not an independent primary source: it reuses the same Kyiv Digital data and adds alerts.in.ua as an additional source. Its October total is two alerts above the Kyiv Digital 224-interval archive and nine above the ukraine@war 217-alert October working baseline. Its duration (196h28m) is also distinct from the 194h53m23s endpoint sum in this score and the approximately 184h23m tracker working duration. Do not blend these values. The 226 count suggests that source merging or inclusion rules may add events beyond the Kyiv Digital file, but the public monthly page alone does not identify which two events differ.

The CSV's daily schema is `date, alert_count, alert_seconds, alert_hours`. The monthly page's day-by-day counts allow a first date-level crosswalk. Against the 224 Kyiv Digital intervals in this score, Air Alert Stat matches on 29 of 31 October dates. It reports one additional interval beginning on **October 21** (6 versus 5) and one on **October 25** (9 versus 8). These are the two events behind the monthly 226-versus-224 count difference. The monthly page does not expose their start/end times, so they remain unmatched at interval level. Its daily duration is the union of alert time split at midnight, not a simple sum of completed interval durations. The daily count comparison is therefore useful; daily duration differences must be assessed separately.

## December cutoff and current publication lag

The live chronology dashboard currently displays 467 alerts and 15 days, 11 hours, 46 minutes and 53 seconds through December 11 at 22:07. The Method page contains a later December 13, 01:49 update adding the December 12 interval from 10:21 to 11:35, reported as 1 hour 14 minutes. That produces 468 alerts and 15 days, 13 hours, 0 minutes and 53 seconds. The Method page and live chronology dashboard are therefore at different cutoffs. The 468 figure should not be described as the current visible dashboard figure until the chronology page is updated.

## What the November 5–December 4 table establishes

The Method page's “Recent interval reconciliation” table is a historical audit snapshot, not a complete, consistently cut-off daily export. Its rows cannot safely be summed and compared with complete Kyiv Digital calendar-day totals.

Two examples illustrate the problem:

- **November 30:** the table reports two intervals and 133 minutes after a previously established 06:05 all-clear baseline. The 03:37–06:05 interval is already in that baseline. Kyiv Digital has three intervals starting on November 30. Comparing the table row with the full Kyiv Digital day creates a false one-event difference.
- **December 4–5:** the table lists one December 4 interval, 03:12–03:52. The later narrative says that three intervals at 10:07, 19:43 and 21:20 were added after the December 4, 03:52 cutoff, but labels the update “On Dec. 5” and gives a cumulative cutoff of December 4, 22:18. The date labels and cutoff are internally inconsistent. Kyiv Digital timestamps for the corresponding clock-time events place them on December 4. This needs the original tracker snapshot to settle; it is not safe to allocate these events by the prose date alone.

The raw table values are preserved in [the tracker audit-table snapshot](data/tracker-audit-table-snapshot-nov05-dec04.csv). Its naïve daily differences are deliberately labelled invalid. No 30-day total or event-count difference is inferred from that table.

## Known interval-level differences and duration practices

1. **Split versus continuous interval, December 11.** alerts.in.ua lists 01:50–02:17 and 02:19–02:23 as two alerts. Kyiv Digital and the independent Kyiv tracker list one continuous 01:50–02:23 interval. The ukraine@war working count deliberately follows Kyiv Digital for this event: one interval, 33 source-reported minutes.
2. **Start-time differences, December 2.** The Method page records alerts.in.ua at 09:00 and Kyiv Digital at 08:59 for the same event. The event is counted once, with the one-minute discrepancy retained.
3. **Other endpoint differences.** The Method page records several one-minute start/end differences and daily-duration differences of up to several minutes. Its working totals often use source-reported minutes or a daily aggregate rather than recalculating from displayed endpoints.
4. **Daily aggregates.** Some tracker snapshots provide a daily count and duration but not individual interval endpoints. Those aggregates can support a cumulative total but cannot support an interval-by-interval match.
5. **History refresh and cutoff differences.** The Method notes document occasions when the Kyiv Digital public history had not yet advanced to the latest tracker interval, and occasions when an independent tracker snapshot was older than the check time.
6. **Unresolved older intervals.** The Method says intervals with unresolved boundaries or uncertain duration are excluded rather than estimated.

These practices explain why durations can differ without implying a different number of events. They do not yet explain the aggregate 12:01:51 duration difference or allocate the seven-event count difference event by event.

## Current conclusion

- Kyiv Digital: **475 intervals**, **16d 1h 2m 44s**, October 1–December 12, 11:35:51.
- ukraine@war Method page: **468 intervals**, **15d 13h 0m 53s**, through December 12, 11:35.
- Aggregate arithmetic difference: **7 intervals**, **12h 1m 51s**.
- Start-date scope: the tracker working total is retrospective from October 1. The October 10 date is the dashboard's publication date. The live Method sentence and “since Oct. 10” dashboard label are inconsistent with the contemporaneous October 1–12 dashboard snapshots and the October 1–31 working baseline.
- October 1–9 interval-level reconstruction: incomplete. The published early aggregates and working baseline are preserved, but individual events cannot all be independently rebuilt from the surviving public notes.
- Live chronology dashboard: still displays 467 through December 11, 22:07; it has not yet incorporated the Method page's December 12 update.

Do not merge the records, alter the score marks, or claim that the two totals have been reconciled event by event. The score remains a visualization of the Kyiv Digital archive snapshot. The tracker remains a separate working record.

## Next audit work

- Recover archived Khanoff, alerts.in.ua or Kyiv Digital snapshots for October 1–9, especially the October 8–9 intervals.
- Recover the original alerts.in.ua interval snapshots used for the December 4–5 entries and the cumulative total of 468.
- Match tracker intervals to Kyiv Digital by start/end proximity, allowing documented splits and merges.
- Keep event-count differences separate from source-reported duration differences.
- Build an exception ledger with a reason and evidence reference for every unmatched, split, merged or date-shifted event.
