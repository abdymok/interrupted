#!/usr/bin/env python3
"""Validate the regenerated Kyiv, Interrupted interval score and daily roll-up."""
from __future__ import annotations
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_COUNT = 425
EXPECTED_SECONDS = 1_214_757
EXPECTED_CUTOFF = "2026-12-20T09:39:13"
EXPECTED_ADDITIONS = [
    ("2026-12-16 04:07:13", "2026-12-16 04:19:05"),
    ("2026-12-16 12:19:08", "2026-12-16 12:54:46"),
    ("2026-12-16 15:50:25", "2026-12-16 16:17:46"),
    ("2026-12-16 22:49:31", "2026-12-16 23:05:30"),
    ("2026-12-17 04:04:06", "2026-12-17 04:13:57"),
    ("2026-12-18 06:11:30", "2026-12-18 06:25:05"),
    ("2026-12-18 07:44:00", "2026-12-18 08:18:38"),
    ("2026-12-18 10:02:40", "2026-12-18 10:18:57"),
]

def fail(message: str) -> None:
    raise SystemExit("FAIL: " + message)

def main() -> int:
    data = json.loads((ROOT / "data/intervals.json").read_text(encoding="utf-8"))
    records = data.get("records", [])
    if len(records) != EXPECTED_COUNT:
        fail(f"expected {EXPECTED_COUNT} compact records, found {len(records)}")
    if data.get("cutoff_local") != EXPECTED_CUTOFF:
        fail("compact JSON cutoff is stale")
    total = sum(r[3] * 86400 + r[4] - r[2] for r in records)
    if total != EXPECTED_SECONDS:
        fail(f"endpoint duration expected {EXPECTED_SECONDS}s, found {total}s")

    with (ROOT / "data/intervals.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != EXPECTED_COUNT:
        fail(f"expected {EXPECTED_COUNT} CSV rows, found {len(rows)}")
    city_tail = rows[-17:-9]
    observed = [(r["start_local"], r["end_local"]) for r in city_tail]
    if observed != EXPECTED_ADDITIONS:
        fail("eight city-history rows do not match the documented additions")
    if any(r["source_class"] != "kyiv_city_history_json" for r in city_tail):
        fail("city-history rows do not retain their source class")
    new_city_tail = rows[-7:]
    observed_new = [(r["start_local"], r["end_local"]) for r in new_city_tail]
    expected_new = [
        ("2026-12-19 07:25:34", "2026-12-19 07:47:29"),
        ("2026-12-19 15:15:21", "2026-12-19 15:50:44"),
        ("2026-12-19 23:51:39", "2026-12-20 00:48:22"),
        ("2026-12-20 01:49:56", "2026-12-20 03:16:51"),
        ("2026-12-20 04:49:25", "2026-12-20 05:19:43"),
        ("2026-12-20 05:40:27", "2026-12-20 06:10:04"),
        ("2026-12-20 09:04:27", "2026-12-20 09:39:13"),
    ]
    if observed_new != expected_new:
        fail("seven Dec. 19–20 city-history rows do not match the latest public snapshot")
    if any(r["source_class"] != "kyiv_city_history_json" for r in new_city_tail):
        fail("new city-history rows do not retain their source class")
    latest = rows[-9:-7]
    if [(r["start_local"], r["end_local"]) for r in latest] != [("2026-12-18 15:24:00", "2026-12-18 15:38:00"), ("2026-12-18 23:03:00", "2026-12-18 23:48:00")]:
        fail("latest alerts.in.ua additions are stale")
    if any(r["source_class"] != "alerts_in_ua_history" for r in latest):
        fail("latest rows do not retain alerts.in.ua attribution")

    with (ROOT / "data/daily-score.csv").open(encoding="utf-8", newline="") as f:
        daily = list(csv.DictReader(f))
    if len(daily) != 72:
        fail(f"expected 72 daily score rows, found {len(daily)}")
    if sum(int(r["intervals_started"]) for r in daily) != EXPECTED_COUNT:
        fail("daily start counts do not sum to 416")
    if sum(int(r["endpoint_seconds_of_intervals_starting"]) for r in daily) != EXPECTED_SECONDS:
        fail("daily endpoint seconds do not sum to score duration")
    if int(daily[-1]["cumulative_intervals"]) != EXPECTED_COUNT:
        fail("daily cumulative interval count is stale")

    svg = (ROOT / "score.svg").read_text(encoding="utf-8")
    for needle in ("425", "14d 1h 25m 57s", "2026-12-18 23:03–23:48", "2026-12-20 09:04:27–09:39:13"):
        if needle not in svg:
            fail(f"score.svg missing {needle!r}")

    mobile_svg = (ROOT / "score-mobile.svg").read_text(encoding="utf-8")
    for needle in ("425", "14d 1h 25m", "UPDATED 21 DECEMBER 2026"):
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

    print("PASS: 425 intervals; 14d 1h 25m 57s; 15 city-history and two alerts.in.ua additions; daily score and Dec. 18 aggregate reconcile.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
