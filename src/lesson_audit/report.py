import json
from dataclasses import asdict
from typing import List

from .audit import FileReport


def to_json(reports: List[FileReport]) -> str:
    payload = [asdict(report) for report in reports]
    return json.dumps(payload, indent=2)


def render_html(reports: List[FileReport]) -> str:
    rows = []
    for report in reports:
        row = (
            "<tr>"
            f"<td>{report.path}</td>"
            f"<td>{report.words}</td>"
            f"<td>{report.sentences}</td>"
            f"<td>{report.reading_ease:.1f}</td>"
            f"<td>{report.long_lines}</td>"
            f"<td>{report.todos}</td>"
            f"<td>{'Yes' if report.missing_title else 'No'}</td>"
            f"<td>{len(report.python_errors)}</td>"
            "</tr>"
        )
        rows.append(row)

    html = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>Lesson Audit Report</title>
  <style>
    body {{ font-family: Arial, sans-serif; margin: 30px; color: #1f2937; }}
    h1 {{ margin-bottom: 8px; }}
    .subtitle {{ color: #6b7280; margin-bottom: 20px; }}
    table {{ width: 100%; border-collapse: collapse; }}
    th, td {{ border: 1px solid #e5e7eb; padding: 8px; font-size: 12px; }}
    th {{ background: #f3f4f6; text-align: left; }}
  </style>
</head>
<body>
  <h1>Lesson Audit Report</h1>
  <div class="subtitle">Automated QA summary for Markdown lessons.</div>
  <table>
    <thead>
      <tr>
        <th>File</th>
        <th>Words</th>
        <th>Sentences</th>
        <th>Reading Ease</th>
        <th>Long Lines</th>
        <th>TODOs</th>
        <th>Missing Title</th>
        <th>Python Errors</th>
      </tr>
    </thead>
    <tbody>
      {''.join(rows)}
    </tbody>
  </table>
</body>
</html>
"""
    return html
