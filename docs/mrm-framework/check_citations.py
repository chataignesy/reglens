"""Check every citation in the framework and its register; generate the traceability matrix.

Run ``fetch_sources.py`` and ``build_document.py`` first; the core sources
must be parsed as well. Usage::

    uv run python docs/mrm-framework/check_citations.py [--show PATH]

It proves that each cited provision *exists* and that IDs, types and scopes are well formed. Whether
the wording reflects the source needs a human read: ``--show`` writes each requirement next to its
source text for that purpose. Exit code 1 if anything fails.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from functools import cache
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parents[1]
DOC = HERE / "requirements-register.md"
FRAMEWORK = HERE / "model-risk-management-framework.md"
MATRIX = HERE / "traceability-matrix.csv"
CORPUS = ROOT / "data" / "processed" / "chunks"
EXTRA = ROOT / "data" / "mrm"

# key -> (kind, source id, chapter or first line of the numbered guidelines, level)
SOURCES: dict[str, tuple[str, str, str | None, str]] = {
    "CRR": ("corpus", "crr3-consolidated", None, "Law"),
    "RTS-AM": ("corpus", "rts-irb-assessment", None, "Law"),
    "EBA-PDLGD": ("corpus", "eba-gl-pd-lgd", None, "Expectation"),
    "EBA-DOD": ("corpus", "eba-gl-dod", None, "Expectation"),
    "EBA-LOM": ("corpus", "eba-gl-lom", None, "Expectation"),
    "ECB-IM GT": ("corpus", "ecb-guide-internal-models", "b1", "Expectation"),
    "ECB-IM CR": ("corpus", "ecb-guide-internal-models", "b2", "Expectation"),
    "CRD": ("extra", "crd-consolidated", None, "Law"),
    "AIA": ("extra", "ai-act-consolidated", None, "Law"),
    "EBA-IG": (
        "pdf",
        "eba-gl-internal-governance",
        "17. The proportionality",
        "Expectation",
    ),
    "EBA-SREP": ("pdf", "eba-gl-srep", None, "Expectation"),
    "EBA-ECL": ("pdf", "eba-gl-ecl", None, "Expectation"),
    "EBA-ST": ("pdf", "eba-gl-stress-testing", None, "Expectation"),
    "ECB-ICAAP": ("pdf", "ecb-guide-icaap", None, "Expectation"),
}
SI_ONLY = {"ECB-IM GT", "ECB-IM CR", "ECB-ICAAP"}
TYPES = {"Law", "Expectation", "Design"}
MODELS = {"All", "IRB", "ECL", "Scoring", "Valuation", "ICAAP", "Stress", "AI"}
KEYS = "|".join(re.escape(k) for k in sorted(SOURCES, key=len, reverse=True))
CITE = re.compile(rf"(?<![\w-])({KEYS}) (Art\.|para\.) (\d+[a-z]*)((?:\(\w+\))*)")


@cache
def rows(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf8").splitlines()]


@cache
def pdf_paragraphs(source: str, start: str | None) -> dict[str, str]:
    """Numbered paragraphs of a PDF text; numbers must rise, which skips lists and footnotes."""
    text = (EXTRA / f"{source}.txt").read_text(encoding="utf8")
    text = text[text.index(start) if start else 0 :]
    text = re.sub(r"\[\[page \d+\]\]", " ", text)
    number = re.compile(r"(?m)^\s*(\d{1,3})\. ?(?=[A-Z‘“])")
    marks = [(int(m[1]), m.start(), m.end()) for m in number.finditer(text)]
    # Longest chain of consecutive numbers = the main numbering of the document.
    best: dict[int, tuple[int, list[tuple[int, int, int]]]] = {}
    for mark in marks:
        length, chain = best.get(mark[0] - 1, (0, []))
        if length + 1 >= best.get(mark[0], (0, []))[0]:
            best[mark[0]] = (length + 1, [*chain, mark])
    chain = max(best.values(), key=lambda item: item[0])[1]
    ends = [m[1] for m in chain[1:]] + [chain[-1][2] + 1500]
    return {
        str(n): re.sub(r"\s+", " ", text[a:end]) for (n, _, a), end in zip(chain, ends, strict=True)
    }


def lookup(key: str, unit: str, number: str, tail: str) -> str | None:
    """Source text of a citation, or None if the provision does not exist."""
    kind, source, extra, _ = SOURCES[key]
    if kind == "pdf" or unit == "para.":
        if kind == "pdf":
            text = pdf_paragraphs(source, extra).get(number)
        else:
            found = [
                r["body"]
                for r in rows(CORPUS / f"{source}.jsonl")
                if r["kind"] == "paragraph"
                and r["paragraph"] == number
                and (extra is None or r["article"] == extra)
            ]
            text = " ".join(found) or None
        if text and tail:
            letter = tail.strip("()")
            if not re.search(rf"(?:^|\s)\(?{letter}[.)]\s", text):
                return None
        return text
    folder, field = (CORPUS, "body") if kind == "corpus" else (EXTRA, "text")
    ref = f"Art. {number}{tail}"
    exact = [r for r in rows(folder / f"{source}.jsonl") if r["ref"] == ref]
    parts = [r for r in rows(folder / f"{source}.jsonl") if r["ref"].startswith(f"{ref}(")]
    if exact or parts:
        return " ".join(r[field] for r in [*exact, *parts])
    # A point can sit inside the text of its parent provision instead of having its own row.
    parent, _, letter = ref.rpartition("(")
    for r in rows(folder / f"{source}.jsonl"):
        if parent and r["ref"] == parent and re.search(rf"(?:^|\s)\({letter[:-1]}\)\s", r[field]):
            return r[field]
    return None


def requirements(text: str) -> list[dict[str, str]]:
    out, section = [], ""
    for line in text.splitlines():
        if line.startswith("#"):
            section = line.lstrip("# ").strip()
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 6 and re.fullmatch(r"[A-Z]{3,4}-\d{2}", cells[0]):
            names = ("id", "requirement", "type", "models", "institutions", "source")
            out.append(dict(zip(names, cells, strict=True)) | {"section": section})
    return out


def check(req: dict[str, str]) -> list[str]:
    problems = []
    kinds = {re.sub(r"\s*\(.*\)", "", t).strip() for t in req["type"].split(";")}
    if not kinds <= TYPES:
        problems.append(f"unknown type {req['type']}")
    if not {m.strip() for m in req["models"].split(",")} <= MODELS:
        problems.append(f"unknown model scope {req['models']}")
    if req["institutions"] not in {"All", "SI", "LSI"}:
        problems.append(f"unknown institution scope {req['institutions']}")
    cites = CITE.findall(req["source"])
    if kinds == {"Design"}:
        return problems + (["design choice with a citation"] if req["source"] != "—" else [])
    if not cites:
        return [*problems, "no citation"]
    leftover = CITE.sub("", req["source"]).replace(";", "").strip()
    if leftover:
        problems.append(f"unparsed source text {leftover!r}")
    levels = {SOURCES[c[0]][3] for c in cites}
    if levels != kinds - {"Design"}:
        problems.append(f"type {kinds} does not match source level {levels}")
    if ({c[0] for c in cites} <= SI_ONLY) != (req["institutions"] == "SI"):
        problems.append("SI scope does not match the sources")
    modal = {
        "Law": r"\bmust\b|[Ss]upervisors verify|\bis required\b|no exemption|still apply",
        "Expectation": r"\bshould\b|is not expected",
    }
    for kind in kinds - {"Design"}:
        if not re.search(modal[kind], req["requirement"]):
            problems.append(f"{kind} without matching wording")
    return problems


def locate(framework: str) -> dict[str, list[str]]:
    """Requirement ID -> framework paragraphs whose basis line names it."""
    out: dict[str, list[str]] = {}
    number = ""
    for line in framework.splitlines():
        if m := re.match(r"(?:#+ |\*\*)(\d+(?:\.\d+)*)\b", line):
            number = m[1]
        for group in re.findall(r"\[((?:[A-Z]{3,4}-\d{2}(?:, )?)+)\]", line):
            for i in group.split(", "):
                if number not in out.setdefault(i, []):
                    out[i].append(number)
    return out


def broken_references(framework: str) -> list[str]:
    """Internal references to chapters, sections and appendices that do not exist."""
    heads = set(re.findall(r"(?m)^#+ (?:Appendix )?([A-Z\d]+(?:\.\d+)?)\.? ", framework))
    refs = re.findall(r"(?:Section|Chapter|Appendix) ([A-Z\d]+(?:\.\d+)?)\b", framework)
    refs += [b for _, b in re.findall(r"Chapters (\d+) (?:to|and) (\d+)", framework)]
    return [f"reference to missing section {x}" for x in sorted(set(refs) - heads)]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--show", type=Path, help="write requirements next to source text")
    args = parser.parse_args()
    text = DOC.read_text(encoding="utf8")
    reqs = requirements(text)
    errors = [f"{r['id']}: {p}" for r in reqs for p in check(r)]
    ids = [r["id"] for r in reqs]
    errors += [f"{i}: duplicate ID" for i in sorted({i for i in ids if ids.count(i) > 1})]
    for a, b in re.findall(r"\b([A-Z]{3,4}-\d{2})(?: to ([A-Z]{3,4}-\d{2}))?", text):
        errors += [
            f"{x}: referenced but not defined"
            for x in (a, b)
            if x and x not in ids and not x.startswith("KRI-")
        ]
    framework = FRAMEWORK.read_text(encoding="utf8")
    where = locate(framework)
    errors += [f"{i}: not used in the framework" for i in ids if i not in where]
    errors += [f"{i}: used in the framework but not in the register" for i in where if i not in ids]
    errors += broken_references(framework)
    cites = list(dict.fromkeys(CITE.findall(text + framework)))
    found = {c: lookup(*c) for c in cites}
    errors += [f"{c[0]} {c[1]} {c[2]}{c[3]}: not in source" for c, t in found.items() if not t]

    with MATRIX.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(
            [
                "requirement_id",
                "framework_paragraph",
                "requirement",
                "type",
                "models",
                "institutions",
                "source",
                "provision",
                "source_id",
            ]
        )
        for r in reqs:
            base = [
                r["id"],
                ", ".join(where.get(r["id"], [])),
                r["requirement"],
                r["type"],
                r["models"],
                r["institutions"],
            ]
            linked = CITE.findall(r["source"]) or [None]
            for c in linked:
                ref = [c[0], f"{c[1]} {c[2]}{c[3]}", SOURCES[c[0]][1]] if c else ["", "", ""]
                writer.writerow(base + ref)
    if args.show:
        blocks = []
        for r in reqs:
            for c in CITE.findall(r["source"]):
                blocks.append(
                    f"## {r['id']} [{r['type']}] {r['requirement']}\n"
                    f"   {c[0]} {c[1]} {c[2]}{c[3]}: {found[c]}\n"
                )
        args.show.write_text("\n".join(blocks), encoding="utf8")
    design = sum(r["type"] == "Design" for r in reqs)
    print(
        f"{len(reqs)} requirements ({design} design choices), {len(cites)} distinct citations, "
        f"{len(errors)} problems"
    )
    print("\n".join(errors))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
