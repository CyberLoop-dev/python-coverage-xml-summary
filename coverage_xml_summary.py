from __future__ import annotations
import argparse
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

def pct(value):
    try:
        return round(float(value) * 100, 2)
    except (TypeError, ValueError):
        return None

def summarize(path: Path):
    root = ET.parse(path).getroot()
    files = []
    for cls in root.findall(".//class"):
        files.append({
            "file": cls.get("filename", "(unknown)"),
            "line_percent": pct(cls.get("line-rate")),
            "branch_percent": pct(cls.get("branch-rate")),
        })
    return {
        "source": str(path),
        "line_percent": pct(root.get("line-rate")),
        "branch_percent": pct(root.get("branch-rate")),
        "lines_valid": root.get("lines-valid"),
        "lines_covered": root.get("lines-covered"),
        "branches_valid": root.get("branches-valid"),
        "branches_covered": root.get("branches-covered"),
        "files": sorted(files, key=lambda item: (item["line_percent"] is None, item["line_percent"] or 0, item["file"])),
    }

def main(argv=None):
    parser = argparse.ArgumentParser(description="Summarize Cobertura coverage XML and optionally enforce a line threshold.")
    parser.add_argument("xml", type=Path)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--fail-under", type=float, metavar="PERCENT")
    args = parser.parse_args(argv)
    try:
        data = summarize(args.xml)
    except (OSError, ET.ParseError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(data, indent=2))
    else:
        print(f"Line coverage:   {data['line_percent']}%")
        print(f"Branch coverage: {data['branch_percent']}%")
        print(f"Lines: {data['lines_covered']}/{data['lines_valid']}")
        print(f"Branches: {data['branches_covered']}/{data['branches_valid']}")
        print("\nFiles:")
        for item in data["files"]:
            line = "-" if item["line_percent"] is None else f"{item['line_percent']:.2f}%"
            branch = "-" if item["branch_percent"] is None else f"{item['branch_percent']:.2f}%"
            print(f"  {line:>8} lines  {branch:>8} branches  {item['file']}")
    if args.fail_under is not None and (data["line_percent"] is None or data["line_percent"] < args.fail_under):
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
