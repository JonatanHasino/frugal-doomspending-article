# Berkas Submission UAS Statistika dan Probabilitas

**Kelompok 4 — "AI (Aldo Intelligence)" — Kelas 3TIMA**
**Program Studi Teknologi Informasi — Universitas Internasional Batam**
**Mata kuliah:** Statistika dan Probabilitas
**Dosen pengampu:** Joni Bastian, S.Kom.

## Anggota

| Nama | NIM |
|---|---|
| Jonatan | 2532035 |
| Kevin Li | 2532042 |
| Vincent Yongky | 2532039 |
| Aldo Kristian | 2532015 |

## Isi folder

```text
submission/
├── Jurnal/
│   ├── UAS_Statistika_Kelompok4_AI-Aldo-Intelligence_Frugal-vs-Doom-Spending.docx
│   └── UAS_Statistika_Kelompok4_AI-Aldo-Intelligence_Frugal-vs-Doom-Spending.pdf
├── Dataset/
│   ├── doom_spending_raw_anonymized.json
│   ├── frugal_living_raw_anonymized.json
│   └── analysis_dataset_preprocessed.csv
├── Script/
│   ├── src/frugal_doom/          # pipeline analisis
│   ├── scripts/                  # anonymizer, builder DOCX, placeholder
│   ├── run_pipeline.py
│   └── requirements.txt
├── Dokumen/
│   ├── DATA_COLLECTION.md
│   ├── ASSIGNMENT_COMPLIANCE.md
│   ├── METHODOLOGY.md
│   └── REPRODUCIBILITY.md
├── Tabel_Kontribusi.csv
└── README_SUBMISSION.md
```

## Catatan penting

1. **Dataset mentah** yang disertakan sudah dianonimkan (username, URL profil,
   URL media, dan quoted post dihapus). Data mentah lengkap dengan identitas
   disimpan privat di `archive/source_data/` dan tidak disertakan.
2. **Script scraping asli** belum ada di folder ini. Yang disertakan adalah
   pipeline analisis, anonymizer, dan dokumentasi protokol scraping di
   `docs/DATA_COLLECTION.md`. Lampirkan script scraping asli kelompok secara
   terpisah sebelum submission.
3. **Cohen's κ** belum dihitung. Template anotasi 20% ada di
   `data/annotations/sample_20pct_interrater_template.csv`; setelah dua penilai
   selesai, isi `sample_20pct_interrater_filled.csv` dan perbarui Bagian 3.2/4.1.
4. **Tabel kontribusi** (Tabel D1) ada di dalam jurnal dan juga sebagai
   `Tabel_Kontribusi.csv`. Peran bersifat draft; sesuaikan dengan kesepakatan
   kelompok.
5. **Placeholder Gambar C1** perlu diganti dengan tangkapan layar anonim sebelum
   submission final.
6. Jalankan ulang analisis:

   ```bash
   cd Script
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   python run_pipeline.py --build-paper
   pytest
   ```

## Kesesuaian dengan ketentuan

Lihat `docs/ASSIGNMENT_COMPLIANCE.md` dan `docs/paper/PAPER_STRUCTURE_CHECKLIST.md`.
Ringkasan:

- Abstrak 246 kata (Indonesia) dan 249 kata (Inggris).
- Data scraping 3.171 baris (> 100).
- Chi-Square, ANOVA versus Kruskal–Wallis, korelasi Pearson/Spearman, regresi
  linear sederhana dan berganda, serta regresi logistik tambahan.
- Uji asumsi: Shapiro–Wilk, Levene, Breusch–Pagan, Durbin–Watson, VIF, residual.
- Output lengkap: ANOVA (SS, df, MS, F, p), regresi (B, SE, t, p, 95% CI),
  kontingensi, R², adjusted R², F, AIC/BIC, Tukey/Dunn.
- Tabel D1 kontribusi anggota.
