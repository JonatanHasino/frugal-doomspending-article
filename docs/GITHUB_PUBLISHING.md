# Publishing to GitHub

This repository is already structured for a public GitHub release. The steps below assume Git is installed and the folder is not yet a repository.

## 1. Pre-flight checks

From the repository root:

```bash
git status
```

If Git is not initialised yet, initialise it:

```bash
git init
git branch -M main
```

Check that private material is ignored:

```bash
git check-ignore -v archive/source_data/doom_spending_raw.json
git check-ignore -v archive/original/STATISTIKA UAS_original.docx
```

Both commands should print a matching `.gitignore` rule. If not, do not commit the file.

Confirm that no username or profile URL remains in the public data:

```bash
python - <<'PY'
import json, pathlib
for path in pathlib.Path('data/raw').glob('*.json'):
    data = json.loads(path.read_text(encoding='utf-8'))
    post = data['posts'][0]
    print(path.name, sorted(post.keys()))
    assert 'username' not in post and 'url' not in post
print('OK: public data is anonymised')
PY
```

On Windows PowerShell, the heredoc form may not work; use:

```powershell
python -c "import json,pathlib; [print(p.name, sorted(json.loads(p.read_text(encoding='utf-8'))['posts'][0].keys())) for p in pathlib.Path('data/raw').glob('*.json')]"
```

## 2. Create the repository on GitHub

1. Go to <https://github.com/new>.
2. Repository name: `frugal-doomspending-article`.
3. Visibility: Public.
4. Do **not** initialise with README, .gitignore, or license (they already exist).
5. Create the repository.

## 3. Connect and push

Replace `your-username` with your GitHub username:

```bash
git remote add origin https://github.com/your-username/frugal-doomspending-article.git
git add .
git commit -m "Initial public release: data, pipeline, figures, manuscript"
git push -u origin main
```

If you use SSH:

```bash
git remote add origin git@github.com:your-username/frugal-doomspending-article.git
```

## 4. Repository settings

Recommended description:

> Reproducible statistical analysis of frugal living vs. doom spending discourse on Threads (N = 3,171), with logistic regression, non-parametric tests, figures, and a revised manuscript.

Recommended topics:

`statistics`, `sentiment-analysis`, `logistic-regression`, `kruskal-wallis`, `pareto`, `threads`, `indonesia`, `reproducible-research`, `python`.

Enable:

- **Issues** for bug reports.
- **Discussions** (optional) for questions.
- **Actions** so the CI workflow runs.
- **Pages** (optional) if you want to publish a rendered report.

## 5. Update repository-specific placeholders

Search and replace:

- `your-username` in `README.md`, `CITATION.cff`, and this file.
- Verify the group metadata in `docs/paper/paper.md` (front matter): group name, members/NIM, lecturer, program, and institution.
- Verify `Kelompok 4 — AI (Aldo Intelligence)` in `LICENSE`, `CITATION.cff`, and `README.md` if the group name changes.

Then rebuild the DOCX:

```bash
python scripts/build_paper_docx.py
```

Commit the updated DOCX and paper source together.

## 6. Release a version

1. Go to **Releases → Draft a new release**.
2. Tag: `v1.0.0`.
3. Title: `v1.0.0 — initial public release`.
4. Attach:
   - `docs/paper/STATISTIKA_UAS_revised.docx`
   - `figures/figure_1_pareto_lorenz.png` … `figure_4_model_diagnostics.png`
   - `outputs/stats_results.json`
5. Publish.

A release makes the exact manuscript and outputs citable even if the repository changes later.

## 7. Optional: Zenodo DOI

1. Link GitHub to Zenodo: <https://zenodo.org/account/settings/github/>.
2. Enable the repository.
3. Create a GitHub release; Zenodo will archive it and mint a DOI.
4. Add the DOI badge to `README.md` and `CITATION.cff`.

## 8. Optional: GitHub Pages

If you want a browser-readable version of the paper, you can render `docs/paper/paper.md` with a static site generator or convert it to HTML. A simple option is to publish the DOCX/PDF through a release rather than Pages. If you use Pages:

- Settings → Pages → Source: `Deploy from a branch`.
- Branch: `main`, folder: `/docs`.
- Add an `index.html` or a generated HTML version of the paper.

## 9. What not to commit

- `.venv/`, `.venv-analysis/`, and other virtual environments.
- `archive/source_data/` (raw usernames/URLs).
- `archive/original/STATISTIKA UAS_original.docx` (large source file; keep locally).
- Temporary logs, `~$*.docx`, and scratch files.
- Any file containing usernames, profile URLs, or media URLs.

## 10. CI check

The workflow `.github/workflows/ci.yml` runs on every push:

1. Installs dependencies.
2. Runs `pytest`.
3. Re-runs the pipeline with 10 random draws.
4. Uploads figures/tables as artifacts.

If CI fails, open the Actions tab and inspect the failing step. The most common causes are a missing data file or a changed dependency version.
