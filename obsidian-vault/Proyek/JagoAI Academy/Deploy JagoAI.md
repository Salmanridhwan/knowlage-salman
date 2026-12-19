---
project: jagoai
tipe: panduan
status: aktif
tanggal: 2026-10-28
---

# Deploy JagoAI

Produksi berjalan di panel Kroombox, bukan di laptop.

## Identitas site

- Domain: `academy.jagoai.dev`
- Site panel: `jagoai-academy-api`, port aplikasi 5011
- Repo: `afdikk/JagoAISchool`
- Proses: PM2, express menyajikan `dist` sekaligus API
- Health: `GET /health` menghasilkan `{"status":"ok","db":true}`. Endpoint ini `/health`, bukan `/api/health`.

## Cara mengubah rilis

Push ke GitHub, lalu jalankan pipeline CI/CD panel:

```
kroombox_run_cicd_pipeline {"site_id":"<id>","wait_for_completion":true}
```

ID site: `s_1786357051300_jagoai`. Jangan pakai konektor MCP `kroomboxpanel` yang
terpasang, karena itu milik akun BUMD (isinya hanya site aiones). Deploy memakai
kunci akun 1 (`KB_KEY`) lewat klien standalone:

```
cd "C:/Salman/AI Agent/hermes-knowledge-export/agent-freebuff/mcp"
export KB_KEY="$(sed -n 's/^KB_KEY=//p' .env)"
node mcp-client.js kroombox_run_cicd_pipeline '{"site_id":"s_1786357051300_jagoai","wait_for_completion":true}'
```

Klien itu punya batas tunggu 150 detik dan akan berhenti dengan `FATAL: timeout 150s`
saat build masih jalan. Pipeline di server tetap lanjut. Cek hasilnya dengan
`kroombox_get_cicd_status` pada site yang sama, jangan mengulang pipeline.

Bukti rilis 2026-11-04: release `rel_1793765412417_7aq3n` ACTIVE, durasi 173 detik,
`/health` = `{"status":"ok","db":true}`, CSP live memuat `'wasm-unsafe-eval'`, dan
`/rive/rive.wasm` melayani 846.614 byte dengan `application/wasm`.

Bukti rilis 2026-11-06 malam: commit `915f9ee` (course backend webinar dan sampulnya),
release `rel_1793981274645_axmtd` ACTIVE. Percobaan pertama gagal di tahap **Git Source**
(`Git did not finish within 90s`, release `rel_1793981130432_4ev93` FAILED), percobaan
kedua lolos semua tahap. Sesudah rilis, `/covers/backend-kasirku.png` melayani 236.364
byte `image/png`, sama persis dengan berkas lokal.

**Gangguan 2026-11-06 23:12–23:26 (bukan akibat rilis).** Sesudah deploy, domain balas
502 selama ±14 menit dan panel sempat membalas `SSE HTTP 503`. Bukti bahwa ini gangguan
platform, bukan rilis: `route.jagoai.dev`, `api-autocashier.jagoai.dev`,
`signage.jagoai.dev` (504), dan `awan.momotbot.online` juga tumbang padahal tidak
disentuh, sementara site statis `autocashier.kopgiat.id` dan `app-boards.aiones.app`
tetap 200. Log app menunjukkan proses `online` di PM2 tapi `127.0.0.1:5011` menolak
koneksi, dan satu start butuh ±3 menit hanya untuk memuat `.env` (node sedang tertekan).
Pulih sendiri tanpa rollback. **Pelajaran: sebelum menyimpulkan deploy merusak produksi,
uji dulu site lain di akun yang sama dan site statis.**

Jangan memakai wizard deploy baru untuk site yang sudah ada. Wizard itu untuk site baru, sedangkan site lama harus lewat pipeline (git pull, install, build, reload PM2, health).

## Variabel lingkungan penting

Dikelompokkan menurut `.env` nyata di repo:

- Server: `PORT`, `PUBLIC_BASE_URL`, `AUTH_ENFORCE`, `DISABLE_HMR`
- Basis data: `DATABASE_URL`, `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`, `DB_NAME`
- Seed dan reset: `ADMIN_NAME`, `ADMIN_EMAIL`, `ADMIN_PASSWORD`, `DISABLE_MOCK_SEEDING`, `RESET_DB_EXCEPT_USERS`
- Surat: `SMTP_USER`, `SMTP_PASS`
- CDN: `CDN_API_URL`, `CDN_JWT_TOKEN`, `CDN_API_KEY`, `CDN_PROJECT_NAME`
- Penilaian otomatis: `AI_BASE_URL`, `AI_API_KEY`, `AI_MODEL`, `AI_DELAY_MINUTES`, `AI_BATCH`, `AI_AUTOGRADE`

Di repo lokal semua kunci ini terisi. Yang perlu diperiksa cuma nilai `AUTH_ENFORCE`, karena menentukan apakah sesi benar-benar dipaksa login.

`ALLOWED_ORIGINS` diturunkan dari `PUBLIC_BASE_URL`. Kalau port server berbeda dari nilai itu, semua mutasi ber-cookie kena 403 CSRF. Port server sendiri sudah didaftarkan di `server/config/env.ts` sebagai penambal.

Nilai variabel ada di `.env` panel. Jangan menyalin nilainya ke vault.

## Perintah yang tersedia

`npm run server` menjalankan `tsx server/index.ts`. `npm run start` memakai tsx langsung. `npm run build` membangun `dist` lewat vite. `npm run clean` menghapus `dist`.

## Penyimpanan berkas

Sejak rilis `06d90b91` (7 Des 2026), unggahan baru memakai CDN Kroombox. Lampiran tugas dan bukti bayar memakai penyimpanan CDN terenkripsi melalui jalur privat. Verifikasi 9 Des: PNG/PDF publik serta PDF/ZIP privat berhasil diunggah dan dibaca ulang. CDN menerima PDF 1,1 MB, tetapi API Jamy masih menolaknya dengan HTTP 400 karena batas aplikasi 1 MB. Catatan lama mengenai fallback otomatis ke disk dan batas nginx 1 MB adalah riwayat. Migrasi seluruh file lama belum dibuktikan selesai, jadi jangan hapus folder `uploads/`. Rincian: [[Verifikasi CDN Produksi 2026-12-09]].

## Cadangan

- DB penuh di laptop: `C:\Salman\PROJEK\academy-backup\academy_backup_full.sql`
- Skrip export: `pgdump-node.cjs`, karena tool export panel bermasalah untuk PostgreSQL

## Riwayat singkat

Rilis 2026-11-12 malam: commit `e2bd3ff` (peran mitra + progres peserta + dashboard insight +
ekspor data) dan `0250c01` (akun peran mitra tidak dihitung sebagai peserta). Release
`rel_1794494650815_878ay` lalu release kedua setelah perbaikan; keduanya ACTIVE, health
`{"status":"ok","db":true}`. Nota: `kroombox_run_cicd_pipeline` lewat `mcp-client.js` harus dijalankan
dengan stdin `/dev/null` (lewat subprocess), kalau dijalankan sebagai background shell menjawab
`stdin is not a tty` walau pipeline tetap berjalan.

Rilis 2026-11-19: commit `596fbd6` (JagoAI Pay, hub pembayaran multi-app), release
`rel_1795089341003_ntpzk`. Install dan build dilewati pipeline karena perubahannya hanya di server.
Reload 119 dtk, health `{"status":"ok","db":true}`. Detail: [[Kas Payment Service]].

Storage panel pernah 5,39 GB dan sekarang 669 MB setelah kurasi. Sisa isu adalah hitungan tasks cgroup yang di atas kuota, bukan masalah tenant.

## Kamera dan kiosk

Kamera diblokir header vhost panel, dan itu ada di level root, bukan di aplikasi. Untuk uji lokal, jalankan `node deployment/kiosk-server.js` yang mendengarkan port 3100.

## Terkait

[[JagoAI Academy]] · [[Konvensi Dev JagoAI]] · [[Konvensi Kerja]]
