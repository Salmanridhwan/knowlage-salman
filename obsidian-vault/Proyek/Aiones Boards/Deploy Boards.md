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

## Terkait

[[Aiones Boards]] · [[Alert dan Email]]
