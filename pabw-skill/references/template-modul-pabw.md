# Kerangka Modul PABW (6 blok) — siap isi

Dua naskah per modul: **ASPRAK** (dengan kunci) dan **PRAKTIKAN** (tanpa kunci).
Isi sama kecuali bagian kunci jawaban. Output raw text, user copy-paste ke Word.

---

## A. FRONT MATTER (sekali per dokumen, bukan per modul)

```
DAFTAR PENYUSUN
  Robbi Hendriyanto, S.T., M.T.
  Tim Asisten Praktikum Pengembangan Aplikasi Berbasis Web 2026

LEMBAR REVISI
  No | Keterangan Revisi | Tanggal Revisi Terakhir
  1  |                   |

LEMBAR PERNYATAAN
  Saya yang bertanggung jawab di bawah ini:
    Nama              : Robbi Hendriyanto, S.T., M.T.
    NIP               : 25850011
    Mata Kuliah       : Pengembangan Aplikasi Berbasis Web
    Kelompok Keahlian : Applied Information Technology & Multimedia
  Menerangkan dengan sesungguhnya bahwa modul ini telah direview dan akan digunakan
  untuk pelaksanaan praktikum di Semester [ ] sesuai dengan Kurikulum [ ] di
  Laboratorium Praktikum Prodi Sistem Informasi Fakultas Ilmu Terapan Universitas Telkom.
  Bandung, 10 Maret 2026
  Mengetahui,
  Ketua Kelompok Keahlian              Dosen Mata Kuliah
  Dr. Sugondo Hadiyoso, S.T., M.T.     Robbi Hendriyanto, S.T., M.T.
  NIP. 13870076                        NIP 25850011

DAFTAR ISI        (otomatis, sampai level 3)
DAFTAR GAMBAR     Gambar x.y <judul> <halaman>
```

## B. MODUL 0 — RUNNING MODUL

```
MODUL 0 — RUNNING MODUL
  0.1 Tujuan
      1. Memahami peraturan kegiatan praktikum.
      2. Memahami hak dan kewajiban praktikan dalam kegiatan praktikum.
      3. Memahami komponen penilaian kegiatan praktikum.
  0.2 Peraturan Praktikum
      - Pengampu, lokasi, jadwal, perlengkapan wajib
      - Durasi 150 menit dan pembagian waktunya
      - Jumlah pertemuan: 13x lab + 1x presentasi Tugas Besar
      - Aturan kehadiran, keterlambatan, praktikum susulan
      - Larangan (mengubah setting PC, memberi/menyebarkan jawaban, dll.)
  0.3 Penilaian Praktikum
      - Total nilai praktikum, bobot per modul
      - Pembagian TP/Tes Awal, Jurnal, Tugas Akhir
```

## C. MODUL 1–12 — TEMPLATE 6 BLOK

```
MODUL [N] — [JUDUL MODUL SESUAI PRAKLABS]

X.1 TUJUAN
  Setelah mengikuti praktikum ini mahasiswa diharapkan dapat:
  1. [kata kerja operasional + objek konkret]
  2. [...]
  3. [...]

X.2 ALAT DAN BAHAN
  Hardware : Laptop masing-masing praktikan (BUKAN PC lab) — [spek minimum]
  Software : web server lokal XAMPP **atau** Laragon (keduanya boleh), [versi]
             [text editor + versi], [browser], [Postman bila diperlukan]
  Database : [nama database, user, host, port]
  Proyek   : [lanjutan dari proyek Modul N-1 / proyek baru — alasannya]
  Berkas   : Modul [N] Praktikum — [judul]

X.3 LATIHAN TUGAS PENDAHULUAN
  Kerjakan sebelum sesi praktikum.
  1. [soal eksploratif]
     Jawaban: [kunci]          <-- hanya di naskah ASPRAK
  2. [...]
  (10–15 soal)

X.4 DASAR TEORI
  X.4.1 [sub-bab]
     [narasi] + contoh kode lengkap
     [GAMBAR X.1 — deskripsi apa yang harus tampak]
     Gambar X.1 [judul gambar]
     X.4.1.1 [sub-sub-bab]
     X.4.1.2 [...]
  X.4.2 [...]
  (satu sub-bab per materi LMS; tiap konsep ada contoh kode + catatan keamanan bila relevan)

X.5 LATIHAN JURNAL
  [Studi kasus bernama, mis. "Sistem X", lanjutan proyek induk]
  1. [tuntutan teknis]
  2. [...]
  Kunci Jawaban (Source Code)     <-- hanya di naskah ASPRAK
  [kode lengkap per file]

X.6 TUGAS AKHIR
  1. [soal praktik koding + screenshot output]  dan/atau  [soal esai]
  2. [...]
  (2–5 soal)
```

## D. DAFTAR PLACEHOLDER GAMBAR (taruh di akhir naskah)

Supaya user gampang mengejar screenshot:

```
DAFTAR GAMBAR YANG PERLU DIAMBIL
  Gambar x.1 — [apa yang harus tampak]
  Gambar x.2 — [...]
```

## Checklist sebelum menyerahkan modul

- [ ] Judul modul & judul sub-bab Dasar Teori sesuai daftar materi di Praklabs
- [ ] 6 blok lengkap & berjurur (x.1 s/d x.6)
- [ ] Tugas Pendahuluan 10–15 soal; kunci ada di naskah asprak
- [ ] Latihan Jurnal punya "Kunci Jawaban (Source Code)" di naskah asprak
- [ ] Tugas Akhir 2–5 soal, bentuk campuran
- [ ] Modul MELANJUTKAN proyek induk — source code & environment konsisten
- [ ] Semua gambar berupa placeholder deskriptif, TANPA mengarang isi
- [ ] Versi software eksplisit
- [ ] Bahasa formal, tanpa emoji, tanpa slang
- [ ] Tidak ada typo/kode error seperti pada contoh Webpro (lihat `format-acuan-webpro.md`)
