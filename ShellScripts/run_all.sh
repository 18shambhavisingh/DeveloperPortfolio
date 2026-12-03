#!/usr/bin/env bash
#
# run_all.sh - Reproduce every Q2 evidence log in outputs/.
#
# Creates a throw-away sandbox in /tmp, runs each script against it, and saves
# the real console output next to this script. Nothing outside /tmp is changed.
#
set -uo pipefail

here=$(cd "$(dirname "$0")" && pwd)
out="$here/outputs"
mkdir -p "$out"

sandbox=$(mktemp -d)
trap 'rm -rf "$sandbox"' EXIT

# ---------------------------------------------------------------- sample data
mkdir -p "$sandbox/files" "$sandbox/project/src" "$sandbox/backups"
printf 'CSE103 lab notes\n'                > "$sandbox/files/notes.txt"
printf '# Revision plan\n'                  > "$sandbox/files/revision.md"
printf 'name,marks\nShambhavi,92\n'         > "$sandbox/files/marks.csv"
printf 'PNG placeholder\n'                  > "$sandbox/files/photo.png"
printf 'JPG placeholder\n'                  > "$sandbox/files/banner.jpg"
printf 'print("hello")\n'                   > "$sandbox/files/app.py"
printf '<!doctype html>\n'                  > "$sandbox/files/index.html"
printf 'ZIP placeholder\n'                  > "$sandbox/files/archive.zip"
printf 'LICENSE text\n'                     > "$sandbox/files/README"
printf 'def add(a, b):\n    return a + b\n' > "$sandbox/project/src/calc.py"
printf 'Task log\n'                         > "$sandbox/project/tasks.txt"
printf '{"version": 1}\n'                   > "$sandbox/project/config.json"

# ------------------------------------------------------- 01 system info report
printf '===== 01_system_info.sh =====\n\n' | tee "$out/01_system_info_output.txt"
"$here/01_system_info.sh" 2>&1 | tee -a "$out/01_system_info_output.txt"

# --------------------------------------------------------- 02 file organizer
log="$out/02_file_organizer_output.txt"
{
    printf '===== 02_file_organizer.sh =====\n\n'
    printf '$ ./02_file_organizer.sh --dry-run %s\n' "$sandbox/files"
} > "$log"
"$here/02_file_organizer.sh" --dry-run "$sandbox/files" 2>&1 | tee -a "$log"

{
    printf '\n$ ./02_file_organizer.sh %s\n' "$sandbox/files"
} | tee -a "$log"
"$here/02_file_organizer.sh" "$sandbox/files" 2>&1 | tee -a "$log"

{
    printf '\n$ find %s -type f | sort\n' "$sandbox/files"
} | tee -a "$log"
find "$sandbox/files" -type f | sort | tee -a "$log"

# ---------------------------------------------------------------- 03 backup
log="$out/03_backup_output.txt"
printf '===== 03_backup.sh =====\n' > "$log"
for run in 1 2 3 4; do
    {
        printf '\n$ ./03_backup.sh %s %s 3   # run %d\n' "$sandbox/project" "$sandbox/backups" "$run"
    } | tee -a "$log"
    "$here/03_backup.sh" "$sandbox/project" "$sandbox/backups" 3 2>&1 | tee -a "$log"
    sleep 1
done

{
    printf '\n$ ls -1 %s\n' "$sandbox/backups"
} | tee -a "$log"
ls -1 "$sandbox/backups" | tee -a "$log"

# ----------------------------------------------------------- 04 disk monitor
log="$out/04_disk_monitor_output.txt"
monitor_log="$sandbox/disk_monitor.log"
{
    printf '===== 04_disk_monitor.sh =====\n\n'
    printf '$ ./04_disk_monitor.sh 95 / %s\n' "$monitor_log"
} > "$log"
"$here/04_disk_monitor.sh" 95 / "$monitor_log" 2>&1 | tee -a "$log"
printf 'exit code: %d\n' "$?" | tee -a "$log"

{
    printf '\n$ ./04_disk_monitor.sh 1 / %s\n' "$monitor_log"
} | tee -a "$log"
"$here/04_disk_monitor.sh" 1 / "$monitor_log" 2>&1 | tee -a "$log"
printf 'exit code: %d\n' "$?" | tee -a "$log"

{
    printf '\n$ cat %s\n' "$monitor_log"
    cat "$monitor_log"
} | tee -a "$log"

printf '\nAll evidence written to %s\n' "$out"
