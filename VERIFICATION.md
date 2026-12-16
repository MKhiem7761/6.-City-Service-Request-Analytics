#Data Verification & Cross-Check Report

## 1. Offline CLI Execution Output (`analysis_oop.py`)
Successfully loaded 20000 records for analysis.

=== DATA QUALITY REPORT ===
- Total records read: 20000
- Number of duplicate Unique IDs: 0
- Number of malformed timestamps: 0

- Request status breakdown:
  + Closed: 17289
  + Open: 1695
  + Missing: 1016
Running the OOP analysis pipeline on the local 20,000-record dataset (`nyc_311.csv`, October 2026 slice) produced the following verification log:
## 2. Manual Record Verification (`10 Sample Records`)
=== MANUAL SAMPLE VERIFICATION (10 RECORDS) ===
- Sample 01 | Unique Key: 70956912 | Created: 10/31/2026 11:44:55 PM | Closed: 11/01/2026 12:29:18 AM
  + Agency: NYPD | Complaint: Noise - Residential | Raw Status: Closed -> Parsed: closed
  + Closure Time: 0.74 hrs (44m 23s) | Check: Matches portal snapshot

- Sample 02 | Unique Key: 70964868 | Created: 10/31/2026 11:44:52 PM | Closed: 11/02/2026 09:03:25 AM
  + Agency: HPD | Complaint: HEAT/HOT WATER | Raw Status: Closed -> Parsed: closed
  + Closure Time: 33.31 hrs (33h 18m 33s) | Check: Matches portal snapshot

- Sample 03 | Unique Key: 70966136 | Created: 10/31/2026 11:44:49 PM | Closed: 11/01/2026 01:19:19 AM
  + Agency: NYPD | Complaint: Noise - Residential | Raw Status: Closed -> Parsed: closed
  + Closure Time: 1.58 hrs (1h 34m 30s) | Check: Matches portal snapshot

- Sample 04 | Unique Key: 70964782 | Created: 10/31/2026 11:44:45 PM | Closed: (Blank)
  + Agency: HPD | Complaint: PAINT/PLASTER | Raw Status: Open -> Parsed: open
  + Closure Time: None (Unclosed) | Check: Excluded from closure time array

- Sample 05 | Unique Key: 70964601 | Created: 10/31/2026 11:44:41 PM | Closed: 10/31/2026 11:48:17 PM
  + Agency: NYPD | Complaint: Noise - Residential | Raw Status: Closed -> Parsed: closed
  + Closure Time: 0.06 hrs (3m 36s) | Check: Valid fast closure

- Sample 06 | Unique Key: 70956934 | Created: 10/31/2026 11:44:35 PM | Closed: 11/02/2026 06:01:42 PM
  + Agency: NYPD | Complaint: Illegal Parking | Raw Status: Closed -> Parsed: closed
  + Closure Time: 42.29 hrs (42h 17m 07s) | Check: Valid multi-day closure

- Sample 07 | Unique Key: 70964437 | Created: 10/31/2026 11:44:30 PM | Closed: 11/01/2026 12:21:00 AM
  + Agency: NYPD | Complaint: Noise - Commercial | Raw Status: Closed -> Parsed: closed
  + Closure Time: 0.61 hrs (36m 30s) | Check: Valid closure

- Sample 08 | Unique Key: 70964548 | Created: 10/31/2026 11:44:25 PM | Closed: 11/01/2026 12:50:27 AM
  + Agency: NYPD | Complaint: Noise - Residential | Raw Status: Closed -> Parsed: closed
  + Closure Time: 1.10 hrs (1h 06m 02s) | Check: Valid closure

- Sample 09 | Unique Key: 70959142 | Created: 10/31/2026 11:44:19 PM | Closed: 11/02/2026 05:58:50 PM
  + Agency: NYPD | Complaint: Blocked Driveway | Raw Status: Closed -> Parsed: closed
  + Closure Time: 42.24 hrs (42h 14m 31s) | Check: Valid multi-day closure

- Sample 10 | Unique Key: 70965788 | Created: 10/31/2026 11:44:12 PM | Closed: 11/01/2026 12:04:44 AM
  + Agency: NYPD | Complaint: Noise - Street/Sidewalk | Raw Status: Closed -> Parsed: closed
  + Closure Time: 0.34 hrs (20m 32s) | Check: Valid closure (Bronx)
## 3. Aggregate Cross-Checks (`Data Integrity & Completeness`)
The following aggregate cross-checks verify that the offline OOP parser (`analysis_oop.py`) accounts for every row in `nyc_311.csv` without loss, duplication, or timestamp corruption:

### Cross-Check 1: Record Count & Status Partition Integrity
- **Metrics Observed:**
  - `Closed` records: `17,289`
  - `Open` records: `1,695`
  - `Missing` / other status records: `1,016`
  - Total records read: `20,000`
- **Verification Formula:** `17,289 + 1,695 + 1,016 = 20,000` — Every row in the local CSV is accounted for with zero dropped or double-counted records.

### Cross-Check 2: Identifier Uniqueness & Timestamp Validity
- **Metrics Observed:**
  - Duplicate `Unique Key` count: `0`
  - Malformed timestamp count: `0`
- **Verification Result:** All `20,000` records contain unique identifiers and valid `%m/%d/%Y %I:%M:%S %p` timestamps within the October 2026 filter range, ensuring NumPy closure-time statistics compute cleanly without datetime parsing errors.


- **Record 10 (`70965788`):** Created `10/31/2026 11:44:12 PM`, Closed `11/01/2026 12:04:44 AM` | Agency `NYPD` | Complaint `Noise - Street/Sidewalk` | Status `Closed` -> `closed` | Closure time: `0.34 hrs` (`20m 32s`) — Valid closure (`BRONX`).
