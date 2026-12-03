# DeveloperPortfolio

**Beginner Developer Ecosystem Portfolio — CSE103 CS Fundamentals Capstone**

[![Last commit](https://img.shields.io/github/last-commit/18shambhavisingh/DeveloperPortfolio)](https://github.com/18shambhavisingh/DeveloperPortfolio/commits/main)
[![Repo size](https://img.shields.io/github/repo-size/18shambhavisingh/DeveloperPortfolio)](https://github.com/18shambhavisingh/DeveloperPortfolio)
[![Made with](https://img.shields.io/badge/made%20with-Bash%20%7C%20Python%20%7C%20Markdown-111111)](https://github.com/18shambhavisingh/DeveloperPortfolio)

📄 **[Download the full capstone report (PDF)](docs/DeveloperPortfolio_Capstone_Report.pdf)** — 18 pages covering all four sections with the real evidence, screenshots and an appendix of the original lab captures.

**Student:** Shambhavi Singh · **Roll No:** 2601060033
**Course:** BCA (Artificial Intelligence & Data Science), Section C
**University:** K.R. Mangalam University, Gurugram

---

## Overview

This repository is my end-of-semester developer portfolio. It collects the practical work
from all four course outcomes (CO1–CO4) in one public, reproducible place: Linux system
documentation, four working Bash automation scripts with real run logs, a Python client
that consumes the GitHub REST API, and the professional material that turns that work into
a career asset — resume, learning roadmap, GitHub profile and LinkedIn profile.

Every result in this repository was produced on a real machine (Ubuntu 26.04.1 LTS on
WSL2, Bash 5.3.9, Python 3.12). Nothing is a mock-up: the command transcript is genuine
terminal output, the API JSON is a live GitHub response, and the script logs come from
actual executions.

## Repository structure

```text
DeveloperPortfolio/
├── README.md                     ← you are here
├── Linux/                        Q1 — CO1 | system profile + command outputs
│   ├── README.md
│   ├── system_profile.md
│   └── commands_output.txt
├── ShellScripts/                 Q2 — CO2 | Bash automation scripts
│   ├── README.md
│   ├── 01_system_info.sh
│   ├── 02_file_organizer.sh
│   ├── 03_backup.sh
│   ├── 04_disk_monitor.sh
│   ├── run_all.sh
│   └── outputs/
├── API/                          Q3 — CO3 | API response JSON + Python script
│   ├── README.md
│   ├── fetch_github.py
│   ├── github_response.json
│   ├── repos_response.json
│   └── api_summary.txt
├── Portfolio/                    Q4 — CO4 | resume, roadmap, profile evidence
│   ├── README.md
│   ├── Shambhavi_Singh_Resume.pdf
│   ├── resume_source.md
│   ├── generate_resume.py
│   └── learning_roadmap.md
└── Screenshots/                  supporting screenshots for all sections
    ├── README.md
    ├── linux_system_info_*.png
    ├── linux_commands_*.png
    ├── github_profile.png
    ├── linkedin_profile.png      ← added before submission
    └── original/                 original Lab 1–3 captures (full size)
```

The `docs/` folder holds the generated capstone report and its build script:

```text
docs/
├── generate_report.py
└── DeveloperPortfolio_Capstone_Report.pdf
```

## Course outcome coverage

| Question | CO | Folder | What it demonstrates | Evidence |
| --- | :---: | --- | --- | --- |
| **Q1** | CO1 | [`Linux/`](Linux/) | Linux system investigation and shell command fluency | [`system_profile.md`](Linux/system_profile.md), [`commands_output.txt`](Linux/commands_output.txt), 5 screenshots |
| **Q2** | CO2 | [`ShellScripts/`](ShellScripts/) | Variables, loops, conditionals, functions, automation | 4 executable scripts + real logs in [`outputs/`](ShellScripts/outputs/) |
| **Q3** | CO3 | [`API/`](API/) | HTTP requests, JSON parsing, error handling in Python | [`fetch_github.py`](API/fetch_github.py), live [`github_response.json`](API/github_response.json) |
| **Q4** | CO4 | [`Portfolio/`](Portfolio/) | Professional presentation and career planning | [Resume PDF](Portfolio/Shambhavi_Singh_Resume.pdf), [roadmap](Portfolio/learning_roadmap.md), profile screenshots |

## Q1 — Linux commands and system documentation

[`Linux/`](Linux/) documents the environment in two layers:

- **System profile** — Ubuntu 26.04.1 LTS, kernel `6.18.58.1-microsoft-standard-WSL2`,
  Intel Core 7 240H (16 logical CPUs), 7.6 GiB RAM, 2.0 GiB swap, 1007 GB root
  filesystem, standard user `shambhavi_18`. It also includes two binary conversions
  (`75 → 1001011`, `110101 → 53`) and an explanation of why computers use binary.
- **Command transcript** — 20+ commands covering navigation (`pwd`), identity (`whoami`,
  `hostname`), system inspection (`uname`, `lscpu`, `free`, `df`, `uptime`, `ps`), file
  operations (`mkdir`, `touch`, `cp`, `mv`, `find`), search (`grep`) and permissions
  (`chmod 640`), each with its real output.

➡️ Start with [`Linux/README.md`](Linux/README.md). The original Lab 1 Windows captures and
the first Linux practical are in [`Screenshots/original/`](Screenshots/original/).

## Q2 — Bash automation scripts

[`ShellScripts/`](ShellScripts/) contains four independent tools and a runner:

| Script | What it does | Notable concepts |
| --- | --- | --- |
| `01_system_info.sh` | Formatted system report | command substitution, `printf`, `awk` |
| `02_file_organizer.sh` | Sorts files into folders by type, with `--dry-run` | `case`, `while read`, associative arrays |
| `03_backup.sh` | Timestamped `tar.gz` backup with retention policy | `date`, `tar`, array slicing |
| `04_disk_monitor.sh` | Disk threshold check with log and exit codes | `df` parsing, comparisons, `exit` |

Every script was executed and its console output committed, for example
[`03_backup_output.txt`](ShellScripts/outputs/03_backup_output.txt) shows the retention
policy deleting the oldest archive on the fourth run.

➡️ Read [`ShellScripts/README.md`](ShellScripts/README.md) or reproduce everything with
`./run_all.sh`. The original Lab 2 terminal captures are in
[`Screenshots/original/`](Screenshots/original/).

## Q3 — API interaction with Python

[`API/fetch_github.py`](API/fetch_github.py) calls two GitHub REST endpoints for my own
account:

```text
GET https://api.github.com/users/18shambhavisingh
GET https://api.github.com/users/18shambhavisingh/repos?per_page=100&sort=updated
```

It builds the request with the required headers, decodes the JSON, handles 403 rate
limits, 404s, timeouts and malformed payloads, then writes the raw responses and a parsed
summary. The committed [`github_response.json`](API/github_response.json) is the real
response from 3 December 2026.

➡️ Read [`API/README.md`](API/README.md). The original API workspace capture is in
[`Screenshots/original/`](Screenshots/original/).

## Q4 — Professional portfolio

[`Portfolio/`](Portfolio/) holds the career-facing material:

- **Resume** — a one-page A4 PDF built with ReportLab, with an editable Markdown copy and
  the generator script. It covers education, technical skills, four projects and
  certifications.
- **Learning roadmap** — six semesters from foundations to industry readiness, with
  Track B (Data Science & AI/ML) as the specialisation, monthly targets, a Student Marks
  Predictor project and a milestone table.
- **Profiles** — GitHub and LinkedIn URLs, with screenshot evidence in
  [`Screenshots/`](Screenshots/).

➡️ Read [`Portfolio/README.md`](Portfolio/README.md).

## Quick start

Clone the repository:

```bash
git clone https://github.com/18shambhavisingh/DeveloperPortfolio.git
cd DeveloperPortfolio
```

Run each part:

```bash
# Q2 — regenerate the script evidence (uses /tmp only)
cd ShellScripts && ./run_all.sh

# Q3 — fetch fresh GitHub API data
cd ../API && python fetch_github.py

# Q4 — rebuild the resume PDF
cd ../Portfolio && python generate_resume.py

# Full capstone report — rebuild the PDF
cd ../docs && python generate_report.py
```

**Requirements:** Bash 4+, Python 3.8+, and `reportlab` only if you want to regenerate the
resume PDF. The API script uses the Python standard library, so it needs no packages.

## Evidence index

| Evidence | Location |
| --- | --- |
| Linux system profile | [`Linux/system_profile.md`](Linux/system_profile.md) |
| Linux terminal transcript | [`Linux/commands_output.txt`](Linux/commands_output.txt) |
| Script source code | [`ShellScripts/`](ShellScripts/) |
| Script execution logs | [`ShellScripts/outputs/`](ShellScripts/outputs/) |
| API script | [`API/fetch_github.py`](API/fetch_github.py) |
| Raw API JSON | [`API/github_response.json`](API/github_response.json), [`API/repos_response.json`](API/repos_response.json) |
| Resume PDF | [`Portfolio/Shambhavi_Singh_Resume.pdf`](Portfolio/Shambhavi_Singh_Resume.pdf) |
| Learning roadmap | [`Portfolio/learning_roadmap.md`](Portfolio/learning_roadmap.md) |
| Full capstone report | [`docs/DeveloperPortfolio_Capstone_Report.pdf`](docs/DeveloperPortfolio_Capstone_Report.pdf) |
| Screenshots | [`Screenshots/`](Screenshots/) |
| Original lab captures | [`Screenshots/original/`](Screenshots/original/) |

## Skills demonstrated

- **Operating systems:** Linux navigation, process and resource inspection, file
  permissions, WSL2
- **Automation:** Bash variables, functions, loops, conditionals, argument parsing, exit
  codes, `cron`-friendly design
- **Programming:** Python 3, `argparse`, `urllib`, JSON, exception handling
- **Version control:** Git commits with clear messages, GitHub repository structure,
  Markdown documentation
- **Web/API:** REST requests, headers, JSON parsing, rate-limit handling
- **Professional:** resume writing, ATS-friendly formatting, learning roadmap, profile
  optimisation

## Learning outcomes

Building this portfolio showed me how the individual lab skills connect. Linux is where
the scripts run, Bash turns repeated work into one command, Python lets me talk to services
over HTTP, and Git records every step so the work can be reviewed. Writing the resume and
roadmap forced me to describe that work in the language employers use.

The main challenge was making the evidence reproducible: instead of pasting output into a
document, I wrote a runner (`ShellScripts/run_all.sh`) that regenerates it, and an API
script that can be re-run at any time. That habit — automate the evidence — is the most
useful thing I am taking from this course.

## Connect

- **GitHub:** [@18shambhavisingh](https://github.com/18shambhavisingh)
- **LinkedIn:** [Shambhavi Singh](https://www.linkedin.com/in/shambhavi-singh-744801430)
- **Email:** 2601060033@krmu.edu.in

---

*CSE103 CS Fundamentals Lab · K.R. Mangalam University · 2026*
