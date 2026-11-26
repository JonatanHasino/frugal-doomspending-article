# Contributing

Terima kasih sudah tertarik berkontribusi. Repositori ini adalah proyek analisis
statistika dan artikel ilmiah; kontribusi paling berguna adalah perbaikan
reproduksibilitas, dokumentasi, dan validasi statistik.

## Sebelum mengubah kode

1. Buat virtual environment Python 3.12.
2. Pasang dependensi:

   ```bash
   pip install -r requirements.txt
   pip install -e ".[dev]"
   ```

3. Jalankan test:

   ```bash
   pytest
   ```

4. Jalankan pipeline:

   ```bash
   python run_pipeline.py --random-draws 100
   ```

## Aturan kontribusi

- Jangan mengubah `data/raw/` secara manual. Jika ingin memperbaiki data,
  dokumentasikan perubahan di `docs/DATA_DICTIONARY.md` dan sertakan alasan.
- Pertahankan kompatibilitas hasil: perubahan yang memengaruhi angka di paper
  harus disertai pembaruan tabel, gambar, dan naskah.
- Gunakan penamaan fungsi dan variabel dalam bahasa Inggris; teks naskah tetap
  bahasa Indonesia.
- Tambahkan test untuk fungsi statistik baru.
- Format kode dengan `ruff check` dan `ruff format` (opsional, tetapi
  disarankan).

## Melaporkan masalah

Sertakan:

- langkah reproduksi,
- versi Python dan paket (`pip freeze`),
- pesan error lengkap,
- apakah masalah muncul pada data contoh atau data lengkap.

## Etika data

Jangan menambahkan kembali username, URL profil, atau media URL ke folder
`data/raw/`. Data publik harus tetap anonim.
