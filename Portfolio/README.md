# Q4 — Professional Portfolio (CO4)

The career-facing part of the capstone: a one-page resume, a six-semester learning
roadmap, and links to the professional profiles that back them up.

## Files

| File | Purpose |
| --- | --- |
| [`Shambhavi_Singh_Resume.pdf`](Shambhavi_Singh_Resume.pdf) | Final one-page A4 resume |
| [`resume_source.md`](resume_source.md) | Editable Markdown copy of the resume content |
| [`generate_resume.py`](generate_resume.py) | ReportLab script that rebuilds the PDF from the content in code |
| [`learning_roadmap.md`](learning_roadmap.md) | Six-semester roadmap with specialisation, monthly targets and milestones |

## Resume

[`Shambhavi_Singh_Resume.pdf`](Shambhavi_Singh_Resume.pdf) is a single page covering
profile summary, education, technical skills, four projects, certifications and
additional activities. It is generated with ReportLab so the layout is consistent and can
be rebuilt after any edit:

```bash
cd Portfolio
python generate_resume.py
```

Design choices:

- **One page, A4** — the standard length for an early-career applicant.
- **Selectable text, no tables for content** — applicant tracking systems (ATS) can parse
  the wording correctly.
- **No phone number** — this repository is public; email, GitHub and LinkedIn are enough
  for a recruiter to make contact.
- **Project evidence** — each project lists the technologies used and the concrete result.

## Learning roadmap

[`learning_roadmap.md`](learning_roadmap.md) covers:

- starting self-ratings for Python, Linux/Bash, Git, DSA, databases and web development;
- **Track B — Data Science & AI/ML** as the Semester 5 specialisation, with the reason for
  choosing it;
- semester-wise subjects, skills, projects, certifications and practice platforms;
- three concrete monthly targets for the current semester;
- the **Student Marks Predictor** personal project;
- a milestone table summarising all six semesters.

Two items are intentionally left for the student to confirm against the official scheme:
the exact Semester 5–6 subject titles and the name of the faculty mentor. Both are marked
in the roadmap.

## GitHub profile

- Profile: <https://github.com/18shambhavisingh>
- Bio: BCA AI & DS Student | K.R. Mangalam University | Python | HTML | CSS | Git | GitHub
- Company: K.R. Mangalam University
- Location: Gurugram, Haryana
- Evidence: [`../Screenshots/github_profile.png`](../Screenshots/github_profile.png)

## LinkedIn profile

- Profile: <https://www.linkedin.com/in/shambhavi-singh-744801430>
- Headline: *Shambhavi Singh | BCA Artificial Intelligence & Data Science Student at
  K.R. Mangalam University | Python | HTML & CSS | Linux | Git/GitHub*
- Education: K.R. Mangalam University — BCA (AI & DS), 2026–2029
- Skills listed: Python, HTML, CSS, Linux, Bash/Shell Scripting, NumPy, Git, GitHub,
  VS Code, Markdown

**Screenshot:** save it as `Screenshots/linkedin_profile.png` before submission — see
[`../Screenshots/README.md`](../Screenshots/README.md) for the two-step instruction.

## Evidence checklist

| Item | Status |
| --- | --- |
| Resume PDF committed | ✅ Done |
| Resume source and generator committed | ✅ Done |
| Six-semester roadmap committed | ✅ Done |
| GitHub profile URL and screenshot | ✅ Done |
| LinkedIn profile URL | ✅ Done |
| LinkedIn profile screenshot | ⬜ To add before submission |
