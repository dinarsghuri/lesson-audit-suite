import argparse
import os

from .audit import audit_folder
from .report import render_html, to_json


def main() -> None:
    parser = argparse.ArgumentParser(description="Audit Markdown lessons.")
    parser.add_argument("--input", required=True, help="Folder with .md files")
    parser.add_argument("--output", required=True, help="Output folder")
    args = parser.parse_args()

    reports = audit_folder(args.input)
    if not reports:
        raise SystemExit("No Markdown files found.")

    os.makedirs(args.output, exist_ok=True)
    json_path = os.path.join(args.output, "report.json")
    html_path = os.path.join(args.output, "report.html")

    with open(json_path, "w", encoding="utf-8") as handle:
        handle.write(to_json(reports))

    with open(html_path, "w", encoding="utf-8") as handle:
        handle.write(render_html(reports))

    print(f"Saved reports to {args.output}")


if __name__ == "__main__":
    main()
