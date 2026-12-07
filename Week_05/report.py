import sys
from pathlib import Path

report_path = Path(sys.argv[1] if len(sys.argv) > 1 else "wapiti_report")
if report_path.is_file() and report_path.suffix == ".html":
    reports = [report_path]
elif report_path.is_dir():
    reports = list(report_path.rglob("*.html"))
else:
    reports = []

if reports:
    newest = max(reports, key=lambda report: report.stat().st_mtime)
    print("Open report:", newest.resolve())
else:
    print("No report found. Run your authorised lab scan first and check its output path.")
