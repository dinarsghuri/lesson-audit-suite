# Lesson Audit Kit

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/github/license/dinarsghuri/lesson-audit-suite)
![Last Commit](https://img.shields.io/github/last-commit/dinarsghuri/lesson-audit-suite)

Automated QA for educational content. Scans Markdown lessons and produces a clean HTML report with:
- Readability signals
- Python code block validation
- TODO/notes detection
- Long line and heading checks

## Quick Start
```bash
python -m lesson_audit --input examples --output reports
```

## Demo
![Lesson Audit Demo](assets/demo.gif)

## Output
- `reports/report.json`
- `reports/report.html`

## Sample Report
Screenshot of a real audit run on the sample lessons:

![Lesson Audit Report](assets/report.png)

Sample files:
- `assets/report.html`
- `assets/report.json`

## What It Checks
- Title presence and structure
- Code blocks that fail to compile
- Excessively long lines
- Basic readability metrics

## Why It Impresses
This project shows strong pedagogy + engineering discipline. It is useful for
anyone writing technical lessons, tutorials, or documentation.

## Privacy Notes
- Reports use relative paths (no absolute machine paths).
- No credentials or private data are included.
- Local outputs and environment files are ignored via `.gitignore`.
