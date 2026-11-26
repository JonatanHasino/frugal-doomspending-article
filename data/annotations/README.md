# Annotation workspace

## Files

| File | Purpose |
|---|---|
| `sample_20pct_interrater_template.csv` | Blank template for two independent raters (n = 634) |
| `sample_20pct_interrater_filled.csv` | Filled template (create after annotation) |
| `labeled_full_dataset.csv` | Optional full manual labels (columns: `id`, `sentiment`) |

## Template columns

- `id`: post ID (do not edit)
- `topic`: original topic label (do not edit)
- `text`: post text (do not edit)
- `rater1_topic`, `rater2_topic`: `Frugal Living` or `Doom Spending`
- `rater1_sentiment`, `rater2_sentiment`: `Positif`, `Negatif`, or `Netral`

## Protocol

1. Two raters fill their own columns independently and blindly.
2. Do not discuss labels until both are finished.
3. Save the completed file as `sample_20pct_interrater_filled.csv`.
4. Compute Cohen's κ:

   ```bash
   python - <<'PY'
   import pandas as pd
   from sklearn.metrics import cohen_kappa_score
   df = pd.read_csv('data/annotations/sample_20pct_interrater_filled.csv').dropna(
       subset=['rater1_sentiment', 'rater2_sentiment']
   )
   print('n =', len(df))
   print('kappa sentiment =', cohen_kappa_score(df['rater1_sentiment'], df['rater2_sentiment']))
   print('kappa topic =', cohen_kappa_score(df['rater1_topic'], df['rater2_topic']))
   PY
   ```

5. Interpret κ with Landis & Koch (1977):
   - < 0.21: slight
   - 0.21–0.40: fair
   - 0.41–0.60: moderate
   - 0.61–0.80: substantial
   - 0.81–1.00: almost perfect

6. Report the final κ in Section 3.2 and 4.1 of the manuscript, then rebuild the DOCX.

## Notes

- The 20% sample is stratified by topic, not by sentiment, so the class distribution mirrors the corpus.
- The baseline lexicon labels are **not** a substitute for manual validation.
- Keep the raw text unchanged; do not normalise or translate during annotation.
