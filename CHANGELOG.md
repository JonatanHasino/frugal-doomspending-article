# Changelog — perbaikan dari versi asli

## Ringkasan

Versi ini merapikan naskah `STATISTIKA UAS.docx` dan skrip `Python.py` menjadi
repositori riset yang reproducible. Substansi statistik utama dipertahankan,
tetapi formatting, struktur kode, pelaporan, dan ketahanan analisis diperbaiki.

## Naskah

- Memperbaiki karakter rusak akibat copy-paste: `Cram�r's` → `Cramér's`,
  `χ2` → `χ²`, `�` → `α`/`κ`/`ε²`, dan simbol matematika lain.
- Menghapus LaTeX mentah (`$...$`, `\vert{}`, `\frac{}`) dan menggantinya dengan
  persamaan Unicode yang terbaca di Word dan GitHub.
- Menghapus heading kosong dan spasi ganda yang tersisa dari copy-paste.
- Menambahkan abstract berbahasa Inggris, daftar kata kunci, dan cover page.
- Menambahkan Tabel 7 (average marginal effects), Tabel A1 (leksikon),
  Tabel B1 (sensitivitas ambang), dan Tabel B2 (ZINB).
- Menambahkan Gambar 1–4 yang dihasilkan pipeline dan placeholder Gambar C1
  untuk tangkapan layar contoh unggahan.
- Memperbaiki penomoran tabel/gambar dan semua rujukan silang.
- Menambahkan catatan tabel (N, uji, effect size, tingkat signifikansi).
- Menambahkan bagian etika, reproducibility, dan checklist submission.
- Menegaskan bahwa nilai Cohen's κ final belum tersedia dan hasil sentimen
  masih baseline leksikon.

## Analisis

- Mempertahankan hasil utama: N = 3.171; χ² = 42,9256; H = 55,1633;
  OR media = 3,9649; OR Doom = 0,4232; Nagelkerke R² = 0,1069; AUC = 0,6775.
- Memperbaiki deskripsi pembersihan data: 3.271 mentah → 3.171 bersih;
  0 duplikat; 100 unggahan < 2 kata (30 kosong).
- Menambahkan average marginal effects untuk interpretasi skala probabilitas.
- Menambahkan uji sensitivitas lima definisi high-engagement, termasuk
  tie-break acak 100 penarikan.
- Menambahkan ZINB dengan dispersi diestimasi; menunjukkan bahwa efek sentimen
  negatif pada model binomial negatif α = 1,0 tidak robust.
- Menambahkan diagnostik model (ROC dan kalibrasi) pada Gambar 4.
- Menambahkan uji regresi otomatis untuk angka-angka kunci manuscript.

## Kode

- Memecah `Python.py` monolitik menjadi paket `src/frugal_doom/`:
  `config`, `data`, `sentiment`, `stats`, `models`, `plots`, `tables`,
  `reporting`, `pipeline`.
- Menambahkan CLI `run_pipeline.py` dengan opsi `--random-draws`,
  `--no-plots`, `--build-paper`, dan override folder output.
- Menambahkan logging, manifest, checksum SHA-256, dan `stats_results.json`.
- Menambahkan test (`pytest`) dan CI GitHub Actions.
- Menambahkan anonymizer data dan dokumentasi etika.
- Menambahkan builder DOCX dari Markdown, termasuk tabel, gambar, persamaan,
  code block, page number, header, dan placeholder.

## Repositori

- Struktur folder untuk GitHub: `data/`, `src/`, `tests/`, `figures/`,
  `outputs/`, `docs/`, `notebooks/`, `scripts/`, `archive/`, `.github/`.
- Menambahkan README, LICENSE (MIT + CC BY 4.0), CITATION.cff,
  CONTRIBUTING.md, DATA_DICTIONARY.md, METHODOLOGY.md,
  REPRODUCIBILITY.md, GITHUB_PUBLISHING.md.
- Menambahkan `.gitignore` untuk data privat, virtual environment, dan
  artefak sementara.
- Menambahkan notebook eksplorasi dan panduan penempatan gambar.

## Catatan penting

- Angka dalam naskah dihasilkan dari label sentimen **baseline leksikon**.
  Setelah anotasi manual 20% selesai, κ dan hasil sentimen dapat berubah.
- Placeholder Gambar C1 harus diganti dengan tangkapan layar anonim.
- Data mentah lengkap dengan username/URL tidak dipublikasikan.

## Penyesuaian dengan Ketentuan UAS Statistika dan Probabilitas 2026/2027

- Abstrak Indonesia dan Inggris dipangkas ke 246 dan 249 kata (batas 150–250).
- Menambahkan H0/H1 eksplisit untuk setiap analisis (H0a/H1a–H0g/H1g).
- Menambahkan ANOVA one-way pada `log(1 + total_engagement)` dan pembandingannya dengan Kruskal–Wallis, Levene, Welch ANOVA, η², dan Tukey HSD.
- Menambahkan korelasi Pearson/Spearman, regresi linear sederhana, dan regresi linear berganda dengan VIF, R², adjusted R², F, AIC/BIC, serta diagnostik residual (Shapiro–Wilk, Breusch–Pagan, Durbin–Watson, Q–Q, residual vs fitted).
- Menambahkan Gambar 5 (histogram, scatter, boxplot, bar chart) dan Gambar 6 (diagnostik residual).
- Menambahkan Tabel 8–13 (ANOVA, Tukey, korelasi, regresi, perbandingan model).
- Menambahkan data collection protocol, assignment compliance checklist, dan Tabel D1 kontribusi anggota.
- Memperbarui cover dan front matter dengan identitas Kelompok 4, Program Studi Teknologi Informasi, dan Universitas Internasional Batam.

## Penyuntingan gaya

- Menghapus em dash dan double hyphen dari prosa; tanda pisah kini memakai koma, titik dua, tanda kurung, atau kalimat baru.
- Mengurangi frasa template: "dengan demikian", "perlu dicatat", "tidak hanya ... tetapi juga", "di mana", "yang mana".
- Memecah kalimat panjang dan menyesuaikan kembali abstrak ke 249 kata (Indonesia) dan 247 kata (Inggris).
- Menyusun ulang beberapa paragraf dan run-in heading agar lebih langsung.
- Menyeragamkan format teks: Times New Roman, warna hitam, ukuran 12 untuk isi, 14 untuk subbab, dan 16 untuk bab.
