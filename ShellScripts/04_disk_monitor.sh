#!/usr/bin/env bash
#
# 04_disk_monitor.sh - Check disk usage against a threshold and log the result.
#
# Concepts demonstrated: numeric validation, df/awk parsing, comparisons,
# exit codes (0 = OK, 1 = warning, 2 = usage error), appending to a log file.
#
# Usage: ./04_disk_monitor.sh [threshold-percent] [path] [log-file]
# Example: ./04_disk_monitor.sh 80 /
#
set -u

THRESHOLD=${1:-80}
TARGET=${2:-/}
SCRIPT_DIR=$(cd "$(dirname "$0")" && pwd)
LOG=${3:-"$SCRIPT_DIR/disk_monitor.log"}

case "$THRESHOLD" in
    ''|*[!0-9]*)
        echo "Error: threshold must be a whole number between 0 and 100." >&2
        exit 2
        ;;
esac

if [ "$THRESHOLD" -gt 100 ]; then
    echo "Error: threshold cannot be greater than 100." >&2
    exit 2
fi

if [ ! -e "$TARGET" ]; then
    echo "Error: '$TARGET' does not exist." >&2
    exit 2
fi

usage=$(df -P "$TARGET" | awk 'NR==2 {gsub(/%/, "", $5); print $5}')
available=$(df -h "$TARGET" | awk 'NR==2 {print $4}')
stamp=$(date '+%Y-%m-%d %H:%M:%S')

if [ "$usage" -ge "$THRESHOLD" ]; then
    status="WARNING"
    message="Disk usage ${usage}% is at or above the ${THRESHOLD}% threshold (${available} free)."
    exit_code=1
else
    status="OK"
    message="Disk usage ${usage}% is below the ${THRESHOLD}% threshold (${available} free)."
    exit_code=0
fi

printf '[%s] %s | %s | target=%s\n' "$stamp" "$status" "$message" "$TARGET" | tee -a "$LOG"
exit "$exit_code"
