from __future__ import annotations

import pandas as pd
import pytest

from frugal_doom.config import RAW_FILES
from frugal_doom.data import add_labels, clean_posts, load_raw_dataset
from frugal_doom.linear import (
    add_linear_features,
    anova_analysis,
    compare_linear_models,
    correlation_pairs,
    fit_multiple_linear,
    fit_simple_linear,
)
from frugal_doom.models import (
    fit_logistic,
    fit_negative_binomial,
    make_high_engagement,
)
from frugal_doom.stats import (
    chi_square_association,
    descriptive_table,
    dunn_posthoc,
    kruskal_wallis_quadrants,
)


@pytest.fixture(scope="module")
def analysis_df() -> pd.DataFrame:
    raw = load_raw_dataset(RAW_FILES)
    clean, _ = clean_posts(raw)
    labeled, _ = add_labels(clean)
    return labeled


def test_table_1_key_values(analysis_df: pd.DataFrame) -> None:
    table = descriptive_table(analysis_df, ["likes", "replies", "total_engagement"])
    likes = table.set_index("metric").loc["likes"]
    assert round(likes["mean"], 2) == 55.24
    assert round(likes["skewness"], 3) == 42.161
    assert round(likes["excess_kurtosis"], 3) == 2000.401
    assert round(likes["top20_share_pct"], 2) == 99.52
    assert round(likes["gini"], 4) == 0.9869


def test_chi_square_reproduces_table_2(analysis_df: pd.DataFrame) -> None:
    result = chi_square_association(analysis_df)
    assert round(result["chi2"], 4) == 42.9256
    assert round(result["dof"], 0) == 2
    assert round(result["cramers_v"], 4) == 0.1163
    assert round(result["min_expected"], 2) == 148.23
    z = result["adjusted_residuals"]
    assert round(z.loc["Doom Spending", "Negatif"], 3) == 5.276


def test_kruskal_and_dunn_reproduce_tables_3_and_4(analysis_df: pd.DataFrame) -> None:
    result = kruskal_wallis_quadrants(analysis_df)
    assert round(result["h_stat"], 4) == 55.1633
    assert round(result["epsilon_squared"], 4) == 0.0474
    assert result["n"] == 1105
    dunn = dunn_posthoc(result["data"])
    first = dunn.iloc[0]
    assert round(first["z"], 4) == 0.7471
    assert round(first["p_bonferroni"], 4) == 1.0


def test_logistic_reproduces_table_5(analysis_df: pd.DataFrame) -> None:
    result = fit_logistic(analysis_df)
    table = result["table"].set_index("variable")
    assert round(table.loc["has_media", "ratio"], 4) == 3.9649
    assert round(table.loc["is_doom", "ratio"], 4) == 0.4232
    assert round(result["metrics"]["nagelkerke"], 4) == 0.1069
    assert round(result["metrics"]["auc"], 4) == 0.6775
    assert round(result["metrics"]["hosmer_lemeshow"]["p_value"], 4) == 0.0972


def test_primary_outcome_has_expected_event_count(analysis_df: pd.DataFrame) -> None:
    y, threshold, _ = make_high_engagement(analysis_df, rule="gt_q3")
    assert threshold == 2.0
    assert int(y.sum()) == 587


def test_negative_binomial_reproduces_table_6(analysis_df: pd.DataFrame) -> None:
    result = fit_negative_binomial(analysis_df, alpha=1.0)
    table = result["table"].set_index("variable")
    assert round(table.loc["has_media", "irr"], 4) == 6.5096
    assert round(table.loc["is_doom", "irr"], 4) == 0.2379


def test_linear_complements_reproduce_tables_8_to_13(analysis_df: pd.DataFrame) -> None:
    linear_df = add_linear_features(analysis_df)
    anova = anova_analysis(linear_df)
    assert round(anova["f_stat"], 4) == 9.2257
    assert round(anova["eta_squared"], 4) == 0.0245
    assert round(anova["levene_p"], 4) == 0.0068
    assert round(anova["h_stat"], 4) == 39.1744

    correlation = correlation_pairs(linear_df)
    word_corr = correlation[correlation["x"] == "word_count"].iloc[0]
    assert round(word_corr["pearson_r"], 4) == 0.1603
    assert round(word_corr["spearman_rho"], 4) == 0.1843

    simple = fit_simple_linear(linear_df)
    assert round(simple["metrics"]["r2"], 4) == 0.0257
    assert round(simple["table"].set_index("variable").loc["word_count", "beta"], 4) == 0.0108

    multiple = fit_multiple_linear(linear_df)
    table = multiple["table"].set_index("variable")
    assert round(multiple["metrics"]["r2"], 4) == 0.0898
    assert round(multiple["metrics"]["adj_r2"], 4) == 0.0883
    assert round(table.loc["is_doom", "beta"], 4) == -0.4461
    assert round(table.loc["has_media", "beta"], 4) == 0.9435
    assert round(table.loc["word_count", "beta"], 4) == 0.0131

    comparison = compare_linear_models(simple, multiple)
    assert round(comparison.loc[1, "delta_r2"], 4) == 0.0641
