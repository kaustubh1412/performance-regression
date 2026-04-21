# CI/CD Performance Regression Pipeline for NPU Simulators

An automated DevOps infrastructure designed to monitor, track, and triage micro-architectural performance metrics for Neural Processing Unit (NPU) simulators.

## Features
* **Automated Telemetry Parsing:** Python-based extraction of execution latency, cache misses, and throughput metrics from simulator outputs.
* **Continuous Integration:** GitHub Actions pipeline that intercepts pull requests that degrade NPU performance beyond a 5% threshold.
* **Automated Root-Cause Triage:** Integration of `git bisect` scripting to automatically traverse repository history and pinpoint the exact commit that introduced a performance regression.

## Usage

### 1. Running the Parser Locally
You can manually check simulator telemetry against the baseline:
```bash
python3 scripts/parse_telemetry.py --current sim_telemetry.json --baseline baseline/stable_metrics.json
