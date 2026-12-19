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
- Verifikasi 2026-12-09: CDN menerima 1,1 MB, tetapi API Jamy masih membatasi unggahan media dan submission 1 MB. Jalur publik dan privat sudah diuji langsung di produksi. Lihat [[Verifikasi CDN Produksi 2026-12-09]].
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

### Panduan MCP menyebut endpoint (2026-12-02, live `12ecd0c9`)

- MCP jamy **stdio-only**: tidak ada URL/endpoint HTTP. Klien menjalankan `npx tsx mcp/server.ts` di
  mesin sendiri lalu bicara JSON-RPC ke REST API (`JAMY_API_BASE`). `POST /mcp`, `GET /api/mcp`,
  `/mcp/sse`, `/api/mcp/messages`, `/sse` memang 404 — itu jawaban benar, bukan deploy gagal.
- Panduan sekarang punya blok Transport / Alamat MCP (tidak ada URL) / Alamat API / Autentikasi, dan
  bagian "Menguji tanpa salah alamat": yang bisa diuji `GET /api/mcp-keys/whoami` (200 = kunci sah,
  401 = kunci tidak ada di DB instance itu), `GET /api/courses`, `GET /api/articles`; yang tidak ada
  ditulis eksplisit di kartu merah.
- Katalog 38 tool menyebut rute REST tiap tool (20 rute berbeda, mis. `jamy_update_module` →
  `PUT /api/courses/:id`, `jamy_set_cert_questions` → `PUT /api/cert-programs/:id/questions`).
  `src/admin/pages/mcp/dataTool.test.ts` (4 tes) mewajibkan setiap rute yang didokumentasikan benar-benar
  dipanggil di `mcp/tools/*.ts`, jadi rute karangan menggagalkan tes.
- Kunci MCP di-resolve jadi baris `users` pemiliknya (hak akses = hak akun itu, bukan baca saja) dan
  disimpan sebagai SHA-256 di DB masing-masing instance — kunci lokal tidak berlaku di produksi.
- Uji protokol: `npx tsx scripts/qa-mcp-jamy.ts` — 13 lulus, 0 gagal, 38 tool, guardrail (path non-`/api/`,
  DELETE tanpa `confirmHapus`, tool asing, judul kosong) menolak. Jebakan: `JAMY_API_BASE` di `.env`
  menunjuk `http://localhost:3006` yang tidak ada server; arahkan ke `:3000` sebelum menguji.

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


### Antrean 2026-11-08

- Hanya 1 baris `NEEDS_GRADING`: BANI PUTRA BANGSAWAN (`e2d84e37f9e8e46b`), kelas "Master AI Vibe Coding", modul `vc_m2_3_tugas`, dikirim 7 Nov 11.40, `revisionCount` 1; sisa 67 APPROVED dan 24 REJECTED
- Sebab bot tidak pernah memeriksa: log boot menulis "Bot pemeriksa tugas aktif (tunda 5 menit, model belum diset)"; `AI_MODEL`, `AI_API_KEY`, `AI_BASE_URL` kosong di `.env` produksi → `readAiConfig()` null → `runAiReviewTick()` tidak mengklaim satu baris pun (`aistatus = PENDING`, `aiattempts = 0`, `aierror = null`). Baris seperti ini **bukan** kegagalan model
- Dinilai manual: APPROVED skor 80 rating 4 oleh admin id 6, `submission_criteria_results` 4 baris, feedback 1.071 karakter, notifikasi in-app + email `notif_standard`, `user_course_progress.completed = true`; sertifikat belum terbit karena kelas 15 modul baru 6 selesai
- Selama konfigurasi AI produksi kosong, setiap kiriman baru akan menggantung tanpa batas

- Skrip sekali pakai: salinan di `hermes/cache/scratch/grading/grade.js` (lokal, tidak di repo).

### Antrean dan penilaian 2026-11-16

- Total 106 kiriman sebelum dinilai: 89 APPROVED, 11 REJECTED, 6 `NEEDS_GRADING`. Penilaian manusia terakhir 2026-11-13 16:31 UTC, jadi keenam antrean memang baru.
- Keenamnya di kelas "Taktik Eksekusi Digital Marketing (Telkom DigiUp for 3T)" (`1794238064127036`), modul `dmo_d3_sub` (Eksekusi Konten Promosi) lima orang dan `dmo_d2_sub` (Perencanaan Konten) satu orang. Kelima kiriman `dmo_d3_sub` hanya berisi poster dan video, tanpa lembar storyboard dokumen dan tanpa jawaban nomor 4 dan 5, dan tidak satu pun poster berukuran 1:1 (1587x2245, 1080x1350).
- Dua peserta (SALMII AULIA dan YAHYA SIBA M.) mengirim tautan folder Drive yang sama, dan video 28 detik SALMII AULIA byte identik dengan video FAJAR MAULANA ILHAM (`sha256 edd9750f...`).
- AHMAD DAISSOFA (berkas tunggal) dan Ulfa Cahyani (folder) tautannya privat, `uc?export=download` dibalas halaman login Google dan folder dibalas 401, jadi tidak ada isi yang bisa diperiksa.
- Kedua modul tidak punya satu baris `assignment_criteria`, jadi status selalu turun APPROVED dan `results: []` sudah cukup. Rubrik hanya hidup sebagai tabel di `course_modules.content`.
- Ditulis lewat `PUT /api/assignment-submissions/:id` memakai skrip skill `jagoai-production-ops` (`scripts/nilai-kiriman.js --apply`), admin id 6: 3 peserta skor 60 (rating 3), 2 peserta skor 20 (rating 1, tautan tidak terbaca), total 95 APPROVED dan 0 `NEEDS_GRADING` sesudahnya. 12 baris `notifications` (2 per peserta) dan 6 email `notif_standard` cocok dengan jumlah peserta.
- Konfigurasi AI bot masih kosong seperti temuan 2026-11-03 dan 2026-11-08. Selama `AI_BASE_URL`, `AI_API_KEY`, `AI_MODEL` belum diisi, kiriman baru tetap menggantung dan harus dinilai manual.

#### Antrean kedua hari yang sama (4 kiriman, 06.24 UTC)

- Ulfa Cahyani mengirim ulang `dmo_d3_sub` dengan folder baru `11P1NAHDEgN6cbqJcEpmCchpDrZA_8jmQ`, tetap privat (browser diarahkan ke `accounts.google.com`). Approve skor 20.
- SITI NABILA dan MILA PEBIYANTI, `dmo_d2_sub`, folder `1ee1SIXDxhPiZe1uBhJRkNIRZOylWzxvX` dan `1kRAn4fs-2vobqQf3yJViMVy30dkne5EB`, keduanya privat. Approve skor 20.
- Amirudin (`c290944d64d422b2`), kelas Vibe Coding `1791529142332286`, modul `1791859355519` "Eksperimen Prompt Buruk vs Baik!", hanya melampirkan `profil-saya.html.zip` berisi halaman profil Tailwind. Modulnya justru meminta empat jawaban teks (prompt minim konteks, ringkasan respons, prompt 4 unsur, analisis perbedaan) dan menyebut HTML tidak perlu. Kolom `notes` kosong. Skor 40.
- Modul itu satu-satunya dari empat kiriman yang punya `assignment_criteria` (3 wajib). `deriveStatus` di `server/lib/submissionReview.ts` menurunkan status dari kriteria wajib, jadi APPROVED mustahil dicapai tanpa menandai ketiganya lulus. Ketiganya ditandai lulus sesuai kebijakan meluluskan semua, dengan `note` per kriteria yang menyebut buktinya tidak ada. Perlu keputusan pemilik: kiriman seperti ini normalnya REJECTED.
- Sesudahnya 99 APPROVED, 11 REJECTED, 0 `NEEDS_GRADING` dari 110 kiriman. 8 baris `notifications`, 4 email `notif_standard` 13.24 WIB. Belum ada sertifikat terbit, Ulfa 28 dari 29 modul dan Amirudin 6 dari 8.

## Tombol tujuan di notifikasi admin (2026-11-16, lokal, belum commit)

- Branch `feat/notifikasi-tombol-tujuan`, belum di-push, belum di-deploy, karena jamy sedang dipakai.
- Panel admin tidak punya URL per halaman, navigasi lewat state `activeTab` di `src/admin/AdminApp.tsx`. Karena itu tombol tujuan cukup menyebut id tab dari `src/admin/components/layout/Sidebar.tsx`, bukan path.
- Berkas baru `src/admin/lib/tujuanNotifikasi.ts`: peta `TAB_TUJUAN` dari tipe notifikasi ke id tab, plus `tujuanNotifikasi(notif)` yang mengembalikan null untuk tipe tak dikenal supaya tombol tidak muncul daripada mendarat di halaman salah.
- `src/admin/pages/Notifications.tsx` menerima prop `setActiveTab`, menampilkan tombol "Buka" (ikon `open_in_new`) pada baris yang punya tujuan, klik menandai dibaca lalu pindah menu. `AdminApp.tsx` mengirim `setActiveTab`.
- Kunci terjemahan `notifications.page.openPage` ditambah di `src/locales/id/admin.json` dan `src/locales/en/admin.json`.
- Tanpa perubahan backend dan tanpa migrasi: kolom `notifications.type` dan `payload` sudah ada. Feed admin adalah baris `userId` NULL dengan `audience = 'admin'`, di produksi baru berisi `account_registration` (205 baris, payload `{userId}`) dan `account_data_request` (6 baris).
- `npx tsc --noEmit` lolos, `npm run build` lolos 31 detik, berkas `dist/assets/AdminApp-*.js` memuat `open_in_new`, `openPage`, dan `broadcast_general`, jadi kode benar-benar masuk bundel.
- Fase 2 yang belum dikerjakan: deep link ke detail pengguna memakai `payload.userId` (perlu prop `fokusUserId` di `UserManagement.tsx`).
- Dropdown lonceng di navbar (`src/admin/components/layout/Header.tsx`) ikut diubah. Tiap baris berupa satu elemen `<button>` utuh, jadi tombol tujuan tidak boleh `<button>` di dalamnya: penandanya chip "Buka halaman" (ikon `open_in_new`), dan klik di mana pun pada baris memanggil `setActiveTab` ke menu tujuan sebelum menandai dibaca. Notifikasi yang sudah dibaca tetap bisa mengantar, karena perpindahan dijalankan sebelum `if (notification.isRead) return`.
- Kunci terjemahan `common:nav.openNotifTarget` ditambah di `src/locales/id/common.json` dan `en/common.json`.
- Gotcha: `Header.tsx` berada di `src/admin/components/layout/`, jadi impornya `../../lib/tujuanNotifikasi` (bukan `../lib`). Versi `../lib` bikin `tsc` gagal TS2307 dan build rollup berhenti.
- Kartu "SLA Penilaian Tugas" (`src/admin/pages/dashboard/GradingSlaCard.tsx`) sekarang menampilkan **nama peserta** yang belum dinilai, bukan cuma angka per kelas. `GET /api/admin/grading-sla` ditambah `pendingItems` (id, nama, modul, kelas, waktu kirim, jam menunggu, penanda lewat SLA) hasil satu query gabungan `assignment_submissions` + `course_modules` + `courses` untuk baris `NEEDS_GRADING`, urut paling lama. Daftar yang sama menempel di tiap baris kelas.
- Tiap peserta punya tombol "Nilai" yang memanggil `onOpenGradebook()`. Daftar Nilai belum punya deep link per kelas atau per kiriman, jadi tombol membuka halaman lalu admin memilih kirimannya. Kalau mau langsung ke kiriman tertentu, perlu prop fokus di `Gradebook.tsx`/`GradingInbox`.
- Bukti lokal: login admin lalu `GET /api/admin/grading-sla?days=90` membalas 200, `totals.pending` 8 dan `pendingItems` 8 baris dengan kunci `id, studentName, moduleTitle, courseTitle, submittedAt, hoursWaiting, overSla`. Data lokal masih akun uji (Budi Santoso, Tester Wizard), bukan peserta asli.
- Kunci terjemahan baru `gradingSla.pendingPeopleTitle`, `pendingPeopleCount`, `pendingPeopleEmpty`, `pendingPeopleMore`, `gradeNow`, `noStudent` di `id/admin.json` dan `en/admin.json`.
- Tambahan 2026-11-16: setiap baris kelas di tabel SLA bisa diklik untuk membuka nama pesertanya langsung di bawah baris itu (state `terbukaUntuk`, ikon `expand_more`/`expand_less`, `colSpan` 6). Panel ringkas di atas tabel DIHAPUS atas permintaan pemilik, jadi nama hanya tampil di dalam tabel per kelas. Kunci `gradingSla.pendingNamesHint` ditambah, kunci `pendingPeople*` dibiarkan ada tapi tidak dipakai lagi.
- Gotcha verifikasi: `index.html` tidak menyebut nama chunk `AdminApp-*.js`; namanya baru muncul di dalam `assets/index-*.js`. Untuk membuktikan bundel yang tayang, ambil nama chunk dari berkas index itu lebih dulu, baru `curl /assets/<chunk>`, jangan menebak dari `dist/assets`.

## Gradebook: antrean kuis dan antrean tugas (2026-11-16)

- Keluhan "ANTREAN PENILAIAN 0 PENDING padahal ada 8 kiriman" bukan bug data: `GET /api/grades` hanya membaca `quiz_attempts`, sedangkan kiriman tugas ada di `assignment_submissions` dan dibaca GradingInbox dari `GET /api/tentor/assignment-submissions?sort=oldest`.
- Perbaikan di `src/admin/pages/Gradebook.tsx`: query tambahan dengan key `['grading-inbox','admin']` (sama dengan GradingInbox, jadi berbagi cache), `totalPending = pendingCount + tugasPending`, pil antrean menampilkan total dengan rincian "{{quiz}} kuis essay · {{tugas}} tugas menunggu", kotak KPI "PERLU DINILAI" memakai total itu, dan ada pil "Tugas Menunggu" berisi jumlah lewat SLA yang menggulung ke `#antrean-tugas` (pembungkus GradingInbox, `scroll-mt-24`).
- Bukti lokal: `GET /api/tentor/assignment-submissions?sort=oldest` membalas 200, 23 baris, 8 `NEEDS_GRADING`, 8 lewat SLA. Bundel `AdminApp-CzZxWEaj.js` memuat `queueBreakdown`, `assignmentPending`, `antrean-tugas`.
- Label filter kuis diganti jadi "Perlu Dinilai (Kuis)" supaya tidak lagi terbaca sebagai seluruh antrean.

### Deploy produksi 2026-11-16 18:07 WIB

- Commit `4e3ba6ae` "feat(admin): tombol tujuan notifikasi, antrean SLA berisi nama, dan antrean tugas di Gradebook", di-rebase di atas `origin/main` `8f9b8d1` lalu fast-forward ke `main` dan di-push.
- Pipeline panel: release `rel_1794827241175_eecbe`, `r1794827252d2d1`, durasi 144 detik, semua stage `success` (install, build, cascade `skipped` wajar untuk runtime container). Sumber memakai mode force reset dan berhenti tepat di commit `4e3ba6ae`.
- Verifikasi produksi: `/` 200, entry `assets/index-CUmTI704.js`, `/health` `{"status":"ok","db":true}`, chunk admin `AdminApp-BlbnAdTT.js` (1.745.822 byte) memuat `openNotifTarget`, `openPage`, `open_in_new`, `pendingNamesHint`, `queueBreakdown`, `assignmentPending`, `antrean-tugas`, dan `pendingPeopleTitle` nol (panel atas memang dihapus).
- Teks Indonesia ikut di bundel entry `index-CUmTI704.js`, bukan di chunk admin: "Buka halaman", "tugas menunggu", "Perlu Dinilai (Kuis)" semuanya ada. Jangan menyimpulkan locale belum terkirim hanya karena chunk admin tidak memuat kalimatnya.
- `/api/admin/grading-sla` dan `/api/tentor/assignment-submissions` membalas 401 tanpa sesi, jadi rutenya ada dan tetap terlindungi.
- Sebelum push: `tsc --noEmit` bersih dan `vitest run` 57 berkas / 590 tes lulus.



## Label harga kelas anggota paket berbayar (2026-11-16)

- Gejala: tiga course "Bootcamp Web: Rancang, Rakit, Rilis" tampil **GRATIS** di katalog, padahal paketnya berbayar Rp 15.000 (voucher Rp 30.000).
- Temuan penting: akses sudah dijaga `server/lib/pathPaymentGate.ts` sejak sebelumnya. `POST /api/courses/:id/enroll` dibalas 402 dengan nama paket dan harganya, katalog dan detail menahan modul untuk yang belum membayar. Jadi yang salah hanya label, bukan gerbangnya. Data: ketiga course `price = 0`, `pricetype = FREE`, `enrollmentpolicy = PUBLIC`; 9 peserta lama sudah ACTIVE (5 Stitch, 4 KasirKu) dan tidak dicabut.
- Perbaikan: `petaPathBerbayar(courseIds)` baru di `pathPaymentGate.ts` (tidak bergantung pengguna), dipakai `GET /api/courses` dan `GET /api/courses/:id` untuk menempelkan `paidPath {pathId, pathTitle, price}`. Kartu katalog dan chip detail berubah jadi "Termasuk jalur berbayar · Rp 15.000" saat kelas `FREE` tapi punya `paidPath`. Kunci `termasuk_jalur_berbayar` di `learner.json` id/en.
- Bukti lokal: dengan data uji sementara (`tmp_cek_berbayar`, sudah dihapus lagi), `GET /api/courses` mengembalikan `paidPath` untuk kelas anggota paket itu. `tsc` bersih, `vitest` 57 berkas/590 tes lulus, build lolos, bundel `LearnerApp-DrUd1RCR.js` memuat `paidPath` dan `termasuk_jalur_berbayar`.
- Commit `42c2cbb` di branch `feat/label-paket-berbayar`, di-merge fast-forward ke `main` dan di-push.
- Deploy produksi 2026-11-16 18:48 WIB: release `rel_1794829696364_m1sfg` / `r1794829703115b`, durasi 131 detik, semua stage yang berjalan `success`, source berhenti di commit `42c2cbbb`.
- Bukti produksi: `GET https://academy.jagoai.dev/api/courses` membalas 200 dan ketiga kelas itu (`Rilis Aplikasi ke Hosting Kroombox`, `Bangun Backend KasirKu…`, `Desain dan Bangun Antarmuka Web dengan Stitch…`) membawa `paidPath {pathId: 1793369230623006, pathTitle: "Bootcamp Web: Rancang, Rakit, Rilis", price: 15000}`. Total kelas ber-`paidPath` tepat 3, tidak ada yang kena efek samping.
- Aset: entry `index-morYbLSs.js`, `LearnerApp-BApbWCoS.js` memuat `paidPath` dan `termasuk_jalur_berbayar`, teks "Termasuk jalur berbayar" ada di bundel entry. `/health` 200.
- **Koreksi penting 19:00 WIB:** deploy pertama belum mengubah apa pun di layar karena halaman Kursus learner membaca `GET /api/users/:id/courses` (`server/routes/learner/lain.routes.ts`), BUKAN `/api/courses`. Ada dua pembangun katalog dan hanya satu yang dipatch. Commit `c6ffeacb` menambahkan `paidPath` di builder kedua, release `rel_1794830406380_3clyu` (112 detik). Pelajaran: setiap field baru untuk katalog harus dipasang di KEDUA endpoint.
- Bukti produksi setelah `c6ffeacb`: dengan sesi admin di browser, `fetch('/api/users/6/courses')` mengembalikan 12 baris dan tepat 3 di antaranya ber-`paidPath` (Rilis Aplikasi ke Hosting Kroombox, Bangun Backend KasirKu…, Desain dan Bangun Antarmuka Web…), `{pathId 1793369230623006, price 15000}`.
- Tidak bisa verifikasi visual: akun admin yang dipakai mendarat di `/admin`, bukan `/learner/kursus`, jadi pengecekan tampilan kartu diserahkan ke pemilik lewat hard refresh.
- Penyempurnaan 19:15 WIB (commit `32af849c`, release `rel_1794831350595_axya4`, 111 detik): frasa "Termasuk jalur berbayar" terlalu panjang untuk blok harga kartu, diganti **"1 paket"** sehingga chip berbunyi "1 paket · Rp 15.000". Nilai locale `termasuk_jalur_berbayar` di `learner.json` id/en. Bukti produksi: entry `index-CT8Bos-S.js` memuat "1 paket", frasa lama 0 kemunculan, `/health` 200.



## Jadwal buka bab dengan hitungan mundur (2026-11-09, live `50bf81a`)

Kursus kerja sama dibagi per hari, bab 1 di hari pertama, bab 2 di hari kedua. Admin mengisi tanggal
dan jam buka tiap bab, isi bab terkunci sampai waktunya tiba, learner melihat hitungan mundur.

- Kolom baru `courses."scheduleEnabled"` (bawaan `false`, jadi 39 kursus lama tidak berubah) dan
  `course_sections."opensAt"` (UTC, NULL berarti bab itu tidak dibatasi waktu).
- **Kedua kolom sengaja dikutip.** Tanpa kutip Postgres menyimpannya huruf kecil lalu bergantung pada
  `restoreKeyCase` dan `npm run gen:column-case`. Dengan kutip, `row.opensAt` dan `row.scheduleEnabled`
  langsung benar. Ini jebakan yang sama dengan `tenantid` yang dulu membuat kursus mitra hilang.
- Dua ALTER diletakkan di `server/db/init/postSchema.ts` (applyAlways), **bukan** di `schema.ts`.
  DDL di `schema.ts` hanya berjalan ketika `SCHEMA_VERSION` naik, dan boot produksi menolak migrasi
  otomatis bila `ALLOW_SCHEMA_MIGRATION` tidak dinyalakan (K-06), jadi kolom tidak akan pernah terbentuk.
- Aturan gerbang: bab terbuka hanya bila waktu bukanya sudah lewat **DAN** seluruh modul bab sebelumnya
  selesai. Logika di `server/lib/sectionSchedule.ts`, dipasang di empat pintu learner: selesai modul,
  kirim tugas, mulai kuis, jawab kuis. Balasan `403` membawa `reason` (`waktu` atau `bab-sebelumnya`)
  dan `opensAt`. Staf admin/tentor dilewatkan.
- Tampilan: saklar "Jadwal Buka Bab" di `CourseEditor.tsx`, input datetime-local per bab di
  `ModuleEditor.tsx` (waktu lokal, disimpan UTC), badge "Terbuka dalam ..." berdetak tiap detik di
  `CourseDetail.tsx` dan `LessonSidebar.tsx`. Aturan tampilan disalin di
  `src/learner/pages/courses/babTerjadwal.ts` supaya UI dan server tidak berbeda tafsir.
- Bab tanpa `opensAt` dianggap terbuka, supaya admin yang lupa mengisi satu bab tidak menahan peserta.
- Verifikasi: tsc bersih, vitest 572 lulus (558 lama ditambah 14 tes gerbang), build sukses. Uji lokal
  pada `digiup_prompt_ai` dengan bab 2 dijadwalkan besok: `complete` dan `quiz-start` sama-sama `403
  waktu`, bab 1 yang tanpa jadwal tetap `200`, lalu setelah waktu buka dimundurkan menjadi `403
  bab-sebelumnya`. Seluruh perubahan data uji dikembalikan.
- Deploy: `rel_1794227696638_xydo6`, commit `50bf81a5`, 185 detik, health 200. Produksi memuat teks
  "Jadwal Buka Bab" di chunk editor, dan kolom DB terbukti ada karena
  `select count(*) from courses where "scheduleEnabled" = true` berhasil dijalankan (hasil 0).
- Rencana: `AI Agent/.hermes/plans/2026-11-09_190600-jadwal-buka-bab-countdown.md`.

### Penyempurnaan tampilan (2026-11-09, live `651af3d`)

- Peserta: kartu hitung mundur berisi kotak Hari, Jam, Menit, Detik dengan angka tabular, nama bab,
  dan tanggal buka lengkap. Bab yang terkunci karena bab lama belum tuntas menampilkan "2 dari 5
  materi selesai" plus bilah progres. Pil ringkas di judul bab dan menu player memakai titik
  berdenyut, dan bab yang jadwalnya sudah lewat diberi penanda hijau "Sudah dibuka".
- Admin: saklar kursus kini dua tombol Mati dan Nyala, bukan dropdown. Tiap bab punya pilihan
  Terbuka atau Dijadwalkan, input tanggal dan jam, label status berwarna, tanggal yang terbaca
  manusia, tombol geser satu hari, dan tombol lepas jadwal.
- Komponen bersama `src/learner/pages/courses/player/HitungMundurBab.tsx` dipakai detail kelas dan
  menu player, jadi dua tempat itu tidak bisa berbeda tampilan.
- Deploy `rel_1794232292291_7pra2`, commit `651af3d`, health 200. Produksi sudah memuat teks
  "Terbuka dalam", kotak Hari, dan "Dijadwalkan" di chunk learner maupun editor.
- Jebakan generator: `scripts/gen-column-case.ts` dulu hanya memindai DDL tanpa tanda kutip, jadi
  kolom ber-kutip seperti `"scheduleEnabled"` dan `"opensAt"` tidak pernah masuk peta dan setiap boot
  mencetak `[PG CASE] 1 kolom tidak ada di peta case`. Regex `DDL_RE` kini menerima nama ber-kutip.
  Kalau nanti ada kolom baru ber-kutip, cukup `npm run gen:column-case` dan peringatan boot hilang.

### Istilah: bab menjadi materi (2026-11-09, commit `4da923f`)

- Pemilik produk memakai kata **materi**, bukan bab. Seluruh teks Indonesia di halaman kursus diganti:
  editor tentor (`id/tentor.json` namespace `moduleEditor`), halaman peserta (`id/learner.json`), badge
  `LMS.tsx`, tombol `ContentPane.tsx`, dan kartu hitung mundur.
- **Kunci kode tidak diubah.** `addChapter`, `renameChapter`, `petaGerbangBab`, `babTerjadwal.ts` tetap
  seperti semula supaya pemanggilan tidak rusak. Yang berubah hanya nilai teks.
- Istilah Inggris tetap memakai Chapter (padanan yang benar), belum diseragamkan menjadi Material.
- Konsekuensi penamaan: materi adalah pembagian kursus, isi di dalamnya disebut sub-materi
  (`{{count}} Sub-materi di dalamnya`, `noSubMaterialsYet`).
- Deploy `rel_1794236579330_vgods`, commit `4da923f`, 178 detik, health 200. Produksi sudah memuat
  "Daftar Materi", "Jadwal Buka Materi", "Materi Pembelajaran", "Lanjut ke Materi Berikutnya", dan
  "Selesaikan materi sebelumnya".

### Jumlah baris tabel admin bisa diatur (2026-11-09, commit `0abb9af`)

- Sebelumnya jumlah baris dikunci per tabel: 5 baris untuk pengguna, kursus, artikel, nilai, event,
  broadcast, dan pengawasan keuangan, 10 untuk buku kas, 15 untuk audit log.
- Sekarang kaki setiap tabel punya pemilih **10, 25, 50, 100**.
- Komponen bersama `src/admin/components/PemilihBaris.tsx` berisi `useUkuranBaris(kunci, bawaan)`
  (menyimpan pilihan di localStorage `jamy:baris-tabel:<tabel>`) dan `PemilihBaris`
  (tampilan, angka saja supaya netral bahasa).
- Sembilan tabel memakainya: AuditLog, Broadcast, Content, EventsContent, Gradebook, LMS,
  UserManagement, LedgerView, OversightView.
- Ukuran halaman LMS, Broadcast, dan pengawasan keuangan berasal dari hook masing-masing, jadi
  setter ikut diekspor. Events meneruskan setter ke EventsContent lewat prop `onItemsPerPageChange`.
- Mengubah ukuran selalu mengembalikan tampilan ke halaman 1.

### Notifikasi admin diperbaiki (2026-11-09, commit `a04ed16`, live)

- Gejala: halaman Notifikasi admin selalu penuh 30 baris "Registrasi Pengguna" yang berstatus belum
  dibaca, lonceng header menunjukkan angka lain (2), dan "Tandai semua dibaca" tidak membersihkan
  daftar. Angka kembali setelah halaman dimuat ulang.
- Sebab: notifikasi siaran (feed admin, `userId NULL`) dipakai bersama semua admin tetapi hanya punya
  **satu** kolom `isRead`. `read-all` hanya memperbarui baris milik sendiri, jadi baris bersama
  mustahil ditandai terbaca. Badge lonceng menghitung baris milik sendiri, halaman menghitung
  milik sendiri + baris bersama, karena itu angkanya selalu berbeda.
- Perbaikan: tabel **`notification_reads`** (`notificationid`, `userid`, `readat`) menyimpan status
  baca per pengguna untuk baris bersama. Baris milik sendiri tetap memakai kolom `isRead`. Daftar,
  unread-count, tandai satu, dan tandai semua memakai satu aturan yang sama.
- Jebakan yang dihindari: kalau baris bersama ditandai dengan `UPDATE ... WHERE userId IS NULL`
  seperti kode lama, satu admin akan menghapus notifikasi dari daftar semua admin. Itu sebabnya
  penandanya dipisah per pengguna.
- Ikutan: daftar menerima `limit` sampai 200 (halaman memakai 100, dulu terkunci 30), hapus
  membersihkan penanda, klik baris menandai dibaca, dan setiap aksi menyegarkan cache lonceng.
- Verifikasi: tsc bersih, 572 tes lulus, build sukses. Uji lokal: daftar 40 baris dengan 38 belum
  dibaca dan unread-count 38 (dulu 2), setelah read-all keduanya 0, penanda tersimpan 38 baris untuk
  admin itu saja, sementara admin lain masih melihat 39 belum dibaca.
- Deploy `rel_1794238345254_1zeoq`, commit `a04ed167`, 161 detik, health 200. Tabel
  `notification_reads` terkonfirmasi ada di DB produksi.

### Visibilitas kursus: dua centang umum dan mitra (2026-11-09, commit `43f9018`, live)

- Dulu satu kursus hanya di satu tempat: dropdown "Mitra (tenant)" berisi Umum atau satu mitra.
  Memilih satu berarti hilang dari yang lain.
- Sekarang dua kotak centang berdiri sendiri: **Katalog umum** dan **Area mitra** (dengan pilihan
  mitra atau "Semua mitra"). Boleh dua-duanya. Kalau dua-duanya mati, editor memperingatkan.
- Kolom baru `courses."visibleGeneral"` (bawaan TRUE) dan `courses."visiblePartner"` (bawaan FALSE),
  ditulis ber-kutip. Hanya admin yang boleh mengubahnya.
- Migrasi `023_course_visibility_umum_mitra` (runOnce) menandai kursus mitra lama sebagai
  mitra-saja. Tanpa itu semua kursus mitra mendadak muncul di katalog umum.
- Aturan katalog di `server/lib/tenant.ts`: area umum = `"visibleGeneral" = TRUE` (tidak lagi
  melihat tenantId), area mitra = `"visiblePartner" = TRUE AND (tenantId = ? OR tenantId IS NULL)`.
  `tenantId` kosong = tampil di semua mitra. Kelas saya memakai aturan yang sama, staf tetap lihat semua.
- Jebakan: `visibleGeneral` harus dibaca dari baris DB saat PUT, bukan dari body saja, kalau tidak
  menyimpan form tanpa menyentak centang akan mengubah visibilitas diam-diam.
- Verifikasi: tsc bersih, 576 tes lulus (4 tes baru `server/lib/tenant.test.ts`), build sukses.
  Uji lokal: kursus mitra `digiup_prompt_ai` dicentang umum menghasilkan katalog pengunjung 22 dan
  tetap muncul di katalog mitra, lalu dikembalikan. Produksi: katalog umum 8 kursus tanpa satu pun
  kursus mitra, katalog mitra 2 kursus, health 200.

### Mitra kursus bisa lebih dari satu (2026-11-09, commit `aa45f93`, live)

- Kelanjutan fitur dua centang: bagian "Area mitra" dulu hanya satu pilihan (satu mitra atau "Semua
  mitra"). Sekarang berupa daftar centang semua mitra, plus tombol **Pilih semua** dan **Kosongkan**.
  Tanpa centang = tampil di semua mitra, termasuk mitra yang ditambahkan nanti.
- Tabel baru **`course_partners`** (`courseid`, `tenantid`) sumber kebenarannya. Migrasi
  `024_course_partners_backfill` memindahkan `courses.tenantid` yang sudah ada ke tabel ini
  (3 pasangan di produksi). Kolom `courses.tenantid` tetap diisi mitra pertama karena latar
  sertifikat mitra masih membacanya sebagai satu nilai.
- API kursus (daftar, detail, respons simpan) mengirim `mitraIds` (array) di samping `tenantId`.
  Hanya admin yang boleh mengubahnya.
- Katalog mitra memakai `EXISTS` ke `course_partners`; kursus tanpa baris pasangan muncul di semua
  area mitra. Kelas saya memakai aturan yang sama.
- Jebakan penting: kolom DB huruf kecil dikembalikan lapisan pool sebagai camelCase
  (`courseid` → `courseId`, `tenantid` → `tenantId`). Membaca nama mentah menghasilkan daftar mitra
  kosong dan `tenantId` hilang dari respons. `server/lib/mitraKursus.ts` membaca keduanya.
- Verifikasi lokal dengan dua mitra: mitraIds `[telkomdigiup, digiup]` → muncul di dua katalog;
  `[digiup]` → hilang dari katalog telkomdigiup (0 kursus); `[]` → muncul di semua. Data
  dikembalikan ke `[telkomdigiup]`, status mitra `digiup` diaktifkan hanya selama uji.
- Produksi: `rel_1794240535752_sb28u`, commit `aa45f93`, live. Katalog umum 8 kursus tanpa kursus
  mitra, katalog mitra 3 kursus semuanya membawa `mitraIds`, health 200, 577 tes lulus.

### Jadwal buka materi: akar masalah "tidak tersimpan" (2026-11-10, commit `741b2c2`, live)

- Laporan: jadwal/countdown tidak bisa tersimpan dan tidak berjalan.
- Temuan dari data produksi: tanggal buka per materi **sudah** tersimpan (Bab 1/2/3 kursus
  Digital Marketing `1794238064127036` = 10/11/12 Nov), tetapi `courses."scheduleEnabled"` masih
  `false`. Gerbang learner membaca saklar itu lebih dulu, jadi seluruh jadwal diabaikan. Dari sisi
  admin tanggalnya terlihat "tidak tersimpan" karena tidak ada akibat apa pun.
- Perbaikan: POST/PUT section yang membawa `opensAt` ikut menyalakan `"scheduleEnabled"`. Satu arah —
  mematikan saklar tidak menghapus tanggal. Migrasi `025_jadwal_aktif_bila_ada_tanggal` menyalakan
  saklar untuk kursus yang sudah punya tanggal (produksi: kursus Digital Marketing jadi `true`).
- Editor materi menampilkan peringatan bila ada materi bertanggal sementara jadwal kursus Mati.
- Jebakan: saklar kursus adalah gerbang utama; mengisi tanggal saja tidak cukup sebelum rilis ini.
- Verifikasi dua area (akun peserta terdaftar): umum `complete mod_prompt_4` → 403 `reason=waktu`;
  mitra `?tenant=telkomdigiup` `complete mod_prompt_4` → 403, `quiz-start kuis_prompt_2` → 403;
  detail kursus mitra → `scheduleEnabled=true`, `opensAt` [false, true, true].
- Produksi: release `rel_1794267081650_amqzu`, commit `741b2c2`, health 200, API detail kursus
  mengembalikan saklar `true` dan tiga tanggal. 577 tes lulus.

### Satu kursus banyak mentor (2026-11-10, commit `0adcd83`, live)

- Tabel `course_mentors (courseid, mentorid, sequence)` = sumber kebenaran daftar mentor.
  `courses.mentorid` tetap diisi mentor pertama (utama) karena sertifikat, kartu katalog, dan kotak
  konsultasi membaca satu nilai; migrasi `026_course_mentors_backfill` memindahkan mentor tunggal lama.
- `server/lib/mentorKursus.ts`: `simpanMentorKursus`, `lengkapiMentorKursus` (tambah `mentorIds` +
  `mentors[]`), `petaMentorKursus`, `bersihkanMentorIds` (null = tidak dikirim, [] = dilepas semua).
- `assertCourseOwnerOrAdmin` jadi **async** dan mengenali mentor tambahan (pakai `mentorIds` di baris
  kursus, kalau tidak ada baru query `course_mentors`). 28 pemanggil diberi `await`. Jebakan: lupa
  `await` tidak error di tsc karena `if (promise)` dianggap truthy — selalu grep seluruh pemanggil.
- Daftar `?mentorId=` memuat kursus yang mentor-nya co-mentor; respons daftar/detail membawa
  `mentorIds` + `mentors[]` (satu query batch `users` per halaman).
- Editor: dropdown Instruktur diganti daftar centang + penanda "Utama" + tombol "Jadikan utama".
  Hanya admin atau mentor utama yang boleh mengubah daftar; mentor utama tak bisa keluar sendiri.
- Hapus kursus ikut membersihkan `course_mentors` dan `course_partners` (tanpa FK, dulu yatim).
- Verifikasi: 586 tes / 57 berkas, tsc bersih, build sukses. Uji API: R buat kursus; admin set
  [R, RB]; daftar RB memuat kursus; RB menyunting 200; RB gagal ubah daftar (diabaikan); peserta 403.
  Produksi: 13 pasangan = 13 kursus ber-mentor, 0 belum backfill; bundel `WriteArticleView-CrPcQUhw.js`
  memuat "Mentor kursus" + "Jadikan utama", `index-n76sDgff.js` memuat "Mentor Pendamping".

### Kabar komunitas dipisah mitra dan umum (2026-11-10, commit `d5509df`, live)

- Widget "Kabar Komunitas" di dashboard memanggil `/api/community/threads` tanpa cakupan, jadi area
  mitra menampilkan diskusi yang sama dengan umum.
- Perbaikan: endpoint menerima `?scoped=1` dan memakai aturan tenant yang sama dengan katalog
  (`applyTenantWhere` lewat subquery `courses`). Area mitra hanya memuat thread dari kursus yang
  tampil di mitra itu; area umum memuat thread kursus umum plus thread tanpa kursus (pengumuman
  lama). Tenant nonaktif/tak dikenal → `[]`. Tanpa `scoped=1` perilaku hub diskusi tidak berubah.
- Dashboard memakai `withTenant()` + query key berisi slug mitra, jadi pindah area langsung memuat ulang.
- Verifikasi: tsc bersih, 586 tes, build sukses; uji lokal (thread 3 sementara ditautkan ke
  `digiup_prompt_ai`): umum hanya thread tanpa kursus, mitra telkomdigiup hanya thread 3,
  tenant nonaktif `[]`, tanpa `scoped` tetap 2 thread. Produksi: `scoped=1` umum → 1 thread,
  mitra telkomdigiup → `[]`, bundel `LearnerApp-Boip0Eun.js` memuat `scoped=1`.
- Catatan: area mitra baru berisi setelah ada diskusi di kursus mitra (thread menyimpan `courseId`).

### Editor kursus: dua kolom, penanda wajib, isian mati dibuang (2026-11-10, commit `023af1d`, live)

- Tata letak: panel isian bernomor 01-04 di kiri, aside sticky 360px di kanan berisi pratinjau
  kartu, link gambar, dan tombol simpan. Di layar <1280px aside turun ke bawah.
- Penanda wajib: pita keterangan di atas form, lencana WAJIB pada judul, kolom kosong berwarna
  rose + "Belum diisi", peringatan di samping tombol simpan. Satu-satunya kolom wajib adalah
  judul (server menolak `Title is required`); kolom lain tidak divalidasi.
- Search bar pada daftar centang Mentor kursus; mentor terpilih tetap tampil walau tidak cocok
  dengan kata kunci.
- **Mentor AI dihapus**: `courses.aimentor` tidak dibaca kode mana pun selain badge di daftar
  admin, jadi saklarnya menyesatkan. Isian, kolom "Asisten AI", nilai awal form, dan pemetaan
  dihapus. Kolom DB dibiarkan.
- **Saklar "Jadwal Buka Materi" dihapus**: jadwal hanya diatur per materi di Kelola Modul dan
  tanggal materi menyalakan `scheduleEnabled` sendiri. Editor berhenti mengirim
  `scheduleEnabled` supaya menyimpan form tidak mematikan jadwal. Peringatan lama di
  ModuleEditor ikut dibuang. Konsekuensi: tidak ada lagi cara mematikan jadwal se-kursus;
  kosongkan tanggal per materi.
- Verifikasi UI (localhost:3005, admin QA `qa_b2b_a_...`): grid 846+360 sticky, tanpa scroll-x;
  pencarian 10 -> 1 -> pesan kosong -> 10; simpan kursus lama tidak mengubah `scheduleEnabled`;
  materi "Dijadwalkan" menulis `opensAt` + menyalakan jadwal (data uji dikembalikan); kursus baru
  dengan 2 mentor lewat pencarian tersimpan (`course_mentors` 2 baris) lalu dihapus.
- Produksi: release `rel_1794284868893_8un6v`, bundel `WriteArticleView-VdJ0bZwJ.js` memuat
  "Cari nama mentor", "Belum diisi", "Pratinjau kartu", "diatur per materi"; "Mentor AI" dan
  "Jadwal Buka Materi" nol.

### Notifikasi peserta tidak lagi memuat feed admin (2026-11-10, commit `ae05437`, live)

- Gejala: panel notifikasi peserta menampilkan "Pengguna Baru X mendaftar" dan "Registrasi
  Pengguna".
- Sebab: daftar notifikasi hanya menyaring `userId = ? OR userId IS NULL`. Baris tanpa pemilik
  (userId NULL) adalah feed admin yang ditulis `sendNotification` saat pendaftaran pengguna baru,
  tanpa penanda audiens.
- Perbaikan: kolom `notifications.audience` ('admin' | 'user' | 'all', default 'user') + migrasi
  `027_notifikasi_audiens` (baris lama tanpa pemilik → 'admin'). `sendNotification` menulis
  'user' bila ada pemilik, 'admin' bila tanpa pemilik. Daftar, unread-count, dan tandai-semua
  menyaring `audience <> 'admin'` untuk peran selain admin, memakai peran pemilik daftar.
- Broadcast admin tetap fan-out satu baris per user, jadi siaran tetap sampai ke peserta.
- Verifikasi lokal: 38 baris bersama → admin, 248 milik user; peserta 3 notifikasi
  (Modul Selesai, Akun Anda Sudah Aktif, Lencana) dengan unread 1; admin tetap 40 baris termasuk
  "Registrasi Pengguna". Produksi: 156 baris admin + 3853 baris user, release
  `rel_1794285951467_jkgcz`.

### Kunci jawaban kuis terhapus saat simpan kurikulum (2026-11-10, commit `d670289`, live)

- Gejala: peserta DigiUP (Cyber Security dan Digital Marketing) menjawab benar tetapi dinilai
  salah; seluruh `answerindex` kedua kursus NULL di produksi (25 + 50 soal).
- Sebab: GET daftar modul untuk editor sengaja tidak memilih `answerIndex`/`answerText`
  (penutupan kebocoran kunci), lalu UPSERT di `PUT /api/courses/:id` menulis
  `answerIndex = EXCLUDED.answerIndex` sehingga kunci lama ditimpa NULL setiap simpan struktur.
- Perbaikan: `COALESCE(EXCLUDED.answerIndex, module_questions.answerIndex)` dan
  `COALESCE(NULLIF(EXCLUDED.answerText,''), module_questions.answerText)`. Kunci hanya berubah
  bila payload benar-benar mengirim nilai. Uji regresi: `npm run test:quiz-keys`
  (`scripts/qa-answer-key-preserved.ts`) — lulus di lokal.
- Pemulihan data: kunci diambil dari docx referensi DigiUP (baris "Kunci: B (20 poin)"), dicocokkan
  1:1 dengan teks soal per modul, ditulis ke `answerindex`. Hasil: 75/75 soal berkunci, tidak ada
  kursus lain di produksi yang kehilangan kunci.
- Prosedur memulihkan ulang: ekstrak docx, ambil urutan "Kunci: X" per file, cocokkan dengan urutan
  id soal (`<modul>_q01..qNN`), lalu satu UPDATE berbasis VALUES
  (`UPDATE module_questions q SET answerindex = v.idx FROM (VALUES ...) v(id,idx) WHERE q.id = v.id`).
  Catatan: MCP `execute_database_query` hanya menjalankan satu statement per panggilan.

### Pindah materi menggulir ke atas (2026-11-10, commit `34dcb08`, live)

- Tombol "Lanjut ke Modul Berikutnya" di layar hasil kuis seolah tidak berpindah karena materi
  berikutnya terbuka di posisi gulir yang sama. Area isi pemutar memakai wadah gulir sendiri
  (`overflow-y-auto` di `ContentPane`), bukan gulir jendela, dan posisinya tidak pernah direset.
- Perbaikan: wadah itu diberi ref dan digulir ke posisi 0 setiap `activeModule.id` berubah
  (`src/learner/pages/courses/player/ContentPane.tsx`). Efeknya mengikuti pergantian materi, jadi
  klik materi di sidebar dan lompatan setelah kuis selesai ikut kembali ke atas. "Coba Lagi"
  tidak terpengaruh karena materinya tidak berganti.
- Release `rel_1794294974785_xz1ps`; bundel produksi `LearnerApp-sBsFHQGv.js` memuat
  `scrollTo({top:0})` dengan dependensi id materi.
- Perbaikan pertama belum cukup (commit `918727c`, release `rel_1794296445598_cimw2`):
  wadah yang benar-benar bisa digulir adalah **pembungkus** pemutar
  (`flex-1 overflow-y-auto overflow-x-hidden custom-scrollbar relative z-10`), bukan elemen area
  isi yang di dalamnya setinggi isinya (scrollTop selalu 0). `gulirAreaIsiKeAtas()` di
  `player/areaIsi.ts` sekarang menelusuri rantai leluhur dan mengosongkan setiap wadah yang bisa
  digulir, lalu mengulanginya satu bingkai kemudian.
- Sebab kedua: `fetchCourseData()` dipanggil tanpa `await` sebelum `goToNextModule()`, sehingga
  closure-nya masih memegang materi yang baru ditandai selesai dan mengembalikan materi aktif ke
  materi lama. Sekarang memakai updater yang hanya memperbarui baris ber-id sama.
- Uji lokal: gulir ke bawah (scrollTop 818), klik "Tandai Modul Selesai" → modul 1/6 menjadi 2/6,
  scrollTop 0, bertahan setelah silabus dimuat ulang.

### Panel "Kuis Tersedia" di sidebar dihapus (2026-11-10, commit `1b05912`, live)

- Maksud permintaan sebenarnya: bukan menghapus modul pre-test, melainkan menghilangkan **tampilan**
  daftar "Kuis Tersedia" di sidebar pemutar kursus. Sempat salah tafsir dan modul
  `dmo_d3_pre` (Pre-test: Taktik Eksekusi Digital) dihapus di produksi pada 14:5x WIB, lalu
  dikembalikan utuh: modul urutan 17, 5 soal (kunci 1/2/2/1/3), 1 percobaan Konyakuu skor 100
  (5 baris jawaban, direkonstruksi dari skor 100), 3 baris progres, `courses.modules` kembali 29.
- Perbaikan UI: blok `{quizModules.length > 0 && (...)}` di
  `src/learner/pages/courses/player/LessonSidebar.tsx` dibuang seluruhnya (40 baris), termasuk
  penghitung "N kuis di kursus ini" dan filternya. Daftar kuis tetap terjangkau lewat silabus dan
  tombol evaluasi di area materi.
- Release `rel_1794298466407_9fv5i`; bundel produksi `LearnerApp-L5cY7oyz.js` tidak lagi memuat
  `kuis_tersedia` maupun `kuis_di_kursus_ini`.
- **Pelajaran:** permintaan "hapus tampilan X" berarti ubah UI, bukan hapus data. Konfirmasi dulu
  sebelum menghapus baris di produksi.

### Bab di sidebar bisa dibuka dan ditutup (2026-11-10, commit `2e0c86f`, live)

- Judul bab di daftar materi pemutar jadi tombol: klik menutup isi bab, klik lagi membuka. Semua
  bab terbuka saat pertama dilihat, jadi daftar tetap utuh.
- Bab yang memuat materi aktif dibuka otomatis lewat efek pada `activeModule.sectionId`, sehingga
  lompatan modul atau kuis tidak menyembunyikan materi yang sedang dibaca.
- Potongan JSX: kartu materi + tombol evaluasi dibungkus `{!tertutup && (<> ... </>)}`; header bab
  memakai `button` dengan `aria-expanded` dan ikon `expand_less`/`expand_more`.
- Uji lokal (26 materi, 7 bab): 26 kartu → tutup Bab 1 → 22 kartu (aria-expanded false) → buka lagi
  → 26 kartu. Release `rel_1794299285732_gh569`; bundel `LearnerApp-D35gMQOC.js` memuat
  `aria-expanded` dan `expand_less`.

### Pindah halaman selalu mulai dari atas (2026-11-10, commit `feb3346`, live)

- `src/shared/ui/gulirHalaman.ts`: `gulirHalamanKeAtas()` mengosongkan wadah isi bertanda
  `data-gulir-halaman` + jendela, diulang satu bingkai. Sidebar dan panel lain tidak ikut karena
  tidak ditandai.
- Wadah ditandai di `LearnerApp` (div isi utama), `AdminApp` (`flex-1 overflow-y-auto`),
  `TentorApp` (`p-4 md:p-8 w-full flex-1`).
- Peserta: efek pada `penandaHalaman` = tab aktif + id kursus/artikel/tool/jalur/acara/mentor/
  sesi/sertifikasi/sertifikat/profil + `pendingModuleId` + `mentoringView` + `showDiscussionModal`.
  Admin & tentor: efek pada `activeTab`. Rute: komponen `GulirRuteKeAtas` di `App.tsx` pada
  `pathname`/`search`.
- Uji lokal: katalog digulir 2331 → klik Mentoring → 0 → klik Kursus → 0; kartu kursus dari 7613 →
  detail di 0. Release `rel_1794300374464_exzg1`; `LearnerApp-oP0sOvTI.js` dan
  `AdminApp-DL4pP4IC.js` memuat `data-gulir-halaman`.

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
- [[Panel Admin — Redesign Claude Code 24-27 Nov]] audit pekerjaan Claude Code 24–27 Nov, status terverifikasi, sisa pekerjaan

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

## Role mitra: baca saja di panel admin (2026-11-12, lokal, belum commit)

Akun perwakilan satu mitra yang bisa MELIHAT datanya sendiri di panel admin. Keputusan yang
disepakati dengan pemilik produk: baca saja (tanpa hak tulis apa pun), memakai panel admin yang sama
dengan menu disaring, dan dibuat dengan mengubah role user yang sudah ada lalu mewajibkan satu mitra.

- Role baru `mitra` di `users.role` (VARCHAR, tanpa constraint, jadi tidak perlu migrasi).
- Endpoint baru `server/routes/mitra.routes.ts`, semuanya GET dan semuanya mengambil mitra dari
  SESI (tidak ada parameter `?tenant=`): `GET /api/mitra-saya`, `/stats`, `/peserta?q=&limit=&offset=`,
  `/kursus`, `/rekap`.
- `server/lib/mitraScope.ts` (tenant dari sesi + nama mitra) dan `server/lib/mitraStats.ts`
  (query statistik dipakai dua pintu: `/api/mitra/:slug/stats` untuk staf dan `/api/mitra-saya/stats`).
- Rekap per kursus dihitung dari tabel yang sudah ada: `course_enrollments`,
  `user_course_progress`, `quiz_attempts`, `assignment_submissions`.
- `authorize.ts`: satu aturan `{ methods: ['GET'], test: /^\/api\/mitra-saya(\/.*)?$/, roles: ['mitra'] }`.
  `isStaffRole`/`STAFF` sengaja TIDAK diubah, jadi mitra tidak ikut melihat katalog lintas mitra.
- Validasi: `PUT /api/users/:id` menolak role `mitra` tanpa mitra (400), dan
  `PUT /api/tenants/assign/user/:id` menolak melepas mitra dari akun ber-role `mitra`.
- Frontend: `homeFor`/`redirectByRole` mengantar mitra ke `/admin`; `AdminApp` menerima admin atau
  mitra dan mengunci tab ke `TAB_MITRA` (dashboard, peserta, kursus, rekap); Sidebar dan Header
  menyaring lewat `menuUntukPeran()`; `MitraDashboard` punya mode mitra tanpa pemilih mitra dan tanpa
  tombol ubah status; tiga halaman baru `MitraPeserta`, `MitraKursus`, `MitraRekap`.
- Editor akun admin: opsi "Mitra (baca saja)", wajib memilih mitra, tombol simpan mati bila kosong.
  Chip filter "Mitra" di halaman Pengguna.

**Jebakan yang benar-benar kena (dicatat supaya tidak diulang):**

1. Awalan `/api/mitra/saya/...` BENTROK dengan rute staf `GET /api/mitra/:slug/stats` yang terdaftar
   lebih dulu di `tenants.routes.ts`. Express memilih rute sesuai URUTAN PENDAFTARAN, bukan yang
   paling spesifik, jadi `slug = "saya"` dan permintaan mitra selalu 403 di penjaga staf. Solusinya
   memakai awalan `/api/mitra-saya/...` yang tidak mungkin cocok dengan pola slug.
2. Kolom `tenants` adalah `logourl` dan `accentcolor` (DDL tanpa tanda kutip). Menulis
   `"logoUrl"` di SELECT gagal `column does not exist` (500), bukan sekadar undefined.
3. `server/context` mengekspor `pool` sebagai binding yang baru terisi setelah `initDb()`. Script QA
   berdiri sendiri wajib memanggil `await initDb()` dulu, kalau tidak `pool.query` melempar
   "Cannot read properties of undefined".

**Verifikasi yang sudah dilakukan:** `npm run lint` bersih, 590 tes lulus (57 berkas, termasuk 4 tes
kebijakan peran mitra), build sukses, dan `npx tsx scripts/qa-role-mitra.ts` LULUS 18 cek: identitas
dari sesi, statistik, peserta hanya milik mitra sendiri (tanpa kolom password), kursus, rekap, empat
pintu tulis ditolak 403 (POST /api/users, GET /api/users?tenant=, statistik lewat slug, PUT
/api/grades), serta akun mitra tanpa mitra ditolak 403.

**Belum:** uji UI oleh user (login akun mitra, klik empat menu, tampilan tabel), commit dan deploy.
Rencana: `AI Agent/.hermes/plans/2026-11-12_135911-role-mitra-baca-saja.md`, salinan di
`docs/2026-11-12_plan-role-mitra-baca-saja.md`.

## Detail progres peserta untuk mitra (2026-11-12, lokal, belum commit)

Permintaan lanjutan: mitra harus bisa melihat nama siswa dan sampai mana kursusnya. Halaman
Peserta Mitra sekarang punya kolom Kursus dan Progres, dan tiap baris bisa diklik untuk membuka
panel detail.

- `GET /api/mitra-saya/peserta` (daftar) menambah `kursus`, `materiSelesai`, `materiTotal`,
  `progres` per peserta. Dihitung hanya untuk baris di halaman itu, dan hanya dari kursus mitra sesi.
- `GET /api/mitra-saya/peserta/:id` (baru) mengirim identitas peserta, ringkasan (kursus, materi
  selesai/total, persen), lalu per kursus: status enrollment, enrolledAt/completedAt, progres,
  kuis (percobaan, rata-rata, terbaik, lulus), tugas (masuk, dinilai, rata-rata), dan daftar materi
  dengan `selesai` + `completedAt`.
- Peserta di luar mitra sesi dijawab 404 (`Peserta tidak ditemukan di mitra Anda.`), bukan 403,
  supaya id yang ada tidak bisa ditebak dari beda kode balasan.
- Panel detail di `MitraPeserta.tsx` (modal, tanpa halaman/menu baru): identitas, chip ringkasan,
  kartu per kursus dengan bar progres, kotak kuis dan tugas, lalu daftar materi bercentang.
- Definisi progres sama dengan rekap: materi selesai = `user_course_progress.completed = true`,
  penyebut = jumlah `course_modules` kursus yang diikuti.

Verifikasi: `npm run lint` bersih, 590 tes lulus, build ulang sukses. Uji API dengan akun
`mitra@jagoai.test`: daftar memuat progres Xia Law `1 kursus, 3/12 materi, 25%`; detail
`digiup_prompt_ai` mengirim 12 materi dengan tanggal selesai tiga materi pertama, kuis 2 percobaan
(rata 10, terbaik 20, lulus 0), tugas kosong; id asing dan id learner dijawab 404.

Catatan operasional: server menyajikan `dist/`, jadi perubahan UI baru tampil setelah `npm run build`
lalu server dijalankan ulang, dan browser di-hard refresh.

**Belum:** uji UI oleh user, commit, deploy.
Rencana: `AI Agent/.hermes/plans/2026-11-12_2005-detail-progres-peserta-mitra.md`.

## Dashboard mitra dilengkapi (2026-11-12, lokal, belum commit)

Dashboard role mitra sekarang memuat hal yang bisa dipakai untuk keputusan, bukan hanya sensus
pendaftar.

- `server/lib/mitraInsight.ts` (baru) + `GET /api/mitra-saya/insight`: aktivitas belajar 7/30 hari,
  jumlah belum mulai, stagnan 14 hari, tingkat penyelesaian, sertifikat, antrean tugas belum dinilai
  beserta umur tertua, mutu kuis (percobaan, rata-rata, lulus, gagal), tren pendaftaran 12 bulan,
  daftar "perlu dihubungi" (maks 12), dan pemakaian kode registrasi.
- Aktivitas diturunkan dari tanggal materi selesai, kiriman kuis, dan kiriman tugas (teks 10 karakter
  supaya VARCHAR dan TIMESTAMP bisa dibandingkan). `users.last_active` tidak dipakai karena kosong.
- Unduhan: `GET /api/mitra-saya/peserta.csv` dan `/api/mitra-saya/rekap.csv`, pemisah titik koma +
  BOM UTF-8 untuk Excel. JSON dan CSV memakai fungsi hitung yang sama (`lengkapiProgres`,
  `hitungRekap`) supaya angka tidak berbeda.
- Kode registrasi kini dicatat di `users.registrationCode` saat daftar baru, saat email lama
  ditautkan, dan saat akun tertaut lewat login mitra. Dihitung dari situ karena `referredBy` kosong
  untuk semua peserta mitra. Pemakaian hanya terhitung sejak fitur aktif.
- UI dashboard mitra: empat kartu kesehatan, grafik batang 12 bulan, kotak kode + tombol salin,
  tombol unduh CSV, daftar perlu dihubungi dengan tautan WhatsApp, ringkasan kursus.

**Jebakan penting:** `server/db/init/schema.ts` hanya berjalan ketika `SCHEMA_VERSION` dinaikkan.
Kolom baru yang harus ada di setiap boot WAJIB ditaruh di `applyAlways` (`server/db/init/postSchema.ts`),
lalu jalankan `npm run gen:column-case`. Salah taruh menghasilkan 500 `column does not exist` padahal
log boot menulis "Database initialized successfully".

Verifikasi: lint bersih, 590 tes lulus, build ulang sukses, insight/CSV diuji dengan akun
`mitra@jagoai.test` (kuis 2 percobaan rata 10, kode DIGIUP2026, tren terisi, CSV berisi 3/12 materi
25% untuk Xia Law), dan jalur "perlu dihubungi" diuji dengan enrollment sementara yang lalu dihapus.

**Belum:** uji UI oleh user, commit, deploy.
Rencana: `AI Agent/.hermes/plans/2026-11-12_2050-lengkapi-dashboard-mitra.md`.

## Ekspor data mitra siap diolah (2026-11-12, lokal, belum commit)

Ekspor lama (dua tabel agregat) diganti paket data "tidy" supaya bisa dipakai Excel pivot, pandas,
dan BI.

- `server/lib/mitraEkspor.ts` (baru): lima dataset + kamus data. Satu baris = satu kejadian.
  1. `peserta` — akun peserta + total progres.
  2. `pendaftaran` — peserta x kursus: status, tanggal daftar/tuntas, progres, kuis, tugas,
     aktivitas terakhir.
  3. `materi` — peserta x materi: selesai 1/0 + tanggal selesai (baris 0 tetap diekspor).
  4. `kuis` — per percobaan: skor otomatis/manual/akhir, lulus, percobaan ke-.
  5. `tugas` — per kiriman: nilai, status, dikirim, dinilai, dinilai oleh.
  6. `kamus` — 18 definisi kolom.
- `GET /api/mitra-saya/ekspor/:jenis` (csv atau `?format=json`), `GET /api/mitra-saya/kamus-data`.
  Parameter `?sep=,` untuk pandas/BI, `?bom=0` menghapus BOM, header `X-Row-Count` dan
  `X-Generated-At`. Nama berkas memuat slug mitra + tanggal.
- Format: angka tanpa kutip, teks dikutip hanya bila perlu (RFC 4180), null kosong (bukan 0),
  tanggal `YYYY-MM-DD`, waktu ISO 8601 `+07:00` (WIB). Data mentah di DB tidak diubah.
- `docs/ekspor-data-mitra.md`: kamus untuk manusia + catatan kualitas data + contoh olahan.
- UI dashboard mitra: enam tombol unduh (Peserta, Pendaftaran, Materi, Kuis, Tugas, Kamus data)
  dengan catatan pemisah. `rekap.csv` per kursus tetap ada dan kini memakai penulis CSV yang sama.

Verifikasi: lint bersih, 590 tes lulus, build ulang sukses (`AdminApp-5ONaa7t6.js`). Semua berkas
diurai ulang dengan modul `csv` Python: peserta 4 baris/14 kolom, pendaftaran 1/22, materi 12/10,
kuis 2/13, tugas 0/11, kamus 18/6, semuanya selaras kolom. `?sep=,` dan `?bom=0` terbukti bekerja,
`?format=json` mengembalikan header + rows. Jalur tugas diuji dengan satu kiriman sementara
(nilai kosong, status submitted, waktu WIB) lalu dihapus lagi.

**Catatan kualitas yang masih terbuka dan tidak diperbaiki diam-diam:** `users.last_active` kosong,
`registerDate` bisa null, sekolah/kota/provinsi masih teks bebas (tabel `schools` ber-NPSN sudah ada
tetapi `users.schoolId` jarang terisi), `kode_registrasi` hanya tercatat sejak 2026-11-12, dan belum
ada filter periode pada ekspor.

**Belum:** uji UI oleh user, commit, deploy.
Rencana: `AI Agent/.hermes/plans/2026-11-12_2105-ekspor-data-mitra.md`.

## Halaman Nilai & Progres mitra diperdalam (2026-11-12, lokal, belum commit)

- `hitungRekap` menambah: `terdaftar`, `tuntas`, `persenTuntas`, `pesertaAktif`, `medianProgres`,
  `kuisLulus`, `kuisGagal`, `tugasBelumDinilai`, `aktivitasTerakhir`. Rata-rata dan median kini
  dihitung atas SEMUA peserta terdaftar (yang belum mulai dihitung 0). Sebelumnya hanya peserta yang
  sudah punya baris progres, sehingga rata-ratanya terlalu tinggi. Field `peserta` dipertahankan
  (kini berarti jumlah terdaftar) supaya dashboard tidak pecah.
- Endpoint baru `GET /api/mitra-saya/kursus/:id/peserta`: peserta satu kursus mitra dengan status,
  materi selesai/total, progres, kuis (percobaan, rata, terbaik, lulus), tugas, dan aktivitas
  terakhir. Kursus di luar mitra sesi dijawab 404.
- `MitraRekap.tsx` ditulis ulang: empat kartu ringkasan (kursus, pendaftaran, rata-rata progres,
  tingkat tuntas), tabel kursus dengan kolom terdaftar/tuntas/aktif/kuis/tugas/aktivitas, dan baris
  kursus yang bisa diklik untuk membuka daftar pesertanya (pencarian nama/email/sekolah di dalam).

Verifikasi: lint bersih, 590 tes lulus, build ulang sukses (`AdminApp-BA7E1c04.js`). API dengan
`mitra@jagoai.test`: rekap mengirim 16 field termasuk median 25 dan aktivitas 2026-11-06; peserta
kursus `digiup_prompt_ai` mengirim Xia Law 3/12 materi, kuis 2 percobaan (rata 10, terbaik 20,
lulus 0); id kursus asing dijawab 404. Uji UI manual diserahkan ke user.

**Belum:** uji UI oleh user, commit, deploy.
Rencana: `AI Agent/.hermes/plans/2026-11-12_2140-nilai-progres-mitra-lengkap.md`.

## Peran mitra naik ke produksi (2026-11-12 malam, live)

Rilis produksi lewat pipeline panel, dua kali: `e2bd3ff` (peran mitra, progres peserta, dashboard
insight, ekspor data) dan `0250c01` (akun peran mitra tidak dihitung sebagai peserta). Health
`academy.jagoai.dev/health` = `{"status":"ok","db":true}`, bundel live `AdminApp-BdKJRozn.js`
memuat `mitra-saya`, dan `GET /api/mitra-saya` tanpa sesi dijawab 401.

Akun mitra produksi:

- email `mitra.digiup@jagoai.dev`, username `mitra_digiup`, peran `mitra`, status Aktif,
  terikat mitra `telkomdigiup` (Telkom DigiUP). Sandi ditetapkan sendiri oleh pemilik produk
  (2026-11-12, 16 karakter) dan sengaja tidak disimpan di vault.
- Catatan penting: tenant `digiup` (Universitas DigiUP) statusnya INACTIVE dan kosong (0 peserta,
  0 kursus). Yang berjalan dan punya data nyata adalah `telkomdigiup`, jadi akun dibuat di sana.

Data nyata yang dibuktikan sesudah rilis (bukan karangan):

- `ringkasan`: 60 peserta, 60 aktif, 27 sekolah, 9 kota, 7 provinsi, 3 kursus; sekolah teratas
  SMKN 2 Malingping, SMKN 1 Suboh, SMKN 3 Bone.
- `rekap`: Digital Marketing 23 terdaftar (rata 37, median 10, 2 tugas belum dinilai), Cyber
  Security 22 (rata 77, median 100), Prompt AI 8 (rata 63, median 100).
- `insight`: 43 peserta belajar dalam 7 hari, 3 belum mulai, 236 percobaan kuis (rata 75, 186 lulus),
  52 kiriman tugas (2 belum dinilai), kode DIGIUP2026 dengan 0 pemakaian tercatat.
- `ekspor/peserta` CSV: 60 baris, contoh AFRISYA DWIKY MAULIDDINKA 12/12 materi 100 persen.
- `POST /api/users` dengan sesi mitra dijawab 403 (baca saja tegak).

Perbaikan yang lahir dari deploy ini: statistik dan daftar peserta tadinya ikut menghitung akun
ber-peran `mitra` (peserta jadi 61). Sekarang `mitraStats`, daftar/detail peserta, dan ekspor peserta
mengecualikan role `mitra`, sehingga angkanya 60 dan sesuai data nyata.

**Belum:** ganti sandi akun mitra oleh pemilik, uji UI produksi, dan keputusan apakah tenant
`digiup` (INACTIVE) akan diaktifkan atau digabung ke `telkomdigiup`.

## Course baru: Rilis Aplikasi ke Hosting Kroombox (2026-11-13, live sebagai draf)

Course ketiga di paket `1793369230623006` "Bootcamp Web: Rancang, Rakit, Rilis", berisi 34 modul
(27 materi, 6 kuis bab, 1 post test, 26 soal). Id course `1794584560006101`, area umum
(`tenantid` NULL), status DRAF (`publicstatus = false`), FREE, level Beginner, durasi 5 Jam,
mentor Muhammad Bagus Burhan.

- Sumber materi: deck Canva "Modul Deployment Webinar Kroombox" (`DAHX2iQL-BU`, 19 slide). Deck itu
  belum menyebut panel Kroombox, jadi alur panel ditambahkan sebagai 6 modul bacaan dan seluruh
  istilah platform dipadankan (Vercel/Railway ke site, env panel, tahap rilis, health check).
- Susunan bab: 1 konsep localhost ke production, 2 konfigurasi dan rahasia, 3 hosting dan tiga lapisan,
  4 proses rilis, 5 data produksi, 6 domain HTTPS CORS routing SPA, 7 operasi setelah rilis.
- Aset Canva: thumbnail persegi 1200x1200 (desain `DAHazxI3fFo`) dan 7 ilustrasi vektor per bab
  (media `MAHazzdcgQE`, `MAHazxFhn0g`, `MAHazyowZ8Q`, `MAHaz4i6wiI`, `MAHaz8dfpTU`, `MAHaz_E4NWs`,
  `MAHaz6ykEqQ`). Semua diunggah ke `/uploads/course-media/` dan dipasang sebagai blok `image`
  pada modul pertama tiap bab. Batas unggah jamy 1 MB, jadi thumbnail diekspor JPG 1200x1200.
- Berkas repo: `scripts/data/rilis-kroombox/` (naskah per bab, `_blok.ts`, `quiz.ts`),
  `scripts/data/rilis-kroombox-course.ts` (meta), `scripts/buat-draf-rilis-kroombox.ts` (penyemai
  idempoten lewat API admin, target bawaan produksi). Belum di-commit.
- Verifikasi DB 2026-11-13: 34 modul dengan `sequence` 0..33 unik, 27 modul berisi materi (321 blok),
  7 modul bergambar, 26 soal semuanya berkunci jawaban, 8 section tanpa section kosong,
  `learning_path_courses` paket berisi 3 course berurutan dan 174 baris progres lama tidak berubah.
- Yang belum: review tampilan oleh pemilik produk, penerbitan (`publicstatus` masih false), dan
  keputusan apakah perlu modul tugas unggah.

### Uji E2E lewat tampilan + audit UX (2026-11-13, live)

Course `1794584560006101` diuji di `academy.jagoai.dev` memakai sesi admin hasil login API, lalu diterbitkan
(`publicstatus = true`).

Lulus: kartu daftar admin menampilkan "34 Modul", Kelola Modul menampilkan 8 bab, Bab 1 berisi 5 sub-materi
berurutan, modul 1 memuat 12 blok dengan ilustrasi 799x451 yang benar-benar termuat, kuis bab 1 memuat 3 soal
pilihan ganda dengan kunci terpilih, katalog publik menampilkan kartu tanpa overflow, panel detail menampilkan
34 modul bernomor 1 sampai 34, dan `GET /api/courses/1794584560006101` menjawab 200 untuk pengunjung.

Temuan yang diperbaiki: thumbnail persegi terpotong di kartu 16:10 (judul hilang sebagian). Diganti thumbnail
1600x1000 dari gambar yang sama dengan bidang tengah, sekarang judul utuh tiga baris.

Temuan platform yang belum diperbaiki (berlaku juga untuk kursus lama): kartu katalog memakai deskripsi generik
bukan deskripsi kursus, bagian "KEALIAN YANG AKAN ANDA DAPAT" kosong dan salah eja, badge level kartu menampilkan
"Lanjutan" padahal level kursus Beginner, thumbnail kartu tidak dimuat sebelum dipaksa eager sehingga tampil kotak
abu, dan pilihan status di editor modul menampilkan "Draft" padahal kolomnya Published karena beda huruf besar.

Belum diuji: pemutar materi sebagai peserta terdaftar, percobaan kuis, sertifikat.

## Header mobile diringkas, materi bacaan selebar layar (2026-11-17, commit `564401e`, live)

Header peserta di bawah breakpoint `lg` sekarang hanya logo, teks "JagoAI Academy" di sebelahnya dihapus
(`src/learner/components/layout/Header.tsx`). Baris kilas berita di dashboard jadi ikon saja tanpa label,
labelnya tetap terbaca pembaca layar lewat `aria-label` dan `title` (`src/learner/pages/dashboard/Dashboard.tsx`).
Kartu materi bacaan di pemutar kursus dibuat selebar layar di ponsel memakai `-mx-6` yang membatalkan padding
area isi, tanpa sudut membulat dan tanpa garis samping. Desktop tidak berubah: tetap kartu 90% bersudut
(`src/learner/pages/courses/player/ContentPane.tsx`).

Sebelum push: `git pull --rebase` karena remote berisi 5 commit kontributor, lalu `npx tsc --noEmit` bersih dan
`npx vitest run` 594 tes lulus. Rilis panel `rel_1794908693919_voqao` berstatus ACTIVE 2026-11-17 pukul 16:46 WIB
dengan `commit_sha` `564401e`. Stage install dan build dilaporkan `skipped`, reload dan health `success`, dan
`dist` tetap terbangun karena pemasangan dependensi serta build dijalankan di dalam stage reload situs ini.

Belum diuji di perangkat oleh pemilik. Pemilik cukup hard refresh di ponsel lalu memeriksa tiga hal: header
hanya logo, baris berita diawali ikon tanpa tulisan, dan kartu materi menempel ke tepi layar.

## Ikon tidak lagi tampil sebagai teks saat pertama dibuka (2026-11-18, lokal, belum commit)

Penyebab: font ikon Material Symbols diminta dengan semua sumbu variasi (Rounded 5,3 MB + Outlined 3,9 MB).
Unduhan itu melewati masa blok `display=block` sekitar 3 detik, jadi nama ikon ("search", "menu") terbaca
sebagai teks. Kode hanya memakai `opsz 24`, `wght 400`, `GRAD 0`, `FILL 0..1`.

Perbaikan: pemuat font naik ke `public/assets/fonts-v4.js` (rujukan di `index.html`, v3 dibiarkan untuk HTML
lama yang masih di-cache). Sumbu ikon dipersempit jadi `24,400,0..1,0` (sekitar 530 KB + 450 KB). Skrip memasang
kelas `icons-ready` di `<html>` setelah font Rounded termuat (batas 10 detik), dan `src/index.css` membuat teks
ikon transparan selebar 1em selama kelas itu belum ada. Kalau kelak butuh bobot atau ukuran ikon lain, sumbu
di `fonts-v4.js` harus diperluas dan versinya dinaikkan.

## Beranda learner mengikuti konsep landing (2026-11-18, lokal, belum commit)

Rencana: `.hermes/plans/2026-11-18_beranda-learner-editorial.md`. Login (`Auth.tsx`) belum ikut, masih indigo.

- `src/index.css`: kelas `.learner-editorial` menimpa token (brand #00689d, oranye #d1611b, font isi Plus Jakarta
  Sans) dan menyediakan `--hero-bg` navy, `--cta-bg` oranye #b8520f. Kelas bantu `.editorial-title` (Newsreader
  400, hanya aktif di dalam tema), `.btn-cta` dan `.hero-band` jatuh ke warna brand atau gradien mitra bila tema
  tidak aktif.
- `LearnerApp.tsx`: pembungkus shell memakai `learner-editorial` hanya bila bukan mitra (`tenantSlug` kosong).
  Efeknya warna brand di SEMUA halaman learner ikut biru logo, bukan hanya beranda.
- `ProgressRail.tsx`: kartu sapaan jadi band navy, judul serif, tombol oranye, rel biru dengan penanda oranye.
- `Dashboard.tsx`: judul kartu serif, tombol aksi utama oranye, kartu rekomendasi bergradasi biru ke navy.
- Sisa: warna indigo tertulis langsung di 15 berkas learner tidak ikut berubah.
- Revisi atas permintaan pemilik: beranda memakai warna POLOS, tanpa gradien, pendar, atau efek kaca. Kartu sapaan
  navy polos, kartu rekomendasi biru logo polos, kilas berita dan Kabar Komunitas putih polos. `.hero-band`
  untuk mitra jatuh ke `--color-brand-dark` polos, bukan gradien. Kontras teks dinaikkan: `text-slate-400`
  (2,6:1) jadi `text-slate-600`, label emerald 600 jadi 700, label kecil 10px jadi 11 sampai 12px, teks putih
  transparan di latar gelap jadi putih penuh atau 90%.
- Fase A UX beranda (2026-11-18, lokal): peringkat peserta di luar daftar tampil "Belum masuk peringkat" dengan
  tanda strip, bukan angka karangan (`leaderboard.length + 7` atau 12). Bio palsu saat membuka profil sendiri dihapus.
  Kalimat sapaan "Kopilot AI adaptif..." (statis, tidak ada AI) diganti kursus terakhir + persen selesai, atau
  ajakan memilih kelas. Baris peringkat dan kartu Kabar Komunitas jadi `button` dengan cincin fokus.
  Kunci i18n `kopilot_ai_adaptif_anda_mendeteksi_mater` tidak dipakai lagi di beranda.
- Fase B UX beranda (2026-11-18, lokal): teks berjalan kilas berita di puncak dihapus, diganti bagian "Artikel
  terbaru" (3 kartu diam) di paling bawah. Judul "Pusat Pembelajaran Aktif" dan "Eksplorasi JagoAI" tidak lagi
  dibungkus kotak putih, jadi judul serif biasa seperti landing. Oranye hanya untuk aksi utama: "Lanjutkan
  Pembelajaran" di kursus pertama. Kursus lain dan "Eksplorasi Kelas" di kartu sapaan memakai tombol garis.
- Fase C UX beranda (2026-11-18, lokal): pengingat acara & mentoring disimpan sebagai satu JSX `pengingat` dan
  dirender dua kali: `lg:hidden` tepat di bawah kartu sapaan (HP/tablet) dan `hidden lg:block` di kolom kanan
  (desktop). Kursus aktif: hanya kursus pertama berupa kartu besar bertombol oranye, sisanya daftar ringkas
  (gambar kecil, judul, bar progres, "Lanjutkan"). Lebih dari 3 kursus dilipat dengan tombol "Tampilkan semua
  (N kelas)" yang membuka daftar di tempat, karena belum ada halaman "kursus saya". Label "Bobot Penyelesaian"
  jadi "Progres".
- Kartu "Artikel terbaru" di beranda memakai foto sampul `thumbnail` dari `/api/articles` (rasio 16:9, lazy), ikon artikel bila kosong.
- Lottie di beranda (2026-11-18, lokal): hanya 3 titik, memakai `LazyLottie` dan berkas dari `landing/lottie/`. `courses.json` di keadaan belum ada kelas, `support-sent.json` sekali putar setelah klaim EXP kehadiran berhasil (`claimAttendanceMutation.isSuccess`), `empty-search.json` saat Kabar Komunitas kosong. Animasi besar login (881 KB) sengaja tidak dipakai.
- Navigasi peserta (2026-11-18, lokal): Sidebar, Header, BottomNav dibuat mudah dibaca. Menu tidak aktif slate-700 13px (sidebar) dan slate-600 11px (nav bawah), label grup slate-500 12px tanpa font-mono, teks 10px di header jadi 11px, slate-400 jadi slate-600. Nav bawah putih polos tanpa blur, bayangan ungu lama diganti netral. Titik oranye menu aktif 8px dengan cincin putih supaya terlihat di atas biru.
- Katalog kursus `Courses.tsx` (2026-11-18, lokal): kartu judul jadi `hero-band` navy dengan judul serif putih, judul kartu kursus serif. Tombol "Lanjutkan Belajar" oranye `btn-cta`, "Eksplorasi Kelas" garis biru, "Tinjau Ulang" hijau 700. Teks tombol 13px biasa. Teks 10px jadi 11px kecuali kolom mobile (tingginya dipatok 92px). Efek kaca di badge foto dan latar modal dihapus. Berkas ini CRLF, skrip edit harus menormalkan baris dulu. Judul halaman memakai string `learningPaths.jelajahi_jalur_belajar` (belum diubah).
- Detail kursus `CourseDetail.tsx` (2026-11-18, lokal): banner + breadcrumb jadi `hero-band` navy, judul kelas, Silabus, Ulasan serif. Mulai/Lanjutkan/Daftar `btn-cta` oranye, Tinjau Ulang hijau 700. Teks 10px jadi 11px, slate-400 jadi slate-600, font-mono dan blur badge dihapus. Berkas CRLF.
- Katalog Fase A (2026-11-18, lokal): state `status` (all/active/done) terpisah dari level, tab status berjumlah di atas grid, urutan rank (aktif, tersedia, berbayar/poin, selesai, terkunci), baris "Menampilkan N dari M kelas", judul "Katalog Kelas" (teks langsung id/en, bukan kunci i18n).
- Katalog Fase B (2026-11-18, lokal): banner dipendekkan (py-6/7, judul 2xl/4xl, ikon `hidden sm:flex`). Kartu `motion.div` diberi `tabIndex=0`, `aria-label` judul, Enter/Spasi membuka detail hanya bila fokus di kartu itu sendiri (bukan tombol di dalamnya).
- Beranda ke katalog (2026-11-18, lokal): `coursesStatus` dipegang `LearnerApp` dan diteruskan ke `Courses` (prop `status`/`onStatusChange`), jadi "Lihat semua" di beranda membuka katalog tab "Sedang dipelajari" dan tab bertahan saat kembali dari detail. Temuan: `activeEnrolled` dipotong `DASHBOARD_ACTIVE_CAP = 3` dan diurutkan menurut progres tertinggi, bukan terakhir dibuka. Akibatnya tombol lipat Fase C (syarat > 2 sisa) tidak pernah tampil, dan kalimat "Terakhir Anda belajar" tidak jujur. Diperbaiki: hook mengembalikan `totalActive` (sebelum dipotong), tombol muncul bila `totalActive > activeEnrolled.length`, penanda jumlah kelas memakai `totalActive`, kalimat sapaan jadi "Lanjutkan X, sudah N% selesai."
- Katalog tab "Belum dimulai" (2026-11-18, lokal): status `new` = belum didaftar dan belum selesai. Kelas terdaftar 0% tetap di "Sedang dipelajari" agar sama dengan beranda. Empat tab membagi semua kelas tanpa tumpang tindih. Di HP lebar 390px tab bisa digeser (overflow-x-auto).
- Band atas (`hero-band`) beranda, katalog, detail kursus diganti dari navy #0a2540 ke biru logo #00689d atas permintaan (navy dinilai kurang). `--rail-on-dark` jadi putih karena biru muda #4fb3e6 tidak kontras di atas biru logo. Peserta mitra tetap memakai warna mitra.
- Animasi katalog dan detail (2026-11-18, lokal): (1) tab status kosong tanpa filter menampilkan Lottie per tab (courses/stairs/roadmap dari landing) dengan tombol pindah tab, pesan "hapus semua filter" hanya untuk hasil filter/cari kosong. (2) Grid dibungkus `AnimatePresence mode="popLayout"`, kartu keluar memudar 0,2 dtk, dimatikan oleh `useReducedMotion`. (3) Bar progres `CourseDetail` terisi dari 0 sekali (state `barTerisi` + requestAnimationFrame, `motion-reduce:transition-none`).
- Detail kelas Fase A (2026-11-18, lokal): banner umum dihapus (breadcrumb jadi baris biasa berisi judul kelas), kartu kelas tetap putih sebagai kepala halaman. Deskripsi `max-h-[5.75rem]` + "Baca selengkapnya" (diukur scrollHeight). Modul/durasi/peserta jadi satu baris teks. Harga (`hargaKelas`) hanya tampil di cabang Daftar, jadi kelas terkunci jalur belajar tidak lagi menampilkan harga.
- Detail kelas Fase B (2026-11-18, lokal): bar tombol lengket HP (`ctaRef` + IntersectionObserver, `bottom-[calc(4rem+safe-area)]`, wadah `pb-24 lg:pb-8`), sidebar video/pemateri `order-first` di HP untuk yang belum daftar, bab silabus bisa dilipat (`babTutup` Set, sekali inisialisasi lewat `babSiap` ref, bab materi berikutnya terbuka).
- Detail kelas perapihan (2026-11-18): Tailwind v4 `space-y-*` memakai margin-bottom, jadi `-mb-*` pada anak menimpanya (breadcrumb sempat tertutup kartu). Elemen `fixed` di dalam `animate-in` (ada transform) ikut induk, bar lengket di-portal ke `.learner-editorial`. Foto kartu kepala `md:absolute` agar foto potret tidak memanjangkan kartu. Batas deskripsi = 4 x line-height terukur. Jumlah modul belum daftar = pratinjau + `lockedModuleCount`.
- Label tombol pratinjau modul (2026-11-18): "Tonton Pratinjau" jadi "Lihat Pratinjau" (EN "View Preview"), kunci `courseDetail.tonton_pratinjau` tetap.
- Pendaftaran kelas penataan visual (2026-11-18, lokal): `PageHeaderBanner` jadi hero-band biru (ikut berubah di Konsultasi dan Detail Acara), `PaymentCheckout` (kelas, acara, sertifikasi) stepper polos `<ol>`, label 14px, input min-h-12 text-base, tombol `btn-cta`, sisa indigo #250bc4 dibuang, total slate-900. `CourseEnroll` promo `htmlFor`, tombol oranye/bergaris.
- Pendaftaran kelas Fase A (2026-11-18, lokal): `PaymentCheckout` ringkasan data peserta (`ubahData`), stepper hilang bila 1 langkah, metode tak tersedia disaring, prop `emailTerkunci` dipasang hanya dari `CourseEnroll` (EventEnroll mengirim email ke registerEvent, jadi tetap bisa diubah). Kunci i18n baru `payment.editData/doneEditing/notFilled/emailLockedNote`.
- Pendaftaran kelas kepala halaman (2026-11-18): banner biru di `CourseEnroll` diganti breadcrumb "<judul kelas> / Pendaftaran Kelas" + judul serif slate-900, sama dengan detail kelas. `PageHeaderBanner` tidak lagi dipakai di sini.
- Bug pendaftaran kelas anggota paket berbayar (2026-11-18): kelas ber-priceType FREE dengan `paidPath` sempat tampil "Total Bayar Gratis" dan panel paket baru muncul setelah 402. `CourseEnroll` kini memakai `course.paidPath` (cadangan GET /api/courses/:id bila kunci tidak ada) untuk langsung menampilkan panel paket (harga paket, 3 langkah, tombol "Lihat Paket dan Bayar"), checkout ditahan selama data paket belum pasti.

### Sinkron konten DB lokal dengan live (2026-11-18)

- Sumber: dump `pg_dump` 17.11 dari user (`Downloads/jago_ai_school_dump.sql`, 111 tabel, cocok dengan live: 577 user, 24 kelas, 269 pendaftaran). Diubah ke JSON per tabel di `C:\Salman\PROJEK\academy-backup\live-dump-2026-11-18\`.
- Hanya 38 tabel konten yang diganti (kelas, bab, modul 264, soal 355, paket 2, artikel, acara, program sertifikasi, badge, master data). Tabel peserta tetap lokal: 63 user, akun demo `budi.s@email.com` tetap ada.
- Cadangan lokal sebelum sinkron: `C:\Salman\PROJEK\academy-backup\lokal-sebelum-sinkron-2026-11-18\` (112 tabel JSON).
- Sesudahnya 16 dari 21 pendaftaran lokal dan 52 baris progres lokal menunjuk ke kelas atau modul yang tidak ada di live.
- Pelajaran: query MCP panel dibatasi 100 baris per jawaban, dan query yang terlalu rapat memicu penalti burst 60 menit pada token akun. Untuk menyalin DB, minta dump `pg_dump` saja, jangan menarik lewat MCP.

## Redesign halaman learner mengikuti landing (2026-11-18)

Rencana dan rincian: `.hermes/plans/2026-11-18_redesign-learner-ikut-landing.md`.
- Semua halaman daftar learner memakai kepala band biru `hero-band` + judul serif `editorial-title` (pola Katalog Kelas).
- `font-mono` di dalam `.learner-editorial` dipaksa ke font badan lewat `index.css`. Label mono kapital tidak dipakai lagi.
- Gambar rusak di app learner otomatis diganti placeholder (pendengar error di `LearnerApp.tsx`), jadi kartu baru tidak perlu fallback sendiri.
- Temuan: API acara mengirim `date`/`time`, sebagian UI lama membaca `event_date`/`event_time`. `EventDetail` kini menormalkan keduanya.
- Acara dan Tukar Poin kosong di lokal bukan bug: semua acara berstatus DRAFT dan merch `isactive=false`, sama dengan live.
- Fase 3 sampai 5 selesai: label kapital tidak dipakai lagi di tema learner (`.uppercase` dinetralkan di `index.css`), hero Beranda membuka kelas berjalan, pemutar menampilkan judul materi dan durasi berbahasa Indonesia (`labelDurasi`/`labelTipe` di `player/moduleKind.ts`).
- Temuan data lokal: sesudah sinkron konten live, pendaftaran lama peserta lokal menunjuk id kursus yang sudah tidak ada, jadi Beranda/katalog lokal bisa menyebut "belum terdaftar". Bukan bug UI.
- Detail Jalur Belajar ikut gaya editorial (judul serif, CTA oranye, tanpa hover ungu). Bug: `GET /api/cert-programs/:id` 500 untuk learner yang login karena query `cert_enrollments WHERE programId` (kolom tidak ada, relasi lewat `cert_batches.programId`), sudah diganti JOIN di `program.routes.ts`.
- Jebakan uji otomatis: tab Chrome di latar membuat animasi transisi tab learner berhenti, sehingga halaman tampak tetap di Beranda. Bawa tab ke depan (`bringToFront`) sebelum menyimpulkan rute rusak.
- Modal learner yang dirender lewat `createPortal` ke `<body>` berada di luar pembungkus tema `learner-editorial`, jadi `bg-brand` di dalamnya kembali ungu. `LearnerApp.tsx` kini memasang kelas tema di `<body>` selama aplikasi learner terbuka (kecuali tenant mitra). Templat invoice server memakai biru logo `#00689d`.
- Kepala Detail Jalur Belajar memakai pola yang sama dengan Detail Kursus (breadcrumb di luar kartu, kartu terbelah gambar kiri, info sebaris, deskripsi dipotong dengan "Baca selengkapnya", harga di samping tombol Daftar). Ubah keduanya bersamaan supaya tetap seragam.
- Detail Mentor kini satu pola dengan Detail Kursus dan Detail Jalur (breadcrumb di luar kartu, kartu terbelah foto kiri, nama serif, info sebaris). Tiga halaman detail ini diubah bersamaan supaya tetap seragam.
- Foto mentor berupa potret 4:5. Di Detail Mentor foto ditampilkan dengan rasio aslinya (lebar tetap, `h-auto`), jangan `object-cover` di kotak yang mengikuti tinggi kartu karena kepala dan badan terpotong.

## Course berbayar Hermes Agent untuk Pemula (2026-11-18, lokal, belum commit)

- PAID Rp5.000, Beginner, PUBLIC, DRAFT, 4 Jam, kategori Artificial Intelligence. Audiens: benar-benar
  belum mengenal AI agent, terminal, maupun API key.
- Naskah `scripts/data/hermes-agent/` (`_blok.ts`, `bab1..bab4.ts`, `quiz.ts`), titik masuk
  `scripts/data/hermes-agent-course.ts`. 4 bab x 3 materi reading, kuis 5 soal di akhir tiap bab
  (passing 80), post test 10 soal total 100 poin (passing 70). Tanpa modul video karena belum ada rekaman.
- Seeder `scripts/buat-draf-hermes-agent.ts`. Bawaan LOKAL (`http://localhost:$PORT` dari `.env`),
  produksi hanya lewat `JAMY_API=https://academy.jagoai.dev`. Harga ikut dikirim di cabang PUT.
- Fakta Hermes dicek ke dokumentasi resmi: Windows 10/11 didukung native lewat PowerShell
  (`iex (irm https://hermes-agent.nousresearch.com/install.ps1)`), tanpa WSL dan tanpa admin.
- Risiko terbuka: minimum transaksi metode Duitku (VA umumnya sekitar Rp10.000) belum dicek untuk Rp5.000.
  Thumbnail kotak belum dibuat.
- Sudah di-seed ke DB lokal 2026-11-18: course id `1795001525362002`, 17 modul (sequence 0..16 tanpa
  lompat), 30 soal, 5 section masing-masing terisi. DB lokal tidak punya setelan Duitku (`app_settings`
  kosong untuk `duitku%`), jadi checkout Rp5.000 tidak bisa diuji lokal. Docs Duitku menolak akses
  otomatis (403). Akun produksi D24773 hanya punya Virtual Account (`server/lib/duitkuChannels.ts`),
  fee channel Rp1.500 sampai Rp4.000.
- Plan: `C:\Salman\AI Agent\.hermes\plans\2026-11-18_course-berbayar-hermes-jamy.md`
- Seri 1 diganti nama menjadi "Hermes dari Nol, Seri 1: Kenalan dan Memasang". Seeder menemukan course
  lama lewat `courseMeta.judulLama`, jadi tidak membuat course kembar. Judul baru belum di-seed ulang.

## Hermes dari Nol, Seri 2: Asisten di Ponsel (2026-11-18, lokal, belum di-seed, belum commit)

- Lanjutan Seri 1, PAID Rp5.000, Beginner, 4 Jam, DRAFT. Topik gateway Telegram: cara kerja dan
  keamanan (daftar izin, pairing, token), BotFather sampai pesan pertama, bekerja dari chat (slash
  command, berkas 20 MB, suara, /approve /deny), gateway di latar, grup, dan diagnosis.
- Naskah `scripts/data/hermes-seri-2/` (`bab1..bab4.ts`, `quiz.ts`, id berawalan `hb_`), memakai helper
  `scripts/data/hermes-agent/_blok.ts`. Titik masuk `scripts/data/hermes-seri-2-course.ts`.
  17 modul, 30 soal, post test lulus 70.
- Seeder sama dengan Seri 1, diberi argumen seri: `npx tsx scripts/buat-draf-hermes-agent.ts 2`.
  Prasyarat dicari lewat `courseMeta.prasyaratJudul` dan dikirim sebagai `prerequisiteCourseId`.
  Seri 1 harus sudah ada di DB tujuan, kalau tidak skrip berhenti.
- Roadmap 12 seri: `C:\Salman\AI Agent\.hermes\plans\2026-11-18_seri-hermes-dari-nol.md`
- Disemai ke PRODUKSI 2026-11-18 sebagai DRAFT (belum publik): Seri 1 id `1795004944230094`,
  Seri 2 id `1795004956507098` dengan prasyarat Seri 1. Masing-masing 17 modul dan 30 soal.
  Id lokal Seri 1 (`1795001525362002`) berbeda dengan produksi.

## Hermes dari Nol, Seri 3: Tugas Terjadwal (2026-11-30, lokal, terbit di lokal, belum commit)

- Lanjutan Seri 2, PAID Rp5.000, Beginner, PUBLIC, 4 Jam, `enforceSequential`, prasyarat Seri 2
  (`1795004956507098`). Id lokal `1796041901314008`. Topik: `hermes cron` — gateway penjaga jam,
  sesi baru tanpa ingatan, bentuk jadwal, pembuatan dari chat/CLI, riwayat & `cron doctor`, jendela
  susulan, mode `--no-agent`, pola tugas harian, dan perawatan.
- Naskah `scripts/data/hermes-seri-3/` (`bab1..bab4`, `quiz.ts`, id berawalan `hc_`), titik masuk
  `scripts/data/hermes-seri-3-course.ts`. 17 modul, 30 soal, post test lulus 70. Seeder
  `scripts/buat-draf-hermes-agent.ts` diberi seri `'3'`; `ENV_FILE` bawaannya diubah ke `.env` repo.
- Semai lokal: `JAMY_API=http://localhost:3006 npx tsx scripts/buat-draf-hermes-agent.ts 3`.
  Server lokal berjalan di **3006**; `PORT` di `.env` tertulis 3000 dan menyesatkan.
- Fakta cron dicocokkan ke dokumentasi resmi + `hermes cron --help`/`hermes gateway --help`
  (2026-11-30): tick 60 detik, toolset cron/messaging/clarify dimatikan di dalam cron, jendela susulan
  setengah selang (2 menit–2 jam), `--grace-minutes`, `--no-agent` (stdout kosong = diam, non-nol =
  galat), `cancel` tidak mengubah jadwal, `hermes pause/resume` = penghentian menyeluruh.
- Terbit di lokal setelah verifikasi: `tsc --noEmit` bersih, JSON blok valid di DB, tag HTML seimbang,
  `sequence` 0..16, `GET` anonim 200 dengan 17 modul, kartu muncul di `/kursus`.
- **Belum:** thumbnail 16:10 (pemilik akan membuat sendiri; seri 1 & 2 sudah punya), commit. Plan:
  `.hermes/plans/2026-11-30_course-hermes-seri-3.md`.
- **Produksi (academy.jagoai.dev)**: disemai 30 Nov sebagai **draf**, id `1796046982530333`, 17 modul,
  prasyarat Seri 2 produksi, harga/lama sama. Bukti tersembunyi: `GET` anonim 404 dan tidak muncul di
  `/api/landing/courses`. Panjang isi 17 modul identik dengan lokal. Terbitkan nanti dengan
  `PUT /api/courses/1796046982530333 {publicStatus:true}`.
- Temuan saat memeriksa katalog: label level di kartu publik **bukan dari data** — `CourseGridSection.tsx`
  menghitung `Number(course.id) % 3`, dan deskripsi kartu adalah templat per kategori. Jadi ketiga seri
  tampil "Menengah/Lanjutan" walau `level` di DB `Beginner`.

## Hermes dari Nol, Seri 4: Agent yang Mengenal Anda (2026-11-30, lokal, terbit di lokal, belum commit)

- Roadmap seri akhirnya dipindah dari Windows: `2026-11-18_seri-hermes-dari-nol.md`,
  `2026-11-18_course-berbayar-hermes-jamy.md`, dan `-part2.md` sekarang ada di
  `.hermes/plans/` repo jagoai-academy (disalin dari `C:\Salman\AI Agent\.hermes\plans`).
  Seri 4 menurut roadmap = memory mendalam, personality, sesi, pencarian sesi, insights.
- Course: PAID Rp5.000, Beginner, PUBLIC, 4 Jam, prasyarat Seri 3 lokal (`1796041901314008`),
  id lokal `1796047672703023`, id produksi `1796047896115339` (**draf**, prasyarat Seri 3 prod
  `1796046982530333`, anon 404). Naskah `scripts/data/hermes-seri-4/` (id `hd_`), titik masuk
  `scripts/data/hermes-seri-4-course.ts`; seeder `SERI` kini memuat `'4'`.
- 17 modul, 30 soal, post test lulus 70, durasi 240 menit. Isi: dua berkas ingatan (2.200/1.375
  karakter, potret beku, per profil), apa yang layak diingat, lima sebab ingatan tidak muncul,
  gerbang `memory.write_approval` + `/memory pending|approve|reject`, SOUL.md di slot #1,
  `/personality` dan preset sendiri, sesi `state.db` + FTS5, `-c`/`--resume`, `session_search`,
  `hermes sessions optimize|prune`, `hermes insights`, `hermes usage`, `hermes journey`.
- Fakta dicocokkan ke dokumentasi resmi + `hermes sessions/insights/journey --help` + kode
  `hermes_cli/write_approval_commands.py` (30 Nov).
- Verifikasi: `tsc --noEmit` bersih, JSON DB valid, tag HTML seimbang, `sequence` 0..16, 5 section
  4/4/4/4/1, prasyarat benar, `GET` anonim 200 setelah terbit, kartu tampil di `/kursus` (Seri 1-4).
- Isi produksi byte-identik dengan lokal (17/17 modul), section 4/4/4/4/1, `sequence` 0..16, semua
  modul `Published`, dan Seri 4 tidak muncul di `/api/landing/courses` anonim.
- **Belum:** thumbnail 16:10, terbitkan produksi (`PUT /api/courses/1796047896115339 {publicStatus:true}`),
  commit. Plan: `.hermes/plans/2026-11-30_course-hermes-seri-4.md`.
- **Catatan roadmap yang belum dikerjakan:** semua seri seharusnya dibungkus satu learning path
  berbayar (`learning_paths` + `learning_path_courses` dengan `orderindex`); di lokal maupun produksi
  belum ada path Hermes. Seri 3 juga belum memuat webhook sebagai pemicu tugas (roadmap menyebutnya);
  materi Seri 3 hanya membahas `hermes cron`.

## Hermes dari Nol, Seri 5: Membuat Skill Sendiri (2026-11-30, terbit di lokal, draf di produksi, belum commit)

- Course: PAID Rp5.000, Beginner, PUBLIC, 4 Jam, prasyarat Seri 4 (lokal `1796047672703023`,
  produksi `1796047896115339`). Id lokal `1796048802764032`, id produksi `1796048819932348` (draf).
  Naskah `scripts/data/hermes-seri-5/` (id `he_`), titik masuk `scripts/data/hermes-seri-5-course.ts`;
  seeder `SERI` kini memuat `'5'`.
- 17 modul, 30 soal, post test lulus 70, durasi 240 menit. Isi: skill vs ingatan vs instruksi tetap,
  `~/.hermes/skills/`, frontmatter `name`+`description` (60 karakter), empat judul skill,
  `references/templates/scripts`, progressive disclosure, `/learn`, `skill_manage`,
  `/skills approval`, skill tidak muncul (kedalaman/kepala/platform/karantina), `hermes skills trust`,
  keterangan 60 karakter sebagai pemicu, `hermes curator lock|pin|archive|restore`,
  presedensi `proyek → lokal → create_dir → external_dirs`, curator (7 hari + idle 2 jam,
  aktif→usang→arsip, tidak pernah menghapus), `hermes skills search/inspect/install` + karantina,
  bundel `~/.hermes/skill-bundles/*.yaml`, `hermes skills snapshot`.
- Fakta dicocokkan ke `website/docs/user-guide/features/skills.md` dan `features/curator.md`
  (repo resmi) plus `hermes skills/curator --help` versi terpasang.
- Verifikasi: `tsc --noEmit` bersih, JSON DB valid, tag HTML seimbang, `sequence` 0..16, 5 section
  4/4/4/4/1, prasyarat benar, `GET` anonim 200 setelah terbit lokal, kartu tampil di `/kursus` (Seri 1-5),
  isi produksi byte-identik dengan lokal, anon 404 di produksi.
- **Belum:** thumbnail 16:10, terbitkan produksi Seri 3/4/5 (semua draf), learning path Seri 1-5, commit.
  Plan: `.hermes/plans/2026-11-30_course-hermes-seri-5.md`. Seri berikutnya menurut roadmap: 6 Riset dan Dokumen.

## Hermes dari Nol, Seri 6: Riset dan Dokumen (2026-11-30, terbit di lokal, draf di produksi, belum commit)

- Course: PAID Rp5.000, Beginner, PUBLIC, 4 Jam, prasyarat Seri 5 (lokal `1796048802764032`,
  produksi `1796048819932348`). Id lokal `1796049349306039`, id produksi `1796049376972354` (draf).
  Naskah `scripts/data/hermes-seri-6/` (id `hf_`), titik masuk `scripts/data/hermes-seri-6-course.ts`;
  seeder `SERI` memuat `'6'`.
- 17 modul, 30 soal, lulus 70, 240 menit. Isi: `web_search` vs `web_extract`, batas 15.000 karakter
  (kepala+ekor, teks lengkap jadi berkas), cache `~/.hermes/cache/web/`; tiga tanda butuh browser,
  `browser_exec` di atas CDP dengan pembantu, sesi/cookie bertahan tetapi variabel hilang, Lightpanda,
  Chrome sendiri via `--remote-debugging-port=9222` + `/browser connect` (CLI saja); `read_file`
  mengonversi docx/xlsx/ipynb/sqlite (dan PDF/ODT/EPUB via `anydoc`), batas 50 MB, PDF pindai → OCR;
  modus suara (`/voice`, Ctrl+B, senyap 3 detik, frasa "stop"), TTS (Edge bawaan gratis, `id-ID`),
  checkpoint (`--checkpoints`, git bayangan `~/.hermes/checkpoints/`, `/rollback`, `.env` tidak dipotret).
- Fakta dicocokkan ke `features/web-search.md`, `browser.md`, `document-extraction.md`, `voice-mode.md`,
  `tts.md`, `checkpoints.md` (repo resmi) + `hermes --help`, `hermes checkpoints --help`,
  `hermes config get checkpoints|voice`.
- Alat baru di repo: `scripts/periksa-course.ts` — `npx tsx scripts/periksa-course.ts <seri>`
  memeriksa 17 modul/30 soal/tag seimbang/kata terlarang tanpa menulis skrip sekali pakai.
- Verifikasi: `tsc --noEmit` bersih, `periksa-course` masalah 0, JSON DB valid, `sequence` 0..16,
  5 section 4/4/4/4/1, prasyarat benar, terbit lokal → anon 200 + kartu di `/kursus` (Seri 1-6),
  isi produksi byte-identik dengan lokal, anon 404 di produksi.
- **Belum:** thumbnail 16:10, terbitkan produksi Seri 3-6, learning path Seri 1-6, commit.
  Plan: `.hermes/plans/2026-11-30_course-hermes-seri-6.md`. Berikutnya: 7 Menyambungkan Layanan Lain (MCP).

## Hermes dari Nol, Seri 12: Proyek Akhir (2026-11-30, terbit di lokal, draf di produksi, belum commit)

- Course: PAID Rp5.000, Beginner, PUBLIC, 4 Jam (3.815 kata), prasyarat Seri 11 (lokal
  `1796052213019087`, produksi `1796052247541384`). Id lokal `1796052757751002`, id produksi
  `1796052831178390` (draf). Naskah `scripts/data/hermes-seri-12/` (id `hl_`), titik masuk
  `scripts/data/hermes-seri-12-course.ts`.
- 17 modul, 30 soal, lulus 70. Seri penutup: merakit Seri 1-11 jadi satu asisten. Bab 1 merancang
  (tiga pertanyaan, biaya waktu kerja vs periksa, satu halaman janji, tiga bentuk — harian/peneliti/
  operator, empat kegagalan + rencana, tiga keputusan yang tetap di manusia); Bab 2 menyusun rumah
  (`hermes setup`, SOUL.md pendek, ingatan dua berkas + satu penyedia eksternal opsional, sesi baru
  per pekerjaan, profil, skill ditulis setelah tiga kali mengulang, model utama vs auxiliary, model
  anak murah, `usage`/`insights`, urutan penurunan biaya, `pause`); Bab 3 menyambung dan menjadwalkan
  (alat sesedikit mungkin, MCP `include`/`exclude`, tiga uji per alat, tiga jadwal layak + penjaga
  tanpa model, zona waktu eksplisit, `cron doctor`, susulan setelah tidur, delegasi vs papan, kartu
  dengan syarat terperiksa, worktree, serah terima lewat tulisan); Bab 4 menjalankan (gateway sebagai
  layanan, uji izin dari akun lain, dashboard loopback, cadangan diuji, empat angka 30 hari, tinjauan
  15 menit/minggu, urutan update, audit bulanan, dokumen serah terima, penutup 12 seri).
- Fakta tidak menambah klaim baru: dirangkai dari fakta terverifikasi Seri 1-11 + keluaran
  `hermes setup --help`, `hermes profile --help`, `hermes memory --help`, `hermes cron --help`.
- Verifikasi: `tsc --noEmit` bersih, `periksa-course.ts 12` masalah 0, `sequence` 0..16, 5 section
  4/4/4/4/1, konten kosong 0, 30 soal, kuis 80/3/1 + post test 70/3/5, terbit lokal → anon 200 +
  katalog Seri 1-12, produksi identik 17/17 (beda 0), anon 404, landing Seri 1-2.
- **Rangkaian 12 seri selesai** (naskah + semai lokal + draf produksi). Sisa pekerjaan pemilik:
  thumbnail 16:10, terbitkan produksi Seri 3-12, learning path Seri 1-12, commit repo.
  Plan: `.hermes/plans/2026-11-30_course-hermes-seri-12.md`.

## Hermes dari Nol, Seri 11: Membangun Ekstensi (2026-11-30, terbit di lokal, draf di produksi, belum commit)

- Course: PAID Rp5.000, Beginner, PUBLIC, 4 Jam (3.773 kata), prasyarat Seri 10 (lokal
  `1796051264758077`, produksi `1796051287451378`). Id lokal `1796052213019087`, id produksi
  `1796052247541384` (draf). Naskah `scripts/data/hermes-seri-11/` (id `hk_`), titik masuk
  `scripts/data/hermes-seri-11-course.ts`.
- 17 modul, 30 soal, lulus 70. Isi: skill vs MCP vs plugin; kerangka plugin
  (`~/.hermes/plugins/<nama>/`, `plugin.yaml`, `register(ctx)`, `ctx.register_tool`), contoh
  `hello_world`, opt-in `plugins.enabled` + `disabled` menang, discovery bundled/user/project/pip,
  project-local tidak dimuat gateway; skema sebagai kontrak (keterangan menentukan pemilihan,
  parameter sedikit), `handler(params, **kwargs)` mengembalikan teks/JSON, galat yang menyebut sebab,
  batas waktu, hasil ringkas, idempoten, uji empat kasus + `validate`/`doctor`; `register_command`
  (kembalikan teks, `resolve_agent_cwd`, kwargs sesi, `dispatch_tool`), `pre_tool_call`
  block/approve/modify + presedensi + timeout, `post_tool_call`, gateway hook `HOOK.yaml`+`handler.py`
  (trusted by placement, hanya gateway), shell hook di `config.yaml`; keamanan (tanpa sandbox, baca
  kode, `requires_env`, pin versi, `hermes security audit`), pengemasan (git `pemilik/repo`, entry
  point pip, `register_skill` → `plugin:skill`, `plugins pack`), kapan berhenti menulis.
- Fakta dicocokkan ke `user-guide/features/plugins`, `developer-guide/plugins`,
  `developer-guide/plugins/public-api`, `user-guide/features/hooks`, plus keluaran
  `hermes plugins --help`, `hermes plugins list`, `hermes security --help`, dan `VALID_HOOKS`.
- Verifikasi: `tsc --noEmit` bersih, `periksa-course.ts 11` masalah 0, jsonb valid, `sequence` 0..16,
  5 section 4/4/4/4/1, prasyarat benar, terbit lokal → anon 200 + katalog Seri 1-11, isi produksi
  identik 17/17, anon 404 di produksi.
- **Belum:** thumbnail 16:10, terbitkan produksi Seri 3-11, learning path Seri 1-11, commit.
  Plan: `.hermes/plans/2026-11-30_course-hermes-seri-11.md`. Berikutnya: 12 Proyek Akhir.

## Hermes dari Nol, Seri 10: Hermes 24 Jam (2026-11-30, terbit di lokal, draf di produksi, belum commit)

- Course: PAID Rp5.000, Beginner, PUBLIC, 4 Jam (4.050 kata), prasyarat Seri 9 (lokal
  `1796050803360070`, produksi `1796050818928372`). Id lokal `1796051264758077`, id produksi
  `1796051287451378` (draf). Naskah `scripts/data/hermes-seri-10/` (id `hj_`), titik masuk
  `scripts/data/hermes-seri-10-course.ts`.
- 17 modul, 30 soal, lulus 70. Isi: gateway sebagai satu proses latar (platform, sesi, cron 60
  detik), VPS vs komputer rumah vs laptop, satu token satu proses; `gateway install` pengguna vs
  `--system`, `loginctl enable-linger`, `journalctl --user -u hermes-gateway -f`, larangan
  `ExecStopPost kill -9`, satu unit per `HERMES_HOME`, container menolak user service; status
  layanan/manual/mati, SIGUSR2 stack dump, restart beradab (drain), `hermes pause/resume`; Docker
  (gambar stateless + `/opt/data`, wizard sekali, `gateway run` + restart policy, port 8642 API +
  health, dashboard 9119, s6 PID 1, upgrade pull/rm/run, volume/izin/`HOME=/opt/data/home`/
  `host.docker.internal`); cadangan (`backup` penuh vs `-q`, `-k` 3, zip berisi `.env`+`auth.json`,
  `import --keep-host`/`--messaging-off`, uji pulih, cron + luar mesin + enkripsi, urutan pindah);
  keamanan (bawaan tolak, `*_ALLOWED_USERS`, pairing 1 jam, mode approval smart/manual/off,
  `HERMES_WRITE_SAFE_ROOT`, env MCP tersaring, `hermes security audit`, dashboard publik wajib auth,
  profil bukan isolasi tenant, SSH tunnel, `API_SERVER_KEY`, daftar go-live).
- Fakta dicocokkan ke `user-guide/messaging`, `user-guide/docker`, `user-guide/backup-and-transfer`,
  `user-guide/security`, `user-guide/multi-profile-gateways`, `features/api-server`,
  `features/web-dashboard`, plus keluaran `hermes gateway --help`, `hermes gateway status`,
  `hermes backup --help`, `hermes import --help`, `hermes security --help`, `hermes monitoring --help`.
- Verifikasi: `tsc --noEmit` bersih, `periksa-course.ts 10` masalah 0, jsonb valid, `sequence` 0..16,
  5 section 4/4/4/4/1, prasyarat benar, terbit lokal → anon 200 + katalog Seri 1-10, isi produksi
  identik 17/17, anon 404 di produksi.
- **Belum:** thumbnail 16:10, terbitkan produksi Seri 3-10, learning path Seri 1-10, commit.
  Plan: `.hermes/plans/2026-11-30_course-hermes-seri-10.md`. Berikutnya: 11 Membangun Ekstensi.

## Hermes dari Nol, Seri 9: Banyak Agent Sekaligus (2026-11-30, terbit di lokal, draf di produksi, belum commit)

- Course: PAID Rp5.000, Beginner, PUBLIC, 4 Jam (4.317 kata), prasyarat Seri 8 (lokal
  `1796050431467060`, produksi `1796050462000366`). Id lokal `1796050803360070`, id produksi
  `1796050818928372` (draf). Naskah `scripts/data/hermes-seri-9/` (id `hi_`), titik masuk
  `scripts/data/hermes-seri-9-course.ts`.
- 17 modul, 30 soal, lulus 70. Isi: `delegate_task` (anak AIAgent konteks baru, hanya ringkasan
  kembali, terminal sendiri, 10 anak paralel bawaan, pegangan langsung vs menunggu, kendali
  lihat/arahkan/hentikan/lanjutkan), arahan wajib memuat lokasi + keadaan + bentuk keluaran, batas
  (tidak bisa bertanya, laporan = klaim, proses latar mati bersama anak, tanpa ingatan/cron, satu
  tingkat); `delegation.model/provider` global + mayoritas token di anak + cache prefiks bersama,
  `max_iterations` 250, `/agents` + Ctrl+T, arahan masuk setelah batch alat, `/review`; papan tugas
  (`kanban.db`, status, tautan induk→anak, komentar sebagai protokol, dispatcher gateway 60 detik,
  `failure_limit` 2, `init/create/watch/list/stats/show/comment/block/request-review/complete`,
  workspace scratch vs `dir:` vs `worktree`, tutup hanya setelah syarat terbukti, `--model`/`--skill`
  per kartu, mode `--goal`); git worktree (`/worktree new`, `hermes -w`, checkpoint per pohon, hook
  git dimatikan, prompt simpan/arsip/buang, sapuan 24/72 jam, `refs/hermes/archive`,
  `worktree list/prune/restore`), plus resep gabungan riset→kartu→worktree→tinjauan.
- Fakta dicocokkan ke `features/delegation.md`, `features/kanban.md`, `user-guide/git-worktrees.md`,
  plus keluaran `hermes kanban --help`, `hermes kanban create --help`, `hermes worktree --help`.
- Verifikasi: `tsc --noEmit` bersih, `periksa-course.ts 9` masalah 0, jsonb valid, `sequence` 0..16,
  5 section 4/4/4/4/1, prasyarat benar, terbit lokal → anon 200 + katalog Seri 1-9, isi produksi
  identik 17/17, anon 404 di produksi.
- **Belum:** thumbnail 16:10, terbitkan produksi Seri 3-9, learning path Seri 1-9, commit.
  Plan: `.hermes/plans/2026-11-30_course-hermes-seri-9.md`. Berikutnya: 10 Hermes 24 Jam.

## Hermes dari Nol, Seri 8: Model, Biaya, dan Profiles (2026-11-30, terbit di lokal, draf di produksi, belum commit)

- Course: PAID Rp5.000, Beginner, PUBLIC, 4 Jam (4.445 kata), prasyarat Seri 7 (lokal
  `1796049724657049`, produksi `1796049765035360`). Id lokal `1796050431467060`, id produksi
  `1796050462000366` (draf). Naskah `scripts/data/hermes-seri-8/` (id `hh_`), titik masuk
  `scripts/data/hermes-seri-8-course.ts`.
- 17 modul, 30 soal, lulus 70. Isi: model utama vs `auxiliary.*` (compression, vision, title,
  approval, review, mcp, voice chat, triage, kanban decomposer, profile describer, curator), `auto`,
  `prefer_fast_model`, `/model --once/--global`, `model_aliases`; empat bentuk penyedia dan kunci di
  `.env` + `${VAR}`; token masuk/keluar, konteks dibaca ulang tiap giliran, cache hilang saat ganti
  model/kunci, `hermes usage` vs panel biaya vs `hermes insights`; model lokal terkelola (llama.cpp)
  dan Ollama (`provider: custom`, `localhost:11434/v1`, tool calling wajib, `num_ctx 64000`,
  `OLLAMA_KEEP_ALIVE`, `HERMES_API_TIMEOUT`); credential pool (strategi, cooldown 1 jam/1 jam/5 menit,
  `hermes auth priority/reset`), `fallback_providers` per giliran + `check --live`, enam kebiasaan
  hemat; profiles (`HERMES_HOME`, alias, `-p`, `profile use`, `--clone`/`--clone-all`, OAuth sekali
  pakai tidak disalin, kanal tidak diklon, export/import/delete).
- Fakta dicocokkan ke `configuring-models.md`, `local-models.md`, `profiles.md`,
  `guides/local-ollama-setup.md`, `credential-pools.md`, `fallback-providers.md`, plus keluaran
  `hermes config get model --json`, `hermes auth list`, `hermes fallback list`, `hermes profile list`.
- Verifikasi: `tsc --noEmit` bersih, `periksa-course.ts 8` masalah 0, jsonb valid, `sequence` 0..16,
  5 section 4/4/4/4/1, prasyarat benar, terbit lokal → anon 200 + katalog Seri 1-8, isi produksi
  byte-identik, anon 404 di produksi.
- **Belum:** thumbnail 16:10, terbitkan produksi Seri 3-8, learning path Seri 1-8, commit.
  Plan: `.hermes/plans/2026-11-30_course-hermes-seri-8.md`. Berikutnya: 9 Banyak Agent Sekaligus.

## Hermes dari Nol, Seri 7: Menyambungkan Layanan Lain (2026-11-30, terbit di lokal, draf di produksi, belum commit)

- Course: PAID Rp5.000, Beginner, PUBLIC, 4 Jam, prasyarat Seri 6 (lokal `1796049349306039`,
  produksi `1796049376972354`). Id lokal `1796049724657049`, id produksi `1796049765035360` (draf).
  Naskah `scripts/data/hermes-seri-7/` (id `hg_`), titik masuk `scripts/data/hermes-seri-7-course.ts`.
- 17 modul, 30 soal, lulus 70, 240 menit. Isi: MCP sebagai protokol dan `hermes mcp serve`; stdio vs
  HTTP vs OAuth (token `~/.hermes/mcp-tokens/`); nama `mcp_<server>_<alat>`, discovery + `list_changed`,
  `/reload-mcp`, toolset `mcp-<server>`; katalog (`hermes mcp catalog|picker|install`, kartu
  `manage_connections`, manifes `optional-mcps/`); `hermes mcp add --url/--command`, `timeout`,
  `connect_timeout`, `idle_timeout_seconds`; keamanan (kode/data/sisipan, Unicode TAG U+E0000–E007F
  disaring, empat cara mengecilkan izin, env stdio tidak diteruskan seluruhnya); jalur bawaan
  (`gws`, `ntn`) vs MCP; contoh Linear/Canva/Airtable/Cloudflare + saringan glob; `login/reauth`,
  `supports_parallel_tool_calls`.
- Fakta dicocokkan ke `features/mcp.md` (repo resmi) + `hermes mcp --help`, `hermes mcp catalog`,
  `hermes mcp list`, `hermes config get mcp`.
- Verifikasi: `tsc --noEmit` bersih, `periksa-course.ts 7` masalah 0, jsonb valid, `sequence` 0..16,
  5 section 4/4/4/4/1, prasyarat benar, terbit lokal → anon 200 + katalog Seri 1-7, isi produksi
  byte-identik, anon 404 di produksi.
- **Belum:** thumbnail 16:10, terbitkan produksi Seri 3-7, learning path Seri 1-7, commit.
  Plan: `.hermes/plans/2026-11-30_course-hermes-seri-7.md`. Berikutnya: 8 Model, Biaya, dan Profiles.

## Redesign panel admin mengikuti landing (2026-11-24 s.d. 25 pagi, Claude Code, lokal, belum commit)

- Tema `admin-editorial` hanya aktif bila `peran === 'admin'`. Brand `#00689d`, aksen `#d1611b`, latar `#d8e2ec`, border kartu `#bccbd9`. Judul memakai Plus Jakarta Sans tebal (juga di aplikasi peserta, halaman publik tetap serif).
- Dashboard pimpinan ditulis ulang total: hero navy ringkas (Pendapatan, Peserta aktif, Peserta baru, Sertifikat terbit, dibanding 30 hari sebelumnya), Tren 12 minggu dengan tab Pendapatan, Perlu tindakan, Corong belajar, Kepuasan peserta, Aktivitas terbaru, Komposisi peserta.
- Sidebar 272 px dan navbar baru (judul grup/menu, pencarian menu `/` atau Ctrl+K). Kepala halaman lain diubah lewat pola di `src/index.css`, ±190 teks kapital dijadikan huruf biasa.
- Halaman yang ditulis ulang: Notifikasi, Analitik & Feedback, Laporan Kelas, Dashboard Kelas (menu baru, `src/admin/pages/ClassDashboard.tsx`), Manajemen Pengguna + detail + tambah/ubah, Mentoring + Detail sesi + Detail tentor, Manajemen Kursus, Jalur Belajar + detail, Gradebook & Penilaian.
- Endpoint baru: `GET /api/admin/pengguna/:id/aktivitas`. Posisi halaman admin disimpan di URL sehingga refresh tetap di tempat.
- Bug data yang ketemu: filter notifikasi lama mencari tipe yang tidak pernah dikirim server, "Komplit" di laporan kelas selalu 0 karena status pendaftaran tidak pernah jadi selesai, "Online live" selalu 0 (`last_active` kosong), "+12% Bulan Ini" teks tetap, tab Kelas di detail pengguna menampilkan seluruh katalog, tab Event selalu kosong, 89 kiriman APPROVED dengan status bot masih `PENDING`.
- Ulasan publik (57, rata-rata 4,96) vs survei ECOL (132, rata-rata 4,86): 55 peserta yang mengisi keduanya memberi 4,96 di publik tetapi 4,84 di ECOL. Disarankan dashboard memakai ECOL, belum diputuskan.
- Database lokal memakai dump produksi `~/Downloads/jago_ai_school_dump.sql` (data pribadi, jangan di-commit). Uji: `tsc` bersih, 594 tes lulus.

## Redesign panel admin: ulasan, sertifikasi B2B, manajemen sekolah (2026-11-25, lokal, belum commit)

- Tiga halaman admin ditulis ulang mengikuti gaya panel: **Rating & Ulasan Kursus**, **Sertifikasi B2B**
  (8 tab, ±4.000 baris; hanya kerangka halaman yang ditulis ulang, isi tab ikut lapisan gaya admin),
  dan **Manajemen Sekolah**. Typecheck bersih dan 594 test lolos; belum di-commit dan belum di-push.
- Data ulasan: 57 ulasan, 53 menunggu moderasi, 4 tampil; rata-rata 4,96 (55 ulasan bintang 5). Angka
  rata-rata di panel samping sebelumnya membulat jadi "5".
- **Manajemen Sekolah** bergantung pada fakta ini: tabel sekolah resmi kosong (0 sekolah, 0 peserta
  tertaut), sedangkan 169 peserta mengisi nama sekolah sendiri dengan ejaan berbeda-beda. Pengelompokan
  (variasi huruf besar, spasi, tanda baca digabung) menghasilkan 40 sekolah; contoh 4 variasi
  "SMK Telkom Purwokerto" = 68 peserta.
- Endpoint admin baru: `GET /api/admin/sekolah-peserta` (pengelompokan isian) dan
  `POST /api/admin/sekolah/:id/tautkan` (tautkan peserta), keduanya di `server/routes/schools.routes.ts`
  dengan aturan di `server/middleware/authorize.ts`. Saat sekolah didaftarkan hanya peserta yang belum
  punya sekolah yang ditautkan; tautan lama tidak ditimpa.
- Lingkungan uji: `http://localhost:3000`, panel `/admin`, API port 3006, database salinan produksi di
  Docker lokal. Uji lokal "Daftarkan" SMKN 1 Suboh menautkan 8 peserta, data uji dihapus lagi.
- Belum dikerjakan (sesi berhenti kena batas 5 jam Claude Code 13:25): menu **Mitra**, Dashboard Mitra,
  Peserta Mitra, Kursus Mitra.

## Lanjutan redesign panel admin: role admin tuntas, sisa peran mitra (2026-11-27, lokal, belum commit)

- Pemeriksaan ulang atas pekerjaan 25 Nov: 36 halaman/komponen admin sudah memakai lapisan gaya
  `.admin-editorial` (brand #00689d, aksen #d1611b, latar #d8e2ec, `.admin-card`, `.admin-hero`),
  plus pemetaan pola lama di `src/index.css` sehingga ±30 halaman ikut berubah tanpa ditulis ulang.
- Dua halaman masih berstatus lama saat diperiksa di browser: kepala **Challenges** dan **Panduan MCP**
  masih berupa kartu putih berisi judul, bukan `admin-page-head` transparan. Keduanya sudah
  diperbaiki 27 Nov (judul `text-3xl` #0a2540, tombol pil, badge pil) dan dibuktikan lewat computed
  style (`backgroundColor rgba(0,0,0,0)`, `border 0px`, `radius 0px`) + tangkapan layar.
- `Tenants` sudah benar walau tanpa kelas `admin-page-head`. `LearningPathPayments` hanya sub-tampilan
  di dalam Jalur Belajar. Modal (`AffiliateModal`, `PromoModal`, `MentorReviewModal`) ikut tema.
- Verifikasi: `npx tsc --noEmit` exit 0; `npx vitest run` 58 berkas / 594 tes lulus; `npm run build`
  sukses; tampilan diperiksa dari build produksi di `http://localhost:3006/admin` (port 3000 dipakai
  render Remotion, sedangkan `vite.config.ts` strictPort).
- Yang masih tersisa: empat halaman peran mitra — `MitraDashboard`, `MitraPeserta`, `MitraKursus`,
  `MitraRekap` (terakhir disentuh 12 Nov). Tema sengaja hanya dipasang bila `peran === 'admin'`, jadi
  membuka gaya baru untuk mitra adalah keputusan pemilik produk yang belum diambil.
- Prosedur dan resep verifikasi disimpan sebagai skill `jagoai-admin-panel-ui` (`jagoai-development`
  sudah mencapai batas 100.000 karakter).

## Peran mitra: perbaikan error, celah akses, dashboard grafik (2026-11-27 siang, Claude Code, lokal, belum commit)

- Halaman Mitra (`src/admin/pages/Tenants.tsx`) di-redesign: kartu per mitra dengan warna aksen, logo, `/slug`, angka peserta/kursus/pengelola.
- `MitraDashboard.tsx` dari sesi Hermes pagi itu gagal kompilasi (`useEffect` tidak diimpor), diperbaiki.
- Celah: `/api/mitra-saya/*` bisa dibaca akun tentor lewat `?mitra=`. Sekarang hanya akun mitra itu dan admin, dua tes baru di `authorize.test.ts` (596 tes lulus).
- Tingkat tuntas mitra dihitung dari materi selesai (`server/routes/mitra.routes.ts`, `server/lib/mitraInsight.ts`), Telkom DigiUP 34/59 pendaftaran (58%).
- Dashboard Mitra punya 5 grafik dengan tombol tabel: status peserta (donut), peserta aktif per minggu, progres per kursus, sebaran skor kuis, pendaftar baru per bulan.

## Kode promo 100% & tab Jalur Belajar (2026-12-01, promo live; tab belum commit)

- Kode gratis kini memakai `promo_codes`, bukan tabel kode akses: kolom `courseid` (NULL = semua kelas) ditambah di `server/db/init/postSchema.ts` (`applyAlways`), dengan `promoBerlakuUntuk()` dan `resolvePromoCode(code, courseId)` di `server/lib/promo.ts`.
- Gerbang `POST /api/courses/:courseId/enroll` (`server/routes/learner/kelas.routes.ts`) membalas `402` bila tanpa kode atau kode hanya memotong sebagian; promo 100% langsung mendaftarkan dengan `source='PROMO'`. Harga selalu dihitung ulang di server.
- Indeks unik `ux_promo_codes_code` dibuat di kolom `code`, bukan `UPPER(code)`: `ON CONFLICT (code)` di seeder gagal dengan indeks ekspresi (`no unique or exclusion constraint matching the ON CONFLICT specification`).
- Kelas uji: "Git & GitHub 101: Dari Kode ke Kolaborasi" id `1796092624389001`, `PAID` 18000, 5 modul, kode `JAGOAI2026` (`maxUses=0`, berlaku s.d. 2030). Bukti live: `Diskon JAGOAI2026 (100%) −Rp 18.000`, `TOTAL BAYAR Gratis`, tombol `DAFTAR GRATIS` → `MODUL 1/5` terbuka; `course_enrollments.source='PROMO'`. Rilis `rel_1796092388185_mf3yn`, commit `ffead91b`.
- Tabel `course_access_codes` / `course_access_redemptions` dan rute `POST /api/courses/:id/redeem-access-code` dihapus (404 di produksi).
- Tab "Jalur Belajar" di `src/learner/pages/courses/Courses.tsx` (status `'jalur'`, `dariJalur()`), datanya `jalurBelajar: [{pathId, pathTitle}]` dari `server/lib/pathMembership.ts` dan `server/routes/learner/lain.routes.ts:296`. Kelas jalur dipisah ke tab, tidak disembunyikan.
- Urutan jalur tidak lagi mengunci: `batchPathLockInfo()` dan `pathOrderBlockMessage()` (`server/lib/pathProgression.ts`) jadi no-op, `applyPathFlow()` (`server/lib/enrollment.ts`) selalu `locked = false`, `isNext` hanya saran; `POST /api/learning-paths/:id/enroll` membuka semua kelas jalur (`openedCourseIds`). 8 berkas berubah (+99/−147), belum di-commit.
- Keputusan yang belum diambil: `maxUses=0` membuat `JAGOAI2026` berlaku tanpa batas kuota; kalau kode hanya untuk peserta webinar tertentu, perlu angka kuota atau tanggal tutup.
