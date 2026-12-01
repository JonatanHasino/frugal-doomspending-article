# Paper Structure Checklist

This checklist maps the revised manuscript to the structure in `docs/reference/Paper Structure.docx` (and `archive/original/Paper Structure_original.docx`).

## Required sections

| Structure component | Present in `paper.md` | Present in `STATISTIKA_UAS_revised.docx` | Notes |
|---|---|---|---|
| Title | ✅ Front matter + cover | ✅ | Descriptive title and subtitle |
| Abstract | ✅ `## Abstrak` (Indonesian) and `## Abstract` (English) | ✅ | Indonesian abstract 246 words; English abstract 249 words (within 150–250) |
| Keywords | ✅ `**Kata kunci:**` and `**Keywords:**` | ✅ | 7 keywords |
| Introduction | ✅ Section 1 (1.1–1.5) | ✅ | Hook, background, problem, objectives, significance, scope, thesis, roadmap |
| Literature Review | ✅ Section 2 (2.1–2.4) | ✅ | Behavioural economics, social comparison, social-media statistics, synthesis |
| Methodology | ✅ Section 3 (3.1–3.6) | ✅ | Design, data, sentiment, reliability, variables, five-stage analysis, software, ethics |
| Results | ✅ Section 4 (4.1–4.7) | ✅ | Tables 1–13, Figures 1–6, sensitivity summary |
| Discussion | ✅ Section 5 (5.1–5.4) | ✅ | Interpretation, literature comparison, implications, limitations |
| Conclusion | ✅ Section 6 | ✅ | Four findings, implications, limitations, future research |
| References | ✅ `## Daftar Pustaka` | ✅ | APA 7 style; hanging indent in DOCX |
| Appendices | ✅ Lampiran A–D | ✅ | Lexicon, sensitivity, reproducibility, figure placeholder, contribution table |

## Additional quality checks

- [x] Title and abstract are consistent with the results.
- [x] All tables are numbered and captioned above the table.
- [x] All figures are numbered and captioned below the figure.
- [x] Table notes define abbreviations and significance thresholds.
- [x] Statistical symbols are consistent: χ², κ, ε², β, OR, IRR, CI, p.
- [x] Decimal comma and thousands dot are used consistently in Indonesian text and tables.
- [x] `p < 0,001` used for very small p-values in tables; exact scientific notation in prose where useful.
- [x] Equations are centered and readable (Unicode math; no raw LaTeX in DOCX).
- [x] No empty headings or stray `$...$` / `\vert{}` fragments from copy-paste.
- [x] References are cited in the text and listed in the bibliography.
- [x] Figure placeholders are clearly marked and located in Appendix C.
- [x] The manuscript explicitly states that Cohen's κ is pending.
- [x] The manuscript distinguishes primary results from sensitivity analyses.
- [x] Limitations are transparent (lexicon, cross-sectional design, no follower metadata, threshold ties).

## Structure deviations (intentional)

- An **English abstract** is added after the Indonesian abstract. This is optional in the reference structure but useful for GitHub and international readers.
- **Appendix A–C** are added. The reference structure allows additional sections such as appendices.
- **Table 7 (AME), Table 8–13 (ANOVA, correlation, regression)** and **Appendix B** are added to improve statistical reporting; the reference structure does not prescribe a fixed number of tables.
- A **cover page** with the group identity is added: Kelompok 4 — AI (Aldo Intelligence), Kelas 3TIMA, Program Studi Teknologi Informasi, Universitas Internasional Batam, dosen Joni Bastian, S.Kom.

## Before submitting

1. Verify the group metadata in the front matter (already filled).
2. Complete the 20% manual annotation and report Cohen's κ.
3. Replace `figures/figure_c1_example_posts.png`.
4. Rebuild the DOCX with `python scripts/build_paper_docx.py`.
5. Check the DOCX in Word/LibreOffice for table widths, figure placement, and page numbers.
6. Update `CITATION.cff` and the repository URL.
