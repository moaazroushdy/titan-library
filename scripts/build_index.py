#!/usr/bin/env python3
"""Regenerate the README shelf table from the prompt files.

Every prompt file starts with a block of bold-labelled lines:

    **What it does:** ...
    **Use when:** ...
    **Needs:** ...
    **Source:** ...

This script reads them and prints a markdown table for the README, grouped by
folder (own/ first, then borrowed/). Run it after adding or editing a prompt:

    python3 scripts/build_index.py
    python3 scripts/build_index.py --write     # rewrite the table inside README.md
"""
import argparse
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GROUPS = [("own", "His own material"), ("borrowed", "Borrowed from open source")]

FIELD = re.compile(r"^\*\*(What it does|Use when|Needs|Source):\*\*\s*(.+)$", re.M)


def parse(path):
    with open(path, encoding="utf-8") as handle:
        text = handle.read()
    fields = {m.group(1): m.group(2).strip() for m in FIELD.finditer(text)}
    title = next((line[2:].strip() for line in text.splitlines() if line.startswith("# ")), os.path.basename(path))
    return title, fields


def short_source(text):
    """A compact label for the index table: own, or licence + repo."""
    if text.lower().startswith("own"):
        return "own"
    repo = re.search(r"github\.com/([\w.-]+/[\w.-]+)", text)
    licence = "CC0-1.0" if "CC0" in text else ("MIT" if "MIT" in text else "see CREDITS.md")
    if repo:
        return f"{licence} · [{repo.group(1)}](https://github.com/{repo.group(1)})"
    return licence


def build():
    lines = []
    for folder, heading in GROUPS:
        directory = os.path.join(ROOT, folder)
        if not os.path.isdir(directory):
            continue
        lines.append(f"### {heading}\n")
        lines.append("| Prompt | What it does | Use when | Source |")
        lines.append("| --- | --- | --- | --- |")
        for name in sorted(os.listdir(directory)):
            if not name.endswith(".md"):
                continue
            title, fields = parse(os.path.join(directory, name))
            source = fields.get("Source", "")
            source = short_source(source)
            row = "| [{title}]({folder}/{name}) | {does} | {when} | {source} |".format(
                title=title,
                folder=folder,
                name=name,
                does=fields.get("What it does", ""),
                when=fields.get("Use when", ""),
                source=source,
            )
            lines.append(row)
        lines.append("")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Build the prompt index.")
    parser.add_argument("--write", action="store_true", help="replace the table inside README.md")
    args = parser.parse_args()

    table = build()
    if not args.write:
        print(table)
        return 0

    readme_path = os.path.join(ROOT, "README.md")
    with open(readme_path, encoding="utf-8") as handle:
        readme = handle.read()
    start, end = "<!-- INDEX:START -->", "<!-- INDEX:END -->"
    if start not in readme or end not in readme:
        print("README.md is missing the INDEX markers", file=sys.stderr)
        return 1
    before = readme.split(start)[0]
    after = readme.split(end)[1]
    with open(readme_path, "w", encoding="utf-8") as handle:
        handle.write(f"{before}{start}\n\n{table}\n{end}{after}")
    print("README.md updated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
