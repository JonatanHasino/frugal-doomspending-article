# Data Dictionary

## Overview

The public dataset contains two JSON corpora scraped from Threads on 21 November 2026:

| File | Topic | Raw posts | Clean posts |
|---|---|---:|---:|
| `data/raw/doom_spending.json` | Doom Spending | 2,115 | 2,065 |
| `data/raw/frugal_living.json` | Frugal Living | 1,156 | 1,106 |
| **Total** | — | **3,271** | **3,171** |

Cleaning steps: duplicate post IDs removed (0), empty text flagged (30), and posts with fewer than two words removed (100). The final retention rate is 96.94%.

## Raw JSON fields (public release)

| Field | Type | Description | Notes |
|---|---|---|---|
| `id` | string | Threads post ID | Retained for reproducibility |
| `timestamp` | ISO 8601 string | Post timestamp | UTC |
| `text` | string | Post text | Public post content |
| `likes` | integer | Like count at scrape time | ≥ 0 |
| `replies` | integer | Reply count at scrape time | ≥ 0 |
| `reposts` | integer | Repost count at scrape time | ≥ 0 |
| `shares` | integer | Share count at scrape time | ≥ 0 |
| `media` | array of objects | Media metadata | Only `type` retained in public release |

Removed from the public release: `username`, `url`, media `src`/`alt`, `links`, and `quoted`.

## Analysis dataset (`data/processed/analysis_dataset.csv`)

| Column | Type | Description |
|---|---|---|
| `id` | string | Post ID |
| `topic` | string | `Doom Spending` or `Frugal Living` |
| `is_doom` | 0/1 | 1 = Doom Spending, 0 = Frugal Living |
| `timestamp` | string | Post timestamp |
| `text` | string | Post text |
| `likes` | integer | Like count |
| `replies` | integer | Reply count |
| `reposts` | integer | Repost count |
| `shares` | integer | Share count |
| `has_media` | 0/1 | 1 = at least one media item |
| `word_count` | integer | Number of `\w+` tokens in `text` |
| `total_engagement` | integer | `likes + replies + reposts + shares` |
| `sentiment` | string | `Positif`, `Negatif`, or `Netral` (lexicon baseline) |
| `sent_Positif` | 0/1 | Dummy for positive sentiment |
| `sent_Negatif` | 0/1 | Dummy for negative sentiment |
| `label_source` | string | `lexicon` or `manual` |

## Derived variables used in the manuscript

| Variable | Definition | Role |
|---|---|---|
| `E_i` | `total_engagement` for post *i* | Engagement outcome |
| `Y` | 1 if `E_i > Q3` (`Q3 = 2.00`), else 0 | Primary binary high-engagement outcome |
| `X1` | `is_doom` | Topic predictor |
| `X2,Pos` | `sent_Positif` (reference: Netral) | Sentiment predictor |
| `X2,Neg` | `sent_Negatif` (reference: Netral) | Sentiment predictor |
| `X3` | `word_count` | Text-length predictor |
| `X4` | `has_media` | Media-presence predictor |
| `log_engagement` | `ln(1 + total_engagement)` | Interval outcome for ANOVA and linear regression |
| `quadrant` | Four non-neutral topic–sentiment combinations | Grouping variable for ANOVA/Tukey and Kruskal–Wallis |

## Descriptive numbers

| Statistic | Value |
|---|---:|
| Clean N | 3,171 |
| Doom Spending | 2,065 (65.12%) |
| Frugal Living | 1,106 (34.88%) |
| Media presence | 312 (9.84%) |
| Media presence — Doom | 274 (13.27%) |
| Media presence — Frugal | 38 (3.44%) |
| Mean word count | 21.11 |
| Median word count | 14 |
| Max word count | 97 |
| Zero likes | 1,712 (53.99%) |
| Zero replies | 2,188 (69.00%) |
| Zero total engagement | 1,369 (43.17%) |
| Total engagement sum | 212,296 |
| Max likes | 58,400 |
| Max replies | 5,800 |

> Note: counts for media and word count are computed from the cleaned dataset. The manuscript reports percentages rounded to two decimals.

## Annotation template

`data/annotations/sample_20pct_interrater_template.csv` contains 634 posts:

| Topic | n |
|---|---:|
| Doom Spending | 413 |
| Frugal Living | 221 |

Columns: `id`, `topic`, `text`, `rater1_topic`, `rater2_topic`, `rater1_sentiment`, `rater2_sentiment`.

After both raters fill the template, save it as `data/annotations/sample_20pct_interrater_filled.csv` and compute Cohen's κ with:

```bash
python -c "from sklearn.metrics import cohen_kappa_score; import pandas as pd; d=pd.read_csv('data/annotations/sample_20pct_interrater_filled.csv').dropna(); print(cohen_kappa_score(d['rater1_sentiment'], d['rater2_sentiment']))"
```

For a full manual label file, save `data/annotations/labeled_full_dataset.csv` with columns `id` and `sentiment`; the pipeline will use it automatically and fall back to the lexicon for missing IDs.
