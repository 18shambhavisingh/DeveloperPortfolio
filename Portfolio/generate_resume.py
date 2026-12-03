#!/usr/bin/env python3
"""Build Shambhavi_Singh_Resume.pdf (one page, A4, ATS-friendly text).

The resume content lives in this file so the PDF can be regenerated at any time:

    python generate_resume.py

Only reportlab is required (already available in this environment).
"""

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    HRFlowable,
    ListFlowable,
    ListItem,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

ACCENT = colors.HexColor("#881337")
MUTED = colors.HexColor("#555555")
FONT = "Helvetica"
FONT_BOLD = "Helvetica-Bold"

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "Shambhavi_Singh_Resume.pdf"

# --------------------------------------------------------------------- content
NAME = "Shambhavi Singh"
ROLE = "BCA (AI &amp; Data Science) Student · K.R. Mangalam University"
CONTACT = [
    "Gurugram, Haryana, India",
    "2601060033@krmu.edu.in",
    "github.com/18shambhavisingh",
    "linkedin.com/in/shambhavi-singh-744801430",
]

SUMMARY = (
    "First-year BCA (Artificial Intelligence &amp; Data Science) student at K.R. Mangalam "
    "University with hands-on practice in Python, Linux, Bash scripting, Git/GitHub and "
    "REST API integration. Built and documented a public developer portfolio containing "
    "working automation scripts, real API evidence and a structured six-semester learning "
    "roadmap. Interested in machine learning, data analysis and clean technical documentation."
)

EDUCATION = [
    (
        "Bachelor of Computer Applications (BCA) — Artificial Intelligence &amp; Data Science",
        "K.R. Mangalam University, Gurugram · Roll No. 2601060033",
        "2026 – 2029 (expected)",
    ),
]

SKILLS = [
    ("Languages", "Python, Bash/Shell, SQL (learning)"),
    ("Web", "HTML, CSS, Markdown"),
    ("Data", "pandas, NumPy, Matplotlib (coursework)"),
    ("Tools", "Git, GitHub, VS Code, Linux (Ubuntu / WSL2), Jupyter"),
    ("Practices", "REST API consumption, shell automation, pytest, technical writing"),
]

PROJECTS = [
    (
        "DeveloperPortfolio — CS Fundamentals Capstone",
        "Python, Bash, Linux, Git/GitHub",
        "Dec 2026",
        [
            "Published a public GitHub repository documenting Linux system investigation, "
            "four Bash automation scripts with committed run logs, and a Python client for "
            "the GitHub REST API.",
            "Wrote a reproducible test harness, API error handling for 403/404/timeouts, "
            "and Markdown documentation for every deliverable.",
        ],
    ),
    (
        "Track Up — Productivity Management System",
        "Python, pandas, Matplotlib, pytest",
        "Dec 2026",
        [
            "Menu-driven task manager with validated JSON storage, atomic writes and "
            "automatic backup recovery.",
            "Analysed a 140-task dataset into seven metrics and eight labelled charts; "
            "covered the codebase with 110 automated tests.",
        ],
    ),
    (
        "CampusMart — Retail Analytics Capstone",
        "Python, pandas, HTML",
        "Nov 2026",
        [
            "Generated and analysed a synthetic retail dataset, applied feature engineering "
            "and presented the findings with charts.",
        ],
    ),
    (
        "Portfolio Website",
        "HTML, CSS, GitHub Pages",
        "Nov 2026",
        [
            "Designed a responsive single-page portfolio with project cards and a skills "
            "table, deployed free through GitHub Pages.",
        ],
    ),
]

CERTIFICATIONS = [
    "HackerRank Python (Basic) — in progress, expected December 2026.",
    "CSE103 CS Fundamentals Lab — Linux, Bash, Git/GitHub, REST APIs and developer "
    "portfolio (current semester).",
    "Self-study: 30+ HackerRank problems, freeCodeCamp HTML/CSS labs.",
]

ADDITIONAL = [
    "Designed a six-semester learning roadmap with Track B (Data Science &amp; AI/ML) "
    "specialisation, monthly targets and a Student Marks Predictor project.",
    "Practise Git workflows daily and document every lab with screenshots and Markdown.",
]

# ----------------------------------------------------------------------- styles
styles = getSampleStyleSheet()

name_style = ParagraphStyle(
    "Name", fontName=FONT_BOLD, fontSize=21, leading=24, textColor=ACCENT,
    spaceAfter=1,
)
role_style = ParagraphStyle(
    "Role", fontName=FONT, fontSize=9.6, leading=12, textColor=MUTED,
)
contact_style = ParagraphStyle(
    "Contact", fontName=FONT, fontSize=8.4, leading=11, textColor=MUTED,
    alignment=TA_RIGHT,
)
section_style = ParagraphStyle(
    "Section", fontName=FONT_BOLD, fontSize=9.8, leading=12, textColor=ACCENT,
    spaceBefore=9, spaceAfter=1,
)
body_style = ParagraphStyle(
    "Body", fontName=FONT, fontSize=8.6, leading=11.4, alignment=TA_LEFT,
)
entry_title = ParagraphStyle(
    "EntryTitle", fontName=FONT_BOLD, fontSize=9.0, leading=11.2,
)
entry_meta = ParagraphStyle(
    "EntryMeta", fontName=FONT, fontSize=8.4, leading=11, textColor=MUTED,
)
entry_date = ParagraphStyle(
    "EntryDate", fontName=FONT, fontSize=8.4, leading=11, textColor=MUTED,
    alignment=TA_RIGHT,
)
bullet_style = ParagraphStyle(
    "Bullet", fontName=FONT, fontSize=8.5, leading=11.0,
    leftIndent=10, bulletIndent=1, spaceAfter=0.5,
)
label_style = ParagraphStyle(
    "Label", fontName=FONT_BOLD, fontSize=8.5, leading=11.2,
)
value_style = ParagraphStyle(
    "Value", fontName=FONT, fontSize=8.5, leading=11.2,
)


def section(title: str) -> list:
    return [
        Paragraph(title.upper(), section_style),
        HRFlowable(width="100%", thickness=0.6, color=ACCENT, spaceAfter=3),
    ]


def bullets(items: list[str]) -> ListFlowable:
    return ListFlowable(
        [ListItem(Paragraph(item, bullet_style), leftIndent=10, value="•") for item in items],
        bulletType="bullet",
        start="•",
        leftIndent=10,
        bulletFontSize=7,
        bulletColor=ACCENT,
    )


def build() -> None:
    doc = SimpleDocTemplate(
        str(OUTPUT),
        pagesize=A4,
        leftMargin=15 * mm,
        rightMargin=15 * mm,
        topMargin=13 * mm,
        bottomMargin=12 * mm,
        title="Shambhavi Singh — Resume",
        author=NAME,
        subject="BCA (AI & Data Science) student resume",
    )

    story = []

    header = Table(
        [
            [
                [
                    Paragraph(NAME, name_style),
                    Paragraph(ROLE, role_style),
                ],
                [Paragraph(line, contact_style) for line in CONTACT],
            ]
        ],
        colWidths=[108 * mm, 72 * mm],
    )
    header.setStyle(
        TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 0),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
            ]
        )
    )
    story.append(header)
    story.append(Spacer(1, 4))
    story.append(HRFlowable(width="100%", thickness=1.4, color=ACCENT, spaceAfter=2))

    story.extend(section("Profile"))
    story.append(Paragraph(SUMMARY, body_style))

    story.extend(section("Education"))
    for degree, institute, dates in EDUCATION:
        row = Table(
            [
                [
                    [Paragraph(degree, entry_title), Paragraph(institute, entry_meta)],
                    Paragraph(dates, entry_date),
                ]
            ],
            colWidths=[140 * mm, 40 * mm],
        )
        row.setStyle(
            TableStyle(
                [
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("LEFTPADDING", (0, 0), (-1, -1), 0),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                    ("TOPPADDING", (0, 0), (-1, -1), 0),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
                ]
            )
        )
        story.append(row)

    story.extend(section("Technical Skills"))
    skill_rows = [
        [Paragraph(label, label_style), Paragraph(value, value_style)]
        for label, value in SKILLS
    ]
    skill_table = Table(skill_rows, colWidths=[26 * mm, 154 * mm])
    skill_table.setStyle(
        TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 0.6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 0.6),
            ]
        )
    )
    story.append(skill_table)

    story.extend(section("Projects"))
    for title, tech, date, points in PROJECTS:
        head = Table(
            [
                [
                    Paragraph(f"<b>{title}</b>", entry_title),
                    Paragraph(f"{tech} · {date}", entry_date),
                ]
            ],
            colWidths=[118 * mm, 62 * mm],
        )
        head.setStyle(
            TableStyle(
                [
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("LEFTPADDING", (0, 0), (-1, -1), 0),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                    ("TOPPADDING", (0, 0), (-1, -1), 2),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
                ]
            )
        )
        story.append(head)
        story.append(bullets(points))

    story.extend(section("Certifications &amp; Coursework"))
    story.append(bullets(CERTIFICATIONS))

    story.extend(section("Additional"))
    story.append(bullets(ADDITIONAL))

    doc.build(story)
    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    build()
