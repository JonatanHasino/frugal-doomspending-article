# Assignment Compliance Checklist

Mapping of the revised manuscript and repository to `Ketentuan Jurnal Statistika dan Probabilitas - Ganjil 2026-2027.docx`.

## 1. Topic and research questions (10%)

| Requirement | Where |
|---|---|
| Relevant, contextual topic | Financial behaviour on Threads (frugal living vs. doom spending) |
| Research questions | `paper.md` §1.2, RQ1–RQ4 plus the ANOVA/regression extension |
| Dependent/independent variables and scales | `paper.md` §3.3; nominal, ordinal-free design, ratio and interval outcomes |
| H0 and H1 for each analysis | `paper.md` §1.2: H0a/H1a through H0g/H1g |
| Testable with course methods | Chi-Square, one-way ANOVA vs. Kruskal–Wallis, Pearson/Spearman, simple and multiple linear regression, logistic regression as an additional analysis |

## 2. Data collection and preparation (20%)

| Requirement | Where |
|---|---|
| Self-collected data via scraping | 3,271 raw public Threads posts; 3,171 clean posts; scrape date 21 November 2026; §3.1 |
| Minimum 100 rows | 3,171 rows, far above the minimum |
| Population, sample, sampling technique, source, time | `paper.md` §3.1 |
| Scraping instrument | Original scraping script is part of the group's work files; the repository includes the raw JSON export, anonymiser, and full analysis code. See `docs/DATA_COLLECTION.md` and `data/raw/`. |
| Data cleaning | Duplicate IDs = 0; 100 posts with `word_count < 2` removed (30 empty); §3.1 |
| Missing values | None in text/engagement fields; empty count fields treated as zero; §3.1 |
| Outlier detection/handling | IQR detection (15.61% likes, 4.23% replies, 11.67% engagement); retained as genuine viral posts; robust methods and `log1p` used; §3.1 |
| Categorical encoding | `is_doom`, `sent_Positif`, `sent_Negatif`, `has_media`; §3.1/§3.3 |
| Descriptive statistics | Table 1, Table 8 |
| Visualisations | Figure 1 (Lorenz/bar), Figure 2 (boxplot), Figure 5 (histogram, scatter, boxplot, bar), Figure 6 (residual diagnostics) |

## 3. Inferential statistics (30%)

| Requirement | Where |
|---|---|
| Chi-Square independence | §4.3; Table 2; χ²(2) = 42.9256; p = 4.77 × 10⁻¹⁰; Cramér's V = 0.1163 |
| ANOVA one-way | §4.6.1; Table 9; F(3, 1.101) = 9.2257; p = 4.98 × 10⁻⁶; η² = 0.0245 |
| ANOVA vs. Kruskal–Wallis comparison | §4.6.1; Levene p = 0.0068; KW H(3) = 39.1744; p < 0.001; decision uses KW because assumptions fail |
| Post-hoc | Tukey HSD (Table 10); Dunn's test for replies (Table 4) |
| Correlation | §4.6.2; Table 11; Pearson r = 0.1603; Spearman ρ = 0.1843 for word count vs. log engagement |
| Simple linear regression | §4.6.3; Table 12; B = 0.0108; R² = 0.0257; F = 83.597; p = 1.06 × 10⁻¹⁹ |
| Multiple linear regression | §4.6.3; Table 12; R² = 0.0898; adjusted R² = 0.0883; F(5, 3.165) = 29.597; p = 1.79 × 10⁻²⁹ |
| Logistic regression (additional) | §4.5; Table 5; OR media = 3.9649; OR Doom = 0.4232; AUC = 0.6775 |
| H0/H1, α, test statistic, p, decision, conclusion | §1.2 and §4.2–4.7; α = 0.05 throughout |
| Complete output | SS/df/MS/F/p and η² (Table 9); coefficients, SE, t, p, CI, VIF (Table 12); contingency table (Table 2) |

## 4. Assumptions and model evaluation (15%)

| Assumption/Evaluation | Where |
|---|---|
| Normality | Shapiro–Wilk per metric (Table 1), per group (Table 8), and residuals (Figure 6) |
| Homogeneity of variance | Levene test (Table 9 note); Welch ANOVA reported |
| Linearity | Scatter + OLS/LOWESS (Figure 5B); residual vs. fitted (Figure 6A) |
| Independence | Durbin–Watson = 1.264; noted as a limitation |
| Multicollinearity | VIF 1.0256–1.1839 (Table 12) |
| Residual analysis | Q–Q, scale–location, residual distribution (Figure 6) |
| Model evaluation | R², adjusted R², F, AIC, BIC, RMSE, ΔR² (Table 13) |
| Follow-up when assumptions fail | Kruskal–Wallis/Dunn as primary; HC3 robust SE; log transformation; explicit limitation |

## 5. Interpretation, conclusion, and journal writing (25%)

| Requirement | Where |
|---|---|
| Interpretation linked to literature | §5.1–5.3; Berger & Milkman, Festinger, Kahneman & Tversky, Rozin & Royzman |
| Conclusions answer every research question | §6, five findings |
| Data-based recommendations | §5.3 and §6 |
| Limitations and future research | §5.4 |
| Journal structure | Title, Abstract, Introduction, Literature Review, Methodology, Results, Discussion, Conclusion, References |
| Abstract 150–250 words | Indonesian abstract 249 words; English abstract 247 words |
| APA references, minimum 5 | 30 references, APA 7 style |
| Labelled tables/figures | Tables 1–13, A1, B1–B2, D1; Figures 1–6, C1 |
| Scientific language | Indonesian academic prose with consistent terminology |

## 6. Submission files

All required files are bundled in `UAS_Statistika_Kelompok4_AI-Aldo-Intelligence/`.

- [x] Journal PDF and DOCX: `UAS_Statistika_Kelompok4_AI-Aldo-Intelligence/Jurnal/` (required filename pattern).
- [x] Raw dataset: `data/raw/*.json` and `archive/source_data/` (private).
- [x] Preprocessed dataset: `data/processed/analysis_dataset.csv`.
- [ ] Original scraping script: place the group's actual scraper in `scripts/` or attach it separately; this repository currently documents the protocol and includes the anonymiser.
- [x] Work file: `src/frugal_doom/`, `run_pipeline.py`, `notebooks/01_exploratory_analysis.ipynb`.
- [x] Contribution table: Appendix D, Table D1.
- [x] File naming: `UAS_Statistika_Kelompok4_AI-Aldo-Intelligence_Frugal-vs-Doom-Spending`.

## 7. Remaining gaps before submission

1. **Cohen's κ** is still pending; the 20% annotation template is ready at `data/annotations/sample_20pct_interrater_template.csv`.
2. **Original scraping script** is not in the repository. Add the group's actual script; the analysis pipeline is complete.
3. **Contribution roles** in Table D1 are a draft and should be confirmed by the group.
4. Replace the C1 placeholder with anonymised screenshots.
5. Rebuild the DOCX/PDF after any change with `python run_pipeline.py --build-paper`.
