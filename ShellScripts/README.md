# Q2 — Bash Automation Scripts (CO2)

Four small Bash tools plus a runner that executes them all. Every script was run on
**Bash 5.3.9** inside Ubuntu 26.04.1 LTS (WSL2), and the real console output is committed
in [`outputs/`](outputs/).

| Script | Purpose | Shell concepts used |
| --- | --- | --- |
| [`01_system_info.sh`](01_system_info.sh) | Prints a formatted system report | variables, command substitution, functions, `printf`, `awk`, `grep` |
| [`02_file_organizer.sh`](02_file_organizer.sh) | Sorts loose files into subfolders by extension, with a safe `--dry-run` mode | arguments, `case`, `while read`, associative arrays, NUL-safe filenames |
| [`03_backup.sh`](03_backup.sh) | Creates a timestamped `.tar.gz` backup and keeps only the newest N archives | validation, `date`, `tar`, `du`, array slicing, retention cleanup |
| [`04_disk_monitor.sh`](04_disk_monitor.sh) | Warns when disk usage crosses a threshold, logs each check, returns exit codes | numeric validation, `df`/`awk` parsing, comparisons, exit status |
| [`run_all.sh`](run_all.sh) | Runs the four scripts against a temporary sandbox and regenerates `outputs/` | functions, process substitution, `tee`, `trap` cleanup |

## How to run

```bash
chmod +x *.sh

./01_system_info.sh
./02_file_organizer.sh --dry-run ~/Downloads
./02_file_organizer.sh ~/Downloads
./03_backup.sh ~/Documents/project ./backups 3
./04_disk_monitor.sh 80 /
```

`run_all.sh` is the reproducible demo:

```bash
cd ShellScripts
./run_all.sh
```

It creates its sample files in `/tmp`, so it never modifies your real folders, and it
rewrites the four files in `outputs/`.

## What each script demonstrates

### 01 — System information report

Collects the OS name, kernel, architecture, CPU model, memory, disk usage, uptime and
current user, then formats them into aligned columns.

Real output — [`outputs/01_system_info_output.txt`](outputs/01_system_info_output.txt):

```text
REPORT       Linux System Information
Generated    03 December 2026, 06:06:14 UTC
Hostname     DESKTOP-JG1MNQ0
OS           Ubuntu 26.04.1 LTS
Kernel       6.18.58.1-microsoft-standard-WSL2
CPU          Intel(R) Core(TM) 7 240H (16 logical CPUs)
Memory       7.6Gi total, 6.9Gi available
Disk (/)     1.6G of 1007G used (1%)
User         shambhavi_18
Privileges   standard user (use sudo for admin tasks)
```

### 02 — File organizer

Reads every file directly inside the target directory and moves it into `images/`,
`documents/`, `archives/`, `code/` or `other/`. Filenames are read with `find -print0`
and `read -d ''`, so names containing spaces are handled correctly. `--dry-run` previews
the moves without touching anything.

Real output (excerpt) — [`outputs/02_file_organizer_output.txt`](outputs/02_file_organizer_output.txt):

```text
$ ./02_file_organizer.sh --dry-run /tmp/.../files
[dry-run] notes.txt                    -> documents/
[dry-run] photo.png                    -> images/
[dry-run] archive.zip                  -> archives/
[dry-run] app.py                       -> code/
[dry-run] README                       -> other/
...
Files processed: 9
  documents    3
  code         2
  images       2
  archives     1
  other        1
```

### 03 — Timestamped backup with retention

Validates its arguments, archives the source folder with `tar -czf`, reports the archive
size, then deletes all but the newest `keep-count` archives. The evidence log runs it four
times with `keep=3`, so the first archive is automatically removed.

Real output (excerpt) — [`outputs/03_backup_output.txt`](outputs/03_backup_output.txt):

```text
$ ./03_backup.sh /tmp/.../project /tmp/.../backups 3   # run 4
Backup created: /tmp/.../backups/backup_project_20261203_060619.tar.gz (4.0K)
Retention policy: keep the newest 3 archive(s)
Removed old backup: /tmp/.../backups/backup_project_20261203_060616.tar.gz
Total archives now in /tmp/.../backups: 3
```

### 04 — Disk monitor

Parses `df -P` to get the usage percentage, compares it with a threshold, writes a
timestamped line to a log file, and signals the result through its **exit code**:
`0` = below threshold, `1` = warning, `2` = bad usage. That makes it usable from `cron`
or a CI job.

Real output — [`outputs/04_disk_monitor_output.txt`](outputs/04_disk_monitor_output.txt):

```text
$ ./04_disk_monitor.sh 95 / /tmp/.../disk_monitor.log
[2026-12-03 06:06:21] OK | Disk usage 1% is below the 95% threshold (955G free). | target=/
exit code: 0

$ ./04_disk_monitor.sh 1 / /tmp/.../disk_monitor.log
[2026-12-03 06:06:21] WARNING | Disk usage 1% is at or above the 1% threshold (955G free). | target=/
exit code: 1
```

## Evidence

- [`outputs/01_system_info_output.txt`](outputs/01_system_info_output.txt)
- [`outputs/02_file_organizer_output.txt`](outputs/02_file_organizer_output.txt)
- [`outputs/03_backup_output.txt`](outputs/03_backup_output.txt)
- [`outputs/04_disk_monitor_output.txt`](outputs/04_disk_monitor_output.txt)
