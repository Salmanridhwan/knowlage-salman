---
project: pabw
tipe: panduan
status: aktif
tanggal: 2026-10-31
folder: C:\Salman\KULIAH\ASPRAK\modul pabw
diperiksa: 2026-10-31
---

# PABW

Asisten praktikum PABW (Pemrograman Aplikasi Berbasis Web). 13 pertemuan, Modul 0 sampai Modul 12.

## Lingkungan

- Proyek induk untuk praktikum: Inventaris Barang
- PC lab memakai Laragon
- Laravel 13 membutuhkan PHP 8.3 ke atas. PHP 8.3.26 sudah ada di PATH user.
- MySQL proyek berjalan di port 3307, basis data `db_inventaris_l13uji`

## Format naskah

- Satu file untuk PRAKTIKAN, diserahkan dalam bentuk PDF
- Naskah ASPRAK tidak dibuat lagi sejak Modul 2, folder `asprak/` hanya arsip Modul 00 dan 01
- Prosa modul tanpa titik koma dan tanpa calque Inggris

## Alur produksi naskah (terverifikasi 2026-10-31)

```
_sumber_v2/Modul NN - ... (SUMBER v2).md      (potongan _mN_bagianK.md digabung)
        |  python _tools/konversi-modul-pabw.py "<sumber>" --judul "Modul NN - ..."
        v
praktikan/Modul NN - ... (PRAKTIKAN).md
        |  python _tools/pasang-gambar.py "<md>"
        v
praktikan/Modul NN - ... (PRAKTIKAN).docx     (lewat regenerasi-docx.py)
        |  powershell -File _tools/ekspor-pdf-mN.ps1
        v
praktikan/Modul NN - ....pdf
```

- `.md` adalah sumber yang mudah diedit dan di-diff, `.docx` adalah hasil akhir yang diserahkan. Jangan mengedit `.docx` langsung.
- Gambar dibuat `_tools/buat-gambar-modulN.py` dari keluaran nyata di `_gambar/_teks_mN/` dan dari berkas proyek apa adanya, bukan tangkapan karangan.
- Sebelum konversi jalankan `scripts/audit-gambar.py` milik skill `pabw-praktikum`. Semua gambar wajib lulus gerbang rasio. Gambar tinggi dipecah dan diberi nama berakhiran huruf.
- Placeholder gambar boleh berakhiran huruf (`[GAMBAR 6.9c — ...]`). `pasang-gambar.py` sudah mengenali akhiran itu dan tidak lagi memasang gambar `b` ganda.
- Judul blok dan sub-bab Dasar Teori mengikuti daftar materi di Praklabs (`https://praklabs.d3si.top`).

## Proyek induk

Sistem Inventaris Barang. Satu proyek dipakai dari Modul 1 sampai 12, tiap modul menambah lapisan, dan source code modul sebelumnya dipakai ulang bukan mulai dari nol. Source code ada di `proyek/inventaris-mvc` (Modul 1) dan `proyek/inventaris-laravel` (Modul 2 sampai 6).

## Modul selesai

| Modul | Judul | Berkas |
|---|---|---|
| 00 | Running Modul | md, docx |
| 01 | PHP OOP dan Implementasi MVC | md, docx, pdf |
| 02 | Memulai dengan Laravel | md, docx, pdf |
| 03 | Laravel Eloquent ORM dan Blade | md, docx, pdf |
| 04 | Pengelolaan Data di Laravel | md, docx, pdf |
| 05 | Laravel Login & Authentication dan Dashboard | md, docx, pdf, 25 gambar |
| 06 | Membangun REST API dengan Laravel | md, docx, pdf 55 halaman, 34 gambar, bahasa disisir 2026-10-31 |

Modul 06 menambahkan dua controller di `app/Http/Controllers/Api/`, kelas `app/Support/ApiResponse.php`, pesan validasi `lang/id/validation.php`, koleksi `postman/inventaris-barang-modul6.postman_collection.json`, dan mengubah `routes/api.php` serta `bootstrap/app.php`. Data proyek tetap 19 barang, 3 kategori, 4 pengguna, total stok 438.

## Skill terkait

`pabw-praktikum`, `modul-praktikum`.

## Catatan turunan

- [[Peta 13 Pertemuan]] status tiap modul dan struktur naskah

## Langkah berikutnya

- Modul 07 (Laravel Testing dengan AI) belum dibuat. Tunggu kiriman materi Praklabs, lalu sepakati alat AI yang legal dan gratis untuk praktikan.
- Modul 08 adalah titik pindah stack ke Node.js, wajib menjelaskan migrasi proyek bukan mulai dari nol.
