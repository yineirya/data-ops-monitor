#!/bin/bash
cd "$(dirname "$0")/.." || exit 1
export PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:$PATH"
DATA_FILE="${1:-data/enrollments.csv}"
TODAY=$(date "+%Y-%m-%d")
TIMESTAMP=$(date "+%Y-%m-%d %H:%M:%S")
LOG_FILE="logs/run_$TODAY.log"
ALERT_FILE="logs/alerts.log"

mkdir -p logs

echo "[$TIMESTAMP] Starting check on $DATA_FILE" >> "$LOG_FILE"

if [ ! -f "$DATA_FILE" ]; then
echo "[$TIMESTAMP] ALERT: $DATA_FILE not found" | tee -a "$LOG_FILE" >> "$ALERT_FILE"
exit 1
fi

python3 scripts/validate.py "$DATA_FILE" >> "$LOG_FILE" 2>&1
STATUS=$?

if [ "$STATUS" -ne 0 ]; then
SUMMARY=$(grep "SUMMARY" "$LOG_FILE" | tail -n 1)
echo "[$TIMESTAMP] ALERT: validation failed on $DATA_FILE ($SUMMARY)" | tee -a "$LOG_FILE" >> "$ALERT_FILE"
exit 1
fi

echo "[$TIMESTAMP] Check passed on $DATA_FILE" >> "$LOG_FILE"
exit 0