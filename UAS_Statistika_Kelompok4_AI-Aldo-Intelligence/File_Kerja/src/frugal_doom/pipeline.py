"""End-to-end analysis pipeline.

Run with::

    python run_pipeline.py --build-paper

The pipeline is deliberately explicit: every stage writes a table, a figure, or
a machine-readable result so the manuscript can be audited without re-running
the models.
"""

from __future__ import annotations

import argparse
import json
import logging
import platform
import sys
import time
from collections.abc import Mapping
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import scipy
import sklearn
import statsmodels

from .config import (
    ANNOTATIONS_DIR,
    FIGURES_DIR,
    OUTPUTS_DIR,
    PAPER_DOCX,
    PAPER_MD,
    PROCESSED_DIR,
    RANDOM_STATE,
    RAW_FILES,
    ensure_directories,
)
from .data import (
    add_labels,
    clean_posts,
    create_stratified_sample,
    load_raw_dataset,
    save_analysis_dataset,
    sha256_file,
    write_interrater_template,
)
from .linear import (
    add_linear_features,
    anova_analysis,
    compare_linear_models,
    correlation_pairs,
    fit_multiple_linear,
    fit_simple_linear,
)
from .models import (
    fit_logistic,
    fit_negative_binomial,
    fit_zero_inflated_negative_binomial,
    sensitivity_thresholds,
)
from .plots import (
    plot_forest,
    plot_linear_descriptives,
    plot_linear_diagnostics,
    plot_model_diagnostics,
    plot_pareto_lorenz,
    plot_quadrant_replies,
)
from .sentiment import lexicon_frame
from .stats import (
    chi_square_association,
    descriptive_table,
    dunn_posthoc,
    kruskal_wallis_quadrants,
)
from .tables import write_all_tables

LOGGER = logging.getLogger("frugal_doom")


def _jsonable(value: Any) -> Any:
    """Convert pandas/numpy objects into JSON-serialisable values."""
    if isinstance(value, (np.integer,)):
        return int(value)
    if isinstance(value, (np.floating,)):
        return float(value)
    if isinstance(value, (np.bool_,)):
        return bool(value)
    if isinstance(value, (pd.Timestamp, datetime)):
        return value.isoformat()
    if isinstance(value, pd.DataFrame):
        return [_jsonable(record) for record in value.to_dict(orient="records")]
    if isinstance(value, pd.Series):
        return [_jsonable(item) for item in value.tolist()]
    if isinstance(value, dict):
        return {str(key): _jsonable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_jsonable(item) for item in value]
    if pd.isna(value) if not isinstance(value, (list, dict, tuple, str, bytes)) else False:
        return None
    return value


def _package_versions() -> dict[str, str]:
    return {
        "python": platform.python_version(),
        "numpy": np.__version__,
        "pandas": pd.__version__,
        "scipy": scipy.__version__,
        "statsmodels": statsmodels.__version__,
        "scikit-learn": sklearn.__version__,
    }


def _write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(_jsonable(payload), ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def _summary_payload(
    *,
    quality: dict[str, Any],
    labels_report: dict[str, Any],
    sample: pd.DataFrame,
    descriptives: pd.DataFrame,
    chi: dict[str, Any],
    kw: dict[str, Any],
    dunn: pd.DataFrame,
    logit: dict[str, Any],
    negative_binomial: dict[str, Any],
    zinb: dict[str, Any] | None,
    sensitivity: dict[str, Any],
    anova: dict[str, Any],
    correlation: pd.DataFrame,
    simple_linear: dict[str, Any],
    multiple_linear: dict[str, Any],
    model_comparison: pd.DataFrame,
    lexicon: pd.DataFrame,
) -> dict[str, Any]:
    return {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "software": _package_versions(),
        "data_quality": quality,
        "labels": labels_report,
        "annotation_sample": {
            "n": int(len(sample)),
            "by_topic": {str(k): int(v) for k, v in sample["topic"].value_counts().items()},
        },
        "descriptives": descriptives.to_dict(orient="records"),
        "chi_square": {
            "crosstab": chi["crosstab"].reset_index().to_dict(orient="records"),
            "percentages": chi["percentages"].reset_index().to_dict(orient="records"),
            "adjusted_residuals": chi["adjusted_residuals"].reset_index().to_dict(orient="records"),
            "chi2": chi["chi2"],
            "p_value": chi["p_value"],
            "dof": chi["dof"],
            "cramers_v": chi["cramers_v"],
            "n": chi["n"],
            "min_expected": chi["min_expected"],
        },
        "kruskal_wallis": {
            "summary": kw["summary"].reset_index().to_dict(orient="records"),
            "h_stat": kw["h_stat"],
            "p_value": kw["p_value"],
            "dof": kw["dof"],
            "epsilon_squared": kw["epsilon_squared"],
            "n": kw["n"],
        },
        "dunn": dunn.to_dict(orient="records"),
        "logistic": {
            "table": logit["table"].to_dict(orient="records"),
            "ame": logit["ame"].to_dict(orient="records"),
            "metrics": logit["metrics"],
        },
        "negative_binomial": {
            "table": negative_binomial["table"].to_dict(orient="records"),
            "metrics": negative_binomial["metrics"],
        },
        "zero_inflated_negative_binomial": (
            None
            if zinb is None
            else {"table": zinb["table"].to_dict(orient="records"), "metrics": zinb["metrics"]}
        ),
        "sensitivity": sensitivity["table"].to_dict(orient="records"),
        "anova": {
            "group_table": anova["group_table"].to_dict(orient="records"),
            "anova_table": anova["anova_table"].to_dict(orient="records"),
            "tukey_table": anova["tukey_table"].to_dict(orient="records"),
            "levene_stat": anova["levene_stat"],
            "levene_p": anova["levene_p"],
            "welch_f": anova["welch_f"],
            "welch_p": anova["welch_p"],
            "h_stat": anova["h_stat"],
            "h_p": anova["h_p"],
            "f_stat": anova["f_stat"],
            "f_p": anova["f_p"],
            "eta_squared": anova["eta_squared"],
        },
        "correlation": correlation.to_dict(orient="records"),
        "simple_linear": {
            "table": simple_linear["table"].to_dict(orient="records"),
            "metrics": simple_linear["metrics"],
        },
        "multiple_linear": {
            "table": multiple_linear["table"].to_dict(orient="records"),
            "metrics": multiple_linear["metrics"],
        },
        "model_comparison": model_comparison.to_dict(orient="records"),
        "lexicon": lexicon.to_dict(orient="records"),
    }


def _write_summary_markdown(payload: dict[str, Any], path: Path) -> None:
    quality = payload["data_quality"]
    desc = pd.DataFrame(payload["descriptives"])
    chi = payload["chi_square"]
    kw = payload["kruskal_wallis"]
    logit = payload["logistic"]
    nb = payload["negative_binomial"]
    lines = [
        "# Ringkasan hasil pipeline",
        "",
        f"- Data mentah: **{quality['n_raw']:,}** unggahan; setelah pembersihan: **{quality['n_clean']:,}**.".replace(
            ",", "."
        ),
        f"- Duplikat ID: {quality['n_duplicate_ids']}; teks < 2 kata: {quality['n_short_text']}.",
        f"- Chi-square: χ²({chi['dof']}) = {chi['chi2']:.4f}; p = {chi['p_value']:.4e}; Cramér's V = {chi['cramers_v']:.4f}.",
        f"- Kruskal–Wallis: H({kw['dof']}) = {kw['h_stat']:.4f}; p = {kw['p_value']:.4e}; ε² = {kw['epsilon_squared']:.4f}.",
        f"- Logit: Nagelkerke R² = {logit['metrics']['nagelkerke']:.4f}; AUC = {logit['metrics']['auc']:.4f}; "
        f"Hosmer–Lemeshow p = {logit['metrics']['hosmer_lemeshow']['p_value']:.4f}.",
        f"- Binomial negatif (α = 1,0): AIC = {nb['metrics']['aic']:.2f}.",
        f"- ANOVA log engagement: F = {payload['anova']['f_stat']:.4f}; p = {payload['anova']['f_p']:.4e}; "
        f"η² = {payload['anova']['eta_squared']:.4f}.",
        f"- Regresi linear berganda: R² = {payload['multiple_linear']['metrics']['r2']:.4f}; "
        f"adjusted R² = {payload['multiple_linear']['metrics']['adj_r2']:.4f}; "
        f"F = {payload['multiple_linear']['metrics']['f']:.4f}.",
        "",
        "## Statistika deskriptif",
        "",
        desc.to_markdown(index=False, floatfmt=".4f"),
        "",
        "## Tabel logit",
        "",
        pd.DataFrame(logit["table"]).to_markdown(index=False, floatfmt=".4f"),
        "",
        "## ANOVA log engagement",
        "",
        pd.DataFrame(payload["anova"]["anova_table"]).to_markdown(index=False, floatfmt=".4f"),
        "",
        "## Regresi linear berganda",
        "",
        pd.DataFrame(payload["multiple_linear"]["table"]).to_markdown(index=False, floatfmt=".4f"),
        "",
    ]
    path.write_text("\n".join(lines), encoding="utf-8")


def run_pipeline(
    *,
    raw_files: Mapping[str, str | Path] | None = None,
    output_dir: str | Path | None = None,
    figures_dir: str | Path | None = None,
    tables_dir: str | Path | None = None,
    seed: int = RANDOM_STATE,
    n_random: int = 100,
    make_plots: bool = True,
    build_paper: bool = False,
) -> dict[str, Any]:
    """Run the full pipeline and return the in-memory results dictionary."""
    started = time.perf_counter()
    ensure_directories()
    output_dir = Path(output_dir) if output_dir else OUTPUTS_DIR
    figures_dir = Path(figures_dir) if figures_dir else FIGURES_DIR
    tables_dir = Path(tables_dir) if tables_dir else output_dir / "tables"
    for path in (output_dir, figures_dir, tables_dir):
        path.mkdir(parents=True, exist_ok=True)

    LOGGER.info("1/7 Memuat dan membersihkan data")
    raw = load_raw_dataset(raw_files or RAW_FILES)
    clean, quality = clean_posts(raw)
    manual_path = ANNOTATIONS_DIR / "labeled_full_dataset.csv"
    df, labels_report = add_labels(clean, manual_path if manual_path.exists() else None)
    save_analysis_dataset(df, PROCESSED_DIR / "analysis_dataset.csv")

    LOGGER.info("2/7 Membuat template anotasi 20%% (N=%s)", len(df))
    sample = create_stratified_sample(df, seed=seed)
    write_interrater_template(sample, ANNOTATIONS_DIR / "sample_20pct_interrater_template.csv")

    LOGGER.info("3/7 Statistika deskriptif, normalitas, dan Pareto")
    descriptives = descriptive_table(df, ["likes", "replies", "total_engagement"])

    LOGGER.info("4/7 Uji asosiasi dan komparasi non-parametrik")
    chi = chi_square_association(df)
    kw = kruskal_wallis_quadrants(df)
    dunn = dunn_posthoc(kw["data"])

    LOGGER.info("5/7 Regresi logistik dan binomial negatif")
    logit = fit_logistic(df, seed=seed)
    negative_binomial = fit_negative_binomial(df, alpha=1.0)
    zinb = fit_zero_inflated_negative_binomial(df)
    sensitivity = sensitivity_thresholds(df, n_random=n_random, seed=seed)

    LOGGER.info("5b/7 ANOVA, korelasi, dan regresi linear")
    linear_df = add_linear_features(df)
    anova = anova_analysis(linear_df)
    correlation = correlation_pairs(linear_df)
    simple_linear = fit_simple_linear(linear_df)
    multiple_linear = fit_multiple_linear(linear_df)
    model_comparison = compare_linear_models(simple_linear, multiple_linear)
    lexicon = lexicon_frame()

    results: dict[str, Any] = {
        "data": df,
        "quality": quality,
        "labels": labels_report,
        "sample": sample,
        "descriptives": descriptives,
        "chi_square": chi,
        "kruskal": kw,
        "dunn": dunn,
        "logit": logit,
        "negative_binomial": negative_binomial,
        "zinb": zinb,
        "sensitivity": sensitivity,
        "anova": anova,
        "correlation": correlation,
        "simple_linear": simple_linear,
        "multiple_linear": multiple_linear,
        "model_comparison": model_comparison,
        "lexicon": lexicon,
    }

    LOGGER.info("6/7 Menulis tabel dan gambar")
    written_tables = write_all_tables(results, tables_dir)
    written_figures: list[Path] = []
    if make_plots:
        written_figures = [
            plot_pareto_lorenz(df, figures_dir / "figure_1_pareto_lorenz.png"),
            plot_quadrant_replies(kw, figures_dir / "figure_2_quadrant_replies.png"),
            plot_forest(logit["table"], figures_dir / "figure_3_forest_logit.png"),
            plot_model_diagnostics(
                logit["predictions"],
                logit["calibration"],
                figures_dir / "figure_4_model_diagnostics.png",
            ),
            plot_linear_descriptives(
                linear_df,
                anova,
                correlation,
                simple_linear,
                figures_dir / "figure_5_linear_descriptives.png",
            ),
            plot_linear_diagnostics(
                multiple_linear,
                figures_dir / "figure_6_linear_diagnostics.png",
            ),
        ]

    LOGGER.info("7/7 Menulis hasil JSON dan manifest")
    payload = _summary_payload(
        quality=quality,
        labels_report=labels_report,
        sample=sample,
        descriptives=descriptives,
        chi=chi,
        kw=kw,
        dunn=dunn,
        logit=logit,
        negative_binomial=negative_binomial,
        zinb=zinb,
        sensitivity=sensitivity,
        anova=anova,
        correlation=correlation,
        simple_linear=simple_linear,
        multiple_linear=multiple_linear,
        model_comparison=model_comparison,
        lexicon=lexicon,
    )
    _write_json(output_dir / "stats_results.json", payload)
    _write_summary_markdown(payload, output_dir / "analysis_summary.md")

    runtime = time.perf_counter() - started
    manifest = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "runtime_seconds": round(runtime, 3),
        "seed": seed,
        "n_random_draws": n_random,
        "software": _package_versions(),
        "inputs": {
            str(topic): {
                "path": str(Path(path)),
                "sha256": sha256_file(path),
                "rows": int((raw["topic"] == topic).sum()),
            }
            for topic, path in (raw_files or RAW_FILES).items()
        },
        "data_quality": quality,
        "outputs": {
            "figures": [str(path) for path in written_figures],
            "tables": {name: str(path) for name, path in written_tables.items()},
            "processed_dataset": str(PROCESSED_DIR / "analysis_dataset.csv"),
            "stats_results": str(output_dir / "stats_results.json"),
        },
    }
    _write_json(output_dir / "run_manifest.json", manifest)

    if build_paper:
        if not PAPER_MD.exists():
            LOGGER.warning("paper.md tidak ditemukan; DOCX tidak dibangun")
        else:
            from .reporting import build_paper_docx

            LOGGER.info("Membangun DOCX dari %s", PAPER_MD)
            build_paper_docx(PAPER_MD, PAPER_DOCX)

    LOGGER.info("Selesai dalam %.1f detik", runtime)
    return results


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Pipeline statistika frugal living vs. doom spending (Threads)"
    )
    parser.add_argument("--output-dir", type=Path, default=None, help="Folder output utama")
    parser.add_argument("--figures-dir", type=Path, default=None, help="Folder gambar")
    parser.add_argument("--tables-dir", type=Path, default=None, help="Folder tabel")
    parser.add_argument("--seed", type=int, default=RANDOM_STATE, help="Random seed")
    parser.add_argument(
        "--random-draws",
        type=int,
        default=100,
        help="Jumlah penarikan acak untuk uji sensitivitas tie-break",
    )
    parser.add_argument("--no-plots", action="store_true", help="Lewati pembuatan gambar")
    parser.add_argument("--build-paper", action="store_true", help="Bangun DOCX dari paper.md")
    return parser


def main(argv: list[str] | None = None) -> int:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)-7s | %(message)s",
        datefmt="%H:%M:%S",
    )
    args = _build_parser().parse_args(argv)
    try:
        run_pipeline(
            output_dir=args.output_dir,
            figures_dir=args.figures_dir,
            tables_dir=args.tables_dir,
            seed=args.seed,
            n_random=args.random_draws,
            make_plots=not args.no_plots,
            build_paper=args.build_paper,
        )
    except Exception as exc:  # pragma: no cover - CLI guard
        LOGGER.error("Pipeline gagal: %s", exc)
        raise
    return 0


if __name__ == "__main__":
    sys.exit(main())
