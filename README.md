# Klinik Medinara SQL Practice Lab

[Buka aplikasi latihan SQL](https://subhanaristiadi.github.io/klinikmedinara-sql-practice-lab/)

Latihan PostgreSQL menggunakan lima tabel dari [dataset simulasi Klinik Medinara milik NgulikData](https://ngulikdata.com/datasets/klinik-medinara). Antarmuka mengikuti [Sedukopi SQL Practice Lab](https://github.com/subhanaristiadi/sedukopi-sql-practice-lab).

## Berlatih

Pilih soal, periksa **View Data Schema**, lalu tulis kueri di **SQL editor**. **Run query** menampilkan hasil dari Neon. **Validate answer** membandingkan nama dan urutan kolom serta isi baris dengan hasil kueri acuan. Urutan baris bebas. Progres, kueri tersimpan, dan catatan disimpan di browser dan dapat diekspor.

Soal **KM-01 sampai KM-55** mengikuti [dokumen business question](docs/klinik_medinara_business_questions.md) dalam urutan asli. **KM-56 sampai KM-75** mencakup kohort, kunjungan ulang, tren berjalan, pasangan obat, dan kelengkapan dokumentasi.

## Data latihan

| Tabel | Unit per baris | Jumlah |
| --- | --- | ---: |
| patients | Pasien | 2.000 |
| doctors | Dokter | 25 |
| appointments | Janji temu | 5.000 |
| diagnoses | Diagnosis | 3.880 |
| prescriptions | Item resep | 6.000 |

Tanggal appointment pada CSV mencakup 4 Juni 2021 sampai 31 Januari 2025 setelah normalisasi. Tanggal registrasi, appointment, dan resep memiliki kolom tanggal PostgreSQL serta kolom teks berakhiran `_raw` untuk audit format sumber. Lab memakai tahun lahir untuk analisis umur. Nama, alamat, telepon, NIK, tanggal lahir lengkap, dan catatan klinis bebas dikeluarkan saat impor.

Gunakan `status = 'completed'` untuk kunjungan selesai. Nilai `fee_idr` mengukur fee tercatat. Saat menggabungkan kunjungan dengan diagnosis atau item resep, perhatikan jumlah baris per kunjungan sebelum menjumlahkan fee.

## Menjalankan salinan sendiri

1. Instal dependensi dengan `python -m pip install -r requirements.txt`.
2. Siapkan database PostgreSQL kosong dan lima CSV asli. Jalankan `python seed.py <folder-csv>` untuk membuat skema dan memuat data. Masukkan URL koneksi pemilik dan kata sandi baru untuk role `medinara_reader` pada prompt tersembunyi.
3. Atur `DATABASE_URL` pada backend ke URL PostgreSQL role `medinara_reader`, dan `REQUIRE_NON_SUPERUSER=true`. Jalankan `python server.py` untuk API lokal dengan koneksi TLS, atau Gunicorn pada Render.
4. Untuk frontend lokal, sesuaikan `API_BASE` di `index.html` dan sajikan hanya `index.html` serta `exercises.json` dari direktori statis. Port frontend lokal yang diizinkan secara default adalah 5500 dan 8000.

Versi publik menggunakan GitHub Pages dari branch `main`, API Flask di Render, dan PostgreSQL di Neon. API membatasi durasi kueri, jumlah hasil, dan permintaan bersamaan.
