import csv
from datetime import datetime
import os
import matplotlib.pyplot as plt
import numpy as np

# Automatically detect the directory containing the current code file
script_dir = os.path.dirname(os.path.abspath(__file__))
csv_file = os.path.join(script_dir, "nyc_311.csv")

complaint_counts = {}
agency_counts = {}
closure_times = []

with open(csv_file, mode="r", encoding="utf-8-sig") as f:
    reader = csv.DictReader(f)
    for row in reader:
        # 1. Count by complaint type and agency
        c_type = (
            row.get("Problem (formerly Complaint Type)", "")
            or row.get("Complaint Type", "Unknown")
        )
        agency = row.get("Agency", "Unknown")

        complaint_counts[c_type] = complaint_counts.get(c_type, 0) + 1
        agency_counts[agency] = agency_counts.get(agency, 0) + 1

        # 2. Calculate closure time if both valid Created and Closed Dates exist
        created_str = row.get("Created Date", "").strip()
        closed_str = row.get("Closed Date", "").strip()

        if created_str and closed_str:
            for fmt in (
                "%m/%d/%Y %I:%M:%S %p",
                "%Y-%m-%d %H:%M:%S",
                "%m/%d/%Y %H:%M:%S",
            ):
                try:
                    c_dt = datetime.strptime(created_str, fmt)
                    cl_dt = datetime.strptime(closed_str, fmt)
                    diff_hours = (cl_dt - c_dt).total_seconds() / 3600.0
                    if diff_hours >= 0:  # Filter out implausible negative values
                        closure_times.append(diff_hours)
                    break
                except ValueError:
                    continue

# Use NumPy to compute closure time statistics
if closure_times:
    arr_times = np.array(closure_times)
    print("\n=== CLOSURE TIME STATISTICS (HOURS) ===")
    print(f"Mean time: {np.mean(arr_times):.2f} hours")
    print(f"Median time: {np.median(arr_times):.2f} hours")
    print(f"Min: {np.min(arr_times):.2f} | Max: {np.max(arr_times):.2f} hours")

# Sort top 5 most common complaint types
sorted_complaints = sorted(
    complaint_counts.items(), key=lambda x: x[1], reverse=True
)[:5]
top_c, top_v = zip(*sorted_complaints)

# Sort top 5 agencies with the most requests
sorted_agencies = sorted(agency_counts.items(), key=lambda x: x[1], reverse=True)[:5]
top_a, top_av = zip(*sorted_agencies)

# === PLOT 4 CHARTS (Assignment requirement) ===
fig, axs = plt.subplots(2, 2, figsize=(14, 10))

# Chart 1: Top 5 complaint types
axs[0, 0].barh(top_c[::-1], top_v[::-1], color="skyblue")
axs[0, 0].set_title("Top 5 Complaint Types")
axs[0, 0].set_xlabel("Number of Requests")

# Chart 2: Top 5 responding agencies
axs[0, 1].bar(top_a, top_av, color="salmon")
axs[0, 1].set_title("Top 5 Responding Agencies")
axs[0, 1].tick_params(axis="x", rotation=15)

# Chart 3: Closure time distribution (Histogram)
if closure_times:
    axs[1, 0].hist(
        np.clip(arr_times, 0, 200), bins=30, color="lightgreen", edgecolor="black"
    )
    axs[1, 0].set_title("Closure Time Distribution (Hours)")
    axs[1, 0].set_xlabel("Hours (capped at 200h)")

# Chart 4: Secondary distribution / trend line
axs[1, 1].plot(top_av, marker="o", color="purple", linewidth=2)
axs[1, 1].set_title("Agency Trend Line")
axs[1, 1].grid(True)

plt.tight_layout()
plt.savefig("nyc_311_analysis_plots.png")
print("\nSuccessfully plotted and saved 4 charts to file: nyc_311_analysis_plots.png")
plt.show()