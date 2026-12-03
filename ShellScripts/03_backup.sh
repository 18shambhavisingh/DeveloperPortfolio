#!/usr/bin/env bash
#
# 03_backup.sh - Create a timestamped compressed backup of a folder and keep
# only the newest N archives.
#
# Concepts demonstrated: argument validation, date formatting, tar archives,
# command output capture, sorting by modification time, retention cleanup.
#
# Usage: ./03_backup.sh <source-directory> [destination-directory] [keep-count]
# Example: ./03_backup.sh ~/projects ./backups 3
#
set -u

SOURCE=${1:-}
DEST=${2:-"./backups"}
KEEP=${3:-3}

if [ -z "$SOURCE" ]; then
    echo "Usage: $0 <source-directory> [destination-directory] [keep-count]" >&2
    exit 2
fi
if [ ! -d "$SOURCE" ]; then
    echo "Error: source '$SOURCE' is not a directory." >&2
    exit 1
fi
case "$KEEP" in
    ''|*[!0-9]*)
        echo "Error: keep-count must be a whole number." >&2
        exit 2
        ;;
esac
if [ "$KEEP" -lt 1 ]; then
    echo "Error: keep-count must be at least 1." >&2
    exit 2
fi

mkdir -p "$DEST" || { echo "Error: cannot create '$DEST'." >&2; exit 1; }

parent=$(dirname "$SOURCE")
base=$(basename "$SOURCE")
stamp=$(date '+%Y%m%d_%H%M%S')
archive="$DEST/backup_${base}_${stamp}.tar.gz"

if ! tar -czf "$archive" -C "$parent" "$base"; then
    echo "Error: backup failed." >&2
    exit 1
fi

size=$(du -h "$archive" | cut -f1)
printf 'Backup created: %s (%s)\n' "$archive" "$size"
printf 'Retention policy: keep the newest %s archive(s)\n' "$KEEP"

mapfile -t archives < <(ls -1t "$DEST"/backup_"$base"_*.tar.gz 2>/dev/null)
removed=0
for old in "${archives[@]:$KEEP}"; do
    rm -f -- "$old"
    printf 'Removed old backup: %s\n' "$old"
    removed=$((removed + 1))
done

printf 'Total archives now in %s: %d\n' "$DEST" "$((${#archives[@]} - removed))"
