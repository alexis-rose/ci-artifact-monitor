import csv
import os

def generate_report(artifacts):

    if not artifacts:
        print("No artifacts to report.")
        return

    report_folder = "../reports"
    report_file = os.path.join(report_folder, "artifact_report.csv")

    os.makedirs(report_folder, exist_ok=True)

    print("\nGenerating report...")

    with open(report_file, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(["Artifact Name"])

        for artifact in artifacts:
            writer.writerow([artifact])

    print(f"\nArtifact report generated: {report_file}")