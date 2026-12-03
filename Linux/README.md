# Q1 — Linux Commands and System Documentation (CO1)

This folder documents the Linux environment used for the course and the shell commands
that were practised in it. Everything here was captured from a real Ubuntu 26.04.1 LTS
session running on WSL2 — no output is hand-written or simulated.

## Files

| File | Contents |
| --- | --- |
| [`system_profile.md`](system_profile.md) | OS, kernel, CPU, memory, storage, user details, binary conversions and an explanation of why computers use binary |
| [`commands_output.txt`](commands_output.txt) | Verbatim terminal transcript of 20+ commands with their real output |

## Commands practised

| Command | What it does | Where it appears |
| --- | --- | --- |
| `pwd` | Prints the absolute path of the current directory | Transcript §1 |
| `whoami` | Prints the logged-in user name | §2 |
| `hostname` | Prints the machine name | §3 |
| `uname -a` | Prints kernel name, release, build and architecture | §4 |
| `head -4 /etc/os-release` | Shows the first lines of the OS release file | §5 |
| `lscpu` + `grep` | Filters CPU architecture, model, core and thread counts | §6 |
| `free -h` | Shows RAM and swap in human-readable units | §7 |
| `df -h /` | Shows disk space for the root filesystem | §8 |
| `uptime` | Shows how long the system has been running and load average | §9 |
| `ls -la ~` | Lists all files (including hidden ones) in the home directory with permissions | §10 |
| `ps aux \| head -10` | Lists running processes and shows the first ten | §11 |
| `mkdir -p` | Creates a directory and any missing parent directories | §12 |
| `touch` | Creates empty files | §12 |
| `cp` | Copies a file | §14 |
| `mv` | Moves or renames a file | §15 |
| `grep -n` | Searches a file and prints matching line numbers | §16 |
| `chmod 640` | Changes file permissions (owner read/write, group read) | §17 |
| `find` | Searches a directory tree for files | §18 |
| `wc -l` | Counts lines in a file | §19 |
| `du -sh` | Reports the total size of a directory | §20 |
| `rm -rf` | Recursively deletes a directory (used here to clean up the demo folder) | §21 |

## What the file permissions mean

`ls -l` prints a ten-character permission string such as `-rw-r-----`:

```text
-  rw-  r--  ---
|   |    |    |
|   |    |    +-- others: no access
|   |    +------- group: read only
|   +------------ owner: read + write
+---------------- file type (- = regular file, d = directory)
```

`chmod 640` in the transcript sets exactly that: `6` (read+write) for the owner, `4`
(read) for the group, and `0` for everyone else.

## Screenshots

Real terminal screenshots of these sessions are stored in
[`../Screenshots/`](../Screenshots/):

- [`linux_system_info_01.png`](../Screenshots/linux_system_info_01.png)
- [`linux_system_info_02.png`](../Screenshots/linux_system_info_02.png)
- [`linux_system_info_03.png`](../Screenshots/linux_system_info_03.png)
- [`linux_commands_01.png`](../Screenshots/linux_commands_01.png)
- [`linux_commands_02.png`](../Screenshots/linux_commands_02.png)
