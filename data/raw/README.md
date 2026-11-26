# Raw data (public, anonymised)

Files:

- `doom_spending.json`
- `frugal_living.json`

These are the public, anonymised copies used by the pipeline. They retain post
text, timestamps, engagement counts, and a media-presence flag, but remove:

- username and display name,
- profile URL and post URL,
- media CDN URLs and alt text,
- link previews,
- quoted-post payloads.

The original scraped files are stored privately in `archive/source_data/` and are
not part of the public repository. See `docs/DATA_DICTIONARY.md` for the field
definitions and `LICENSE-TEXT.md` for reuse conditions.

## Regenerating the public files

If you have the private raw files:

```bash
python scripts/anonymize_data.py
```

The script reads `archive/source_data/doom_spending_raw.json` and
`archive/source_data/frugal_living_raw.json` and writes the anonymised versions
to this folder.

## Do not

- Do not add usernames, profile URLs, or media URLs back into these files.
- Do not hand-edit the JSON; rerun the anonymiser instead.
- Do not commit `archive/source_data/`.
