#!/usr/bin/env python3
"""Inventory and extract the local PDF with Poppler and MuPDF command-line tools.

All page numbers in commands and files are one-based physical PDF pages.
The PDF is read only. This tool never translates or rewrites source content.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PDF = ROOT / "Computer-Architecture-A-Quantitative-Approach.pdf"
META = ROOT / "metadata"
MARKER = re.compile(r'^[+|]\s*"([^"]+)"\s+#page=(\d+)', re.M)
SECTION = re.compile(r"^([1-7]|[A-M])\.(\d+)\s+(.+)$")
TOP = re.compile(r"^([1-7]|[A-M])\s+(.+)$")
SUPPLEMENTS = {
    "1": [("Case Studies and Exercises", "79"), ("Reference", "91")],
    "2": [("Case Studies and Exercises", "158")],
    "3": [("Case Studies and Exercises", "275"), ("Additional References", "284")],
    "4": [("Case Study and Exercises", "369"), ("References", "376")],
    "5": [("Case Studies and Exercises", "453")],
    "6": [("Case Studies and Exercises", "558"), ("References", "581")],
    "7": [("Case Studies and Exercises", "633"), ("References", "648")],
    "A": [("Exercises", "A-47")], "B": [("Exercises", "B-60")],
    "C": [("Updated Exercises", "C-72")],
    "D": [("Case Studies with Exercises", "D-49")],
    "F": [("Exercises", "F-110"), ("References", "F-117")],
    "G": [("Exercises", "G-28"), ("References", "G-33")],
    "H": [("Reference", "H-44")], "J": [("Exercises", "J-66")],
}
# Confirmed on the rendered pages: the preceding section continues before the
# new heading on these physical pages. Other boundaries are checked as work proceeds.
SHARED_BOUNDARIES = {("1.1", "1.2"): 23, ("1.2", "1.3"): 29,
                     ("1.4", "1.5"): 41, ("1.5", "1.6"): 49,
                     ("1.6", "1.7"): 59, ("1.7", "1.8"): 63,
                     ("1.8", "1.9"): 64, ("1.9", "1.10"): 74,
                     ("1.10", "1.11"): 83, ("1.11", "1.12"): 86,
                     ("1.12", "1.13"): 93, ("1.13", "1.14"): 96,
                     ("2.1", "2.2"): 118, ("2.2", "2.3"): 128,
                     ("2.3", "2.4"): 152, ("2.4", "2.5"): 156,
                     ("2.5", "2.6"): 158, ("2.6", "2.7"): 169,
                     ("2.8", "2.9"): 175, ("4.1", "4.2"): 306,
                     ("4.2", "4.3"): 326, ("4.3", "4.4"): 335,
                     ("4.5", "4.6"): 373, ("4.6", "4.7"): 374,
                     ("4.7", "4.8"): 383, ("4.8", "4.9"): 385,
                     ("4.9", "4.10"): 386,
                     ("A.1", "A.2"): 670,
                     ("A.3", "A.4"): 680,
                     ("A.4", "A.5"): 682,
                     ("A.5", "A.6"): 683,
                     ("A.6", "A.7"): 688,
                     ("A.7", "A.8"): 691,
                     ("A.8", "A.9"): 700,
                     ("A.9", "A.10"): 709,
                     ("A.10", "A.11"): 713,
                     ("A.11", "A.12"): 714,
                     ("B.1", "B.2"): 738,
                     ("B.2", "B.3"): 745,
                     ("B.3", "B.4"): 764,
                     ("B.4", "B.5"): 773,
                     ("B.5", "B.6"): 781,
                     ("B.6", "B.7"): 783}


def run(*args: str) -> str:
    return subprocess.check_output(args, text=True, encoding="utf-8", errors="replace")


def roman(n: int) -> str:
    result = ""
    for value, letter in [(1000, "m"), (900, "cm"), (500, "d"), (400, "cd"),
                          (100, "c"), (90, "xc"), (50, "l"), (40, "xl"),
                          (10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i")]:
        result += letter * (n // value)
        n %= value
    return result


def contents() -> dict:
    info = run("pdfinfo", str(PDF))
    page_count = int(re.search(r"^Pages:\s+(\d+)", info, re.M).group(1))
    outline = run("mutool", "show", str(PDF), "outline")
    text = run("pdftotext", "-raw", str(PDF), "-")
    pages = text.split("\f")[:-1]
    if len(pages) != page_count:
        raise RuntimeError(f"text pages {len(pages)} != PDF pages {page_count}")

    groups = [{"id": "front", "title": "Front matter", "bookmark_page": 1, "start": 1}]
    entries = []
    seen_section_ids: dict[str, int] = {}
    for title, page_str in MARKER.findall(outline):
        page = int(page_str)
        top = TOP.match(title)
        section = SECTION.match(title)
        if top:
            number, name = top.groups()
            lead = page - 1 if re.match(rf"^{re.escape(number)}\.1\s", pages[page - 2].strip()) else page
            groups.append({"id": number, "title": name, "bookmark_page": page, "start": lead})
        elif title in ("References", "Index"):
            groups.append({"id": title.lower(), "title": title, "bookmark_page": page, "start": page})
        elif section:
            parent, index, name = section.groups()
            raw_id = f"{parent}.{index}"
            seen_section_ids[raw_id] = seen_section_ids.get(raw_id, 0) + 1
            entries.append({"id": raw_id, "printed_id": raw_id, "parent": parent,
                            "title": name, "start": page})
        elif title in ("Contents", "Acknowledgments"):
            entries.append({"id": title.lower(), "parent": "front", "title": title,
                            "start": page})
    # Preserve both entries when the original prints the same section number twice.
    for entry in entries:
        raw_id = entry.get("printed_id")
        if raw_id and seen_section_ids[raw_id] > 1:
            prior = sum(e.get("printed_id") == raw_id and e["start"] < entry["start"] for e in entries)
            entry["id"] = f"{raw_id}{chr(ord('a') + prior)}"
    groups.sort(key=lambda x: x["start"])
    for i, group in enumerate(groups):
        group["end"] = groups[i + 1]["start"] - 1 if i + 1 < len(groups) else page_count
    lookup = {g["id"]: g for g in groups}
    for group in groups:
        child_pages = [e["start"] for e in entries if e["parent"] == group["id"]]
        if child_pages and group["start"] < min(child_pages):
            entries.append({"id": f"{group['id']}.open", "parent": group["id"],
                            "title": f"{group['title']} — opening and contents", "start": group["start"]})
    entries.sort(key=lambda e: e["start"])
    for group in groups:
        children = [e for e in entries if e["parent"] == group["id"]]
        for i, entry in enumerate(children):
            following = children[i + 1] if i + 1 < len(children) else None
            next_start = following["start"] if following else group["end"] + 1
            shared = following and SHARED_BOUNDARIES.get((entry["id"], following["id"])) == next_start
            entry["end"] = max(entry["start"], next_start if shared else next_start - 1)
            # Figure 2.26 concludes 2.6 but floats to physical page 170,
            # after the 2.7 heading on page 169.
            if entry["id"] == "2.6":
                entry["end"] = 170
            # Figures 4.27 and 4.28 finish 4.4 on pages 365–366, while
            # the 4.5 text begins on page 364 beneath the preceding section.
            if entry["id"] == "4.4":
                entry["end"] = 366
    supplements = []
    for gid, listed in SUPPLEMENTS.items():
        group = lookup[gid]
        for title, printed in listed:
            if gid.isdecimal():
                page = int(printed) + 17
            else:
                page = group["bookmark_page"] + int(printed.split("-")[1]) - 1
            supplements.append({"parent": gid, "title": title, "printed_page": printed,
                                "physical_page": page})

    page_rows = []
    duplicate_bodies = {}
    for n, page_text in enumerate(pages, 1):
        group = next(g for g in reversed(groups) if g["start"] <= n)
        gid = group["id"]
        normalized = re.sub(r"\s+", " ", page_text).strip()
        is_unprinted = n < group["bookmark_page"] or not normalized or normalized == "This page intentionally left blank"
        if gid == "front":
            label = roman(n - 1) if 6 <= n <= 17 else ""
        elif gid.isdecimal():
            label = "" if is_unprinted else str(n - 17)
        elif len(gid) == 1 and gid.isalpha():
            label = "" if is_unprinted else f"{gid}-{n - group['bookmark_page'] + 1}"
        elif gid == "references":
            label = "" if is_unprinted else f"R-{n - group['bookmark_page'] + 1}"
        else:
            label = "" if is_unprinted else f"I-{n - group['bookmark_page'] + 1}"
        if len(normalized) >= 100:
            duplicate_bodies.setdefault(hashlib.sha256(normalized.encode()).hexdigest(), []).append(n)
        matching_units = [e["id"] for e in entries if e["parent"] == gid and e["start"] <= n <= e["end"]]
        page_rows.append({"physical_page": n, "printed_page": label, "part": gid,
                          "unit": "|".join(matching_units) if matching_units else gid,
                          "characters": len(normalized), "blank": not bool(normalized)})
    duplicates = [v for v in duplicate_bodies.values() if len(v) > 1]
    return {"pdf": PDF.name, "sha256": hashlib.sha256(PDF.read_bytes()).hexdigest(),
            "physical_pages": page_count, "groups": groups, "sections": entries,
            "pages": page_rows, "supplements": supplements,
            "exact_duplicate_text_pages": duplicates}


def build() -> None:
    data = contents()
    META.mkdir(exist_ok=True)
    (META / "structure.json").write_text(json.dumps({k: v for k, v in data.items() if k != "pages"},
                                               ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    with (META / "page-map.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(data["pages"][0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(data["pages"])
    lines = ["# 全书结构与页码", "", "页码均从 1 开始。物理页见 `page-map.csv`；印刷页为该页实际编号或按相邻页推定。章前的章内目录页计入该章。同页开始的相邻小节共享该物理页，提取后须按实际标题边界裁分；逐页映射的 `unit` 用 `|` 列出两个单元。",
             "", "| 部分 | 英文标题 | 物理页 | 印刷起页 |", "|---|---|---:|---|"]
    rows = {r["physical_page"]: r for r in data["pages"]}
    for g in data["groups"]:
        label = rows[g["bookmark_page"]]["printed_page"]
        lines.append(f"| {g['id']} | {g['title']} | {g['start']}–{g['end']} | {label or '无'} |")
    lines += ["", "## 小节书签", "", "| 小节 | 英文标题 | 物理页 | 印刷页 |",
              "|---|---|---:|---|"]
    for e in data["sections"]:
        lines.append(f"| {e['id']} | {e['title']} | {e['start']}–{e['end']} | {rows[e['start']]['printed_page'] or '无'} |")
    lines += ["", "## 章内目录补充项（书签未列）", "", "这些条目位于上述最后小节的页段内；章审计时逐项核对。",
              "", "| 部分 | 条目 | 印刷起页 | 物理页 |", "|---|---|---|---:|"]
    for e in data["supplements"]:
        lines.append(f"| {e['parent']} | {e['title']} | {e['printed_page']} | {e['physical_page']} |")
    lines += ["", "附录 L 仅有在线正文地址。",
              "", "目录与 PDF 的已知差异见 `pdf-findings.md`。"]
    (META / "structure.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    blanks = [r["physical_page"] for r in data["pages"] if r["blank"]]
    opening_count = sum(e["id"].endswith(".open") for e in data["sections"])
    stats = {"physical_pages": data["physical_pages"], "groups": len(data["groups"]),
             "bookmarked_sections": len(data["sections"]) - opening_count,
             "opening_units": opening_count, "work_units": len(data["sections"]),
             "chapter_supplements": len(data["supplements"]), "empty_text_pages": blanks,
             "exact_duplicate_text_pages_over_100_characters": data["exact_duplicate_text_pages"],
             "sha256": data["sha256"]}
    (META / "inventory.json").write_text(json.dumps(stats, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(stats, ensure_ascii=False))


def extract(unit: str, layout: bool) -> None:
    data = json.loads((META / "structure.json").read_text(encoding="utf-8"))
    item = next((e for e in data["sections"] if e["id"] == unit), None)
    if item is None:
        item = next((g for g in data["groups"] if g["id"] == unit), None)
    if item is None:
        raise SystemExit(f"unknown unit: {unit}")
    out = ROOT / "source" / "units" / f"{unit}.md"
    if out.exists():
        raise SystemExit(f"already exists: {out}")
    mode = "-layout" if layout else "-raw"
    chunks = []
    for p in range(item["start"], item["end"] + 1):
        body = run("pdftotext", "-f", str(p), "-l", str(p), mode, str(PDF), "-").rstrip("\f\n")
        chunks.append(f"<!-- page: {p} -->\n\n{body}\n")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(f"# {unit} {item['title']}\n\n<!-- extraction: {mode}; verify against PDF -->\n\n" +
                   "\n".join(chunks), encoding="utf-8")
    print(out)


def audit(unit: str) -> None:
    data = json.loads((META / "structure.json").read_text(encoding="utf-8"))
    item = next((e for e in data["sections"] if e["id"] == unit), None)
    if item is None:
        item = next((g for g in data["groups"] if g["id"] == unit), None)
    if item is None:
        raise SystemExit(f"unknown unit: {unit}")
    src = ROOT / "source" / "units" / f"{unit}.md"
    dst = ROOT / "translation" / "units" / f"{unit}.md"
    if not src.exists() or not dst.exists():
        raise SystemExit(f"missing source or translation for {unit}")
    s, t = (p.read_text(encoding="utf-8") for p in (src, dst))
    problems = []
    for label, pattern in [("page", r"<!-- page: (\d+) -->"),
                           ("src", r"<!-- src: ([A-Za-z0-9_.-]+) -->")]:
        a, b = re.findall(pattern, s), re.findall(pattern, t)
        if not a or not b or a != b or len(a) != len(set(a)) or len(b) != len(set(b)):
            problems.append(f"{label} markers missing, duplicated, or out of order: source={len(a)}, translation={len(b)}")
    expected = [str(n) for n in range(item["start"], item["end"] + 1)]
    for label, body in [("source", s), ("translation", t)]:
        actual = re.findall(r"<!-- page: (\d+) -->", body)
        if actual != expected:
            problems.append(f"{label}: page coverage differs from expected {item['start']}–{item['end']}")
    for label, body in [("source", s), ("translation", t)]:
        if len(re.findall(r"^```", body, re.M)) % 2:
            problems.append(f"{label}: unpaired code fence")
    fence = re.compile(r"^```[^\n]*\n.*?^```[ \t]*$", re.M | re.S)
    source_code, translated_code = fence.findall(s), fence.findall(t)
    if source_code != translated_code:
        problems.append(f"code blocks differ: source={len(source_code)}, translation={len(translated_code)}")
    if re.search(r"(?:TODO|TBD|FIXME|__KEEP_[A-Za-z0-9_]+__)", t):
        problems.append("unresolved placeholder in translation")
    for kind in ("Figure", "Table", "Equation", "Example"):
        ids = set(re.findall(rf"\b{kind}\s+([1-7A-M][.\-]\d+[a-z]?)\b", s, re.I))
        translated = set(re.findall(rf"(?:{kind}|{dict(Figure='图', Table='表', Equation='式', Example='例')[kind]})\s*([1-7A-M][.\-]\d+[a-z]?)\b", t, re.I))
        if ids - translated:
            problems.append(f"{kind} identifiers absent from translation: {sorted(ids - translated)}")
    for relative in re.findall(r"!\[[^]]*\]\(([^)]+)\)", t):
        if not (dst.parent / relative).exists():
            problems.append(f"missing image: {relative}")
    source_images = re.findall(r"!\[[^]]*\]\(([^)]+)\)", s)
    target_images = re.findall(r"!\[[^]]*\]\(([^)]+)\)", t)
    if source_images != target_images:
        problems.append("source and translation image references differ")
    source_units = re.split(r"<!-- src: [A-Za-z0-9_.-]+ -->", s)[1:]
    target_units = re.split(r"<!-- src: [A-Za-z0-9_.-]+ -->", t)[1:]
    for i, (source_unit, target_unit) in enumerate(zip(source_units, target_units), 1):
        source_rows = re.findall(r"^\|.*\|\s*$", source_unit, re.M)
        target_rows = re.findall(r"^\|.*\|\s*$", target_unit, re.M)
        if not source_rows and not target_rows:
            continue
        if len(source_rows) != len(target_rows):
            problems.append(f"table row count differs in source unit {i}")
        def table_numbers(rows: list[str]) -> list[str]:
            text = "\n".join(rows)
            text = re.sub(r"(?<=\d),(?=\d{3}\b)", "", text)
            return re.findall(r"\d+(?:\.\d+)?%?", text)
        if table_numbers(source_rows) != table_numbers(target_rows):
            problems.append(f"table numbers differ in source unit {i}")
    report = ROOT / "reports" / f"audit-{unit}.md"
    report.parent.mkdir(exist_ok=True)
    report.write_text(f"# {unit} 结构审计\n\n" + ("\n".join(f"- {p}" for p in problems) if problems else "结构检查通过。") +
                      "\n\n此检查不能证明译文语义准确；逐句审查需另记。\n", encoding="utf-8")
    print(report, "FAIL" if problems else "PASS")
    if problems:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("build")
    ex = sub.add_parser("extract")
    ex.add_argument("unit")
    ex.add_argument("--layout", action="store_true")
    au = sub.add_parser("audit")
    au.add_argument("unit")
    args = parser.parse_args()
    if args.command == "build":
        build()
    elif args.command == "extract":
        extract(args.unit, args.layout)
    else:
        audit(args.unit)
