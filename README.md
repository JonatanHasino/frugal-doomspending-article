# Nabung Ekstrem atau Healing Dulu?

**Pemodelan Regresi Logistik dan Analisis Sentimen Non-Parametrik terhadap Wacana _Frugal Living_ vs. _Doom Spending_ di Threads**

[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/code%20license-MIT-green.svg)](LICENSE)
[![License: CC BY 4.0](https://img.shields.io/badge/content%20license-CC%20BY%204.0-lightgrey.svg)](LICENSE-TEXT.md)

Repositori ini berisi data olahan, pipeline statistika, tabel, gambar, dan naskah artikel tentang dua kutub wacana keuangan di Threads: disiplin hemat (_frugal living_) dan konsumsi impulsif berbasis tekanan psikologis (_doom spending_). Seluruh angka dalam naskah dapat direproduksi dengan satu perintah.

## Anggota Kelompok 4 — "AI (Aldo Intelligence)" — Kelas 3TIMA

| No. | Nama | NIM |
|---:|---|---:|
| 1 | Jonatan | 2532035 |
| 2 | Kevin Li | 2532042 |
| 3 | Vincent Yongky | 2532039 |
| 4 | Aldo Kristian | 2532015 |

## Temuan utama

- **3.171 unggahan bersih** (Doom Spending 2.065 [65,12%]; Frugal Living 1.106 [34,88%]) dari 3.271 unggahan mentah; 100 unggahan pendek/kosong dikeluarkan.
- Distribusi interaksi **sangat menceng kanan**: likes g₁ = 42,161; excess kurtosis = 2.000,401; Shapiro–Wilk W = 0,0214 (p < 0,001).
- **Konsentrasi hiper-Pareto**: 20% unggahan teratas menguasai **99,52% likes**, 98,50% replies, dan 99,31% total engagement; Gini = 0,9869.
- **Asosiasi topik–sentimen** signifikan tetapi kecil: χ²(2) = 42,9256; p = 4,77 × 10⁻¹⁰; Cramér's V = 0,1163. Doom Spending lebih negatif (z = +5,276); Frugal Living lebih positif (z = +4,887).
- **Kedua kuadran Frugal Living memicu diskusi lebih tinggi** daripada kuadran Doom Spending: H(3) = 55,1633; p = 6,34 × 10⁻¹²; ε² = 0,0474; pBonf ≤ 0,0109.
- **Prediktor high-engagement**: media visual (OR = 3,9649), panjang teks (OR = 1,0232 per kata), dan topik Frugal Living (OR = 2,36 kali Doom Spending). Polaritas sentimen tidak signifikan secara parsial (p > 0,28).
- **ANOVA vs Kruskal–Wallis**: ANOVA pada `log engagement` F(3, 1.101) = 9,2257; p = 4,98 × 10⁻⁶; η² = 0,0245, tetapi Levene p = 0,0068 dan normalitas per kelompok ditolak; Kruskal–Wallis H(3) = 39,1744; p < 0,001 menjadi inferensi utama.
- **Regresi linear berganda**: R² = 0,0898; adjusted R² = 0,0883; topik Doom Spending β = -0,4461, media β = 0,9435, panjang teks β = 0,0131; sentimen negatif tidak signifikan. Residual tidak normal/heteroskedastik sehingga digunakan SE robust HC3.
- Efek topik, media, dan panjang teks **robust** di berbagai definisi ambang dan model; efek sentimen **tidak robust** (hilang pada ZINB dan regresi linear untuk sentimen negatif).

## Struktur repositori

```text
frugal-doomspending-article/
├── README.md
├── LICENSE / LICENSE-TEXT.md
├── CITATION.cff
├── pyproject.toml
├── requirements.txt
├── run_pipeline.py
├── data/
│   ├── raw/                       # data publik anonim (doom_spending.json, frugal_living.json)
│   ├── annotations/               # template anotasi 20% untuk dua penilai
│   └── processed/                 # dataset analisis yang dihasilkan pipeline
├── src/frugal_doom/
│   ├── config.py                  # path, konstanta, label
│   ├── data.py                    # load, cleaning, sampling, anotasi
│   ├── sentiment.py               # leksikon baseline
│   ├── stats.py                   # deskriptif, Chi-Square, Kruskal–Wallis, Dunn
│   ├── models.py                  # logit, binomial negatif, ZINB, sensitivitas
│   ├── plots.py                   # Figure 1-6
│   ├── tables.py                  # tabel CSV + Markdown
│   ├── reporting.py               # Markdown -> DOCX
│   └── pipeline.py                # orkestrasi end-to-end
├── tests/                         # unit + reproducibility tests
├── figures/                       # Gambar 1-6 + placeholder Gambar C1
├── outputs/
│   ├── tables/                    # Tabel 1-13, A1, B1-B2 (CSV + Markdown)
│   ├── stats_results.json         # seluruh statistik numerik
│   ├── analysis_summary.md
│   └── run_manifest.json          # versi paket, checksum, runtime
├── docs/
│   ├── paper/paper.md             # sumber naskah (Markdown)
│   ├── paper/STATISTIKA_UAS_revised.docx
│   ├── paper/FIGURE_PLACEMENT.md
│   ├── paper/PAPER_STRUCTURE_CHECKLIST.md
│   ├── DATA_COLLECTION.md
│   ├── DATA_DICTIONARY.md
│   ├── METHODOLOGY.md
│   ├── REPRODUCIBILITY.md
│   ├── ASSIGNMENT_COMPLIANCE.md
│   └── GITHUB_PUBLISHING.md
├── notebooks/                     # notebook eksplorasi
├── scripts/                       # anonymize data, build DOCX, placeholder
├── submission/                    # bundel submission UAS (jurnal, dataset, script)
├── archive/                       # berkas asli (docx/py) + data mentah privat
└── .github/workflows/ci.yml
```

## Mulai cepat

Prasyarat: Python 3.11–3.12 (disarankan 3.12).

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
python run_pipeline.py --build-paper
pytest
```

Pipeline akan menulis ulang:

- `data/processed/analysis_dataset.csv`
- `data/annotations/sample_20pct_interrater_template.csv`
- `outputs/tables/*.csv` dan `*.md`
- `outputs/stats_results.json`, `outputs/analysis_summary.md`, `outputs/run_manifest.json`
- `figures/figure_1_*.png` … `figure_4_*.png`
- `docs/paper/STATISTIKA_UAS_revised.docx`

Untuk menjalankan tanpa membangun ulang DOCX:

```bash
python run_pipeline.py
```

Untuk mempercepat uji sensitivitas saat pengembangan:

```bash
python run_pipeline.py --random-draws 10
```

## Naskah

- Sumber utama: [`docs/paper/paper.md`](docs/paper/paper.md)
- Versi Word: [`docs/paper/STATISTIKA_UAS_revised.docx`](docs/paper/STATISTIKA_UAS_revised.docx)
- Versi PDF: [`docs/paper/STATISTIKA_UAS_revised.pdf`](docs/paper/STATISTIKA_UAS_revised.pdf)
- Bundel submission: [`submission/README_SUBMISSION.md`](submission/README_SUBMISSION.md)
- Panduan penempatan gambar: [`docs/paper/FIGURE_PLACEMENT.md`](docs/paper/FIGURE_PLACEMENT.md)
- Checklist struktur paper: [`docs/paper/PAPER_STRUCTURE_CHECKLIST.md`](docs/paper/PAPER_STRUCTURE_CHECKLIST.md)

Naskah mengikuti struktur `Paper Structure.docx`: Title, Abstract, Introduction, Literature Review, Methodology, Results, Discussion, Conclusion, References, dan lampiran. Formatting yang rusak akibat copy-paste (persamaan, simbol χ²/ε²/κ, tabel, spasi, encoding) sudah diperbaiki; tabel dan gambar diberi nomor serta catatan.

## Kesesuaian dengan ketentuan UAS

Naskah sudah disesuaikan dengan `Ketentuan Jurnal Statistika dan Probabilitas - Ganjil 2026-2027.docx`:

- Abstrak 246 kata (Indonesia) dan 249 kata (Inggris), sesuai batas 150–250 kata.
- Metode yang diminta tersedia: Chi-Square, ANOVA one-way versus Kruskal–Wallis, korelasi Pearson/Spearman, regresi linear sederhana dan berganda, serta regresi logistik sebagai analisis tambahan.
- Uji asumsi: Shapiro–Wilk, Levene, Breusch–Pagan, Durbin–Watson, VIF, dan analisis residual.
- Output lengkap: tabel ANOVA (SS, df, MS, F, p), koefisien regresi (B, SE, t, p, 95% CI), tabel kontingensi, R², adjusted R², F, AIC/BIC, dan post-hoc Tukey/Dunn.
- Tabel kontribusi anggota ada di Lampiran D (Tabel D1).

Checklist rinci: [`docs/ASSIGNMENT_COMPLIANCE.md`](docs/ASSIGNMENT_COMPLIANCE.md). Protokol scraping: [`docs/DATA_COLLECTION.md`](docs/DATA_COLLECTION.md).

## Data dan etika

- Data publik di `data/raw/` sudah **dianonimkan**: username, URL profil, URL media, link preview, dan quoted post dihapus.
- Berkas mentah lengkap disimpan lokal di `archive/source_data/` dan tidak dipublikasikan.
- Teks unggahan tetap dipertahankan karena diperlukan untuk analisis sentimen.
- Penelitian menggunakan unggahan publik, tanpa interaksi dengan pengguna. Pengguna data tetap wajib mematuhi ketentuan platform dan regulasi perlindungan data.
- Lihat [`LICENSE-TEXT.md`](LICENSE-TEXT.md) untuk lisensi konten dan catatan data.

## Metode singkat

1. **Reliabilitas**: 20% sampel terstratifikasi (n = 634; 413 Doom, 221 Frugal) untuk anotasi dua penilai; Cohen's κ (final menyusul).
2. **Eksploratif**: Shapiro–Wilk, Kolmogorov–Smirnov, skewness, excess kurtosis, outlier IQR, Pareto 80/20, Gini.
3. **Asosiasi**: Pearson Chi-Square, Cramér's V, adjusted standardized residuals.
4. **Komparasi**: ANOVA one-way, Levene, Tukey HSD, Kruskal–Wallis, ε², dan Dunn's post-hoc Bonferroni.
5. **Korelasi dan regresi linear**: Pearson/Spearman, regresi linear sederhana dan berganda pada `log(1 + total engagement)`, VIF, residual diagnostics, R², adjusted R², F, AIC/BIC.
6. **Pemodelan lanjutan**: regresi logistik biner (OR, Hosmer–Lemeshow, Nagelkerke, AUC), binomial negatif, ZINB, average marginal effects, dan uji sensitivitas ambang.

Detail lengkap ada di [`docs/METHODOLOGY.md`](docs/METHODOLOGY.md).

## Publikasi ke GitHub

Repositori lokal ini sudah diinisialisasi sebagai Git repository dengan commit awal. Untuk membuat repo publik:

```bash
git remote add origin https://github.com/your-username/frugal-doomspending-article.git
git push -u origin main
```

Panduan lengkap (termasuk release, Zenodo DOI, dan pemeriksaan data privat) ada di [`docs/GITHUB_PUBLISHING.md`](docs/GITHUB_PUBLISHING.md). Jangan lupa mengganti `your-username` dan metadata penulis.

## Sitasi

Jika menggunakan kode, data, atau naskah ini, sitasi repositori:

```bibtex
@misc{kelompok4_2026frugal,
  title  = {Nabung Ekstrem atau Healing Dulu? Pemodelan Regresi Logistik dan Analisis Sentimen Non-Parametrik terhadap Wacana Frugal Living vs. Doom Spending di Threads},
  author = {{Kelompok 4 — AI (Aldo Intelligence)}},
  year   = {2026},
  note   = {Repositori penelitian, versi 1.0.0},
  url    = {https://github.com/your-username/frugal-doomspending-article}
}
```

Ganti `your-username` dan data penulis di `CITATION.cff` sebelum publikasi.

## Lisensi

- Kode: [MIT](LICENSE)
- Naskah, gambar, tabel, dan dokumentasi: [CC BY 4.0](LICENSE-TEXT.md)
- Data publik: lihat catatan etika di [`LICENSE-TEXT.md`](LICENSE-TEXT.md)
