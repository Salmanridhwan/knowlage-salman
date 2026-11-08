# Format Naskah Final — Acuan Modul 02 (disetujui user 2026-09-28)

Sumber yang dibedah:

| Berkas | Isi |
|---|---|
| `praktikan\Modul 02 - Memulai dengan Laravel.pdf` | 39 hlm, 18 gambar, 7 blok jawaban — **acuan final** |
| `Modul 02 - Memulai dengan Laravel.pdf` (akar folder kerja) | 28 hlm, 16 gambar — rapihan penomoran user **sebelum** jawaban |
| `praktikan\Modul 01 - PHP OOP dan Implementasi MVC.pdf` | 23 hlm — acuan tipografi Modul 1 |

Semua modul berikutnya (Modul 03 s/d 12) WAJIB mengikuti bentuk di bawah ini.

## 1. Penomoran berjenjang (hasil rapihan user — bedanya dari draf kita)

| Tingkat | Bentuk | Gaya terukur di PDF |
|---|---|---|
| Judul modul | `MODUL 2 — MEMULAI DENGAN LARAVEL` | Arial Bold 19,9 pt (≈20) |
| Blok | `1.1 TUJUAN` … `1.6 TUGAS AKHIR` | Arial Bold 16,1 pt |
| Sub-bab Dasar Teori | `1.4.1` … `1.4.6` (judul materi Praklabs) | Calibri Bold 13,9 pt (≈14) |
| Anak sub-bab | `a.` `b.` `c.` `d.` `e.` | Calibri Bold 12 pt — **otomatis sejak 2026-09-28** |
| Anak dari anak | `1)` `2)` `3)` | Calibri Bold 12 pt — **otomatis sejak 2026-09-28** |
| Butir tugas/jawaban | `1.` `2.` `3.` daftar bernomor | Calibri 11 pt |
| Label tugas & jawaban | `Tugas N — <judul>` / `Jawaban Tugas N — <judul>` / `Soal N — <judul>` / `Jawaban Soal N — <judul>` | Calibri Bold 12 pt |
| Isi | paragraf Calibri 11 pt; kode/keluaran Consolas 9,1 pt | — |
| Caption gambar | `Gambar 2.5 Verifikasi Instalasi` | Calibri Italic 9,1 pt |

Catatan gaya anak sub-bab (2026-09-28): **tidak perlu lagi di-bold manual di Word.**
`poles_docx()` di `scripts/konversi-modul-pabw.py` memberi gaya paragraf **Anak Sub-bab**
(Calibri Bold 12 pt) pada baris berbentuk `a. <judul>` dan `1) <judul>`. Syarat agar tidak salah
tangkap: barisnya tidak diakhiri tanda baca, tidak memuat butir sejenis di dalamnya (kalimat
panjang hasil gabungan pandoc), dan bukan butir daftar di uraian Tugas/Soal — butir daftar itu
tetap kalimat Calibri 11 pt. Gaya ini BUKAN Heading, jadi jumlah Heading 3 (sub-bab) dan
Heading 4 (Tugas/Soal) tidak berubah; jumlah baris yang digayakan muncul pada kunci
`anak_sub_bab` di laporan konversi. Naskah pertama yang memakainya: Modul 03.

Aturan penting:

- **Nomor blok SELALU `1.1`–`1.6`, bukan nomor modul.** Modul 1 final dan Modul 2 final
  sama-sama memakai `1.1 TUJUAN` … `1.6 TUGAS AKHIR`. Jangan pernah menulis `2.1 TUJUAN`
  di Modul 2 atau `3.1 TUJUAN` di Modul 3.
- **Jangan memakai angka `1.x` lagi di dalam sub-bab.** Draf kita salah di titik ini: di
  dalam `1.4.3` kami menulis `1.1 Konsep dasar MVC` dan `1.2 Alur eksekusi request`;
  rapihan user mengubahnya menjadi `a. Konsep dasar MVC`, `b. Alur eksekusi request dalam
  Laravel`, `c. Pemetaan Komponen Inti MVC`, `d. Routing & Entry Point`, `e. Direktori
  Pendukung`. Begitu pula `1.4.4`: `a. Prinsip Isolasi Konfigurasi` memuat
  `1) Perbedaan .env dan .env.example` dan `2) Memastikan .env diabaikan Git`.
- Nomor gambar = **nomor modul + urutan dalam modul**: `Gambar 2.1` … `Gambar 2.18`
  untuk Modul 2, `Gambar 1.1` … untuk Modul 1.
- Judul caption Dasar Teori = judul sub-bab/anak sub-bab tempat gambar berada; caption
  pada bagian jawaban memakai pola `Output Latihan Jurnal — <objek>` dan
  `Jawaban Soal N — <objek>`.

## 2. Jawaban WAJIB ada di dalam naskah (keputusan user 2026-09-28)

Ini membalik aturan lama ("satu naskah praktikan tanpa kunci"):

- **Latihan Jurnal**: setiap `Tugas N — <judul>` langsung diikuti
  `Jawaban Tugas N — <judul>`. Modul 2: 4 tugas → 4 blok jawaban.
- **Tugas Akhir**: setiap `Soal N — <judul>` langsung diikuti
  `Jawaban Soal N — <judul>`. Modul 2: 3 soal → 3 blok jawaban.
- **Tugas Pendahuluan tetap TANPA jawaban.**
- Isi jawaban = keluaran nyata (`php -v`, `php -m`, `composer --version`,
  `php artisan --version`, `migrate`, `route:list`, Tinker, `curl`), potongan kode asli
  proyek, dan rujukan gambar hasil tangkapan layar. Dilarang mengarang keluaran.
- Akibatnya naskah memanjang jauh: Modul 2 28 hlm → 39 hlm, 16 → 18 gambar.

## 3. Bentuk tiap bagian

- `1.2 ALAT DAN BAHAN`: satu baris `Hardware : PC laboratorium.` lalu `Software :` dengan
  versi eksplisit, ditutup baris `Proyek Lanjutan : <nama proyek> — <keterangan>` +
- kalimat letak folder (`C:\xampp\htdocs\...` atau `C:\laragon\www\...`).
- `1.3 LATIHAN TUGAS PENDAHULUAN`: daftar bernomor 1–15, satu soal satu butir list.
- `1.5 LATIHAN JURNAL`: baris `Studi kasus: <NAMA KAPITAL>` (Calibri 11, tidak bold) +
  satu baris keterangan isi laporan, lalu `Tugas 1`–`Tugas 4` (tiap butir 2–6 langkah),
  tiap tugas diikuti blok jawabannya, ditutup `Tabel pengujian:` (3 kolom:
  URL | Jenis Rute | Yang Harus Tampil) + baris `Catatan:` + satu gambar keluaran.
- `1.6 TUGAS AKHIR`: kalimat pengantar `Kerjakan soal berikut pada proyek <nama> yang
  sama; kumpulkan berkas jawaban, keluaran terminal, dan tangkapan layar.` lalu
  `Soal 1`–`Soal 3`: soal koding ditulis **satu paragraf** dengan butir `a.` `b.` `c.`
  inline dan ditutup tuntutan bukti; satu soal esai 300–400 kata. Setiap soal diikuti
  blok jawabannya.

## 4. Alur kerja user (berlaku mulai Modul 03)

1. Agent menulis naskah (`.md` sumber) dengan penomoran + jawaban sesuai acuan ini.
2. Konversi ke `.docx`, lalu agent/user memeriksa hasilnya; user merapikan di Word bila perlu
   dan mengirim balik naskah final.
3. Bila naskah final user masih belum berjawaban, agent menyisipkan jawaban langsung ke
   `.docx` (prosedur: `references/pipeline-produksi.md`, bagian "Menyisipkan jawaban ke
   naskah final milik user").
4. Bentuk yang diserahkan/dikirim user: **PDF** bernama `Modul NN - <Judul>.pdf`.
