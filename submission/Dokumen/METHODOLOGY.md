# Methodology

This document is a technical companion to `docs/paper/paper.md`. It records the exact specifications implemented in `src/frugal_doom/` so that the analysis can be audited and extended.

## 1. Research design

- Observational, cross-sectional analysis of public Threads posts.
- Two topic corpora: Doom Spending and Frugal Living.
- Unit of analysis: one public post (root thread or public reply).
- No causal identification: the design estimates associations, not treatment effects.

## 2. Data collection and cleaning

- Scrape date: 21 November 2026.
- Raw posts: 3,271 (2,115 Doom; 1,156 Frugal).
- Duplicate post IDs removed: 0.
- Posts with `word_count < 2` removed: 100 (30 empty).
- Final sample: 3,171 (2,065 Doom; 1,106 Frugal).
- `word_count` is the number of matches of the regular expression `\w+`.
- `total_engagement = likes + replies + reposts + shares`.

## 3. Sentiment baseline

The baseline classifier uses two Indonesian lexicons (`POSITIVE_WORDS`, `NEGATIVE_WORDS` in `src/frugal_doom/sentiment.py`). For each post:

1. Lowercase the text.
2. Extract ASCII word tokens with `[a-z]+`.
3. Count the intersection of the token set with each lexicon.
4. Assign `Positif` if positive hits > negative hits; `Negatif` if negative hits > positive hits; otherwise `Netral`.

This is a transparent silver standard. It does not handle negation, sarcasm, code-switching, or multi-word expressions as phrases. The planned two-rater annotation of a 20% stratified sample (n = 634) will provide Cohen's κ; until then, results are baseline estimates.

## 4. Descriptive and distribution analysis

For each engagement metric `m ∈ {likes, replies, total_engagement}`:

- Mean, median, Q1, Q3, IQR, standard deviation (ddof = 1).
- Skewness `g1` and excess kurtosis `g2` (Fisher definition, SciPy defaults).
- Shapiro–Wilk `W` and p-value. If n > 5,000, a random subsample of 5,000 is used (not needed here because n = 3,171).
- Kolmogorov–Smirnov `D` against a standard normal distribution after standardizing the values. Because the mean and standard deviation are estimated from the same data, the KS p-value is descriptive/approximate (a Lilliefors correction would be more conservative).
- IQR outlier percentage: share of values above `Q3 + 1.5 × IQR`.
- Top-20% share: sum of the largest `ceil(0.20 × n)` values divided by the total.
- Gini coefficient:

  `G = (2 Σ i · x_(i)) / (n Σ x_i) − (n + 1) / n`

  where `x_(i)` is the sorted (ascending) value at position `i`.

## 5. Chi-Square association

- Contingency table: topic (2 rows) × sentiment (3 columns).
- Pearson χ² without continuity correction (not applicable to a 2×3 table).
- Cramér's V:

  `V = sqrt(χ² / [N · min(r − 1, c − 1)])`

- Adjusted standardized residuals:

  `z_ij = (O_ij − E_ij) / sqrt(E_ij · (1 − row_i/N) · (1 − col_j/N))`

  Cells with `|z| > 1.96` are flagged at α = 0.05.

## 6. Kruskal–Wallis and Dunn's test

- Restrict to non-neutral posts (`Positif`, `Negatif`; n = 1,105).
- Four quadrants: Frugal–Positif, Frugal–Negatif, Doom–Positif, Doom–Negatif.
- Kruskal–Wallis `H` with 3 degrees of freedom.
- Epsilon-squared effect size:

  `ε² = (H − k + 1) / (N − k)`

  where `k = 4` groups and `N = 1,105`.

- Dunn's pairwise test:
  - Rank all `replies` values across the four groups (mid-ranks for ties).
  - Tie correction: `T = Σ(t³ − t) / (12(N − 1))`.
  - `Var = N(N + 1)/12 − T`.
  - `SE_ab = sqrt(Var · (1/n_a + 1/n_b))`.
  - `z_ab = (mean_rank_a − mean_rank_b) / SE_ab`.
  - Raw two-sided p from the standard normal distribution.
  - Bonferroni-adjusted p = `min(1, p_raw × 6)`.
  - Decision at α = 0.05.

## 7. Binary logistic regression

- Outcome: `Y = 1` if `total_engagement > Q3`, where `Q3 = 2.00`. Because of ties at 2, the positive class is 587 posts (18.51%), not exactly 25%.
- Predictors:
  - `is_doom` (1 = Doom Spending, 0 = Frugal Living)
  - `sent_Positif` (reference: Netral)
  - `sent_Negatif` (reference: Netral)
  - `word_count`
  - `has_media`
- Model:

  `ln[P(Y=1)/(1−P(Y=1))] = β0 + β1·is_doom + β2·sent_Positif + β3·sent_Negatif + β4·word_count + β5·has_media`

- Estimation: maximum likelihood (`statsmodels.Logit`), non-robust covariance.
- Multicollinearity: VIF on the predictor matrix excluding the constant.
- Effect sizes: odds ratios `exp(β)` with 95% Wald CIs.
- Average marginal effects (AME) at the observed covariate distribution.
- Fit:
  - Omnibus likelihood-ratio test against the null model.
  - Hosmer–Lemeshow test with 10 risk deciles (ties broken by rank order).
  - Nagelkerke pseudo-R² and Cox–Snell R².
  - ROC-AUC and Brier score.

## 8. ANOVA, correlation, and linear regression

### 8.1 One-way ANOVA versus Kruskal-Wallis

- Outcome: `log_engagement = ln(1 + total_engagement)`.
- Groups: four non-neutral quadrants (n = 1,105).
- Assumption checks: Shapiro-Wilk per group; Levene test (center = median).
- Classic one-way ANOVA: between/within/total SS, df, MS, F, p, eta-squared.
- Welch ANOVA as a heteroscedasticity-robust parametric alternative.
- Kruskal-Wallis on the same outcome as the primary non-parametric comparison.
- Tukey HSD post-hoc for the classic ANOVA; Dunn's test is used for the reply outcome in the main analysis.

### 8.2 Correlation

- Pearson correlation for linear association.
- Spearman rank correlation for monotonic association.
- Pairs: word_count vs log_engagement, word_count vs total_engagement, word_count vs replies, likes vs replies, total_engagement vs replies.
- Because `log1p` is monotonic, Spearman for word_count vs log_engagement equals Spearman for word_count vs total_engagement.

### 8.3 Simple and multiple linear regression

- Model 1: `log_engagement ~ word_count`.
- Model 2: `log_engagement ~ is_doom + sent_Positif + sent_Negatif + word_count + has_media`.
- Estimation: OLS; Model 2 uses HC3 heteroscedasticity-robust standard errors.
- VIF for multicollinearity.
- Residual diagnostics: Shapiro-Wilk, Q-Q plot, Breusch-Pagan, Durbin-Watson, residual vs fitted, scale-location.
- Model comparison: R-squared, adjusted R-squared, F, AIC, BIC, RMSE, delta R-squared.
- Coefficients on the log scale are interpreted as percentage changes in the geometric mean via `100 × (exp(beta) − 1)`.

## 9. Count models

### 8.1 Negative binomial GLM (fixed dispersion)

- Outcome: `total_engagement`.
- Family: negative binomial with fixed `α = 1.0`.
- Link: log.
- Reported as incidence-rate ratios (IRR = `exp(β)`).
- This specification preserves the original robustness check but can understate standard errors when the true dispersion is far from 1.0.

### 8.2 Zero-inflated negative binomial (estimated dispersion)

- Outcome: `total_engagement`.
- Main count component: same five predictors.
- Zero-inflation component: intercept only (no covariates), logit link.
- Dispersion `α` estimated by maximum likelihood.
- Reported as a sensitivity analysis, not as the primary model, because the zero-inflation component is intentionally parsimonious and the public data lack exposure/algorithmic covariates.

## 10. Sensitivity analysis

Five definitions of the high-engagement outcome:

| Rule | Definition | Events | Event rate |
|---|---|---:|---:|
| `gt_q3` | `E > Q3` (primary) | 587 | 18.51% |
| `ge_q3` | `E ≥ Q3` | 938 | 29.58% |
| `ge_p90` | `E ≥ P90` | 329 | 10.38% |
| `random_top20` | Exactly 20% largest, random tie-break | 634 | 19.99% |
| `random_top25` | Exactly 25% largest, random tie-break | 793 | 25.01% |

For the random tie-break rules, the reported OR and p-value are medians over 100 draws; the 95% range is the 2.5th–97.5th percentile of the OR distribution. The random seed is 42 plus the draw index.

## 11. Software and reproducibility

- Python 3.12 (tested on Windows; CI uses Ubuntu with Python 3.12).
- `numpy`, `pandas`, `scipy`, `statsmodels`, `scikit-learn`, `matplotlib`, `seaborn`, `python-docx`, `tabulate`.
- Seed: 42.
- Entry point: `python run_pipeline.py`.
- Tests: `pytest`.
- Outputs: `outputs/tables/`, `outputs/stats_results.json`, `outputs/run_manifest.json`, `figures/`.

## 12. Known limitations

- Lexicon sentiment is not manually validated yet; Netral is 65.15% of the sample.
- No follower counts, algorithmic exposure, or posting-time metadata.
- Cross-sectional design; no causal claims.
- High-engagement threshold is sensitive to ties; sensitivity results are reported.
- The negative binomial model with fixed α = 1.0 is not the best-fitting count model; ZINB with estimated dispersion is provided as a check.
- Public release anonymises accounts but retains post text; reuse must respect platform terms and data-protection rules.
