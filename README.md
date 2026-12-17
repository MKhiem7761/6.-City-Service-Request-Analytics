# 6. City Service Request Analytics

Offline analytics dashboard and CLI pipeline for NYC 311 service requests using Python 3.11+, NumPy, and Matplotlib.

## Overview

This repository provides an object-oriented CLI pipeline, CSV exports, charts, and a static dashboard to parse, validate, and analyze NYC 311 service request records offline.

- **Total records processed:** `347,438`
- **Duplicate `Unique Key` IDs:** `0`
- **Malformed timestamps:** `0`
- **Negative closure durations:** `313` (excluded from valid closure-time statistics)
- **Status breakdown:** `310,776` Closed · `19,273` Open · `17,389` Other (`15,955` In Progress, `1,289` Assigned, `119` Pending, `26` Unspecified) · `0` Missing (`347,438` total)

## Key Findings

- **Top 5 Complaint Types:** Illegal Parking (`59,687`), Noise - Residential (`35,326`), HEAT/HOT WATER (`26,445`), Blocked Driveway (`17,435`), Noise - Street/Sidewalk (`16,792`)
- **Top 5 Responding Agencies:** NYPD (`157,318`), HPD (`80,281`), DSNY (`27,356`), DOT (`22,071`), DEP (`17,898`)
- **Boroughs:** BROOKLYN (`113,674` / `32.7%`), QUEENS (`80,221` / `23.1%`), MANHATTAN (`75,220` / `21.6%`), BRONX (`65,298` / `18.8%`), STATEN ISLAND (`12,623` / `3.6%`), Unspecified (`402` / `0.1%`)
- **Closure Time (`315,015` valid pairs):** Mean `65.16h` · Median `5.44h` · P90 `217.78h` · Min `0.00h` · Max `1,064.52h`

## CLI Usage

Run the analysis offline from the project directory:

```bash
python analysis_plots.py
python analysis_plots.py --agency NYPD
python analysis_plots.py --complaint-type "Noise"
