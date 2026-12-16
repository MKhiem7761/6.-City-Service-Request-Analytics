import csv
from datetime import datetime
import os


class ServiceRequest:
    """Class representing a single service request record (Request Record) using OOP."""

    def __init__(self, row):
        self.unique_key = row.get("Unique Key", "").strip()
        self.created_date_str = row.get("Created Date", "").strip()
        self.closed_date_str = row.get("Closed Date", "").strip()
        self.agency = row.get("Agency", "").strip()
        self.complaint_type = (
            row.get("Problem (formerly Complaint Type)", "")
            or row.get("Complaint Type", "").strip()
        )
        self.status = row.get("Status", "").strip()
        self.borough = row.get("Borough", "").strip()

        # Parse dates and check for malformed timestamps
        self.created_date = self._parse_date(self.created_date_str)
        self.closed_date = self._parse_date(self.closed_date_str)

    def _parse_date(self, date_str):
        if not date_str:
            return None
        # Common date format in NYC 311: '10/31/2026 11:44:55 PM'
        for fmt in (
            "%m/%d/%Y %I:%M:%S %p",
            "%Y-%m-%d %H:%M:%S",
            "%m/%d/%Y %H:%M:%S",
        ):
            try:
                return datetime.strptime(date_str, fmt)
            except ValueError:
                continue
        return "MALFORMED"  # Mark invalid date/time format

    @property
    def is_valid_created(self):
        return self.created_date is not None and self.created_date != "MALFORMED"

    @property
    def is_valid_closed(self):
        return self.closed_date is not None and self.closed_date != "MALFORMED"


class ServiceReportManager:
    """Class managing data reports and analytics (Reports)."""

    def __init__(self, csv_filepath):
        self.csv_filepath = csv_filepath
        self.records = []
        self.duplicate_ids = set()
        self.malformed_count = 0
        self.status_counts = {"Closed": 0, "Open": 0, "Missing": 0}

    def load_data(self, limit=10000):
        """Read the CSV file and instantiate ServiceRequest objects (with a row limit for quick testing)."""
        if not os.path.exists(self.csv_filepath):
            print(f"File not found: {self.csv_filepath}")
            return

        seen_keys = set()
        with open(self.csv_filepath, mode="r", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            for i, row in enumerate(reader):
                if limit and i >= limit:
                    break

                req = ServiceRequest(row)

                # Check for duplicate IDs
                if req.unique_key:
                    if req.unique_key in seen_keys:
                        self.duplicate_ids.add(req.unique_key)
                    else:
                        seen_keys.add(req.unique_key)

                # Check for malformed date/time formats
                if req.created_date_str and req.created_date == "MALFORMED":
                    self.malformed_count += 1

                # Classify status (Open, Closed, Missing)
                status_lower = req.status.lower()
                if "closed" in status_lower:
                    self.status_counts["Closed"] += 1
                elif "open" in status_lower:
                    self.status_counts["Open"] += 1
                else:
                    self.status_counts["Missing"] += 1

                self.records.append(req)

        print(f"Successfully loaded {len(self.records)} records for analysis.")

    def generate_quality_report(self):
        """Print the data quality report (Quality Report)."""
        print("\n=== DATA QUALITY REPORT ===")
        print(f"- Total records read: {len(self.records)}")
        print(f"- Number of duplicate Unique IDs: {len(self.duplicate_ids)}")
        print(f"- Number of malformed timestamps: {self.malformed_count}")
        print("\n- Request status breakdown:")
        for status, count in self.status_counts.items():
            print(f"  + {status}: {count}")


# === RUN CHECK ===
if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    csv_file = os.path.join(script_dir, "nyc_311.csv")
    manager = ServiceReportManager(csv_file)
    manager.load_data(limit=20000)
    manager.generate_quality_report()