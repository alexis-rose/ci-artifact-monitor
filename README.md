# CI Artifact Monitor

## Overview

CI Artifact Monitor is a Python-based automation tool designed to monitor CI builds, scan firmware artifacts, fetch artifact metadata from GitHub CI pipelines, and generate artifact reports.

The project demonstrates basic pipeline automation concepts commonly used in firmware and build monitoring workflows.

---

## Current Implementation Status

### ✅ Local Artifact Scanning

* Scans directories for artifact files
* Detects files with extensions:

  * .bin
  * .hex
  * .map
  * .log

Example command:

```bash
python scripts/artifact_monitor.py --local ../sample_builds
```

---

### ✅ GitHub CI Artifact Metadata Fetching

* Connects to GitHub Actions artifact API
* Retrieves artifact names from repository CI pipelines

Example command:

```bash
python scripts/artifact_monitor.py --github owner/repo
```

Note:

* Currently the tool fetches artifact metadata only.
* Automatic artifact download is planned for future versions.

---

### ✅ Report Generation

* Generates CSV report listing detected artifacts

Example command:

```bash
python scripts/artifact_monitor.py --local ../sample_builds --report yes
```

Output file location:

```
reports/artifact_report.csv
```

---

## Project Structure

```
ci-artifact-monitor/
│
├── scripts/
│   ├── artifact_monitor.py
│   ├── github_fetch.py
│   └── report_generator.py
│
├── sample_builds/
│   ├── firmware_v1.bin
│   ├── firmware_v1.map
│   └── build.log
│
├── reports/
│   └── artifact_report.csv
│
├── README.md
└── requirements.txt
```

---

## Installation

Clone repository:

```bash
git clone https://github.com/alexis-rose/ci-artifact-monitor.git
cd ci-artifact-monitor
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Usage

### Local Artifact Monitoring

```bash
python scripts/artifact_monitor.py --local ../sample_builds
```

---

### GitHub CI Artifact Metadata Fetching

```bash
python scripts/artifact_monitor.py --github owner/repo
```

Example:

```bash
python scripts/artifact_monitor.py --github alexis-rose/ci-artifact-monitor
```

---

## Future Enhancements

* Automatic artifact download from CI pipelines
* Firmware log parsing and severity trend analysis
* Pipeline reliability scoring engine
* Notification integration (Email / Slack)

---

## Author

Automation portfolio project demonstrating CI pipeline monitoring and firmware build automation concepts.
