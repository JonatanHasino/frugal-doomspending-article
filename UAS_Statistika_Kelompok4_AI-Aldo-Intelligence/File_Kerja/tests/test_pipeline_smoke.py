from __future__ import annotations

from pathlib import Path

from frugal_doom.pipeline import run_pipeline


def test_pipeline_smoke(tmp_path: Path) -> None:
    output_dir = tmp_path / "outputs"
    figures_dir = tmp_path / "figures"
    tables_dir = output_dir / "tables"
    results = run_pipeline(
        output_dir=output_dir,
        figures_dir=figures_dir,
        tables_dir=tables_dir,
        n_random=2,
        make_plots=True,
        build_paper=False,
    )
    assert len(results["data"]) == 3171
    assert (output_dir / "stats_results.json").exists()
    assert (output_dir / "run_manifest.json").exists()
    assert (tables_dir / "table_1_descriptives.md").exists()
    assert (figures_dir / "figure_1_pareto_lorenz.png").exists()
    assert (figures_dir / "figure_4_model_diagnostics.png").exists()
