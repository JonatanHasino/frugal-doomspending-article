# Figure and Table Placement Guide

This file is the single source of truth for where every visual should go in the manuscript. The DOCX builder reads the Markdown image syntax from `paper.md`; if a file is missing, it inserts a visible placeholder box at the correct location.

## Main figures

| No. | File | Location in paper | Caption / purpose | Status |
|---|---|---|---|---|
| Gambar 1 | `figures/figure_1_pareto_lorenz.png` | Section 4.2, after the Pareto/Gini paragraph | Panel A: Lorenz curves for likes, replies, total engagement. Panel B: top-20% share vs. 80% benchmark. | Generated |
| Gambar 2 | `figures/figure_2_quadrant_replies.png` | Section 4.4, after the Dunn table | ln(1 + replies) distribution across Frugal–Positif, Frugal–Negatif, Doom–Positif, Doom–Negatif. | Generated |
| Gambar 3 | `figures/figure_3_forest_logit.png` | Section 4.5, after the logistic interpretation | Odds-ratio forest plot with 95% CI; OR = 1 reference line. | Generated |
| Gambar 4 | `figures/figure_4_model_diagnostics.png` | Section 4.5, after the forest plot | Panel A: ROC curve; Panel B: Hosmer–Lemeshow calibration. | Generated |
| Gambar 5 | `figures/figure_5_linear_descriptives.png` | Section 4.6.1 | Panel A: histogram log engagement; panel B: scatter + OLS/LOWESS; panel C: boxplot per quadrant; panel D: mean log engagement with 95% CI. | Generated |
| Gambar 6 | `figures/figure_6_linear_diagnostics.png` | Section 4.6.3 | Residual vs fitted, Q–Q, scale–location, residual distribution. | Generated |
| Gambar C1 | `figures/figure_c1_example_posts.png` | Appendix C.2 | Placeholder for anonymised screenshots of example posts (2 Doom, 2 Frugal). | Placeholder — replace before publication |

### Notes for Gambar C1

- Use 2 examples from each cluster.
- Remove or blur: username, display name, profile photo, profile URL, media URL, quoted-post identity, and any phone number/address.
- Keep the post text and engagement counts if they are needed for illustration.
- Recommended canvas: 1600 × 900 px or larger, 300 dpi if printed.
- Replace the file in place; keep the same filename so `paper.md` does not need editing.

## Main tables

| No. | File (CSV + Markdown) | Location in paper | Content |
|---|---|---|---|
| Tabel 1 | `outputs/tables/table_1_descriptives.*` | Section 4.2 | Descriptives, normality, outliers, Pareto/Gini |
| Tabel 2 | `outputs/tables/table_2_crosstab.*` | Section 4.3 | Topic × sentiment crosstab with adjusted residuals |
| Tabel 3 | `outputs/tables/table_3_kruskal.*` | Section 4.4 | Quadrant rank statistics |
| Tabel 4 | `outputs/tables/table_4_dunn.*` | Section 4.4 | Dunn's post-hoc with Bonferroni |
| Tabel 5 | `outputs/tables/table_5_logit.*` | Section 4.5 | Binary logistic regression |
| Tabel 6 | `outputs/tables/table_6_negative_binomial.*` | Section 4.5 | Negative binomial robustness check |
| Tabel 7 | `outputs/tables/table_7_ame.*` | Section 4.5 | Average marginal effects |
| Tabel 8 | `outputs/tables/table_8_anova_groups.*` | Section 4.6.1 | Group descriptives for log engagement |
| Tabel 9 | `outputs/tables/table_9_anova.*` | Section 4.6.1 | One-way ANOVA |
| Tabel 10 | `outputs/tables/table_10_tukey.*` | Section 4.6.1 | Tukey HSD post-hoc |
| Tabel 11 | `outputs/tables/table_11_correlation.*` | Section 4.6.2 | Pearson/Spearman correlations |
| Tabel 12 | `outputs/tables/table_12_regression.*` | Section 4.6.3 | Simple and multiple linear regression |
| Tabel 13 | `outputs/tables/table_13_model_comparison.*` | Section 4.6.3 | Linear model comparison |
| Tabel A1 | `outputs/tables/table_a1_lexicon.*` | Appendix A | Sentiment lexicon |
| Tabel B1 | `outputs/tables/table_b1_sensitivity.*` | Appendix B.1 | Threshold sensitivity |
| Tabel B2 | `outputs/tables/table_b2_zinb.*` | Appendix B.2 | ZINB with estimated dispersion |
| Tabel D1 | `docs/paper/paper.md` | Appendix D | Group contribution table |

## Placeholder policy

The manuscript uses two kinds of placeholders:

1. **Markdown image path missing** → the DOCX builder draws a dashed grey box with the missing path and instructions.
2. **Visible placeholder image** → `figures/figure_c1_example_posts.png` is an actual grey placeholder image so GitHub and Word show something meaningful before the final screenshot is inserted.

Do not insert figures as floating objects. Keep them inline and centered; the builder sets a 16 cm maximum width automatically. On GitHub, the standard `![caption](path)` syntax renders the image without the extra width attribute.

## Recommended replacement workflow

1. Put the final image in `figures/` using the exact filename in the table.
2. Open `docs/paper/paper.md` and confirm the path in the `![...](...)` line.
3. Rebuild:

   ```bash
   python scripts/build_paper_docx.py
   ```

4. Open the DOCX and check that the image does not exceed the 16 cm text width and that the caption stays with the image.
5. If you change the caption, update both the alt text in `paper.md` and the caption guide above.
