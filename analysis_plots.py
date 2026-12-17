import os
import numpy as np
import matplotlib.pyplot as plt
from analysis_oop import ServiceReportManager, parse_cli_args


def generate_plots(manager: ServiceReportManager, output_dir: str):
    top_c_items = manager.complaint_counts.most_common(5)
    top_a_items = manager.agency_counts.most_common(5)
    top_b_items = manager.borough_counts.most_common(5)
    arr_times = np.array(manager.valid_closure_hours, dtype=float) if manager.valid_closure_hours else np.array([], dtype=float)

    # 1. Top 5 Complaint Types
    if top_c_items:
        labels_c, vals_c = zip(*top_c_items)
        plt.figure(figsize=(10, 5))
        plt.barh(labels_c[::-1], vals_c[::-1], color="skyblue")
        plt.title("Top 5 Complaint Types")
        plt.xlabel("Number of Requests")
        plt.xlim(0, max(vals_c) * 1.12)
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, "plot_top_complaints.png"), dpi=200)
        plt.close()

    # 2. Top 5 Responding Agencies
    if top_a_items:
        labels_a, vals_a = zip(*top_a_items)
        plt.figure(figsize=(8, 5))
        plt.bar(labels_a, vals_a, color="salmon")
        plt.title("Top 5 Responding Agencies")
        plt.ylabel("Number of Requests")
        plt.xticks(rotation=15)
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, "plot_top_agencies.png"), dpi=200)
        plt.close()

    # 3. Closure Time Distribution (Histogram)
    if arr_times.size > 0:
        plt.figure(figsize=(9, 5))
        plt.hist(np.clip(arr_times, 0, 200), bins=30, color="lightgreen", edgecolor="black")
        plt.title("Closure Time Distribution (Hours)")
        plt.xlabel("Hours (capped at 200h)")
        plt.ylabel("Number of Requests")
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, "plot_closure_time.png"), dpi=200)
        plt.close()

    # 4. Requests by Borough (Comparison across boroughs)
    if top_b_items:
        labels_b, vals_b = zip(*top_b_items)
        plt.figure(figsize=(8, 5))
        plt.bar(labels_b, vals_b, color="mediumpurple")
        plt.title("Requests by Borough")
        plt.ylabel("Number of Requests")
        plt.xticks(rotation=15)
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, "plot_by_borough.png"), dpi=200)
        plt.close()

    # Combined 2x2 overview figure
    fig, axs = plt.subplots(2, 2, figsize=(14, 10))

    if top_c_items:
        labels_c, vals_c = zip(*top_c_items)
        axs[0, 0].barh(labels_c[::-1], vals_c[::-1], color="skyblue")
        axs[0, 0].set_title("Top 5 Complaint Types")
        axs[0, 0].set_xlabel("Number of Requests")
        axs[0, 0].set_xlim(0, max(vals_c) * 1.12)

    if top_a_items:
        labels_a, vals_a = zip(*top_a_items)
        axs[0, 1].bar(labels_a, vals_a, color="salmon")
        axs[0, 1].set_title("Top 5 Responding Agencies")
        axs[0, 1].set_ylabel("Number of Requests")
        axs[0, 1].tick_params(axis="x", rotation=15)

    if arr_times.size > 0:
        axs[1, 0].hist(np.clip(arr_times, 0, 200), bins=30, color="lightgreen", edgecolor="black")
        axs[1, 0].set_title("Closure Time Distribution (Hours)")
        axs[1, 0].set_xlabel("Hours (capped at 200h)")
        axs[1, 0].set_ylabel("Number of Requests")

    if top_b_items:
        labels_b, vals_b = zip(*top_b_items)
        axs[1, 1].bar(labels_b, vals_b, color="mediumpurple")
        axs[1, 1].set_title("Requests by Borough")
        axs[1, 1].set_ylabel("Number of Requests")
        axs[1, 1].tick_params(axis="x", rotation=15)

    plt.tight_layout(pad=2.5)
    plt.savefig(os.path.join(output_dir, "nyc_311_analysis_plots.png"), dpi=200)
    plt.close(fig)
    print("\nSuccessfully saved 4 individual PNG charts + nyc_311_analysis_plots.png.")


def main():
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
    generate_plots(manager, script_dir)


if __name__ == "__main__":
    main()
