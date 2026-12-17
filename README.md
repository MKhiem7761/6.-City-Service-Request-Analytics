# 6. City Service Request Analytics

Offline analytics dashboard and CLI pipeline for NYC 311 service requests using Python 3.11+, NumPy, and Matplotlib.

## Overview
This repository provides an object-oriented CLI pipeline, CSV exports, charts, and a static dashboard to parse, validate, and analyze NYC 311 service request records offline.

- **Total records processed:** `347,438`
- **Duplicate `Unique Key` IDs:** `0`
- **Malformed timestamps:** `0`
- **Negative closure durations:** `313` (excluded from valid closure-time statistics)
- **Status breakdown:** `310,776` Closed · `19,273` Open · `0` Missing

## CLI Usage
Run the analysis offline from the project directory:

```bash
python analysis_plots.py
python analysis_plots.py --agency NYPD
python analysis_plots.py --complaint-type "Noise"
