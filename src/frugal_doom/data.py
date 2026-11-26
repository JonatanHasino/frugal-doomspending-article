"""Data loading, cleaning, sampling, and annotation helpers."""

from __future__ import annotations

import hashlib
import json
from collections.abc import Mapping
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

from .config import RANDOM_STATE, RAW_FILES, SAMPLE_FRACTION
from .sentiment import SENTIMENT_ORDER, add_lexicon_sentiment

ANALYSIS_COLUMNS = [
    "id",
    "topic",
    "is_doom",
    "timestamp",
    "text",
    "likes",
    "replies",
    "reposts",
    "shares",
    "has_media",
    "word_count",
    "total_engagement",
    "sentiment",
    "sent_Positif",
    "sent_Negatif",
    "label_source",
]

TEMPLATE_COLUMNS = [
    "id",
    "topic",
    "text",
    "rater1_topic",
    "rater2_topic",
    "rater1_sentiment",
    "rater2_sentiment",
]


def _to_int(value: Any) -> int:
    """Convert possibly missing/string count fields to a non-negative int."""
    if value is None or (isinstance(value, float) and np.isnan(value)):
        return 0
    try:
        return max(0, int(float(str(value).replace(",", "").strip())))
    except (TypeError, ValueError):
        return 0


def load_threads_json(path: str | Path, topic_label: str) -> pd.DataFrame:
    """Load one Threads JSON scrape into a tidy DataFrame."""
    path = Path(path)
    with path.open("r", encoding="utf-8") as handle:
        payload = json.load(handle)

    posts = payload.get("posts", []) if isinstance(payload, dict) else payload
    rows: list[dict[str, Any]] = []
    for post in posts:
        text = str(post.get("text") or "").strip()
        media = post.get("media") or []
        rows.append(
            {
                "id": post.get("id"),
                "username": post.get("username"),
                "url": post.get("url"),
                "timestamp": post.get("timestamp"),
                "text": text,
                "likes": _to_int(post.get("likes")),
                "replies": _to_int(post.get("replies")),
                "reposts": _to_int(post.get("reposts")),
                "shares": _to_int(post.get("shares")),
                "has_media": int(bool(media)),
                "topic": topic_label,
                "is_doom": int(topic_label == "Doom Spending"),
                "source_file": path.name,
            }
        )
    return pd.DataFrame(rows)


def load_raw_dataset(files: Mapping[str, str | Path] | None = None) -> pd.DataFrame:
    """Load and concatenate the two topic corpora."""
    files = dict(files or RAW_FILES)
    frames = [load_threads_json(path, topic) for topic, path in files.items()]
    return pd.concat(frames, ignore_index=True)


def clean_posts(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Deduplicate, remove noise, and derive engagement variables.

    Returns the cleaned DataFrame and a quality report that can be written to
    ``outputs/stats_results.json`` and quoted in the methods section.
    """
    raw = df.copy()
    n_raw = len(raw)

    raw["id"] = raw["id"].astype("string")
    raw["text"] = raw["text"].fillna("").astype(str).str.strip()
    raw["topic"] = raw["topic"].astype("string")
    raw["is_doom"] = raw["is_doom"].astype(int)

    deduped = raw.drop_duplicates(subset=["id"], keep="first").copy()
    n_duplicates = n_raw - len(deduped)

    deduped["word_count"] = deduped["text"].str.count(r"\w+").astype(int)
    n_empty = int((deduped["text"] == "").sum())
    n_short = int((deduped["word_count"] < 2).sum())

    clean = deduped.loc[deduped["word_count"] >= 2].copy()
    clean["total_engagement"] = (
        clean["likes"] + clean["replies"] + clean["reposts"] + clean["shares"]
    )
    clean = clean.reset_index(drop=True)

    by_topic_raw = raw["topic"].value_counts().to_dict()
    by_topic_clean = clean["topic"].value_counts().to_dict()
    quality: dict[str, Any] = {
        "n_raw": int(n_raw),
        "n_after_dedup": int(len(deduped)),
        "n_duplicate_ids": int(n_duplicates),
        "n_empty_text": n_empty,
        "n_short_text": n_short,
        "n_clean": int(len(clean)),
        "n_dropped": int(len(deduped) - len(clean)),
        "retention_rate": float(len(clean) / n_raw) if n_raw else 0.0,
        "by_topic_raw": {str(k): int(v) for k, v in by_topic_raw.items()},
        "by_topic_clean": {str(k): int(v) for k, v in by_topic_clean.items()},
        "zero_likes": int((clean["likes"] == 0).sum()),
        "zero_replies": int((clean["replies"] == 0).sum()),
        "zero_engagement": int((clean["total_engagement"] == 0).sum()),
        "has_media_rate": float(clean["has_media"].mean()) if len(clean) else 0.0,
        "word_count_mean": float(clean["word_count"].mean()) if len(clean) else 0.0,
        "word_count_median": float(clean["word_count"].median()) if len(clean) else 0.0,
        "word_count_max": int(clean["word_count"].max()) if len(clean) else 0,
        "total_engagement_sum": int(clean["total_engagement"].sum()) if len(clean) else 0,
        "max_likes": int(clean["likes"].max()) if len(clean) else 0,
        "max_replies": int(clean["replies"].max()) if len(clean) else 0,
    }
    return clean, quality


def add_labels(
    df: pd.DataFrame,
    manual_labels: str | Path | None = None,
) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Attach sentiment labels, preferring a validated manual file when present.

    The default is the transparent lexicon baseline.  If a manual-label CSV is
    supplied, its ``sentiment`` (or ``rater1_sentiment``) column is merged by
    post id; rows without a manual label fall back to the lexicon and the report
    records the coverage.
    """
    out = add_lexicon_sentiment(df)
    out["label_source"] = "lexicon"
    report: dict[str, Any] = {
        "source": "lexicon",
        "manual_file": None,
        "n_manual_matched": 0,
        "n_manual_missing": int(len(out)),
        "n_manual_invalid": 0,
    }

    if manual_labels is None:
        return out, report

    path = Path(manual_labels)
    if not path.exists():
        report["source"] = "lexicon (manual file not found)"
        report["manual_file"] = str(path)
        return out, report

    labels = pd.read_csv(path, encoding="utf-8-sig")
    if "sentiment" in labels.columns:
        label_col = "sentiment"
    elif "rater1_sentiment" in labels.columns:
        label_col = "rater1_sentiment"
    else:
        raise ValueError("Manual label file needs a 'sentiment' or 'rater1_sentiment' column")

    labels = labels[["id", label_col]].rename(columns={label_col: "manual_sentiment"})
    labels["manual_sentiment"] = labels["manual_sentiment"].astype("string").str.strip()
    labels = labels.dropna(subset=["manual_sentiment"])
    labels = labels[labels["manual_sentiment"].isin(SENTIMENT_ORDER)]
    labels = labels.drop_duplicates(subset=["id"], keep="first")

    out = out.merge(labels, on="id", how="left")
    matched = out["manual_sentiment"].notna()
    out.loc[matched, "sentiment"] = out.loc[matched, "manual_sentiment"]
    out.loc[matched, "label_source"] = "manual"
    out = out.drop(columns=["manual_sentiment"])
    out["sentiment"] = pd.Categorical(out["sentiment"], categories=SENTIMENT_ORDER, ordered=True)
    out["sent_Positif"] = (out["sentiment"] == "Positif").astype(np.int8)
    out["sent_Negatif"] = (out["sentiment"] == "Negatif").astype(np.int8)

    report.update(
        {
            "source": "manual" if matched.all() else "manual + lexicon fallback",
            "manual_file": str(path),
            "n_manual_matched": int(matched.sum()),
            "n_manual_missing": int((~matched).sum()),
            "n_manual_invalid": int(len(labels) - matched.sum()),
        }
    )
    return out, report


def create_stratified_sample(
    df: pd.DataFrame,
    fraction: float = SAMPLE_FRACTION,
    seed: int = RANDOM_STATE,
) -> pd.DataFrame:
    """Draw a topic-stratified annotation sample and add empty rater columns."""
    chunks: list[pd.DataFrame] = []
    for _, group in df.groupby("topic", observed=True):
        n = max(1, int(round(len(group) * fraction)))
        chunks.append(group.sample(n=min(n, len(group)), random_state=seed))
    sample = pd.concat(chunks, ignore_index=True)
    sample = sample.sort_values(["topic", "id"], kind="stable").reset_index(drop=True)
    sample = sample[["id", "topic", "text"]].copy()
    for column in TEMPLATE_COLUMNS[3:]:
        sample[column] = ""
    return sample[TEMPLATE_COLUMNS]


def write_interrater_template(sample: pd.DataFrame, path: str | Path) -> Path:
    """Write the blank two-rater annotation template."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    sample.to_csv(path, index=False, encoding="utf-8-sig")
    return path


def save_analysis_dataset(df: pd.DataFrame, path: str | Path) -> Path:
    """Save the anonymised, analysis-ready dataset."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    columns = [column for column in ANALYSIS_COLUMNS if column in df.columns]
    out = df[columns].sort_values(["topic", "id"], kind="stable")
    out.to_csv(path, index=False, encoding="utf-8-sig")
    return path


def sha256_file(path: str | Path) -> str:
    """Return the SHA-256 checksum of a file."""
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def dataset_summary(df: pd.DataFrame) -> dict[str, Any]:
    """Small convenience summary used by the README and notebook."""
    summary: dict[str, Any] = {
        "n": int(len(df)),
        "by_topic": {str(k): int(v) for k, v in df["topic"].value_counts().items()},
        "by_sentiment": {str(k): int(v) for k, v in df["sentiment"].value_counts().items()},
        "share_doom": float((df["topic"] == "Doom Spending").mean()),
        "share_media": float(df["has_media"].mean()),
        "mean_word_count": float(df["word_count"].mean()),
        "median_engagement": float(df["total_engagement"].median()),
        "mean_engagement": float(df["total_engagement"].mean()),
    }
    return summary
