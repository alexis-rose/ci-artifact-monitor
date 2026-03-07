import requests

GITHUB_API_URL = "https://api.github.com"


def fetch_artifacts(owner, repo):

    url = f"{GITHUB_API_URL}/repos/{owner}/{repo}/actions/artifacts"

    print("\nFetching artifacts from GitHub...")
    print(url)

    response = requests.get(url)

    if response.status_code != 200:
        print("Failed to fetch artifacts")
        return []

    data = response.json()

    artifacts = []

    for artifact in data.get("artifacts", []):
        artifacts.append(artifact["name"])

    print("\nArtifacts from GitHub")
    print("----------------------")

    for artifact in artifacts:
        print(artifact)

    print(f"\nTotal artifacts: {len(artifacts)}")

    return artifacts