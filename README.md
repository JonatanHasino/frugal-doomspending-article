# Nabung Ekstrem atau Healing Dulu?

**Pemodelan Regresi Logistik dan Analisis Sentimen Nonparametrik terhadap Wacana _Frugal Living_ vs. _Doom Spending_ di Threads**

Kelompok 4 — "AI (Aldo Intelligence)" — Kelas 3TIMA
Program Studi Teknologi Informasi, Universitas Internasional Batam

## Tentang artikel

Artikel ini membandingkan dua kutub wacana keuangan di Threads: disiplin hemat (*frugal living*) dan konsumsi impulsif berbasis tekanan psikologis (*doom spending*). Data dikumpulkan melalui *scraping* pada 21 November 2026. Setelah pembersihan, sampel mencakup **3.171 unggahan** (Doom Spending 2.065; Frugal Living 1.106).

Analisis mencakup statistika deskriptif, Chi-Square, ANOVA yang dibandingkan dengan Kruskal–Wallis, korelasi Pearson/Spearman, regresi linear sederhana dan berganda, serta regresi logistik. Uji asumsi yang dilaporkan mencakup Shapiro–Wilk, Levene, Breusch–Pagan, Durbin–Watson, VIF, dan analisis residual.

## Temuan utama

- Distribusi interaksi sangat menceng kanan: 20% unggahan teratas menguasai **99,52% likes** (Gini = 0,9869).
- Topik dan sentimen berasosiasi signifikan tetapi kecil: χ²(2) = 42,9256; p = 4,77 × 10⁻¹⁰; Cramér's V = 0,1163.
- Kuadran Frugal Living memicu *replies* lebih tinggi daripada kuadran Doom Spending: H(3) = 55,1633; p < 0,001; ε² = 0,0474.
- ANOVA pada *log engagement*: F(3, 1.101) = 9,2257; p < 0,001; η² = 0,0245. Asumsi normalitas dan homogenitas tidak terpenuhi, sehingga Kruskal–Wallis menjadi inferensi utama.
- Regresi linear berganda: R² = 0,0898; adjusted R² = 0,0883. Media, panjang teks, dan topik Frugal Living berhubungan positif dengan *engagement*; sentimen negatif tidak signifikan.
- Regresi logistik: media (OR = 3,9649), panjang teks (OR = 1,0232 per kata), dan topik Frugal Living (OR = 2,36 dibanding Doom Spending) meningkatkan peluang *high-engagement*.

## Cara menjalankan

Prasyarat: Python 3.11–3.12.

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python run_pipeline.py --build-paper
pytest
```

Hasil utama:

- `docs/paper/STATISTIKA_UAS_revised.docx`
- `docs/paper/STATISTIKA_UAS_revised.pdf`
- `UAS_Statistika_Kelompok4_AI-Aldo-Intelligence/`
- `outputs/tables/`
- `figures/`

## Data dan etika

Data publik di `data/raw/` sudah dianonimkan: username, URL profil, URL media, dan kutipan dihapus. Berkas mentah lengkap disimpan lokal di `archive/source_data/`. Teks unggahan tetap dipertahankan untuk analisis sentimen.

## Lisensi

Kode: MIT. Naskah, tabel, dan gambar: CC BY 4.0. Lihat `LICENSE` dan `LICENSE-TEXT.md`.
