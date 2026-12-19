---
project: pemdilms
tipe: panduan
status: aktif
tanggal: 2026-11-18
---

# PemdiLMS

LMS ASN multi-tenant (7 role, 6 add-on: proctoring, seleksi massal, assessment center, IDP, CoP, Pemdi). Clone dari `https://github.com/robbihen/pemdilms.git` (branch `main`, commit awal `a641210`).

## Lokasi dan cara jalan

- Folder: `C:\Salman\PROJEK\lmspendi` (Windows, lama). Di Linux: `~/Projects/Aplikasi/lmspendi`
- Frontend: React + Vite di root, `npm run dev`, port 5173. `api.ts` memanggil `http://localhost:3024/api` kalau dibuka dari localhost.
- Backend: Express di `api/`, `npm start`, port 3024, konfigurasi di `api/.env` (lokal, di-ignore git)
- Database: PostgreSQL di container Docker `pemdilms_postgres` (postgres:16-alpine), `127.0.0.1:5436`, database `pemdilms`, user `pemdilms`, volume `pemdilms_pgdata`. Password ada di `api/.env`, bukan di sini. Port 5434 dan 5435 milik JagoAI, jangan dipakai.
- Migrasi: `npm run migrate` di `api/` (menjalankan `schema_pg.sql`, idempoten). Seed: `npm run seed:demo`.
- Akun demo: `superadmin@pemdilms.local / Admin123!`, sisanya (`admin@`, `peserta1@` sampai `peserta5@`, `asesor@`, `coach@`, `atasan@`, `auditor@` dengan domain `pemdilms.local`) memakai `Demo123!`.

## Port MySQL ke PostgreSQL (2026-11-18)

Repo aslinya hanya mendukung MySQL (`mysql2`, `schema_v3.sql`). Atas permintaan user, backend di-port ke Postgres. Plan: `C:\Salman\AI Agent\.hermes\plans\2026-11-18_lmspendi-port-postgres.md`.

- `api/lib/db.js` adalah adapter `pg` yang meniru API `mysql2`, jadi `[rows]`, `insertId`, dan `affectedRows` tetap jalan. Adapter mengubah `?` menjadi `$n`, backtick menjadi kutip ganda, dan otomatis mengutip identifier camelCase. Tanpa kutip itu Postgres melipat `learnerId` menjadi `learnerid`. Adapter juga menambah `RETURNING *` pada INSERT, mengembalikan COUNT/BIGINT sebagai number, dan memetakan kode error pg ke kode MySQL (`42P01` menjadi `ER_NO_SUCH_TABLE`).
- Konsekuensi aturan camelCase: kata campuran huruf besar dan kecil di SQL selalu dianggap identifier. Fungsi SQL harus ditulis huruf besar semua atau kecil semua.
- `schema_pg.sql` adalah skema baru. `schema_v3.sql` dan `schema.sql` lama dibiarkan sebagai referensi MySQL. Di skema baru: ENUM menjadi VARCHAR + CHECK, AUTO_INCREMENT menjadi IDENTITY, JSON menjadi JSONB, dan ON UPDATE CURRENT_TIMESTAMP diganti trigger.
- Yang diedit manual: semua `ON DUPLICATE KEY UPDATE` menjadi `ON CONFLICT (...)`, `IF()` menjadi `CASE WHEN`, `YEAR()` menjadi `EXTRACT`, string berkutip ganda menjadi kutip tunggal, `DATABASE()` menjadi `current_schema()`, pencarian user `LIKE` menjadi `ILIKE`.
- Jebakan: MySQL `ON DUPLICATE KEY` menangkap semua unique key, sedangkan Postgres hanya satu target. Di `seed_demo.js`, `LearnerProgress` dan `Enrollments` diberi target unique-nya sendiri. Import user (`routes/v3/core.js`) memakai target `(tenant_id, email)`.
- Boolean sekarang `true/false`, bukan `0/1`.
- Tidak di-port: `backend.gs`, `api/migrate_fix.js`, `api/test_*.js`, `tmp/`, dan langkah migrasi kolom legacy `data_learner`.
- Belum ada commit. Perubahan masih di working tree untuk ditinjau user.

## Roadmap tahap 1 sampai 5, alat impor, audit PRD (2026-11-24 s.d. 25 pagi, Claude Code)

- Migrasi Postgres di-commit `bbe7868`. Perbaikan saat uji: `UPDATE … JOIN` → `UPDATE … FROM` di ranking seleksi, kolom `alertMinute`/`playgroundType`/`classStatus` di `Assessments`, `api/migrate_fix.js` (berisi password root) dihapus.
- Tahap 1 (`7474ad2`, `8596eb9`): GAS, bridge, dan halaman `NodeConfig` dihapus, `X_API_KEY` diganti JWT, Pixabay lewat `/api/v3/media/pixabay`, CORS wajib `CORS_ORIGIN` di produksi, penjaga SSRF impor URL, `npm run migrate:assets` (dry-run, `-- --apply`), CDN Kroombox untuk upload (signed URL 1 jam untuk berkas privat).
- Tahap 2 (`e27e5ca`): embedding ArcFace 512D dihitung di server, ambang 0,40 mulai ujian dan 0,30 selama ujian, soal terkunci sampai wajah lolos, YOLOv8n ONNX di Web Worker (±230 ms/frame), Silero VAD klip WAV 15 dtk. Model diunduh `npm run models:download`, tidak masuk git.
- Tahap 3 (`f6418f3`, `ee4825d`, `6061edd`): PDFKit di server, sertifikat ber-QR dengan nomor urut `CERT/DEFAULT/2026/0001` dan verifikasi publik `#/verify/certificate/<kode>`, pencabutan/pemulihan, kartu hasil asesmen, paket bukti Pemdi ZIP + `00_MANIFEST.txt` SHA-256, rekap batch `.xlsx` 3 sheet, laporan individu PDF.
- Tahap 4 (`bd96eaa`, `b957a41`): bottom sheet, swipe antar soal, webcam bisa digeser, penyesuaian iOS, semua `alert()`/`confirm()` diganti toast/dialog, layar penuh Seleksi Massal.
- Tahap 5 (`8e59361`): presensi QR dinamis 30 dtk, forum berulir, leaderboard SSE, antrean notifikasi email/WhatsApp dengan retry 5 kali.
- Di-push 2026-11-25 05:48. Lalu `e11ef15` alat `npm run import:mysql` (513 baris di 35 tabel identik bolak-balik ke MySQL tiruan) dan `3bd3d2d` perbaikan hasil audit PRD (use case Pemdi, Auto-IDP, 7 endpoint bocor, rumus dashboard Pemdi §8).
- Masih butuh pemilik: impor data MySQL produksi (akses server atau `mysqldump`), deploy pemdi.kii.lat, rotasi API key yang pernah bocor di riwayat git, uji di iPhone asli, BSrE dan TSA untuk tanda tangan resmi, lisensi YOLOv8n (AGPL) dan bobot ArcFace (non-komersial).

## SCORM/xAPI dan poin B PRD (2026-11-25, lokal, 17 commit belum di-push)

- Pemutar SCORM/xAPI: rute di `api/server.js`, pemutar di `CoursePlayer`, plus halaman kelola paket. Mendukung SCORM 1.2, SCORM 2004, dan xAPI; belum diuji dengan paket Articulate/iSpring/Captivate, dan SCORM 2004 sequencing maupun cmi5 belum didukung.
- Proctoring: kalibrasi mikrofon 3 detik sebelum ujian, blokir PrintScreen, ambang VAD 0,75. Klip suara disimpan sebagai WAV (±470 KB per klip).
- Add-on diubah → server menyiarkan event SSE ke semua klien instansi dan cache add-on tiap instance API dikosongkan (berlaku seketika tanpa muat ulang).
- Data atasan dibatasi ke stafnya di daftar user, laporan, IDP, sertifikat, dan data belajar.
- Import pengguna menerima `.xlsx` dan `.csv` (reader XLSX minimal + unduh templat); rekap penyelesaian kursus per instansi tersedia sebagai Excel dan PDF di Pusat Laporan.
- `HEAD` `2d060ad`; 17 commit belum di-push sejak `e11ef15`. API `:3024`, frontend `:5173`.
- Jebakan: `pool.execute` untuk INSERT mengembalikan objek hasil dengan `.rows`, bukan array baris — sudah diperbaiki, tapi pola ini gampang terulang.

## Verifikasi menyeluruh (2026-11-26, 18 commit belum di-push)

- Smoke API 7 peran × 156 permintaan: 129 OK, 24 403 (sesuai gerbang peran/add-on), 3 404 dari id uji yang salah. Tidak ada 5xx.
- Dibuka isinya, bukan cuma status: laporan individu JSON+PDF, rekap kursus JSON/Excel/PDF, templat impor xlsx, PDF sertifikat, kartu asesmen PDF.
- Sertifikat publik: kode asli valid, kode salah 404, format salah 400; cabut → REVOKED, pulihkan → ISSUED.
- SCORM 1.2: paket buatan sendiri diunggah, launch mengembalikan `player_url`, halaman pemutar memuat SCORM API; paket uji dihapus lagi.
- Impor: CSV→xlsx via LibreOffice, parse 3 baris + 2 peringatan NIP terpotong Excel; PDF ditolak 400.
- Toggle add-on: klien SSE menerima event < 1 detik, endpoint add-on 403 saat mati, 200 setelah nyala.
- UI: 84 halaman × 7 peran pada `npm run build` + `vite preview :4173` (Chromium headless via CDP) → 0 error konsol, 0 exception, 0 scroll horizontal.
- Temuan diperbaiki (`4fbc283`): dashboard memanggil `/tenants`, `/audit-logs`, `/pemdi/baselines`, `/users` untuk semua peran sehingga 403 berulang tiap muat; kini dijaga per peran.
- Jebakan uji: aplikasi `HashRouter` → URL harus `#/rute`, dan pindah hash tidak me-reload dokumen; dev server memuat React dari esm.sh sehingga pakai hasil build untuk uji UI.
- Belum teruji: kamera/mikrofon nyata, iPhone, SMTP/WA sungguhan, impor MySQL produksi, uji beban, paket SCORM komersial. Detail di `docs/update.md` §25.
- Alat uji UI ada di skill `pemdilms-dev` (`scripts/ui_smoke.py`).

## Kelengkapan data demo (2026-11-26, 19 commit belum di-push)

- `npm run seed:demo` sekarang juga mengisi: 3 sesi kelas/coaching (online class, 1-on-1, group coaching selesai) + 8 baris peserta, 13 soal bank soal global (TKD/TWK/learning agility/digital mindset/English/kuis, campuran published-draft-retired), 3 paket interaktif (SCORM 1.2, SCORM 2004, xAPI) yang ZIP-nya dibuat di dalam seed, materi penaut di modul 2 Keamanan Siber dan modul 2 Kepemimpinan, RSVP kegiatan, dan 2 pengajuan narasumber (PENDING + APPROVED).
- Unduhan `.ics` kelas sekarang terbukti (sebelumnya 0 sesi): 200 `text/calendar`, waktu UTC sesuai WIB.
- SCORM 1.2 diuji sampai tuntas: commit runtime → `completed`, skor 95, 420 detik, `LearnerProgress` completed; kolom baca-saja (`student_name`) tidak bisa ditimpa klien; token runtime palsu 401.
- xAPI diuji dari halaman kursus peserta, bukan cuma API: SCO mengirim `experienced` saat dibuka lalu `completed`+`passed`; `xapi_statements` terisi, attempt `completed/passed`, durasi tidak terhitung dua kali.
- Jebakan: kurikulum dikunci berurutan (`isItemLocked`), jadi materi interaktif di modul 2 baru bisa diklik setelah materi sebelumnya selesai — seed ikut mengisi progres modul 1–2 Kepemimpinan untuk peserta1 dan peserta2.
- Jebakan uji UI: klik lewat CDP harus `scrollIntoView` dulu dan koordinat dalam viewport, kalau tidak klik mendarat di luar layar tanpa error.
- Seed idempoten: dijalankan dua kali, jumlah baris sama dan `api/uploads/scorm` tetap 3 direktori. Backup DB pra-seed: `~/.hermes/cache/scratch/pemdi_before_seed.dump`.
- `HEAD` `f963b40`. Rincian: `docs/update.md` §26.

## Tema instansi menyeluruh (2026-11-26, 20 commit belum di-push)

- Warna merek instansi kini benar-benar sampai ke antarmuka: `lib/tenantTheme.ts` menurunkan `--tenant-primary`, `-rgb`, `-tint`, `-shade`, `dark` dan menyetel `<meta name="theme-color">` (tag-nya baru ada sekarang, sebelumnya kode meta tidak berefek).
- Gradien tombol (`brand-gradient`, `.btn-brand`), item menu sidebar aktif (`.nav-active`), tab aktif, dan badge breadcrumb semuanya memakai token instansi; sebelumnya gradien ditulis tetap (indigo–sky–emerald) sehingga tema hanya mengubah sebagian.
- Warna terlalu terang digelapkan otomatis sampai kontras teks putih >= 4,5:1 (contoh: `#facc15` → `#80680b`, `#f8fafc` → `#656668`). Ikon menu tetap warna semantik per menu — disengaja.
- Bukti: 8 peran (superadmin, tenant admin terang+gelap, coach, asesor, atasan, auditor, peserta) pada build produksi — menu sidebar 7–26 item, menu aktif benar, nilai `--tenant-primary` = meta = warna instansi. 8 warna diuji lewat `PATCH /v3/tenant/branding`, semua lolos kontras.
- Jebakan uji: `localStorage['pemdilms_session']` harus objek user datar (`{...user, token, tenant, addons}`); menyemai respons mentah `{status, user, token}` bikin `user.role` undefined → sidebar kosong dan badge peran "Pegawai" (bukan bug aplikasi).
- Catatan risiko: Tailwind masih dari `cdn.tailwindcss.com` (peringatan produksi) dan Remotion meminta lisensi komersial (`acknowledgeRemotionLicense`).
- `HEAD` `1c760ce`. Rincian: `docs/update.md` §27.

## Tailwind dibangun sendiri (2026-11-26, 21 commit belum di-push)

- `cdn.tailwindcss.com` dilepas. Konfigurasi CDN dipindah apa adanya ke `tailwind.config.js`, ditambah `postcss.config.js` + `styles/app.css` (base → CSS kustom → utilities) yang diimpor `index.tsx`. `index.html` menyusut 17.012 → 4.446 karakter.
- Alasan: peringatan produksi di konsol, gaya bergantung internet, tidak ada CSS lokal untuk di-cache service worker.
- Pra-cek penting: Tailwind build hanya menghasilkan kelas yang tertulis di sumber — sudah dipastikan tidak ada `bg-${...}`, konkatenasi `'bg-' + warna`, atau `className` dari data API.
- Bukti A/B (kedua versi dibangun dari commit `1c760ce`, 16 rute, 1440×900): beda piksel > 24/255 maksimal 0,01% → tampilan praktis identik. CSS 130.810 byte / 19.539 gzip; 0 permintaan ke CDN Tailwind; peringatan konsol hilang; `npm run dev` tetap normal.
- Masih dari CDN (di luar lingkup): Font Awesome, KaTeX, Ace, highlight.js, Google Fonts. `public/sw.js` (koreksi 29.4: aset ber-hash justru ter-cache saat diminta lewat `cache.put`, hanya precache SHELL yang 4 entri).
- `HEAD` `faa7058`. Rincian: `docs/update.md` §28.

## Audit PRD: perbaikan gelombang pertama (2026-11-26, 22 commit belum di-push)

- Diperbaiki: tombol "Tambah Pelatihan" di dashboard menuju `/courses` yang tidak ada rutenya (halaman Courses dipasang di `/curriculum`) — kini mendarat di "Kelola Course"; `manifest.json` `theme_color` `#4f46e5` → `#1E40AF` (default skema/PRD); 19 gradien merek indigo–sky–emerald di 9 berkas → `bg-brand-gradient`/`nav-active`, plus cincin fokus input dan hover tombol sekunder.
- Bukti: instansi `#c2410c` → CTA `linear-gradient(135deg, rgb(206,103,61), rgb(194,65,12), rgb(165,51,9))`, ikon "Kelola ASN" `rgb(194,65,12)`, FAB bottom nav sama; klik CTA → `#/curriculum`; `tsc` bersih, build 7,56 s. Tangkapan: `~/.hermes/cache/scratch/gradien/`.
- Gradien dekoratif sengaja dibiarkan: tile fitur landing, empat kartu metrik KPI, bar progres video Remotion.
- **Belum selesai (jangan lupa ditagih ke Salman):**
  1. Bottom nav peserta 6 tab saat ADDON_COP + ADDON_AUTO_IDP aktif — PRD §3.1 maksimal 5; perlu keputusan buang tab Profil atau gabung IDP.
  2. Login & landing belum bertema instansi: `applyTenantTheme` hanya dipanggil di `Layout` (`App.tsx:201`) → tetap `#2563eb`.
  3. Aksen biru non-gradien masih banyak (`text-indigo-600` 87, `bg-indigo-50` 110, dst.).
  4. Filter kategori di Pelatihan Saya menampilkan kunci mentah `comp_data_literacy`, dst.
  5. PRD menulis `/api/v1/...` (14 tempat) vs implementasi `/api/v3/...`; PRD menetapkan MySQL 8.0+ vs runtime PostgreSQL.
  6. Manifest hanya satu ikon 512 SVG; instalasi belum diuji di Android.
- `HEAD` `fa5f423`. Rincian: `docs/update.md` §29.

## Audit PRD: tindak lanjut putaran kedua (2026-11-26, 24 commit belum di-push)

- **Bottom nav peserta 5 tab**: NavLink Profil duplikat dihapus; profil tetap lewat avatar top bar. Bukti 390 px: 5 tombol, overflow 0.
- **Login & landing bertema instansi**: endpoint publik `GET /api/v3/public/branding` (tanpa JWT, `?tenant=KODE` opsional, 404 untuk kode tak dikenal, cache 60 s) + `api.getPublicBranding()` + effect di `App.tsx`. Warna tersimpan di `localStorage['pemdilms_tenant_color']` dipakai lebih dulu. Pagar multi-tenant: panggilan dilewati bila ada sesi, supaya instansi default tidak menimpa warna instansi pengguna.
- **418 kelas indigo → token** di 54 berkas (alpha dipertahankan). Token baru `--tenant-primary-soft` (mode gelap) dan `brand.deep` (panel gelap). Sisa indigo hanya `from-/to-/via-` pada gradien dekoratif (tile landing, kartu metrik KPI).
- **Label kategori**: `lib/labels.ts` `humanizeCategory()` dipakai di 7 halaman; filter Pelatihan Saya kini "Literasi Data, Etika AI, …", tanpa `comp_`.
- **PRD diselaraskan**: tech stack PostgreSQL 15+ (adapter `api/lib/db.js`), 14 endpoint `/api/v1/` → `/api/v3/`, DDL §6 dikonversi (21 ENUM → `VARCHAR + CHECK`, 15 AUTO_INCREMENT → IDENTITY, DATETIME → TIMESTAMP, TINYINT(1) → BOOLEAN). Catatan: `schema.sql` MySQL tinggal rujukan historis.
- **PWA**: ikon 192 + 512 PNG (rsvg-convert) selain SVG maskable. Instalasi Android belum diuji.
- Bukti: `tsc` bersih, build 8,06 s, sweep 8 rute peserta (390) + 9 rute admin (1440) tanpa exception / respons ≥ 400, tema `#c2410c` terlihat di login, landing, dashboard terang+gelap, FAB bottom nav. Tangkapan: `~/.hermes/cache/scratch/final/`.
- Sisa yang belum: kartu metrik KPI tetap palet kategorikal (biru/ungu/hijau/amber), instalasi PWA Android, impor data MySQL produksi (masih ditunda).
- `HEAD` `ffd21ae`. Rincian: `docs/update.md` §30.

## Login dengan Google (2026-11-26, commit `1505738`)

- Tombol "Lanjutkan dengan Google" di halaman login memakai Google Identity Services (ID token, tanpa client secret). Backend `POST /api/auth/google` memverifikasi RS256 dengan JWKS resmi (cache 1 jam + refetch saat `kid` berotasi), cek iss/aud/exp/email_verified.
- Akun Google yang belum terdaftar **tidak** dibuatkan akun: API membalas `404 GOOGLE_NOT_REGISTERED` (+email, nama), lalu halaman login pindah ke formulir daftar dengan email & nama terisi. Status unverified/pending/inactive tetap ditolak.
- Client ID dibaca dari `GET /api/v3/public/branding`. Tombol **selalu tampil**; tanpa `GOOGLE_CLIENT_ID` tombol memakai gaya sendiri (logo G SVG) tanpa memuat skrip Google, kliknya menjelaskan cara mengaktifkan, dan endpoint menjawab 503. Commit `8289191`.
- Aktivasi: buat OAuth Client ID (Web application) di Google Cloud Console, isi `GOOGLE_CLIENT_ID` di `api/.env`, daftarkan origin `http://localhost:4173` + domain produksi, restart API.
- Bukti: 7 kasus backend lulus (termasuk aud/iss/tanda tangan palsu/email_verified=false), uji browser membuktikan alur daftar (email terisi, tanpa sesi) dan alur login (sesi + `#/dashboard`). Rincian: `docs/update.md` §31.

## Siap produksi dan hosting sendiri di Kroombox (2026-12-04)

- Audit kesiapan: 26 commit belum di-push; `npm audit` API 13 celah (1 critical, 6 high), frontend 18 (2 critical, 9 high).
- `02869cc` `fix(deps)`: `nodemailer` 8 → 10.6.3, `sharp` 0.34 → 0.35.6, `axios` 1.22, `express` 4.22.3, `@tiptap/*` 2.27.3, `react-router-dom` 6 → 7.18.7; `xlsx`/SheetJS dibuang → `lib/xlsxWriter.ts` (fflate, satu sheet, teks sebagai inline string sehingga formula tidak dieksekusi); `overrides` `readdir-glob.minimatch ^11.0.10`. Sesudah: 0 celah API dan frontend, 27 commit di-push.
- Uji: 46 halaman × 7 peran × desktop+ponsel = 644 kombinasi → 0 error konsol, 0 exception, 0 halaman kosong, 0 scroll horizontal; 64 endpoint × 7 peran 0 respons 5xx. DB demo di-`pg_dump -Fc` sebelum uji tulis lalu `pg_restore` sesudahnya.
- `eb82df2` dua bug: review ujian peserta memakai daftar user khusus staf (judul/kursus/soal kosong); 17 rute staf tidak dijaga `RoleRoute`, `/teaching-team` crash bila URL diketik langsung.
- Hosting sendiri di akun Kroombox `aisemut` (bukan teman pemilik): `https://pemdilms.kii.lat`; frontend `s_1796351693899_lq497`, backend `s_1796351696125_ykcxq` (`api/`, gateway `/api`, port 5106, PM2), DB PostgreSQL `aisem_pemdilms`.
- Panel tidak bisa `git pull` karena repo privat → deploy dari `git archive --format=zip` (30 MB) lewat tool unggah arsip besar; `env_variables` saat deploy tidak terkirim, harus di-set langsung ke site backend.
- Commit khusus hosting: `f84f17e` pemutar SCORM juga di `/api/scorm-play`; `9860a14` `scripts/migrate_v3.js` mencari `schema_pg.sql` di folder `api/`; `557d26f` `TRUST_PROXY` menerima `true`/`false`/angka hop. Rincian `docs/update.md` §34.
- Belum teruji: kamera/mikrofon nyata, iPhone/Android asli, SMTP/WhatsApp nyata, SCORM komersial, uji beban. Akun demo production sama dengan data demo lokal (kredensial tidak disimpan di vault).
