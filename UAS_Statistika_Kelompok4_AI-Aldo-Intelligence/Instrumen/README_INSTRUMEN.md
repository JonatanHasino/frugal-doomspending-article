# Instrumen Pengumpulan Data

Instrumen yang digunakan adalah *web scraping* halaman publik Threads. Protokol lengkap tersedia di `PROTOKOL_SCRAPING.md`.

## Status berkas

Script scraping asli tidak tersedia di repositori ini. Yang disertakan adalah:

- protokol scraping (`PROTOKOL_SCRAPING.md`);
- data mentah hasil scraping dalam format JSON di folder `Dataset/`;
- pipeline pembersihan dan analisis di folder `File_Kerja/`;
- anonymizer di `File_Kerja/scripts/anonymize_data.py`.

## Yang perlu dilampirkan sebelum submit

Letakkan script scraping asli kelompok di folder ini, misalnya:

```text
Instrumen/
├── PROTOKOL_SCRAPING.md
├── README_INSTRUMEN.md
└── scraping_threads.py
```

Script tersebut harus memuat:

- kata kunci pencarian;
- rentang tanggal;
- field yang diekspor (`id`, `timestamp`, `text`, `likes`, `replies`, `reposts`, `shares`, `media`, `url`);
- mekanisme penyimpanan JSON;
- catatan kepatuhan terhadap ketentuan platform.

## Catatan etika

Scraping hanya mengambil unggahan publik. Username, URL profil, URL media, dan kutipan dihapus dari rilis data publik. Data mentah lengkap disimpan privat di `archive/source_data/` pada repositori utama.
