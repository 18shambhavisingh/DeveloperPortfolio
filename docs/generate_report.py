#!/usr/bin/env python3
"""Build docs/DeveloperPortfolio_Capstone_Report.pdf.

The report is assembled from the real artefacts in this repository:

    python docs/generate_report.py

Regenerate it after changing any section so the PDF stays in sync.
"""

from __future__ import annotations

import json
from html import escape
from pathlib import Path

from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    HRFlowable,
    Image,
    KeepTogether,
    NextPageTemplate,
    PageBreak,
    PageTemplate,
    Paragraph,
    Preformatted,
    Spacer,
    Table,
    TableStyle,
)
from reportlab.platypus.tableofcontents import TableOfContents

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "docs" / "DeveloperPortfolio_Capstone_Report.pdf"

INK = colors.HexColor("#111111")
ACCENT = INK
ACCENT_LIGHT = colors.HexColor("#F3F3F3")
MUTED = colors.HexColor("#5B5B5B")
RULE = colors.HexColor("#C9C9C9")

PAGE_WIDTH, PAGE_HEIGHT = A4
MARGIN_X = 16 * mm
MARGIN_TOP = 17 * mm
MARGIN_BOTTOM = 18 * mm
TEXT_WIDTH = PAGE_WIDTH - 2 * MARGIN_X

NAME = "Shambhavi Singh"
ROLL = "2601060033"
UNIVERSITY = "K.R. Mangalam University, Gurugram"
COURSE = "BCA (Artificial Intelligence & Data Science) · Section C"
REPO = "https://github.com/18shambhavisingh/DeveloperPortfolio"
LINKEDIN = "https://www.linkedin.com/in/shambhavi-singh-744801430"
GITHUB = "https://github.com/18shambhavisingh"


# --------------------------------------------------------------------- styles
def style(name, **kwargs):
    base = dict(fontName="Helvetica", fontSize=9.4, leading=13.2, textColor=colors.HexColor("#222222"))
    base.update(kwargs)
    return ParagraphStyle(name, **base)


S = {
    "body": style("Body", alignment=TA_LEFT, spaceAfter=5),
    "lead": style("Lead", fontSize=10.2, leading=14.6, textColor=colors.HexColor("#3A3A3A"), spaceAfter=8),
    "h1": style("H1", fontName="Helvetica-Bold", fontSize=19, leading=22, textColor=ACCENT, spaceBefore=4, spaceAfter=2),
    "h2": style("H2", fontName="Helvetica-Bold", fontSize=12, leading=15, textColor=ACCENT, spaceBefore=12, spaceAfter=3),
    "h3": style("H3", fontName="Helvetica-Bold", fontSize=9.8, leading=12.5, textColor=colors.HexColor("#333333"), spaceBefore=8, spaceAfter=2),
    "caption": style("Caption", fontSize=7.6, leading=9.6, textColor=MUTED, alignment=TA_CENTER),
    "table": style("Table", fontSize=8.4, leading=10.6),
    "table_head": style("TableHead", fontName="Helvetica-Bold", fontSize=8.2, leading=10.4, textColor=INK),
    "bullet": style("Bullet", fontSize=9.3, leading=12.8, leftIndent=11, bulletIndent=1, spaceAfter=2),
    "cover_label": style("CoverLabel", fontName="Helvetica-Bold", fontSize=9, leading=11, textColor=ACCENT),
    "cover_title": style("CoverTitle", fontName="Helvetica-Bold", fontSize=34, leading=38, textColor=ACCENT),
    "cover_sub": style("CoverSub", fontName="Helvetica", fontSize=15, leading=19, textColor=colors.HexColor("#3A3A3A")),
    "cover_meta": style("CoverMeta", fontSize=9.2, leading=12.4),
    "toc_title": style("TOCTitle", fontName="Helvetica-Bold", fontSize=19, leading=22, textColor=ACCENT, spaceAfter=10),
}


# ------------------------------------------------------------------- document
class ReportDoc(BaseDocTemplate):
    """Doc template that feeds headings into a TableOfContents."""

    def __init__(self, filename, **kwargs):
        super().__init__(filename, **kwargs)
        frame = Frame(
            MARGIN_X,
            MARGIN_BOTTOM,
            TEXT_WIDTH,
            PAGE_HEIGHT - MARGIN_TOP - MARGIN_BOTTOM,
            id="body",
            leftPadding=0,
            rightPadding=0,
            topPadding=0,
            bottomPadding=0,
        )
        self.addPageTemplates(
            [
                PageTemplate(id="cover", frames=[frame], onPage=self.cover_page),
                PageTemplate(id="body", frames=[frame], onPage=self.body_page),
            ]
        )
        self._toc_seen = 0

    def cover_page(self, canvas, doc):
        canvas.saveState()
        canvas.setStrokeColor(INK)
        canvas.setLineWidth(1.2)
        canvas.line(MARGIN_X, PAGE_HEIGHT - 12 * mm, PAGE_WIDTH - MARGIN_X, PAGE_HEIGHT - 12 * mm)
        canvas.restoreState()

    def body_page(self, canvas, doc):
        canvas.saveState()
        canvas.setFont("Helvetica", 7.4)
        canvas.setFillColor(MUTED)
        canvas.drawString(MARGIN_X, 10 * mm, f"{NAME} · {ROLL} · DeveloperPortfolio")
        canvas.drawRightString(PAGE_WIDTH - MARGIN_X, 10 * mm, f"Page {doc.page}")
        canvas.setStrokeColor(RULE)
        canvas.setLineWidth(0.5)
        canvas.line(MARGIN_X, 13 * mm, PAGE_WIDTH - MARGIN_X, 13 * mm)
        canvas.restoreState()

    def afterFlowable(self, flowable):
        if not isinstance(flowable, Paragraph):
            return
        name = flowable.style.name
        if name not in ("H1", "H2"):
            return
        text = flowable.getPlainText()
        level = 0 if name == "H1" else 1
        self.notify("TOCEntry", (level, text, self.page))


# --------------------------------------------------------------------- helpers
def rule(space_before=2, space_after=6, color=ACCENT, thickness=0.9):
    return HRFlowable(
        width="100%",
        thickness=thickness,
        color=color,
        spaceBefore=space_before,
        spaceAfter=space_after,
    )


def bullets(items):
    return [
        Paragraph(f"•&nbsp;&nbsp;{escape(item)}", S["bullet"])
        for item in items
    ]


def data_table(rows, col_widths, header=True, zebra=True):
    body = []
    for r_index, row in enumerate(rows):
        cells = []
        for cell in row:
            if isinstance(cell, str):
                cells.append(Paragraph(escape(cell), S["table_head"] if header and r_index == 0 else S["table"]))
            else:
                cells.append(cell)
        body.append(cells)

    table = Table(body, colWidths=col_widths, repeatRows=1 if header else 0)
    commands = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LINEBELOW", (0, 0), (-1, -1), 0.35, RULE),
    ]
    if header:
        commands += [
            ("BACKGROUND", (0, 0), (-1, 0), ACCENT_LIGHT),
            ("LINEBELOW", (0, 0), (-1, 0), 0.8, INK),
        ]
    table.setStyle(TableStyle(commands))
    return table


def code_box(text, font_size=6.9, leading=8.4, max_lines=None):
    lines = text.rstrip("\n").splitlines()
    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines] + ["..."]
    code_style = ParagraphStyle(
        "Code",
        fontName="Courier",
        fontSize=font_size,
        leading=leading,
        textColor=colors.HexColor("#1F1F1F"),
    )
    box = Table([[Preformatted("\n".join(lines), code_style)]], colWidths=[TEXT_WIDTH])
    box.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F7F7F8")),
                ("BOX", (0, 0), (-1, -1), 0.4, colors.HexColor("#DCDCDC")),
                ("LEFTPADDING", (0, 0), (-1, -1), 7),
                ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )
    return box


def figure(path, width_mm, caption):
    with PILImage.open(path) as im:
        w, h = im.size
    width = width_mm * mm
    return [
        Image(str(path), width=width, height=width * h / w),
        Spacer(1, 2),
        Paragraph(escape(caption), S["caption"]),
    ]


def two_up(left, right):
    """Place two (image, caption) blocks side by side."""
    table = Table([[left[0], right[0]], [left[2], right[2]]], colWidths=[TEXT_WIDTH / 2 - 3 * mm] * 2)
    table.setStyle(
        TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                ("LEFTPADDING", (0, 0), (-1, -1), 1),
                ("RIGHTPADDING", (0, 0), (-1, -1), 1),
                ("TOPPADDING", (0, 0), (-1, -1), 1),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ]
        )
    )
    return table


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


# ---------------------------------------------------------------------- pages
def cover_story():
    story = [
        Spacer(1, 22 * mm),
        Paragraph("CSE103 · CS FUNDAMENTALS LAB", S["cover_label"]),
        Spacer(1, 5),
        Paragraph("Developer Ecosystem<br/>Portfolio", S["cover_title"]),
        Spacer(1, 3),
        Paragraph("Capstone Report", S["cover_sub"]),
        Spacer(1, 6),
        rule(space_before=2, space_after=8, color=INK, thickness=0.8),
        Paragraph(
            "Linux &nbsp;·&nbsp; Bash automation &nbsp;·&nbsp; REST APIs &nbsp;·&nbsp; "
            "Git/GitHub &nbsp;·&nbsp; Professional portfolio &nbsp;·&nbsp; Portfolio website",
            S["lead"],
        ),
        Spacer(1, 14),
    ]

    meta = [
        ["Student", NAME],
        ["Roll number", ROLL],
        ["Course", COURSE],
        ["University", UNIVERSITY],
        ["Repository", REPO],
        ["Submitted", "3 December 2026"],
    ]
    meta_rows = [
        [Paragraph(f"<b>{escape(k)}</b>", S["cover_meta"]), Paragraph(escape(v), S["cover_meta"])]
        for k, v in meta
    ]
    meta_table = Table(meta_rows, colWidths=[32 * mm, TEXT_WIDTH - 32 * mm])
    meta_table.setStyle(
        TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 2),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
                ("LINEBELOW", (0, 0), (-1, -1), 0.3, RULE),
            ]
        )
    )
    story.append(meta_table)
    story.append(Spacer(1, 12))
    story.append(
        Paragraph(
            "All terminal, script and API evidence in this report was produced on "
            "Ubuntu 26.04.1 LTS running on WSL2.",
            S["caption"],
        )
    )
    story.append(NextPageTemplate("body"))
    story.append(PageBreak())
    return story


def contents_story():
    toc = TableOfContents()
    toc.levelStyles = [
        ParagraphStyle("TOC0", fontName="Helvetica-Bold", fontSize=10, leading=16, textColor=colors.HexColor("#222222")),
        ParagraphStyle("TOC1", fontName="Helvetica", fontSize=9, leading=13.5, leftIndent=14, textColor=MUTED),
    ]
    toc.dotsMinLevel = 0
    return [Paragraph("Contents", S["toc_title"]), rule(), toc, PageBreak()]


def overview_story():
    story = [
        Paragraph("1 &nbsp; Overview", S["h1"]),
        rule(),
        Paragraph(
            "This report documents a beginner developer ecosystem portfolio built across four "
            "course outcomes. Each section pairs a short explanation with evidence produced on "
            "the actual machine: a Linux command transcript, four executable Bash scripts with "
            "their run logs, a Python client that consumes the GitHub REST API, and the "
            "professional material that presents the work to employers.",
            S["lead"],
        ),
        Paragraph(
            "The guiding principle was reproducibility. Instead of pasting screenshots into a "
            "document, each artefact is generated by a command that can be run again: "
            "<font face='Courier'>ShellScripts/run_all.sh</font> rewrites the script evidence, "
            "<font face='Courier'>API/fetch_github.py</font> fetches fresh JSON, and this report "
            "is rebuilt with <font face='Courier'>docs/generate_report.py</font>. A single-file "
            "site, <font face='Courier'>index.html</font>, presents the same work as a public "
            "portfolio page without a build step.",
            S["body"],
        ),
        Spacer(1, 4),
        Paragraph("Course outcome coverage", S["h2"]),
        data_table(
            [
                ["Question", "CO", "Section", "Evidence produced"],
                ["Q1", "CO1", "Linux", "System profile, 20+ command transcript, 5 terminal screenshots"],
                ["Q2", "CO2", "ShellScripts", "4 Bash tools, a runner and 4 real execution logs"],
                ["Q3", "CO3", "API", "Python client, raw GitHub JSON, parsed summary"],
                ["Q4", "CO4", "Portfolio", "Resume PDF, 6-semester roadmap, profile evidence"],
            ],
            [18 * mm, 14 * mm, 28 * mm, TEXT_WIDTH - 60 * mm],
        ),
        Spacer(1, 6),
        Paragraph("Environment used for all evidence", S["h2"]),
        data_table(
            [
                ["Component", "Version / detail"],
                ["Operating system", "Ubuntu 26.04.1 LTS (Resolute Raccoon) on WSL2"],
                ["Kernel", "6.18.58.1-microsoft-standard-WSL2"],
                ["Shell", "GNU Bash 5.3.9"],
                ["Python", "3.12.10"],
                ["Hardware", "Intel Core 7 240H · 16 logical CPUs · 7.6 GiB RAM · 1007 GB root disk"],
                ["User", "shambhavi_18 (standard, non-root)"],
            ],
            [42 * mm, TEXT_WIDTH - 42 * mm],
        ),
        PageBreak(),
    ]
    return story


def linux_story():
    commands = read(ROOT / "Linux" / "commands_output.txt")
    story = [
        Paragraph("2 &nbsp; Q1 — Linux Commands &amp; Documentation (CO1)", S["h1"]),
        rule(),
        Paragraph(
            "The first outcome is fluency with the Linux command line: inspecting a system, "
            "navigating the filesystem, manipulating files and understanding permissions. All "
            "output in this section was captured from a real Ubuntu session running on WSL2.",
            S["lead"],
        ),
        Paragraph("2.1 &nbsp; System profile", S["h2"]),
        data_table(
            [
                ["Attribute", "Value"],
                ["Distribution", "Ubuntu 26.04.1 LTS (Resolute Raccoon)"],
                ["Kernel", "6.18.58.1-microsoft-standard-WSL2"],
                ["Architecture", "x86_64"],
                ["Processor", "Intel Core 7 240H — 8 cores, 2 threads per core, 16 logical CPUs"],
                ["Memory", "7.6 GiB RAM, 2.0 GiB swap"],
                ["Root filesystem", "/dev/sdd — 1007 GB total, 1.6 GB used (1%)"],
                ["User", "shambhavi_18 — standard user, sudo required for admin tasks"],
                ["Hostname", "DESKTOP-JG1MNQ0"],
            ],
            [42 * mm, TEXT_WIDTH - 42 * mm],
        ),
        Spacer(1, 6),
        Paragraph("2.2 &nbsp; Binary conversions", S["h2"]),
        Paragraph(
            "Computers store every value as bits. Converting between decimal and binary by "
            "place value makes the representation concrete:",
            S["body"],
        ),
        data_table(
            [
                ["Conversion", "Working", "Result"],
                ["75 (decimal → binary)", "64 + 8 + 2 + 1 = 2⁶ + 2³ + 2¹ + 2⁰", "1001011"],
                ["110101 (binary → decimal)", "32 + 16 + 4 + 1", "53"],
            ],
            [48 * mm, TEXT_WIDTH - 78 * mm, 30 * mm],
        ),
        Paragraph(
            "Electronic circuits are most reliable with two states — on (1) and off (0). A "
            "two-state design is cheap, noise-resistant and easy to build from transistors, so "
            "text (ASCII/UTF-8), images (RGB bytes) and machine instructions are all encoded as "
            "patterns of bits.",
            S["body"],
        ),
        Paragraph("2.3 &nbsp; Commands practised", S["h2"]),
        data_table(
            [
                ["Command", "Purpose"],
                ["pwd / whoami / hostname", "Identify the working directory, user and machine"],
                ["uname -a / head /etc/os-release", "Inspect kernel, architecture and distribution"],
                ["lscpu / free -h / df -h / uptime", "Report CPU, memory, disk and load"],
                ["ls -la / ps aux", "List hidden files with permissions; list processes"],
                ["mkdir -p / touch / cp / mv", "Create, copy and rename files and directories"],
                ["grep -n / find / wc -l / du -sh", "Search, locate and measure files"],
                ["chmod 640 / rm -rf", "Change permissions; remove a demo directory safely"],
            ],
            [58 * mm, TEXT_WIDTH - 58 * mm],
        ),
        Paragraph("2.4 &nbsp; Terminal transcript (excerpt)", S["h2"]),
        code_box(commands, max_lines=34),
        Paragraph(
            "The complete 20-command transcript is committed as <font face='Courier'>Linux/commands_output.txt</font>.",
            S["caption"],
        ),
        PageBreak(),
        Paragraph("2.5 &nbsp; Visual evidence", S["h2"]),
        Paragraph(
            "Screenshots captured during the same session. They show the system information "
            "commands and the file-permission exercise in the Ubuntu terminal.",
            S["body"],
        ),
        Spacer(1, 2),
        two_up(
            figure(ROOT / "Screenshots" / "linux_system_info_01.png", 84, "Figure 1 — System information (1)"),
            figure(ROOT / "Screenshots" / "linux_system_info_02.png", 84, "Figure 2 — System information (2)"),
        ),
        Spacer(1, 4),
        two_up(
            figure(ROOT / "Screenshots" / "linux_commands_01.png", 84, "Figure 3 — File operations and permissions"),
            figure(ROOT / "Screenshots" / "linux_commands_02.png", 84, "Figure 4 — Process, disk and memory checks"),
        ),
        Spacer(1, 4),
        *figure(ROOT / "Screenshots" / "linux_system_info_03.png", 100, "Figure 5 — Additional system and user details"),
        PageBreak(),
    ]
    return story


def shell_story():
    outputs = ROOT / "ShellScripts" / "outputs"
    script_02 = read(ROOT / "ShellScripts" / "02_file_organizer.sh")
    story = [
        Paragraph("3 &nbsp; Q2 — Bash Automation Scripts (CO2)", S["h1"]),
        rule(),
        Paragraph(
            "Four independent tools demonstrate variables, functions, conditionals, loops, "
            "argument handling and exit codes. Every script was executed on Bash 5.3.9 and the "
            "console output is committed alongside the source.",
            S["lead"],
        ),
        Paragraph("3.1 &nbsp; Script catalogue", S["h2"]),
        data_table(
            [
                ["Script", "Purpose", "Shell concepts"],
                ["01_system_info.sh", "Formatted system report", "Variables, command substitution, printf, awk"],
                ["02_file_organizer.sh", "Sort files by extension with --dry-run", "case, while read, associative arrays, NUL-safe names"],
                ["03_backup.sh", "Timestamped tar.gz backup with retention", "date, tar, du, array slicing"],
                ["04_disk_monitor.sh", "Disk threshold check with logging", "df parsing, comparisons, exit codes"],
                ["run_all.sh", "Reproduce all evidence in /tmp", "Functions, tee, trap cleanup"],
            ],
            [38 * mm, 58 * mm, TEXT_WIDTH - 96 * mm],
        ),
        Spacer(1, 6),
        Paragraph("3.2 &nbsp; File organizer — the classification logic", S["h2"]),
        Paragraph(
            "The organizer reads each file name safely, lowercases the extension and routes it "
            "to a folder. The excerpt below shows the two <font face='Courier'>case</font> "
            "statements and the move:",
            S["body"],
        ),
        code_box("\n".join(script_02.splitlines()[35:59]), font_size=6.6, leading=7.9),
        Spacer(1, 4),
        Paragraph("Real execution (excerpt)", S["h3"]),
        code_box(read(outputs / "02_file_organizer_output.txt"), max_lines=22),
        Paragraph(
            "Full log: <font face='Courier'>ShellScripts/outputs/02_file_organizer_output.txt</font>",
            S["caption"],
        ),
        PageBreak(),
        Paragraph("3.3 &nbsp; Backup retention", S["h2"]),
        Paragraph(
            "The backup script archives a folder as <font face='Courier'>backup_&lt;name&gt;_&lt;timestamp&gt;.tar.gz</font> "
            "and then deletes everything older than the newest N archives. Running it four times "
            "with <font face='Courier'>keep=3</font> shows the cleanup in action:",
            S["body"],
        ),
        code_box(read(outputs / "03_backup_output.txt")),
        PageBreak(),
        Paragraph("3.4 &nbsp; Disk monitor and exit codes", S["h2"]),
        Paragraph(
            "The monitor is designed for cron or CI: it prints a timestamped line, appends it to "
            "a log, and reports through its exit status. The evidence runs it once below the "
            "threshold and once deliberately above it.",
            S["body"],
        ),
        code_box(read(outputs / "04_disk_monitor_output.txt")),
        Spacer(1, 4),
        data_table(
            [
                ["Exit code", "Meaning", "Typical use"],
                ["0", "Usage below threshold", "Continue normally"],
                ["1", "Usage at or above threshold", "Raise an alert in cron/CI"],
                ["2", "Invalid argument or missing path", "Stop and fix the invocation"],
            ],
            [22 * mm, 62 * mm, TEXT_WIDTH - 84 * mm],
        ),
        Spacer(1, 6),
        Paragraph("3.5 &nbsp; System report output", S["h2"]),
        code_box(read(outputs / "01_system_info_output.txt")),
        Paragraph(
            "Reproduce all four logs with <font face='Courier'>cd ShellScripts &amp;&amp; ./run_all.sh</font>. "
            "The runner uses <font face='Courier'>mktemp -d</font> and a <font face='Courier'>trap</font> "
            "so it never touches real folders.",
            S["body"],
        ),
        PageBreak(),
    ]
    return story


def api_story():
    summary = read(ROOT / "API" / "api_summary.txt")
    with open(ROOT / "API" / "github_response.json", encoding="utf-8") as handle:
        user = json.load(handle)
    subset = {
        key: user.get(key)
        for key in ("login", "name", "bio", "company", "location", "public_repos", "followers", "following", "html_url")
    }
    json_excerpt = json.dumps(subset, indent=2, ensure_ascii=False)

    story = [
        Paragraph("4 &nbsp; Q3 — API Interaction with Python (CO3)", S["h1"]),
        rule(),
        Paragraph(
            "This section shows the complete HTTP request/response cycle in Python: build a "
            "request with headers, send it, decode JSON, handle failures, and persist the raw "
            "response together with a readable summary. The script uses only the standard "
            "library, so it runs without installing packages.",
            S["lead"],
        ),
        Paragraph("4.1 &nbsp; Endpoints", S["h2"]),
        data_table(
            [
                ["Method", "Endpoint", "Purpose"],
                ["GET", "/users/18shambhavisingh", "Profile: name, bio, company, location, counts"],
                ["GET", "/users/18shambhavisingh/repos", "Public repositories, languages and timestamps"],
            ],
            [18 * mm, 74 * mm, TEXT_WIDTH - 92 * mm],
        ),
        Spacer(1, 6),
        Paragraph("4.2 &nbsp; Request and response cycle", S["h2"]),
    ]
    story += bullets(
        [
            "Build: urllib.request.Request sets the URL, a User-Agent (required by GitHub) and an Accept header for JSON.",
            "Send: urlopen() performs the GET with a 15-second timeout.",
            "Decode: response.read().decode('utf-8') then json.loads() produce Python dicts and lists.",
            "Process: .get() reads fields safely, so a missing key does not crash the script.",
            "Persist: json.dumps(..., indent=2) writes readable raw JSON; a second function writes the summary.",
        ]
    )
    story += [
        Spacer(1, 4),
        Paragraph("4.3 &nbsp; Error handling", S["h2"]),
        data_table(
            [
                ["Failure", "Handling"],
                ["Network unreachable", "Catch URLError, print the reason"],
                ["Request too slow", "15-second timeout with a clear message"],
                ["Unknown user", "HTTP 404 → 'resource not found'"],
                ["Rate limit", "HTTP 403 → report X-RateLimit-Remaining and reset time"],
                ["Invalid JSON", "Catch JSONDecodeError"],
                ["Unexpected shape", "Verify the user endpoint is an object and repos is a list"],
            ],
            [44 * mm, TEXT_WIDTH - 44 * mm],
        ),
        Paragraph("4.4 &nbsp; Real output", S["h2"]),
        code_box(summary, font_size=6.8, leading=8.2),
        PageBreak(),
        Paragraph("4.5 &nbsp; Raw JSON excerpt", S["h2"]),
        Paragraph(
            "The committed <font face='Courier'>github_response.json</font> is the unedited "
            "response body. A few fields are shown here:",
            S["body"],
        ),
        code_box(json_excerpt, font_size=7.0, leading=8.6),
        Spacer(1, 5),
        Paragraph(
            "Unauthenticated GitHub requests are limited to 60 per hour per IP address. The "
            "script detects the limit and explains how to recover instead of failing with a "
            "stack trace — the same pattern used by production API clients.",
            S["body"],
        ),
        PageBreak(),
    ]
    return story


def portfolio_story():
    story = [
        Paragraph("5 &nbsp; Q4 — Professional Portfolio (CO4)", S["h1"]),
        rule(),
        Paragraph(
            "The final outcome turns the technical work into a professional profile: a one-page "
            "resume, a six-semester learning roadmap, and the GitHub and LinkedIn presence that "
            "recruiters will actually see.",
            S["lead"],
        ),
        Paragraph("5.1 &nbsp; Resume", S["h2"]),
        Paragraph(
            "The resume is a single A4 page generated with ReportLab from "
            "<font face='Courier'>Portfolio/generate_resume.py</font>. It is selectable text "
            "rather than an image, so applicant tracking systems can read it. The phone number "
            "is intentionally omitted because the repository is public; email, GitHub and "
            "LinkedIn provide contact.",
            S["body"],
        ),
        data_table(
            [
                ["Section", "Content"],
                ["Profile", "First-year BCA (AI &amp; DS) student; Python, Linux, Bash, Git and API practice"],
                ["Education", "BCA (AI &amp; Data Science), K.R. Mangalam University, 2026–2029"],
                ["Skills", "Python, Bash, SQL (learning), HTML, CSS, pandas, NumPy, Git, Linux, VS Code"],
                ["Projects", "DeveloperPortfolio, Track Up, CampusMart, Portfolio website"],
                ["Certifications", "HackerRank Python (Basic) in progress; CSE103 coursework"],
                ["Additional", "Six-semester roadmap; daily Git practice and documented labs"],
            ],
            [34 * mm, TEXT_WIDTH - 34 * mm],
        ),
        Paragraph("5.2 &nbsp; Learning roadmap", S["h2"]),
        Paragraph(
            "The roadmap starts from an honest self-assessment and moves through six semesters to "
            "industry readiness. The chosen specialisation is <b>Track B — Data Science &amp; "
            "AI/ML</b>, matching the degree and the Student Marks Predictor project.",
            S["body"],
        ),
        data_table(
            [
                ["Semester", "Theme", "Key deliverable", "Certification target"],
                ["1", "Foundations", "DeveloperPortfolio, GitHub profile, Linux/Bash/API evidence", "HackerRank Python (Basic)"],
                ["2", "Core CS", "DSA repository with 5 structures", "NPTEL Python (if offered)"],
                ["3", "Intermediate", "Student Record Management System", "Google IT Support (audit)"],
                ["4", "Intermediate+", "Sales Data Dashboard", "AWS Cloud Practitioner"],
                ["5", "Specialisation", "2 domain projects + Kaggle notebook", "TensorFlow Developer"],
                ["6", "Industry ready", "Deployed capstone + placement portfolio", "Role-specific certificate"],
            ],
            [18 * mm, 26 * mm, 78 * mm, TEXT_WIDTH - 122 * mm],
        ),
        Spacer(1, 5),
        Paragraph("Starting self-ratings (1 = none, 4 = advanced)", S["h3"]),
        data_table(
            [
                ["Python", "Linux/Bash", "Git/GitHub", "DSA", "Databases", "Web development"],
                ["2", "2", "2", "1", "1", "1"],
            ],
            [TEXT_WIDTH / 6] * 6,
            header=True,
        ),
        PageBreak(),
        Paragraph("5.3 &nbsp; GitHub profile", S["h2"]),
        Paragraph(
            "The public GitHub profile is the technical shop window: a bio naming the university "
            "and skills, a profile README, and the four repositories built this semester.",
            S["body"],
        ),
        Spacer(1, 2),
    ]
    story += figure(ROOT / "Screenshots" / "github_profile.png", 120, "Figure 6 — Public GitHub profile")
    story += [
        PageBreak(),
        Paragraph("5.4 &nbsp; LinkedIn profile", S["h2"]),
        Paragraph(
            "LinkedIn carries the same positioning for a non-technical audience: a professional "
            "photo, a headline, an About section, education and listed skills. The capture below "
            "is the profile screenshot supplied for this submission on 3 December 2026.",
            S["body"],
        ),
        data_table(
            [
                ["Field", "Content"],
                ["Headline", "Shambhavi Singh | BCA AI & Data Science Student at K.R. Mangalam University | Python | HTML & CSS | Linux | Git/GitHub"],
                ["Education", "K.R. Mangalam University — BCA (AI & DS), 2026–2029"],
                ["Skills", "Python, HTML, CSS, Linux, Bash/Shell Scripting, NumPy, Git, GitHub, VS Code, Markdown"],
                ["Profile", LINKEDIN],
            ],
            [30 * mm, TEXT_WIDTH - 30 * mm],
        ),
        Spacer(1, 6),
        *figure(
            ROOT / "Screenshots" / "linkedin_profile.png",
            120,
            "Figure 7 — Public LinkedIn profile (captured 3 December 2026)",
        ),
        Spacer(1, 6),
        Paragraph("5.5 &nbsp; Portfolio evidence", S["h2"]),
        data_table(
            [
                ["Item", "Location", "Status"],
                ["Resume PDF", "Portfolio/Shambhavi_Singh_Resume.pdf", "Committed"],
                ["Resume source + generator", "Portfolio/resume_source.md, generate_resume.py", "Committed"],
                ["Learning roadmap", "Portfolio/learning_roadmap.md", "Committed"],
                ["GitHub profile", "Screenshots/github_profile.png", "Committed"],
                ["LinkedIn profile", "Screenshots/linkedin_profile.png", "Committed"],
                ["Portfolio website", "index.html", "Committed"],
            ],
            [40 * mm, TEXT_WIDTH - 65 * mm, 25 * mm],
        ),
        PageBreak(),
    ]
    return story


def website_story():
    """Describe the single-file public portfolio site added to the repository."""
    html = read(ROOT / "index.html")
    lines = html.splitlines()
    body_start = next((i for i, line in enumerate(lines) if line.strip() == "<body>"), 12)
    implementation = "\n".join(lines[:18] + ["  ..."] + lines[body_start : body_start + 5])
    story = [
        Paragraph("6 &nbsp; Portfolio Website", S["h1"]),
        rule(),
        Paragraph(
            "The repository now includes a public-facing portfolio page at "
            "<font face='Courier'>index.html</font>. It is a single, self-contained file "
            "written with semantic HTML and CSS, so it opens directly in a browser and can be "
            "published through GitHub Pages without a framework, package manager or build step.",
            S["lead"],
        ),
        Paragraph("6.1 &nbsp; Sections and purpose", S["h2"]),
    ]
    story += bullets(
        [
            "Header — name, university, course, roll number, email, and direct links to the report and resume.",
            "Overview — a plain-language summary of the four course outcomes and the evidence behind them.",
            "Q1–Q4 — one section per lab, with links back to the relevant source folder.",
            "Evidence index — a single table mapping every claim to a committed file or folder.",
            "Learning outcomes and connect — a short reflection plus GitHub, LinkedIn and email details.",
        ]
    )
    story += [
        Spacer(1, 4),
        Paragraph("6.2 &nbsp; Presentation and accessibility", S["h2"]),
    ]
    story += bullets(
        [
            "Responsive layout: content is capped at 980 px and tables scroll horizontally on narrow screens.",
            "Readable typography: system fonts keep the page fast and consistent across operating systems.",
            "Keyboard support: links and buttons have a visible focus outline; reduced-motion preferences are respected.",
            "Semantic structure: one header, one section per topic, meaningful headings and a footer.",
            "No dependencies: the page is pure HTML and CSS, so it needs no build step or installation.",
        ]
    )
    story += [
        Spacer(1, 4),
        Paragraph("6.3 &nbsp; Implementation excerpt", S["h2"]),
        code_box(implementation, font_size=6.7, leading=8.1),
        Paragraph(
            f"The committed file is complete, ends with the closing body and html tags, and is "
            f"{len(html.splitlines())} lines / {len(html.encode('utf-8')):,} bytes of HTML5 and CSS3. "
            "It links back to <font face='Courier'>docs/DeveloperPortfolio_Capstone_Report.pdf</font> "
            "and <font face='Courier'>Portfolio/Shambhavi_Singh_Resume.pdf</font>, so a visitor can "
            "move from the summary to the full evidence in one click.",
            S["body"],
        ),
        PageBreak(),
    ]
    return story


def conclusion_story():
    structure = """DeveloperPortfolio/
├── README.md
├── index.html               public portfolio website
├── Linux/
│   ├── README.md
│   ├── system_profile.md
│   └── commands_output.txt
├── ShellScripts/
│   ├── README.md
│   ├── 01_system_info.sh
│   ├── 02_file_organizer.sh
│   ├── 03_backup.sh
│   ├── 04_disk_monitor.sh
│   ├── run_all.sh
│   └── outputs/
├── API/
│   ├── README.md
│   ├── fetch_github.py
│   ├── github_response.json
│   ├── repos_response.json
│   └── api_summary.txt
├── Portfolio/
│   ├── README.md
│   ├── Shambhavi_Singh_Resume.pdf
│   ├── resume_source.md
│   ├── generate_resume.py
│   └── learning_roadmap.md
├── Screenshots/
│   ├── linux_system_info_*.png
│   ├── linux_commands_*.png
│   ├── github_profile.png
│   └── original/            original lab captures
└── docs/
    ├── generate_report.py
    └── DeveloperPortfolio_Capstone_Report.pdf"""

    story = [
        Paragraph("7 &nbsp; Conclusion", S["h1"]),
        rule(),
        Paragraph(
            "The four outcomes reinforce each other. Linux provides the environment where the "
            "scripts run, Bash turns repeated work into a single command, Python lets the work "
            "talk to services over HTTP, and Git records every step so the result can be "
            "reviewed. Presenting it as a portfolio forced me to describe the work in the "
            "language employers use, and the website turns that explanation into a page a "
            "recruiter can open in a browser.",
            S["body"],
        ),
        Paragraph(
            "The most important habit gained is <b>reproducible evidence</b>. Early drafts "
            "pasted output into documents; the final version regenerates that output on demand. "
            "This is why the repository includes a script runner, an API client that can be "
            "re-executed, and this report's own generator. If a fact changes, one command "
            "updates the evidence instead of a manual copy-paste.",
            S["body"],
        ),
        Paragraph(
            "Next steps follow directly from the roadmap: strengthen data structures in Semester "
            "2, add SQL and networking in Semester 3, then move into pandas, scikit-learn and "
            "machine learning from Semester 4. The portfolio is designed to grow with those "
            "steps rather than be rebuilt each time.",
            S["body"],
        ),
        Spacer(1, 6),
        Paragraph("Appendix — Repository structure", S["h2"]),
        code_box(structure, font_size=7.0, leading=8.5),
        Spacer(1, 4),
        Paragraph("Appendix — Reproducing this report", S["h2"]),
        code_box(
            "git clone https://github.com/18shambhavisingh/DeveloperPortfolio.git\n"
            "cd DeveloperPortfolio\n"
            "python docs/generate_report.py\n\n"
            "# or, from the repository root:\n"
            "python -m pip install reportlab pillow\n"
            "python docs/generate_report.py",
            font_size=7.2,
            leading=8.8,
        ),
        Spacer(1, 8),
        Paragraph(f"Repository: {REPO}", S["caption"]),
        PageBreak(),
    ]
    return story


def originals_story():
    """Appendix with the screenshots captured during the original lab submissions."""
    orig = ROOT / "Screenshots" / "original"
    story = [
        Paragraph("8 &nbsp; Appendix — Original Lab Screenshots", S["h1"]),
        rule(),
        Paragraph(
            "The images in this appendix are the original captures from the Lab 1 and Lab 2 "
            "submissions, reproduced at full size. They are the raw evidence behind the "
            "regenerated material in sections 2–4: the machine was inspected on Windows first, "
            "then the same work was repeated on Ubuntu inside WSL2 so every command could be "
            "captured as text.",
            S["lead"],
        ),
        Paragraph("8.1 &nbsp; Q1 — Windows system information (Lab 1)", S["h2"]),
        Paragraph(
            "The first submission documented the host machine through the Windows Settings and "
            "Task Manager, which reports the same hardware that <font face='Courier'>lscpu</font> "
            "and <font face='Courier'>free</font> later showed inside Linux.",
            S["body"],
        ),
    ]
    story += [
        two_up(
            figure(orig / "q1_windows_system_about.png", 84, "Figure 8 — System > About: device name, CPU, RAM, storage"),
            figure(orig / "q1_windows_task_manager_cpu.png", 84, "Figure 9 — Task Manager: CPU utilisation and cores"),
        ),
        Spacer(1, 4),
        two_up(
            figure(orig / "q1_windows_task_manager_memory.png", 84, "Figure 10 — Task Manager: memory composition"),
            figure(orig / "q1_windows_task_manager_disk.png", 84, "Figure 11 — Task Manager: disk activity and capacity"),
        ),
        Spacer(1, 4),
        *figure(orig / "q1_windows_processes.png", 110, "Figure 12 — Running processes with CPU, memory, disk and network use"),
        PageBreak(),
    ]
    story.append(
        KeepTogether(
            [
                Paragraph("8.2 &nbsp; Q1 — Linux practical and WSL setup", S["h2"]),
                Paragraph(
                    "The Linux practical introduced directory creation and file operations, and "
                    "the WSL installation screenshot records the step that made a real Ubuntu "
                    "environment available on the same laptop.",
                    S["body"],
                ),
                two_up(
                    figure(orig / "q1_linux_basic_commands.png", 84, "Figure 13 — Original Linux practical: echo, cat, cp, mv, mkdir, ls"),
                    figure(orig / "q1_wsl_installation.png", 84, "Figure 14 — Installing WSL and the Virtual Machine Platform"),
                ),
            ]
        )
    )
    story.append(Spacer(1, 8))
    story.append(
        KeepTogether(
            [
                Paragraph("8.3 &nbsp; Q2 — Shell scripting lab (Lab 2)", S["h2"]),
                Paragraph(
                    "Lab 2 created the <font face='Courier'>cse103_lab/LAB2</font> workspace and "
                    "six scripts. These captures show the directory tree and the navigation "
                    "commands that the rewritten scripts in "
                    "<font face='Courier'>ShellScripts/</font> build on.",
                    S["body"],
                ),
                two_up(
                    figure(orig / "q2_lab2_directory_structure.png", 84, "Figure 15 — Lab 2 workspace created with mkdir -p and listed with ls -R"),
                    figure(orig / "q2_lab2_file_navigation.png", 84, "Figure 16 — ls -la, cd and pwd across the Lab 2 folders"),
                ),
            ]
        )
    )
    story.append(PageBreak())
    story += [
        Paragraph("8.4 &nbsp; Q3 — API workspace", S["h2"]),
        Paragraph(
            "The API exercise started in a local <font face='Courier'>DeveloperPortfolio/API</font> "
            "folder before the response files existed. The capture records that first inspection, "
            "which is why <font face='Courier'>github_response.json</font> is reported as missing.",
            S["body"],
        ),
        Spacer(1, 2),
        *figure(orig / "q3_api_directory_check.png", 150, "Figure 17 — Inspecting the API folder before the first successful fetch"),
        Spacer(1, 8),
        Paragraph(
            "All ten images are committed under <font face='Courier'>Screenshots/original/</font> "
            "so the original submission can be compared directly with the regenerated output.",
            S["caption"],
        ),
    ]
    return story


# ------------------------------------------------------------------------ build
def build():
    doc = ReportDoc(
        str(OUTPUT),
        pagesize=A4,
        leftMargin=MARGIN_X,
        rightMargin=MARGIN_X,
        topMargin=MARGIN_TOP,
        bottomMargin=MARGIN_BOTTOM,
        title="Developer Ecosystem Portfolio — Capstone Report",
        author=NAME,
        subject="CSE103 CS Fundamentals Capstone",
    )

    story = []
    story += cover_story()
    story += contents_story()
    story += overview_story()
    story += linux_story()
    story += shell_story()
    story += api_story()
    story += portfolio_story()
    story += website_story()
    story += conclusion_story()
    story += originals_story()

    doc.multiBuild(story)
    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    build()
