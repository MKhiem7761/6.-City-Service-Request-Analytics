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
## 3. Aggregate Cross-Checks
```text


## 2. Manual Record Verification (`10 Sample Records`)
```text
The following 10 records were extracted directly from `nyc_311.csv` and verified against the NYC Open Data portal snapshot (`Screenshot 2026-11-17 165331.png`) and the offline OOP parser (`analysis_oop.py`):

- **Record 01 (`70956912`):** Created `10/31/2026 11:44:55 PM`, Closed `11/01/2026 12:29:18 AM` | Agency `NYPD` | Complaint `Noise - Residential` | Status `Closed` -> `closed` | Closure time: `0.74 hrs` (`44m 23s`) — Verified against portal snapshot.
- **Record 02 (`70964868`):** Created `10/31/2026 11:44:52 PM`, Closed `11/02/2026 09:03:25 AM` | Agency `HPD` | Complaint `HEAT/HOT WATER` | Status `Closed` -> `closed` | Closure time: `33.31 hrs` (`33h 18m 33s`) — Verified against portal snapshot.
- **Record 03 (`70966136`):** Created `10/31/2026 11:44:49 PM`, Closed `11/01/2026 01:19:19 AM` | Agency `NYPD` | Complaint `Noise - Residential` | Status `Closed` -> `closed` | Closure time: `1.58 hrs` (`1h 34m 30s`) — Verified against portal snapshot.
- **Record 04 (`70964782`):** Created `10/31/2026 11:44:45 PM`, Closed `(Blank)` | Agency `HPD` | Complaint `PAINT/PLASTER` | Status `Open` -> `open` | Closure time: `None` — Unclosed record excluded from closure-time array.
- **Record 05 (`70964601`):** Created `10/31/2026 11:44:41 PM`, Closed `10/31/2026 11:48:17 PM` | Agency `NYPD` | Complaint `Noise - Residential` | Status `Closed` -> `closed` | Closure time: `0.06 hrs` (`3m 36s`) — Valid fast closure.
- **Record 06 (`70956934`):** Created `10/31/2026 11:44:35 PM`, Closed `11/02/2026 06:01:42 PM` | Agency `NYPD` | Complaint `Illegal Parking` | Status `Closed` -> `closed` | Closure time: `42.29 hrs` (`42h 17m 07s`) — Valid multi-day closure.
- **Record 07 (`70964437`):** Created `10/31/2026 11:44:30 PM`, Closed `11/01/2026 12:21:00 AM` | Agency `NYPD` | Complaint `Noise - Commercial` | Status `Closed` -> `closed` | Closure time: `0.61 hrs` (`36m 30s`) — Valid closure.
- **Record 08 (`70964548`):** Created `10/31/2026 11:44:25 PM`, Closed `11/01/2026 12:50:27 AM` | Agency `NYPD` | Complaint `Noise - Residential` | Status `Closed` -> `closed` | Closure time: `1.10 hrs` (`1h 06m 02s`) — Valid closure.
- **Record 09 (`70959142`):** Created `10/31/2026 11:44:19 PM`, Closed `11/02/2026 05:58:50 PM` | Agency `NYPD` | Complaint `Blocked Driveway` | Status `Closed` -> `closed` | Closure time: `42.24 hrs` (`42h 14m 31s`) — Valid multi-day closure.
- **Record 10 (`70965788`):** Created `10/31/2026 11:44:12 PM`, Closed `11/01/2026 12:04:44 AM` | Agency `NYPD` | Complaint `Noise - Street/Sidewalk` | Status `Closed` -> `closed` | Closure time: `0.34 hrs` (`20m 32s`) — Valid closure (`BRONX`).
