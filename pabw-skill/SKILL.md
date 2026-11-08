---
name: pabw-praktikum
description: Use when menulis modul praktikum PABW (Modul 0-12).
version: 4.3.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [pabw, praktikum, asprak, d3si, telkom, laravel, nodejs, php]
    related_skills: [module-authoring, modul-praktikum]
---

# PABW — Modul Praktikum (Peran Asisten Praktikum)

## When to Use

Muat skill ini saat: menyusun atau memperbarui modul praktikum PABW (Modul 0–12), menyunting
naskah modul, membuat gambar modul, mengonversi naskah ke Word, atau menyiapkan proyek induk
Sistem Inventaris Barang untuk keperluan praktikum.

## Konteks

| Item | Nilai |
|---|---|
| Mata kuliah | PABW — Pengembangan Aplikasi Berbasis Web |
| Peran user | Asisten Praktikum (asprak) sekaligus penulis modul praktikum |
| Durasi | 1 semester, 13 pertemuan: Modul 0 (Running Modul) + Modul 1–12 |
| Sumber materi | 66 materi di Praklabs (M1–M6 @6, M7–M12 @5) |
| Naskah | **SATU FILE: PRAKTIKAN** (tanpa kunci). Naskah ASPRAK tidak lagi dibuat |
| Bahasa | Indonesia formal, mahasiswa-facing ("mahasiswa"/"Anda", bukan "kamu"); tanpa emoji |
| Platform | Praklabs — https://praklabs.d3si.top |
| Stack | PHP native OOP/MVC -> Laravel 13 (Eloquent, Blade, Breeze, REST API, PHPUnit, Telescope) -> Node.js (custom middleware, MySQL, REST API, JWT, deploy) |
| Proyek induk | **Sistem Inventaris Barang** (gudang/toko) — satu proyek dipakai M1 s/d M12 |
| Environment | **PC laboratorium** (bukan laptop praktikan). XAMPP **atau** Laragon + MySQL. Node.js untuk M8 ke atas |
| Praklabs vs modul | Isi konten materi di Praklabs = bagian **Dasar Teori** dari dokumen modul |

**Folder kerja**: `C:\Salman\KULIAH\ASPRAK\modul pabw\` — subfolder `praktikan/`,
`referensi/`, `proyek/`, `_gambar/`, `_sumber_v2/`, `_tools/`, plus `README.md`.
Folder `asprak/` kini hanya arsip Modul 0–1.

**Berkas acuan** (muat sesuai kebutuhan):

| Berkas | Isi |
|---|---|
| `references/format-acuan-webpro.md` | struktur + cacat modul Webpro yang harus dihindari |
| `references/template-modul-pabw.md` | kerangka dokumen siap isi |
| `references/peta-12-modul.md` | 66 materi per modul (kerangka isi Dasar Teori) |
| `references/pipeline-produksi.md` | skrip, gambar, docx, pitfalls produksi |
| `references/laravel-proyek-implementasi.md` | memasang fitur di proyek Laravel induk (paket, tabel, controller, view, middleware) |
| `references/revisi-bahasa.md` | prosedur calque terjemahan, aturan tanpa titik koma, daftar frasa yang disetujui user |
| `references/lingkungan-windows.md` | pitfall mesin ini (PHP/MySQL/Composer/Laravel) |
| `referensi/analisis-modul-01-final.md` (folder kerja) | analisis naskah final Modul 1 |
| `referensi/errata-prasyarat-modul-02.md` (folder kerja) | errata Modul 02 yang sudah terkirim |

## Status Produksi & Bahan Mentah

Keadaan per 2026-10-31 (folder kerja `praktikan/`):

| Modul | Naskah | Catatan |
|---|---|---|
| 00 Running Modul | .md + .docx | tanpa materi Praklabs, dari acuan Webpro |
| 01 PHP OOP & MVC | .md + .docx + .pdf | acuan tipografi final (diserahkan 2026-09-21) |
| 02 Memulai dengan Laravel | .md + .docx + .pdf | **acuan FORMAT FINAL** (39 hlm) untuk Modul 03+ |
| 03 Eloquent & Blade | .md + .docx + .pdf | |
| 04 Pengelolaan Data | .md + .docx + .pdf | palet gambar mulai "terang" |
| 05 Login & Dashboard | .md + .docx + .pdf | |
| 06 REST API Laravel | .md + .docx + .pdf | tangkapan layar Postman |
| 07–12 | **belum ditulis** | lihat "Celah pengetahuan M7–M12" di bawah |

**Bahan mentah materi Praklabs**: `pabw\Modul N.txt` (dump teks untuk Modul 4–12, termasuk
M7–M12 yang belum digarap). Ini yang dipakai sebagai sumber Dasar Teori — bukan menyalin ulang
dari LMS. Naskah sumber berpenanda ada di `_sumber_v2\`; gambar kanonik di `_gambar\`.

**`README.md` di folder kerja adalah versi LAMA** (masih menyebut naskah ASPRAK + kunci,
front matter + DAFTAR GAMBAR, "laptop masing-masing praktikan", gambar placeholder). Aturan itu
sudah DICABUT — jangan dipakai sebagai acuan; acuan yang berlaku adalah skill ini. Jangan
menyunting README tanpa izin user, tetapi jangan pernah mengikutinya.

**Versi terpasang di mesin ini** (dipakai untuk blok Alat dan Bahan): PHP 8.3.26, Laravel
Framework 13.33.0 di `proyek\inventaris-laravel`, Node.js v24.15.0 + npm 12.0.2. Perintah
`composer -V` gagal di shell ini (`composer.phar` tidak ketemu di `C:\ProgramData\ComposerSetup\bin`)
— panggil `composer` lewat terminal PowerShell atau `php C:\ProgramData\ComposerSetup\bin\composer.phar`.

### Celah pengetahuan M7–M12 (BELUM ADA di skill)

Modul 07–12 belum pernah dikerjakan, jadi bagian ini **hanya berisi judul materi**
(`references/peta-12-modul.md`) tanpa pengetahuan produksi. Sebelum menulis M7 ke atas, sepakati
dulu dengan user:

- **M7** — alat AI mana yang legal & gratis untuk praktikan (materi menyebut ChatGPT/Claude/
  Copilot tanpa memilih satu); apakah Telescope dipasang di proyek induk atau proyek contoh.
- **M8–M10** — Node.js: versi yang dipatok, module system (ESM vs CommonJS), driver MySQL
  (`mysql2` polos vs ORM), struktur folder, dan pemetaan tabel `barang`/`kategori`/`user` dari
  proyek Laravel. Materi M8 memakai `express` + `mysql2` + `dotenv` + `nodemon`.
- **M11** — PaaS dan basis data cloud yang dipilih (gratis), plus cara praktikan mendapat akun.
- **M12** — stack frontend yang dipakai untuk meng-consume API.

Sesudah satu modul dikerjakan, tambahkan di sini: perintah yang terbukti jalan di mesin ini,
pitfall baru, dan keputusan yang disetujui user — jangan biarkan pengetahuan itu hanya hidup di
folder kerja.

## Struktur Dokumen

Front matter (DAFTAR PENYUSUN, LEMBAR REVISI, LEMBAR PERNYATAAN, DAFTAR ISI) **tidak ada di
dalam naskah modul** — berkas terpisah `_Front Matter (semua modul).docx`. Naskah modul
langsung mulai dari judul `MODUL N — <JUDUL>`. Naskah yang diserahkan juga **tanpa DAFTAR
GAMBAR** dan tanpa catatan internal.

## Struktur Blok per Modul (WAJIB, 6 blok, urutan ini)

```
MODUL [N] — [JUDUL SESUAI PRAKLABS]
  X.1 Tujuan                    3–5 butir "mahasiswa diharapkan dapat..."
  X.2 Alat dan Bahan            PC laboratorium + software + versi EKSPLISIT + dokumen modul
  X.3 Latihan Tugas Pendahuluan 10–15 soal
  X.4 Dasar Teori               tebal; sub-bab bertingkat x.y.z; blok kode lengkap
  X.5 Latihan Jurnal            studi kasus bernama + 3–6 tuntutan teknis
  X.6 Tugas Akhir               2–5 soal, bentuk campuran (mengikuti modul Webpro)
```

**Modul 0 — Running Modul** adalah pengecualian: 0.1 Tujuan, 0.2 Peraturan Praktikum,
0.3 Penilaian Praktikum. Tidak ada Alat/Bahan, Dasar Teori, Jurnal, atau Tugas Akhir.
Modul 0 tidak punya padanan di Praklabs (Praklabs mulai dari Modul 1).

### Isi tiap blok

- **X.1 Tujuan** — 3–5 butir, kata kerja operasional, diawali "Setelah mengikuti praktikum
  ini mahasiswa diharapkan dapat:".
- **X.2 Alat dan Bahan** — hardware: satu baris `Hardware : PC laboratorium.` Software dengan
  versi eksplisit; sebut **XAMPP atau Laragon sama-sama boleh**; sebut berkas panduan.
  Kalau modul melanjutkan proyek sebelumnya, sebut eksplisit ("lanjutan dari proyek Modul N").
- **X.3 Latihan Tugas Pendahuluan** — 10–15 soal, diikuti blok `Jawaban Latihan Tugas
  Pendahuluan` (soal 1–15 lalu jawaban 1–15 sebagai dua daftar terpisah).
- **X.4 Dasar Teori** — blok paling tebal. Tiap konsep disertai contoh kode LENGKAP yang bisa
  dijalankan + rujukan "Gambar x.y". Sertakan catatan keamanan (SQL Injection, XSS,
  password_hash, prepared statement) pada topik yang relevan.
- **X.5 Latihan Jurnal** — satu studi kasus bernama (pakai nama proyek, mis. "MELENGKAPI
  FONDASI SISTEM INVENTARIS BARANG"), dipecah jadi Tugas 1–4, ditutup tabel pengujian URL
  dan satu gambar keluaran yang diharapkan. Setiap `Tugas N` diikuti blok
  `Jawaban Tugas N — <judul>`.
- **X.6 Tugas Akhir** — 2–5 soal; **Modul 03 ke atas: soal ESAI/analisis (tanpa soal koding)**.
  Soal koding praktikan sudah cukup di Latihan Jurnal. Setiap `Soal N` diikuti blok
  `Jawaban Soal N — <judul>`.

## Format Final Acuan (WAJIB — Modul 02, disetujui user 2026-09-28)

Bentuk naskah yang disetujui user untuk Modul 03 ke atas = `praktikan\Modul 02 - Memulai
dengan Laravel.pdf` (39 hlm). Ringkasnya:

- Penomoran berjenjang: blok `1.1`–`1.6` (**selalu 1.x, bukan nomor modul**) → sub-bab
  `1.4.1`–`1.4.6` → anak `a.` `b.` `c.` → anak dari anak `1)` `2)`. Angka `1.x` TIDAK
  boleh dipakai lagi di dalam sub-bab (draf Modul 2 salah di sini; user merapikannya).
- Label `Tugas N —`, `Jawaban Tugas N —`, `Soal N —`, `Jawaban Soal N —` (Calibri Bold
  12 pt). Caption `Gambar <nomor modul>.<urutan> <judul>` (Calibri Italic 9 pt).
- **Jawaban Latihan Jurnal dan Tugas Akhir WAJIB ikut ditulis di naskah** (label
  `Jawaban Tugas N — ...` / `Jawaban Soal N — ...` tepat setelah tiap tugas/soal).
- **Jawaban Tugas Pendahuluan IKUT ditulis** (perubahan kebijakan 2026-10-04; sebelumnya
  "TP tanpa jawaban" DICABUT). Bentuknya satu blok di akhir blok 1.3: daftar soal 1–15, lalu
  baris `Jawaban Latihan Tugas Pendahuluan`, lalu daftar jawaban bernomor 1–15.
  **Jangan menyelipkan jawaban di antara butir soal** — paragraf non-daftar di tengah daftar
  memutus penomoran (butir setelahnya mengulang dari 1). Dua daftar terpisah tetap mulai dari
  1 dan penomoran itu benar.
- Naskah final diserahkan/dikirim user dalam bentuk **PDF** `Modul NN - <Judul>.pdf`.

Rincian lengkap + gaya terukur per tingkat + bentuk tiap bagian:
`references/format-naskah-final-modul-02.md`.

## Format Tipografi Acuan (Modul 1 final, diserahkan 2026-09-21)

Naskah final itu berasal dari naskah kita (182 kalimat identik, 14/14 gambar identik
NCC 1.000) — revisinya tata letak, bukan isi. Aturan yang WAJIB ditiru:

- **Caption gambar inline pada gambarnya**: `Gambar N. x <judul>` (ada spasi setelah titik),
  rata tengah, Calibri Italic 9 pt. **Judul caption = judul sub-bab tempat gambar berada**
  (sebagian kapital penuh persis judul sub-bab, mis. "ALUR KERJA KONSEP MVC", "Router",
  "Database") — bukan judul deskriptif karangan penyusun.
- **Tipografi**: H1 Arial Bold 20 pt; blok x.1–x.6 Arial Bold 16 pt; sub-bab Dasar Teori
  x.y.z Calibri Bold 14 pt; isi Calibri 11 pt; kode Consolas 9 pt berlatar `#F6F8FA`;
  seluruh teks **hitam**; margin 2,5 cm; **tanpa nomor halaman**; ukuran halaman
  **Letter (612x792 pt)**, bukan A4.
- **Daftar bernomor** ditulis sebagai list bernomor, bukan "1. ... " di dalam paragraf.
- Bentuk naskah yang dirujuk contoh: 23 halaman, 12 gambar bernomor + 2 gambar lepas di
  bagian Tugas Akhir.

## Bobot & Waktu

| Item | Nilai |
|---|---|
| Total nilai praktikum | 20% dari nilai mata kuliah |
| 1 modul (1 pertemuan) | 1,5384% — berlaku untuk 13 pertemuan |
| Pembagian dalam 1 modul | Tugas Pendahuluan/Tes Awal 25%, Jurnal 50%, Tugas Akhir 25% |
| Durasi 1 sesi (D3) | 150 menit: 50' materi dosen, 15' Tes Awal/wawancara TP, 65' Jurnal terbimbing, 20' Tugas Akhir |

Angka ini dari Modul 0 acuan Webpro — **konfirmasi ke dosen koordinator PABW** sebelum
dipakai di Modul 0 PABW.

## Aturan Keterhubungan Antar Modul (WAJIB)

Modul harus **bersambung**, bukan 12 latihan lepas:

- Satu **proyek induk** dipakai dari Modul 1 sampai Modul 12; tiap modul menambah lapisan.
- Source code hasil modul sebelumnya dipakai ulang — sebut eksplisit di blok Alat dan Bahan
  dan di awal Dasar Teori.
- Environment (nama database `db_inventaris`, tabel, struktur folder) konsisten lintas modul.
- Saat ganti stack (Laravel M2–M7 -> Node.js M8–M12), modul transisi (M8) wajib menjelaskan
  migrasi/pemetaan proyek, bukan mulai dari nol tanpa penjelasan.
- Modul terakhir (M12) menutup dengan persiapan final project dari proyek yang sama.

## Alur Kerja (disepakati dengan user)

Materi dari Praklabs hanya berisi **TEORI**, jadi Tugas Pendahuluan, Latihan Jurnal, dan
Tugas Akhir SEMUANYA disusun sendiri — diturunkan dari teori yang dikirim + proyek induk.

Siklus per modul (satu modul dulu, review, baru lanjut):

1. User mengirim isi materi Praklabs modul tersebut.
2. **Pastikan kiriman itu benar-benar versi baru** sebelum dipakai. Bila user mengirim ulang
   karena menganggap materinya salah, bandingkan dengan berkas yang sudah ada memakai probe
   frasa: ambil 15–20 kalimat khas dari kiriman, hitung kemunculannya di berkas lama
   (`t.count(frasa)`), lalu simpulkan dari angka. Jangan menilai dari kesan selesai membaca —
   kiriman "terbaru" bisa identik kata per kata dengan berkas lama, dan mengerjakannya ulang
   hanya membuang satu siklus. Probe peka huruf besar-kecil: pakai potongan tanpa huruf awal
   (`praktikum ini membahas...`, bukan `Praktikum ini membahas...`) agar tidak lapor "tidak
   ditemukan" palsu.
3. Susun judul modul + petakan 5–6 judul materi jadi sub-bab Dasar Teori. Jangan mengarang
   judul. Judul resmi diambil dari **daftar materi di LMS**, bukan dari judul di dalam berkas
   materi — keduanya sering berbeda (berkas memakai judul karangan seperti "Pengenalan Proteksi
   Sistem pada Aplikasi Web", LMS memakai "Proteksi Sistem Menggunakan Middleware auth").
4. Urutan penulisan: Tujuan -> Alat dan Bahan -> Tugas Pendahuluan -> Dasar Teori ->
   Latihan Jurnal (+ jawaban) -> Tugas Akhir (+ jawaban). Penomoran mengikuti acuan
   Modul 02 (`references/format-naskah-final-modul-02.md`), bukan karangan sendiri.
5. Cek keterhubungan dengan modul sebelumnya (source code, nama tabel, environment).
6. Simpan ke folder kerja (.md **dan** .docx):
   `praktikan\Modul NN - <Judul> (PRAKTIKAN).md` + `.docx`.
   Berkas sumber berpenanda ditaruh di `_sumber_v2/`. Modul 0 memakai nomor `00`.
7. Di chat tampilkan **RINGKASAN saja** — struktur blok, jumlah soal per blok, daftar gambar,
   dan keputusan desain. JANGAN paste isi modul penuh di chat.
8. Tunggu review user sebelum lanjut ke modul berikutnya.

Modul 0 (Running Modul) tidak butuh materi dari Praklabs — disusun dari acuan Webpro.

## Naskah yang Diserahkan

Hanya **satu naskah: PRAKTIKAN**. Tidak ada naskah ASPRAK, tidak ada front matter, tidak ada
DAFTAR GAMBAR, tidak ada catatan internal.

- **Jawaban Latihan Jurnal dan Tugas Akhir WAJIB disertakan** di dalam naskah (revisi user
  2026-09-28), ditulis dengan label `Jawaban Tugas N — <judul>` / `Jawaban Soal N —
  <judul>` tepat setelah tugas/soalnya. Bentuk dan isinya mengikuti Modul 02 final.
- **Jawaban Tugas Pendahuluan IKUT disertakan** (kebijakan 2026-10-04; aturan lama "TP tanpa
  jawaban" DICABUT). Bentuknya satu blok bernomor di akhir blok X.3: daftar soal 1–15, baris
  `Jawaban Latihan Tugas Pendahuluan`, lalu daftar jawaban 1–15. Penanda `<!--KUNCI-->` …
  `<!--/KUNCI-->` tetap tidak dipakai lagi di berkas sumber.
- Isi jawaban diambil dari eksekusi nyata (keluaran terminal, potongan kode proyek asli,
  tangkapan layar) — bukan karangan.
- Soal harus mandiri; tidak boleh menyisakan rujukan yang hanya dipahami penyusun.

## Menyisir bahasa berlebihan ("lebay")

Saat memeriksa naskah untuk bahasa kiasan/berlebihan, **baca seluruh prosa**, jangan hanya
mengandalkan regex — istilah teknis sah sering tertangkap palsu (`kunci utama`, `kata kunci`,
`mematikan penanda waktu`). Cara yang teruji: buang blok kode dan baris non-prosa (judul, tabel,
`[GAMBAR ...]`, `Gambar N`), simpan sisanya ke berkas sementara, lalu baca berurutan.

Pola yang benar-benar perlu diganti (temuan Modul 03):
- Personifikasi alat/perangkat lunak: "perilaku Composer sering **menyesatkan**" → "perilaku Composer
  pada kasus versi PHP ini tidak selalu seperti yang diharapkan".
- Kiasan pembuka/penutup jalan: "**membuka jalan** bagi atribut ... untuk ikut tersimpan" →
  "sekaligus membuat atribut ... ikut tersimpan".
- Judul kiasan (contoh lama): "Validasi sebagai batas kepercayaan" → "Memvalidasi data dari form".

Kata yang tampak menguatkan tetapi **bukan cacat** bila memang istilah teknis atau penilaian wajar:
`mematikan` (penanda waktu), `lapisan` (pertahanan berlapis), `celah` (keamanan), `penyerang`,
`berpotensi`, `justru`, `terbukti pada pengujian`. Jangan menghapusnya hanya demi gaya.

Setelah mengubah kalimat di `_sumber_v2`, WAJIB jalankan ulang pipeline lengkap lalu ekspor PDF dan
buktikan frasa lama sudah hilang (`t.count("frasa lama") == 0`) — bukan cukup dari berkas `.md`.

**Calque terjemahan** (frasa Indonesia yang terasa hasil translate, mis. "titik tolak proyek",
"berkas yang akan disentuh", "sadar status login") dan **aturan tanpa titik koma** punya prosedur
sendiri beserta daftar frasa yang sudah disetujui user: `references/revisi-bahasa.md`.

## Pitfalls

- **Jangan ubah struktur modul/materi di Praklabs** tanpa instruksi user.
- **Materi kiriman Praklabs bisa berisi blok ganda, campuran stack, dan sisa kalimat proses
  generasi.** Satu kiriman bisa memuat 9 blok untuk 6 judul (versi umum + versi teknis, atau
  versi Node.js/Express + versi HTML/CSS + versi Laravel), ditambah potongan seperti "Karena ini
  tugas generasi konten…" dan "Berikut materi praktikum lengkap dalam format HTML konten bersih".
  Sebelum menulis: hitung kemunculan tiap judul, pilih HANYA versi yang sesuai stack modul,
  buang duplikat dan sisa kalimat itu, dan beri tahu user apa yang dibuang beserta alasannya.
  Menyalin mentah menghasilkan modul yang isinya bertentangan sendiri.
- **Materi Praklabs ditulis untuk proyek contoh, bukan proyek induk.** Materi REST API memakai
  `Product`/`products`, entitas `Mahasiswa`, proyek baru `praktikum-api`, dan jalur Laravel
  10/11 (`app/Exceptions/Handler.php`, `app/Providers/RouteServiceProvider.php`). Setiap nama
  sumber daya, tabel, dan jalur berkas wajib dipetakan ke proyek induk (`barang`, `kategori`,
  `db_inventaris_l13uji`) dan ke bentuk Laravel 13 sebelum ditulis: penanganan galat ada di
  `bootstrap/app.php` → `withExceptions`, bukan `Handler.php`. Menyalin contoh materi apa adanya
  menghasilkan naskah yang bertentangan dengan proyek yang dipakai praktikan sejak Modul 1.
- **Paket starter kit menimpa berkas proyek.** `php artisan breeze:install` menimpa
  `routes/web.php` (rute modul sebelumnya hilang) dan `resources/views/layouts/app.blade.php`
  (view lama `@extends('layouts.app')` + `@yield('isi')` rusak karena layout Breeze berbasis
  komponen `{{ $slot }}`). Cadangkan `app routes resources database config bootstrap composer.json
  composer.lock package.json .env` lebih dulu, lalu pulihkan dan gabungkan. Prosedur lengkap +
  catatan API Laravel 13: `references/laravel-proyek-implementasi.md`.
- **Klaim perilaku dari materi harus diuji, bukan diulang.** Materi Praklabs kadang menyatakan
  hal yang tidak terjadi (mis. "halaman sebelumnya tidak dapat dibuka lewat tombol Back setelah
  logout"). Kenyataannya Back menampilkan cache peramban, sementara permintaan sungguhan tetap
  ditolak 302 ke halaman login. Tulis yang terukur beserta mekanismenya, jangan mengulang klaim
  materi — dan jangan menyimpulkan dari tangkapan layar saja tanpa uji permintaan.
  Klaim lain yang TIDAK berlaku di proyek ini: "tanpa header `Accept: application/json`,
  validasi gagal dijawab 302". Karena `shouldRenderJsonWhen` memaksa JSON untuk seluruh
  `api/*`, statusnya terukur tetap 422 dengan body berkunci `errors`. Klaim 302 itu hanya
  benar untuk rute web yang memakai sesi.
- **`write_file` menolak menimpa berkas yang belum dibaca pada sesi itu**, termasuk stub hasil
  `php artisan make:controller/middleware/migration/seeder`. Alurnya: hapus stub lewat terminal
  (`rm -f <berkas stub>`) lalu tulis berkas baru, atau tulis ke nama sementara lalu `mv`.
  Jangan beralih ke heredoc shell untuk berkas panjang — hasilnya sulit ditinjau ulang.
- **Jangan pakai "Test Akhir"** sebagai nama blok — namanya "Tugas Akhir" (M1–M12).
- **Jangan buat modul terputus** — tiap modul melanjutkan proyek induk yang sama.
- **Jangan memakai angka `1.x` di dalam sub-bab** (`1.1 Konsep dasar MVC` salah) — pakai
  `a.`, `b.`; anak dari anak pakai `1)`, `2)`. Ini yang user rapikan di Modul 02.
- **Banner pembuka sub-bab mudah ikut terpotong** saat blok ditulis ulang dengan skrip: menulis
  `t[:i] + baru + t[j:]` dengan `i` di awal judul (bukan awal banner `===`) menghapus satu baris
  `===` pembuka. Gejalanya `cacat_judul` memuat entri seperti `1\\.4  DASAR TEORI` dan jumlah
  Heading berkurang satu. Selalu sisipkan ulang `====` sebelum judul, lalu cek `cacat_judul == []`.
- **Bentuk Tugas Akhir Modul 03 ke atas: soal ESAI, bukan tugas koding** (keputusan user
  2026-10-04). Soal koding praktikan sudah cukup di Latihan Jurnal; Tugas Akhir berisi 2–3 soal
  esai/analisis yang menuntut penalaran (mis. membandingkan dua pendekatan pengambilan data,
  menganalisis kendali yang belum terlindungi parameter binding), TETAP disertai blok
  `Jawaban Soal N — ...` di bawahnya. Saat mengganti soal Tugas Akhir, ingat blok jawaban lama
  ikut terbuang — tulis ulang jawaban yang sepadan, jangan tinggalkan soal tanpa jawaban.
- **Hindari bahasa kiasan/berlebihan.** Contoh nyata: "Validasi sebagai batas kepercayaan" →
  "Memvalidasi data dari form"; "perilaku Composer sering menyesatkan" → "perilaku Composer pada
  kasus versi PHP ini tidak selalu seperti yang diharapkan"; "membuka jalan bagi atribut ..." →
  "sekaligus membuat atribut ... ikut tersimpan". Selalu ganti dengan pernyataan teknis lugas.
  Cara menyisirnya: bagian "Menyisir bahasa berlebihan (lebay)" di atas.
- **Substitusi regex `\s+` antar kata bisa menelan baris kosong di dalam butir daftar** sehingga
  satu butir pecah jadi dua paragraf dan penomorannya rusak (kasus Modul 05 jawaban TP 12). Setelah
  menyunting, pindai `\n\n {3,}\S` di luar blok kode. Selain itu `pdftotext ... -` ke stdout dipotong
  ±50 ribu karakter, jadi verifikasi frasa harus lewat berkas. Detail: `references/revisi-bahasa.md`.
- **Wajib menulis "PC laboratorium"** pada X.2 (keputusan user 2026-09-26, berlaku semua
  modul). Aturan lama "praktikan membawa laptop masing-masing" sudah DICABUT.
- **Jangan menulis kunci jawaban** — naskah asprak tidak dibuat lagi.
- **Jangan tiru cacat contoh Webpro** (M3–M6, M9 tanpa kunci) — baca
  `references/format-acuan-webpro.md` dulu.
- **Jangan mengarang isi gambar** — jalankan program nyata lalu tangkap keluarannya.
- **Jangan tulis Dasar Teori tanpa contoh kode** yang bisa dijalankan.
- **Scope asprak di Praklabs**: Manajemen Modul, Kelola Tugas Pendahuluan, Kontrol Sesi
  Praktikum, Input Nilai, Kelola Bank Soal. Menu **Kelola Matakuliah TIDAK BOLEH** disentuh.
- **Jangan pakai placeholder nama orang yang salah** — pakai `[nama dosen]`, `[NIP]`,
  `[Ketua Kelompok Keahlian]` sampai user mengisi.
- **Langkah instalasi harus realistis di PC laboratorium** — sebut jalur folder, kebutuhan
  Composer/Node, dan hal yang menuntut hak akses admin.
- **Blok prasyarat sebagai pembuka `1.4` menggeser nomor materi.** Menambah sub-bab pembuka
  (mis. "Pemeriksaan Prasyarat dan Versi Framework", keputusan user 2026-09-28) membuat 6 judul
  materi Praklabs bergeser dari `1.4.1`–`1.4.6` menjadi `1.4.2`–`1.4.7`. Judul materi tidak
  boleh diubah; nomor boleh bergeser asal diberitahukan ke user. Banner judul TANPA nomor
  menghasilkan Heading 2 (setingkat `1.4`), jadi jangan dipakai untuk sub-bab.
- **`_tools/konversi-modul-pabw.py` pernah berputar tanpa henti** bila sebuah baris cocok pola
  AWAL blok kode sekaligus pola AKHIR blok (kasus nyata: baris lanjutan placeholder
  `[GAMBAR 3.3 …]` yang diawali "CREATE TABLE"). Sudah ditambal: blok kosong diperlakukan
  sebagai teks biasa. Bila konversi menggantung lagi, jalankan probe per tahap
  (`references/pipeline-produksi.md` bagian "Konversi menggantung").
- **`vision_analyze` BEKERJA pada model sesi ini** (berbeda dari catatan lama di
  `references/pipeline-produksi.md`) — pakai untuk memeriksa setiap gambar sebelum dipasang:
  ini yang menemukan keluaran Tinker terhapus dan panah diagram menggantung di Modul 03.
- **Anak sub-bab `a.`/`b.`/`c.` dan anak-dari-anak `1)`/`2)` sudah digayakan OTOMATIS** oleh
  `poles_docx()` (gaya paragraf *Anak Sub-bab*, Calibri Bold 12 pt) — dulu dikerjakan manual di
  Word. Yang digayakan hanya baris judul; butir `a.`/`b.`/`c.` di uraian Tugas/Soal tetap
  kalimat biasa. Gaya ini bukan Heading, jadi jumlah Heading 3/4 tidak bertambah. Jumlah baris
  yang digayakan dilaporkan pada kunci `anak_sub_bab` laporan konversi.
- **Word yang sedang membuka .docx membuat hasil konversi/regenerasi tertulis sebagai
  `<nama> (BERISI GAMBAR).docx`** dengan peringatan `[Word masih membuka berkas aslinya]`.
  Tutup Word lalu jalankan `regenerasi-docx.py` sekali lagi, atau salin berkasnya ke nama asli —
  jangan pernah menyerahkan berkas bernama "(BERISI GAMBAR)".
- **Gambar yang lebih tinggi daripada lebarnya berakhir tidak terbaca.** Batas tinggi gambar
  16,5 cm sementara area teks hanya 16,59 cm lebar, jadi PNG dengan rasio tinggi/lebar di atas
  ~1,15 disusutkan sampai teks terminalnya hilang. Jalankan
  `python scripts/audit-gambar.py _gambar/Gambar_N_*.png` SEBELUM konversi, lalu belah yang
  ditandai menjadi beberapa gambar berakhiran huruf (`…b`, `…c`, `…d`) dan tulis placeholder
  `[GAMBAR x.yb — …]` untuk tiap potongan. Resep membelah yang terukur (18 baris per potongan
  keluaran terminal, potong panel kode per method, dan trik memperbesar `ukuran` pada panel kode
  yang sempit) ada di `references/pipeline-produksi.md`. Memperkecil font render tidak menolong
  karena jumlah baris yang menentukan tingginya.
- **Setiap modul yang menambahkan login wajib mencantumkan akun uji + kata sandinya** di jawaban
  Tugas Jurnal. Kata sandi itu hanya ada di seeder; tanpa dicantumkan, praktikan berhenti di
  halaman login. Prosedur: `references/laravel-proyek-implementasi.md` bagian 9.
- **Tabel hanya terbentuk bila baris pemisah `+---+` berdiri tepat di bawah baris judul.** Baris
  kosong di antaranya membuat tabel lolos jadi prosa tanpa peringatan (`'tabel': 0` di laporan).
- **Placeholder gambar berakhiran huruf dulu tidak dikenali** (`[GAMBAR 6.9c — ...]`), sehingga
  tetap lolos sebagai teks mentah ke .docx. `pasang-gambar.py` sudah ditambal: regex menangkap
  `(\d+\.\d+)([a-z]?)` dan penyisipan otomatis `…b.png` dilewati bila placeholder `…b` ditulis
  eksplisit. Akibat sebelumnya: gambar `b` terpasang dua kali (auto + placeholder). Tulis
  placeholder pecahan secara eksplisit (6.9, 6.9b, 6.9c, 6.9d) dan pastikan jumlah baris `![`
  di `.md` sama dengan jumlah placeholder di sumber.
- **Caption gambar pecahan memakai NOMOR INDUK, bukan hurufnya.** Untuk `[GAMBAR 6.19c — …]`
  caption-nya ditulis `Gambar 6.19 <judul>`. Caption `Gambar 6.19c <judul>` tidak cocok dengan
  pola pembaca caption, sehingga placeholder dibuang tanpa gambar dipasang dan konversi tetap
  melaporkan sukses — gejalanya hanya jumlah baris `![` di `.md` yang tidak bertambah. Hitung
  baris `![` setiap kali menambah gambar, jangan percaya pesan "selesai".
- **Panel kode berbaris pendek sulit lulus gerbang rasio gambar.** Tinggi bilah judul dan padding
  tetap, jadi panel sempit bertinggi sedang (mis. `ApiResponse.php`) mudah mencapai h/d 1,16.
  Menaikkan `ukuran` font menurunkan rasio, sedangkan memecah panel lebih banyak justru membuat
  gambar makin sempit dan rasio naik. Urutan yang berhasil: pecah pada batas method, lalu naikkan
  `ukuran` potongan yang masih sempit.
- **Materi Praklabs Modul 6 memakai nama sumber daya lain** (Product, Mahasiswa, proyek baru
  `praktikum-api`) dan menyebut Laravel 10/11. Wajib dipetakan ke proyek induk (barang, kategori,
  Laravel 13, `db_inventaris_l13uji`), bukan disalin mentah.
- **`php artisan make:controller X --api --model=Y` menghasilkan parameter `Y $y`, bukan
  `string $id`.** Route model binding aktif otomatis. Materi umum menampilkan `string $id`, jadi
  kutipan naskah harus mengikuti keluaran nyata di mesin ini.
- **Klaim "tanpa `Accept: application/json` → 302" tidak berlaku untuk `api/*`** bila
  `shouldRenderJsonWhen` dipasang untuk `api/*`. Terukur di Modul 6: tetap 422 dengan body JSON.
  Uji dulu, jangan mengulang klaim materi.
- **Pesan validasi bawaan Laravel berbahasa Inggris.** Set `APP_LOCALE=id` di `.env` dan buat
  `lang/id/validation.php` parsial (hanya aturan yang dipakai, sisanya fallback otomatis). Tanpa
  ini seluruh gambar 422 menampilkan pesan Inggris di naskah berbahasa Indonesia.
- **Aturan `unique` menghitung baris soft delete.** Kode barang yang sudah dihapus lunak tidak
  dapat dipakai ulang (422 "sudah dipakai"). Ini perilaku nyata, bukan kerusakan validasi, dan
  layak ditulis di naskah sebagai temuan.

## Serah Terima ke Penyusun Lain (handover)

Bagian ini untuk penyusun/asprak lain yang melanjutkan modul tanpa didampingi penyusun asli.
Semua yang dibutuhkan ada di skill ini + folder kerja; tidak ada pengetahuan yang disimpan di
kepala orang.

**Urutan baca (jangan dibalik):**

1. `## Konteks` + `## Status Produksi & Bahan Mentah` di berkas ini — apa yang sudah jadi.
2. `references/format-naskah-final-modul-02.md` — bentuk naskah yang disetujui user. Buka juga
   `praktikan\Modul 02 - Memulai dengan Laravel.pdf` sebagai pembanding visual.
3. `references/template-modul-pabw.md` + `references/peta-12-modul.md` — kerangka dokumen dan
   judul materi yang harus dipetakan jadi sub-bab.
4. `references/pipeline-produksi.md` — cara menghasilkan gambar dan .docx.
5. `references/laravel-proyek-implementasi.md` + `references/lingkungan-windows.md` — memasang
   fitur di proyek induk dan pitfall mesin.
6. `## Pitfalls` di berkas ini — 30+ jebakan nyata; baca SEBELUM menulis, bukan sesudah gagal.

**Perintah yang terbukti jalan** (dari folder kerja `C:\Salman\KULIAH\ASPRAK\modul pabw\`):

```
python _tools\konversi-modul-pabw.py "_sumber_v2\Modul NN - ... (SUMBER berpenanda).md" --judul "Modul NN - <Judul> (PRAKTIKAN)"
python _tools\audit-gambar.py _gambar\Gambar_N_*.png         # gerbang rasio, WAJIB sebelum konversi
python _tools\pasang-gambar.py "praktikan\Modul NN - <Judul> (PRAKTIKAN).md" --folder-gambar ../_gambar
python _tools/regenerasi-docx.py "praktikan\Modul NN - <Judul> (PRAKTIKAN).md"
powershell -File _tools\ekspor-pdf-mN.ps1                    # ekspor PDF lewat Word COM
```

Keenam skrip di `scripts\` skill sudah identik dengan `_tools\` folder kerja (per 2026-10-31).
Pada mesin/folder kerja baru, salin dulu seluruh `scripts\*.py` ke `_tools\` — beberapa skrip
memanggil skrip lain lewat jalur `_tools\`.

Catatan: `regenerasi-docx.py` mencari `_tools\konversi-modul-pabw.py` relatif terhadap folder
induknya, jadi **jalankan dari `_tools\` folder kerja**, bukan dari salinan di `scripts\` skill.
Skrip di `scripts\` adalah cermin — setelah menyunting di folder kerja, samakan dengan `cmp`.

**Batas kewenangan** (jangan dilanggar tanpa izin user): struktur & materi di Praklabs tidak
diubah; menu **Kelola Matakuliah** di Praklabs tidak disentuh; modul yang sudah diserahkan ke
pengampu tidak disunting ulang (tulis errata terpisah); `README.md` folder kerja sudah basi;
jangan mengarang isi gambar — jalankan program nyata.

**Yang wajib ditanyakan ke user sebelum menulis Modul 07 ke atas**: alat AI untuk M7, pilihan
Node.js (ESM/CommonJS, driver MySQL), PaaS + DB cloud untuk M11, dan stack frontend M12 — daftar
lengkap di `### Celah pengetahuan M7–M12`.

**Gerbang sebelum modul dinyatakan selesai**: 6 blok berurutan · penomoran 1.x sesuai acuan
Modul 02 · jawaban TP + Jurnal + Tugas Akhir ada · jumlah baris `![` = jumlah placeholder =
jumlah berkas gambar · `audit-gambar.py` lulus · PDF diekspor ke nama sementara lalu diperiksa
jumlah halaman + gambar tertanam · frasa lama sudah 0 kemunculan setelah revisi bahasa.

## Detail produksi & lingkungan

- Skrip pipeline, pembuatan gambar, konversi docx, dan pitfalls-nya:
  `references/pipeline-produksi.md`.
- Implementasi fitur modul di proyek Laravel (pemasangan paket, tabel/kolom, controller, view,
  middleware, bukti uji curl + tangkapan layar alur login):
  `references/laravel-proyek-implementasi.md`.
- PHP/MySQL/Composer/Laravel di mesin ini, cara start MySQL manual, `.env`, uji live Laragon,
  dan verifikasi runtime: `references/lingkungan-windows.md`.
- Skrip bantu siap pakai di `scripts/`: `audit-gambar.py` (gerbang rasio gambar sebelum
  konversi), `konversi-modul-pabw.py`, `pasang-gambar.py`, `regenerasi-docx.py`,
  `render_gambar.py`, `rakit-ringkas.py`. Skrip khusus tiap modul ada di folder kerja
  `_tools/`: `buat-gambar-modulN.py` (mengumpulkan keluaran nyata ke `_gambar/_teks_mN/` lalu
  merender gambar) dan `ekspor-pdf-mN.ps1` (ekspor PDF lewat Word COM).
- **Salinan skrip di `scripts/` WAJIB identik dengan `_tools/`.** Skrip di folder kerja yang
  disunting selama satu modul (batas tinggi gambar, `keepNext` tabel, regex placeholder
  berakhiran huruf, palet tema) lebih baru daripada salinan di skill. Setelah menyunting,
  `cp _tools/*.py scripts/`, lalu buktikan dengan `cmp` per berkas — pernah terjadi salinan skill
  tertinggal dua revisi dan modul berikutnya memakai aturan lama (gambar dipatok 12 cm sehingga
  huruf kode tidak terbaca, tabel tetap terpotong dua halaman).
- Jalankan seluruh skrip Python dengan `python` (venv Hermes). `python3` tidak ada di mesin ini;
  memanggilnya menggagalkan perintah sebelum skrip sempat berjalan.
