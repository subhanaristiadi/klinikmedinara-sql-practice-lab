# Deployment Klinik Medinara

Catatan infrastruktur yang dipakai versi publik. Semua nilai di bawah diverifikasi pada 4 Desember 2026.

## Ringkasan

| Komponen | Nilai |
| --- | --- |
| GitHub | https://github.com/subhanaristiadi/klinikmedinara-sql-practice-lab |
| Frontend (Pages) | https://subhanaristiadi.github.io/klinikmedinara-sql-practice-lab/ |
| API | https://klinikmedinara-sql-lab-api.onrender.com |
| Render service | `srv-dc7fbj15efls7386g74g` |
| Neon project | `twilight-sound-19954160` |

## Lokasi service di Render

Layanan ini **dibuat manual lewat form Web Service**, bukan Blueprint. Karena itu ia tidak pernah muncul di daftar Blueprint maupun sebagai project bernama `klinik-medinara`.

- Workspace: **Aristiadi's workspace** (`aristiadi.automation@gmail.com`, `tea-dc7f40l9el5s73darthg`)
- Project: **My project** (project default Render, dibuat otomatis)
- Environment: `evm-dc7fbj6c6qcc73enmk1g`
- Nama service: **`klinikmedinara-sql-lab-api`**
- Dashboard: https://dashboard.render.com/web/srv-dc7fbj15efls7386g74g

Saat mencari lagi, pakai **nama service**, bukan nama project — semua service manual di akun ini menumpuk di "My project".

## Konfigurasi Render

- Runtime: Python
- Region: Singapore
- Plan: Free
- Branch: `main`, root directory kosong
- Auto deploy: aktif, dipicu commit
- Health check path: kosong (tidak dikonfigurasi)
- Instance: 1, preview environment mati
- Build: `pip install -r requirements.txt`
- Start: `gunicorn server:app --bind 0.0.0.0:$PORT --workers 1 --threads 4 --timeout 35`

Environment variables:

| Key | Nilai |
| --- | --- |
| `DATABASE_URL` | secret, URL pooled role baca-saja `medinara_reader` |
| `PYTHON_VERSION` | `3.12.8` |
| `REQUIRE_NON_SUPERUSER` | `true` |
| `CORS_ALLOWED_ORIGINS` | `https://subhanaristiadi.github.io` |

`DATABASE_URL` hanya disimpan sebagai environment secret Render. Jangan menaruhnya di repo, README, atau dokumen ini.

## Database Neon

- Project: `klinikmedinara-sql-practice-lab`, id `twilight-sound-19954160`
- Organisasi: Rachman AI (akun kedua), `org-withered-grass-69664109`
- Database: `medinara`, PostgreSQL 17, region `aws-ap-southeast-1` (Singapura)
- Role aplikasi: `medinara_reader`, hanya `SELECT` pada lima tabel
- Isi: 16.905 baris (patients 2.000, doctors 25, appointments 5.000, diagnoses 3.880, prescriptions 6.000)

Pemuatan data memakai `seed.py` dan hanya boleh dijalankan pada database kosong. Perubahan skema diuji di branch Neon terpisah sebelum menyentuh database produksi.

## Frontend dan GitHub Pages

- Pages memakai mode legacy: branch `main`, folder `/`, HTTPS aktif
- Tidak ada workflow Actions; `.nojekyll` disertakan agar folder `docs/` tidak diproses Jekyll
- `index.html` menunjuk API lewat konstanta `API_BASE` pada baris 104. Kalau URL API berubah, ubah konstanta itu lalu push ke `main`
- CSV mentah tidak masuk repo (`*.csv` pada `.gitignore`); Pages hanya menyajikan `index.html`, `exercises.json`, dan `reference_queries.json`

## Riwayat migrasi akun

Awalnya seluruh layanan dibuat di akun utama, lalu dipindah ke akun kedua pada 2 Desember 2026.

| Resource | Akun | Status |
| --- | --- | --- |
| Render `srv-dc7beve8bjmc73fm0650` (`klinikmedinara-sql-practice-lab`) | My Workspace, `subhanaris.rachman@gmail.com` | dihapus 2026-12-02 00:37 WITA |
| Neon `steep-leaf-00160275` | org `org-proud-sky-54308660` | dihapus 2026-12-02 00:32 WITA |
| Render `srv-dc7fbj15efls7386g74g` (`klinikmedinara-sql-lab-api`) | Aristiadi's workspace | aktif, dibuat 2026-12-01 16:29 UTC |

## Verifikasi

```powershell
curl.exe https://klinikmedinara-sql-lab-api.onrender.com/health
# {"database":"connected","database_name":"medinara","status":"ok"}
```

Pemeriksaan lengkap: `Run query` mengembalikan 5.000 appointment, `Validate answer` menerima jawaban benar dan menolak jawaban salah, dan progres tetap tersimpan setelah halaman dimuat ulang.

Catatan: plan Free membuat service tidur saat idle, sehingga permintaan pertama bisa lambat beberapa detik. Itu normal, bukan tanda service hilang atau terhapus.
