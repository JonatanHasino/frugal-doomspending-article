"""Baseline Indonesian sentiment lexicon used in the manuscript.

The lexicon is intentionally identical to the baseline described in the paper.
It is a transparent silver-standard classifier, not a substitute for the planned
two-rater manual annotation.  Multi-word entries in the original list are kept
for provenance, but scoring uses unigram intersections exactly as in the
original analysis; the returned ``sent_score`` is therefore comparable with the
reported results.
"""

from __future__ import annotations

import re
from collections.abc import Iterable

import numpy as np
import pandas as pd

_TOKEN_RE = re.compile(r"[a-z]+")

POSITIVE_WORDS = frozenset(
    {
        "alhamdulillah",
        "semangat",
        "keren",
        "bagus",
        "hebat",
        "selamat",
        "congrats",
        "terbantu",
        "ngebantu",
        "membantu",
        "setuju",
        "syukur",
        "bersyukur",
        "bahagia",
        "happy",
        "seneng",
        "senang",
        "mantap",
        "mantep",
        "salut",
        "bijak",
        "aman",
        "lunas",
        "berkah",
        "aamiin",
        "amin",
        "doain",
        "doa",
        "sehat",
        "tenang",
        "positif",
        "motivasi",
        "worth",
        "hemat",
        "saving",
        "nabung",
        "oke",
        "enak",
        "sukses",
        "rejeki",
        "rezeki",
        "cukup",
        "balance",
        "seimbang",
        "terharu",
        "bangga",
    }
)

NEGATIVE_WORDS = frozenset(
    {
        "sedih",
        "stress",
        "stres",
        "pusing",
        "galbay",
        "telbay",
        "teror",
        "denda",
        "riba",
        "haram",
        "dosa",
        "miskin",
        "iri",
        "dengki",
        "sirik",
        "pelit",
        "kikir",
        "benalu",
        "parasit",
        "beban",
        "nyusahin",
        "egois",
        "culas",
        "licik",
        "gengsi",
        "bodoh",
        "goblok",
        "anjing",
        "anzyng",
        "bangkrut",
        "anjlok",
        "rugi",
        "boncos",
        "mencekik",
        "ngeri",
        "takut",
        "panik",
        "menyesal",
        "nyesel",
        "kalap",
        "konsumtif",
        "boros",
        "minus",
        "mepet",
        "susah",
        "capek",
        "cape",
        "julid",
        "hujat",
        "toxic",
        "sampah",
        "jebakan",
        "gila",
        "gagal",
        "nyungsep",
        "utang",
        "hutang",
        "lingkaran setan",
    }
)

SENTIMENT_ORDER = ["Negatif", "Netral", "Positif"]


def tokenize(text: str) -> set[str]:
    """Return the set of lowercase ASCII word tokens in ``text``."""
    return set(_TOKEN_RE.findall(str(text).lower()))


def score_text(text: str) -> tuple[int, int]:
    """Return ``(positive_hits, negative_hits)`` for a single post."""
    tokens = tokenize(text)
    return len(tokens & POSITIVE_WORDS), len(tokens & NEGATIVE_WORDS)


def classify_text(text: str) -> str:
    """Classify one post as Positif, Negatif, or Netral."""
    positive, negative = score_text(text)
    if positive > negative:
        return "Positif"
    if negative > positive:
        return "Negatif"
    return "Netral"


def add_lexicon_sentiment(df: pd.DataFrame, text_col: str = "text") -> pd.DataFrame:
    """Add lexicon scores and labels to a post-level DataFrame."""
    out = df.copy()
    texts = out[text_col].fillna("").astype(str).tolist()
    token_sets = [tokenize(text) for text in texts]
    positive = np.fromiter(
        (len(tokens & POSITIVE_WORDS) for tokens in token_sets),
        dtype=np.int16,
        count=len(token_sets),
    )
    negative = np.fromiter(
        (len(tokens & NEGATIVE_WORDS) for tokens in token_sets),
        dtype=np.int16,
        count=len(token_sets),
    )
    out["pos_hits"] = positive
    out["neg_hits"] = negative
    out["sent_score"] = positive.astype(int) - negative.astype(int)
    out["sentiment"] = np.select(
        [out["pos_hits"] > out["neg_hits"], out["neg_hits"] > out["pos_hits"]],
        ["Positif", "Negatif"],
        default="Netral",
    )
    out["sentiment"] = pd.Categorical(out["sentiment"], categories=SENTIMENT_ORDER, ordered=True)
    out["sent_Positif"] = (out["sentiment"] == "Positif").astype(np.int8)
    out["sent_Negatif"] = (out["sentiment"] == "Negatif").astype(np.int8)
    return out


def lexicon_frame() -> pd.DataFrame:
    """Return the lexicon as a two-column table for the appendix."""
    return pd.DataFrame(
        {
            "Kategori": ["Positif", "Negatif"],
            "Kata/frasa": [
                ", ".join(sorted(POSITIVE_WORDS)),
                ", ".join(sorted(NEGATIVE_WORDS)),
            ],
        }
    )


def lexicon_words(category: str) -> Iterable[str]:
    """Return a sorted iterable of words for one lexicon category."""
    if category.lower() == "positif":
        return sorted(POSITIVE_WORDS)
    if category.lower() == "negatif":
        return sorted(NEGATIVE_WORDS)
    raise ValueError("category must be 'Positif' or 'Negatif'")
