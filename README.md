# 🛰️ DataOps Monitor | Automated Data Validation & Alerting Engine

![CI](https://github.com/yineirya/data-ops-monitor/actions/workflows/ci.yml/badge.svg)

A Linux-based monitoring system that validates operational data on a schedule, logs every run, and raises alerts on quality failures. Built with Python and Bash to mirror production data operations workflows.

## 🛠️ Tech Stack

* **Validation Logic:** Python 3 (csv, re)
* **Orchestration:** Bash, cron
* **Testing:** Pytest
* **CI/CD:** GitHub Actions
* **Environment:** Linux (Ubuntu), macOS

## 🛡️ Key Features

* **Quality Control Engine:** Validates every record for required fields, email format, and duplicate rows.
* **Data Quarantine:** Separates bad records from clean records and saves valid rows to `data/clean.csv`.
* **Monitoring & Alerting:** Writes a timestamped daily run log and appends to `logs/alerts.log` on every failure.
* **Scheduled Execution:** Runs hourly through cron, with path-safe scripting for unattended runs.
* **Exit Code Signaling:** Returns 0 on clean data and 1 on errors, so cron and CI detect failures automatically.
* **Continuous Integration:** Runs 4 Pytest tests on every push through GitHub Actions.

## 📊 Results on Sample Data

| Metric | Count |
|---|---|
| Records checked | 1,020 |
| Missing emails | 15 |
| Invalid emails | 14 |
| Duplicate rows | 20 |
| Total errors flagged | 49 |
| Clean rows saved | 971 |

## 📁 Project Structure

    scripts/generate_data.py   Creates sample data with planted errors
    scripts/validate.py        Validates rows and exits 1 on errors
    scripts/run_check.sh       Runs the validator, logs results, raises alerts
    tests/test_validate.py     Pytest tests for each validation rule
    .github/workflows/ci.yml   GitHub Actions CI pipeline

## 🚀 Quick Start

1. Clone the repo: `git clone https://github.com/yineirya/data-ops-monitor.git`
2. Install dependencies: `pip install -r requirements.txt`
3. Generate sample data: `python3 scripts/generate_data.py`
4. Make the script executable: `chmod +x scripts/run_check.sh`
5. Run the check: `./scripts/run_check.sh`
6. View alerts: `cat logs/alerts.log`

## ⏰ Schedule with Cron

Add this line with `crontab -e` to run the check every hour:

    0 * * * * /path/to/data-ops-monitor/scripts/run_check.sh >> /path/to/data-ops-monitor/logs/cron.log 2>&1

## ✅ Run Tests

    pytest -v