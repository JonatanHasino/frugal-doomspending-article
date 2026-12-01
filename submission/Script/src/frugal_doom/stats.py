"""Statistical tests used in the manuscript."""

from __future__ import annotations

from collections.abc import Sequence
from itertools import combinations
from typing import Any

import numpy as np
import pandas as pd
from scipy import stats

from .config import ALPHA, QUADRANT_ORDER, RANDOM_STATE

SENTIMENT_COLUMNS = ["Negatif", "Netral", "Positif"]
TOPIC_ROWS = ["Doom Spending", "Frugal Living"]


def gini_coefficient(values: Sequence[float]) -> float:
    """Gini coefficient of a non-negative distribution (0 = equal)."""
    array = np.sort(np.asarray(values, dtype=float))
    n = array.size
    if n == 0 or array.sum() == 0:
        return 0.0
    index = np.arange(1, n + 1)
    return float((2.0 * np.sum(index * array)) / (n * array.sum()) - (n + 1) / n)


def top_share(values: Sequence[float], fraction: float = 0.20) -> float:
    """Percentage of the total held by the top ``fraction`` of observations."""
    array = np.asarray(values, dtype=float)
    if array.size == 0 or array.sum() == 0:
        return 0.0
    sorted_desc = np.sort(array)[::-1]
    k = max(1, int(np.ceil(fraction * array.size)))
    return float(sorted_desc[:k].sum() / array.sum() * 100.0)


def lorenz_curve(values: Sequence[float]) -> tuple[np.ndarray, np.ndarray]:
    """Return cumulative population and cumulative value shares for a Lorenz curve."""
    array = np.sort(np.asarray(values, dtype=float))
    n = array.size
    if n == 0 or array.sum() == 0:
        return np.array([0.0, 1.0]), np.array([0.0, 1.0])
    population = np.concatenate(([0.0], np.arange(1, n + 1) / n))
    cumulative = np.concatenate(([0.0], np.cumsum(array) / array.sum()))
    return population, cumulative


def normality_and_inequality(
    values: Sequence[float],
    *,
    max_shapiro_n: int = 5000,
    seed: int = RANDOM_STATE,
) -> dict[str, Any]:
    """Descriptive statistics, normality tests, outliers, and Pareto/Gini metrics."""
    array = np.asarray(values, dtype=float)
    n = array.size
    q1, median, q3 = np.percentile(array, [25, 50, 75])
    iqr = q3 - q1
    upper_fence = q3 + 1.5 * iqr

    if n > max_shapiro_n:
        rng = np.random.default_rng(seed)
        shapiro_sample = rng.choice(array, size=max_shapiro_n, replace=False)
    else:
        shapiro_sample = array
    shapiro_w, shapiro_p = stats.shapiro(shapiro_sample)

    standardised = (array - array.mean()) / (array.std(ddof=1) + 1e-12)
    ks_d, ks_p = stats.kstest(standardised, "norm")

    return {
        "n": int(n),
        "mean": float(array.mean()),
        "median": float(median),
        "q1": float(q1),
        "q3": float(q3),
        "iqr": float(iqr),
        "sd": float(array.std(ddof=1)),
        "skewness": float(stats.skew(array)),
        "excess_kurtosis": float(stats.kurtosis(array)),
        "shapiro_w": float(shapiro_w),
        "shapiro_p": float(shapiro_p),
        "ks_d": float(ks_d),
        "ks_p": float(ks_p),
        "outlier_pct": float(np.mean(array > upper_fence) * 100.0),
        "top20_share_pct": top_share(array, 0.20),
        "gini": gini_coefficient(array),
    }


def descriptive_table(df: pd.DataFrame, metrics: Sequence[str]) -> pd.DataFrame:
    """Build the Table 1 data frame (raw numeric values)."""
    rows = []
    for metric in metrics:
        result = normality_and_inequality(df[metric].values)
        rows.append({"metric": metric, **result})
    return pd.DataFrame(rows)


def chi_square_association(
    df: pd.DataFrame,
    row_col: str = "topic",
    col_col: str = "sentiment",
) -> dict[str, Any]:
    """Pearson chi-square, Cramér's V, and adjusted standardised residuals."""
    crosstab = pd.crosstab(df[row_col], df[col_col])
    crosstab = crosstab.reindex(index=TOPIC_ROWS, columns=SENTIMENT_COLUMNS, fill_value=0)

    chi2, p_value, dof, expected = stats.chi2_contingency(crosstab, correction=False)
    n = int(crosstab.to_numpy().sum())
    min_dimension = min(crosstab.shape) - 1
    cramers_v = float(np.sqrt(chi2 / (n * min_dimension))) if n and min_dimension else 0.0

    row_totals = crosstab.sum(axis=1).to_numpy()[:, None]
    col_totals = crosstab.sum(axis=0).to_numpy()[None, :]
    denominator = np.sqrt(expected * (1.0 - row_totals / n) * (1.0 - col_totals / n))
    adjusted = (crosstab.to_numpy() - expected) / denominator
    adjusted_df = pd.DataFrame(adjusted, index=crosstab.index, columns=crosstab.columns)

    percentages = crosstab.div(crosstab.sum(axis=1), axis=0) * 100.0
    return {
        "crosstab": crosstab,
        "percentages": percentages,
        "expected": expected,
        "adjusted_residuals": adjusted_df,
        "chi2": float(chi2),
        "p_value": float(p_value),
        "dof": int(dof),
        "cramers_v": cramers_v,
        "n": n,
        "min_expected": float(expected.min()),
    }


def kruskal_wallis_quadrants(df: pd.DataFrame) -> dict[str, Any]:
    """Compare replies across the four topic × sentiment quadrants."""
    quadrant_df = df[df["sentiment"].isin(["Positif", "Negatif"])].copy()
    short_topic = quadrant_df["topic"].map({"Frugal Living": "Frugal", "Doom Spending": "Doom"})
    quadrant_df["kuadran"] = short_topic.astype(str) + "-" + quadrant_df["sentiment"].astype(str)
    quadrant_df["log_replies"] = np.log1p(quadrant_df["replies"])
    quadrant_df["rank_replies"] = stats.rankdata(quadrant_df["replies"])

    groups = [
        quadrant_df.loc[quadrant_df["kuadran"] == quadrant, "replies"].to_numpy()
        for quadrant in QUADRANT_ORDER
    ]
    h_stat, p_value = stats.kruskal(*groups)
    k = len(groups)
    n = len(quadrant_df)
    epsilon_squared = (h_stat - k + 1) / (n - k)

    summary = (
        quadrant_df.groupby("kuadran", observed=True)
        .agg(
            n=("replies", "count"),
            median=("replies", "median"),
            iqr=("replies", lambda values: np.percentile(values, 75) - np.percentile(values, 25)),
            mean=("replies", "mean"),
            mean_rank=("rank_replies", "mean"),
        )
        .reindex(QUADRANT_ORDER)
    )

    return {
        "data": quadrant_df,
        "summary": summary,
        "h_stat": float(h_stat),
        "p_value": float(p_value),
        "dof": int(k - 1),
        "epsilon_squared": float(epsilon_squared),
        "n": int(n),
    }


def dunn_posthoc(
    df: pd.DataFrame,
    group_col: str = "kuadran",
    value_col: str = "replies",
    order: Sequence[str] = QUADRANT_ORDER,
) -> pd.DataFrame:
    """Dunn's pairwise rank-sum test with tie correction and Bonferroni adjustment."""
    values = df[value_col].to_numpy()
    ranks = stats.rankdata(values)
    n = len(ranks)

    _, counts = np.unique(values, return_counts=True)
    tie_term = np.sum(counts**3 - counts) / (12.0 * (n - 1))
    variance_base = (n * (n + 1) / 12.0) - tie_term

    temp = pd.DataFrame({group_col: df[group_col].to_numpy(), "rank": ranks})
    grouped = temp.groupby(group_col, observed=True)["rank"].agg(["count", "mean"])

    pairs = list(combinations(order, 2))
    n_pairs = len(pairs)
    rows: list[dict[str, Any]] = []
    for group_a, group_b in pairs:
        n_a = float(grouped.loc[group_a, "count"])
        n_b = float(grouped.loc[group_b, "count"])
        mean_a = float(grouped.loc[group_a, "mean"])
        mean_b = float(grouped.loc[group_b, "mean"])
        standard_error = np.sqrt(variance_base * (1.0 / n_a + 1.0 / n_b))
        z_stat = (mean_a - mean_b) / standard_error if standard_error > 0 else 0.0
        p_raw = float(2.0 * stats.norm.sf(abs(z_stat)))
        p_bonferroni = float(min(1.0, p_raw * n_pairs))
        rows.append(
            {
                "pair": f"{group_a} vs {group_b}",
                "group_a": group_a,
                "group_b": group_b,
                "z": float(z_stat),
                "p_raw": p_raw,
                "p_bonferroni": p_bonferroni,
                "significant": p_bonferroni < ALPHA,
                "n_a": int(n_a),
                "n_b": int(n_b),
            }
        )
    return pd.DataFrame(rows)


def hosmer_lemeshow(
    y_true: Sequence[int],
    y_prob: Sequence[float],
    groups: int = 10,
) -> dict[str, Any]:
    """Hosmer–Lemeshow goodness-of-fit test and calibration table."""
    frame = pd.DataFrame({"y": np.asarray(y_true), "p": np.asarray(y_prob)})
    frame["bin"] = pd.qcut(frame["p"].rank(method="first"), q=groups, labels=False)
    grouped = frame.groupby("bin", observed=True)

    observed_1 = grouped["y"].sum()
    n_group = grouped["y"].count()
    observed_0 = n_group - observed_1
    expected_1 = grouped["p"].sum()
    expected_0 = n_group - expected_1

    statistic = np.sum(
        ((observed_1 - expected_1) ** 2 / (expected_1 + 1e-12))
        + ((observed_0 - expected_0) ** 2 / (expected_0 + 1e-12))
    )
    dof = groups - 2
    p_value = float(stats.chi2.sf(statistic, dof))

    calibration = pd.DataFrame(
        {
            "bin": np.arange(len(n_group)),
            "n": n_group.to_numpy(),
            "mean_predicted": (expected_1 / n_group).to_numpy(),
            "observed_rate": (observed_1 / n_group).to_numpy(),
            "observed_1": observed_1.to_numpy(),
            "expected_1": expected_1.to_numpy(),
        }
    )
    return {
        "statistic": float(statistic),
        "p_value": p_value,
        "dof": int(dof),
        "groups": int(groups),
        "calibration": calibration,
    }
