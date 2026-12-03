🎓 Beginner Developer Ecosystem Portfolio — CSE103 CS Fundamentals Capstone

📄 Download the Full Capstone Report (PDF) — 18 pages covering all four sections, with real evidence, screenshots, and an appendix of original lab captures.

👩‍💻 Student: Shambhavi Singh
🆔 Roll No: 2601060033
📚 Course: BCA (Artificial Intelligence & Data Science), Section C
🏫 University: K.R. Mangalam University, Gurugram

🌟 Overview

This repository is my end-of-semester developer portfolio. It collects the practical work from all four course outcomes (CO1–CO4) in one public, reproducible place:

🐧 Linux system documentation
🛠️ Four working Bash automation scripts with real run logs
🐍 A Python client that consumes the GitHub REST API
💼 Professional material that turns this work into a career asset — resume, learning roadmap, GitHub profile, and LinkedIn profile

✅ Every result in this repository was produced on a real machine (Ubuntu 26.04.1 LTS on WSL2, Bash 5.3.9, Python 3.12). The command transcript is genuine terminal output, the API JSON is a GitHub response, and the script logs come from actual executions.

📁 Repository Structure
text
DeveloperPortfolio/
├── README.md
├── Linux/                         Q1 — CO1 | System profile + command outputs
│   ├── README.md
│   ├── system_profile.md
│   └── commands_output.txt
├── ShellScripts/                  Q2 — CO2 | Bash automation scripts
│   ├── README.md
│   ├── 01_system_info.sh
│   ├── 02_file_organizer.sh
│   ├── 03_backup.sh
│   ├── 04_disk_monitor.sh
│   ├── run_all.sh
│   └── outputs/
├── API/                           Q3 — CO3 | API response JSON + Python script
│   ├── README.md
│   ├── fetch_github.py
│   ├── github_response.json
│   ├── repos_response.json
│   └── api_summary.txt
├── Portfolio/                     Q4 — CO4 | Resume, roadmap, profile evidence
│   ├── README.md
│   ├── Shambhavi_Singh_Resume.pdf
│   ├── resume_source.md
│   ├── generate_resume.py
│   └── learning_roadmap.md
└── Screenshots/
    ├── README.md
    ├── linux_system_info_*.png
    ├── linux_commands_*.png
    ├── github_profile.png
    ├── linkedin_profile.png
    └── original/
        └── Original Lab 1–3 captures

docs/
├── generate_report.py
└── DeveloperPortfolio_Capstone_Report.pdf

🎯 Course Outcome Coverage
Question	CO	Folder	What It Demonstrates	Evidence
🐧 Q1	CO1	Linux/	Linux system investigation and shell command fluency	system_profile.md, commands_output.txt, screenshots
🛠️ Q2	CO2	ShellScripts/	Variables, loops, conditionals, functions, automation	4 executable scripts + real logs
🌐 Q3	CO3	API/	HTTP requests, JSON parsing, error handling in Python	fetch_github.py, GitHub response JSON
💼 Q4	CO4	Portfolio/	Professional presentation and career planning	Resume PDF, roadmap, profile screenshots
🐧 Q1 — Linux Commands and System Documentation

Linux/ documents the environment in two layers:

🖥️ System Profile
Ubuntu 26.04.1 LTS
Kernel 6.18.58.1-microsoft-standard-WSL2
Intel Core 7 240H (16 logical CPUs)
7.6 GiB RAM
2.0 GiB swap
1007 GB root filesystem
Standard user: shambhavi_18

It also includes two binary conversions:

75 → 1001011
110101 → 53

The documentation also explains why computers use binary.

📜 Command Transcript

20+ commands covering:

Navigation: pwd
Identity: whoami, hostname
System inspection: uname, lscpu, free, df, uptime, ps
File operations: mkdir, touch, cp, mv, find
Search: grep
Permissions: chmod 640

➡️ Start with Linux/README.md.

Original Lab 1 Windows captures and the first Linux practical are available in Screenshots/original/.

🛠️ Q2 — Bash Automation Scripts

ShellScripts/ contains four independent automation tools and a runner.

Script	Functionality	Concepts Demonstrated
📊 01_system_info.sh	Generates a formatted system report	Command substitution, printf, awk
🗂️ 02_file_organizer.sh	Sorts files into folders by type, with --dry-run	case, while read, associative arrays
💾 03_backup.sh	Creates timestamped tar.gz backups with retention policy	date, tar, array slicing
📈 04_disk_monitor.sh	Checks disk thresholds with logs and exit codes	df parsing, comparisons, exit
▶️ Execution Evidence

Every script was executed, and its console output was committed.

For example, 03_backup_output.txt demonstrates the retention policy deleting the oldest archive on the fourth run.

➡️ Read ShellScripts/README.md or reproduce the results using:

bash
./run_all.sh


Original Lab 2 terminal captures are available in Screenshots/original/.

🌐 Q3 — API Interaction with Python

API/fetch_github.py calls two GitHub REST API endpoints for my GitHub account.

API Endpoints

1. User Information

text
GET https://api.github.com/users/18shambhavisingh


2. Repository Information

text
GET https://api.github.com/users/18shambhavisingh/repos?per_page=100&sort=updated

🔧 Features
Builds HTTP requests with the required headers.
Decodes JSON responses.
Handles 403 rate limits.
Handles 404 errors.
Handles request timeouts.
Handles malformed JSON payloads.
Saves raw API responses and a parsed summary.

The committed github_response.json contains the GitHub API response captured on 3 December 2026.

➡️ Read API/README.md.

The original API workspace capture is available in Screenshots/original/.

💼 Q4 — Professional Portfolio

Portfolio/ contains career-oriented materials developed as part of the capstone.

📝 Resume
One-page A4 PDF built using ReportLab.
Editable Markdown source.
Python resume generator.
Education, technical skills, four projects, and certifications.
🗺️ Learning Roadmap

A six-semester learning roadmap covering:

Foundations of computer science.
Programming and problem-solving.
Data Science and AI/ML specialisation (Track B).
Monthly learning targets.
Student Marks Predictor project.
Milestone table and industry-readiness goals.
🔗 Professional Profiles
GitHub profile.
LinkedIn profile.
Screenshot evidence available in Screenshots/.

➡️ Read Portfolio/README.md.

⚡ Quick Start
📥 Clone the Repository
bash
git clone https://github.com/18shambhavisingh/DeveloperPortfolio.git

cd DeveloperPortfolio

🏃 Run Each Part

Q2 — Regenerate Bash Script Evidence

bash
cd ShellScripts
./run_all.sh


Q3 — Fetch Fresh GitHub API Data

bash
cd ../API
python fetch_github.py


Q4 — Rebuild the Resume PDF

bash
cd ../Portfolio
python generate_resume.py


Full Capstone Report — Rebuild the PDF

bash
cd ../docs
python generate_report.py

📋 Requirements
Bash 4+
Python 3.8+
ReportLab (only required to regenerate the resume PDF)

The API script uses the Python standard library and does not require additional packages.

🔍 Evidence Index
Evidence	Location
Linux system profile	Linux/system_profile.md
Linux terminal transcript	Linux/commands_output.txt
Bash script source code	ShellScripts/
Script execution logs	ShellScripts/outputs/
Python API script	API/fetch_github.py
Raw API JSON	API/github_response.json, API/repos_response.json
Resume PDF	Portfolio/Shambhavi_Singh_Resume.pdf
Learning roadmap	Portfolio/learning_roadmap.md
Full capstone report	docs/DeveloperPortfolio_Capstone_Report.pdf
Screenshots	Screenshots/
Original lab captures	Screenshots/original/
🧰 Skills Demonstrated
🐧 Operating Systems: Linux navigation, process and resource inspection, file permissions, WSL2.
⚙️ Automation: Bash variables, functions, loops, conditionals, argument parsing, exit codes, cron-friendly design.
🐍 Programming: Python 3, argparse, urllib, JSON, exception handling.
🌿 Version Control: Git commits, GitHub repository structure, Markdown documentation.
🌐 Web/API: REST requests, HTTP headers, JSON parsing, rate-limit handling.
💼 Professional Development: Resume writing, ATS-friendly formatting, learning roadmap, profile optimisation.
💡 Learning Outcomes

Building this portfolio showed me how individual lab skills connect.

Linux provides the environment where scripts run. Bash transforms repeated tasks into automated processes. Python enables communication with external services through HTTP APIs. Git records changes and makes the work reproducible and reviewable.

Creating the resume and learning roadmap also helped me understand how to present technical skills and academic projects in a professional way.

The main challenge was making the evidence reproducible. Instead of simply pasting outputs into a document, I created a runner (ShellScripts/run_all.sh) that regenerates the evidence and an API script that can fetch updated information whenever required.

The most important lesson I learned is to automate the evidence, document the process, and make technical work reproducible. 🔁

🤝 Connect With Me

I welcome opportunities to learn, collaborate, and connect with fellow developers and technology enthusiasts.

🐙 GitHub: @18shambhavisingh
💼 LinkedIn: Shambhavi Singh — View My LinkedIn Profile
📧 Email: 2601060033@krmu.edu.in

⭐ Thank you for visiting my Developer Ecosystem Portfolio!

This repository represents my learning journey, practical implementation, and professional development throughout the CSE103 CS Fundamentals course.

Created by Shambhavi Singh | BCA (Artificial Intelligence & Data Science) | K.R. Mangalam University
