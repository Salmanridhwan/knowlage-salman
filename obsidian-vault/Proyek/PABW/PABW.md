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
| 09 | Dasar Pemrograman Backend dengan Node.js dan MySQL | md, docx, pdf 54 halaman, 34 gambar, rakit 2026-11-22 |

Modul 09 memakai proyek `proyek-node` (Express 5.3.0, mysql2 3.24.6, dotenv 18.0.10, Node v26.13.1, MySQL 8.0.46 lewat Docker `pabw-mysql`) yang membaca basis data `db_inventaris_l13uji` yang sama. Gambar dibuat dari eksekusi nyata: 34 PNG di `_gambar/`, generator `_tools/ambil-keluaran-m9.py`, perakit `_tools/rakit-modul09.sh`. Materi mengikuti daftar Praklabs Modul 9 sehingga bahan `pabw/Modul 8.txt` dipakai sebagai acuan isi dan judul sub-bab diparafrase.

Modul 06 menambahkan dua controller di `app/Http/Controllers/Api/`, kelas `app/Support/ApiResponse.php`, pesan validasi `lang/id/validation.php`, koleksi `postman/inventaris-barang-modul6.postman_collection.json`, dan mengubah `routes/api.php` serta `bootstrap/app.php`. Data proyek tetap 19 barang, 3 kategori, 4 pengguna, total stok 438.

## Keadaan pengetahuan 2026-11-08 (skill v4.3.0)

- Yang lengkap: M0–M6 (struktur 6 blok, format acuan Modul 02, keterhubungan proyek induk M1→M12, pipeline produksi, 30+ pitfall nyata M3–M6, aturan bahasa, implementasi Laravel)
- Yang kosong: **M7–M12 nol pengetahuan produksi**, hanya 30 judul materi di `peta-12-modul.md`; pemetaan "judul Praklabs → sub-bab" untuk M3–M6 juga belum ada di skill
- Empat keputusan yang menahan M7: alat AI untuk M7, ESM vs CommonJS + `mysql2` vs ORM untuk M8, PaaS + DB cloud untuk M11, stack frontend M12
- Skill `pabw-praktikum` naik v4.1.0 → **v4.3.0**: `SKILL.md` 491 baris + 8 referensi + 6 skrip (~118 KB). Empat skrip disamakan dari `_tools/` — `konversi-modul-pabw.py` wajib batas gambar 16,5 cm dan `keepNext` (versi 12 cm + `cantSplit` membuat huruf kode tak terbaca dan tabel pecah dua halaman), `pasang-gambar.py` wajib regex `([a-z]?)`
- Ditambahkan: papan status M00–M06 + lokasi bahan mentah `pabw\Modul N.txt`, versi runtime nyata (PHP 8.3.26, Laravel 13.33.0, Node v24.15.0/npm 12.0.2), catatan `composer -V` gagal di shell ini, `tema="terang"` untuk gambar M4 ke atas, bagian "Serah Terima ke Penyusun Lain"
- `README.md` di folder kerja masih versi lama (minta naskah ASPRAK + kunci, front matter, "laptop praktikan") dan **ditandai BASI**; acuan yang berlaku `SKILL.md`

## Skill terkait

`pabw-praktikum`, `modul-praktikum`.

## Catatan turunan

- [[Peta 13 Pertemuan]] status tiap modul dan struktur naskah

## Langkah berikutnya

- Modul 07 (Laravel Testing dengan AI) belum dibuat. Tunggu kiriman materi Praklabs, lalu sepakati alat AI yang legal dan gratis untuk praktikan.
- Modul 08 adalah titik pindah stack ke Node.js, wajib menjelaskan migrasi proyek bukan mulai dari nol.
