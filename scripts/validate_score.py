#!/usr/bin/env python3
"""Validate the regenerated Kyiv, Interrupted interval score and daily roll-up."""
from __future__ import annotations
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_COUNT = 487
EXPECTED_SECONDS = 1_391_632
EXPECTED_CUTOFF = "2026-12-30T16:09:00"
EXPECTED_NEW_CITY_HISTORY = [
    ("2026-12-23 13:20:54", "2026-12-23 14:45:35"),
    ("2026-12-23 16:04:00", "2026-12-23 17:49:00"),
    ("2026-12-26 00:03:43", "2026-12-26 00:55:55"),
    ("2026-12-26 02:10:41", "2026-12-26 02:50:02"),
    ("2026-12-26 08:55:05", "2026-12-26 09:12:27"),
    ("2026-12-26 10:24:21", "2026-12-26 10:33:31"),
    ("2026-12-26 11:56:42", "2026-12-26 12:12:32"),
    ("2026-12-26 12:49:50", "2026-12-26 16:21:40"),
    ("2026-12-26 16:59:58", "2026-12-26 17:29:13"),
    ("2026-12-26 19:18:05", "2026-12-26 19:38:17"),
    ("2026-12-26 22:48:06", "2026-12-26 23:28:13"),
    ("2026-12-27 08:02:07", "2026-12-27 09:25:24"),
    ("2026-12-27 10:54:49", "2026-12-27 11:14:54"),
    ("2026-12-27 12:04:51", "2026-12-27 12:25:36"),
    ("2026-12-27 15:07:42", "2026-12-27 15:27:48"),
    ("2026-12-27 15:48:25", "2026-12-27 16:33:43"),
    ("2026-12-27 18:00:09", "2026-12-27 18:37:16"),
    ("2026-12-27 19:55:39", "2026-12-27 21:34:21"),
    ("2026-12-28 02:03:35", "2026-12-28 02:28:25"),
    ("2026-12-28 02:44:58", "2026-12-28 03:00:14"),
    ("2026-12-28 03:52:36", "2026-12-28 05:14:28"),
    ("2026-12-28 05:33:09", "2026-12-28 05:57:25"),
    ("2026-12-28 07:32:12", "2026-12-28 07:56:08"),
    ("2026-12-28 12:40:57", "2026-12-28 14:04:58"),
    ("2026-12-28 16:59:12", "2026-12-28 17:40:35"),
    ("2026-12-28 19:40:35", "2026-12-28 20:05:16"),
    ("2026-12-28 21:23:47", "2026-12-28 22:02:03"),
    ("2026-12-28 23:55:13", "2026-12-29 00:19:17"),
    ("2026-12-29 00:50:29", "2026-12-29 01:12:49"),
    ("2026-12-29 02:33:56", "2026-12-29 03:24:13"),
    ("2026-12-29 05:45:21", "2026-12-29 06:41:08"),
    ("2026-12-29 10:53:21", "2026-12-29 11:22:51"),
    ("2026-12-29 12:25:40", "2026-12-29 13:17:21"),
    ("2026-12-29 15:21:03", "2026-12-29 15:42:01"),
    ("2026-12-29 15:53:48", "2026-12-29 18:11:30"),
    ("2026-12-29 21:45:52", "2026-12-29 22:03:28"),
    ("2026-12-29 23:15:02", "2026-12-29 23:33:53"),
    ("2026-12-30 00:09:46", "2026-12-30 00:58:30"),
    ("2026-12-30 01:21:38", "2026-12-30 01:32:29"),
    ("2026-12-30 02:01:50", "2026-12-30 03:07:31"),
    ("2026-12-30 03:25:00", "2026-12-30 03:33:26"),
    ("2026-12-30 04:42:59", "2026-12-30 05:29:47"),
    ("2026-12-30 06:21:42", "2026-12-30 10:26:37"),
    ("2026-12-30 10:29:44", "2026-12-30 10:56:06"),
    ("2026-12-30 11:18:46", "2026-12-30 11:27:11"),
]
EXPECTED_TRACKER_TAIL = [
    ("2026-12-30 14:27:00", "2026-12-30 14:52:00"),
    ("2026-12-30 15:48:00", "2026-12-30 16:09:00"),
]

def fail(message: str) -> None:
    raise SystemExit("FAIL: " + message)

def endpoints(rows):
    return [(r["start_local"], r["end_local"]) for r in rows]

def main() -> int:
    data = json.loads((ROOT / "data/intervals.json").read_text(encoding="utf-8"))
    records = data.get("records", [])
    if len(records) != EXPECTED_COUNT:
        fail(f"expected {EXPECTED_COUNT} compact records, found {len(records)}")
    if data.get("days") != 82:
        fail("compact JSON day span is not 82 days")
    if data.get("cutoff_local") != EXPECTED_CUTOFF:
        fail("compact JSON cutoff is stale")
    if "20261230T115141Z" not in data.get("source_snapshot", ""):
        fail("compact JSON does not identify the Dec. 30 city snapshot")
    if "14:27" not in data.get("source_snapshot", "") or "16:09" not in data.get("source_snapshot", ""):
        fail("later tracker-only tail is not documented")
    total = sum(r[3] * 86400 + r[4] - r[2] for r in records)
    if total != EXPECTED_SECONDS:
        fail(f"endpoint duration expected {EXPECTED_SECONDS}s, found {total}s")
    if sum(1 for r in records if r[3] > 0) != 14:
        fail("expected 14 intervals crossing midnight")
    with (ROOT / "data/intervals.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != EXPECTED_COUNT:
        fail(f"expected {EXPECTED_COUNT} CSV rows, found {len(rows)}")
    classes = {}
    for row in rows:
        classes[row["source_class"]] = classes.get(row["source_class"], 0) + 1
    if classes.get("kyiv_digital_uid") != 379 or classes.get("kyiv_digital_history_without_uid") != 25:
        fail("original 404 Kyiv Digital interval attribution changed")
    if classes.get("alerts_in_ua_history") != 8:
        fail("eight alerts.in.ua-attributed rows are not preserved")
    city_rows = [r for r in rows if r["source_class"] == "kyiv_city_history_json"]
    if len(city_rows) != 75:
        fail(f"expected 75 city-history reconstructions, found {len(city_rows)}")
    if endpoints(city_rows[-45:]) != EXPECTED_NEW_CITY_HISTORY:
        fail("45 Dec. 23–30 city-history additions do not match the preserved snapshot")
    tracker_rows = [r for r in rows if r["source_class"] == "alerts_in_ua_history"]
    if endpoints(tracker_rows[-2:]) != EXPECTED_TRACKER_TAIL:
        fail("two Dec. 30 tracker-attributed additions are stale")
    if tracker_rows[-2]["source_reported_duration_seconds"] != "1440" or tracker_rows[-2]["endpoint_span_seconds"] != "1500":
        fail("14:27 source-duration discrepancy is not retained")
    if "Provisional" not in tracker_rows[-2]["notes"]:
        fail("14:27 tracker interval is not marked provisional")
    additions = data.get("city_history_additions", [])
    if len(additions) != 75 or [x["interval_no"] for x in additions[-45:]] != list(range(441, 486)):
        fail("city-history metadata does not cover intervals 409–485")
    if any(x.get("snapshot_id") != "20261230T115141Z" for x in additions[-45:]):
        fail("new city-history additions do not carry the Dec. 30 snapshot ID")
    with (ROOT / "data/daily-score.csv").open(encoding="utf-8", newline="") as f:
        daily = list(csv.DictReader(f))
    if len(daily) != 82:
        fail(f"expected 82 daily score rows, found {len(daily)}")
    if sum(int(r["intervals_started"]) for r in daily) != EXPECTED_COUNT:
        fail("daily start counts do not sum to 487")
    if sum(int(r["endpoint_seconds_of_intervals_starting"]) for r in daily) != EXPECTED_SECONDS:
        fail("daily endpoint seconds do not sum to score duration")
    if int(daily[-1]["cumulative_intervals"]) != EXPECTED_COUNT or int(daily[-1]["cumulative_endpoint_seconds"]) != EXPECTED_SECONDS:
        fail("daily cumulative totals are stale")
    by_date = {r["date"]: r for r in daily}
    for date, count in {"2026-12-23":8,"2026-12-24":0,"2026-12-25":0,"2026-12-26":9,"2026-12-27":7,"2026-12-28":10,"2026-12-29":9,"2026-12-30":10}.items():
        if int(by_date[date]["intervals_started"]) != count:
            fail(f"{date} daily start count is not {count}")
    with (ROOT / "data/city-history-reconciliation-2026-12-30.csv").open(encoding="utf-8", newline="") as f:
        reconciliation = list(csv.DictReader(f))
    if len(reconciliation) != 45 or reconciliation[0]["interval_no"] != "441" or reconciliation[-1]["interval_no"] != "485":
        fail("Dec. 30 city-history reconciliation addendum is incomplete")
    svg = (ROOT / "score.svg").read_text(encoding="utf-8")
    for needle in ("487", "16d 2h 33m 52s", "19.72%", "2026-12-30 15:48–16:09", "UPDATED DECEMBER 31"):
        if needle not in svg:
            fail(f"score.svg missing {needle!r}")
    mobile = (ROOT / "score-mobile.svg").read_text(encoding="utf-8")
    for needle in ("487", "16d 2h 33m", "19.72%", "UPDATED 31 DECEMBER 2026"):
        if needle not in mobile:
            fail(f"score-mobile.svg missing {needle!r}")
    print("PASS: 487 intervals; 16d 2h 33m 52s; 75 city-history and eight alerts.in.ua-attributed intervals; 82 daily rows; Dec. 30 through 16:09.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
