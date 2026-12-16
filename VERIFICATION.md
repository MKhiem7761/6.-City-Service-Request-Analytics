# Data Verification & Cross-Check Report

## 1. Offline CLI Execution Output (`analysis_oop.py`)
Running the OOP analysis pipeline on the local 20,000-record dataset (`nyc_311.csv`, October 2026 slice) produced the following verification log:

```text
Successfully loaded 20000 records for analysis.

=== DATA QUALITY REPORT ===
- Total records read: 20000
- Number of duplicate Unique IDs: 0
- Number of malformed timestamps: 0

- Request status breakdown:
  + Closed: 17289
  + Open: 1695
  + Missing: 1016
2. Manual Record Verification (10 Sample Records)The following 10 records were extracted directly from nyc_311.csv and verified against the NYC Open Data portal snapshot (Screenshot 2026-11-17 165331.png) and the offline OOP parser (analysis_oop.py):#Unique KeyCreated DateClosed DateAgencyComplaint TypeRaw StatusParsed StatusClosure Time & Verification Notes17095691210/31/2026 11:44:55 PM11/01/2026 12:29:18 AMNYPDNoise - ResidentialClosedclosed0.74 hrs (44m 23s) — Matches portal snapshot27096486810/31/2026 11:44:52 PM11/02/2026 09:03:25 AMHPDHEAT/HOT WATERClosedclosed33.31 hrs (33h 18m 33s) — Matches portal snapshot37096613610/31/2026 11:44:49 PM11/01/2026 01:19:19 AMNYPDNoise - ResidentialClosedclosed1.58 hrs (1h 34m 30s) — Matches portal snapshot47096478210/31/2026 11:44:45 PM(Blank)HPDPAINT/PLASTEROpenopenUnclosed (None) — Excluded from closure time array57096460110/31/2026 11:44:41 PM10/31/2026 11:48:17 PMNYPDNoise - ResidentialClosedclosed0.06 hrs (3m 36s) — Valid fast closure67095693410/31/2026 11:44:35 PM11/02/2026 06:01:42 PMNYPDIllegal ParkingClosedclosed42.29 hrs (42h 17m 07s) — Valid multi-day closure77096443710/31/2026 11:44:30 PM11/01/2026 12:21:00 AMNYPDNoise - CommercialClosedclosed0.61 hrs (36m 30s) — Valid closure87096454810/31/2026 11:44:25 PM11/01/2026 12:50:27 AMNYPDNoise - ResidentialClosedclosed1.10 hrs (1h 06m 02s) — Valid closure97095914210/31/2026 11:44:19 PM11/02/2026 05:58:50 PMNYPDBlocked DrivewayClosedclosed42.24 hrs (42h 14m 31s) — Valid multi-day closure107096400110/31/2026 11:44:12 PM(Blank)OOSCannabis RetailerIn Progressopen / non-closedUnclosed (None) — Verifies non-Closed agency (OOS) handling
