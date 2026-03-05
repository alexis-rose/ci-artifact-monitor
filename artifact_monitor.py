import os
import argparse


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


if __name__ == "__main__":

    parser = argparse.ArgumentParser(description="CI Artifact Monitor")

    parser.add_argument(
        "--local",
        help="Scan local build folder"
    )

    args = parser.parse_args()

    if args.local:
        scan_local_artifacts(args.local)