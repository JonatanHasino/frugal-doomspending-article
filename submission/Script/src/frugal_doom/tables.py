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
    if pd.isna(value):
        return "—"
    if value <= 0:
        return "<0,001"
    if value < 0.001:
        return fmt_sci(value, 2)
    return fmt_num(value, 4, thousands=False)


def _p_phrase(value: float) -> str:
    if value < 0.001:
        return "p < 0,001"
    return f"p = {fmt_num(value, 4, thousands=False)}"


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
            "table_8_anova_groups",
            results["anova"]["group_table"],
            anova_group_display(results["anova"]),
            "Tabel 8. Statistik deskriptif log(1 + total engagement) per kuadran",
            "Catatan. Mean log dan SD log dihitung pada skala logaritma natural; median/mean/IQR raw dikembalikan ke skala asli dengan expm1. Shapiro–Wilk per kelompok menguji normalitas dalam kelompok.",
        ),
        (
            "table_9_anova",
            results["anova"]["anova_table"],
            anova_table_display(results["anova"]),
            "Tabel 9. ANOVA one-way log(1 + total engagement) antar empat kuadran",
            f"Catatan. Levene (median) = {fmt_num(results['anova']['levene_stat'], 3)}; {_p_phrase(results['anova']['levene_p'])}. Welch ANOVA F = {fmt_num(results['anova']['welch_f'], 3)}; {_p_phrase(results['anova']['welch_p'])}. Kruskal–Wallis H = {fmt_num(results['anova']['h_stat'], 3)}; {_p_phrase(results['anova']['h_p'])}. η² = {fmt_num(results['anova']['eta_squared'], 4)}.",
        ),
        (
            "table_10_tukey",
            results["anova"]["tukey_table"],
            tukey_display(results["anova"]),
            "Tabel 10. Post-hoc Tukey HSD untuk ANOVA log engagement",
            "Catatan. Selisih mean log positif berarti kuadran pertama memiliki rata-rata log engagement lebih tinggi. p adj = p-value terkoreksi Tukey HSD. Jika asumsi ANOVA dilanggar, hasil Tukey dibaca sebagai eksploratif dan Kruskal–Wallis/Dunn menjadi inferensi utama.",
        ),
        (
            "table_11_correlation",
            results["correlation"],
            correlation_display(results["correlation"]),
            "Tabel 11. Korelasi Pearson dan Spearman antar variabel utama",
            "Catatan. Pearson mengukur hubungan linear; Spearman mengukur hubungan monoton berbasis peringkat. p < 0,05 menandakan korelasi signifikan secara statistik. Spearman untuk panjang teks vs log engagement dan vs total engagement identik karena transformasi log bersifat monoton.",
        ),
        (
            "table_12_regression",
            results["multiple_linear"]["table"],
            regression_compare_display(results["simple_linear"], results["multiple_linear"]),
            "Tabel 12. Regresi linear sederhana dan berganda pada log(1 + total engagement)",
            "Catatan. Model 1 = regresi sederhana panjang teks; Model 2 = regresi berganda dengan topik, sentimen, panjang teks, dan media. SE Model 2 robust HC3. Efek geometrik = 100 × (exp(β) − 1), yaitu perubahan persentase pada geometric mean engagement.",
        ),
        (
            "table_13_model_comparison",
            results["model_comparison"],
            model_comparison_display(results["model_comparison"]),
            "Tabel 13. Perbandingan model regresi linear sederhana dan berganda",
            "Catatan. ΔR² = kenaikan R² dari Model 1 ke Model 2. AIC/BIC lebih rendah menunjukkan model yang lebih efisien; RMSE lebih rendah menunjukkan kesalahan prediksi lebih kecil.",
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


def anova_group_display(anova: dict[str, Any]) -> pd.DataFrame:
    rows = []
    for _, row in anova["group_table"].iterrows():
        rows.append(
            {
                "Kuadran": row["label"],
                "n": fmt_int(row["n"]),
                "Mean log": fmt_num(row["mean_log"], 3),
                "SD log": fmt_num(row["sd_log"], 3),
                "Median raw": fmt_num(row["median_raw"], 2),
                "Mean raw": fmt_num(row["mean_raw"], 2),
                "IQR raw": fmt_num(row["iqr_raw"], 2),
                "Shapiro–Wilk p": fmt_p(row["shapiro_p"]),
            }
        )
    return pd.DataFrame(rows)


def anova_table_display(anova: dict[str, Any]) -> pd.DataFrame:
    rows = []
    for _, row in anova["anova_table"].iterrows():
        rows.append(
            {
                "Sumber variasi": row["source"],
                "SS": fmt_num(row["ss"], 2),
                "df": fmt_int(row["df"]),
                "MS": fmt_num(row["ms"], 3),
                "F": fmt_num(row["f"], 3),
                "p": _p_table(row["p"]) if not pd.isna(row["p"]) else "—",
                "η²": fmt_num(row["eta_squared"], 4) if not pd.isna(row["eta_squared"]) else "—",
            }
        )
    return pd.DataFrame(rows)


def tukey_display(anova: dict[str, Any]) -> pd.DataFrame:
    rows = []
    for _, row in anova["tukey_table"].iterrows():
        rows.append(
            {
                "Pasangan kuadran": f"{row['group1_label']} vs. {row['group2_label']}",
                "Selisih mean log": fmt_num(row["meandiff"], 4),
                "95% CI": f"[{fmt_num(row['lower'], 4)}; {fmt_num(row['upper'], 4)}]",
                "p adj": _p_table(row["p_adj"]),
                "Signifikan": "Ya" if row["reject"] else "Tidak",
            }
        )
    return pd.DataFrame(rows)


def correlation_display(correlation: pd.DataFrame) -> pd.DataFrame:
    labels = {
        "word_count": "Panjang teks",
        "log_engagement": "log(1 + total engagement)",
        "total_engagement": "Total engagement",
        "replies": "Replies",
        "likes": "Likes",
    }
    rows = []
    for _, row in correlation.iterrows():
        rows.append(
            {
                "Hubungan": f"{labels.get(row['x'], row['x'])} ↔ {labels.get(row['y'], row['y'])}",
                "n": fmt_int(row["n"]),
                "Pearson r": fmt_num(row["pearson_r"], 4),
                "p (Pearson)": _p_table(row["pearson_p"]),
                "Spearman ρ": fmt_num(row["spearman_rho"], 4),
                "p (Spearman)": _p_table(row["spearman_p"]),
            }
        )
    return pd.DataFrame(rows)


def regression_compare_display(
    simple: dict[str, Any],
    multiple: dict[str, Any],
) -> pd.DataFrame:
    simple_table = simple["table"].set_index("variable")
    multiple_table = multiple["table"].set_index("variable")
    labels = {
        "Intercept": "Konstanta",
        "word_count": "Panjang teks (per kata)",
        "is_doom": "Topik: Doom Spending",
        "sent_Positif": "Sentimen positif",
        "sent_Negatif": "Sentimen negatif",
        "has_media": "Keberadaan media",
    }
    order = ["Intercept", "is_doom", "sent_Positif", "sent_Negatif", "word_count", "has_media"]
    rows = []
    for variable in order:
        simple_cell = "—"
        simple_p = "—"
        if variable in simple_table.index:
            simple_cell = (
                f"{fmt_num(simple_table.loc[variable, 'beta'], 4)} "
                f"({fmt_num(simple_table.loc[variable, 'se'], 4)})"
            )
            simple_p = fmt_p(simple_table.loc[variable, "p"])
        multiple_cell = "—"
        multiple_p = "—"
        ci = "—"
        vif = "—"
        effect = "—"
        if variable in multiple_table.index:
            row = multiple_table.loc[variable]
            multiple_cell = f"{fmt_num(row['beta'], 4)} ({fmt_num(row['se'], 4)})"
            multiple_p = fmt_p(row["p"])
            ci = f"[{fmt_num(row['ci_lower'], 4)}; {fmt_num(row['ci_upper'], 4)}]"
            vif = "—" if variable == "Intercept" else fmt_num(row["vif"], 4)
            effect = "—" if variable == "Intercept" else fmt_num(row["pct_effect"], 2)
        rows.append(
            {
                "Variabel": labels.get(variable, variable),
                "Model 1 B (SE)": simple_cell,
                "Model 1 p": simple_p,
                "Model 2 B (SE)": multiple_cell,
                "Model 2 p": multiple_p,
                "Model 2 95% CI": ci,
                "VIF": vif,
                "Efek geometrik (%)": effect,
            }
        )
    return pd.DataFrame(rows)


def model_comparison_display(comparison: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for _, row in comparison.iterrows():
        rows.append(
            {
                "Model": row["model"],
                "Prediktor": fmt_int(row["predictors"]),
                "R²": fmt_num(row["r2"], 4),
                "Adjusted R²": fmt_num(row["adj_r2"], 4),
                "F": fmt_num(row["f"], 3),
                "p (F)": _p_table(row["f_p"]),
                "AIC": fmt_num(row["aic"], 3),
                "BIC": fmt_num(row["bic"], 3),
                "RMSE": fmt_num(row["rmse"], 4),
                "ΔR²": "—" if pd.isna(row["delta_r2"]) else fmt_num(row["delta_r2"], 4),
            }
        )
    return pd.DataFrame(rows)
