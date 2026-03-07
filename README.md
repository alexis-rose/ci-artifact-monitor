## CI Artifact Monitor

A Python automation tool for monitoring CI pipeline artifacts, analyzing firmware build logs, and generating reliability insights across builds.

The project simulates automation workflows commonly used in embedded firmware CI/CD environments integrating GitHub Actions artifact metadata and pipeline log analysis.

## Overview

## System Architecture

```
+------------------------------------------------------+
| Developer / CI Pipeline                              |
|------------------------------------------------------|
| Code Commit → CI Build Execution                     |
|                                                      |
|        +------------------------------+              |
|        | Artifact Storage Layer       |              |
|        | (Firmware binaries, logs)    |              |
|        +---------------+--------------+              |
|                        |                             |
|                        v                             |
|        +------------------------------+              |
|        | Python Automation Engine      |              |
|        |                              |              |
|        | • Local Artifact Scanner     |              |
|        | • GitHub CI Integration      |              |
|        | • Reliability Score Engine   |              |
|        | • Trend Analysis Module      |              |
|        +---------------+--------------+              |
|                        |                             |
|                        v                             |
|        +------------------------------+              |
|        | Report Generation Layer      |              |
|        | (CSV / Pipeline Health View) |              |
|        +------------------------------+              |
+------------------------------------------------------+
```
## Installation

Clone the repository:

```bash
git clone https://github.com/alexis-rose/ci-artifact-monitor.git
cd ci-artifact-monitor
```

Create a Python virtual environment (recommended):

```bash
python -m venv venv
```

Activate virtual environment:

Windows:

```bash
venv\Scripts\activate
```

Install required dependencies:

```bash
pip install -r requirements.txt
```

The project uses Python REST API integration to communicate with GitHub Actions pipelines through the GitHub API.

---

## Usage

### 1. Local Artifact Monitoring

Scan firmware build directories and detect pipeline output artifacts.

```bash
python scripts/artifact_monitor.py --local ../sample_builds
```

Optional report generation:

```bash
python scripts/artifact_monitor.py --local sample_builds --report
```

Output includes:

* Detected firmware binaries
* Debug map files
* Build log artifacts
* CSV summary report

---

### 2. GitHub CI Artifact Metadata Integration

Fetch artifact information from CI pipeline builds hosted on GitHub.

```bash
python scripts/artifact_monitor.py --github owner/repository
```

Example:

```bash
python scripts/artifact_monitor.py --github alexis-rose/ci-artifact-monitor
```

Note:

* This feature retrieves artifact metadata from CI workflows.
* Automatic artifact download is planned for future versions.

---

### 3. Pipeline Reliability Intelligence Engine

Evaluate firmware pipeline quality metrics.

The engine computes:

* Artifact coverage score
* Log-based risk penalties
* Pipeline health reliability score

Future enhancement may include statistical learning-based reliability modelling.

Example usage (if implemented):

```bash
python scripts/artifact_monitor.py --local ../sample_builds --health
```

---

### 4. Pipeline Trend Analysis Module ⭐

Analyze build reliability trends across multiple CI executions.

This module:

* Tracks error frequency across builds
* Detects pipeline stability improvement or degradation
* Outputs directional reliability insights

Example usage (if implemented):

```bash
python scripts/trend_analyzer.py --folder ../sample_builds
```

---

## Requirements

```bash
pip install requests
```

Or install from project root:

```bash
pip install -r requirements.txt
```

## Final Feature Set

### ✅ Local Artifact Monitoring

* Scans firmware build directories
* Detects firmware binaries, debug maps, and build logs

### ✅ GitHub CI Artifact Integration

* Fetches artifact metadata from CI pipelines

### ✅ Pipeline Reliability Intelligence Engine

* Calculates firmware pipeline health score
* Evaluates artifact completeness
* Applies log-based risk penalties

### ✅ Pipeline Trend Analysis Across Builds ⭐

* Tracks error occurrences across multiple CI builds
* Detects reliability improvement or degradation trends
* Provides directional pipeline stability insights

## Project Purpose

This project demonstrates firmware pipeline automation concepts including CI artifact monitoring, log analysis, and reliability intelligence scoring for embedded development workflows.

