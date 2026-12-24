#!/usr/bin/env python3
"""Validate the regenerated Kyiv, Interrupted interval score and daily roll-up."""
from __future__ import annotations
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_COUNT = 440
EXPECTED_SECONDS = 1_257_003
EXPECTED_CUTOFF = "2026-12-23T12:53:14"
EXPECTED_NEW_CITY_HISTORY = [
    ("2026-12-20 12:34:16", "2026-12-20 12:42:08"),
    ("2026-12-22 10:29:45", "2026-12-22 10:47:35"),
    ("2026-12-22 14:45:28", "2026-12-22 14:51:50"),
    ("2026-12-22 15:16:04", "2026-12-22 15:34:13"),
    ("2026-12-22 18:00:11", "2026-12-22 18:53:35"),
    ("2026-12-22 19:50:29", "2026-12-22 20:06:30"),
    ("2026-12-22 20:31:44", "2026-12-22 20:51:57"),
    ("2026-12-22 21:09:27", "2026-12-22 21:41:31"),
    ("2026-12-22 22:35:51", "2026-12-23 00:57:05"),
    ("2026-12-23 01:25:26", "2026-12-23 01:45:32"),
    ("2026-12-23 02:05:11", "2026-12-23 02:29:54"),
    ("2026-12-23 02:59:36", "2026-12-23 03:23:27"),
    ("2026-12-23 06:43:07", "2026-12-23 06:58:27"),
    ("2026-12-23 07:14:39", "2026-12-23 12:08:28"),
    ("2026-12-23 12:40:06", "2026-12-23 12:53:14"),
]
EXPECTED_PREVIOUS_CITY_HISTORY = [
    ("2026-12-16 04:07:13", "2026-12-16 04:19:05"),
    ("2026-12-16 12:19:08", "2026-12-16 12:54:46"),
    ("2026-12-16 15:50:25", "2026-12-16 16:17:46"),
    ("2026-12-16 22:49:31", "2026-12-16 23:05:30"),
    ("2026-12-17 04:04:06", "2026-12-17 04:13:57"),
    ("2026-12-18 06:11:30", "2026-12-18 06:25:05"),
    ("2026-12-18 07:44:00", "2026-12-18 08:18:38"),
    ("2026-12-18 10:02:40", "2026-12-18 10:18:57"),
    ("2026-12-19 07:25:34", "2026-12-19 07:47:29"),
    ("2026-12-19 15:15:21", "2026-12-19 15:50:44"),
    ("2026-12-19 23:51:39", "2026-12-20 00:48:22"),
    ("2026-12-20 01:49:56", "2026-12-20 03:16:51"),
    ("2026-12-20 04:49:25", "2026-12-20 05:19:43"),
    ("2026-12-20 05:40:27", "2026-12-20 06:10:04"),
    ("2026-12-20 09:04:27", "2026-12-20 09:39:13"),
]
EXPECTED_TRACKER_TAIL = [
    ("2026-12-18 15:24:00", "2026-12-18 15:38:00"),
    ("2026-12-18 23:03:00", "2026-12-18 23:48:00"),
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
    if data.get("days") != 75:
        fail("compact JSON day span is not 75 days")
    if data.get("cutoff_local") != EXPECTED_CUTOFF:
        fail("compact JSON cutoff is stale")
    if "20261223T112729Z" not in data.get("source_snapshot", ""):
        fail("compact JSON does not identify the Dec. 23 city snapshot")
    if "active" not in data.get("source_snapshot", "").lower() or "13:20:54" not in data.get("source_snapshot", ""):
        fail("open alert at the snapshot cutoff is not documented as excluded")
    total = sum(r[3] * 86400 + r[4] - r[2] for r in records)
    if total != EXPECTED_SECONDS:
        fail(f"endpoint duration expected {EXPECTED_SECONDS}s, found {total}s")
    if sum(1 for r in records if r[3] > 0) != 13:
        fail("expected 13 intervals crossing midnight")

    with (ROOT / "data/intervals.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != EXPECTED_COUNT:
        fail(f"expected {EXPECTED_COUNT} CSV rows, found {len(rows)}")
    classes = {}
    for row in rows:
        classes[row["source_class"]] = classes.get(row["source_class"], 0) + 1
    if classes.get("kyiv_digital_uid") != 379 or classes.get("kyiv_digital_history_without_uid") != 25:
        fail("original 404 Kyiv Digital interval attribution changed")
    if classes.get("alerts_in_ua_history") != 6:
        fail("six historically alerts.in.ua-attributed rows are not preserved")
    city_rows = [r for r in rows if r["source_class"] == "kyiv_city_history_json"]
    if len(city_rows) != 30:
        fail(f"expected 30 city-history reconstructions, found {len(city_rows)}")
    if endpoints(city_rows[:15]) != EXPECTED_PREVIOUS_CITY_HISTORY:
        fail("the original 15 city-history additions changed")
    if endpoints(city_rows[-15:]) != EXPECTED_NEW_CITY_HISTORY:
        fail("the 15 Dec. 20–23 city-history additions do not match the preserved snapshot")
    tracker_rows = [r for r in rows if r["source_class"] == "alerts_in_ua_history"]
    if endpoints(tracker_rows[-2:]) != EXPECTED_TRACKER_TAIL:
        fail("the two Dec. 18 alerts.in.ua-attributed additions are stale")

    additions = data.get("city_history_additions", [])
    if len(additions) != 30 or [x["interval_no"] for x in additions[-15:]] != list(range(426, 441)):
        fail("city_history_additions metadata does not cover intervals 409–440")
    if any(x.get("snapshot_id") != "20261223T112729Z" for x in additions[-15:]):
        fail("new city-history additions do not carry the Dec. 23 snapshot ID")

    with (ROOT / "data/daily-score.csv").open(encoding="utf-8", newline="") as f:
        daily = list(csv.DictReader(f))
    if len(daily) != 75:
        fail(f"expected 75 daily score rows, found {len(daily)}")
    if sum(int(r["intervals_started"]) for r in daily) != EXPECTED_COUNT:
        fail("daily start counts do not sum to 440")
    if sum(int(r["endpoint_seconds_of_intervals_starting"]) for r in daily) != EXPECTED_SECONDS:
        fail("daily endpoint seconds do not sum to score duration")
    if int(daily[-1]["cumulative_intervals"]) != EXPECTED_COUNT:
        fail("daily cumulative interval count is stale")
    daily_by_date = {r["date"]: r for r in daily}
    if daily_by_date["2026-12-21"]["intervals_started"] != "0":
        fail("Dec. 21 zero-start day is missing")
    if daily_by_date["2026-12-22"]["intervals_started"] != "8":
        fail("Dec. 22 daily start count is not eight")
    if daily_by_date["2026-12-23"]["intervals_started"] != "6":
        fail("Dec. 23 daily start count is not six")
    if daily_by_date["2026-12-20"]["intervals_started"] != "5":
        fail("Dec. 20 daily start count does not include the 12:34 interval")

    svg = (ROOT / "score.svg").read_text(encoding="utf-8")
    for needle in ("440", "14d 13h 10m 03s", "19.52%", "2026-12-23 12:40:06–12:53:14", "UPDATED DECEMBER 24"):
        if needle not in svg:
            fail(f"score.svg missing {needle!r}")

    mobile_svg = (ROOT / "score-mobile.svg").read_text(encoding="utf-8")
    for needle in ("440", "14d 13h 10m", "19.52%", "UPDATED 24 DECEMBER 2026"):
        if needle not in mobile_svg:
            fail(f"score-mobile.svg missing {needle!r}")

    with (ROOT / "herewego.csv").open(encoding="utf-8", newline="") as f:
        aggregate = {r["date"]: r for r in csv.DictReader(f)}
    row = aggregate.get("2026-12-18")
    if not row or row["alerts_started"] != "5" or row["alert_duration_hours_union"] != "2.0583":
        fail("daily aggregate Dec. 18 row is stale")

    with (ROOT / "alert-graph/kyiv_alerts_oct1-dec16_2026.csv").open(encoding="utf-8", newline="") as f:
        graph = {r["date"]: r for r in csv.DictReader(f)}
    row = graph.get("2026-12-18")
    if not row or row["alerts_started"] != "5" or row["alert_hours"] != "2.0583" or row["status"] != "partial":
        fail("daily graph Dec. 18 partial-day row is stale")

    print("PASS: 440 intervals; 14d 13h 10m 03s; 30 city-history and six alerts.in.ua-attributed intervals; 75 daily rows; Dec. 23 open alert excluded.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
