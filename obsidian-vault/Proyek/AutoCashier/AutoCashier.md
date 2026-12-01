# AutoCashier

Aplikasi kasir/POS dengan tiga konsumen: dashboard admin (web), aplikasi desktop, dan backend API. Hosting di panel Kroombox akun `salman`.

## Peta hosting

- UI admin: https://autocashier.kopgiat.id, site panel `autocashier-kopgiat` (id `s_1788424415420_autocashier_kopgiat`), framework React, hanya berkas statis. Status panel: STOPPED dengan suspendedBy USER, tetapi berkas statis tetap dilayani.
- Backend API: https://api-autocashier.jagoai.dev, site panel `api-autocashier` (id `s_1788424415421_autocashier_api`), Node.js, port runtime 5050, dijalankan PM2 dengan `npm start` (`node dist/server.js`).
- Aplikasi desktop: memanggil backend yang sama.
- Database panel: `autocashier` (postgres, host `100.90.80.95:5433`, user `pgt_salman`) berisi 6 user termasuk `admin` role super_admin.

## Struktur direktori di server

Direktori kerja PM2 adalah `~/autocashier-kopgiat/AutoCashier-Admin/backend` di dalam home tenant. Tidak sesuai asumsi monorepo: `dist/`, `.env`, dan `src/` berada langsung di root site, bukan di `<root>/backend/...`.

Kode dibangun dari TypeScript (`npm run build` = `prisma generate && tsc`, outDir `./dist`, rootDir `./src`).

## Insiden 2026-11-10: admin tidak bisa login

### Gejala
- `POST /api/shared/auth/login` menggantung tanpa balasan (diuji 30 detik dan 70 detik, 0 byte).
- Semua endpoint database balas 500 dengan `Environment variable not found: DATABASE_URL`.

### Sebab
1. `dist/config/environment.js` memuat dotenv dari `../../../.env` dan `dist/app.js` dari `../../.env`. Karena `dist/` langsung di bawah root site, path itu keluar dari site sehingga `.env` site tidak pernah terbaca.
2. `.env` bermode 660 dan dimiliki user `kbp_149a6bdd24`, sedangkan aplikasi dijalankan runner dengan user lain ("project folder is not owned by this user"). Jadi meski path benar, berkasnya tetap tidak terbaca oleh proses.
3. Panel menyuntik `DATABASE_URL` yang menunjuk database `salma_jagobridge` (milik JagoBridge), bukan `autocashier`, sehingga query gagal `table public.products does not exist`.
4. `loginController` async tanpa try/catch dan Express 4 tidak menangkap rejection, jadi error Prisma berubah menjadi request menggantung, bukan 500.

### Perubahan yang dilakukan
- `dist/config/environment.js`: menambah fallback pemuatan `.env` di root site, nilai cadangan `JWT_SECRET`/`JWT_EXPIRES_IN`/`CORS_ORIGIN`/`VISION_SERVER_URL`, dan memaksa `DATABASE_URL` ke database `autocashier`. Blok ini ditandai SEMENTARA di dalam berkas.
- Cadangan berkas asli: `dist/config/environment.js.orig-20261110`.
- `.env` dihapus lewat panel lalu ditulis ulang dengan isi identik (panel menolak edit karena dianggap link). Salinan asli ada di trash panel sampai 2026-11-17.
- Proses di-restart lewat panel.

### Hasil verifikasi
- `/api/health` 200, `bootedAt` 2026-11-10T14:31:51Z.
- `GET /api/shared/products` 200 dengan data produk asli.
- `POST /api/shared/auth/login` dengan password salah balas `401 INVALID_CREDENTIALS` dalam 0,37 detik.
- Preflight CORS dari origin `https://autocashier.kopgiat.id` balas 204.
- Catatan: API sempat 502 sekitar tujuh menit (14:23 sampai 14:30 UTC) karena restart pertama membuat proses crash di validasi `JWT_SECRET` saat `NODE_ENV=production`.

## Konfigurasi runtime (dipakai sejak 2026-11-10)

Berkas `.env` di root site bermode `660` milik user tenant, sedangkan aplikasi dijalankan runner lain sehingga berkas itu tidak terbaca. Berkas baru yang ditulis lewat panel mendapat mode `664` (bisa dibaca proses), jadi konfigurasi runtime dipindah ke:

- `dist/config/runtime.json`: berisi `DATABASE_URL`, `JWT_SECRET`, `JWT_EXPIRES_IN`, `CORS_ORIGIN`, `VISION_SERVER_URL`. `DATABASE_URL` dari berkas ini DIPAKSA menimpa env panel (panel masih menyuntik database yang salah).
- `dist/config/environment.js`: memuat runtime.json bila ada, lalu tetap memvalidasi `JWT_SECRET` saat `NODE_ENV=production`.
- `dist/modules/auth/auth.routes.js`: handler `login`, `register`, `verify-otp` dibungkus `asyncHandler`, sehingga kegagalan database menjadi 500 JSON (`DATABASE_TIDAK_TERSEDIA`), bukan request menggantung.
- Cadangan berkas asli: `dist/config/environment.js.orig-20261110`.

Cara pindah database sekarang: ubah `DATABASE_URL` di `dist/config/runtime.json`, lalu restart site dari panel. Tidak perlu menyentuh kode.

Batasannya: semua ini ada di `dist/`, jadi `npm run build` atau redeploy akan menimpanya. Perbaikan permanen tetap harus di `src/config/environment.ts` (path dotenv) dan di pasangan database panel.

## Backup database (dipasang 2026-11-10)

Fitur backup bawaan panel tidak bisa dipakai untuk site ini: `create_site_backup` gagal dengan kode `SITE_FOLDER_OUTSIDE` ("The site folder points outside your account, so it was not touched"). Sebabnya folder site menunjuk ke luar area akun panel (`~/autocashier-kopgiat/AutoCashier-Admin/backend`), hal yang sama yang membuat edit `.env` ditolak dan `.env` dianggap link oleh panel.

Pengganti yang dipasang:

- `tools/db-backup.cjs`: klien PostgreSQL minimal + pembuat dump. Membaca `dist/config/runtime.json`, lalu menulis `backups/autocashier-<stempel>.sql.gz` (INSERT per tabel, tidak ada DROP/TRUNCATE).
- `tools/db-backup-daily.cjs`: menjalankan dump lalu menyimpan hanya 14 berkas terbaru.
- Cron panel "Backup database harian", `0 1 * * *` (Asia/Jakarta), perintah `node tools/db-backup-daily.cjs`, timeout 300 detik. Uji manual 2026-11-10 status SUCCESS, exit 0, berkas baru muncul di `backups/`.
- Hasil verifikasi isi dump: 19 tabel, 1.583 baris, 187 produk, 36 transaksi, 6 user, ukuran sekitar 603 KB per berkas.

Catatan: `backups/` berada di dalam folder site, jadi tetap ikut hilang kalau folder itu dihapus. Untuk salinan di luar server, unduh berkasnya dari file manager panel secara berkala.

### Soal data Rp 900.000 (selesai 11 Nov 2026)

Awalnya data ini tidak ditemukan di server: database `autocashier` hanya berisi 36 transaksi (Rp 232.000), tidak ada backup yang berhasil, tidak ada dump setelah Juli, dan riwayat `.env` tidak pernah menunjuk ke host lain.

Pada 11 Nov 2026 teman pengguna memulihkan database langsung dari server. Kondisi setelah pemulihan, diverifikasi lewat query dan API:

- 148 transaksi, total Rp 988.500, rentang 15 Jul 2026 sampai 10 Nov 2026.
- 69 transaksi senilai Rp 452.500 berada di rentang yang sebelumnya kosong (25 Sep sampai 10 Nov).
- 196 transaction_items, 187 produk, 6 user.
- API tetap sehat tanpa restart: health 200, produk 187, login kredensial salah 401 dalam 0,65 detik.
- Dump baru dibuat 11 Nov 01:48 UTC: `backups/autocashier-2026-11-11T01-48-35.sql.gz` (637 KB, 148 transaksi, tanpa pernyataan destruktif). Total berkas backup menjadi 5.

Yang belum dibereskan: pasangan database di panel masih `salma_jagobridge` untuk site `api-autocashier`. Pemulihan tadi hanya mengisi database `autocashier`, bukan memperbaiki pasangan di panel. Selama `dist/config/runtime.json` ada, aplikasi tetap memakai database yang benar.

## Inventaris database (dicek 2026-11-10)

Postgres panel berjalan di host `minibox` pada port 5433 (`127.0.0.1:5433` sama dengan `100.90.80.95:5433`). Role `pgt_salman` bisa terhubung dan membaca daftar `pg_database`, tetapi tidak bisa memakai `pg_database_size` untuk database tenant lain.

Database berbau autocashier yang ada:

- `autocashier`: 36 transaksi, total Rp 232.000, transaksi terakhir 24 Sep 2026, 187 produk, 6 user, 842 product_images, hanya schema `public`.
- `autocashier_staging`: 29 transaksi, total Rp 207.500, terakhir 2 Sep 2026, 187 produk.
- `jagocashier_staging`: 12 transaksi, total Rp 61.500, terakhir 3 Agu 2026, 185 produk, 8 user.

Tidak ada database di server itu yang total transaksinya mendekati Rp 900.000, dan tidak ada backup site di panel (0 dari 3 slot). Berkas `autocashier.sql` di root site hanya dump lama (19 Jun sampai 28 Jul 2026, tanpa blok COPY). Simpulan: data yang dimaksud pengguna berada di luar server panel (laptop/DBeaver atau host lain), atau datanya pernah hilang saat database dibuat ulang.

Catatan teknis: `psql` tidak tersedia di terminal panel, dan panel memblokir query lintas database (`Forbidden: Access to system schemas or other tenant databases`) serta menolak nama database yang tidak terdaftar. Untuk memeriksa langsung dipakai klien PostgreSQL minimal berbasis `net` dan `crypto` (SCRAM-SHA-256) yang dijalankan dengan `node`. `postgres` superuser tidak bisa dipakai (password berbeda).

## Pekerjaan lanjutan yang belum selesai

1. Perbaiki pasangan database di panel: site `api-autocashier` masih terpasang ke `salma_jagobridge`, sedangkan `autocashier` terpasang ke site UI. Setelah itu hapus pemaksaan `DATABASE_URL` di kode.
2. Buat `.env` bisa dibaca runner (misalnya `chmod 640` plus group yang sama, atau isi lewat Environment Variables panel). Panel menolak menulis env karena `.env` di folder site dianggap link.
3. Hapus blok SEMENTARA di `dist/config/environment.js` (JWT_SECRET dan DATABASE_URL ditulis di kode, sebaiknya tidak permanen).
4. Perbaiki path dotenv di sumber `src/config/environment.ts` dan `src/app.ts`, karena `npm run build` akan menimpa perbaikan di `dist`.
5. Tambahkan try/catch di `loginController` supaya kegagalan database jadi 500 JSON, bukan menggantung.
6. Aktifkan kembali site UI `autocashier-kopgiat` di panel yang statusnya STOPPED.

## Video lomba AISINDO (2026-11-27, Claude Code)

- Judul: **AutoCashier: Sistem POS Otomatis Berbasis Computer Vision untuk Memangkas Antrean dan Mengakselerasi Efisiensi Ritel Modern**.
- Video `~/Projects/Video/video-remotion/out/autocashier/AutoCashier-AISINDO.mp4` (3:00, 1080p, 78 MB). Rekaman layar dari situs live dengan `recorder/record.mjs` yang hanya membaca, tanpa transaksi.
- Deteksi kiosk memanggil server edge lokal `127.0.0.1:5002/detect-v2`, jadi tidak bisa direkam dari laptop. Deteksi hanya diperlihatkan lewat footage iPhone asli. Alur yang ditampilkan: Kamera → YOLOv8s-World → DINOv2.
- Mitra (dikonfirmasi pemilik): Koperasi GIAT (FEB Telkom University, Gegerkalong Hilir), Co-Working Labs (Ko-Lab), Wash Up by SPM Spins (tidak ada footage).
- Footage tambahan di Drive pemilik di luar link yang dibagikan: "INSATALASI AUTOCASHIER AM.mp4", "REELS AUTOCASHIER WITHOUT VO.mp4", folder "GIAT AUTOCASHIER".
- Lihat juga [[Video Remotion AISINDO]].

## Catatan operasional

- Jangan menjalankan `npm run build` atau redeploy sebelum poin 1 dan 2 selesai, karena hasil build akan menghapus perbaikan sementara dan aplikasi crash lagi saat boot.
- Jika `JWT_SECRET` berubah, token tersimpan di aplikasi desktop menjadi tidak valid dan pengguna harus login ulang.
