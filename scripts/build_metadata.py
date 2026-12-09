#!/usr/bin/env python3
"""Regenerate the papers table in README.md and the references in CITATION.cff
from the front matter of the files in _papers/.

Usage (from the repository root):
    python3 scripts/build_metadata.py          # rewrite README.md and CITATION.cff
    python3 scripts/build_metadata.py --check  # exit 1 if either file is out of date

Only papers with `category: core` are listed. Needs PyYAML (pip install pyyaml).
"""
import glob
import re
import sys

import yaml

README_START = "<!-- papers:start -->"
README_END = "<!-- papers:end -->"
CFF_MARK = "references:\n"
# Family names that contain a particle; everything else splits at the last space.
PARTICLE_FAMILIES = {"Ó Cinnéide"}


def load_papers():
    papers = []
    for path in glob.glob("_papers/*.html"):
        text = open(path, encoding="utf-8").read()
        m = re.match(r"---\n(.*?)\n---\n", text, re.S)
        if not m:
            continue
        fm = yaml.safe_load(m.group(1))
        fm["_file"] = path
        papers.append(fm)
    core = [p for p in papers if p.get("category") == "core"]
    core.sort(key=lambda p: (p["year"], p.get("short", ""), p["title"]))
    return core


def esc(s):
    return str(s).replace("\\", "\\\\").replace('"', '\\"')


def split_name(name):
    for fam in PARTICLE_FAMILIES:
        if name.endswith(" " + fam):
            return fam, name[: -len(fam)].strip()
    given, _, family = name.rpartition(" ")
    return family, given


def readme_table(papers):
    rows = ["| Paper | Venue | Replication package | Preprint |", "|---|---|---|---|"]
    for p in papers:
        links = p.get("links") or {}
        title = p["title"]
        paper = f"[{title}]({links['publisher']})" if links.get("publisher") else title
        page = p["permalink"].lstrip("/")
        pre = f"[PDF]({links['preprint'].lstrip('/')})" if links.get("preprint") else "n/a"
        rows.append(f"| {paper} | {p['short']} | [{page}]({page}) | {pre} |")
    return "\n".join(rows)


def cff_references(papers):
    out = []
    for p in papers:
        kind = {"article": "article", "incollection": "book-section"}.get(p.get("bibtype"), "conference-paper")
        out.append(f"  - type: {kind}")
        out.append(f'    title: "{esc(p["title"])}"')
        out.append("    authors:")
        for a in p["authors"]:
            fam, giv = split_name(a)
            out.append(f'      - family-names: "{esc(fam)}"')
            out.append(f'        given-names: "{esc(giv)}"')
        out.append(f"    year: {p['year']}")
        if p.get("bibtype") == "article":
            out.append(f'    journal: "{esc(p["venue"])}"')
        else:
            out.append(f'    collection-title: "{esc(p["venue"])}"')
        if p.get("publisher"):
            out.append(f'    publisher:\n      name: "{esc(p["publisher"])}"')
        if p.get("start"):
            out.append(f"    start: {p['start']}")
            out.append(f"    end: {p['end']}")
        if p.get("volume"):
            out.append(f"    volume: {p['volume']}")
        if p.get("note"):
            out.append(f'    notes: "{esc(p["note"])}"')
        if p.get("doi"):
            out.append(f'    doi: "{esc(p["doi"])}"')
        url = (p.get("links") or {}).get("publisher")
        if url:
            out.append(f'    url: "{esc(url)}"')
    return "\n".join(out) + "\n"


def main():
    check = "--check" in sys.argv
    papers = load_papers()

    readme = open("README.md", encoding="utf-8").read()
    if README_START not in readme or README_END not in readme:
        sys.exit(f"README.md needs the markers {README_START} and {README_END}")
    new_readme = re.sub(
        re.escape(README_START) + r".*?" + re.escape(README_END),
        lambda _: f"{README_START}\n{readme_table(papers)}\n{README_END}",
        readme,
        flags=re.S,
    )

    cff = open("CITATION.cff", encoding="utf-8").read()
    head = cff.split(CFF_MARK)[0]
    new_cff = head + CFF_MARK + cff_references(papers)

    if check:
        if new_readme != readme or new_cff != cff:
            sys.exit("README.md or CITATION.cff is out of date: run python3 scripts/build_metadata.py")
        print("up to date")
        return
    open("README.md", "w", encoding="utf-8").write(new_readme)
    open("CITATION.cff", "w", encoding="utf-8").write(new_cff)
    print(f"{len(papers)} papers written to README.md and CITATION.cff")


if __name__ == "__main__":
    main()
