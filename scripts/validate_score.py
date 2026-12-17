#!/usr/bin/env python3
"""Validate the regenerated Kyiv, Interrupted interval score and daily roll-up."""
from __future__ import annotations
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_COUNT = 413
EXPECTED_SECONDS = 1_189_610
EXPECTED_CUTOFF = "2026-12-17T04:13:57"
EXPECTED_ADDITIONS = [
    ("2026-12-16 04:07:13", "2026-12-16 04:19:05"),
    ("2026-12-16 12:19:08", "2026-12-16 12:54:46"),
    ("2026-12-16 15:50:25", "2026-12-16 16:17:46"),
    ("2026-12-16 22:49:31", "2026-12-16 23:05:30"),
    ("2026-12-17 04:04:06", "2026-12-17 04:13:57"),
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
    tail = rows[-5:]
    observed = [(r["start_local"], r["end_local"]) for r in tail]
    if observed != EXPECTED_ADDITIONS:
        fail("final five CSV rows do not match the city-history additions")
    if any(r["source_class"] != "kyiv_city_history_json" for r in tail):
        fail("new rows do not retain the city-history source class")

    with (ROOT / "data/daily-score.csv").open(encoding="utf-8", newline="") as f:
        daily = list(csv.DictReader(f))
    if len(daily) != 69:
        fail(f"expected 69 daily score rows, found {len(daily)}")
    if sum(int(r["intervals_started"]) for r in daily) != EXPECTED_COUNT:
        fail("daily start counts do not sum to 413")
    if sum(int(r["endpoint_seconds_of_intervals_starting"]) for r in daily) != EXPECTED_SECONDS:
        fail("daily endpoint seconds do not sum to score duration")
    if int(daily[-1]["cumulative_intervals"]) != EXPECTED_COUNT:
        fail("daily cumulative interval count is stale")

    svg = (ROOT / "score.svg").read_text(encoding="utf-8")
    for needle in ("413", "13d 18h 26m 50s", "2026-12-17 04:04:06–04:13:57"):
        if needle not in svg:
            fail(f"score.svg missing {needle!r}")

    with (ROOT / "herewego.csv").open(encoding="utf-8", newline="") as f:
        aggregate = {r["date"]: r for r in csv.DictReader(f)}
    row = aggregate.get("2026-12-16")
    if not row or row["alerts_started"] != "5" or row["alert_duration_hours_union"] != "2.1472":
        fail("daily aggregate Dec. 16 row is stale")

    with (ROOT / "alert-graph/kyiv_alerts_oct1-dec16_2026.csv").open(encoding="utf-8", newline="") as f:
        graph = {r["date"]: r for r in csv.DictReader(f)}
    row = graph.get("2026-12-16")
    if not row or row["alerts_started"] != "5" or row["alert_hours"] != "2.1472":
        fail("daily graph Dec. 16 row is stale")

    print("PASS: 413 intervals; 13d 18h 26m 50s; five city-history additions; daily score and Dec. 16 aggregate reconcile.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
