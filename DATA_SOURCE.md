# Dataset & Provenance Documentation

## 1. Official Source
- **Dataset:** NYC 311 Service Requests (NYC Open Data)
- **Portal URL:** https://data.cityofnewyork.us/Social-Services/311-Service-Requests-from-2010-to-Present/erm2-nwe9
- **Local File:** `nyc_311.csv` (kept locally for offline processing)

## 2. Portal Filters & Slice Selection
- **Date Range Filter:** `<Điền khoảng thời gian bạn đã lọc trên portal, ví dụ: 10/01/2026 – 11/02/2026>`
- **Borough / Other Filters:** `<Điền bộ lọc quận hoặc điều kiện khác nếu có, ví dụ: All Boroughs / Specific Borough>`
- **Row Count in Local Export:** `347,438` records

## 3. Key Columns Used
- `Unique Key` – Unique service request identifier
- `Created Date` – Timestamp when the request was created
- `Closed Date` – Timestamp when the request was closed (may be blank for open/unclosed requests)
- `Agency` – Responding city agency
- `Problem (formerly Complaint Type)` – Complaint/problem category
- `Status` – Current request status (e.g., `Open`, `Closed`)
- `Borough` – New York City borough

## 4. Offline Processing & Quality Notes
- All analysis runs offline using Python 3.11+, NumPy, and Matplotlib without requiring live portal queries after export.
- Closure time is computed only when both `Created Date` and `Closed Date` parse validly and produce a non-negative duration (`313` negative-duration rows were flagged in `data_quality_issues.csv` and excluded from valid closure statistics).
