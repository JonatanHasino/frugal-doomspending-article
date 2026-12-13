"""Build a clean, submission-ready DOCX manuscript from Markdown.

The Markdown file is the single source of truth.  The builder supports the small
subset of Markdown used by ``docs/paper/paper.md`` plus a few directives:

    @@FIGURE path="figures/..." caption="Gambar 1. ..." width_cm=16
    @@TABLE_CAPTION Tabel 1. ...
    @@NOTE Catatan. ...
    @@EQUATION kappa = ...
    @@PAGEBREAK

If a figure file is missing, a clearly marked placeholder box is inserted at the
correct location so the manuscript can be reviewed before final screenshots are
available.
"""

from __future__ import annotations

import re
from pathlib import Path

from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

from .config import PAPER_DOCX, PAPER_MD, PROJECT_ROOT

BODY_FONT = "Times New Roman"
MONO_FONT = BODY_FONT
INK = RGBColor(0x00, 0x00, 0x00)
MUTED = RGBColor(0x00, 0x00, 0x00)
ACCENT = RGBColor(0x00, 0x00, 0x00)
TABLE_HEADER_FILL = "E7E6E6"
PLACEHOLDER_FILL = "F2F2F2"

_INLINE_RE = re.compile(r"(\*\*.+?\*\*|\*[^*]+?\*|`[^`]+?`|\[[^\]]+?\]\([^)]+?\))")
_FIGURE_RE = re.compile(
    r'@@FIGURE\s+path="(?P<path>[^"]+)"\s+caption="(?P<caption>[^"]+)"'
    r"(?:\s+width_cm=(?P<width>[0-9.]+))?"
)
_IMAGE_RE = re.compile(
    r"^!\[(?P<caption>[^\]]+)\]\((?P<path>[^)]+)\)(?:\{width=(?P<width>[0-9.]+)cm\})?$"
)
_TABLE_SEPARATOR_RE = re.compile(r"^\|?[\s:|-]+\|?$")
_NUMBERED_RE = re.compile(r"^(\d+)\.\s+(.*)$")


# --------------------------------------------------------------------------- #
# Low-level Word helpers
# --------------------------------------------------------------------------- #
def _set_run_font(
    run,
    name: str = BODY_FONT,
    size: float | None = None,
    color: RGBColor | None = None,
    **kwargs,
) -> None:
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)
    if size is not None:
        run.font.size = Pt(size)
    if color is not None:
        run.font.color.rgb = color
    for key, value in kwargs.items():
        setattr(run.font, key, value)


def _set_cell_shading(cell, fill: str) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    shading = OxmlElement("w:shd")
    shading.set(qn("w:val"), "clear")
    shading.set(qn("w:color"), "auto")
    shading.set(qn("w:fill"), fill)
    tc_pr.append(shading)


def _set_cell_borders(cell, color: str = "808080", size: int = 6, dashed: bool = True) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    borders = OxmlElement("w:tcBorders")
    for edge in ("top", "left", "bottom", "right"):
        element = OxmlElement(f"w:{edge}")
        element.set(qn("w:val"), "dashed" if dashed else "single")
        element.set(qn("w:sz"), str(size))
        element.set(qn("w:space"), "0")
        element.set(qn("w:color"), color)
        borders.append(element)
    tc_pr.append(borders)


def _set_cell_margins(
    cell, top: int = 40, start: int = 70, bottom: int = 40, end: int = 70
) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    margins = OxmlElement("w:tcMar")
    for edge, value in (("top", top), ("left", start), ("bottom", bottom), ("right", end)):
        element = OxmlElement(f"w:{edge}")
        element.set(qn("w:w"), str(value))
        element.set(qn("w:type"), "dxa")
        margins.append(element)
    tc_pr.append(margins)


def _set_repeat_table_header(row) -> None:
    tr_pr = row._tr.get_or_add_trPr()
    header = OxmlElement("w:tblHeader")
    header.set(qn("w:val"), "true")
    tr_pr.append(header)


def _set_row_cant_split(row) -> None:
    tr_pr = row._tr.get_or_add_trPr()
    cant_split = OxmlElement("w:cantSplit")
    tr_pr.append(cant_split)


def _keep_table_together(table) -> None:
    for row in table.rows:
        _set_row_cant_split(row)
        if row is table.rows[-1]:
            continue
        for cell in row.cells:
            for paragraph in cell.paragraphs:
                paragraph.paragraph_format.keep_with_next = True


def _set_row_height(row, height_cm: float) -> None:
    tr_pr = row._tr.get_or_add_trPr()
    height = OxmlElement("w:trHeight")
    height.set(qn("w:val"), str(int(height_cm * 567)))
    height.set(qn("w:hRule"), "atLeast")
    tr_pr.append(height)


def _add_page_field(paragraph) -> None:
    run = paragraph.add_run()
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instruction = OxmlElement("w:instrText")
    instruction.set(qn("xml:space"), "preserve")
    instruction.text = " PAGE "
    separate = OxmlElement("w:fldChar")
    separate.set(qn("w:fldCharType"), "separate")
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    run._r.append(begin)
    run._r.append(instruction)
    run._r.append(separate)
    run._r.append(end)


def _add_numpages_field(paragraph) -> None:
    run = paragraph.add_run()
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instruction = OxmlElement("w:instrText")
    instruction.set(qn("xml:space"), "preserve")
    instruction.text = " NUMPAGES "
    separate = OxmlElement("w:fldChar")
    separate.set(qn("w:fldCharType"), "separate")
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    run._r.append(begin)
    run._r.append(instruction)
    run._r.append(separate)
    run._r.append(end)


def _add_bottom_border(paragraph, color: str = "000000", size: int = 6) -> None:
    p_pr = paragraph._p.get_or_add_pPr()
    borders = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), str(size))
    bottom.set(qn("w:space"), "4")
    bottom.set(qn("w:color"), color)
    borders.append(bottom)
    p_pr.append(borders)


# --------------------------------------------------------------------------- #
# Document setup
# --------------------------------------------------------------------------- #
def _setup_document(doc: Document, meta: dict[str, str]) -> None:
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(2.54)
    section.right_margin = Cm(2.54)
    section.header_distance = Cm(1.25)
    section.footer_distance = Cm(1.25)

    normal = doc.styles["Normal"]
    normal.font.name = BODY_FONT
    normal.font.size = Pt(12)
    normal.font.color.rgb = INK
    normal.paragraph_format.line_spacing = 1.5
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    heading_specs = {
        "Heading 1": (16, True, 24, 10),
        "Heading 2": (14, True, 18, 8),
        "Heading 3": (12, True, 12, 6),
    }
    for style_name, (size, bold, before, after) in heading_specs.items():
        style = doc.styles[style_name]
        style.font.name = BODY_FONT
        style.font.size = Pt(size)
        style.font.bold = bold
        style.font.italic = style_name == "Heading 3"
        style.font.color.rgb = INK
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.keep_with_next = True
        style.paragraph_format.line_spacing = 1.15
        style.paragraph_format.alignment = (
            WD_ALIGN_PARAGRAPH.CENTER if style_name == "Heading 1" else WD_ALIGN_PARAGRAPH.LEFT
        )

    for style_name in ("List Bullet", "List Number"):
        style = doc.styles[style_name]
        style.font.name = BODY_FONT
        style.font.size = Pt(12)
        style.paragraph_format.line_spacing = 1.15
        style.paragraph_format.space_after = Pt(3)

    doc.core_properties.title = meta.get("title", "Frugal Living vs. Doom Spending")
    doc.core_properties.author = meta.get("author", "")
    doc.core_properties.subject = "Artikel ilmiah — Statistika"
    doc.core_properties.keywords = (
        "frugal living; doom spending; regresi logistik; analisis sentimen; "
        "Kruskal-Wallis; Pareto; Threads"
    )
    doc.core_properties.comments = (
        "Dihasilkan dari docs/paper/paper.md oleh src/frugal_doom/reporting.py"
    )


def _setup_header_footer(doc: Document, meta: dict[str, str]) -> None:
    section = doc.sections[0]
    section.different_first_page_header_footer = True
    section.header.is_linked_to_previous = False
    section.footer.is_linked_to_previous = False

    header = section.header.paragraphs[0]
    header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = header.add_run(meta.get("running_head", "Frugal Living vs. Doom Spending di Threads"))
    _set_run_font(run, size=9, italic=True, color=MUTED)
    _add_bottom_border(header, color="000000", size=4)

    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = footer.add_run("Halaman ")
    _set_run_font(run, size=9, color=MUTED)
    _add_page_field(footer)
    run = footer.add_run(" dari ")
    _set_run_font(run, size=9, color=MUTED)
    _add_numpages_field(footer)
    for run in footer.runs:
        _set_run_font(run, size=9, color=MUTED)


# --------------------------------------------------------------------------- #
# Inline formatting
# --------------------------------------------------------------------------- #
def _add_inline_runs(paragraph, text: str, size: float | None = None) -> None:
    position = 0
    for match in _INLINE_RE.finditer(text):
        if match.start() > position:
            run = paragraph.add_run(text[position : match.start()])
            _set_run_font(run, size=size)
        token = match.group(0)
        if token.startswith("**") and token.endswith("**"):
            run = paragraph.add_run(token[2:-2])
            _set_run_font(run, size=size, bold=True)
        elif token.startswith("*") and token.endswith("*"):
            run = paragraph.add_run(token[1:-1])
            _set_run_font(run, size=size, italic=True)
        elif token.startswith("`") and token.endswith("`"):
            run = paragraph.add_run(token[1:-1])
            _set_run_font(run, name=MONO_FONT, size=size)
            run.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
        elif token.startswith("["):
            link_match = re.match(r"\[([^\]]+)\]\(([^)]+)\)", token)
            if link_match:
                run = paragraph.add_run(link_match.group(1))
                _set_run_font(run, size=size, underline=True, color=ACCENT)
            else:
                run = paragraph.add_run(token)
                _set_run_font(run, size=size)
        position = match.end()
    if position < len(text):
        run = paragraph.add_run(text[position:])
        _set_run_font(run, size=size)


def _add_caption(doc: Document, text: str, *, figure: bool = False) -> None:
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.first_line_indent = Cm(0)
    paragraph.paragraph_format.space_before = Pt(6 if figure else 8)
    paragraph.paragraph_format.space_after = Pt(8 if figure else 4)
    paragraph.paragraph_format.line_spacing = 1.0
    if not figure:
        paragraph.paragraph_format.keep_with_next = True
    label, separator, rest = text.partition(".")
    if separator:
        run = paragraph.add_run(label + ".")
        _set_run_font(run, size=12, bold=True, italic=False)
        run = paragraph.add_run(rest)
        _set_run_font(run, size=12, italic=True)
    else:
        run = paragraph.add_run(text)
        _set_run_font(run, size=12, italic=True)


def _add_note(doc: Document, text: str) -> None:
    paragraph = doc.add_paragraph()
    paragraph.paragraph_format.first_line_indent = Cm(0)
    paragraph.paragraph_format.space_before = Pt(2)
    paragraph.paragraph_format.space_after = Pt(10)
    paragraph.paragraph_format.line_spacing = 1.0
    paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = paragraph.add_run(text)
    _set_run_font(run, size=10, italic=True, color=MUTED)


def _add_equation(doc: Document, text: str) -> None:
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.first_line_indent = Cm(0)
    paragraph.paragraph_format.space_before = Pt(6)
    paragraph.paragraph_format.space_after = Pt(6)
    paragraph.paragraph_format.line_spacing = 1.0
    run = paragraph.add_run(text)
    _set_run_font(run, name=BODY_FONT, size=12)
    run.font.color.rgb = INK


def _add_code_block(doc: Document, code_lines: list[str]) -> None:
    """Render a fenced code block as a shaded, monospaced box."""
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = table.cell(0, 0)
    cell.width = Cm(16.0)
    table.columns[0].width = Cm(16.0)
    _set_cell_shading(cell, "F7F7F7")
    _set_cell_borders(cell, color="000000", size=4, dashed=False)
    _set_cell_margins(cell, top=90, start=120, bottom=90, end=120)

    first = True
    for line in code_lines:
        paragraph = cell.paragraphs[0] if first else cell.add_paragraph()
        first = False
        paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
        paragraph.paragraph_format.first_line_indent = Cm(0)
        paragraph.paragraph_format.space_before = Pt(0)
        paragraph.paragraph_format.space_after = Pt(0)
        paragraph.paragraph_format.line_spacing = 1.0
        run = paragraph.add_run(line.replace("\t", "    "))
        _set_run_font(run, name=MONO_FONT, size=10)
        run.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


# --------------------------------------------------------------------------- #
# Tables and figures
# --------------------------------------------------------------------------- #
def _parse_table_rows(lines: list[str]) -> list[list[str]]:
    rows: list[list[str]] = []
    for line in lines:
        stripped = line.strip().strip("|")
        cells = [cell.strip() for cell in stripped.split("|")]
        rows.append(cells)
    if len(rows) >= 2 and _TABLE_SEPARATOR_RE.match(lines[1].strip()):
        rows.pop(1)
    width = max(len(row) for row in rows)
    return [row + [""] * (width - len(row)) for row in rows]


def _add_table(doc: Document, rows: list[list[str]]) -> None:
    if not rows:
        return
    table = doc.add_table(rows=len(rows), cols=len(rows[0]))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True
    table_font_size = 8.0 if len(rows[0]) >= 8 else 8.5
    tbl_pr = table._tbl.tblPr
    tbl_w = OxmlElement("w:tblW")
    tbl_w.set(qn("w:w"), "5000")
    tbl_w.set(qn("w:type"), "pct")
    tbl_pr.append(tbl_w)

    for row_index, row in enumerate(rows):
        for col_index, value in enumerate(row):
            cell = table.cell(row_index, col_index)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            _set_cell_margins(cell)
            paragraph = cell.paragraphs[0]
            paragraph.paragraph_format.space_before = Pt(1)
            paragraph.paragraph_format.space_after = Pt(1)
            paragraph.paragraph_format.line_spacing = 1.0
            paragraph.paragraph_format.first_line_indent = Cm(0)
            paragraph.alignment = (
                WD_ALIGN_PARAGRAPH.LEFT
                if col_index == 0 or len(value) > 40
                else WD_ALIGN_PARAGRAPH.CENTER
            )
            _add_inline_runs(paragraph, value, size=table_font_size)
            if row_index == 0:
                for run in paragraph.runs:
                    run.font.bold = True
                _set_cell_shading(cell, TABLE_HEADER_FILL)

    _set_repeat_table_header(table.rows[0])
    _keep_table_together(table)
    for row in table.rows:
        for cell in row.cells:
            for paragraph in cell.paragraphs:
                for run in paragraph.runs:
                    run.font.name = BODY_FONT

    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def _add_placeholder(
    doc: Document,
    missing_path: str,
    caption: str,
    width_cm: float = 16.0,
) -> None:
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = table.cell(0, 0)
    cell.width = Cm(width_cm)
    table.columns[0].width = Cm(width_cm)
    _set_row_height(table.rows[0], 5.5)
    _set_cell_shading(cell, PLACEHOLDER_FILL)
    _set_cell_borders(cell, color="808080", size=6, dashed=True)
    _set_cell_margins(cell, top=120, start=120, bottom=120, end=120)

    paragraph = cell.paragraphs[0]
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.space_before = Pt(12)
    paragraph.paragraph_format.space_after = Pt(2)
    run = paragraph.add_run("PLACEHOLDER GAMBAR")
    _set_run_font(run, size=12, bold=True, color=RGBColor(0x00, 0x00, 0x00))

    paragraph = cell.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.space_after = Pt(2)
    run = paragraph.add_run(f"File: {missing_path}")
    _set_run_font(run, size=10, italic=True, color=MUTED)

    paragraph = cell.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.space_after = Pt(12)
    run = paragraph.add_run("Letakkan gambar final di folder figures/ lalu ganti placeholder ini.")
    _set_run_font(run, size=10, italic=True, color=MUTED)

    _add_caption(doc, caption, figure=True)


def _add_figure(doc: Document, path: str, caption: str, width_cm: float = 16.0) -> None:
    resolved = Path(path)
    if not resolved.is_absolute():
        resolved = PROJECT_ROOT / resolved
    if not resolved.exists():
        _add_placeholder(doc, path, caption, width_cm)
        return

    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.first_line_indent = Cm(0)
    paragraph.paragraph_format.space_before = Pt(6)
    paragraph.paragraph_format.space_after = Pt(2)
    run = paragraph.add_run()
    run.add_picture(str(resolved), width=Cm(width_cm))
    _add_caption(doc, caption, figure=True)


# --------------------------------------------------------------------------- #
# Cover and body
# --------------------------------------------------------------------------- #
def _add_cover(doc: Document, meta: dict[str, str]) -> None:
    for _ in range(3):
        doc.add_paragraph()

    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.space_after = Pt(4)
    run = paragraph.add_run(meta.get("doc_type", "ARTIKEL ILMIAH - STATISTIKA"))
    _set_run_font(run, size=12, bold=True, color=MUTED)

    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.space_before = Pt(10)
    paragraph.paragraph_format.space_after = Pt(8)
    paragraph.paragraph_format.line_spacing = 1.15
    run = paragraph.add_run(meta.get("title", "Judul artikel"))
    _set_run_font(run, size=16, bold=True, color=ACCENT)

    if meta.get("subtitle"):
        paragraph = doc.add_paragraph()
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        paragraph.paragraph_format.space_after = Pt(10)
        paragraph.paragraph_format.line_spacing = 1.15
        run = paragraph.add_run(meta["subtitle"])
        _set_run_font(run, size=14, italic=True, color=MUTED)

    rule = doc.add_paragraph()
    rule.paragraph_format.space_before = Pt(6)
    rule.paragraph_format.space_after = Pt(24)
    _add_bottom_border(rule, color="000000", size=10)

    members = [member.strip() for member in meta.get("members", "").split(";") if member.strip()]
    if members:
        paragraph = doc.add_paragraph()
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        paragraph.paragraph_format.space_after = Pt(3)
        run = paragraph.add_run("Disusun oleh:")
        _set_run_font(run, size=12, bold=True)
        for member in members:
            paragraph = doc.add_paragraph()
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            paragraph.paragraph_format.space_after = Pt(1)
            paragraph.paragraph_format.line_spacing = 1.1
            run = paragraph.add_run(member)
            _set_run_font(run, size=12)
        paragraph = doc.add_paragraph()
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        paragraph.paragraph_format.space_after = Pt(2)
        run = paragraph.add_run(meta.get("author", ""))
        _set_run_font(run, size=12, italic=True, color=MUTED)
        cover_lines = [
            ("Mata kuliah", meta.get("course", "Statistika")),
            ("Dosen pengampu", meta.get("lecturer", "[Nama Dosen]")),
            ("Program studi", meta.get("program", "[Program Studi]")),
            ("Institusi", meta.get("institution", "[Nama Universitas]")),
        ]
    else:
        cover_lines = [
            ("Disusun oleh", meta.get("author", "[Nama Mahasiswa]")),
            ("NIM", meta.get("nim", "[NIM]")),
            ("Mata kuliah", meta.get("course", "Statistika")),
            ("Dosen pengampu", meta.get("lecturer", "[Nama Dosen]")),
            ("Program studi", meta.get("program", "[Program Studi]")),
            ("Institusi", meta.get("institution", "[Nama Universitas]")),
        ]
    for label, value in cover_lines:
        paragraph = doc.add_paragraph()
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        paragraph.paragraph_format.space_after = Pt(2)
        paragraph.paragraph_format.line_spacing = 1.15
        run = paragraph.add_run(f"{label}: ")
        _set_run_font(run, size=12, bold=True)
        run = paragraph.add_run(value)
        _set_run_font(run, size=12)

    for _ in range(3):
        doc.add_paragraph()

    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run(meta.get("date", "November 2026"))
    _set_run_font(run, size=12, italic=True, color=MUTED)

    doc.add_page_break()


def _add_body_paragraph(
    doc: Document,
    text: str,
    *,
    abstract: bool = False,
    references: bool = False,
) -> None:
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    paragraph.paragraph_format.space_after = Pt(6)
    if abstract:
        paragraph.paragraph_format.first_line_indent = Cm(0)
        paragraph.paragraph_format.line_spacing = 1.15
        paragraph.paragraph_format.space_after = Pt(4)
        size = 12
    elif references:
        paragraph.paragraph_format.first_line_indent = Cm(-1.27)
        paragraph.paragraph_format.left_indent = Cm(1.27)
        paragraph.paragraph_format.line_spacing = 1.15
        paragraph.paragraph_format.space_after = Pt(6)
        size = 12
    else:
        paragraph.paragraph_format.first_line_indent = Cm(1.27)
        paragraph.paragraph_format.line_spacing = 1.5
        size = 12
    _add_inline_runs(paragraph, text, size=size)


def _add_bullet(doc: Document, text: str) -> None:
    paragraph = doc.add_paragraph(style="List Bullet")
    paragraph.paragraph_format.left_indent = Cm(1.9)
    paragraph.paragraph_format.first_line_indent = Cm(-0.6)
    paragraph.paragraph_format.space_after = Pt(3)
    paragraph.paragraph_format.line_spacing = 1.15
    _add_inline_runs(paragraph, text, size=12)


def _add_numbered(doc: Document, number: str, text: str) -> None:
    paragraph = doc.add_paragraph()
    paragraph.paragraph_format.left_indent = Cm(1.9)
    paragraph.paragraph_format.first_line_indent = Cm(-0.6)
    paragraph.paragraph_format.space_after = Pt(3)
    paragraph.paragraph_format.line_spacing = 1.15
    paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    run = paragraph.add_run(f"{number}. ")
    _set_run_font(run, size=12)
    _add_inline_runs(paragraph, text, size=12)


def _parse_front_matter(text: str) -> tuple[dict[str, str], list[str]]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, lines
    end = None
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            end = index
            break
    if end is None:
        return {}, lines
    meta: dict[str, str] = {}
    for line in lines[1:end]:
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        meta[key.strip()] = value.strip().strip('"').strip("'")
    return meta, lines[end + 1 :]


def _flush_paragraph(
    doc: Document,
    buffer: list[str],
    *,
    abstract: bool,
    references: bool,
) -> None:
    if not buffer:
        return
    text = " ".join(part.strip() for part in buffer).strip()
    if text:
        _add_body_paragraph(doc, text, abstract=abstract, references=references)
    buffer.clear()


def build_paper_docx(
    markdown_path: str | Path = PAPER_MD,
    output_path: str | Path = PAPER_DOCX,
    *,
    meta_overrides: dict[str, str] | None = None,
) -> Path:
    """Build the DOCX manuscript and return its path."""
    markdown_path = Path(markdown_path)
    output_path = Path(output_path)
    text = markdown_path.read_text(encoding="utf-8")
    meta, lines = _parse_front_matter(text)
    if meta_overrides:
        meta.update(meta_overrides)

    doc = Document()
    _setup_document(doc, meta)
    _setup_header_footer(doc, meta)
    _add_cover(doc, meta)

    abstract = False
    references = False
    buffer: list[str] = []
    index = 0

    while index < len(lines):
        raw = lines[index]
        line = raw.rstrip()
        stripped = line.strip()

        if not stripped:
            _flush_paragraph(doc, buffer, abstract=abstract, references=references)
            index += 1
            continue

        if stripped.startswith("```"):
            _flush_paragraph(doc, buffer, abstract=abstract, references=references)
            code_lines: list[str] = []
            index += 1
            while index < len(lines) and not lines[index].strip().startswith("```"):
                code_lines.append(lines[index].rstrip("\n"))
                index += 1
            if index < len(lines):
                index += 1
            _add_code_block(doc, code_lines)
            continue

        if stripped.startswith("|"):
            _flush_paragraph(doc, buffer, abstract=abstract, references=references)
            table_lines = []
            while index < len(lines) and lines[index].strip().startswith("|"):
                table_lines.append(lines[index])
                index += 1
            _add_table(doc, _parse_table_rows(table_lines))
            continue

        if stripped.startswith("### "):
            _flush_paragraph(doc, buffer, abstract=abstract, references=references)
            heading = stripped[4:].strip()
            doc.add_heading(heading, level=2)
            abstract = False
            references = False
            index += 1
            continue

        if stripped.startswith("## "):
            _flush_paragraph(doc, buffer, abstract=abstract, references=references)
            heading = stripped[3:].strip()
            if heading.lower() in {"daftar pustaka", "referensi", "references"}:
                references = True
                abstract = False
                doc.add_page_break()
            elif heading.lower().startswith("lampiran"):
                references = False
                abstract = False
                doc.add_page_break()
            else:
                references = False
                abstract = heading.lower() in {"abstrak", "abstract"}
            heading_paragraph = doc.add_heading(heading, level=1)
            if abstract:
                heading_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
                heading_paragraph.paragraph_format.space_before = Pt(0)
                heading_paragraph.paragraph_format.space_after = Pt(8)
                for run in heading_paragraph.runs:
                    _set_run_font(run, size=14, bold=True)
            index += 1
            continue

        if stripped.startswith("# "):
            _flush_paragraph(doc, buffer, abstract=abstract, references=references)
            doc.add_heading(stripped[2:].strip(), level=1)
            index += 1
            continue

        image_match = _IMAGE_RE.match(stripped)
        if image_match:
            _flush_paragraph(doc, buffer, abstract=abstract, references=references)
            width = float(image_match.group("width") or 16.0)
            _add_figure(
                doc,
                image_match.group("path"),
                image_match.group("caption"),
                width_cm=width,
            )
            index += 1
            continue

        if stripped == "<!-- PAGEBREAK -->":
            _flush_paragraph(doc, buffer, abstract=abstract, references=references)
            doc.add_page_break()
            index += 1
            continue

        if stripped.startswith("$$") and stripped.endswith("$$") and len(stripped) > 4:
            _flush_paragraph(doc, buffer, abstract=abstract, references=references)
            _add_equation(doc, stripped[2:-2].strip())
            index += 1
            continue

        if stripped.startswith("**Tabel ") and stripped.endswith("**"):
            _flush_paragraph(doc, buffer, abstract=abstract, references=references)
            _add_caption(doc, stripped[2:-2].strip())
            index += 1
            continue

        if stripped.startswith("**Gambar ") and stripped.endswith("**"):
            _flush_paragraph(doc, buffer, abstract=abstract, references=references)
            _add_caption(doc, stripped[2:-2].strip(), figure=True)
            index += 1
            continue

        if stripped.startswith("*Catatan.") and stripped.endswith("*"):
            _flush_paragraph(doc, buffer, abstract=abstract, references=references)
            _add_note(doc, stripped[1:-1].strip())
            index += 1
            continue

        if stripped.startswith("@@"):
            _flush_paragraph(doc, buffer, abstract=abstract, references=references)
            if stripped.startswith("@@PAGEBREAK"):
                doc.add_page_break()
            elif stripped.startswith("@@TABLE_CAPTION"):
                _add_caption(doc, stripped[len("@@TABLE_CAPTION") :].strip())
            elif stripped.startswith("@@FIGURE"):
                match = _FIGURE_RE.match(stripped)
                if not match:
                    raise ValueError(f"Malformed figure directive: {stripped}")
                width = float(match.group("width") or 16.0)
                _add_figure(
                    doc,
                    match.group("path"),
                    match.group("caption"),
                    width_cm=width,
                )
            elif stripped.startswith("@@NOTE"):
                _add_note(doc, stripped[len("@@NOTE") :].strip())
            elif stripped.startswith("@@EQUATION"):
                _add_equation(doc, stripped[len("@@EQUATION") :].strip())
            else:
                raise ValueError(f"Unknown directive: {stripped}")
            index += 1
            continue

        if stripped.startswith("- "):
            _flush_paragraph(doc, buffer, abstract=abstract, references=references)
            _add_bullet(doc, stripped[2:].strip())
            index += 1
            continue

        numbered = _NUMBERED_RE.match(stripped)
        if numbered:
            _flush_paragraph(doc, buffer, abstract=abstract, references=references)
            _add_numbered(doc, numbered.group(1), numbered.group(2).strip())
            index += 1
            continue

        if stripped.startswith("> "):
            _flush_paragraph(doc, buffer, abstract=abstract, references=references)
            paragraph = doc.add_paragraph()
            paragraph.paragraph_format.left_indent = Cm(1.27)
            paragraph.paragraph_format.right_indent = Cm(1.27)
            paragraph.paragraph_format.space_after = Pt(6)
            paragraph.paragraph_format.line_spacing = 1.15
            paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            _add_inline_runs(paragraph, stripped[2:].strip(), size=12)
            index += 1
            continue

        if stripped in {"---", "***"}:
            _flush_paragraph(doc, buffer, abstract=abstract, references=references)
            index += 1
            continue

        buffer.append(stripped)
        index += 1

    _flush_paragraph(doc, buffer, abstract=abstract, references=references)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(output_path)
    return output_path


def main() -> None:
    path = build_paper_docx()
    print(f"[OK] Manuscript written to: {path}")


if __name__ == "__main__":
    main()
