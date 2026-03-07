import os
import argparse
from github_fetch import fetch_artifacts
from report_generator import generate_report
from reliability_engine import calculate_pipeline_health

def scan_local_artifacts(folder_path):

    artifact_extensions = [".bin", ".hex", ".map", ".log"]

    try:
        files = os.listdir(folder_path)

    except FileNotFoundError:
        print(f"Folder '{folder_path}' not found.")
        return

    artifacts = []

    for file in files:
        if any(file.endswith(ext) for ext in artifact_extensions):
            artifacts.append(file)

    print("\nDetected Artifacts")
    print("------------------")

    for artifact in artifacts:
        print(artifact)

    print(f"\nTotal artifacts: {len(artifacts)}")

    return artifacts

if __name__ == "__main__":

    parser = argparse.ArgumentParser(description="CI Artifact Monitor")

    parser.add_argument(
        "--local",
        help="Scan local build folder"
    )

    parser.add_argument(
        "--github",
        help="Fetch artifacts from GitHub repo (format: owner/repo)"
    )

    parser.add_argument(
        "--report",
        action="store_true",
        help="Generate artifact report"
    )

    args = parser.parse_args()

    artifacts = []

    if args.local:
        artifacts = scan_local_artifacts(args.local)

        if not artifacts:
            print("No artifacts found.")
        else:

            if args.report:
                generate_report(artifacts)

            log_path = f"{args.local}/build.log"
            calculate_pipeline_health(artifacts, log_path)

    if args.github:
        owner, repo = args.github.split("/")
        artifacts = fetch_artifacts(owner, repo)
