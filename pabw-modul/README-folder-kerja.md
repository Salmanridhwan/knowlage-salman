# Modul Praktikum PABW — 2026

Folder kerja penyusunan modul praktikum **Pengembangan Aplikasi Berbasis Web (PABW)**,
D3 Sistem Informasi, Fakultas Ilmu Terapan, Universitas Telkom.

Peran: Asisten Praktikum (asprak) sekaligus penyusun modul. 13 pertemuan: Modul 0 (Running
Modul) + Modul 1–12.

## Isi folder

    referensi/   Modul "Pemrograman Web" (Webpro) 2026 — acuan FORMAT, bukan isi materi
    asprak/      Naskah ASPRAK   — semua modul ADA kunci jawaban
    praktikan/   Naskah PRAKTIKAN — isi sama, TANPA kunci jawaban
    proyek/      (masih kosong) source code proyek induk Sistem Inventaris Barang

## Struktur naskah (6 blok, mengikuti acuan Webpro)

    Modul 0 — Running Modul : 0.1 Tujuan, 0.2 Peraturan Praktikum, 0.3 Penilaian Praktikum

    Modul 1–12              : x.1 Tujuan
                              x.2 Alat dan Bahan
                              x.3 Latihan Tugas Pendahuluan     (+ kunci: naskah asprak)
                              x.4 Dasar Teori
                              x.5 Latihan Jurnal                (+ kunci: naskah asprak)
                              x.6 Tugas Akhir

Front matter per dokumen: DAFTAR PENYUSUN, LEMBAR REVISI, LEMBAR PERNYATAAN, DAFTAR ISI,
DAFTAR GAMBAR.

Sumber judul blok & sub-bab Dasar Teori: daftar materi di Praklabs (https://praklabs.d3si.top).
Isi konten materi di Praklabs = bagian Dasar Teori dari dokumen modul ini.

## Penamaan & format berkas

Setiap modul menghasilkan 2 naskah x 2 format:

    asprak/Modul 01 - PHP OOP dan Implementasi MVC (ASPRAK).md       <- sumber, mudah di-edit
    asprak/Modul 01 - PHP OOP dan Implementasi MVC (ASPRAK).docx     <- hasil akhir Word
    praktikan/Modul 01 - PHP OOP dan Implementasi MVC (PRAKTIKAN).md
    praktikan/Modul 01 - PHP OOP dan Implementasi MVC (PRAKTIKAN).docx

Alur produksinya:

    _sumber/Modul NN - ... (SUMBER berpenanda).md    <- tulis modul di sini (teks polos)
                    |  python _tools/konversi-modul-pabw.py
                    v
    asprak/ + praktikan/   (.md dan .docx)

Berkas **.md** adalah sumber yang mudah di-edit dan di-diff. Berkas **.docx** adalah
hasil akhir yang diserahkan. Kalau .md diubah, jalankan ulang script konversinya —
jangan pernah mengedit .docx secara langsung.

Bagian yang hanya boleh ada di naskah asprak dibungkus penanda
`<!--KUNCI-->` ... `<!--/KUNCI-->` di berkas sumber; script yang membuangnya dari
naskah praktikan.

## Proyek induk: Sistem Inventaris Barang

Satu proyek dipakai dari Modul 1 sampai Modul 12. Tiap modul menambah lapisan, dan source
code modul sebelumnya dipakai ulang (bukan mulai dari nol):

    M1   struktur MVC native — proyek disiapkan
    M2   dipetakan ke Laravel
    M3   Eloquent + Blade: membaca & menambah data
    M4   update, delete, validasi, relasi
    M5   login, register, middleware auth, dashboard
    M6   REST API (resource controller)
    M7   testing PHPUnit + Telescope
    M8   MIGRASI ke Node.js (modul transisi — wajib jelaskan pemetaan proyek)
    M9   REST API Node.js + validasi + dokumentasi
    M10  JWT + protected routes
    M11  deploy + CORS + database cloud
    M12  frontend consume API + persiapan final project

Kerangka proyek (struktur folder, nama database, skema tabel `barang`/`kategori`/`user`)
disiapkan SEKALIAN saat Modul 1 disusun, bukan sekarang.

## Acuan data front matter (mengikuti modul Webpro)

    Dosen              : Robbi Hendriyanto, S.T., M.T.  (NIP 25850011)
    Kelompok Keahlian  : Applied Information Technology & Multimedia
    Ketua Kelompok Keahlian : Dr. Sugondo Hadiyoso, S.T., M.T.  (NIP. 13870076)
    Mata kuliah        : Pengembangan Aplikasi Berbasis Web
    Kurikulum          : 2024, Semester Ganjil
    Tempat/tanggal     : Bandung, 10 Maret 2026 (mengikuti modul Webpro)

## Acuan penilaian & waktu (dari Modul 0 Webpro)

    Durasi 1 sesi 150 menit: 50' materi dosen, 15' Tes Awal/wawancara TP,
                             65' jurnal terbimbing, 20' Tugas Akhir
    Total nilai praktikum 20% dari nilai mata kuliah; 1 modul = 1,5384%
    Dalam 1 modul: TP/Tes Awal 25%, Jurnal 50%, Tugas Akhir 25%

## Environment praktikan

Laptop masing-masing praktikan (BUKAN PC lab). Web server lokal: XAMPP **atau** Laragon,
keduanya boleh. Database MySQL. Node.js (Modul 8 ke atas) di-install di laptop praktikan.
OS bisa berbeda-beda (Windows/macOS/Linux) — langkah instalasi harus toleran terhadap itu.

## Checklist sebelum modul dianggap selesai

- [ ] 6 blok lengkap dan berjurur (x.1 sampai x.6)
- [ ] Judul blok & sub-bab Dasar Teori sesuai daftar materi di Praklabs
- [ ] Tugas Pendahuluan 10–15 soal; kunci ada di naskah asprak
- [ ] Latihan Jurnal disertai "Kunci Jawaban (Source Code)"
- [ ] Tugas Akhir 2–5 soal (praktik koding dan/atau esai)
- [ ] Modul MELANJUTKAN proyek induk — source code & environment konsisten
- [ ] Semua gambar berupa placeholder deskriptif (screenshot diambil penyusun)
- [ ] Versi software eksplisit; tidak menulis "PC lab" / "40 unit PC"
- [ ] Tidak mengulang cacat contoh Webpro (typo, syntax error, penomoran lompat)
