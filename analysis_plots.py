plt.tight_layout(pad=2.5)
  plt.savefig(os.path.join(output_dir, "nyc_311_analysis_plots.png"), dpi=200)
  plt.close(fig)
  print(
      "\nSuccessfully saved 4 individual PNG charts + nyc_311_analysis_plots.png"
  )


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
