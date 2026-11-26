"""Formatting and export of manuscript tables."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd
from tabulate import tabulate

from .config import FEATURE_LABELS, METRIC_LABELS, QUADRANT_LABELS
from .formatting import (
    fmt_ci,
    fmt_int,
    fmt_num,
    fmt_p,
    fmt_pct,
    fmt_sci,
    fmt_signed,
)


def _metric_label(metric: str) -> str:
    return METRIC_LABELS.get(metric, metric)


def _p_table(value: float) -> str:
    if value < 0.001:
        return fmt_sci(value, 2)
    return fmt_num(value, 4, thousands=False)


def descriptives_display(desc: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for _, row in desc.iterrows():
        rows.append(
            {
                "Metrik": _metric_label(row["metric"]),
                "Mean": fmt_num(row["mean"], 2),
                "Median": fmt_num(row["median"], 2),
                "IQR": fmt_num(row["iqr"], 2),
                "SD": fmt_num(row["sd"], 2),
                "Skewness (g₁)": fmt_num(row["skewness"], 3),
                "Excess kurtosis (g₂)": fmt_num(row["excess_kurtosis"], 3),
                "Shapiro–Wilk W (p)": f"{fmt_num(row['shapiro_w'], 4)} ({fmt_p(row['shapiro_p'])})",
                "KS D (p)": f"{fmt_num(row['ks_d'], 4)} ({fmt_p(row['ks_p'])})",
                "Outlier IQR (%)": f"{fmt_num(row['outlier_pct'], 2)}%",
                "Top 20% share (%)": f"{fmt_num(row['top20_share_pct'], 2)}%",
                "Gini": fmt_num(row["gini"], 4),
            }
        )
    return pd.DataFrame(rows)


def crosstab_display(chi: dict[str, Any]) -> pd.DataFrame:
    table = chi["crosstab"]
    pct = chi["percentages"]
    z = chi["adjusted_residuals"]
    n = chi["n"]
    rows = []
    for topic in table.index:
        row: dict[str, str] = {"Kategori topik": str(topic)}
        for sentiment in table.columns:
            row[f"{sentiment} n (%) [z]"] = (
                f"{fmt_int(table.loc[topic, sentiment])} "
                f"({fmt_num(pct.loc[topic, sentiment], 2)}%) "
                f"[{fmt_signed(z.loc[topic, sentiment], 3)}]"
            )
        row["Total n (%)"] = (
            f"{fmt_int(table.loc[topic].sum())} ({fmt_num(table.loc[topic].sum() / n * 100, 2)}%)"
        )
        rows.append(row)

    total_row: dict[str, str] = {"Kategori topik": "Total"}
    for sentiment in table.columns:
        total_row[f"{sentiment} n (%) [z]"] = (
            f"{fmt_int(table[sentiment].sum())} ({fmt_num(table[sentiment].sum() / n * 100, 2)}%)"
        )
    total_row["Total n (%)"] = f"{fmt_int(n)} (100,00%)"
    rows.append(total_row)
    return pd.DataFrame(rows)


def kw_display(kw: dict[str, Any]) -> pd.DataFrame:
    summary = kw["summary"]
    rows = []
    for quadrant in summary.index:
        row = summary.loc[quadrant]
        rows.append(
            {
                "Kuadran kombinasi": QUADRANT_LABELS.get(quadrant, quadrant),
                "n": fmt_int(row["n"]),
                "Median": fmt_num(row["median"], 1),
                "IQR": fmt_num(row["iqr"], 1),
                "Mean replies": fmt_num(row["mean"], 3),
                "Mean rank": fmt_num(row["mean_rank"], 3),
            }
        )
    return pd.DataFrame(rows)


def dunn_display(dunn: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for _, row in dunn.iterrows():
        pair = row["pair"].replace("Frugal", "Frugal").replace(" vs ", " vs. ")
        pair = pair.replace("Frugal-Positif", "Frugal–Positif")
        pair = pair.replace("Frugal-Negatif", "Frugal–Negatif")
        pair = pair.replace("Doom-Positif", "Doom–Positif")
        pair = pair.replace("Doom-Negatif", "Doom–Negatif")
        rows.append(
            {
                "Pasangan kuadran": pair,
                "Z": fmt_num(row["z"], 4, thousands=False),
                "p (raw)": _p_table(row["p_raw"]),
                "p (Bonferroni)": _p_table(row["p_bonferroni"]),
                "Signifikan (α = 0,05)": "Ya" if row["significant"] else "Tidak",
            }
        )
    return pd.DataFrame(rows)


def logit_display(logit: dict[str, Any]) -> pd.DataFrame:
    rows = []
    for _, row in logit["table"].iterrows():
        variable = row["variable"]
        rows.append(
            {
                "Variabel prediktor": FEATURE_LABELS.get(variable, variable),
                "β": fmt_signed(row["beta"], 4),
                "SE": fmt_num(row["se"], 4),
                "Wald z": fmt_signed(row["z"], 4),
                "p": fmt_p(row["p"]),
                "OR": fmt_num(row["ratio"], 4),
                "95% CI": fmt_ci(row["ratio_ci_lower"], row["ratio_ci_upper"], 4),
                "VIF": "—"
                if variable == "const" or pd.isna(row["vif"])
                else fmt_num(row["vif"], 4),
            }
        )
    return pd.DataFrame(rows)


def nb_display(nb: dict[str, Any], *, ratio_name: str = "IRR") -> pd.DataFrame:
    rows = []
    for _, row in nb["table"].iterrows():
        variable = row["variable"]
        rows.append(
            {
                "Variabel prediktor": FEATURE_LABELS.get(variable, variable),
                "β": fmt_signed(row["beta"], 4),
                "SE": fmt_num(row["se"], 4),
                "p": fmt_p(row["p"]),
                ratio_name: fmt_num(row["irr"], 4),
                f"95% CI {ratio_name}": fmt_ci(row["irr_ci_lower"], row["irr_ci_upper"], 4),
            }
        )
    return pd.DataFrame(rows)


def ame_display(ame: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for _, row in ame.iterrows():
        variable = row["variable"]
        rows.append(
            {
                "Variabel": FEATURE_LABELS.get(variable, variable),
                "Efek marginal (pp)": fmt_num(row["dy_dx"] * 100, 2, thousands=False),
                "SE (pp)": fmt_num(row["se"] * 100, 2, thousands=False),
                "z": fmt_num(row["z"], 2, thousands=False),
                "p": fmt_p(row["p"]),
                "95% CI (pp)": f"[{fmt_num(row['ci_lower'] * 100, 2, thousands=False)}; "
                f"{fmt_num(row['ci_upper'] * 100, 2, thousands=False)}]",
            }
        )
    return pd.DataFrame(rows)


def sensitivity_display(sensitivity: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for _, row in sensitivity.iterrows():
        rows.append(
            {
                "Definisi Y": row["label"],
                "n (Y = 1)": fmt_int(row["n_events"]),
                "Proporsi Y = 1": fmt_pct(row["event_rate"], 2),
                "OR topik Doom": fmt_num(row["is_doom_or"], 3),
                "Rentang OR 95%": (
                    "—"
                    if abs(row["is_doom_or_low"] - row["is_doom_or_high"]) < 1e-12
                    else f"[{fmt_num(row['is_doom_or_low'], 3)}; {fmt_num(row['is_doom_or_high'], 3)}]"
                ),
                "p topik": fmt_p(row["is_doom_p"]),
                "OR media": fmt_num(row["media_or"], 3),
                "OR panjang teks": fmt_num(row["word_or"], 4),
                "AUC": fmt_num(row["auc"], 4),
            }
        )
    return pd.DataFrame(rows)


def lexicon_display(lexicon: pd.DataFrame) -> pd.DataFrame:
    return lexicon.rename(columns={"Kategori": "Kategori", "Kata/frasa": "Kata/frasa"})


def write_csv(df: pd.DataFrame, path: str | Path) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False, encoding="utf-8-sig")
    return path


def write_markdown(
    display: pd.DataFrame,
    path: str | Path,
    *,
    caption: str,
    notes: str | None = None,
) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    table = tabulate(display, headers="keys", tablefmt="github", showindex=False)
    blocks = [f"**{caption}**", "", table]
    if notes:
        blocks.extend(["", f"*{notes}*"])
    path.write_text("\n".join(blocks) + "\n", encoding="utf-8")
    return path


def write_all_tables(
    results: dict[str, Any],
    tables_dir: str | Path,
) -> dict[str, Path]:
    """Write CSV and Markdown versions of every manuscript table."""
    tables_dir = Path(tables_dir)
    tables_dir.mkdir(parents=True, exist_ok=True)
    written: dict[str, Path] = {}

    specs = [
        (
            "table_1_descriptives",
            results["descriptives"],
            descriptives_display(results["descriptives"]),
            "Tabel 1. Statistika deskriptif, uji normalitas, outlier, dan ketimpangan Pareto (N = 3.171)",
            "Catatan. Shapiro–Wilk dihitung pada seluruh observasi (N < 5.000). KS = Kolmogorov–Smirnov terhadap distribusi normal terstandardisasi. Outlier = observasi di atas Q3 + 1,5 × IQR. Top 20% share = pangsa metrik yang dikuasai 20% unggahan teratas. Gini dihitung dari seluruh distribusi.",
        ),
        (
            "table_2_crosstab",
            results["chi_square"]["crosstab"].reset_index(),
            crosstab_display(results["chi_square"]),
            "Tabel 2. Tabulasi silang topik × sentimen dengan adjusted standardized residuals",
            "Catatan. Angka dalam kurung adalah persentase per baris; angka dalam kurung siku adalah adjusted standardized residual (|z| > 1,96 menandakan sel yang menyimpang signifikan pada α = 0,05).",
        ),
        (
            "table_3_kruskal",
            results["kruskal"]["summary"].reset_index(),
            kw_display(results["kruskal"]),
            "Tabel 3. Statistik peringkat replies antar empat kuadran topik–sentimen (n = 1.105)",
            f"Catatan. Uji Kruskal–Wallis: H({results['kruskal']['dof']}) = {fmt_num(results['kruskal']['h_stat'], 4)}; p {('< 0,001' if results['kruskal']['p_value'] < 0.001 else '= ' + fmt_num(results['kruskal']['p_value'], 4))}; ε² = {fmt_num(results['kruskal']['epsilon_squared'], 4)}. Mean rank dihitung dari seluruh 1.105 observasi.",
        ),
        (
            "table_4_dunn",
            results["dunn"],
            dunn_display(results["dunn"]),
            "Tabel 4. Dunn's post-hoc test dengan koreksi Bonferroni",
            "Catatan. Enam perbandingan berpasangan; p Bonferroni = min(1, p raw × 6). α = 0,05.",
        ),
        (
            "table_5_logit",
            results["logit"]["table"],
            logit_display(results["logit"]),
            "Tabel 5. Estimasi regresi logistik biner untuk high-engagement (Y = 1 jika total engagement > 2; N = 3.171)",
            "Catatan. β = koefisien log-odds; OR = exp(β); CI = confidence interval. VIF dihitung dari matriks prediktor tanpa konstanta. Nagelkerke R² = "
            f"{fmt_num(results['logit']['metrics']['nagelkerke'], 4)}; AUC = {fmt_num(results['logit']['metrics']['auc'], 4)}.",
        ),
        (
            "table_6_negative_binomial",
            results["negative_binomial"]["table"],
            nb_display(results["negative_binomial"]),
            "Tabel 6. Regresi binomial negatif pada data cacah total engagement (N = 3.171)",
            "Catatan. Model GLM binomial negatif dengan parameter dispersi tetap α = 1,0; IRR = exp(β). Model ini dipertahankan sebagai robustness check terhadap ambang Q3.",
        ),
        (
            "table_7_ame",
            results["logit"]["ame"],
            ame_display(results["logit"]["ame"]),
            "Tabel 7. Average marginal effects model logistik (poin persentase)",
            "Catatan. Efek marginal rata-rata (AME) dihitung pada seluruh observasi. pp = poin persentase. Interval kepercayaan 95%.",
        ),
        (
            "table_a1_lexicon",
            results["lexicon"],
            lexicon_display(results["lexicon"]),
            "Tabel A1. Leksikon sentimen baseline bahasa Indonesia",
            "Catatan. Leksikon bersifat silver-standard dan tidak menggantikan anotasi manual dua penilai. Pencocokan dilakukan pada level unigram; frasa multi-kata dicantumkan untuk transparansi.",
        ),
        (
            "table_b1_sensitivity",
            results["sensitivity"]["table"],
            sensitivity_display(results["sensitivity"]["table"]),
            "Tabel B1. Uji sensitivitas definisi high-engagement",
            "Catatan. 'Tie acak' memilih tepat 20% atau 25% unggahan teratas; nilai OR dan p adalah median dari 100 penarikan acak, sedangkan rentang 95% menunjukkan variasi antar-penarikan. Model lain memakai definisi ambang deterministik.",
        ),
    ]

    if results.get("zinb") is not None:
        specs.append(
            (
                "table_b2_zinb",
                results["zinb"]["table"],
                nb_display(results["zinb"], ratio_name="IRR"),
                "Tabel B2. Zero-inflated negative binomial dengan dispersi diestimasi (N = 3.171)",
                "Catatan. Komponen inflasi nol hanya memuat intersep; koefisien utama ditampilkan. Model ini digunakan sebagai uji sensitivitas karena dispersi tidak lagi dikunci pada α = 1,0.",
            )
        )

    for name, raw, display, caption, notes in specs:
        written[f"{name}.csv"] = write_csv(raw, tables_dir / f"{name}.csv")
        written[f"{name}.md"] = write_markdown(
            display, tables_dir / f"{name}.md", caption=caption, notes=notes
        )
    return written
