#!/usr/bin/env python3
"""
Single source of truth: _data/tools.json

This script regenerates the tool list inside README.md between:
    <!-- TOOLS-START --> and <!-- TOOLS-END -->

The SAME _data/tools.json is read by Jekyll on GitHub Pages
(site.data.tools), so the website is built from identical data.
README links render on github.com  -> rel="nofollow" (GitHub policy)
Pages links render on github.io   -> plain <a href>, dofollow (our HTML)

Run:  python3 scripts/build_readme.py
"""
import json
from collections import OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "_data" / "tools.json"
README = ROOT / "README.md"
START, END = "<!-- TOOLS-START -->", "<!-- TOOLS-END -->"


def main() -> None:
    tools = json.loads(DATA.read_text(encoding="utf-8"))
    by_cat: "OrderedDict[str, list]" = OrderedDict()
    for tool in tools:
        by_cat.setdefault(tool["category"], []).append(tool)

    lines = []
    for category, items in by_cat.items():
        lines.append(f"### {category}\n")
        for t in items:
            star = " ⭐" if t.get("featured") else ""
            lines.append(
                f"- [{t['name']}]({t['url']}){star} — {t['description']} "
                f"_{t['pricing']}_"
            )
        lines.append("")
    block = f"{START}\n" + "\n".join(lines).rstrip() + f"\n{END}"

    text = README.read_text(encoding="utf-8")
    if START not in text or END not in text:
        raise SystemExit(f"Markers {START} / {END} not found in README.md")
    before, rest = text.split(START, 1)
    _, after = rest.split(END, 1)
    README.write_text(before + block + after, encoding="utf-8")
    print(f"README updated: {len(tools)} tools in {len(by_cat)} categories")


if __name__ == "__main__":
    main()
