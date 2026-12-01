# Data Collection Protocol

This document records the scraping procedure required by the course rubric. The
actual post-level export is in `data/raw/` (anonymised) and
`archive/source_data/` (private, with usernames/URLs).

## 1. Population and scope

- Platform: Threads (public posts).
- Language: Indonesian.
- Period: posts available at scrape time, 21 November 2026.
- Topic clusters:
  1. **Doom Spending** — keywords such as `spaylater`, `spinjam`, `galbay`,
     `paylater`, `riba`, `healing`, `self reward`, `utang`.
  2. **Frugal Living** — keywords such as `frugal`, `nabung`, `budgeting`,
     `hemat`, `diet hemat`, `saving`, `tabungan`.

## 2. Sampling

- **Technique:** purposive sampling based on keyword relevance, not random
  sampling.
- **Unit of analysis:** one public post (root thread or public reply).
- **Inclusion:** Indonesian text, public visibility, relevant keyword, and at
  least two word tokens.
- **Exclusion:** duplicate IDs, empty text, punctuation-only noise, and posts
  unrelated to the two topic clusters after manual inspection.
- **Final sample:** 3,271 raw posts; 3,171 clean posts (Doom Spending 2,065;
  Frugal Living 1,106). This satisfies the minimum of 100 rows.

## 3. Instrument and fields

The group's scraping script exported JSON with the following fields:

| Field | Description |
|---|---|
| `id` | Post ID |
| `username` | Account handle (removed from public release) |
| `url` | Post URL (removed from public release) |
| `timestamp` | Post timestamp |
| `text` | Post text |
| `likes` | Like count at scrape time |
| `replies` | Reply count at scrape time |
| `reposts` | Repost count at scrape time |
| `shares` | Share count at scrape time |
| `media` | Media metadata (only `type` retained publicly) |
| `links` | Link previews (removed publicly) |
| `quoted` | Quoted-post payload (removed publicly) |

The original scraper is part of the group's work files. This repository includes
the raw JSON export, the anonymiser (`scripts/anonymize_data.py`), and the full
analysis pipeline. Attach the original scraper separately when submitting the
assignment.

## 4. Preprocessing

1. Remove duplicate post IDs (0 found).
2. Strip whitespace; treat empty text as missing.
3. Remove posts with fewer than two word tokens (100 removed; 30 empty).
4. Convert engagement fields to integers; missing counts treated as zero.
5. Derive `total_engagement = likes + replies + reposts + shares`.
6. Detect IQR outliers; retain them as genuine viral posts.
7. Encode `is_doom`, `sent_Positif`, `sent_Negatif`, and `has_media`.
8. Create `log_engagement = ln(1 + total_engagement)` for linear models.

## 5. Ethics and platform terms

- Only public posts were collected; no private messages or restricted content.
- No interaction with users; no attempts to identify accounts.
- The public release removes usernames, profile URLs, media URLs, link previews,
  and quoted posts.
- Reuse must comply with Threads/Meta terms of service and applicable data
  protection rules.
- The manuscript does not claim institutional ethics approval; the group should
  follow the university's policy before formal publication.

## 6. Reproducibility note

The cleaned dataset and all analysis code are included. The raw scrape cannot be
re-run exactly because platform content changes over time; the archived JSON is
therefore the reference dataset. Record the scrape date (21 November 2026) in
the manuscript and in `outputs/run_manifest.json`.
