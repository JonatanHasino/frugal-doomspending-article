"""Central configuration for the frugal living vs. doom spending analysis."""

from __future__ import annotations

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
ANNOTATIONS_DIR = DATA_DIR / "annotations"
PROCESSED_DIR = DATA_DIR / "processed"

OUTPUTS_DIR = PROJECT_ROOT / "outputs"
TABLES_DIR = OUTPUTS_DIR / "tables"
FIGURES_DIR = PROJECT_ROOT / "figures"
DOCS_DIR = PROJECT_ROOT / "docs"
PAPER_DIR = DOCS_DIR / "paper"
PAPER_MD = PAPER_DIR / "paper.md"
PAPER_DOCX = PAPER_DIR / "STATISTIKA_UAS_revised.docx"

RAW_FILES = {
    "Doom Spending": RAW_DIR / "doom_spending.json",
    "Frugal Living": RAW_DIR / "frugal_living.json",
}

RANDOM_STATE = 42
ALPHA = 0.05
SAMPLE_FRACTION = 0.20

FEATURES = ["is_doom", "sent_Positif", "sent_Negatif", "word_count", "has_media"]

FEATURE_LABELS = {
    "const": "Konstanta",
    "is_doom": "Topik: Doom Spending",
    "sent_Positif": "Sentimen positif (ref: netral)",
    "sent_Negatif": "Sentimen negatif (ref: netral)",
    "word_count": "Panjang teks (per kata)",
    "has_media": "Keberadaan media",
}

QUADRANT_ORDER = ["Frugal-Positif", "Frugal-Negatif", "Doom-Positif", "Doom-Negatif"]
QUADRANT_LABELS = {
    "Frugal-Positif": "Frugal–Positif",
    "Frugal-Negatif": "Frugal–Negatif",
    "Doom-Positif": "Doom–Positif",
    "Doom-Negatif": "Doom–Negatif",
}

METRICS = ["likes", "replies", "total_engagement"]
METRIC_LABELS = {
    "likes": "Likes",
    "replies": "Replies",
    "total_engagement": "Total engagement",
}

FIGURE_FILES = {
    "pareto_lorenz": FIGURES_DIR / "figure_1_pareto_lorenz.png",
    "quadrant_replies": FIGURES_DIR / "figure_2_quadrant_replies.png",
    "forest_logit": FIGURES_DIR / "figure_3_forest_logit.png",
    "model_diagnostics": FIGURES_DIR / "figure_4_model_diagnostics.png",
    "linear_descriptives": FIGURES_DIR / "figure_5_linear_descriptives.png",
    "linear_diagnostics": FIGURES_DIR / "figure_6_linear_diagnostics.png",
}


def ensure_directories() -> None:
    """Create the directories that the pipeline writes to."""
    for path in (
        RAW_DIR,
        ANNOTATIONS_DIR,
        PROCESSED_DIR,
        OUTPUTS_DIR,
        TABLES_DIR,
        FIGURES_DIR,
        PAPER_DIR,
    ):
        path.mkdir(parents=True, exist_ok=True)
