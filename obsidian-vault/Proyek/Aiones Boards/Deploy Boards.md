---
project: aiones
tipe: panduan
status: aktif
tanggal: 2026-10-28
---

# Deploy Boards

## Identitas

- Domain: `app-boards.aiones.app`
- Site panel: `s_1790915455396_8x6iu`, port 5027, PM2 fork mode
- Repo: `Salmanridhwan/ApexPulse`
- Akun panel: milik BUMD, plan JS Community Starter

## Basis data

MySQL `bumd_aionesboard` di host `192.168.100.185` port `3310`. Bukan database bernama `apexpulse`.

Kredensial dan token ada di `data/db.json` dan di environment panel. Jangan pernah mencetaknya ke catatan atau log.

## Cermin ganda

Setiap mutasi ditulis ke `data/db.json` dan ke MySQL. Membersihkan artefak uji berarti membersihkan keduanya. Hentikan server dulu sebelum mengedit berkas state, karena tulisan proses lama bisa menimpanya.

## Verifikasi

`GET /health` harus melaporkan `persistence:"mysql"`. Kalau nilainya bukan itu, konfigurasi basis data belum terbaca.

## Jebakan

Kalau API berperilaku seperti kode lama padahal UI sudah baru, ada proses server basi yang masih memegang port 3000. Matikan semua listener, lalu jalankan ulang.

## Bukti di repo (terverifikasi 2026-10-28)

- Berkas cadangan: `scripts/backup-db.mjs`, `scripts/restore-db.mjs`, `scripts/unggah-cadangan.ts`, terpasang sebagai `npm run backup`, `restore`, dan `backup:unggah`
- State lokal di folder `data/`
- Uji end to end lewat `npm run test:e2e` (`scripts/e2e.mjs`), artefak di `e2e-artifacts/`
- Ada `Dockerfile` dan `docker-compose.yml` di akar repo, meski jalur harian memakai `tsx server.ts`

## Runtime: kontainer LXC, bukan jail lama

Sejak rilis `rel_1794810847832_odb59` (2026-11-16) site ini dijalankan sebagai **app runtime dalam kontainer LXC** (`kbx-t5a8656c226`, Node 22, `npm start`) dengan skema blue/green: pipeline membangun `dist/` DI DALAM kontainer lalu memindahkan upstream nginx dari port 15027 ke rilis baru. Konsekuensinya: tahap `install`/`build`/`cascade` dilaporkan `skipped`, dan resep build manual di jail pada skill `kroombox-panel-deploy` tidak berlaku lagi untuk site ini. Jalur deploy yang benar: `kroombox_run_cicd_pipeline` dengan `custom_build_command: npm run build`, lalu verifikasi dari `/api/versi`.

## Riwayat rilis

- `rel_1794841011134_fka8a` (2026-11-16, 72,9 dtk) — commit `ca42f0a` "Tema terang/gelap: palet Midnight, latar gradasi, tombol brand kontras" karya Rafiabiassyarif. Bundel JS `index-NghVAhB5.js`, CSS `index-CDOKW3Y_.css` (sha256 `09b882f2…` identik dengan build lokal). `/api/versi` 5/5 `NghVAhB5` (sebelumnya `BjaV07vj`), `/health` ok `persistence:"mysql"` uptime 38 dtk. Tahap `source` 6,6 dtk, `reload` 64,7 dtk; `install`/`build`/`cascade` `skipped` sesuai skema kontainer. Dua suntingan server-side (`index.html`, `scripts/probe-rag-asli.mjs`) tidak tersentuh commit dan tetap ada.
- `rel_1794810847832_odb59` (2026-11-16, 43 dtk) — commit `ec0972a` "Fitur AI dashboard, filter periode, dan navigasi strip halaman". Bundel `index-BjaV07vj.js` (sebelumnya `index-BcQqZxrW.js`). `/health` ok, `persistence:"mysql"`, rute insight baru menjawab `401` tanpa sesi (bukti terpasang).
- `rel_1793602984728_1yu3q` — commit `e583358` (2 Nov), target rollback sebelumnya.
- Catatan pasca-rilis 16 Nov: `/health` melaporkan `cadangan.terakhir` = `aionesboard-2026-11-11T19-00-02` (`terlambat: true`) padahal sebelum rilis berkas 15 Nov yang terbaca. Artinya rilis baru memakai direktori `data/` lain di dalam kontainer. Data dashboard aman karena dibaca dari MySQL, tetapi berkas cadangan lokal tidak ikut pindah. Perlu diperiksa kalau jadwal cadangan 19:00 tidak menghasilkan berkas baru.

## Terkait

[[Aiones Boards]] · [[Alert dan Email]]
