#!/usr/bin/env python3
"""Export the compact Kyiv interval records to a reviewable CSV.

Run: python scripts/export_intervals_csv.py
Check: python scripts/export_intervals_csv.py --check
All timestamps remain Europe/Kyiv local wall-clock values without invented UTC offsets.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "intervals.json"
OUTPUT = ROOT / "data" / "intervals.csv"

# Source-reported durations explicitly documented for the four post-Dec. 12
# alerts.in.ua additions. These are not substituted for endpoint spans.
REPORTED_SECONDS = {
    ("2026-12-14", "11:55:00", "2026-12-14", "12:25:00"): 30 * 60,
    ("2026-12-15", "10:52:00", "2026-12-15", "11:02:00"): 9 * 60,
    ("2026-12-15", "21:19:00", "2026-12-15", "22:11:00"): 52 * 60,
    ("2026-12-16", "00:11:00", "2026-12-16", "00:50:00"): 38 * 60,
    ("2026-12-18", "15:24:00", "2026-12-18", "15:38:00"): 14 * 60,
    ("2026-12-18", "23:03:00", "2026-12-18", "23:48:00"): 45 * 60,
}
KYIV_DIGITAL_PAGE = "https://kyiv.digital/storage/air-alert/stats.html?en=true"
KYIV_DATASET = "https://data.kyivcity.gov.ua/dataset/statystyka-povitrianykh-tryvoh-u-misti-kyievi/resource/5e4fb8a8-f0c8-4a12-885f-192d1f0dba75"
CITY_HISTORY_INTERVALS = {
    ("2026-12-16", "04:07:13", "2026-12-16", "04:19:05"),
    ("2026-12-16", "12:19:08", "2026-12-16", "12:54:46"),
    ("2026-12-16", "15:50:25", "2026-12-16", "16:17:46"),
    ("2026-12-16", "22:49:31", "2026-12-16", "23:05:30"),
    ("2026-12-17", "04:04:06", "2026-12-17", "04:13:57"),
    ("2026-12-18", "06:11:30", "2026-12-18", "06:25:05"),
    ("2026-12-18", "07:44:00", "2026-12-18", "08:18:38"),
    ("2026-12-18", "10:02:40", "2026-12-18", "10:18:57"),
    ("2026-12-19", "07:25:34", "2026-12-19", "07:47:29"),
    ("2026-12-19", "15:15:21", "2026-12-19", "15:50:44"),
    ("2026-12-19", "23:51:39", "2026-12-20", "00:48:22"),
    ("2026-12-20", "01:49:56", "2026-12-20", "03:16:51"),
    ("2026-12-20", "04:49:25", "2026-12-20", "05:19:43"),
    ("2026-12-20", "05:40:27", "2026-12-20", "06:10:04"),
    ("2026-12-20", "09:04:27", "2026-12-20", "09:39:13"),
    ("2026-12-20", "12:34:16", "2026-12-20", "12:42:08"),
    ("2026-12-22", "10:29:45", "2026-12-22", "10:47:35"),
    ("2026-12-22", "14:45:28", "2026-12-22", "14:51:50"),
    ("2026-12-22", "15:16:04", "2026-12-22", "15:34:13"),
    ("2026-12-22", "18:00:11", "2026-12-22", "18:53:35"),
    ("2026-12-22", "19:50:29", "2026-12-22", "20:06:30"),
    ("2026-12-22", "20:31:44", "2026-12-22", "20:51:57"),
    ("2026-12-22", "21:09:27", "2026-12-22", "21:41:31"),
    ("2026-12-22", "22:35:51", "2026-12-23", "00:57:05"),
    ("2026-12-23", "01:25:26", "2026-12-23", "01:45:32"),
    ("2026-12-23", "02:05:11", "2026-12-23", "02:29:54"),
    ("2026-12-23", "02:59:36", "2026-12-23", "03:23:27"),
    ("2026-12-23", "06:43:07", "2026-12-23", "06:58:27"),
    ("2026-12-23", "07:14:39", "2026-12-23", "12:08:28"),
    ("2026-12-23", "12:40:06", "2026-12-23", "12:53:14"),
}
CITY_HISTORY_REFERENCE = "https://data.kyivcity.gov.ua/dataset/statystyka-povitrianykh-tryvoh-u-misti-kyievi/resource/cbf3758e-031c-42b0-a477-e731cd79b261/data/download"
ALERTS_IN_UA = "https://alerts.in.ua/llm"
FIELDS = [
    "interval_no", "source_record_uid", "source_file", "source_class",
    "start_date_local", "start_time_local", "end_date_local", "end_time_local",
    "start_local", "end_local", "endpoint_span_seconds", "endpoint_span_hms",
    "source_reported_duration_seconds", "source_reported_duration_hms",
    "reported_minus_endpoint_seconds", "duration_basis", "source_reference", "notes",
]


def hms(seconds: int) -> str:
    hours, remainder = divmod(seconds, 3600)
    minutes, secs = divmod(remainder, 60)
    return f"{hours:02d}:{minutes:02d}:{secs:02d}"


def build_csv(data: dict) -> str:
    base = date.fromisoformat(data["base_date"])
    output = io.StringIO(newline="")
    writer = csv.DictWriter(output, fieldnames=FIELDS, lineterminator="\n", quoting=csv.QUOTE_ALL)
    writer.writeheader()
    for number, record in enumerate(data["records"], 1):
        uid_offset, start_day, start_seconds, end_day_offset, end_seconds = record
        start_date = base + timedelta(days=start_day)
        end_date = base + timedelta(days=start_day + end_day_offset)
        start_time, end_time = hms(start_seconds), hms(end_seconds)
        key = (start_date.isoformat(), start_time, end_date.isoformat(), end_time)
        endpoint_span = end_day_offset * 86400 + end_seconds - start_seconds
        reported = REPORTED_SECONDS.get(key)
        notes = ""
        if uid_offset >= 0:
            uid = data["uid_base"] + uid_offset
            source_file, source_class, source_reference = "airAlert.json", "kyiv_digital_uid", KYIV_DIGITAL_PAGE
        elif key in CITY_HISTORY_INTERVALS:
            uid = ""
            source_file, source_class, source_reference = (
                "airAlertHistory (public JSON resource)",
                "kyiv_city_history_json",
                CITY_HISTORY_REFERENCE,
            )
            notes = "Reconstructed from ordered city history state=1 alert-on and next state=0 alert-off events; source timestamps retained to the second."
        elif reported is not None:
            uid = ""
            source_file, source_class, source_reference = "alerts.in.ua Kyiv history", "alerts_in_ua_history", ALERTS_IN_UA
            if start_date.isoformat() == "2026-12-18" and start_time == "15:24:00":
                notes = "Independent Kyiv tracker reports all-clear at 15:39; alerts.in.ua endpoint retained."
            elif start_date.isoformat() == "2026-12-18" and start_time == "23:03:00":
                notes = "Cross-checked against independent Kyiv alert trackers."
            if reported != endpoint_span:
                notes = f"Source reports {reported // 60} minutes; displayed endpoints span {endpoint_span // 60} minutes."
        else:
            uid = ""
            source_file, source_class, source_reference = "airAlertHistory.json (XML payload)", "kyiv_digital_history_without_uid", KYIV_DATASET
        if start_date.isoformat() == "2026-10-25" and start_time.startswith(("03:", "04:")):
            notes = (notes + " " if notes else "") + "Repeated-hour ambiguity on the 2026-10-25 clock change; source event order is preserved."
        writer.writerow({
            "interval_no": number, "source_record_uid": uid, "source_file": source_file,
            "source_class": source_class, "start_date_local": start_date.isoformat(),
            "start_time_local": start_time, "end_date_local": end_date.isoformat(),
            "end_time_local": end_time, "start_local": f"{start_date.isoformat()} {start_time}",
            "end_local": f"{end_date.isoformat()} {end_time}", "endpoint_span_seconds": endpoint_span,
            "endpoint_span_hms": hms(endpoint_span),
            "source_reported_duration_seconds": "" if reported is None else reported,
            "source_reported_duration_hms": "" if reported is None else hms(reported),
            "reported_minus_endpoint_seconds": "" if reported is None else reported - endpoint_span,
            "duration_basis": "local displayed endpoint difference",
            "source_reference": source_reference, "notes": notes,
        })
    return output.getvalue()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="fail if the committed CSV differs")
    args = parser.parse_args()
    data = json.loads(SOURCE.read_text(encoding="utf-8"))
    generated = build_csv(data)
    if args.check:
        existing = OUTPUT.read_text(encoding="utf-8") if OUTPUT.exists() else ""
        if existing != generated:
            print("FAIL: data/intervals.csv is stale; run python scripts/export_intervals_csv.py")
            return 1
        print(f"PASS: {len(data['records'])} intervals; CSV matches data/intervals.json")
        return 0
    OUTPUT.write_text(generated, encoding="utf-8", newline="")
    print(f"Wrote {len(data['records'])} intervals to data/intervals.csv")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
