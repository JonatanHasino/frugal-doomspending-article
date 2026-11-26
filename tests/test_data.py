from __future__ import annotations

import pandas as pd

from frugal_doom.config import RAW_FILES
from frugal_doom.data import (
    add_labels,
    clean_posts,
    create_stratified_sample,
    load_raw_dataset,
)


def _clean_data() -> pd.DataFrame:
    raw = load_raw_dataset(RAW_FILES)
    clean, _ = clean_posts(raw)
    labeled, _ = add_labels(clean)
    return labeled


def test_cleaning_reproduces_manuscript_counts() -> None:
    raw = load_raw_dataset(RAW_FILES)
    clean, quality = clean_posts(raw)
    assert len(raw) == 3271
    assert quality["n_duplicate_ids"] == 0
    assert quality["n_short_text"] == 100
    assert len(clean) == 3171
    assert clean["topic"].value_counts().to_dict() == {
        "Doom Spending": 2065,
        "Frugal Living": 1106,
    }
    assert clean["has_media"].mean() > 0.09


def test_lexicon_crosstab_reproduces_table_2() -> None:
    df = _clean_data()
    crosstab = pd.crosstab(df["topic"], df["sentiment"])
    assert int(crosstab.loc["Doom Spending", "Negatif"]) == 325
    assert int(crosstab.loc["Doom Spending", "Netral"]) == 1351
    assert int(crosstab.loc["Doom Spending", "Positif"]) == 389
    assert int(crosstab.loc["Frugal Living", "Negatif"]) == 100
    assert int(crosstab.loc["Frugal Living", "Netral"]) == 715
    assert int(crosstab.loc["Frugal Living", "Positif"]) == 291


def test_stratified_sample_has_expected_size() -> None:
    df = _clean_data()
    sample = create_stratified_sample(df)
    assert len(sample) == 634
    assert sample["topic"].value_counts().to_dict() == {
        "Doom Spending": 413,
        "Frugal Living": 221,
    }
    assert set(sample.columns) == {
        "id",
        "topic",
        "text",
        "rater1_topic",
        "rater2_topic",
        "rater1_sentiment",
        "rater2_sentiment",
    }
