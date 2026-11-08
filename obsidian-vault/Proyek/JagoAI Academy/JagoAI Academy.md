---
project: jagoai
tipe: panduan
status: aktif
tanggal: 2026-10-28
folder: C:\Salman\PROJEK\JagoAISchool
diperiksa: 2026-11-02
---

# JagoAI Academy

Platform kursus dan sertifikasi. Sejak 2026-09-24 tidak ada lagi batasan modul, seluruh modul boleh dikerjakan.

## Lokasi dan jalur

- Kode lokal: `C:\Salman\PROJEK\JagoAISchool`
- Database: PostgreSQL `localhost:5434`, nama database `jago_ai_school`, user `jagoai`
- Live: `academy.jagoai.dev`
- Panel Kroombox: site `jagoai-academy-api`, repo `afdikk/JagoAISchool`

## Cara menjalankan

Pakai `npm run server` (server tunggal, express menyajikan dist dan API). Port 3000, ditetapkan lewat `.env` (`PORT=3000`, `PUBLIC_BASE_URL=http://localhost:3000`) karena `dotenv.config({ override: true })` membuat isi `.env` mengalahkan variabel shell.

Jangan pakai `npm run dev`, karena Vite dan API berebut port yang sama.

## Hal yang sering bikin salah

- `ALLOWED_ORIGINS` diturunkan dari `PUBLIC_BASE_URL`. Kalau port server berbeda dari itu, semua mutasi ber-cookie kena 403 CSRF. Sudah ditambal di `server/config/env.ts`, tapi tetap periksa saat ganti port.
- Upload ke CDN nginx dibatasi 1 MB. Zip lebih besar akan 413 walaupun kode sudah benar.
- Health endpoint adalah `/health`, bukan `/api/health`.

## Paket webinar berbayar

Fitur ini punya gerbang sendiri. Rincian lengkap ada di [[Paket Webinar Berbayar]].

Keadaan 2026-10-30: satu paket bernama "Bootcamp Web: Rancang, Rakit, Rilis" dengan dua pilihan bayar
(15.000 dan 30.000 dengan voucher hosting), sudah live di academy.jagoai.dev, isinya masih DRAFT.

## Cara menguji

- API: `npx tsx scripts/qa-*.ts`
- UI: `node scripts/qa*-ui.ts` (butuh `npm run server` hidup)

## AI pemeriksa tugas (tercatat 2026-11-02)

- Klien AI di `server/lib/ai/client.ts` mendukung jalur Anthropic Messages API
  langsung, commit `13fcfb7`, uji `scripts/qa-anthropic-branch.ts`. Variabel
  lingkungannya bertambah di `.env.example` (nilai tidak dicatat di vault).
- Tambahan lokal 2026-11-02 (belum commit, belum deploy), empat hal:
  1. DOCX/PPTX dibaca lewat `jszip` di `server/lib/ai/evidence.ts`; tugas Word tidak lagi selalu SKIPPED.
  2. `AI_MIN_CONFIDENCE` (default 0,6) di `server/lib/ai/review.ts`: di bawah ambang bot hanya
     menyimpan draf dan menyerahkan tugas ke tentor, status tidak ditulis.
  3. `POST /api/assignment-submissions/:id/ai-review` (klaim atomik, 202, jalan di latar belakang)
     dan tombol "Periksa dengan AI" di kotak masuk penilaian.
  4. Panel admin `src/admin/pages/dashboard/AiReviewPanel.tsx` dengan
     `GET /api/ai-review/stats` dan `POST /api/ai-review/requeue-failed`.
- Dependensi baru: `jszip`. Rincian prosedur di skill `jagoai-school-dev` →
  `references/bot-pemeriksa-tugas.md`.
- Perintah cek: `npm run lint`, lalu `npm run server`. PostgreSQL 5434 harus hidup
  (Docker Desktop mati saat perubahan ini dikerjakan, jadi SQL panel belum diuji ke DB nyata).

## Bagikan artikel & modul ke Instagram (2026-11-02, lokal, belum commit)

- Tombol Bagikan Artikel di `src/learner/pages/articles/ArticleDetail.tsx` dan tombol bagikan di
  `PlayerHeader.tsx` (saat satu modul terbuka) membuka `src/shared/share/ShareCardModal.tsx`.
- Template: Story 1080x1920 dan Feed 1080x1350, tiga gaya: Sorotan (gradien merek), Sampul (foto
  sampul lalu judul), Kutipan (latar terang). Mesin gambar `src/shared/share/renderShareCard.ts`
  memakai kanvas langsung, tanpa dependensi baru.
- Aksi: unduh PNG, Web Share API (Instagram muncul di menu sistem di ponsel), salin caption siap
  tempel. Caption memuat judul, ringkasan, alamat situs, dan tagar.
- Belum ada unggah otomatis ke Instagram dan belum ada URL publik per artikel (aplikasi learner
  berbasis tab), jadi kartu mencetak `academy.jagoai.dev`.
- Verifikasi: `npm run lint` bersih. Uji visual dan ukuran PNG menunggu user (server belum dijalankan
  karena Docker/PostgreSQL 5434 mati saat pengerjaan).
- Prosedur dan jebakan (CORS kanvas, font, aktivasi navigator.share) di skill `jagoai-school-dev` →
  `references/share-card-instagram.md`.

## MCP jamy: artikel & modul (2026-11-02, lokal, belum commit)

- Tool artikel baru di `mcp/tools/article.ts`: `jamy_list_articles`, `jamy_get_article`,
  `jamy_create_article`, `jamy_update_article`, `jamy_set_article_visibility`,
  `jamy_delete_article`.
- Tool modul baru di `mcp/tools/module.ts`: `jamy_get_module`, `jamy_add_module`,
  `jamy_update_module`, `jamy_set_module_content`, `jamy_reorder_modules`.
- `mcp/server.ts` mendaftarkan 38 tool total. `PROPS_MODUL` di `course.ts` diekspor supaya kedua
  tool memakai daftar field yang sama.
- Aturan keselamatan: setiap tool modul membaca `/authoring` lalu mengirim ulang SELURUH modul
  beserta soal dan kriteria. Tanpa itu, PUT kurikulum menghapus modul dan soal yang tidak ikut.
  Tidak ada tool hapus modul karena progres learner akan yatim.
- Kategori artikel divalidasi terhadap 8 kategori resmi (`src/shared/articleCategories.ts`), supaya
  artikel tidak tersimpan dengan kategori yang tidak pernah muncul di filter learner.
- Temuan konfigurasi: `.env` jamy sekarang `PORT=3000`, bentrok dengan Aiones Boards yang sedang
  hidup di port itu. Untuk menguji MCP, set `JAMY_API_BASE=http://localhost:3000` (atau ubah PORT
  jamy) karena klien MCP memakai `http://localhost:$PORT` bila variabel itu kosong.
- Verifikasi yang sudah dilakukan: `npm run lint` bersih dan server MCP berhasil start dengan 38
  tool, semua `inputSchema` object (uji probe stdio tanpa memanggil API). Uji API nyata menunggu
  server jamy + PostgreSQL hidup (`npx tsx scripts/qa-mcp-jamy.ts`).
- Prosedur dan jebakan di skill `jagoai-school-dev` → `references/mcp-jamy.md`.
- Dokumentasi untuk admin ada di panel: menu Operasional → Panduan MCP
  (`src/admin/pages/McpGuide.tsx`). Isinya mulai cepat, contoh konfigurasi client, katalog 38 tool
  dengan pencarian, alur artikel dan modul, aturan aman, serta troubleshooting. Daftar tool statis,
  jadi wajib diperbarui setiap kali tool MCP berubah.

## Animasi Lottie (2026-11-02, lokal, belum commit)

- Komponen bersama `src/shared/ui/LottiePlayer.tsx`: impor dinamis `lottie-react` (build
  `LottieLight`), pause saat keluar layar lewat IntersectionObserver, fallback statis untuk
  `prefers-reduced-motion`, dan fallback ikon bila berkas gagal dimuat.
- Empat contoh animasi di `public/animations/`: `success-check.json` (centang, main sekali),
  `empty-search.json` (kaca pembesar, loop), `empty-wallet.json` (kartu dan koin, loop),
  `login-orbit.json` (inti brand dengan dua orbit berputar, loop 4 dtk). Semua 200x200, berkas
  3-4 KB, dibuat dari shape Lottie langsung, bukan ekspor After Effects.
- Titik pasang: empty state katalog kelas (`Courses.tsx`), riwayat transaksi
  (`TransactionHistory.tsx`), kotak masuk penilaian kosong (`GradingInbox.tsx`), dan halaman login
  (`src/learner/pages/auth/Auth.tsx`, orbit AI di kanan judul, hanya desktop karena kolom form
  menyempit di bawah breakpoint lg, dengan `ignoreReducedMotion`).
- Dependensi baru: `lottie-react` 3.1.2 (membawa `lottie-web`). Renderer SVG murni JavaScript, jadi
  CSP `script-src 'self'` tidak perlu dilonggarkan. Jangan memakai dotLottie atau Rive tanpa
  menambah `wasm-unsafe-eval`.
- Jebakan yang sudah kena: (1) keyframe dengan `e` yang tidak sama dengan `s` berikutnya membuat
  animasi melompat, format modern cukup `{t, s}`. (2) `ks.o`/`ks.r` berupa angka mentah membuat
  layer tidak digambar tanpa error. (3) properti beranimasi yang terbungkus dua kali
  (`{"a":0,"k":{"a":1,...}}`) menghasilkan `matrix(NaN,...)`. Ketiganya lolos dari `isLoaded`
  dan status HTTP 200, jadi verifikasi harus lewat jumlah `<path>` dan `getBBox()`.
- Di mesin user, Windows "Animation effects" mati (`clientAreaAnimation=False`), jadi Chrome
  mengirim `prefers-reduced-motion: reduce` dan animasi diganti fallback. Atas permintaan pemilik
  produk, animasi login memakai `ignoreReducedMotion` sehingga tetap berjalan; komponen memanggil
  `play()` saat `ready` karena lottie-react membatalkan autoplay di bawah reduced motion. Empty
  state lain tetap menghormati setelan pengguna dan menampilkan ikon statis.
- Verifikasi: `npm run lint` bersih dan build sukses. Gerak animasi belum terlihat di mesin ini
  karena setelan sistem di atas (tidak ada pemeriksaan browser sesuai aturan verifikasi).
- Prosedur di skill `jagoai-school-dev` → `references/animations-lottie.md`.

## Animasi panel login (2026-11-02, lokal, belum commit)

- Titik pertama brainstorming dipilih: narasi di panel kiri halaman login, bukan animasi di form.
- Versi ketiga mengganti narasi garis dengan pendekatan atmosferik: tiga aurora blur 26/32/38 dtk,
  grain halus, judul masuk 520 ms, kartu 460 ms stagger total 310 ms, node menyala sekali, angka
  menyusul 500 ms, kartu mengambang 7/9/11/8 dtk, parallax kursor 10-16 px. Garis menggambar diri
  dibuang karena terbaca seperti infografis yang bergerak.
- Semua CSS dan SVG, tanpa Lottie di halaman login. `login-orbit.json` dihapus, `Auth.tsx` tidak
  lagi memuat `LottiePlayer`.
- Animasi sengaja tidak digerbangi `prefers-reduced-motion` karena pemilik produk meminta gerak
  tetap tampil meski animation effects Windows mati.
- Prosedur dan jebakan di skill `jagoai-school-dev` → `references/login-panel-animation.md`.
- Scene orb di Lottie Creator tetap ada di kanvas tapi tidak diekspor dan tidak dipakai.

## Antrean penilaian live (diperiksa 2026-11-03)

- DB live (akun panel 1, site `jagoai-academy-api`) punya 92 kiriman tugas. 9 berstatus
  NEEDS_GRADING, 67 APPROVED, 16 REJECTED.
- Lima kiriman tertua masuk 2026-10-09 dan belum dinilai sampai hari ini (25 hari), semuanya dari
  kelas "Master AI Vibe Coding" (modul `vc_m2_3_tugas` dan `vc_m4_3_tugas`). Empat lain berumur
  6, 6, 5, dan 1 hari, dua di antaranya dari kelas "Vibe Coding: Memanfaatkan AI...".
- Penilaian terakhir di seluruh tabel 2026-10-23 02:05 UTC, dan 65 dari 67 APPROVED dinilai akun
  admin Alex Sterling (id 6). Praktis hanya satu akun yang menilai.
- Pengingat SLA sudah jalan (kolom `slaremindedat` dan `slaescalatedat` terisi 2026-10-30/31) tetapi
  tidak memicu penilaian. Bot pemeriksa AI di live belum dipakai: 1 dari 92 baris punya `aistatus`.
- Kiriman tidak hilang dari kotak masuk: `server/routes/tentor.routes.ts` memfilter `moduleId IS NOT
  NULL`, dan semua 9 baris punya `moduleId`.

### Penilaian yang sudah ditulis (2026-11-03)

- Delapan kiriman dinilai ketat lewat `PUT /api/assignment-submissions/:id` sebagai admin
  (login `ADMIN_EMAIL` di `.env` repo, cookie `jagoai_*`). Semua jadi REJECTED, `revisionCount` 1,
  `reviewedBy` 6, notifikasi in-app 8 baris (channel `both`, jadi email ikut dicoba).
- Rating 3 untuk Abdul Malik, Wahyu Ilahi Syam, Khaerul Nawwaf, Hari Susanto, Cahyani Rezki Utami.
  Rating 2 untuk Muhammad Iqbal Rezky, Bani Putra Bangsawan, Hiro Keelan.
- Satu kriteria lulus di Khaerul (Formula 3K di DESIGN.md), Hari dan Cahyani (repo GitHub aktif),
  dan Hiro (dua versi prompt ada).
- Sisa antrean: HABIBURRAHMAN AR-RASYID (Colab terkunci login Google, isinya tidak terbaca).
- 2026-11-03 13:08: pesan bertarget dikirim ke HABIBURRAHMAN lewat `POST /api/broadcasts`
  (`Specific Users`, channel `Keduanya`, broadcast `1793686082503272`). Isinya dua pilihan, buka akses
  Colab atau tempel naskah di kolom jawaban. Log server: `[EMAIL] Sent "broadcast_standard" to
  544261157@student.smktelkom-mks.sch.id`, notifikasi in-app id 3880.
- 2026-11-03 13:11: HABIBURRAHMAN juga dinilai REJECTED (rating 1, skor 20) dengan alasan yang sama,
  tiga kriteria modul 1791859355519 semuanya gagal karena tautan tidak terbaca. `revisionCount` 1,
  `reviewedBy` 6, email `notif_standard` terkirim 13:11:25. Antrean NEEDS_GRADING sekarang 0.
  Jadi dia menerima dua email, satu pesan panduan dan satu hasil penilaian.


- Skrip sekali pakai: salinan di `hermes/cache/scratch/grading/grade.js` (lokal, tidak di repo).


## Skill terkait

`jagoai-school-dev`, `jagoai-development`, `jagoai-course-authoring`, `jagoai-curriculum-editing`.

## Struktur repo (terverifikasi 2026-10-28)

- 24 modul route ter-mount di `server/index.ts`: auth, authReset, users, courses, tentor, content, community, finance, payments, certificates, certification, challenges, gamification, redemption, events, mentoring, discussion, feedback, criteria, schools, support, learner, learnerProfile, adminLaporan
- 56 berkas `.routes.ts`, sebagian bersarang per subfitur: `courses/jalur`, `courses/kursus`, `courses/taksonomi`, `certificates/sertifikat`, `certifications/pendaftaran`, `mentoring/konsultasi`, `discussion/thread`, `events/admin`
- UI: 24 halaman admin di `src/admin/pages`, 19 folder halaman learner di `src/learner/pages`, aplikasi tentor di `src/tentor/TentorApp.tsx`
- 70 berkas di `scripts/`, termasuk e2e untuk cert, course, event, mentoring, b2b, finance, duitku, dan audit authz
- `src` berisi 356 berkas

## Catatan turunan

- [[Konvensi Dev JagoAI]] aturan kerja, commit, uji, design system
- [[Deploy JagoAI]] rilis lewat pipeline panel, variabel lingkungan, cadangan
- [[Paket Webinar Berbayar]] gerbang bayar learning path dan status pembayaran
- [[Kas Payment Service]] modul payhub: hub Duitku lintas produk JagoAI (arah C0, draf)

## Rive untuk animasi maskot (terkirim ke `origin/main` 3 November 2026, commit `e2f46bc`)

- Dua pendekatan sebelumnya ditolak pemilik produk. Animasi burung hantu wisuda dari LottieFiles
  (Lottie Simple License) sudah direcolor ke token jamy lalu dipasang di panel kiri, lalu dihapus
  karena dinilai jelek. Vektorisasi maskot Canva (vtracer, 5 lapisan warna, Lottie buatan sendiri
  dengan kelopak mata) juga ditolak.
- Keputusan: pindah ke Rive, karena mesh deformation bisa melengkungkan raster. Syaratnya
  `'wasm-unsafe-eval'` di `scriptSrc` `server/index.ts`. Direktif ini hanya membuka kompilasi
  WebAssembly dari origin sendiri, `eval()` JavaScript dan skrip domain luar tetap terblokir.
- Yang di-commit dan push 3 November 2026 (`e2f46bc`, 5 berkas): `@rive-app/canvas-lite` di
  `package.json`, `server/index.ts` (CSP), `src/shared/ui/RiveStage.tsx`, `public/rive/rive.wasm`.
  Halaman uji `public/rive/test.html` sudah dibuang, tidak ikut terkirim. Push yang sama mengantar
  commit lokal tertunda `13fcfb7` (origin sebelumnya di `288a866`).
- Uji nyata: sampel `sample.riv` memuat animasi `idle/curves/bounce` dan state machine `bumpy`
  di bawah CSP baru, kanvas melukis (PNG data URL 18 KB). Halaman login tetap normal, empat kartu
  panel kiri utuh. `npm run lint` dan `npm run build` bersih.
- Belum: berkas `jamy.riv` hasil rig. Langkah berikutnya memakai editor Rive (GUI).
- Detail teknis: skill `jagoai-school-dev` -> `references/rive-setup.md`.

## Langkah berikutnya

- Catatan turunan yang belum dibuat: peta fitur LMS, daftar endpoint API, alur sertifikasi
- Rapikan sisa isu tasks panel yang masih di atas kuota

## Area mitra dinamis (tenant) — 2026-11-05

- Mitra diakses lewat path `/<slug>`, bukan subdomain. Mitra pertama: `telkomdigiup`
  (`/telkomdigiup`, `/telkomdigiup/masuk`). Slug diambil dari URL, identitas dimuat dari DB.
- Tabel `tenants`: `slug`, `name`, `logoUrl`, `accentColor`, `tagline`, `heroTitle`, `heroSubtitle`,
  `status`. Kolom `tenantId` (NULL = umum) ada di `users`, `courses`, `learning_paths`.
- Rute: `/:tenantSlug` (landing mitra satu halaman, `TenantLanding.tsx`), `/:tenantSlug/masuk` (login mitra satu halaman, `TenantLogin.tsx`), `/:tenantSlug/*` (shell
  learner ber-prefix). Slug tak dikenal atau nonaktif -> halaman 404. Rute statis tetap menang.
- Contoh kursus DigiUP sudah masuk aplikasi: `courses.id = digiup_prompt_ai` (tenant `telkomdigiup`,
  publik, gratis, 6 jam). Isinya 3 bab/3 section, 8 sub-materi bertipe `reading` dengan blok JSON
  (text/heading/code/table/list), 3 kuis bab 5 soal, dan 1 post test 8 PG + 2 esai. Sumber isi:
  `contoh_data2.py` + `soal_data.py` di scratch digiup; penyusun SQL: `seed_kursus.py` (idempoten,
  hapus lalu isi ulang course itu).
- Deploy live (2026-11-06): site `s_1786357051300_jagoai` di akun panel Salman (token `KB_KEY`,
  klien standalone di `AI Agent/hermes-knowledge-export/agent-freebuff/mcp`). Build `npm run build`
  di jail OOM pada heap default; wajib `env PATH=... NODE_OPTIONS=--max-old-space-size=3072 npm run build`.
  Urutan yang berhasil: `git_pull_latest(rebuild=false)` → build di jail → `manage_site_process restart`.
- Seed kursus DigiUP ke DB produksi lewat `seed-digiup.cjs` + `seed-digiup.sql` di root site yang
  dijalankan dengan `node` (baca `DATABASE_URL` dari `.env`), bukan `import_database`.
- Ilustrasi modul dibuat di Canva (generate_image, flat vector palet DigiUP) dan disimpan di
  `public/digiup-modul/`: 01-sampul-modul.png (dipakai `courses.thumbnail`), 02/03/04 untuk pembuka
  Bab 1-3 (blok `image` pertama tiap sub-materi awal bab). Media di akun Canva: MAHaDpOqOYk (sampul),
  MAHaDltCjWc, MAHaDshQcJ8, MAHaDhs6pu4.
- Visibilitas menu sidebar peserta DIATUR PER MITRA, di halaman Admin → Mitra (bagian "Menu sidebar
  peserta" pada form mitra). Disimpan sebagai CSV id menu yang dimatikan di kolom `tenants.sidebarhidden`,
  dikirim `GET /api/tenants/:slug` sebagai `sidebarHidden: string[]`, dan disaring di
  `src/learner/components/layout/Sidebar.tsx` (grup kosong ikut hilang). Default semua tampil.
  Jebakan: form admin mengisi ulang dari `GET /api/tenants` (daftar), jadi daftar itu WAJIB ikut
  mengirim `sidebarHidden`; kalau tidak, buka Ubah lalu Simpan menghapus susunan menu yang sudah disetel.
  Shell learner mengambil detail mitra lewat `fetchTenant` di `LearnerApp.tsx` (query `['tenant', slug]`);
  tanpa itu `tenantInfo` hanya berisi slug/nama sesi dan `sidebarHidden` tidak pernah sampai ke Sidebar.
  Daftar id ada di `src/shared/tenant/sidebarMenus.ts` — samakan dengan menu di Sidebar.tsx saat
  menambah menu baru. Kunci global lama `app_settings.learner_sidebar_hidden` tidak dipakai lagi.
- Jebakan: `GET /api/tenants/:slug` wajib mengirim `accentColor` (kunci baris dari pool pg huruf kecil,
  jadi baca `accentColor ?? accentcolor`). Tanpa itu tema mitra kosong dan shell kembali biru default.
- Login umum (`/login`) tidak lagi menampilkan pemilih pintu masuk mitra; pintu mitra hanya lewat
  `/<slug>/masuk` langsung. Data `GET /api/public/tenants` tetap ada untuk kebutuhan lain.
- Area mitra: `tenantThemeVars()` menurunkan token dari gradien landing/login — `--color-brand` =
  aksen 58% + `#7c3aed`, `--color-accent`/`--color-brand-light` = aksen 32% + `#a855f7`, plus
  `--tenant-gradient`. Pembungkus rute memberi latar gradien pudar ke putih, dan pil menu aktif
  sidebar memakai `--tenant-gradient`. Area umum tetap memakai `#071bd4`.
- Tema: `tenantThemeVars()` menulis `--color-brand`, `--color-accent`, `--color-brand-light`, `--color-brand-dark` di
  pembungkus rute, jadi kelas `bg-brand`/`text-brand` ikut warna mitra. Logo: `TenantLogo`
  (mitra x JagoAI) di landing, login, sidebar, header.
- API: `GET /api/public/tenants` (pemilih pintu masuk), `GET /api/tenants/:slug`,
  `GET /api/tenants` (staf), `POST /api/tenants` + `PUT /api/tenants/:slug` (admin),
  `PUT /api/tenants/assign/:jenis/:id` (admin: course/path/user).
- Admin: menu "Mitra" (`src/admin/pages/Tenants.tsx`) mengatur nama, slug, logo, warna aksen,
  tagline, judul/subjudul hero, dan status aktif. Perubahan langsung dipakai area mitra.
- Akun mitra: kolom `users.tenantId` (indeks `idx_users_tenant`). Ditandai admin di layar edit akun
  (pilihan Mitra); tabel pengguna menampilkan badge nama mitra. Login lewat `/<slug>/masuk` (email atau
  Google) otomatis menautkan akun ke mitra itu bila belum punya mitra — slug tidak diumumkan, jadi
  pemegangnya dianggap diundang. Akun yang sudah anggota mitra lain tidak dipindahkan. Login lewat
  `/login` tetap mendarat di area umum dan "kelas saya" ikut memuat kelas mitra yang diikuti.
- Katalog: `?tenant=<slug>` pada `/api/courses`, `/api/users/:id/courses`, `/api/learning-paths`,
  `/api/landing/courses`, `/api/landing/testimonials`.
- Token `--color-accent` (default `#071bd4` = biru jamy) dipakai seluruh shell learner; area mitra menimpanya
  dengan `accentColor` mitra, jadi tab aktif, tombol, dan sorotan ikut tone logo. Sisa hex hanya komentar,
  fallback `PartnerCertificatePage`, dan warna pihak ketiga.
- Rencana: `AI Agent/.hermes/plans/2026-11-06_telkomdigiup-tenant-dinamis.md`.

### Kolom mitra `tenantid` dan editor kursus (2026-11-06, lokal, belum commit)

- Gejala: dropdown "Mitra (tenant)" di editor kursus selalu tampil **Umum** untuk kursus mitra,
  dan menyimpan kursus mitra membuatnya pindah ke umum sehingga hilang dari area mitra.
- Sebab: `ADD COLUMN tenantId` tanpa tanda kutip disimpan Postgres sebagai `tenantid`. Peta
  `server/db/pg/columnCase.generated.ts` belum memuat `tenantid` (belum di-generate ulang sejak
  kolom itu ada), jadi `restoreKeyCase()` tidak mengubahnya dan `row.tenantId` selalu undefined.
  `PUT /api/courses/:id` memakai `curr.tenantId` sebagai cadangan, jadi setiap simpan menulis
  `tenantId = NULL`. Jalur belajar kena hal yang sama di `GET /api/learning-paths`.
- Perbaikan: `npm run gen:column-case` (menambah `tenantid`, `accentcolor`, `sidebarhidden`,
  `registrationcode`, `questionoptions`, `questiontext`, `correcttext`), helper
  `bacaTenantId()`/`tempelTenantId()` di `server/lib/tenant.ts`, normalisasi `tenantId` pada
  respons katalog/detail/POST/PUT kursus dan jalur, dan dropdown editor hanya menawarkan mitra
  aktif (mitra yang sedang terpasang tetap tampil dengan label "nonaktif").
- Keadaan live 2026-11-06 08:30 WIB: DB sudah benar (`courses.tenantid = 'telkomdigiup'`,
  `publicStatus` true), `/api/courses?tenant=telkomdigiup` dan `/api/users/6/courses?tenant=...`
  mengembalikan kursus itu. Perbaikan ini menutup jalur yang menghapusnya lagi saat disimpan.
- Verifikasi: `npm run lint` dan `npm run build` bersih. Deploy 2026-11-06 09:0x WIB (commit
  `d685b2c`): `git_pull_latest`, build `NODE_OPTIONS=--max-old-space-size=3072`, restart PM2.
  Bukti live: `/health` ok, `/api/courses?tenant=telkomdigiup` mengirim `tenantId: "telkomdigiup"`.
  Uji UI menunggu user.
- Catatan DB produksi: ada baris `tenants` bernama `digiup` (INACTIVE) sisa seed, berdampingan
  dengan `telkomdigiup` (ACTIVE). Belum dihapus.

## Sertifikat mitra: logo DigiUP menggantikan Yayasan, TPCC, dan logo dekat tanda tangan (2026-11-06, live)

- Latar sertifikat adalah PNG 3413x2630 yang ditanam sebagai base64 di `CERTIFICATE_TEMPLATE_HTML`
  (`src/utils/certificateTemplate.ts`), bukan alamat gambar yang dirujuk. Berkas
  `public/assets/template-sertifikat.png` hanya sumber, isinya nyaris identik tapi tidak dibaca saat render.
- Logo Yayasan Pendidikan Telkom dan Telkom Prima Cipta Certifia di kanan atas diputihkan (kotak 2712-3318 x
  45-248), diganti satu logo DigiUP 330 px di tengahnya. Kedua berkas logo mitra yang ada (`digiup-logo.png`,
  `telkomdigiup-logo.png`) isinya identik.
- Logo JagoAI di dekat tanda tangan dihapus (piksel berwarna diputihkan, goresan hitam dipertahankan), diganti
  logo DigiUP 334 px alfa 0.45 yang tidak menimpa piksel gelap, jadi tanda tangan tetap utuh dan logo terlihat
  agak transparan seperti sebelumnya.
- `public/assets/template-sertifikat.png` ikut ditimpa versi baru supaya sumber dan base64 tidak berbeda.
- Label "Diselenggarakan bersama" dihapus dari `sisipkanLogoMitra()` (`server/lib/certificates.ts`), nama mitra
  tetap tampil di bawah logonya di kanan bawah.
- Baris `certificate_templates` di DB disegarkan otomatis saat boot oleh `server/db/init/certTemplates.ts`
  kalau isinya masih sama dengan sidik jari terakhir di `app_settings`. Kalau admin pernah menyunting baris itu,
  sinkronisasi dilewati dan templat harus di-reseed manual.
- Rencana: `AI Agent/.hermes/plans/2026-11-06_085000-sertifikat-mitra-digiup.md`.
- Deploy 2026-11-06 09:0x WIB (commit `00db499`): pull, build `NODE_OPTIONS=--max-old-space-size=3072`,
  restart PM2. Bukti: `/health` ok, asset `index-DaycvT3a.js`, dan baris `certificate_templates`
  (`certtpl_default`) tersegarkan saat boot (`createdat` 2026-11-06T02:01:05Z, html 616.685 karakter).

## Template modul kerja sama DigiUP (2026-11-05)

- Berkas di `C:\Salman\Kerjasama DigiUP\`: `Template Pengisian Modul - Kerja Sama JagoAI x DigiUP v4.docx`
  (13 halaman, versi yang disunting sendiri oleh pemilik produk), `Contoh Modul - Cara Prompt ke AI dengan
  Baik dan Benar.docx` (22 halaman, template v4 yang sudah diisi), dan PDF hasil ekspornya.
- Contoh dibuat dengan **mengisi langsung template v4**, bukan menyusun dokumen baru: seluruh tabel template
  dipakai apa adanya, blok C diduplikasi delapan kali, blok D tiga kali, dan halaman petunjuk pengisian
  dihapus karena itu instruksi untuk pengisi. Isian: 3 bab, 8 sub-materi (1.1 dan 2.2 Video), 3 kuis lima
  soal, post test 8 pilihan ganda dan 2 esai, pemateri Salman Ridhwan Qomarudin.
- Versi lanjutan 5 November: isi diperdalam menjadi 25 halaman dan 8.345 kata. Setiap sub-materi memuat naskah
  berbagian (subjudul, daftar bernomor, daftar butir, blok kode, tabel perbandingan bersarang di dalam sel,
  dan rujukan nyata pada bab 1), kolom Ikon dihapus dari semua tabel materi yang dicakup, dan halaman tidak
  lagi menyisakan ruang kosong.
- Lebar tabel: tabel bersarang diatur `tblW` dxa sebesar lebar sel induk dikurangi padding, layout fixed,
  grid dihitung proporsional dari panjang teks, dan semua tabel luar diskalakan ke 9.354 twips (16,5 cm).
  Tanpa ini tabel bersarang meluber melewati tepi kanan dan terpotong saat diekspor ke PDF.
- Generator: `contoh_data2.py` (isi contoh) + `soal_data.py` (15 soal kuis + 8 pilihan ganda + 2 esai) +
  `isi_template.py` (membuka docx template, mengisi sel, menduplikasi blok, menyimpan, lalu diekspor ke PDF
  lewat Word COM `ExportAsFixedFormat`).
- Revisi 5 November: contoh memakai tipe campuran (1.1 dan 2.2 Video, sisanya Dokumen/Teks), kolom
  ilustrasi dihapus dari B2, baris preview gratis dan media utama dihapus dari tabel meta sub-materi,
  kepala kolom "Urutan" diganti "No" karena huruf terakhir pecah ke baris bawah, dan kolom pertama tabel
  perbandingan dua perintah dilebarkan menjadi 44 mm.
- Disusun mengikuti `Proposal Telkom DigiUp.pdf` (11 halaman, paket Rp8.266.000): layanan 1 upload materi,
  perapihan konten, dan gambar pendukung termasuk **kuis singkat di setiap modul**; layanan 2 panduan dan
  templat konten; layanan 3 helpdesk; layanan 4 report aktivitas termasuk **asesmen akhir yang dinilai tim
  JagoAI**. Karena itu template punya kuis per bab (bagian D) dan post test akhir dengan esai (bagian E),
  bukan hanya satu kuis di akhir kursus.
- Struktur jamy (terverifikasi dari `ModuleItemForm.tsx`, `CourseEditor.tsx`, `learning_path_courses`):
  satu **kursus** berisi beberapa **Bab Utama** (`course_sections`), satu bab berisi beberapa **Sub-materi**
  (`course_modules`, tipe Video / Dokumen-Teks / Kuis / Tugas / Ujian Akhir). Learning path adalah paket
  lintas kursus, bukan satuan isian pemateri.
- Bagian template: A Informasi Kursus, B Susunan, C Rincian Sub-materi (termasuk tabel **ilustrasi yang
  dibuat tim JagoAI**), D Kuis Modul, E Post Test. Tidak ada referensi dan checklist tanda tangan.
- Pembagian kerja ditulis di petunjuk: pemateri mengisi isi, soal, dan usulan ilustrasi; tim JagoAI
  merapikan konten, membuat gambar atau infografis, mengunggah, memasang kuis, dan menyusun laporan.
  Hak cipta materi tetap milik DigiUP atau pemilik aslinya.
- Logo DigiUP dari `C:\Users\USER\Downloads\WhatsApp Image 2026-11-04 at 09.32.09.jpeg`, latar hitamnya
  dibuat transparan dengan PIL lalu dipotong tepinya; logo JagoAI dari `public/logo-academy.png`. Keduanya
  di `scratch/digiup/logos/`.
- Generator: `build_template3.py` (docx), `c4_kerangka.py` + `c4_bab1/2/3.py` + `c4_asesmen.py` +
  `c4_util.py` + `pdf_lib2.py` (PDF).
- Jebakan: Word yang membuka berkas mengunci target sehingga `shutil.copyfile` gagal, hasil ditulis ke
  `out_template3.docx` lalu ke nama v3. `set_y(-N)` untuk catatan kaki sampul bisa menimpa tabel.
  `multi_cell` fpdf2 default justify sehingga sel tabel perlu `align="L"`. Kolom tabel di bawah 14 mm
  membuat label pendek seperti "Bab" pecah satu huruf per baris.

### Template v5 dan v6 (2026-11-06)

- v4 dipangkas jadi **v5**: tabel identitas sampul tinggal dua baris (`Nama pemateri`, `Jumlah bab`), bagian A Informasi Kursus, B Susunan, D Kuis, dan E Post Test dihapus, blok C yang berbentuk tabel diganti narasi per bab dengan label `Judul`, `Tipe`, `Media utama`, `Naskah materi`, `Catatan untuk tim JagoAI`. Hasil `Template Pengisian Modul - Kerja Sama JagoAI x DigiUP v5.docx/.pdf`, 2 halaman 468 kata.
- Contoh v5 sempat dibuat dua kali: versi gaya modul praktikum PABW (`Contoh Modul Terisi v5 - Laravel Eloquent ORM dan Blade.docx`, 7 kartu semua tipe, 8 halaman 2.274 kata) lalu diganti versi kursus nyata `Contoh Modul Terisi v5 - Cara Prompt ke AI dengan Baik dan Benar.docx` (13 bab mengikuti `modulesList` live, 22 halaman 7.144 kata).
- **v6: satu bab = tiga isian** — `Judul materi`, `Isi`, `Gambar cover materi`. Kolom Tipe, Media utama, dan Catatan untuk tim JagoAI dihapus atas permintaan pemilik. `Template ... v6.docx/.pdf` 2 halaman 390 kata; `Contoh Modul Terisi v6 - Cara Prompt ke AI dengan Baik dan Benar.docx/.pdf` 25 halaman 7.006 kata, 12 bab (8 materi, 3 kuis, 1 post test), DOCX 3,1 MB.
- Gambar cover memakai berkas yang sudah ada di `C:\Salman\PROJEK\JagoAISchool\public\digiup-modul\` (`02-bab1-dasar-prompt.png`, `03-bab2-pola-pekerjaan.png`, `04-bab3-mutu-etika.png`, 1680x944), ditempel 14,4 cm di contoh dan 6,6 cm di template. `python-docx` men-dedup gambar identik, jadi 12 penempelan tiga gambar tetap tiga gambar di paket.
- Generator: `cache\scratch\digiup-v5\` (`v5_build.py`, `build_v5b.py`, `v5_example_pabw.py`, `export3.ps1`) dan `cache\scratch\digiup-v6\` (`build_v6.py`, `build_example_v6.py`, `export6b.ps1`); ekspor PDF lewat Word COM `ExportAsFixedFormat`.
- Jumlah modul live berubah 13 → 12 pada hari yang sama (modul "Sub-materi 5" dihapus), jadi bab Tugas hilang dari contoh v6. Skill `digiup-modul-docx` sekarang mewajibkan hitung ulang komposisi tipe dari `modulesList` setiap menyusun contoh.
- Label sampul "Jumlah bab dalam kursus" diganti "Jumlah bab dalam modul"; nama pemateri cukup "Salman Ridhwan Qomarudin" tanpa gelar dan jabatan.

## Course backend webinar Kroombox (2026-11-06, lokal, DRAFT)

Course kedua di area umum, lanjutan dari course frontend. Sumber isi: deck
`C:\Users\USER\Downloads\Modul Backend Webinar Kroombox.pdf` (20 bagian, pemateri
Andi Ahmad Nurmadani) berjudul "From Idea to Live Web Application with AI Coding Agents".

- Judul: `Bangun Backend KasirKu dengan Express, MySQL, dan AI Agent`. Id
  `1793979021726001`, FREE, PUBLIC, `enforceSequential` menyala, durasi 9 Jam,
  `publicStatus` false (DRAFT), mentor `Andi Ahmad Nurmadani`.
- **26 modul** dalam 7 bab: Bab 1 dari tampilan ke data (4), Bab 2 API dan keamanan dasar (4),
  Bab 3 AI coding agent (4), Bab 4 MySQL dari nol (4), Bab 5 menyambungkan Express ke
  MySQL dan React (5, termasuk modul tugas), Bab 6 rilis ke Kroombox (4),
  Bab 7 asesmen akhir (1 `final_exam`). Total 43 soal pilihan ganda, tiap kuis 100 poin.
- **Modul tugas dibuat bertipe `reading`, bukan `assignment`.** `ContentPane.tsx` hanya
  merender blok materi untuk `reading` dan `video`, sedangkan `assignment` cuma menampilkan
  formulir kirim. Kalau naskah tugas dan rubrik ditaruh di `blocks` pada modul `assignment`,
  isinya tidak pernah terlihat peserta. Ini juga berlaku untuk course versi 36 modul
  sebelumnya, jadi sekaligus diperbaiki.
- Naskah aslinya **36 bagian** (13.532 kata, rata-rata 376 kata per bagian), lalu digabung
  jadi 26 modul oleh `scripts/data/webinar-backend/susunan.ts`. Tidak ada kalimat yang
  dibuang: 10 pasangan bagian yang masih satu topik disatukan blok demi blok, durasi
  dijumlah, topik diambil dua dari tiap bagian. Rata-rata jadi 520 kata per modul.
  Alasan penggabungan: satu sesi webinar tidak perlu 36 kali klik, dan pemeriksaan
  tumpang tindih lima kata antar bagian menunjukkan tidak ada paragraf berulang
  (tertinggi 5,5 persen, itu pun cuma boilerplate kode `pool.query`).
- Naskah per bab di `scripts/data/webinar-backend/` (`bab1..bab6`, `quiz`, `_blok.ts`),
  meta di `scripts/data/webinar-backend-course.ts`. Penyusun
  `scripts/buat-draf-webinar-backend.ts`, pemeriksa isi `scripts/cek-course-backend.ts`.
- Terdaftar di paket `Bootcamp Web: Rancang, Rakit, Rilis` (`1793361400448002`,
  15.000 / 30.000 dengan voucher hosting Kroombox) pada `orderIndex` 1, setelah course
  frontend. Skrip paket menggabung daftar course lama sebelum PUT, karena route itu
  mengganti seluruh isi `learning_path_courses`.
- Isi mengikuti slide, ditambah dua hal yang tidak ada di slide tetapi dibutuhkan
  rangkaiannya: modul debugging bersama AI (bagian "Debugging" slide dijadikan modul
  utuh) dan Bab 6 deploy ke panel Kroombox, karena judul deck menjanjikan aplikasi live
  dan paketnya menjual voucher hosting.
- Jebakan yang ditemui: `courses` di PostgreSQL memakai nama kolom huruf kecil semua
  (`publicstatus`, `mentorname`), dan tabel `courses` tidak punya `createdat`.
  `server/config/env.ts` memanggil `dotenv.config({ override: true })`, jadi `PORT=3005`
  dari shell diabaikan dan `.env` harus diubah sementara. Port 3000 dipakai server
  aiones-boards, sehingga jamy dijalankan di 3005 lalu `.env` dikembalikan ke 3000.
  PostgreSQL hidup lewat Docker Desktop, container `jagoai_postgres` (`127.0.0.1:5434`).
- **Thumbnail** dibuat `scripts/buat-cover-course-backend.py` (PIL, bukan model gambar):
  `public/covers/backend-kasirku.png` 1200x1200 plus versi lebar 1280x720. Kotak dipilih
  karena kartu katalog memakai `aspect-square` + `object-cover` dan kolom gambar di halaman
  detail nyaris kotak, jadi 16:9 akan terpotong tengah. Dipasang ke `courses.thumbnail`
  sebagai `/covers/backend-kasirku.png` lewat `courseMeta.thumbnail` (seeder ikut mengirim).
  Jebakan: `ImageDraw` di atas gambar RGBA menimpa piksel, bukan membaurkan alpha, sehingga
  label berisi alpha rendah tercetak putih padat dan teksnya hilang. Gambar setengah
  transparan harus digambar di lapisan terpisah lalu `alpha_composite`.
  Course frontend (`1793356534060001`) masih kosong thumbnailnya.
- Verifikasi yang sudah dilakukan: `npx tsx scripts/cek-course-backend.ts` lulus semua
  (tag HTML seimbang, id modul unik, poin tiap kuis 100, answerIndex dalam jangkauan),
  `jsonb_array_length` 2..19 blok per modul, `sequence` 0..25 tanpa lompat dan tanpa
  kembar, tujuh section tanpa section kosong, 43 soal punya kunci, tidak ada soal yatim
  setelah penyusunan ulang (modul lama `wb_m27..wb_m36` terhapus oleh UPSERT).
- Rencana: `AI Agent/.hermes/plans/2026-11-06_213600-course-2-backend-deploy-jamy.md`.

## Catatan lengkap dari AGENTS.md (dipindah 2026-10-28)

Bagian ini berasal dari AGENTS.md sebelum dipindahkan, disimpan apa adanya supaya tidak ada detail yang hilang. Rapikan menjadi bagian bertopik saat catatan ini dirawat berikutnya.

`PROJEK/`: `JagoAISchool` — **REBRAND (2026-09-17): sekarang bernama JagoAI Academy, panggilan "jamy"** (folder `C:\Salman\PROJEK\JagoAISchool`, DB `jago_ai_school`). **SCOPE (update 2026-09-24): TIDAK ADA LAGI BATASAN MODUL** — sebelumnya hanya Event & Sertifikasi, sekarang seluruh modul boleh dikerjakan (LMS/Course, Auth, User Management, Komunitas); tanggung jawab penuh ada di user. **Mode run**: server tunggal (express serve dist + API) via `npm run server`. **UPDATE 2026-09-19**: `.env` sekarang `PORT=3000` (default kode juga 3000) & DB-nya **PostgreSQL** `localhost:5434` (user `jagoai`), bukan MySQL. JANGAN pakai `npm run dev` (Vite + API rebutan port). **Gotcha**: `ALLOWED_ORIGINS` diturunkan dari `PUBLIC_BASE_URL` — kalau port server ≠ `PUBLIC_BASE_URL`, semua mutasi ber-cookie dari browser kena 403 CSRF (sudah ditambal: port server sendiri didaftarkan di `server/config/env.ts`). Uji runtime: `npx tsx scripts/qa-*.ts` (API) & `scripts/qa*-ui.ts` (browser/puppeteer, butuh `npm run server` hidup). **PAKET WEBINAR BERBAYAR (2026-10-20, lokal, belum commit/deploy)**: harga di `learning_paths.price/priceType` (course anggota tetap FREE), status bayar `learning_path_enrollments.paymentStatus` PENDING/REVIEW/PAID/REJECTED, gerbang tunggal `server/lib/pathPaymentGate.ts` di 4 pintu (katalog, detail, enroll course 402, enroll path paymentRequired). UI: panel unggah bukti inline di detail jalur, chip harga di katalog, field Tipe Paket+Harga di editor admin, tab "Verifikasi Pembayaran" di halaman Learning Paths admin. Rekaman event punya gerbang sendiri (`RECORDING_ACCESS = PAID/COMPLETED`). Uji: `node scripts/tmp-qa-paket-webinar.cjs` (15 cek, butuh server+PG 5434). Detail: skill `jagoai-development` → `references/paid-webinar-package.md`.
