# Reproducibility Guide

## 1. Environment

- Python 3.11–3.12; the reference run uses Python 3.12.15.
- Windows 10/11 or Linux.
- No GPU required.
- Runtime on a laptop: about 15–25 seconds with 100 random draws; about 5–8 seconds with 10 draws.

Create and activate a virtual environment:

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# macOS/Linux
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
pip install -e ".[dev]"
```

## 2. One-command reproduction

```bash
python run_pipeline.py --random-draws 100 --build-paper
```

Expected outputs:

| Path | Content |
|---|---|
| `data/processed/analysis_dataset.csv` | 3,171-row analysis dataset |
| `data/annotations/sample_20pct_interrater_template.csv` | 634-row blank annotation template |
| `outputs/tables/table_1_descriptives.md` … `table_b2_zinb.md` | Manuscript tables (CSV + Markdown) |
| `outputs/stats_results.json` | All numeric results |
| `outputs/analysis_summary.md` | Human-readable summary |
| `outputs/run_manifest.json` | Package versions, input hashes, runtime |
| `figures/figure_1_pareto_lorenz.png` … `figure_4_model_diagnostics.png` | Publication figures |
| `docs/paper/STATISTIKA_UAS_revised.docx` | Rebuilt manuscript |

## 3. Expected key numbers (regression test)

The test suite asserts the following values. If a dependency upgrade changes a number, the test will fail and the manuscript must be updated.

| Quantity | Expected |
|---|---:|
| Clean N | 3,171 |
| Doom Spending n | 2,065 |
| Frugal Living n | 1,106 |
| Likes mean | 55.24 |
| Likes skewness | 42.161 |
| Likes excess kurtosis | 2,000.401 |
| Likes top-20% share | 99.52% |
| Likes Gini | 0.9869 |
| χ² | 42.9256 |
| Cramér's V | 0.1163 |
| Kruskal–Wallis H | 55.1633 |
| ε² | 0.0474 |
| Logit OR media | 3.9649 |
| Logit OR Doom | 0.4232 |
| Nagelkerke R² | 0.1069 |
| ROC-AUC | 0.6775 |
| Hosmer–Lemeshow p | 0.0972 |
| NB IRR media | 6.5096 |
| NB IRR Doom | 0.2379 |
| ANOVA F | 9.2257 |
| ANOVA eta-squared | 0.0245 |
| Levene p | 0.0068 |
| Kruskal-Wallis on log engagement H | 39.1744 |
| Simple regression R-squared | 0.0257 |
| Simple regression word_count beta | 0.0108 |
| Multiple regression R-squared | 0.0898 |
| Multiple regression adjusted R-squared | 0.0883 |
| Multiple regression Doom beta | -0.4461 |
| Multiple regression media beta | 0.9435 |
| Multiple regression word_count beta | 0.0131 |
| Delta R-squared | 0.0641 |

## 4. Tests

```bash
pytest
```

Test groups:

- `tests/test_metrics.py`: formatting, Gini, Lorenz, top-share.
- `tests/test_data.py`: cleaning counts, sentiment crosstab, stratified sample.
- `tests/test_analysis.py`: Table 1–13 values; primary outcome event count.
- `tests/test_pipeline_smoke.py`: end-to-end smoke test in a temporary directory.

## 5. Randomness and determinism

- `RANDOM_STATE = 42` in `src/frugal_doom/config.py`.
- Stratified sample uses `random_state=42`.
- Sensitivity random tie-break uses `seed=42 + draw_index`.
- Shapiro–Wilk subsampling would use `default_rng(42)` if n > 5,000; current n = 3,171, so all observations are used.
- No other stochastic components are used in the primary models.

## 6. Data integrity

`outputs/run_manifest.json` records SHA-256 checksums of the two input JSON files. To verify manually:

```bash
python -c "from frugal_doom.data import sha256_file; print(sha256_file('data/raw/doom_spending.json')); print(sha256_file('data/raw/frugal_living.json'))"
```

Compare the output with the `inputs` block in `outputs/run_manifest.json`.

## 7. Rebuilding only the DOCX

```bash
python scripts/build_paper_docx.py
```

The builder reads `docs/paper/paper.md` and embeds figures from `figures/`. If a figure is missing, it inserts a clearly marked placeholder box. After editing `paper.md`, rebuild the DOCX; do not edit the DOCX manually.

## 8. Common issues

### `ModuleNotFoundError: frugal_doom`

Run from the repository root, or install the package:

```bash
pip install -e .
```

`run_pipeline.py` already adds `src/` to `sys.path`, so it works without installation.

### `python-docx` font color error

The builder handles `color` separately from other font attributes. Use the version pinned in `requirements.txt` (`python-docx==1.2.0`).

### Word displays a placeholder instead of a figure

Check that the figure path in `paper.md` exists relative to the repository root, e.g. `figures/figure_1_pareto_lorenz.png`.

### Excel shows mojibake

CSV files are written with UTF-8 BOM (`utf-8-sig`). Open them with Excel’s “Data → From Text/CSV” and select UTF-8 if needed. The Markdown tables are UTF-8 without BOM.

## 9. Regenerating the public anonymised data

If you have the private raw files in `archive/source_data/`:

```bash
python scripts/anonymize_data.py
```

This removes usernames, profile URLs, media URLs, link previews, and quoted posts. The analysis results should remain identical because the pipeline does not use those fields.

## 10. Release checklist

- [ ] Fill author metadata in `paper.md` and `CITATION.cff`.
- [ ] Complete the 20% manual annotation and update κ.
- [ ] Replace `figures/figure_c1_example_posts.png` with anonymised screenshots.
- [ ] Run `python run_pipeline.py --random-draws 100 --build-paper`.
- [ ] Run `pytest`.
- [ ] Check the DOCX in Word/LibreOffice: tables, figures, page numbers.
- [ ] Update the repository URL in `README.md` and `CITATION.cff`.
- [ ] Confirm no usernames or profile URLs remain in `data/raw/`.
