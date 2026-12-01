# Manuscript

## Files

| File | Description |
|---|---|
| `paper.md` | Single source of truth for the manuscript (Markdown) |
| `STATISTIKA_UAS_revised.docx` | Generated Word manuscript (latest build) |
| `STATISTIKA_UAS_revised.pdf` | Latest PDF export for review |
| `STATISTIKA_UAS_draft.pdf` | Earlier draft PDF (archived locally) |
| `STATISTIKA_UAS_final.pdf` | Earlier final PDF from the group (archived) |
| `FIGURE_PLACEMENT.md` | Exact figure/table placement and replacement workflow |
| `PAPER_STRUCTURE_CHECKLIST.md` | Mapping to `Paper Structure.docx` |

## Build

```bash
python scripts/build_paper_docx.py
```

The builder reads `paper.md`, embeds figures from `figures/`, and inserts a
visible placeholder when an image file is missing. Do not edit the DOCX
manually; edit `paper.md` and rebuild.

## What the builder handles

- A4 page, 2.54 cm margins, Times New Roman 12 pt, 1.5 line spacing.
- Cover page, running header, page numbers, first-page header suppression.
- Heading hierarchy, justified body text, first-line indents.
- Abstract and references with different spacing/indent rules.
- Markdown tables (header shading, repeated header row, no row splitting).
- Markdown images (`![caption](path)`) with captions; the builder sets a 16 cm maximum width automatically.
- Display equations (`$$...$$`) in Cambria Math.
- Fenced code blocks (shaded monospaced boxes).
- Figure placeholders when a file is missing.
- Table notes (`*Catatan...*`) and captions (`**Tabel ...**`).

## Before submission

1. Verify the group metadata in the YAML front matter (already filled for Kelompok 4).
2. Complete the 20% manual annotation and update Cohen's κ.
3. Replace `figures/figure_c1_example_posts.png`.
4. Rebuild the DOCX and check the PDF.
5. Update `CITATION.cff` and the repository URL.
