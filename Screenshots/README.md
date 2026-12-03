# Screenshots and Visual Evidence

Supporting images for all four questions. The Linux and GitHub images are real captures
from the live environment; the terminal logs in `Linux/` and `ShellScripts/outputs/` hold
the matching text output.

## Q1 — Linux

| Image | What it shows |
| --- | --- |
| [`linux_system_info_01.png`](linux_system_info_01.png) | System information from the Ubuntu terminal |
| [`linux_system_info_02.png`](linux_system_info_02.png) | Detailed OS, kernel and hardware output |
| [`linux_system_info_03.png`](linux_system_info_03.png) | Additional system and user details |
| [`linux_commands_01.png`](linux_commands_01.png) | Directory listing, file operations and permissions |
| [`linux_commands_02.png`](linux_commands_02.png) | Process, disk and memory commands |

## Q2 — Shell scripts

The scripts and their exact console output are committed as text:

- [`../ShellScripts/outputs/01_system_info_output.txt`](../ShellScripts/outputs/01_system_info_output.txt)
- [`../ShellScripts/outputs/02_file_organizer_output.txt`](../ShellScripts/outputs/02_file_organizer_output.txt)
- [`../ShellScripts/outputs/03_backup_output.txt`](../ShellScripts/outputs/03_backup_output.txt)
- [`../ShellScripts/outputs/04_disk_monitor_output.txt`](../ShellScripts/outputs/04_disk_monitor_output.txt)

## Q3 — API

- [`../API/github_response.json`](../API/github_response.json) — raw JSON from the GitHub API
- [`../API/api_summary.txt`](../API/api_summary.txt) — parsed summary printed by the script

## Q4 — Profiles

| Image | What it shows |
| --- | --- |
| [`github_profile.png`](github_profile.png) | Public GitHub profile: photo, bio, company, location and repository list |
| `linkedin_profile.png` | LinkedIn profile screenshot — **to be added before submission** |

## Original lab screenshots

[`original/`](original/) holds the screenshots captured for the original Lab 1 and Lab 2
submissions, kept at full size so they can be compared with the regenerated evidence. They
are also reproduced in [Appendix 7 of the capstone report](../docs/DeveloperPortfolio_Capstone_Report.pdf).

| Image | Original submission | What it shows |
| --- | --- | --- |
| [`original/q1_windows_system_about.png`](original/q1_windows_system_about.png) | Lab 1 — Q1 | System > About: device name, CPU, RAM and storage |
| [`original/q1_windows_task_manager_cpu.png`](original/q1_windows_task_manager_cpu.png) | Lab 1 — Q1 | Task Manager CPU utilisation and core count |
| [`original/q1_windows_task_manager_memory.png`](original/q1_windows_task_manager_memory.png) | Lab 1 — Q1 | Task Manager memory composition |
| [`original/q1_windows_task_manager_disk.png`](original/q1_windows_task_manager_disk.png) | Lab 1 — Q1 | Task Manager disk activity and capacity |
| [`original/q1_windows_processes.png`](original/q1_windows_processes.png) | Lab 1 — Q1 | Running processes with CPU, memory, disk and network use |
| [`original/q1_linux_basic_commands.png`](original/q1_linux_basic_commands.png) | Lab 2 — Q1 | `echo`, `cat`, `cp`, `mv`, `mkdir` and `ls` in the Linux practical |
| [`original/q1_wsl_installation.png`](original/q1_wsl_installation.png) | Lab 2 — Q1 | Installing WSL and the Virtual Machine Platform |
| [`original/q2_lab2_directory_structure.png`](original/q2_lab2_directory_structure.png) | Lab 2 — Q2 | `cse103_lab/LAB2` workspace created with `mkdir -p`, listed with `ls -R` |
| [`original/q2_lab2_file_navigation.png`](original/q2_lab2_file_navigation.png) | Lab 2 — Q2 | `ls -la`, `cd` and `pwd` across the Lab 2 folders |
| [`original/q3_api_directory_check.png`](original/q3_api_directory_check.png) | Lab 3 — Q3 | First inspection of the API folder, before the response file existed |

### Adding the LinkedIn screenshot

1. Open <https://www.linkedin.com/in/shambhavi-singh-744801430> while signed in.
2. Capture the top of the profile: photo, name, headline, About section and Education.
3. Save it as `Screenshots/linkedin_profile.png`, then commit:

   ```bash
   git add Screenshots/linkedin_profile.png
   git commit -m "docs: add LinkedIn profile screenshot"
   git push
   ```
