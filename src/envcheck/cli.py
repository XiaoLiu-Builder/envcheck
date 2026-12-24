"""Command-line interface for envcheck."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Optional

from . import __version__
from .core import compare, parse_env


def _read(path: str) -> tuple[str, Optional[str]]:
    p = Path(path)
    if not p.exists():
        return "", f"file not found: {path}"
    return p.read_text(encoding="utf-8", errors="replace"), None


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="envcheck",
        description="Check .env against .env.example: missing, extra, placeholder and duplicate keys.",
    )
    parser.add_argument("--env", default=".env", help="Environment file (default .env).")
    parser.add_argument("--example", default=".env.example", help="Example file (default .env.example).")
    parser.add_argument("--json", action="store_true", help="Emit JSON report.")
    parser.add_argument("--out", help="Write report to a file.")
    parser.add_argument("--fail-on-issue", action="store_true", "Exit 1 when any issue is found.")
    parser.add_argument("--version", action="version", version=f"envcheck {__version__}")
    return parser


def main(argv: Optional[list[str]] = None) -> int:
    args = build_parser().parse_args(argv)

    env_text, env_err = _read(args.env)
    ex_text, ex_err = _read(args.example)

    env = parse_env(env_text)
    example = parse_env(ex_text)
    diff = compare(env["keys"], example["keys"])

    report = {
        **diff,
        "duplicates": env["duplicates"],
        "bad_lines": env["bad_lines"],
        "errors": [e for e in (env_err, ex_err) if e],
    }
    issues = (
        len(report["missing_in_env"]) + len(report["extra_in_env"])
        + len(report["placeholder_or_empty"]) + len(report["duplicates"])
        + len(report["bad_lines"]) + len(report["errors"])
    )
    report["issue_count"] = issues

    if args.json:
        text = json.dumps(report, ensure_ascii=False, indent=2)
    else:
        lines = [f"Issues: {issues}"]
        for label, key in [("Missing in .env", "missing_in_env"),
                           ("Extra in .env", "extra_in_env"),
                           ("Placeholder / empty", "placeholder_or_empty"),
                           ("Duplicate keys", "duplicates")]:
            if report[key]:
                lines.append(f"  {label}: {', '.join(report[key])}")
        if report["bad_lines"]:
            lines.append(f"  Bad lines: {len(report['bad_lines'])}")
        if report["errors"]:
            lines.extend(f"  - {e}" for e in report["errors"])
        text = "\n".join(lines)

    if args.out:
        Path(args.out).write_text(text + "\n", encoding="utf-8")
    else:
        print(text)

    if args.fail_on_issue and issues:
        return 1
    return 0
