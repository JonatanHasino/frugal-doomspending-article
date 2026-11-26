# Archive

Folder ini menyimpan berkas sumber sebelum repositori dirapikan. Tujuannya adalah
provenance (jejak asal-usul), bukan konsumsi publik.

## Isi

| Path | Keterangan | Status Git |
|---|---|---|
| `archive/original/STATISTIKA UAS_original.docx` | Naskah asli sebelum perbaikan formatting | Diabaikan (9 MB) |
| `archive/original/Python_original.py` | Skrip asli sebelum refactor | Dilacak |
| `archive/original/Paper Structure_original.docx` | Template struktur paper asli | Dilacak |
| `archive/original/hasil_visualisasi_statistika_original.png` | Gambar asli 3-panel | Dilacak |
| `archive/original/sample_20pct_interrater_template_original.csv` | Template anotasi asli | Dilacak |
| `archive/source_data/doom_spending_raw.json` | Data mentah lengkap (dengan username/URL) | **Diabaikan** |
| `archive/source_data/frugal_living_raw.json` | Data mentah lengkap (dengan username/URL) | **Diabaikan** |

## Mengapa sebagian diabaikan?

- Naskah asli berukuran sekitar 9 MB karena menyertakan font tertanam; versi
  revisi yang lebih ringkas sudah tersedia di `docs/paper/`.
- Data mentah lengkap memuat username, URL profil, URL media, dan kutipan. Data
  yang dipublikasikan ada di `data/raw/` dan sudah dianonimkan.

Jangan memindahkan berkas dari `archive/source_data/` ke `data/raw/` tanpa
menjalankan `scripts/anonymize_data.py`.
