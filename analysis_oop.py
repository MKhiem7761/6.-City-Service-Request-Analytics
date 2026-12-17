import argparse
from collections import Counter
import csv
from datetime import datetime
import os
import numpy as np


class ServiceRequest:
    """Class representing a single NYC 311 service request record."""

    DATE_FORMATS = (
        "%m/%d/%Y %I:%M:%S %p",
        "%Y-%m-%d %H:%M:%S",
        "%m/%d/%Y %H:%M:%S",
    )

    def __init__(self, row: dict):
        self.unique_key = (
            row.get("Unique Key") or row.get("Request ID") or ""
        ).strip()
        self.created_date_str = (row.get("Created Date") or "").strip()
        self.closed_date_str = (row.get("Closed Date") or "").strip()
        self.agency = (row.get("Agency") or "Unknown").strip()
        raw_complaint = (
            row.get("Problem (formerly Complaint Type)")
            or row.get("Complaint Type")
            or "Unknown"
        )
        self.complaint_type = raw_complaint.strip() or "Unknown"
        self.status = (row.get("Status") or "").strip()
        self.borough = (row.get("Borough") or "Unspecified").strip()

        self.created_date = self._parse_date(self.created_date_str)
        self.closed_date = self._parse_date(self.closed_date_str)

    def _parse_date(self, date_str: str):
        if not date_str:
            return None
        for fmt in self.DATE_FORMATS:
            try:
                return datetime.strptime(date_str, fmt)
            except ValueError:
                continue
        return "MALFORMED"

    @property
    def is_valid_created(self) -> bool:
        return isinstance(self.created_date, datetime)

    @property
    def is_valid_closed(self) -> bool:
        return isinstance(self.closed_date, datetime)

    @property
    def closure_hours(self):
        if self.is_valid_created and self.is_valid_closed:
            return (self.closed_date - self.created_date).total_seconds() / 3600.0
        return None


class ServiceReportManager:
    """Class managing loading, filtering, validation, analytics, and exports."""

    def __init__(self, csv_filepath: str):
        self.csv_filepath = csv_filepath
        self.records: list[ServiceRequest] = []
        self.duplicate_ids: list[tuple[int, str]] = []
        self.malformed_timestamps: list[tuple[int, str, str, str]] = []
        self.negative_closures: list[tuple[int, str, float]] = []
        self.status_counts = Counter()
        self.complaint_counts = Counter()
        self.agency_counts = Counter()
        self.borough_counts = Counter()
        self.valid_closure_hours: list[float] = []

    def load_data(
        self, limit=None, complaint_filter: str = "", agency_filter: str = ""
    ):
        if not os.path.exists(self.csv_filepath):
            raise FileNotFoundError(f"File not found: {self.csv_filepath}")

        self.records.clear()
        self.duplicate_ids.clear()
        self.malformed_timestamps.clear()
        self.negative_closures.clear()
        self.status_counts.clear()
        self.complaint_counts.clear()
        self.agency_counts.clear()
        self.borough_counts.clear()
        self.valid_closure_hours.clear()

        seen_keys = set()
        c_filter = complaint_filter.strip().lower()
        a_filter = agency_filter.strip().lower()

        with open(self.csv_filepath, mode="r", encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            for idx, row in enumerate(reader, start=2):
                if limit is not None and len(self.records) >= limit:
                    break

                req = ServiceRequest(row)
                if c_filter and c_filter not in req.complaint_type.lower():
                    continue
                if a_filter and a_filter not in req.agency.lower():
                    continue

                self.records.append(req)
                self.complaint_counts[req.complaint_type] += 1
                self.agency_counts[req.agency] += 1
                self.borough_counts[req.borough] += 1

                # Status classification
                st_lower = req.status.lower()
                if not req.status:
                    self.status_counts["Missing"] += 1
                elif "closed" in st_lower:
                    self.status_counts["Closed"] += 1
                elif "open" in st_lower:
                    self.status_counts["Open"] += 1
                else:
                    self.status_counts[f"Other ({req.status})"] += 1

                # Duplicate ID check
                if req.unique_key:
                    if req.unique_key in seen_keys:
                        self.duplicate_ids.append((idx, req.unique_key))
                    else:
                        seen_keys.add(req.unique_key)

                # Malformed timestamps check
                if req.created_date == "MALFORMED":
                    self.malformed_timestamps.append(
                        (idx, req.unique_key, "Created Date", req.created_date_str)
                    )
                if req.closed_date == "MALFORMED":
                    self.malformed_timestamps.append(
                        (idx, req.unique_key, "Closed Date", req.closed_date_str)
                    )

                # Closure hours only when both timestamps are valid
                hours = req.closure_hours
                if hours is not None:
                    if hours >= 0:
                        self.valid_closure_hours.append(hours)
                    else:
                        self.negative_closures.append((idx, req.unique_key, hours))

        print(f"Successfully loaded {len(self.records)} records for analysis.")

    def generate_quality_report(self):
        total = len(self.records)
        print("\n=== DATA QUALITY REPORT ===")
        print(f"- Total records read: {total}")
        print(f"- Number of duplicate Unique IDs: {len(self.duplicate_ids)}")
        print(f"- Number of malformed timestamps: {len(self.malformed_timestamps)}")
        print(f"- Negative closure durations: {len(self.negative_closures)}")
        print("\n- Request status breakdown:")
        for status, count in self.status_counts.items():
            print(f"  + {status}: {count}")
        print(
            f"- Cross-check (status sum == total): {sum(self.status_counts.values())} == {total}"
        )

    def generate_analytics_summary(self):
        print("\n=== TOP 5 COMPLAINT TYPES ===")
        for k, v in self.complaint_counts.most_common(5):
            print(f"  - {k}: {v}")

        print("\n=== TOP 5 RESPONDING AGENCIES ===")
        for k, v in self.agency_counts.most_common(5):
            print(f"  - {k}: {v}")

        print("\n=== BOROUGH COMPARISON ===")
        total = len(self.records)
        for k, v in self.borough_counts.most_common():
            pct = (v / total * 100) if total else 0.0
            print(f"  - {k}: {v} ({pct:.1f}%)")

        if self.valid_closure_hours:
            arr = np.array(self.valid_closure_hours, dtype=float)
            print("\n=== CLOSURE TIME STATISTICS (HOURS) ===")
            print(f"  - Valid pairs: {len(arr)}")
            print(f"  - Mean: {np.mean(arr):.2f} | Median: {np.median(arr):.2f}")
            print(
                f"  - P90: {np.percentile(arr, 90):.2f} | Min: {np.min(arr):.2f} | Max: {np.max(arr):.2f}"
            )

    def export_csvs(self, output_dir: str):
        summary_path = os.path.join(output_dir, "summary_metrics.csv")
        with open(summary_path, mode="w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["category", "name", "count"])
            for k, v in self.complaint_counts.most_common():
                writer.writerow(["complaint_type", k, v])
            for k, v in self.agency_counts.most_common():
                writer.writerow(["agency", k, v])
            for k, v in self.borough_counts.most_common():
                writer.writerow(["borough", k, v])
            for k, v in self.status_counts.items():
                writer.writerow(["status", k, v])

        quality_path = os.path.join(output_dir, "data_quality_issues.csv")
        with open(quality_path, mode="w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["issue_type", "row_number", "record_id", "detail"])
            for row_num, req_id in self.duplicate_ids:
                writer.writerow(["duplicate_id", row_num, req_id, "Duplicate ID"])
            for row_num, req_id, col_name, raw_val in self.malformed_timestamps:
                writer.writerow(
                    ["malformed_timestamp", row_num, req_id, f"{col_name}: {raw_val}"]
                )
            for row_num, req_id, diff_h in self.negative_closures:
                writer.writerow(
                    ["negative_closure_hours", row_num, req_id, f"{diff_h:.2f} hours"]
                )

        print(f"\nExported CSVs to: {summary_path} and {quality_path}")


def parse_cli_args():
    parser = argparse.ArgumentParser(description="NYC 311 OOP Analytics CLI")
    parser.add_argument(
        "--limit", type=int, default=None, help="Optional row limit for testing"
    )
    parser.add_argument(
        "--complaint-type",
        default="",
        help="Filter by complaint type substring",
    )
    parser.add_argument(
        "--agency", default="", help="Filter by agency substring"
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_cli_args()
    script_dir = os.path.dirname(os.path.abspath(__file__))
    csv_file = os.path.join(script_dir, "nyc_311.csv")

    manager = ServiceReportManager(csv_file)
    manager.load_data(
        limit=args.limit,
        complaint_filter=args.complaint_type,
        agency_filter=args.agency,
    )
    manager.generate_quality_report()
    manager.generate_analytics_summary()
    manager.export_csvs(script_dir)
