"""Build the framework (Markdown and Word) from ``text/*.md`` and the requirements register.

Usage: ``uv run python docs/mrm-framework/build_document.py``. Then open the Word file and update
the contents field; Word calculates the page numbers.

Markup in ``text/``: a plain line is a numbered paragraph, ``~`` marks an unnumbered one, ``>``
a box, ``-`` a list item. ``{{GOV-01, GOV-02}}`` becomes a basis line with the sources of those
requirements.
Edit the text files or the register, never the generated framework.
"""

from __future__ import annotations

import re
from pathlib import Path

from check_citations import CITE, DOC, SI_ONLY, requirements
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from docx.text.paragraph import Paragraph
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
OUT = HERE / "model-risk-management-framework"
FIGURES = HERE / "figures"
TITLE = "Model Risk Management Framework"
SUBTITLE = "Credit risk models"
NAVY, GREY, LIGHT = "1F3864", "595959", "E9EEF6"
FONT = "Calibri"
WIDTH = 16.4  # usable text width in cm

DISCLAIMER = (
    "Personal open-source project. Not affiliated with any employer or supervisor. Not legal or "
    "regulatory advice. Written with AI assistance from public texts; always check the official "
    "texts before relying on any statement. “The Bank” is a generic institution, not a real one."
)
CONTROL = [
    ["Item", "Entry"],
    ["Document type", "Level 1 policy"],
    ["Version and status", "1.0, draft for expert review"],
    ["Rules as of", "1 January 2027"],
    ["Framework owner", "Chief Risk Officer"],
    ["Prepared by", "Head of Model Risk Management"],
    ["Approved by", "Management Body [date to be completed]"],
    ["Applies to", "The Bank and all entities in its prudential consolidation"],
    ["Next review", "12 months after approval"],
]
HISTORY = [
    ["Version", "Date", "Change", "Approved by"],
    ["1.0 draft", "December 2026", "First version", "Pending"],
]
ADAPT = (
    "This is a generic reference framework. An institution that adopts it should replace "
    "“the Bank” with its name, map the roles to its own organisation, and calibrate all "
    "thresholds, deadlines and frequencies that are not set by law."
)


# --- text ---------------------------------------------------------------------------------------


def basis(ids: list[str], register: dict[str, dict[str, str]]) -> str:
    """Basis line: provisions grouped by requirement type, then the requirement codes."""
    groups: dict[str, list[str]] = {}
    for i in ids:
        req = register[i]
        kind = req["type"]
        if kind == "Design":
            groups.setdefault("Bank standard", [])
            continue
        name = "law" if kind.startswith("Law") else "supervisory expectation"
        if m := re.search(r"\((\w+)\); Design", kind):
            name += f" for {m[1]}, Bank standard for other models"
        for c in CITE.findall(req["source"]):
            label = name + (", SI" if c[0] in SI_ONLY else "")
            cite = f"{c[0]} {c[1]} {c[2]}{c[3]}"
            if cite not in groups.setdefault(label, []):
                groups[label].append(cite)
    parts = [f"{', '.join(c)} ({label})" if c else label for label, c in groups.items()]
    return f"Basis: {'; '.join(parts)} [{', '.join(ids)}]"


def parse(register: dict[str, dict[str, str]]) -> list[tuple]:
    """Blocks: (kind, ...) with numbering and basis lines resolved."""
    lines: list[str] = []
    for path in sorted((HERE / "text").glob("*.md")):
        lines += path.read_text(encoding="utf8").splitlines() + [""]
    blocks: list[tuple] = []
    chapter = section = None
    count = i = 0
    while i < len(lines):
        line = lines[i]
        i += 1
        if not line.strip():
            continue
        if line.startswith("```"):
            kind = line.strip("`")
            while not lines[i].startswith("```"):
                i += 1
            i += 1
            blocks.append(("figure", "lifecycle" if kind == "mermaid" else "governance"))
            continue
        if line.startswith("#"):
            level = len(line) - len(line.lstrip("#"))
            text = line.lstrip("# ")
            number = re.match(r"(\d+)(?:\.(\d+))?\.? ", text)
            if level <= 2:
                chapter, section = (number[1] if number and level == 2 else None), None
            elif number and number[2]:
                section = number[2]
            count = 0
            blocks.append(("heading", level, text))
            continue
        if line.startswith("|"):
            rows = [line]
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(lines[i])
                i += 1
            cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
            blocks.append(("table", [cells[0], *cells[2:]]))
            continue
        tags = re.search(r"\s*\{\{(.+?)\}\}\s*$", line)
        ref = basis(tags[1].split(", "), register) if tags else ""
        text = line[: tags.start()] if tags else line
        if text.startswith("- "):
            blocks.append(("bullet", text[2:], ref))
        elif text.startswith("> "):
            blocks.append(("box", text[2:]))
        elif text.startswith("~ ") or chapter is None:
            blocks.append(("plain", text.removeprefix("~ "), ref))
        else:
            count += 1
            number = ".".join(x for x in (chapter, section, str(count)) if x)
            blocks.append(("para", number, text, ref))
    return blocks


def markdown(blocks: list[tuple]) -> str:
    def table(rows: list[list[str]]) -> str:
        body = [f"| {' | '.join(r)} |" for r in rows]
        return "\n".join([body[0], "|" + "---|" * len(rows[0]), *body[1:]])

    out = [
        "<!-- Generated by build_document.py from text/ and requirements-register.md. -->",
        f"# {TITLE}",
        f"**{SUBTITLE}**",
        f"> **Disclaimer.** {DISCLAIMER}",
        table(CONTROL),
        table(HISTORY),
        ADAPT,
        "Also available as a [Word document](model-risk-management-framework.docx). "
        "Companion files: [requirements register](requirements-register.md), "
        "[traceability matrix](traceability-matrix.csv).",
    ]
    captions = {"governance": "Governance structure", "lifecycle": "Model lifecycle"}
    previous = ""
    for b in blocks:
        kind = b[0]
        if kind == "heading":
            text = f"{'#' * b[1]} {b[2]}"
        elif kind == "table":
            text = table(b[1])
        elif kind == "figure":
            text = f"![{captions[b[1]]}](figures/{b[1]}.png)"
        elif kind == "box":
            text = f"> {b[1]}"
        elif kind == "bullet":
            text = f"- {b[1]}" + (f" *{b[2]}*" if b[2] else "")
        else:
            body = f"**{b[1]}** {b[2]}" if kind == "para" else b[1]
            text = body + (f"<br>*{b[-1]}*" if b[-1] else "")
        if kind == "bullet" and previous == "bullet":
            out[-1] += "\n" + text
        else:
            out.append(text)
        previous = kind
    return "\n\n".join(out) + "\n"


# --- figures ------------------------------------------------------------------------------------


def draw_figures() -> None:
    FIGURES.mkdir(exist_ok=True)
    bold = ImageFont.truetype("calibrib.ttf", 34)
    small = ImageFont.truetype("calibri.ttf", 28)
    navy, light, white = f"#{NAVY}", f"#{LIGHT}", "white"

    def box(d, x, y, w, h, title, sub="", dark=False):
        d.rounded_rectangle((x, y, x + w, y + h), 14, fill=navy if dark else light, outline=navy)
        colour = white if dark else navy
        lines = [(t, bold) for t in title.split("\n")] + [(s, small) for s in sub.split("\n") if s]
        top = y + (h - 40 * len(lines)) / 2
        for text, font in lines:
            d.text((x + w / 2, top + 20), text, fill=colour, font=font, anchor="mm")
            top += 40

    def arrow(d, points, dashed=False):
        d.line(points, fill=navy, width=4)
        (x0, y0), (x1, y1) = points[-2:]
        dx, dy = (x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0)
        d.polygon(
            [
                (x1, y1),
                (x1 - 16 * dx - 9 * dy, y1 - 16 * dy - 9 * dx),
                (x1 - 16 * dx + 9 * dy, y1 - 16 * dy + 9 * dx),
            ],
            fill=navy,
        )

    img = Image.new("RGB", (1800, 1010), "white")
    d = ImageDraw.Draw(img)
    box(d, 330, 20, 1140, 130, "Management Body", "Risk Committee and Audit Committee", True)
    box(d, 330, 220, 760, 120, "Senior management", "Chief Risk Officer")
    box(d, 330, 410, 760, 120, "Model Risk Committee", "Chaired by the Chief Risk Officer")
    names = [
        ("Owners, users,\nnon-IRB developers", "First line"),
        ("CRCU and\nIRB development", "Risk control"),
        ("MRM function", "Second line"),
        ("Validation function", "Second line"),
    ]
    for n, (title, sub) in enumerate(names):
        x = 20 + n * 355
        box(d, x, 700, 335, 170, title, sub)
        d.line([(x + 167, 700), (x + 167, 615)], fill=navy, width=4)
    box(d, 1450, 700, 330, 170, "Internal Audit", "Third line")
    d.line([(187, 615), (1252, 615)], fill=navy, width=4)
    d.line([(710, 615), (710, 530)], fill=navy, width=4)
    arrow(d, [(710, 410), (710, 340)])
    arrow(d, [(710, 220), (710, 150)])
    arrow(d, [(1300, 700), (1300, 280), (1090, 280)])
    arrow(d, [(1615, 700), (1615, 85), (1470, 85)])
    d.text(
        (900, 940),
        "The validation function reports directly to senior management. "
        "Internal Audit reports directly to the Management Body.",
        fill=f"#{GREY}",
        font=small,
        anchor="mm",
    )
    img.save(FIGURES / "governance.png", dpi=(280, 280))

    img = Image.new("RGB", (1800, 560), "white")
    d = ImageDraw.Draw(img)
    stages = [
        "1\nInitiation",
        "2\nDevelopment",
        "3\nValidation",
        "4\nApproval",
        "5\nImplemen-\ntation",
        "6\nUse and\nmonitoring",
        "7\nRetirement",
    ]
    for n, s in enumerate(stages):
        x = 20 + n * 256
        box(d, x, 150, 215, 170, s, dark=n in (2, 3))
        if n < 6:
            arrow(d, [(x + 215, 235), (x + 254, 235)])
    arrow(d, [(1407, 320), (1407, 420), (383, 420), (383, 322)])
    d.text((895, 450), "Model change", fill=navy, font=small, anchor="mm")
    arrow(d, [(1370, 150), (1370, 70), (639, 70), (639, 148)])
    d.text((1005, 40), "Periodic and triggered validation", fill=navy, font=small, anchor="mm")
    d.text(
        (900, 525),
        "Dark boxes: independent control and decision points",
        fill=f"#{GREY}",
        font=small,
        anchor="mm",
    )
    img.save(FIGURES / "lifecycle.png", dpi=(280, 280))


# --- Word ---------------------------------------------------------------------------------------


def element(tag: str, **attrs: str):
    e = OxmlElement(tag)
    for k, v in attrs.items():
        e.set(qn(f"w:{k}"), v)
    return e


def shade(cell, colour: str) -> None:
    cell._tc.get_or_add_tcPr().append(element("w:shd", val="clear", color="auto", fill=colour))


def runs(p: Paragraph, text: str, **font) -> None:
    for part in re.split(r"(\*\*.+?\*\*)", text):
        if not part:
            continue
        run = p.add_run(part.strip("*") if part.startswith("**") else part)
        run.bold = True if part.startswith("**") else font.get("bold")
        if "color" in font:
            run.font.color.rgb = RGBColor.from_string(font["color"])


def field(p: Paragraph, code: str, placeholder: str = "") -> None:
    for kind in ("begin", None, "separate", "text", "end"):
        run = p.add_run(placeholder if kind == "text" else "")
        if kind is None:
            instr = element("w:instrText")
            instr.set(qn("xml:space"), "preserve")
            instr.text = code
            run._r.append(instr)
        elif kind != "text":
            run._r.append(element("w:fldChar", fldCharType=kind))


def styles(doc) -> None:
    st = doc.styles
    base = st["Normal"]
    base.font.name, base.font.size = FONT, Pt(11)
    base.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    base.paragraph_format.space_after = Pt(6)
    base.paragraph_format.line_spacing = 1.05
    spec = {1: (20, 0, 12), 2: (16, 20, 8), 3: (12.5, 14, 4)}
    for level, (size, before, after) in spec.items():
        s = st[f"Heading {level}"]
        s.font.name, s.font.size, s.font.bold = FONT, Pt(size), True
        s.font.color.rgb = RGBColor.from_string(NAVY)
        s.element.rPr.rFonts.set(qn("w:asciiTheme"), FONT)
        for a in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
            s.element.rPr.rFonts.attrib.pop(qn(f"w:{a}"), None)
        s.element.rPr.rFonts.set(qn("w:hAnsi"), FONT)
        fmt = s.paragraph_format
        fmt.space_before, fmt.space_after, fmt.keep_with_next = Pt(before), Pt(after), True

    def new(name, size, colour=None, left=0.0, hanging=0.0, before=0.0, after=6.0, parent="Normal"):
        s = st.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        s.base_style = st[parent]
        s.font.size = Pt(size)
        if colour:
            s.font.color.rgb = RGBColor.from_string(colour)
        f = s.paragraph_format
        f.left_indent, f.first_line_indent = Cm(left), Cm(-hanging)
        f.space_before, f.space_after = Pt(before), Pt(after)
        return s

    new("Policy Paragraph", 11, left=1.5, hanging=1.5)
    st["Policy Paragraph"].paragraph_format.tab_stops.add_tab_stop(Cm(1.5))
    new("Basis", 8.5, GREY, left=1.5, after=8)
    new("Policy Box", 11, left=0.4, before=4, after=10)
    ppr = st["Policy Box"].element.get_or_add_pPr()
    border = element("w:pBdr")
    border.append(element("w:left", val="single", sz="24", space="8", color=NAVY))
    ppr.insert_element_before(border, "w:shd", "w:tabs", "w:spacing", "w:ind", "w:jc")
    ppr.insert_element_before(
        element("w:shd", val="clear", color="auto", fill=LIGHT), "w:tabs", "w:spacing", "w:ind"
    )
    new("Table Text", 9, after=0)
    st["Table Text"].paragraph_format.line_spacing = 1.0
    st["List Bullet"].paragraph_format.space_after = Pt(3)


def column_widths(rows: list[list[str]]) -> list[float]:
    """Widths that follow the text, with a floor that fits the longest word."""
    cols = list(zip(*rows, strict=True))
    clean = [[c.replace("**", "") for c in col] for col in cols]
    floor = [
        min(6.0, max(len(w) for c in col for w in c.split() or [""]) * 0.19 + 0.55) for col in clean
    ]
    want = [max(sum(map(len, col)) / len(col), max(map(len, col)) * 0.45) ** 0.8 for col in clean]
    spare = max(WIDTH - sum(floor), 0)
    widths = [f + spare * w / sum(want) for f, w in zip(floor, want, strict=True)]
    return [w * WIDTH / sum(widths) for w in widths]


STATUS = {"Green": "D9EAD3", "Amber": "FFE8B3", "Red": "F4CCCC"}


def add_table(doc, rows: list[list[str]]) -> None:
    table = doc.add_table(len(rows), len(rows[0]))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    borders = element("w:tblBorders")
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        borders.append(element(f"w:{side}", val="single", sz="4", space="0", color="BFBFBF"))
    table._tbl.tblPr.append(borders)
    margins = element("w:tblCellMar")
    for side, w in (("top", "40"), ("left", "90"), ("bottom", "40"), ("right", "90")):
        margins.append(element(f"w:{side}", w=w, type="dxa"))
    table._tbl.tblPr.append(margins)
    widths = column_widths(rows)
    for col, w in zip(table.columns, widths, strict=True):
        col.width = Cm(w)
    raci = rows[0][-1] == "Audit"
    for n, (cells, row) in enumerate(zip(table.rows, rows, strict=True)):
        cells._tr.get_or_add_trPr().append(element("w:cantSplit"))
        if n == 0:
            cells._tr.get_or_add_trPr().append(element("w:tblHeader"))
        for k, (cell, text) in enumerate(zip(cells.cells, row, strict=True)):
            cell.width = Cm(widths[k])
            p = cell.paragraphs[0]
            p.style = "Table Text"
            if n == 0:
                shade(cell, NAVY)
                runs(p, text, bold=True, color="FFFFFF")
            else:
                runs(p, text)
                if text in STATUS:
                    shade(cell, STATUS[text])
            if raci and k:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            if n < min(len(rows) - 1, 3) and len(rows) <= 12 or n == 0:
                p.paragraph_format.keep_with_next = True
    gap = doc.add_paragraph()
    gap.paragraph_format.space_after = Pt(4)
    gap.paragraph_format.line_spacing = Pt(8)


def word(blocks: list[tuple]) -> None:
    doc = Document()
    styles(doc)
    sec = doc.sections[0]
    sec.orientation = WD_ORIENT.PORTRAIT
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.left_margin = sec.right_margin = Cm(2.3)
    sec.top_margin, sec.bottom_margin = Cm(2.4), Cm(2.2)
    sec.different_first_page_header_footer = True
    props = doc.core_properties
    props.title, props.subject = f"{TITLE}: {SUBTITLE}", "Generic reference framework"
    props.author, props.language, props.comments = (
        "RegLens project",
        "en-GB",
        DISCLAIMER.split(" Written")[0],
    )

    head = sec.header.paragraphs[0]
    runs(head, f"{TITLE}  |  Version 1.0, draft", color=GREY)
    foot = sec.footer.paragraphs[0]
    runs(foot, "Generic reference document. Not legal or regulatory advice.    Page ", color=GREY)
    field(foot, "PAGE", "1")
    for p in (head, foot):
        for r in p.runs:
            r.font.size = Pt(8.5)

    for _ in range(7):
        doc.add_paragraph()
    p = doc.add_paragraph()
    runs(p, TITLE, bold=True, color=NAVY)
    p.runs[0].font.size = Pt(32)
    p = doc.add_paragraph()
    runs(p, SUBTITLE, color=GREY)
    p.runs[0].font.size = Pt(18)
    for text in (
        "Level 1 policy",
        "Version 1.0, draft for expert review",
        "Rules as of 1 January 2027",
    ):
        doc.add_paragraph(text)
    for _ in range(9):
        doc.add_paragraph()
    doc.add_paragraph(style="Policy Box").add_run(DISCLAIMER)
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    def title(text: str) -> None:  # front matter that stays out of the contents
        p = doc.add_paragraph()
        runs(p, text, bold=True, color=NAVY)
        p.runs[0].font.size = Pt(16)
        p.paragraph_format.keep_with_next = True

    title("Document control")
    add_table(doc, CONTROL)
    title("Version history")
    add_table(doc, HISTORY)
    title("Using this document")
    doc.add_paragraph(ADAPT)
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    title("Contents")
    field(doc.add_paragraph(), 'TOC \\o "1-2" \\h \\z \\u', "Right-click and choose Update Field.")

    captions = {"governance": "Governance structure", "lifecycle": "Model lifecycle"}
    figure = 0
    for n, b in enumerate(blocks):
        kind = b[0]
        follows = blocks[n + 1][0] if n + 1 < len(blocks) else ""
        if kind == "heading":
            level = b[1]
            appendix = b[2].startswith("Appendix ")
            p = doc.add_heading(b[2], level)
            p.paragraph_format.page_break_before = level == 1 or (
                appendix and not b[2].startswith("Appendix A.") and b[2][9] in "BCDEFGHJ"
            )
        elif kind == "table":
            add_table(doc, b[1])
        elif kind == "figure":
            figure += 1
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.keep_with_next = True
            shape = p.add_run().add_picture(str(FIGURES / f"{b[1]}.png"), width=Cm(15.8))
            shape._inline.docPr.set("descr", captions[b[1]])
            p = doc.add_paragraph(style="Basis")
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            runs(p, f"Figure {figure}. {captions[b[1]]}")
        elif kind == "box":
            runs(doc.add_paragraph(style="Policy Box"), b[1])
        elif kind == "bullet":
            p = doc.add_paragraph(style="List Bullet")
            p.paragraph_format.left_indent, p.paragraph_format.first_line_indent = Cm(2.1), Cm(-0.6)
            runs(p, b[1])
            if b[2]:
                p.add_run().add_break()
                r = p.add_run(b[2])
                r.font.size, r.font.color.rgb = Pt(8.5), RGBColor.from_string(GREY)
                p.paragraph_format.space_after = Pt(6)
            if follows != "bullet":
                p.paragraph_format.space_after = Pt(9)
        else:
            if kind == "para":
                p = doc.add_paragraph(style="Policy Paragraph")
                r = p.add_run(f"{b[1]}\t")
                r.font.color.rgb = RGBColor.from_string(NAVY)
                runs(p, b[2])
            else:
                p = doc.add_paragraph()
                runs(p, b[1])
            if b[-1]:
                p.paragraph_format.space_after = Pt(1)
                p.paragraph_format.keep_with_next = True
                p = doc.add_paragraph(b[-1], style="Basis")
            if follows in ("table", "bullet", "figure", "box"):
                p.paragraph_format.keep_with_next = True
    doc.save(f"{OUT}.docx")


def main() -> None:
    register = {r["id"]: r for r in requirements(DOC.read_text(encoding="utf8"))}
    blocks = parse(register)
    draw_figures()
    Path(f"{OUT}.md").write_text(markdown(blocks), encoding="utf8", newline="\n")
    word(blocks)
    print(f"{len(blocks)} blocks, {sum(b[0] == 'para' for b in blocks)} numbered paragraphs")


if __name__ == "__main__":
    main()
