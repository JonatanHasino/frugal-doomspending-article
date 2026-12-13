"""Publication-quality figures for the manuscript."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
import pandas as pd
import seaborn as sns
from scipy import stats

from .config import METRIC_LABELS, QUADRANT_LABELS, QUADRANT_ORDER
from .formatting import fmt_num, fmt_or_ci
from .linear import lowess_line
from .models import roc_and_calibration
from .stats import lorenz_curve, top_share

COLORS = {
    "likes": "#1f77b4",
    "replies": "#d62728",
    "total_engagement": "#2ca02c",
    "frugal": "#2a9d8f",
    "doom": "#e76f51",
    "accent": "#264653",
    "muted": "#8d99ae",
}


def apply_style() -> None:
    """Apply a consistent, print-friendly Matplotlib style."""
    sns.set_theme(style="whitegrid", context="paper")
    plt.rcParams.update(
        {
            "font.family": "Times New Roman",
            "font.size": 9.5,
            "axes.titlesize": 10.5,
            "axes.titleweight": "bold",
            "axes.labelsize": 9.5,
            "xtick.labelsize": 8.5,
            "ytick.labelsize": 8.5,
            "legend.fontsize": 8.5,
            "figure.dpi": 120,
            "savefig.dpi": 300,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.edgecolor": "#444444",
            "grid.color": "#d9d9d9",
            "grid.linewidth": 0.6,
        }
    )


def plot_pareto_lorenz(df: pd.DataFrame, path: str | Path) -> Path:
    """Figure 1: Lorenz curves and top-20% concentration shares."""
    apply_style()
    fig, axes = plt.subplots(1, 2, figsize=(12.4, 4.9))

    for metric in ["likes", "replies", "total_engagement"]:
        population, cumulative = lorenz_curve(df[metric].values)
        axes[0].plot(
            population * 100,
            cumulative * 100,
            color=COLORS[metric],
            linewidth=2.2,
            label=METRIC_LABELS[metric],
        )

    axes[0].plot(
        [0, 100],
        [0, 100],
        linestyle="--",
        color="#777777",
        linewidth=1.1,
        label="Kesetaraan sempurna",
    )
    axes[0].axvline(80, color="#444444", linestyle=":", linewidth=1.0)
    likes_pop, likes_cum = lorenz_curve(df["likes"].values)
    bottom_80_share = np.interp(0.80, likes_pop, likes_cum) * 100
    axes[0].annotate(
        f"80% unggahan terbawah\nhanya {fmt_num(bottom_80_share, 2)}% likes",
        xy=(80, bottom_80_share),
        xytext=(31, 34),
        fontsize=8.2,
        arrowprops={"arrowstyle": "->", "color": "#444444", "lw": 0.9},
        bbox={"boxstyle": "round,pad=0.25", "fc": "white", "ec": "#cccccc", "alpha": 0.9},
    )
    axes[0].set_xlim(0, 100)
    axes[0].set_ylim(0, 100)
    axes[0].set_xlabel("Persentase kumulatif unggahan (rendah → tinggi)")
    axes[0].set_ylabel("Persentase kumulatif interaksi (%)")
    axes[0].set_title("A. Kurva Lorenz distribusi interaksi")
    axes[0].legend(loc="upper left", frameon=True, framealpha=0.9)

    shares = [
        top_share(df[metric].values, 0.20) for metric in ["likes", "replies", "total_engagement"]
    ]
    labels = [METRIC_LABELS[metric] for metric in ["likes", "replies", "total_engagement"]]
    colors = [COLORS[metric] for metric in ["likes", "replies", "total_engagement"]]
    bars = axes[1].barh(labels[::-1], shares[::-1], color=colors[::-1], height=0.55)
    axes[1].axvline(80, color="#d62728", linestyle="--", linewidth=1.2, label="Patokan Pareto 80%")
    for bar, value in zip(bars, shares[::-1], strict=False):
        axes[1].text(
            value - 1.5,
            bar.get_y() + bar.get_height() / 2,
            f"{fmt_num(value, 2)}%",
            va="center",
            ha="right",
            fontsize=8.5,
            fontweight="bold",
            color="white",
        )
    axes[1].set_xlim(0, 102)
    axes[1].set_ylim(-0.6, 2.75)
    axes[1].set_xlabel("Pangsa interaksi dari 20% unggahan teratas (%)")
    axes[1].set_ylabel("")
    axes[1].set_title("B. Konsentrasi hiper-Pareto")
    axes[1].text(
        81.0,
        2.62,
        "Patokan 80%",
        fontsize=8,
        color="#d62728",
        va="center",
        ha="left",
    )

    fig.tight_layout()
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return path


def plot_quadrant_replies(kw_result: dict, path: str | Path) -> Path:
    """Figure 2: log-replies distribution across the four quadrants."""
    apply_style()
    data = kw_result["data"]
    summary = kw_result["summary"]
    fig, ax = plt.subplots(figsize=(8.2, 4.9))

    palette = {
        "Frugal-Positif": COLORS["frugal"],
        "Frugal-Negatif": "#7fb7ae",
        "Doom-Positif": COLORS["doom"],
        "Doom-Negatif": "#f2a58c",
    }
    sns.boxplot(
        data=data,
        x="kuadran",
        y="log_replies",
        order=QUADRANT_ORDER,
        hue="kuadran",
        palette=palette,
        legend=False,
        width=0.55,
        linewidth=1.1,
        fliersize=3.5,
        ax=ax,
    )
    ax.set_xticks(range(len(QUADRANT_ORDER)))
    ax.set_xticklabels(
        [f"{QUADRANT_LABELS[q]}\n(n={int(summary.loc[q, 'n'])})" for q in QUADRANT_ORDER]
    )
    ax.set_xlabel("Kuadran topik–sentimen")
    ax.set_ylabel("ln(1 + jumlah replies)")
    ax.set_title("Distribusi kedalaman diskusi antar-kuadran")
    ax.axhline(0, color="#666666", linewidth=0.8, linestyle=":")

    annotation = (
        f"Kruskal–Wallis: H({kw_result['dof']}) = {fmt_num(kw_result['h_stat'], 2)}, "
        f"p {('< 0,001' if kw_result['p_value'] < 0.001 else '= ' + fmt_num(kw_result['p_value'], 4))}; "
        f"ε² = {fmt_num(kw_result['epsilon_squared'], 3)}"
    )
    ax.text(
        0.01,
        0.98,
        annotation,
        transform=ax.transAxes,
        ha="left",
        va="top",
        fontsize=8.2,
        bbox={"boxstyle": "round,pad=0.3", "fc": "white", "ec": "#cccccc", "alpha": 0.9},
    )
    ax.set_ylim(-0.4, max(data["log_replies"].max() + 0.6, 6.0))
    fig.tight_layout()
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return path


def plot_forest(logit_table: pd.DataFrame, path: str | Path) -> Path:
    """Figure 3: odds-ratio forest plot for the logistic model."""
    apply_style()
    table = logit_table[logit_table["variable"] != "const"].copy()
    order = ["has_media", "word_count", "sent_Negatif", "sent_Positif", "is_doom"]
    table["order"] = table["variable"].map({name: i for i, name in enumerate(order)})
    table = table.sort_values("order", ascending=False).reset_index(drop=True)

    fig, ax = plt.subplots(figsize=(8.8, 4.8))
    y_pos = np.arange(len(table))
    colors = [COLORS["accent"] if p < 0.05 else COLORS["muted"] for p in table["p"]]
    ax.errorbar(
        table["ratio"],
        y_pos,
        xerr=[table["ratio"] - table["ratio_ci_lower"], table["ratio_ci_upper"] - table["ratio"]],
        fmt="o",
        markersize=6,
        color="none",
        ecolor="#444444",
        elinewidth=1.3,
        capsize=3,
    )
    ax.scatter(table["ratio"], y_pos, s=48, c=colors, zorder=3, edgecolors="white", linewidths=0.6)
    ax.axvline(1.0, color="#d62728", linestyle="--", linewidth=1.2)

    forest_labels = {
        "is_doom": "Doom Spending",
        "sent_Positif": "Sentimen positif",
        "sent_Negatif": "Sentimen negatif",
        "word_count": "Panjang teks",
        "has_media": "Media",
    }
    labels = [forest_labels.get(name, name) for name in table["variable"]]
    ax.set_yticks(y_pos)
    ax.set_yticklabels(labels)
    ax.set_xscale("log")
    ticks = [0.3, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0]
    ax.set_xticks(ticks)
    ax.get_xaxis().set_major_formatter(mticker.ScalarFormatter())
    ax.set_xlabel("Odds ratio (skala logaritmik; garis putus-putus = 1,0)")
    ax.set_title("Prediktor high-engagement: odds ratio dan 95% CI")

    for row_index, row in table.iterrows():
        ax.text(
            max(row["ratio_ci_upper"] * 1.10, 1.08),
            row_index,
            fmt_or_ci(row["ratio"], row["ratio_ci_lower"], row["ratio_ci_upper"], 3),
            va="center",
            fontsize=8.1,
            color="#333333",
        )
    ax.set_xlim(0.28, max(table["ratio_ci_upper"].max() * 2.1, 8.0))
    handles = [
        plt.Line2D(
            [0],
            [0],
            marker="o",
            color="none",
            markerfacecolor=COLORS["accent"],
            markersize=6,
            label="p < 0,05",
        ),
        plt.Line2D(
            [0],
            [0],
            marker="o",
            color="none",
            markerfacecolor=COLORS["muted"],
            markersize=6,
            label="p ≥ 0,05",
        ),
    ]
    ax.legend(handles=handles, loc="lower right", frameon=True, framealpha=0.9)
    fig.tight_layout()
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return path


def plot_model_diagnostics(
    predictions: pd.DataFrame,
    calibration: pd.DataFrame,
    path: str | Path,
) -> Path:
    """Figure 4: ROC and calibration diagnostics."""
    apply_style()
    roc = roc_and_calibration(predictions)
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.7))

    axes[0].plot(
        roc["fpr"],
        roc["tpr"],
        color=COLORS["accent"],
        linewidth=2.2,
        label=f"ROC (AUC = {fmt_num(roc['auc'], 4)})",
    )
    axes[0].fill_between(roc["fpr"], roc["tpr"], alpha=0.12, color=COLORS["accent"])
    axes[0].plot(
        [0, 1], [0, 1], linestyle="--", color="#777777", linewidth=1.0, label="Peluang acak"
    )
    axes[0].set_xlim(0, 1)
    axes[0].set_ylim(0, 1)
    axes[0].set_xlabel("False positive rate")
    axes[0].set_ylabel("True positive rate")
    axes[0].set_title("A. Kurva ROC model logit")
    axes[0].legend(loc="lower right", frameon=True, framealpha=0.9)

    axes[1].plot([0, 1], [0, 1], linestyle="--", color="#777777", linewidth=1.0)
    axes[1].plot(
        calibration["mean_predicted"],
        calibration["observed_rate"],
        marker="o",
        color=COLORS["doom"],
        linewidth=1.8,
        markersize=5,
    )
    axes[1].set_xlim(0, max(0.35, calibration["mean_predicted"].max() * 1.15))
    axes[1].set_ylim(0, max(0.35, calibration["observed_rate"].max() * 1.15))
    axes[1].set_xlabel("Probabilitas prediksi rata-rata per desil")
    axes[1].set_ylabel("Proporsi observasi Y = 1")
    axes[1].set_title("B. Kalibrasi Hosmer–Lemeshow")

    fig.tight_layout()
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return path


def plot_linear_descriptives(
    df: pd.DataFrame,
    anova_result: dict,
    correlation: pd.DataFrame,
    simple_result: dict,
    path: str | Path,
) -> Path:
    """Figure 5: distribution, scatter, and quadrant summaries for the linear analysis."""
    apply_style()
    fig, axes = plt.subplots(2, 2, figsize=(12.5, 9.2))

    values = df["log_engagement"].to_numpy()
    axes[0, 0].hist(values, bins=40, density=True, color="#4c78a8", alpha=0.75, edgecolor="white")
    x_grid = np.linspace(values.min(), values.max(), 300)
    axes[0, 0].plot(
        x_grid,
        stats.norm.pdf(x_grid, values.mean(), values.std(ddof=1)),
        color="#d62728",
        linewidth=1.8,
        label="Normal teoretis",
    )
    axes[0, 0].set_title("A. Histogram log(1 + total engagement)")
    axes[0, 0].set_xlabel("log(1 + total engagement)")
    axes[0, 0].set_ylabel("Densitas")
    axes[0, 0].legend(loc="upper right", frameon=True, framealpha=0.9)
    axes[0, 0].text(
        0.02,
        0.96,
        f"Skewness = {fmt_num(stats.skew(values), 3)}\n"
        f"Excess kurtosis = {fmt_num(stats.kurtosis(values), 3)}",
        transform=axes[0, 0].transAxes,
        va="top",
        fontsize=8.3,
        bbox={"boxstyle": "round,pad=0.3", "fc": "white", "ec": "#cccccc", "alpha": 0.9},
    )

    axes[0, 1].scatter(
        df["word_count"],
        df["log_engagement"],
        s=8,
        alpha=0.22,
        color="#4c78a8",
        edgecolors="none",
    )
    x_line = np.linspace(df["word_count"].min(), df["word_count"].max(), 200)
    intercept = simple_result["table"].set_index("variable").loc["Intercept", "beta"]
    slope = simple_result["table"].set_index("variable").loc["word_count", "beta"]
    axes[0, 1].plot(
        x_line,
        intercept + slope * x_line,
        color="#d62728",
        linewidth=2.0,
        label="Regresi linear sederhana",
    )
    lowess_x, lowess_y = lowess_line(df["word_count"], df["log_engagement"], frac=0.2)
    axes[0, 1].plot(lowess_x, lowess_y, color="#2a9d8f", linewidth=1.6, label="LOWESS")
    pearson = correlation[correlation["x"] == "word_count"].iloc[0]
    axes[0, 1].text(
        0.02,
        0.96,
        f"Pearson r = {fmt_num(pearson['pearson_r'], 3)}\n"
        f"Spearman ρ = {fmt_num(pearson['spearman_rho'], 3)}",
        transform=axes[0, 1].transAxes,
        va="top",
        fontsize=8.3,
        bbox={"boxstyle": "round,pad=0.3", "fc": "white", "ec": "#cccccc", "alpha": 0.9},
    )
    axes[0, 1].set_title("B. Panjang teks versus engagement")
    axes[0, 1].set_xlabel("Jumlah kata")
    axes[0, 1].set_ylabel("log(1 + total engagement)")
    axes[0, 1].legend(loc="upper right", frameon=True, framealpha=0.9)

    palette = {
        "Frugal-Positif": COLORS["frugal"],
        "Frugal-Negatif": "#7fb7ae",
        "Doom-Positif": COLORS["doom"],
        "Doom-Negatif": "#f2a58c",
    }
    quadrant_data = anova_result["data"]
    sns.boxplot(
        data=quadrant_data,
        x="quadrant",
        y="log_engagement",
        order=QUADRANT_ORDER,
        hue="quadrant",
        palette=palette,
        legend=False,
        width=0.55,
        linewidth=1.0,
        fliersize=3,
        ax=axes[1, 0],
    )
    axes[1, 0].set_xticks(range(len(QUADRANT_ORDER)))
    axes[1, 0].set_xticklabels([QUADRANT_LABELS[q] for q in QUADRANT_ORDER], rotation=12)
    axes[1, 0].set_title("C. log engagement per kuadran")
    axes[1, 0].set_xlabel("Kuadran topik–sentimen")
    axes[1, 0].set_ylabel("log(1 + total engagement)")
    axes[1, 0].text(
        0.02,
        0.96,
        f"ANOVA F({anova_result['anova_table'].loc[0, 'df']}, "
        f"{anova_result['anova_table'].loc[1, 'df']}) = {fmt_num(anova_result['f_stat'], 2)}\n"
        f"p {('< 0,001' if anova_result['f_p'] < 0.001 else '= ' + fmt_num(anova_result['f_p'], 4))}; "
        f"η² = {fmt_num(anova_result['eta_squared'], 3)}",
        transform=axes[1, 0].transAxes,
        va="top",
        fontsize=8.3,
        bbox={"boxstyle": "round,pad=0.3", "fc": "white", "ec": "#cccccc", "alpha": 0.9},
    )

    summary = anova_result["group_table"]
    means = summary["mean_log"].to_numpy()
    errors = 1.96 * summary["sd_log"].to_numpy() / np.sqrt(summary["n"].to_numpy())
    bars = axes[1, 1].bar(
        range(len(summary)),
        means,
        yerr=errors,
        capsize=4,
        color=[palette[q] for q in summary["quadrant"]],
        edgecolor="white",
        linewidth=0.8,
    )
    axes[1, 1].set_xticks(range(len(summary)))
    axes[1, 1].set_xticklabels([QUADRANT_LABELS[q] for q in summary["quadrant"]], rotation=12)
    axes[1, 1].set_title("D. Rata-rata log engagement dan 95% CI")
    axes[1, 1].set_xlabel("Kuadran topik–sentimen")
    axes[1, 1].set_ylabel("Mean log(1 + total engagement)")
    for bar, value in zip(bars, means, strict=False):
        axes[1, 1].text(
            bar.get_x() + bar.get_width() / 2,
            value + 0.03,
            fmt_num(value, 3),
            ha="center",
            va="bottom",
            fontsize=8.3,
        )

    fig.tight_layout()
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return path


def plot_linear_diagnostics(multiple_result: dict, path: str | Path) -> Path:
    """Figure 6: residual diagnostics for the multiple linear regression."""
    apply_style()
    predictions = multiple_result["predictions"]
    metrics = multiple_result["metrics"]
    fig, axes = plt.subplots(2, 2, figsize=(11.5, 8.8))

    axes[0, 0].scatter(
        predictions["fitted"],
        predictions["residual"],
        s=8,
        alpha=0.22,
        color="#4c78a8",
        edgecolors="none",
    )
    axes[0, 0].axhline(0, color="#d62728", linestyle="--", linewidth=1.0)
    lowess_x, lowess_y = lowess_line(predictions["fitted"], predictions["residual"], frac=0.2)
    axes[0, 0].plot(lowess_x, lowess_y, color="#2a9d8f", linewidth=1.5)
    axes[0, 0].set_title("A. Residual versus fitted")
    axes[0, 0].set_xlabel("Fitted values")
    axes[0, 0].set_ylabel("Residual")

    stats.probplot(predictions["residual"], dist="norm", plot=axes[0, 1])
    axes[0, 1].set_title("B. Q–Q plot residual")
    axes[0, 1].set_xlabel("Quantile teoretis")
    axes[0, 1].set_ylabel("Quantile sampel")

    axes[1, 0].scatter(
        predictions["fitted"],
        np.sqrt(np.abs(predictions["std_residual"])),
        s=8,
        alpha=0.22,
        color="#4c78a8",
        edgecolors="none",
    )
    lowess_x, lowess_y = lowess_line(
        predictions["fitted"], np.sqrt(np.abs(predictions["std_residual"])), frac=0.2
    )
    axes[1, 0].plot(lowess_x, lowess_y, color="#2a9d8f", linewidth=1.5)
    axes[1, 0].set_title("C. Scale–location")
    axes[1, 0].set_xlabel("Fitted values")
    axes[1, 0].set_ylabel("√|standardized residual|")

    axes[1, 1].hist(
        predictions["residual"],
        bins=40,
        density=True,
        color="#4c78a8",
        alpha=0.75,
        edgecolor="white",
    )
    grid = np.linspace(predictions["residual"].min(), predictions["residual"].max(), 300)
    axes[1, 1].plot(
        grid,
        stats.norm.pdf(grid, predictions["residual"].mean(), predictions["residual"].std(ddof=1)),
        color="#d62728",
        linewidth=1.7,
    )
    axes[1, 1].set_title("D. Distribusi residual")
    axes[1, 1].set_xlabel("Residual")
    axes[1, 1].set_ylabel("Densitas")
    shapiro_text = (
        "p < 0,001" if metrics["shapiro_p"] < 0.001 else f"p = {fmt_num(metrics['shapiro_p'], 4)}"
    )
    bp_text = (
        "p < 0,001"
        if metrics["breusch_pagan_p"] < 0.001
        else f"p = {fmt_num(metrics['breusch_pagan_p'], 4)}"
    )
    axes[1, 1].text(
        0.02,
        0.96,
        f"Shapiro–Wilk {shapiro_text}\n"
        f"Breusch–Pagan {bp_text}\n"
        f"Durbin–Watson = {fmt_num(metrics['durbin_watson'], 3)}",
        transform=axes[1, 1].transAxes,
        va="top",
        fontsize=8.0,
        bbox={"boxstyle": "round,pad=0.3", "fc": "white", "ec": "#cccccc", "alpha": 0.9},
    )

    fig.tight_layout()
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return path
