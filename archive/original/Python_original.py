# ==============================================================================
# PIPELINE ANALISIS STATISTIKA ADVANCE: FRUGAL LIVING VS. DOOM SPENDING (THREADS)
# Jalankan di Google Colab / Jupyter Notebook
# Pastikan file "doom spending.json" dan "frugal living.json" berada di folder yang sama
# ==============================================================================

import json
import re
import warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from scipy import stats
from itertools import combinations
import statsmodels.api as sm
from statsmodels.stats.outliers_influence import variance_inflation_factor
from sklearn.metrics import cohen_kappa_score, roc_auc_score, confusion_matrix

warnings.filterwarnings("ignore")
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 140)

# ------------------------------------------------------------------------------
# 0. LOAD & CLEANING DATA JSON
# ------------------------------------------------------------------------------
def load_threads_json(filepath, topic_label):
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)
    rows = []
    for p in data.get("posts", []):
        text = (p.get("text") or "").strip()
        media_list = p.get("media") or []
        rows.append({
            "id": p.get("id"),
            "username": p.get("username"),
            "timestamp": p.get("timestamp"),
            "text": text,
            "likes": int(p.get("likes") or 0),
            "replies": int(p.get("replies") or 0),
            "reposts": int(p.get("reposts") or 0),
            "shares": int(p.get("shares") or 0),
            "has_media": 1 if len(media_list) > 0 else 0,
            "topic": topic_label,
            "is_doom": 1 if topic_label == "Doom Spending" else 0
        })
    return pd.DataFrame(rows)

df_doom = load_threads_json("doom spending.json", "Doom Spending")
df_frugal = load_threads_json("frugal living.json", "Frugal Living")

df = pd.concat([df_doom, df_frugal], ignore_index=True)

# Hapus duplikat ID & teks kosong/terlalu pendek (spam tanda baca seperti "." atau "P")
df = df.drop_duplicates(subset=["id"]).copy()
df["word_count"] = df["text"].apply(lambda t: len(re.findall(r"\w+", t)))
df = df[df["word_count"] >= 2].reset_index(drop=True)

# Hitung total engagement
df["total_engagement"] = df["likes"] + df["replies"] + df["reposts"] + df["shares"]

print(f"Total observasi bersih: N = {len(df)}")
print(df["topic"].value_counts())

# ------------------------------------------------------------------------------
# 0.5 EKSPOR 20% SAMPEL STRATIFIKASI UNTUK PELABELAN MANUAL (RATER 1 & RATER 2)
# ------------------------------------------------------------------------------
# Jalankan bagian ini sekali untuk membuat lembar kerja Excel/CSV pelabelan manual
sample_20 = pd.concat(
    [g.sample(frac=0.20, random_state=42) for _, g in df.groupby("topic")],
    ignore_index=True
)[["id", "topic", "text"]].copy()
sample_20["rater1_topic"] = ""      # Isi: Frugal Living / Doom Spending
sample_20["rater2_topic"] = ""
sample_20["rater1_sentiment"] = ""  # Isi: Positif / Negatif / Netral
sample_20["rater2_sentiment"] = ""
sample_20.to_csv("sample_20pct_interrater_template.csv", index=False)
print("\n[INFO] Template 20% sampel untuk 2 penilai disimpan ke: sample_20pct_interrater_template.csv")

# ------------------------------------------------------------------------------
# BASELINE SENTIMENT LEXICON (BAHASA INDONESIA SLANG THREADS)
# PENTING: Jika kelompok Anda sudah menyelesaikan pelabelan manual di CSV,
# ganti kolom df["sentiment"] dengan hasil label manual Anda!
# ------------------------------------------------------------------------------
POS_WORDS = {
    "alhamdulillah", "semangat", "keren", "bagus", "hebat", "selamat", "congrats",
    "terbantu", "ngebantu", "membantu", "setuju", "syukur", "bersyukur", "bahagia",
    "happy", "seneng", "senang", "mantap", "mantep", "salut", "bijak", "aman",
    "lunas", "berkah", "aamiin", "amin", "doain", "doa", "sehat", "tenang",
    "positif", "motivasi", "worth", "hemat", "saving", "nabung", "oke", "enak",
    "sukses", "rejeki", "rezeki", "cukup", "balance", "seimbang", "terharu", "bangga"
}
NEG_WORDS = {
    "sedih", "stress", "stres", "pusing", "galbay", "telbay", "teror", "denda",
    "riba", "haram", "dosa", "miskin", "iri", "dengki", "sirik", "pelit", "kikir",
    "benalu", "parasit", "beban", "nyusahin", "egois", "culas", "licik", "gengsi",
    "bodoh", "goblok", "anjing", "anzyng", "bangkrut", "anjlok", "rugi", "boncos",
    "mencekik", "ngeri", "takut", "panik", "menyesal", "nyesel", "kalap", "konsumtif",
    "boros", "minus", "mepet", "susah", "capek", "cape", "julid", "hujat", "toxic",
    "sampah", "jebakan", "lingkaran setan", "gila", "gagal", "nyungsep", "utang", "hutang"
}

def auto_sentiment_baseline(text):
    tokens = set(re.findall(r"[a-z]+", text.lower()))
    pos_score = len(tokens & POS_WORDS)
    neg_score = len(tokens & NEG_WORDS)
    if pos_score > neg_score:
        return "Positif"
    elif neg_score > pos_score:
        return "Negatif"
    return "Netral"

# Gunakan label manual jika file 'labeled_full_dataset.csv' tersedia, jika belum pakai baseline
try:
    manual_df = pd.read_csv("labeled_full_dataset.csv")
    df = df.merge(manual_df[["id", "sentiment"]], on="id", how="left")
    print("[INFO] Menggunakan label sentimen MANUAL dari labeled_full_dataset.csv")
except FileNotFoundError:
    df["sentiment"] = df["text"].apply(auto_sentiment_baseline)
    print("[INFO] Menggunakan klasifikasi sentimen BASELINE leksikon (ganti dengan label manual jika sudah siap).")

# ==============================================================================
# TAHAP 1: UJI RELIABILITAS PELABELAN (COHEN'S KAPPA)
# ==============================================================================
print("\n" + "="*80)
print("TAHAP 1: INTER-RATER RELIABILITY (COHEN'S KAPPA)")
print("="*80)

def report_cohens_kappa(y_r1, y_r2, label_name):
    kappa = cohen_kappa_score(y_r1, y_r2)
    po = np.mean(np.array(y_r1) == np.array(y_r2))
    pe = (po - kappa) / (1 - kappa) if (1 - kappa) != 0 else 1.0
    # Interpretasi Landis & Koch (1977)
    if kappa >= 0.81: interp = "Almost Perfect"
    elif kappa >= 0.61: interp = "Substantial"
    elif kappa >= 0.41: interp = "Moderate"
    elif kappa >= 0.21: interp = "Fair"
    else: interp = "Slight/Poor"
    print(f"{label_name:20s} | n={len(y_r1)} | p_o={po:.4f} | p_e={pe:.4f} | Kappa={kappa:.4f} ({interp})")
    return kappa

try:
    irr = pd.read_csv("sample_20pct_interrater_filled.csv").dropna(
        subset=["rater1_sentiment", "rater2_sentiment"]
    )
    report_cohens_kappa(irr["rater1_topic"], irr["rater2_topic"], "Kategori Topik")
    report_cohens_kappa(irr["rater1_sentiment"], irr["rater2_sentiment"], "Polaritas Sentimen")
except FileNotFoundError:
    print("[CATATAN] File 'sample_20pct_interrater_filled.csv' belum ditemukan.")
    print("Isi terlebih dahulu 'sample_20pct_interrater_template.csv' oleh 2 penilai kelompok Anda,")
    print("simpan sebagai 'sample_20pct_interrater_filled.csv', lalu jalankan ulang sel ini.")

# ==============================================================================
# TAHAP 2: ANALISIS DISTRIBUSI, NORMALITAS, OUTLIER, & HUKUM PARETO 80/20
# ==============================================================================
print("\n" + "="*80)
print("TAHAP 2: STATISTIKA EKSPLORATIF LANJUTAN, NORMALITAS, & PARETO 80/20")
print("="*80)

def gini_coefficient(arr):
    arr = np.sort(np.array(arr, dtype=float))
    n = len(arr)
    if arr.sum() == 0:
        return 0.0
    index = np.arange(1, n + 1)
    return (2 * np.sum(index * arr)) / (n * np.sum(arr)) - (n + 1) / n

dist_rows = []
for col in ["likes", "replies", "total_engagement"]:
    vals = df[col].values
    q1, med, q3 = np.percentile(vals, [25, 50, 75])
    iqr = q3 - q1
    upper_fence = q3 + 1.5 * iqr
    pct_outlier = np.mean(vals > upper_fence) * 100

    # Shapiro-Wilk (maks 5000 sampel sesuai aturan scipy)
    sw_sample = vals if len(vals) <= 5000 else np.random.default_rng(42).choice(vals, 5000, replace=False)
    sw_stat, sw_p = stats.shapiro(sw_sample)

    # Kolmogorov-Smirnov terhadap distribusi Normal (standardized)
    z_vals = (vals - np.mean(vals)) / (np.std(vals, ddof=1) + 1e-9)
    ks_stat, ks_p = stats.kstest(z_vals, "norm")

    # Pareto 80/20: proporsi total metrik dari top 20% unggahan
    sorted_desc = np.sort(vals)[::-1]
    top20_n = max(1, int(np.ceil(0.20 * len(vals))))
    pareto_share = (sorted_desc[:top20_n].sum() / vals.sum() * 100) if vals.sum() > 0 else 0.0

    dist_rows.append({
        "Metrik": col,
        "Mean": round(np.mean(vals), 2),
        "Median": round(med, 2),
        "IQR": round(iqr, 2),
        "SD": round(np.std(vals, ddof=1), 2),
        "Skewness": round(stats.skew(vals), 3),
        "Excess_Kurtosis": round(stats.kurtosis(vals), 3),
        "Shapiro_W": round(sw_stat, 4),
        "Shapiro_p": f"{sw_p:.2e}",
        "KS_D": round(ks_stat, 4),
        "KS_p": f"{ks_p:.2e}",
        "Outlier_%": round(pct_outlier, 2),
        "Top20%_Share_%": round(pareto_share, 2),
        "Gini": round(gini_coefficient(vals), 4)
    })

dist_table = pd.DataFrame(dist_rows)
print(dist_table.to_string(index=False))

# ==============================================================================
# TAHAP 3: UJI ASOSIASI CHI-SQUARE + CRAMÉR'S V + ADJUSTED RESIDUALS
# ==============================================================================
print("\n" + "="*80)
print("TAHAP 3: UJI CHI-SQUARE & CRAMÉR'S V (TOPIK x SENTIMEN)")
print("="*80)

ct = pd.crosstab(df["topic"], df["sentiment"])
ct_pct = pd.crosstab(df["topic"], df["sentiment"], normalize="index") * 100

chi2, p_chi, dof, expected = stats.chi2_contingency(ct)
n_total = ct.to_numpy().sum()
min_dim = min(ct.shape) - 1
cramers_v = np.sqrt(chi2 / (n_total * min_dim))

# Adjusted Standardized Residuals
row_totals = ct.sum(axis=1).values[:, None]
col_totals = ct.sum(axis=0).values[None, :]
adj_resid = (ct.values - expected) / np.sqrt(
    expected * (1 - row_totals / n_total) * (1 - col_totals / n_total)
)
adj_resid_df = pd.DataFrame(adj_resid, index=ct.index, columns=ct.columns)

print("\nFrekuensi Observasi:")
print(ct)
print("\nPersentase per Baris (%):")
print(ct_pct.round(2))
print("\nAdjusted Standardized Residuals (|z| > 1.96 signifikan pada alpha=0.05):")
print(adj_resid_df.round(3))
print(f"\nChi-Square = {chi2:.4f}, df = {dof}, p-value = {p_chi:.4e}, Cramér's V = {cramers_v:.4f}")
print(f"Minimum Expected Count = {expected.min():.2f} (syarat valid >= 5)")

# ==============================================================================
# TAHAP 4: KRUSKAL-WALLIS + DUNN'S POST-HOC (BONFERRONI) PADA 4 KUADRAN
# ==============================================================================
print("\n" + "="*80)
print("TAHAP 4: KRUSKAL-WALLIS & DUNN'S POST-HOC TEST (REPLIES ANTAR 4 KUADRAN)")
print("="*80)

df_q = df[df["sentiment"].isin(["Positif", "Negatif"])].copy()
df_q["kuadran"] = df_q["topic"].map({"Frugal Living": "Frugal", "Doom Spending": "Doom"}) + "-" + df_q["sentiment"]

quadrants = ["Frugal-Positif", "Frugal-Negatif", "Doom-Positif", "Doom-Negatif"]
groups = [df_q.loc[df_q["kuadran"] == q, "replies"].values for q in quadrants]

# Ringkasan deskriptif & Mean Rank per kuadran
df_q["rank_replies"] = stats.rankdata(df_q["replies"])
q_summary = df_q.groupby("kuadran").agg(
    n=("replies", "count"),
    median=("replies", "median"),
    iqr=("replies", lambda s: np.percentile(s, 75) - np.percentile(s, 25)),
    mean=("replies", "mean"),
    mean_rank=("rank_replies", "mean")
).reindex(quadrants)
print(q_summary.round(3))

H_stat, p_kw = stats.kruskal(*groups)
k = len(quadrants)
N_q = len(df_q)
eps_sq = (H_stat - k + 1) / (N_q - k)
print(f"\nKruskal-Wallis H = {H_stat:.4f}, df = {k-1}, p-value = {p_kw:.4e}, Epsilon-squared = {eps_sq:.4f}")

# Implementasi murni Dunn's Post-Hoc Test dengan koreksi tie & Bonferroni
def dunns_posthoc_bonferroni(data_df, group_col, val_col, order):
    ranks = stats.rankdata(data_df[val_col].values)
    N = len(ranks)
    # Faktor koreksi ties
    _, counts = np.unique(data_df[val_col].values, return_counts=True)
    tie_term = np.sum(counts**3 - counts) / (12.0 * (N - 1))
    var_base = (N * (N + 1) / 12.0) - tie_term

    temp = data_df[[group_col]].copy()
    temp["rank"] = ranks
    stats_g = temp.groupby(group_col)["rank"].agg(["count", "mean"])

    pairs = list(combinations(order, 2))
    m = len(pairs)
    out = []
    for g1, g2 in pairs:
        n1, r1 = stats_g.loc[g1, "count"], stats_g.loc[g1, "mean"]
        n2, r2 = stats_g.loc[g2, "count"], stats_g.loc[g2, "mean"]
        se = np.sqrt(var_base * (1.0 / n1 + 1.0 / n2))
        z = (r1 - r2) / se if se > 0 else 0.0
        p_raw = 2 * (1 - stats.norm.cdf(abs(z)))
        p_bonf = min(1.0, p_raw * m)
        out.append({
            "Pasangan": f"{g1} vs {g2}",
            "Z_stat": round(z, 4),
            "p_raw": f"{p_raw:.4e}",
            "p_Bonferroni": f"{p_bonf:.4e}",
            "Signifikan_0.05": "Ya" if p_bonf < 0.05 else "Tidak"
        })
    return pd.DataFrame(out)

dunn_df = dunns_posthoc_bonferroni(df_q, "kuadran", "replies", quadrants)
print("\nHasil Dunn's Post-Hoc Test (Koreksi Bonferroni):")
print(dunn_df.to_string(index=False))

# ==============================================================================
# TAHAP 5: REGRESI LOGISTIK BINER + UJI KELAYAKAN + NEGATIVE BINOMIAL ROBUSTNESS
# ==============================================================================
print("\n" + "="*80)
print("TAHAP 5: REGRESI LOGISTIK BINER (PREDIKSI VIRALITAS Y=1 JIKA ENGAGEMENT > Q3)")
print("="*80)

q3_eng = df["total_engagement"].quantile(0.75)
df["is_viral"] = (df["total_engagement"] > q3_eng).astype(int)
print(f"Ambang Viralitas Q3 (Persentil ke-75) Total Engagement = {q3_eng:.2f}")
print(f"Distribusi Y (is_viral): Viral (1) = {df['is_viral'].sum()} ({df['is_viral'].mean()*100:.1f}%), Non-Viral (0) = {(1-df['is_viral']).sum()}")

# Dummy encoding sentimen (referensi: Netral)
df["sent_Positif"] = (df["sentiment"] == "Positif").astype(int)
df["sent_Negatif"] = (df["sentiment"] == "Negatif").astype(int)

features = ["is_doom", "sent_Positif", "sent_Negatif", "word_count", "has_media"]
X = sm.add_constant(df[features])
y = df["is_viral"]

# Cek VIF (Multikolinearitas)
vif_df = pd.DataFrame({
    "Variabel": features,
    "VIF": [variance_inflation_factor(X.values, i + 1) for i in range(len(features))]
})

# Fit Binary Logistic Regression
logit_model = sm.Logit(y, X).fit(disp=False)
params = logit_model.params
bse = logit_model.bse
zvals = logit_model.tvalues
pvals = logit_model.pvalues
conf = logit_model.conf_int()

or_table = pd.DataFrame({
    "Variabel": params.index,
    "Beta": params.values.round(4),
    "SE": bse.values.round(4),
    "Wald_z": zvals.values.round(4),
    "p_value": pvals.values,
    "Odds_Ratio_ExpB": np.exp(params.values).round(4),
    "CI95_Lower": np.exp(conf[0].values).round(4),
    "CI95_Upper": np.exp(conf[1].values).round(4)
}).merge(vif_df, on="Variabel", how="left")

print("\nTabel Estimasi Regresi Logistik Biner:")
print(or_table.to_string(index=False))

# Nagelkerke Pseudo-R2
ll_full = logit_model.llf
ll_null = logit_model.llnull
n_obs = len(y)
cox_snell = 1 - np.exp((2.0 / n_obs) * (ll_null - ll_full))
nagelkerke_r2 = cox_snell / (1 - np.exp((2.0 / n_obs) * ll_null))

# Hosmer-Lemeshow Goodness-of-Fit Test
def hosmer_lemeshow_test(y_true, y_prob, g=10):
    hl_df = pd.DataFrame({"y": y_true, "p": y_prob})
    # Gunakan rank agar qcut tidak gagal saat banyak nilai probabilitas kembar
    hl_df["bin"] = pd.qcut(hl_df["p"].rank(method="first"), q=g, labels=False)
    grouped = hl_df.groupby("bin")
    obs_1 = grouped["y"].sum()
    n_g = grouped["y"].count()
    obs_0 = n_g - obs_1
    exp_1 = grouped["p"].sum()
    exp_0 = n_g - exp_1
    hl_stat = np.sum(((obs_1 - exp_1)**2 / (exp_1 + 1e-9)) + ((obs_0 - exp_0)**2 / (exp_0 + 1e-9)))
    hl_p = 1 - stats.chi2.cdf(hl_stat, df=g - 2)
    return hl_stat, hl_p, g - 2

y_pred_prob = logit_model.predict(X)
hl_stat, hl_p, hl_df_dof = hosmer_lemeshow_test(y.values, y_pred_prob.values, g=10)
auc_score = roc_auc_score(y, y_pred_prob)

print("\nEvaluasi Kelayakan Model (Goodness-of-Fit):")
print(f"  Omnibus LR chi2({int(logit_model.df_model)}) = {logit_model.llr:.4f}, p = {logit_model.llr_pvalue:.4e}")
print(f"  Hosmer-Lemeshow chi2({hl_df_dof}) = {hl_stat:.4f}, p = {hl_p:.4f} ({'Model Fit' if hl_p > 0.05 else 'Perlu Evaluasi Kalibrasi'})")
print(f"  Cox & Snell R^2 = {cox_snell:.4f} | Nagelkerke Pseudo-R^2 = {nagelkerke_r2:.4f}")
print(f"  ROC-AUC         = {auc_score:.4f}")

# --- Robustness Check: Negative Binomial Regression pada Total Engagement ---
print("\n--- ROBUSTNESS CHECK: NEGATIVE BINOMIAL REGRESSION (DATA CACAH TOTAL ENGAGEMENT) ---")
nb_model = sm.GLM(df["total_engagement"], X, family=sm.families.NegativeBinomial(alpha=1.0)).fit()
nb_conf = nb_model.conf_int()
nb_table = pd.DataFrame({
    "Variabel": nb_model.params.index,
    "Beta": nb_model.params.values.round(4),
    "SE": nb_model.bse.values.round(4),
    "p_value": nb_model.pvalues.values,
    "IRR_ExpB": np.exp(nb_model.params.values).round(4),
    "CI95_Lower": np.exp(nb_conf[0].values).round(4),
    "CI95_Upper": np.exp(nb_conf[1].values).round(4)
})
print(nb_table.to_string(index=False))

# ==============================================================================
# VISUALISASI PUBLIKASI (3 GRAFIK UTAMA UNTUK PAPER)
# ==============================================================================
sns.set_style("whitegrid")
fig, axes = plt.subplots(1, 3, figsize=(18, 5))

# Plot 1: Kurva Lorenz & Pareto 80/20 untuk Likes
likes_sorted = np.sort(df["likes"].values)[::-1]
cum_posts = np.arange(1, len(likes_sorted) + 1) / len(likes_sorted) * 100
cum_likes = np.cumsum(likes_sorted) / likes_sorted.sum() * 100
axes[0].plot(cum_posts, cum_likes, color="#1f77b4", lw=2.5, label="Distribusi Aktual Likes")
axes[0].plot([0, 100], [0, 100], "--", color="gray", label="Kesetaraan Sempurna")
axes[0].axvline(20, color="#d62728", linestyle=":", lw=1.8, label="Batas Top 20% Post")
axes[0].set_title("Kurva Konsentrasi Pareto 80/20 (Likes)", fontweight="bold")
axes[0].set_xlabel("Persentase Kumulatif Unggahan Teratas (%)")
axes[0].set_ylabel("Persentase Kumulatif Likes (%)")
axes[0].legend()

# Plot 2: Distribusi Replies per Kuadran (Skala Log1p agar outlier terbaca rapi)
df_q["log_replies"] = np.log1p(df_q["replies"])
sns.boxplot(data=df_q, x="kuadran", y="log_replies", order=quadrants, palette="Set2", ax=axes[1])
axes[1].set_title("Distribusi Diskusi (Log Replies) per Kuadran", fontweight="bold")
axes[1].set_xlabel("Kuadran Topik–Sentimen")
axes[1].set_ylabel("ln(1 + Replies)")
axes[1].tick_params(axis="x", rotation=15)

# Plot 3: Forest Plot Odds Ratio Regresi Logistik Biner
plot_or = or_table[or_table["Variabel"] != "const"].copy()
y_pos = np.arange(len(plot_or))
axes[2].errorbar(
    plot_or["Odds_Ratio_ExpB"], y_pos,
    xerr=[
        plot_or["Odds_Ratio_ExpB"] - plot_or["CI95_Lower"],
        plot_or["CI95_Upper"] - plot_or["Odds_Ratio_ExpB"]
    ],
    fmt="o", color="#2ca02c", ecolor="#333333", elinewidth=1.8, capsize=4
)
axes[2].axvline(1.0, color="#d62728", linestyle="--", lw=1.5)
axes[2].set_yticks(y_pos)
axes[2].set_yticklabels(plot_or["Variabel"])
axes[2].set_title("Forest Plot Odds Ratio (95% CI) Model Logit", fontweight="bold")
axes[2].set_xlabel("Odds Ratio (Exp(B))")

plt.tight_layout()
plt.savefig("hasil_visualisasi_statistika.png", dpi=300)
plt.show()
print("\n[SELESAI] Grafik publikasi tersimpan di: hasil_visualisasi_statistika.png")