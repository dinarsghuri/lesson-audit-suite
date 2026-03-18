import json
from dataclasses import asdict
from typing import List

from .audit import FileReport


def to_json(reports: List[FileReport]) -> str:
    payload = [asdict(report) for report in reports]
    return json.dumps(payload, indent=2)


def render_html(reports: List[FileReport]) -> str:
    total_files = len(reports)
    total_words = sum(report.words for report in reports)
    avg_ease = (
        sum(report.reading_ease for report in reports) / total_files
        if total_files
        else 0.0
    )
    total_py_errors = sum(len(report.python_errors) for report in reports)
    total_todos = sum(report.todos for report in reports)
    total_long_lines = sum(report.long_lines for report in reports)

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
    :root {{
      --bg: #f5f7fb;
      --card: #ffffff;
      --text: #0f172a;
      --muted: #64748b;
      --border: #e2e8f0;
      --accent: #2563eb;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: "Segoe UI", "Inter", "Helvetica Neue", Arial, sans-serif;
      color: var(--text);
      background: var(--bg);
    }}
    .page {{ max-width: 980px; margin: 32px auto; padding: 0 24px 48px; }}
    .hero {{
      background: linear-gradient(135deg, #0f172a, #1f2937);
      color: #f8fafc;
      padding: 28px;
      border-radius: 18px;
      box-shadow: 0 20px 40px rgba(15, 23, 42, 0.25);
    }}
    .hero-title {{ font-size: 28px; font-weight: 700; margin: 0 0 6px; }}
    .hero-subtitle {{ color: rgba(248, 250, 252, 0.7); margin-bottom: 18px; }}
    .stats {{
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 12px;
      margin-bottom: 14px;
    }}
    .stat {{
      background: rgba(255, 255, 255, 0.08);
      border: 1px solid rgba(148, 163, 184, 0.2);
      border-radius: 12px;
      padding: 12px;
    }}
    .stat-label {{ font-size: 11px; letter-spacing: 0.12em; text-transform: uppercase; color: rgba(248, 250, 252, 0.6); }}
    .stat-value {{ font-size: 20px; font-weight: 700; margin-top: 6px; }}
    .meta {{ color: rgba(248, 250, 252, 0.7); font-size: 12px; }}
    .card {{
      margin-top: 24px;
      background: var(--card);
      border-radius: 16px;
      border: 1px solid var(--border);
      box-shadow: 0 12px 24px rgba(15, 23, 42, 0.08);
      padding: 18px 20px;
    }}
    .card-title {{ font-size: 16px; font-weight: 600; margin-bottom: 12px; }}
    table {{ width: 100%; border-collapse: collapse; font-size: 12px; }}
    th, td {{ border-bottom: 1px solid var(--border); padding: 10px 8px; text-align: left; }}
    th {{ color: var(--muted); font-weight: 600; background: #f8fafc; }}
    tbody tr:nth-child(even) {{ background: #f8fafc; }}
  </style>
</head>
<body>
  <div class="page">
    <header class="hero">
      <div class="hero-title">Lesson Audit Report</div>
      <div class="hero-subtitle">Automated QA summary for Markdown lessons.</div>
      <div class="stats">
        <div class="stat">
          <div class="stat-label">Files</div>
          <div class="stat-value">{total_files}</div>
        </div>
        <div class="stat">
          <div class="stat-label">Words</div>
          <div class="stat-value">{total_words}</div>
        </div>
        <div class="stat">
          <div class="stat-label">Avg Ease</div>
          <div class="stat-value">{avg_ease:.1f}</div>
        </div>
        <div class="stat">
          <div class="stat-label">Py Errors</div>
          <div class="stat-value">{total_py_errors}</div>
        </div>
      </div>
      <div class="meta">Totals: {total_todos} TODOs, {total_long_lines} long lines</div>
    </header>
    <section class="card">
      <div class="card-title">File Breakdown</div>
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
    </section>
  </div>
</body>
</html>
"""
    return html
