#!/usr/bin/env python3
"""Sync docs/catalog.json into docs/index.html and validate catalog consistency."""
from __future__ import annotations

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CATALOG_PATH = ROOT / "docs" / "catalog.json"
INDEX_PATH = ROOT / "docs" / "index.html"
CATALOG_RE = re.compile(r"(const CATALOG = )(\{.*?\n\});", re.S)


def fail(errors: list[str]) -> int:
    for err in errors:
        print(f"ERROR: {err}", file=sys.stderr)
    return 1


def main() -> int:
    check_only = "--check" in sys.argv[1:]
    if any(arg != "--check" for arg in sys.argv[1:]):
        print("Usage: sync-catalog.py [--check]", file=sys.stderr)
        return 2

    raw_catalog = CATALOG_PATH.read_text(encoding="utf-8").strip()
    catalog = json.loads(raw_catalog)
    html = INDEX_PATH.read_text(encoding="utf-8")

    match = CATALOG_RE.search(html)
    if not match:
        return fail(["Could not locate `const CATALOG = {...};` in docs/index.html"])

    if check_only:
        inline_raw = match.group(2)
        if inline_raw != raw_catalog:
            return fail(["docs/index.html inline CATALOG is out of sync with docs/catalog.json"])

    errors: list[str] = []
    if re.search(r"</script", raw_catalog, re.I):
        errors.append("docs/catalog.json contains unsafe `</script` sequence")

    plugins = catalog["plugins"]
    repos = {p["repo"] for p in plugins}
    shots = [s["src"] for p in plugins for s in p["screenshots"]]

    if len({p["id"] for p in plugins}) != len(plugins):
        errors.append("Duplicate plugin id found in docs/catalog.json")
    if len(set(shots)) != len(shots):
        errors.append("Duplicate screenshot src found in docs/catalog.json")
    if catalog["repositoryCount"] != len(repos):
        errors.append(f"repositoryCount={catalog['repositoryCount']} != actual {len(repos)}")
    if catalog["pluginCount"] != len(plugins):
        errors.append(f"pluginCount={catalog['pluginCount']} != actual {len(plugins)}")
    if catalog["screenshotCount"] != len(shots):
        errors.append(f"screenshotCount={catalog['screenshotCount']} != actual {len(shots)}")

    actual_pngs = {f"screenshots/{p.name}" for p in (ROOT / "docs" / "screenshots").glob("*.png")}
    referenced = set(shots)
    for missing in sorted(referenced - actual_pngs):
        errors.append(f"Missing screenshot file: docs/{missing}")
    for unused in sorted(actual_pngs - referenced):
        errors.append(f"Unreferenced screenshot file: docs/{unused}")

    fmt_match = re.search(r"const FORMAT_OPTIONS = (\[.*?\]);", html)
    if not fmt_match:
        errors.append("Could not locate FORMAT_OPTIONS in docs/index.html")
        fmt_opts: set[str] = set()
    else:
        fmt_opts = set(json.loads(fmt_match.group(1)))

    cat_ids = {c["id"] for c in catalog["categories"]}
    for p in plugins:
        pid = p["id"]
        if p["category"] not in cat_ids:
            errors.append(f"{pid}: unknown category {p['category']!r}")
        extra_fmts = set(p["formats"]) - fmt_opts
        if extra_fmts:
            errors.append(f"{pid}: formats not in FORMAT_OPTIONS: {sorted(extra_fmts)}")
        platforms = p.get("platforms")
        if not isinstance(platforms, list) or not platforms:
            errors.append(f"{pid}: platforms must be a non-empty list")
        stack = p["stack"]
        matched = sum([stack.startswith("Rust"), "JUCE" in stack, "iPlug2" in stack])
        if matched != 1:
            errors.append(f"{pid}: stack {stack!r} matched {matched} STACK_OPTIONS buckets")

    for readme_name in ("README.md", "README.en.md"):
        txt = (ROOT / readme_name).read_text(encoding="utf-8")
        rows = [line for line in txt.splitlines() if line.startswith("| [")]
        if len(rows) != len(plugins):
            errors.append(f"{readme_name}: expected {len(plugins)} matrix rows, got {len(rows)}")
        else:
            for p, row in zip(plugins, rows):
                cols = [c.strip() for c in row.strip("|").split("|")]
                if len(cols) < 8:
                    errors.append(f"{readme_name}: malformed row for {p['id']} ({len(cols)} cols)")
                    continue
                name_m = re.match(r"\[(.+?)\]\((.+?)\)", cols[0])
                dl_m = re.search(r"\((https://[^)]+)\)", cols[7])
                if not name_m or name_m.group(1) != p["name"] or name_m.group(2) != p["githubUrl"]:
                    errors.append(f"{readme_name}: name/url mismatch for {p['id']}")
                if cols[1].strip("`") != p["repo"]:
                    errors.append(f"{readme_name}: repo mismatch for {p['id']}")
                if [x.strip() for x in cols[3].split(",")] != p["formats"]:
                    errors.append(f"{readme_name}: formats mismatch for {p['id']}")
                if cols[4] != p["stack"]:
                    errors.append(f"{readme_name}: stack mismatch for {p['id']}")
                if cols[5] != p["license"]:
                    errors.append(f"{readme_name}: license mismatch for {p['id']}")
                if not dl_m or dl_m.group(1) != f"{p['githubUrl']}/releases/latest":
                    errors.append(f"{readme_name}: download url mismatch for {p['id']}")

        for ti, tbl in enumerate(re.findall(r"<table>(.*?)</table>", txt, re.S), start=1):
            counts = [len(re.findall(r"<td\b", tr)) for tr in re.findall(r"<tr>(.*?)</tr>", tbl, re.S)]
            if len(set(counts)) > 1:
                errors.append(f"{readme_name}: table #{ti} unbalanced td counts {counts}")

    if errors:
        return fail(errors)

    if not check_only:
        updated_html = f"{html[:match.start(2)]}{raw_catalog}{html[match.end(2):]}"
        if updated_html != html:
            INDEX_PATH.write_text(updated_html, encoding="utf-8")
            print("Synced docs/catalog.json -> docs/index.html")

    print(f"OK: {len(plugins)} plugins, {len(repos)} repos, {len(shots)} screenshots, READMEs & index.html verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
