# Format Acuan — Modul "Pemrograman Web" (Webpro) 2026

Naskah rujukan yang dipakai user sebagai contoh format modul PABW.

- **Judul file**: `Modul-Webpro-2026-SI New.docx`
- **Lokasi salinan**: `C:\Users\USER\Downloads\Modul-Webpro-2026-SI New.docx` (unduhan asli)
  dan arsip kerja di `C:\Salman\KULIAH\ASPRAK\modul pabw\referensi\Modul-Webpro-2026-SI New (acuan format).docx`
- **Penyusun**: Robbi Hendriyanto, S.T., M.T. + Tim Asisten Praktikum Pemrograman Web 2026
- **Mata kuliah di naskah**: Pemrograman Web (bukan PABW — hanya formatnya yang dipinjam)
- **Ketua Kelompok Keahlian**: Dr. Sugondo Hadiyoso, S.T., M.T. (NIP 13870076)
- **NIP dosen**: 25850011 | **Tempat/tanggal**: Bandung, 10 Maret 2026
- **Ukuran**: 4.711 baris teks, ±2.600 paragraf teks bersih, **84 gambar**
- **Cakupan**: Modul 0 s/d Modul 13 (13 modul materi + 1 modul pembuka)

## Struktur yang dipakai

Front matter: DAFTAR PENYUSUN -> LEMBAR REVISI -> LEMBAR PERNYATAAN -> DAFTAR ISI -> DAFTAR GAMBAR

Per modul (6 blok berjurur): `X.1 Tujuan`, `X.2 Alat dan Bahan`,
`X.3 Latihan Tugas Pendahuluan`, `X.4 Dasar Teori`, `X.5 Latihan Jurnal`, `X.6 Latihan Tugas Akhir`.

Modul 0 (Running Modul) berisi: Tujuan, Peraturan Praktikum, Penilaian Praktikum.

## Data penilaian & durasi dari Modul 0 acuan

- Praktikum diampu Dosen Kelas + dibantu Asisten Praktikum, di LAB Gedung FIT lantai 2.
- Durasi D3 = 3 jam (150 menit): 50' materi jurnal oleh dosen, 15' Tes Awal/wawancara TP,
  65' Jurnal terbimbing, 20' Tes Akhir.
- Pertemuan: 13x di lab (praktikum rutin) + 1x presentasi Tugas Besar.
- Total nilai praktikum 20%; 1 modul = 1,5384%; TP/Tes Awal 25%, Jurnal 50%, Tes Akhir 25%.
- Maks 2x alpha; terlambat <= 15 menit boleh ikut tanpa tambahan waktu, > 15 menit tidak boleh.
- Praktikum susulan maks 2 modul, syarat rawat inap / surat dinas / surat keterangan orangtua.
- Dilarang memberi/menerima jawaban antar praktikan dan menyebarkan soal pre-test/jurnal/post-test.
- Baik praktikan maupun asisten tidak boleh meminta/memberi tugas tambahan untuk perbaikan nilai.

## Kelebihan yang layak ditiru

- Tiap modul punya 10–15 soal Tugas Pendahuluan dengan kunci jawaban.
- Latihan Jurnal selalu disertai "Kunci Jawaban (Source Code)" lengkap, bukan potongan kode.
- Studi kasus diberi nama produk supaya terasa nyata ("BukuKita", "EduGate").
- Selalu ada catatan keamanan: prepared statement, `password_hash()`, SQL Injection, XSS.
- Tugas Akhir campur: praktik koding + screenshot output, dan esai.

## Cacat — JANGAN ditiru

### Inkonsistensi struktur

- **Modul 9** tidak punya blok Tugas Pendahuluan maupun Latihan Jurnal/Tugas Akhir eksplisit
  (DAFTAR ISI hanya memuat 9.1, 9.2, lalu langsung 9.3.x).
- **Kunci jawaban Tugas Pendahuluan** hanya ada di M1, M2, M7, M8, M10–M13;
  M3, M4, M5, M6, M9 kosong. PABW: harus ADA di semua modul (naskah asprak).
- Penomoran blok tidak seragam: M1–M6 pakai "x.1/x.2/...", M7 ke atas sering Heading2
  tanpa nomor.
- Penomoran sub-bab hilang/lompat: M3 "3.4.1" isinya malah "3.4.1.1"; M5 melompat dari
  "5.4.1.1" ke "5.4.1.3".
- **M11 "11.4.2" dan "11.4.3" judulnya identik** ("Handling Events & Conditional Rendering").
- **M5.2 Alat dan Bahan salah copy-paste dari Modul 6**: isinya menyebut "Berkas Panduan:
  Modul 6 Praktikum – Pengenalan dan Dasar Javascript", dengan paragraf dobel.

### Kesalahan teknis fatal (kalau dipakai praktikan, bikin error)

- M3.4.3: `!DOCTYPE html>` (kurang `<`), `<th>ID</th>` nyempil di atas `<head>`, `<td>` hilang.
- M3.4.4: `value="<?php echo $row['nama']; >"` — kurang `?`, syntax error.
- M4.4.2: `s\ession_destroy();` — ada backslash nyelip.
- M3.4.5: `Function confirmDelete(id)` — JavaScript case-sensitive, harus `function`.
- M4.4.4 mengajarkan login dengan mencocokkan password plain text di query
  (`WHERE email='$email' AND password='$password'`), padahal Latihan Jurnal modul yang sama
  sudah mewajibkan `password_hash()` / `password_verify()`. Kontradiksi + tidak aman.

### Typo konsisten sepanjang dokumen

"Authentikasi" (harusnya Autentikasi), "Backend  API" (spasi dobel), "Event s",
"Mendetsi", "Mengolan", "memcah", "kegunaan dari fungsi".
