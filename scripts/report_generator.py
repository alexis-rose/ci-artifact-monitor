import csv
import os

def generate_report(artifacts):

    if not artifacts:
        print("No artifacts to report.")
        return

    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    report_path = os.path.join(base_dir, "reports")
    report_file = os.path.join(report_path, "artifact_report.csv")

    os.makedirs(report_path, exist_ok=True)

    print("\nGenerating report...")

    with open(report_file, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(["Artifact Name"])

        for artifact in artifacts:
            writer.writerow([artifact])

    print(f"\nArtifact report generated: {report_file}")