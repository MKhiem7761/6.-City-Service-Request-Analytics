# 6.-City-Service-Request-Analytics
Offline analytics dashboard and CLI pipeline for NYC 311 service requests using Python, NumPy, and Matplotlib.
## Overview
This repository provides an object-oriented CLI pipeline and visual reporting assets to parse, validate, and analyze **20,000** NYC 311 service request records.

- **Total records processed:** `20,000`
- **Duplicate `Unique Key` IDs:** `0`
- **Malformed timestamps:** `0`
- **Status breakdown:** `17,289` Closed · `1,695` Open · `1,016` Missing

## Visual Summary
![NYC 311 Analytics Chart](NYC%20chart.png)

## Repository Structure & Documentation
- `analysis_oop.py` — Offline OOP parser and data quality verification CLI.
- `analysis_plots.py` — Matplotlib visualization script generating the analytics chart.
- `index.html` — Offline analytics dashboard view.
- `NYC chart.png` — Exported analytics chart (`Screenshot 2026-11-17 165331.png` also included for portal cross-checking).
- [DATA_SOURCE.md](DATA_SOURCE.md) — Dataset provenance and source documentation.
- [VERIFICATION.md](VERIFICATION.md) — Full CLI quality report, 10-record manual cross-check, and aggregate integrity checks.
