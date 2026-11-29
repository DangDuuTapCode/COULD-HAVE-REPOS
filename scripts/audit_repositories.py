#!/usr/bin/env python3
"""Audit canonical repository entries, collection references, and local links.

Each upstream GitHub repository URL belongs in exactly one primary category
file. Collections must point back to that category instead of repeating URLs.
"""
from __future__ import annotations

import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
CATEGORY_DIR = ROOT / "categories"
COLLECTION_DIR = ROOT / "collections"
VALID_STATUSES = {"Active", "Mature", "Experimental", "Archived"}
REPO_LINK = re.compile(r"https://github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)")
CATEGORY_LINK = re.compile(r"\]\((\.\./categories/([A-Za-z0-9_.-]+\.md))\)")
COLLECTION_ENTRY = re.compile(r"\[([^\]]+)\]\((\.\./categories/([A-Za-z0-9_.-]+\.md))\)")
MARKDOWN_LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
TOKEN = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
ERRORS: list[str] = []
WARNINGS: list[str] = []
CHECKED = 0


def report(message: str, *, warning: bool = False) -> None:
    (WARNINGS if warning else ERRORS).append(message)


def table_cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def github_json(owner_repo: str) -> dict:
    request = Request(
        f"https://api.github.com/repos/{owner_repo}",
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "could-have-repos-audit",
            **({"Authorization": f"Bearer {TOKEN}"} if TOKEN else {}),
        },
    )
    with urlopen(request, timeout=20) as response:
        return json.load(response)


def collect_categories() -> tuple[dict[str, str], list[tuple[str, str, str, str]]]:
    primary: dict[str, str] = {}
    entries: list[tuple[str, str, str, str]] = []

    for path in sorted(CATEGORY_DIR.glob("*.md")):
        if path.name == "README.md":
            continue
        for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if not line.lstrip().startswith("|"):
                continue
            cells = table_cells(line)
            match = REPO_LINK.search(cells[0]) if cells else None
            if not match:
                continue
            slug = match.group(1).rstrip("/")
            if len(cells) != 6:
                report(f"{path.relative_to(ROOT)}:{line_number}: expected 6 table columns, found {len(cells)}")
                continue
            if slug in primary:
                report(f"Duplicate primary entry: {slug} in {primary[slug]} and {path.name}")
                continue
            status = cells[5].strip("` ")
            if status not in VALID_STATUSES:
                report(f"{path.relative_to(ROOT)}:{line_number}: invalid project status '{status}'")
            primary[slug] = path.name
            entries.append((slug, path.name, cells[2], status))

    return primary, entries


def check_collections(primary: dict[str, str]) -> None:
    for path in sorted(COLLECTION_DIR.glob("*.md")):
        if path.name == "README.md":
            continue
        for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if not line.lstrip().startswith("|"):
                continue
            cells = table_cells(line)
            if len(cells) < 2:
                continue
            if "https://github.com/" in line:
                report(
                    f"{path.relative_to(ROOT)}:{line_number}: collection repeats an upstream GitHub URL; "
                    "link to the primary category instead"
                )
                continue
            match = COLLECTION_ENTRY.search(cells[0])
            if not match:
                continue
            slug, category_file = match.group(1).strip(), match.group(3)
            if slug not in primary:
                report(f"{path.relative_to(ROOT)}:{line_number}: collection entry {slug} has no primary category entry")
            elif primary[slug] != category_file:
                report(
                    f"{path.relative_to(ROOT)}:{line_number}: {slug} links to {category_file}, "
                    f"but its primary entry is in {primary[slug]}"
                )


def check_local_links() -> None:
    for path in ROOT.rglob("*.md"):
        if ".git" in path.parts:
            continue
        content = path.read_text(encoding="utf-8")
        for target in MARKDOWN_LINK.findall(content):
            target = target.strip()
            if not target or target.startswith(("https://", "http://", "mailto:", "#")):
                continue
            relative = target.split("#", 1)[0].split("?", 1)[0]
            if not relative:
                continue
            resolved = (path.parent / relative).resolve()
            if not resolved.exists():
                rel = path.relative_to(ROOT)
                if ".github/" in target:
                    report(f"{rel}: unresolved Phase 1 template reference left unchanged: {target}", warning=True)
                else:
                    report(f"{rel}: broken local link: {target}")


def check_upstream_metadata(entries: list[tuple[str, str, str, str]]) -> None:
    global CHECKED
    now = datetime.now(timezone.utc)

    for slug, category_file, expected_language, expected_status in entries:
        try:
            metadata = github_json(slug)
            CHECKED += 1
        except HTTPError as exc:
            report(f"{slug}: GitHub API returned HTTP {exc.code}")
            continue
        except (URLError, TimeoutError, json.JSONDecodeError) as exc:
            report(f"{slug}: could not retrieve GitHub metadata: {exc}", warning=True)
            continue

        actual_language = metadata.get("language")
        if actual_language and expected_language and actual_language.casefold() != expected_language.casefold():
            report(
                f"{slug}: listed language '{expected_language}' differs from GitHub primary language "
                f"'{actual_language}' ({category_file})",
                warning=True,
            )
        elif not actual_language:
            report(f"{slug}: GitHub does not report a primary language; verify manually", warning=True)

        archived = bool(metadata.get("archived"))
        if archived and expected_status != "Archived":
            report(f"{slug}: upstream is archived but the directory says '{expected_status}'", warning=True)
        elif not archived and expected_status == "Archived":
            report(f"{slug}: directory says Archived but upstream is not archived", warning=True)

        pushed_at = metadata.get("pushed_at")
        if expected_status == "Active" and pushed_at:
            try:
                pushed = datetime.fromisoformat(pushed_at.replace("Z", "+00:00"))
                if now - pushed > timedelta(days=365):
                    report(
                        f"{slug}: marked Active, but last push was {pushed.date()} "
                        "(review lifecycle status)",
                        warning=True,
                    )
            except ValueError:
                report(f"{slug}: could not parse pushed_at value", warning=True)

        license_data = metadata.get("license") or {}
        if not license_data or license_data.get("spdx_id") in (None, "NOASSERTION"):
            report(
                f"{slug}: GitHub license metadata is inconclusive; inspect the upstream LICENSE file manually",
                warning=True,
            )


def write_summary(entry_count: int) -> None:
    lines = [
        "## COULD HAVE REPOS audit",
        "",
        f"- Primary category entries checked: **{entry_count}**",
        f"- Upstream GitHub repositories queried: **{CHECKED}**",
        f"- Structural errors: **{len(ERRORS)}**",
        f"- Review warnings: **{len(WARNINGS)}**",
        "",
    ]
    if ERRORS:
        lines += ["### Errors"] + [f"- {item}" for item in ERRORS] + [""]
    if WARNINGS:
        lines += ["### Warnings requiring human review"] + [f"- {item}" for item in WARNINGS] + [""]
    if not ERRORS and not WARNINGS:
        lines.append("All automated checks passed with no review warnings.")
    summary = "\n".join(lines)
    print(summary)
    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_path:
        with open(summary_path, "a", encoding="utf-8") as output:
            output.write(summary + "\n")


if __name__ == "__main__":
    primary_entries, entries = collect_categories()
    check_collections(primary_entries)
    check_local_links()
    check_upstream_metadata(entries)
    write_summary(len(entries))
    sys.exit(1 if ERRORS else 0)
