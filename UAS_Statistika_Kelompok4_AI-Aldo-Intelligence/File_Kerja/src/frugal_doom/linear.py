"""Parametric complements required by the course rubric.

The primary manuscript uses non-parametric and logistic models because the
engagement distribution is extremely skewed.  This module adds the explicitly
required comparisons: one-way ANOVA versus Kruskal-Wallis, Pearson/Spearman
correlation, and simple/multiple linear regression on ``log1p(total_engagement)``.
The linear models are interpreted as complementary evidence, not as a replacement
for the primary logistic model.
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats
from statsmodels.nonparametric.smoothers_lowess import lowess
from statsmodels.stats.diagnostic import het_breuschpagan
from statsmodels.stats.multicomp import pairwise_tukeyhsd
from statsmodels.stats.outliers_influence import variance_inflation_factor
from statsmodels.stats.stattools import durbin_watson

from .config import QUADRANT_LABELS, QUADRANT_ORDER

LINEAR_PREDICTORS = ["is_doom", "sent_Positif", "sent_Negatif", "word_count", "has_media"]


def add_linear_features(df: pd.DataFrame) -> pd.DataFrame:
    """Add log-transformed outcomes and the four-quadrant label."""
    out = df.copy()
    out["log_engagement"] = np.log1p(out["total_engagement"].astype(float))
    out["log_replies"] = np.log1p(out["replies"].astype(float))
    out["quadrant"] = np.where(
        out["sentiment"].isin(["Positif", "Negatif"]),
        out["topic"].map({"Frugal Living": "Frugal", "Doom Spending": "Doom"}).astype(str)
        + "-"
        + out["sentiment"].astype(str),
        "Netral",
    )
    out["quadrant"] = pd.Categorical(
        out["quadrant"], categories=[*QUADRANT_ORDER, "Netral"], ordered=True
    )
    return out


def _quadrant_frame(df: pd.DataFrame) -> pd.DataFrame:
    quadrant = df[df["quadrant"].isin(QUADRANT_ORDER)].copy()
    quadrant["quadrant"] = quadrant["quadrant"].cat.remove_unused_categories()
    return quadrant


def _group_arrays(df: pd.DataFrame, outcome: str) -> tuple[list[np.ndarray], list[str]]:
    quadrant = _quadrant_frame(df)
    groups = [
        quadrant.loc[quadrant["quadrant"] == label, outcome].to_numpy(dtype=float)
        for label in QUADRANT_ORDER
    ]
    return groups, list(QUADRANT_ORDER)


def anova_analysis(df: pd.DataFrame, outcome: str = "log_engagement") -> dict[str, Any]:
    """One-way ANOVA, Levene, Welch ANOVA, Kruskal-Wallis, and Tukey HSD."""
    quadrant = _quadrant_frame(df)
    groups, labels = _group_arrays(df, outcome)
    sizes = [len(group) for group in groups]
    all_values = np.concatenate(groups)

    group_rows = []
    for label, group in zip(labels, groups, strict=False):
        shapiro_w, shapiro_p = stats.shapiro(group)
        group_rows.append(
            {
                "quadrant": label,
                "label": QUADRANT_LABELS[label],
                "n": len(group),
                "mean_log": float(group.mean()),
                "sd_log": float(group.std(ddof=1)),
                "median_raw": float(np.expm1(np.median(group))),
                "mean_raw": float(np.expm1(group).mean()),
                "iqr_raw": float(
                    np.expm1(np.percentile(group, 75)) - np.expm1(np.percentile(group, 25))
                ),
                "shapiro_w": float(shapiro_w),
                "shapiro_p": float(shapiro_p),
            }
        )
    group_table = pd.DataFrame(group_rows)

    levene_stat, levene_p = stats.levene(*groups, center="median")
    f_stat, f_p = stats.f_oneway(*groups)
    welch_stat, welch_p = stats.f_oneway(*groups, equal_var=False)
    h_stat, h_p = stats.kruskal(*groups)

    grand_mean = all_values.mean()
    ss_between = sum(len(group) * (group.mean() - grand_mean) ** 2 for group in groups)
    ss_total = np.sum((all_values - grand_mean) ** 2)
    ss_within = ss_total - ss_between
    df_between = len(groups) - 1
    df_within = len(all_values) - len(groups)
    ms_between = ss_between / df_between
    ms_within = ss_within / df_within
    eta_squared = ss_between / ss_total

    anova_table = pd.DataFrame(
        [
            {
                "source": "Antar kelompok",
                "ss": float(ss_between),
                "df": int(df_between),
                "ms": float(ms_between),
                "f": float(f_stat),
                "p": float(f_p),
                "eta_squared": float(eta_squared),
            },
            {
                "source": "Dalam kelompok",
                "ss": float(ss_within),
                "df": int(df_within),
                "ms": float(ms_within),
                "f": np.nan,
                "p": np.nan,
                "eta_squared": np.nan,
            },
            {
                "source": "Total",
                "ss": float(ss_total),
                "df": int(len(all_values) - 1),
                "ms": np.nan,
                "f": np.nan,
                "p": np.nan,
                "eta_squared": np.nan,
            },
        ]
    )

    tukey = pairwise_tukeyhsd(all_values, np.repeat(labels, sizes))
    tukey_table = pd.DataFrame(
        tukey.summary().data[1:],
        columns=["group1", "group2", "meandiff", "p_adj", "lower", "upper", "reject"],
    )
    tukey_table["group1_label"] = tukey_table["group1"].map(QUADRANT_LABELS)
    tukey_table["group2_label"] = tukey_table["group2"].map(QUADRANT_LABELS)
    for column in ["meandiff", "p_adj", "lower", "upper"]:
        tukey_table[column] = pd.to_numeric(tukey_table[column], errors="coerce")
    tukey_table["reject"] = tukey_table["reject"].astype(bool)

    return {
        "data": quadrant,
        "group_table": group_table,
        "anova_table": anova_table,
        "tukey_table": tukey_table,
        "levene_stat": float(levene_stat),
        "levene_p": float(levene_p),
        "welch_f": float(welch_stat),
        "welch_p": float(welch_p),
        "h_stat": float(h_stat),
        "h_p": float(h_p),
        "f_stat": float(f_stat),
        "f_p": float(f_p),
        "eta_squared": float(eta_squared),
        "n": int(len(all_values)),
    }


def correlation_pairs(df: pd.DataFrame) -> pd.DataFrame:
    """Pearson and Spearman correlations for the main continuous pairs."""
    pairs = [
        ("word_count", "log_engagement"),
        ("word_count", "total_engagement"),
        ("word_count", "replies"),
        ("likes", "replies"),
        ("total_engagement", "replies"),
    ]
    rows = []
    for x_column, y_column in pairs:
        frame = df[[x_column, y_column]].dropna()
        pearson_r, pearson_p = stats.pearsonr(frame[x_column], frame[y_column])
        spearman_r, spearman_p = stats.spearmanr(frame[x_column], frame[y_column])
        rows.append(
            {
                "x": x_column,
                "y": y_column,
                "n": len(frame),
                "pearson_r": float(pearson_r),
                "pearson_p": float(pearson_p),
                "spearman_rho": float(spearman_r),
                "spearman_p": float(spearman_p),
            }
        )
    return pd.DataFrame(rows)


def fit_simple_linear(
    df: pd.DataFrame,
    outcome: str = "log_engagement",
    predictor: str = "word_count",
) -> dict[str, Any]:
    """Simple OLS regression with diagnostics."""
    model = smf.ols(f"{outcome} ~ {predictor}", data=df).fit()
    conf = model.conf_int()
    table = pd.DataFrame(
        [
            {
                "variable": name,
                "beta": float(model.params[name]),
                "se": float(model.bse[name]),
                "t": float(model.tvalues[name]),
                "p": float(model.pvalues[name]),
                "ci_lower": float(conf.loc[name, 0]),
                "ci_upper": float(conf.loc[name, 1]),
            }
            for name in model.params.index
        ]
    )
    residuals = model.resid
    shapiro_w, shapiro_p = stats.shapiro(residuals)
    metrics = {
        "n": int(model.nobs),
        "r2": float(model.rsquared),
        "adj_r2": float(model.rsquared_adj),
        "f": float(model.fvalue),
        "f_p": float(model.f_pvalue),
        "aic": float(model.aic),
        "bic": float(model.bic),
        "rmse": float(np.sqrt(np.mean(residuals**2))),
        "durbin_watson": float(durbin_watson(residuals)),
        "shapiro_w": float(shapiro_w),
        "shapiro_p": float(shapiro_p),
        "predictor": predictor,
        "outcome": outcome,
    }
    predictions = pd.DataFrame(
        {"fitted": model.fittedvalues, "residual": residuals, "y": model.model.endog}
    )
    return {"model": model, "table": table, "metrics": metrics, "predictions": predictions}


def fit_multiple_linear(
    df: pd.DataFrame,
    outcome: str = "log_engagement",
    predictors: Sequence[str] = LINEAR_PREDICTORS,
) -> dict[str, Any]:
    """Multiple OLS regression with HC3 robust standard errors and diagnostics."""
    formula = f"{outcome} ~ " + " + ".join(predictors)
    model = smf.ols(formula, data=df).fit(cov_type="HC3")
    conf = model.conf_int()
    x_values = model.model.exog
    vif = {}
    for position, name in enumerate(model.model.exog_names):
        if name == "Intercept":
            continue
        try:
            vif[name] = float(variance_inflation_factor(x_values, position))
        except Exception:
            vif[name] = float("nan")

    rows = []
    for name in model.params.index:
        beta = float(model.params[name])
        rows.append(
            {
                "variable": name,
                "beta": beta,
                "se": float(model.bse[name]),
                "t": float(model.tvalues[name]),
                "p": float(model.pvalues[name]),
                "ci_lower": float(conf.loc[name, 0]),
                "ci_upper": float(conf.loc[name, 1]),
                "vif": float(vif.get(name, np.nan)) if name != "Intercept" else np.nan,
                "pct_effect": float((np.exp(beta) - 1) * 100) if name != "Intercept" else np.nan,
            }
        )
    table = pd.DataFrame(rows)

    residuals = model.resid
    shapiro_w, shapiro_p = stats.shapiro(residuals)
    bp_lm, bp_lm_p, bp_f, bp_f_p = het_breuschpagan(residuals, model.model.exog)
    metrics = {
        "n": int(model.nobs),
        "k": int(len(predictors)),
        "r2": float(model.rsquared),
        "adj_r2": float(model.rsquared_adj),
        "f": float(model.fvalue),
        "f_p": float(model.f_pvalue),
        "aic": float(model.aic),
        "bic": float(model.bic),
        "rmse": float(np.sqrt(np.mean(residuals**2))),
        "durbin_watson": float(durbin_watson(residuals)),
        "breusch_pagan_lm": float(bp_lm),
        "breusch_pagan_p": float(bp_lm_p),
        "breusch_pagan_f": float(bp_f),
        "breusch_pagan_f_p": float(bp_f_p),
        "shapiro_w": float(shapiro_w),
        "shapiro_p": float(shapiro_p),
        "condition_number": float(model.condition_number),
        "outcome": outcome,
        "predictors": list(predictors),
        "covariance": "HC3",
    }
    predictions = pd.DataFrame(
        {
            "fitted": model.fittedvalues,
            "residual": residuals,
            "std_residual": model.get_influence().resid_studentized_internal,
            "leverage": model.get_influence().hat_matrix_diag,
            "cooks_d": model.get_influence().cooks_distance[0],
            "y": model.model.endog,
        }
    )
    return {"model": model, "table": table, "metrics": metrics, "predictions": predictions}


def compare_linear_models(
    simple: dict[str, Any],
    multiple: dict[str, Any],
) -> pd.DataFrame:
    """Compare the simple and multiple linear models."""
    rows = []
    for label, result in (("Model 1: word_count", simple), ("Model 2: multivariat", multiple)):
        metrics = result["metrics"]
        rows.append(
            {
                "model": label,
                "predictors": 1 if "predictor" in metrics else len(metrics["predictors"]),
                "r2": metrics["r2"],
                "adj_r2": metrics["adj_r2"],
                "f": metrics["f"],
                "f_p": metrics["f_p"],
                "aic": metrics["aic"],
                "bic": metrics["bic"],
                "rmse": metrics["rmse"],
            }
        )
    out = pd.DataFrame(rows)
    out["delta_r2"] = [np.nan, out.loc[1, "r2"] - out.loc[0, "r2"]]
    return out


def lowess_line(
    x: Sequence[float],
    y: Sequence[float],
    *,
    frac: float = 0.2,
) -> tuple[np.ndarray, np.ndarray]:
    """Return a sorted LOWESS curve for plotting."""
    fitted = lowess(np.asarray(y), np.asarray(x), frac=frac, return_sorted=True)
    return fitted[:, 0], fitted[:, 1]
