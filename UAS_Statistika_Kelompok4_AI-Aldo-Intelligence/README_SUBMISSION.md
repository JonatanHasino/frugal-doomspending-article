# Submission UAS Statistika dan Probabilitas

**Kelompok 4 — "AI (Aldo Intelligence)" — Kelas 3TIMA**
**Program Studi Teknologi Informasi — Universitas Internasional Batam**
**Dosen:** Joni Bastian, S.Kom.

## Anggota

| Nama | NIM |
|---|---|
| Jonatan | 2532035 |
| Kevin Li | 2532042 |
| Vincent Yongky | 2532039 |
| Aldo Kristian | 2532015 |

## Isi folder

```text
UAS_Statistika_Kelompok4_AI-Aldo-Intelligence/
├── Jurnal/
│   ├── UAS_Statistika_Kelompok4_AI-Aldo-Intelligence_Frugal-vs-Doom-Spending.docx
│   └── UAS_Statistika_Kelompok4_AI-Aldo-Intelligence_Frugal-vs-Doom-Spending.pdf
├── Dataset/
│   ├── doom_spending_raw_anonymized.json
│   ├── frugal_living_raw_anonymized.json
│   ├── doom_spending_raw.csv
│   ├── frugal_living_raw.csv
│   ├── analysis_dataset_preprocessed.csv
│   ├── DATA_DICTIONARY.md
│   └── LINK_DATASET.md
├── Instrumen/
│   ├── PROTOKOL_SCRAPING.md
│   └── README_INSTRUMEN.md
├── File_Kerja/
│   ├── src/
│   ├── scripts/
│   ├── tests/
│   ├── notebooks/
│   ├── run_pipeline.py
│   └── requirements.txt
├── Dokumen/
│   ├── ASSIGNMENT_COMPLIANCE.md
│   ├── METHODOLOGY.md
│   └── REPRODUCIBILITY.md
├── Tabel_Kontribusi.csv
└── README_SUBMISSION.md
```

## Link dataset publik

Lihat `Dataset/LINK_DATASET.md`. Ringkasan:

- Repo: https://github.com/JonatanHasino/frugal-doomspending-article
- Dataset mentah: `data/raw/doom_spending.json` dan `data/raw/frugal_living.json`
- Dataset preprocessing: `data/processed/analysis_dataset.csv`

## Cara menjalankan analisis

```bash
cd File_Kerja
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python run_pipeline.py --build-paper
pytest
```

## Catatan

1. Dataset mentah yang disertakan sudah dianonimkan.
2. Script scraping asli belum tersedia di folder ini. Tambahkan script kelompok di `Instrumen/` sebelum submit.
3. Nilai Cohen's κ masih pending; template anotasi ada di repositori utama.
4. Tabel kontribusi ada di `Tabel_Kontribusi.csv` dan Lampiran D jurnal.
5. Pastikan repositori GitHub publik agar link dataset dapat diakses.
