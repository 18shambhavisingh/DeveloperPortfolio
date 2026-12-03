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

### Adding the LinkedIn screenshot

1. Open <https://www.linkedin.com/in/shambhavi-singh-744801430> while signed in.
2. Capture the top of the profile: photo, name, headline, About section and Education.
3. Save it as `Screenshots/linkedin_profile.png`, then commit:

   ```bash
   git add Screenshots/linkedin_profile.png
   git commit -m "docs: add LinkedIn profile screenshot"
   git push
   ```
