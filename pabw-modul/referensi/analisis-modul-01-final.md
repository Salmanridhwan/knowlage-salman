# Analisis Modul 1 Final vs Keluaran Pipeline Kita

Tanggal analisis: 2026-09-26
Berkas yang dianalisis:
- ACUAN (final, diserahkan ke praktikan): `praktikan/Modul 01 - PHP OOP dan Implementasi MVC.pdf`
  (23 halaman, 1.445.869 byte, tertanggal 2026-09-21)
- PEMBANDING (keluaran kita): `praktikan/Modul 01 - PHP OOP dan Implementasi MVC (PRAKTIKAN) (BERISI GAMBAR).docx`
  dan `praktikan/Modul 01 - PHP OOP dan Implementasi MVC (PRAKTIKAN).md`

Metode: teks PDF diekstrak dengan `pdftotext -layout`, gambar diekstrak dengan PyMuPDF,
tipografi diukur lewat span font PDF, lalu dibandingkan pada tingkat kalimat
(difflib, normalisasi artefak: pagar kode, markdown gambar, karakter kotak pohon).

## 1. Kesimpulan utama

PDF final **berasal dari naskah kita**: isinya identik pada tingkat kalimat
(182 kalimat di kedua dokumen; **tidak ada** kalimat yang ditambah maupun dihapus),
dan **seluruh 14 gambar identik** dengan keluaran pipeline kita
(skor korelasi NCC = 1.000 untuk 14/14 gambar; gambar tidak diganti).

Jadi revisi yang Anda lakukan bersifat **tata letak/format**, bukan perubahan isi.

## 2. Perubahan yang Anda lakukan (final vs keluaran kita)

| No | Bagian | Keluaran kita | Modul final (acuan) |
|---|---|---|---|
| 1 | 1.2 Alat dan Bahan | `Hardware : Laptop masing-masing praktikan (bukan PC laboratorium).` | `Hardware : PC laboratorium.` |
| 2 | Caption gambar | 12 caption dikumpulkan di **DAFTAR GAMBAR** di akhir naskah; judul deskriptif | Caption **inline**, diletakkan pada gambar; **judul diganti mengikuti judul sub-bab terkait** |
| 3 | DAFTAR GAMBAR | Ada di akhir naskah | **Dihapus** |
| 4 | Catatan internal | `Berkas gambar sudah tersedia seluruhnya di folder _gambar/ dan sudah tersisip ke dalam naskah ini. Nomor halaman ... ` | **Dihapus** |
| 5 | Daftar bernomor (Tujuan, siklus request-response, penyebab 404) | Ditulis sebagai teks "1. ..." | Menjadi **list bernomor Word** (nomor terpisah dari teks) |

### Pemetaan caption: lama -> baru

| Gambar | Caption kita (lama) | Caption final (acuan) |
|---|---|---|
| 1.1 | Class, Object, Properties, dan Methods | Class, Object, Properties, dan Methods OOP |
| 1.2 | Visibilitas Data (public, protected, private) | *(tetap)* |
| 1.3 | Constructor dan Destructor | *(tetap)* |
| 1.4 | Pewarisan (Inheritance) dan Overriding Method | Pewarisan (Inheritance) dan Overriding |
| 1.5 | Namespace dan autoloader PSR-4 | Namespace dan Autoloader |
| 1.6 | Anatomi arsitektur MVC | **ALUR KERJA KONSEP MVC** |
| 1.7 | Struktur direktori proyek inventaris-mvc | **STRUKTUR DIREKTORI & ARSITEKTUR MVC** |
| 1.8 | Alur request dari peramban menuju index.php melalui router | Alur Request pada Routing |
| 1.9 | Halaman 404 Not Found | **Router** |
| 1.10 | Render view dinamis dengan templating header-konten-footer | Render View |
| 1.11 | Skema dan data awal db_inventaris | **Database** |
| 1.12 | Output yang diharapkan | *(tetap)* |

Pola yang terbaca: caption diseragamkan dengan **judul sub-bab** tempat gambar itu berada
(beberapa ditulis kapital penuh persis seperti judulnya). Format penulisan:
`Gambar 1. 1 <judul>` (ada spasi setelah titik), rata tengah, *italic* 9,1 pt.

## 3. CACAT yang ikut beredar (perlu diperbaiki, bukan dari revisi Anda)

Di **1.6 Tugas Akhir, Soal 1**, contoh format hilang isinya:

- Naskah sumber kita: `Method label() yang mengembalikan string dengan format "KAT-<id> | <namaKategori>".`
- Yang tercetak di PDF final praktikan: `Method label() yang mengembalikan string dengan format "KAT- | ".`

Penyebab: pandoc memperlakukan `<id>` dan `<namaKategori>` sebagai **tag HTML mentah**
sehingga isinya dibuang saat `.md` -> `.docx` (cacat sudah ada di docx kita, bukan terjadi
saat PDF dibuat). Perbaikan untuk modul berikutnya: tulis placeholder di dalam *code span*
(`` `KAT-<id> | <namaKategori>` ``) atau escape `\<id\>`.

Akibat yang sudah terjadi: praktikan menerima contoh format yang tidak bermakna.

## 4. Tipografi final (terukur dari PDF) — ini yang ditiru

| Peran | Font | Ukuran |
|---|---|---|
| Judul modul (H1) | Arial Bold | 19,9 pt |
| Blok x.1–x.6 (H2) | Arial Bold | 16,1 pt |
| Sub-bab Dasar Teori x.y.z (H3) | Calibri Bold | 13,9 pt |
| Isi naskah | Calibri | 11 pt |
| Blok kode | Consolas | 9,1 pt |
| Caption gambar | Calibri Italic | 9,1 pt |

- Latar blok kode: `#F6F8FA` (identik dengan setelan pipeline kita).
- Seluruh teks **hitam** (tanpa heading berwarna).
- Margin kiri/kanan **2,5 cm**.
- **Tanpa nomor halaman**, **tanpa front matter** (DAFTAR PENYUSUN / LEMBAR PERNYATAAN /
  LEMBAR REVISI / DAFTAR ISI tidak ada di naskah modul — terpisah pada
  `_Front Matter (semua modul).docx`).
- Ukuran halaman **Letter (612 x 792 pt = 21,6 x 27,9 cm)**, bukan A4.

## 5. Struktur & kelengkapan yang dipertahankan pada final

- 6 blok berurutan: 1.1 Tujuan, 1.2 Alat dan Bahan, 1.3 Latihan Tugas Pendahuluan,
  1.4 Dasar Teori (6 sub-bab = 6 materi Praklabs), 1.5 Latihan Jurnal, 1.6 Tugas Akhir.
- 1.3: 12 soal, tanpa kunci (naskah praktikan).
- 1.5: "STUDI KASUS — MELENGKAPI FONDASI SISTEM INVENTARIS BARANG" + Tugas 1–4
  + tabel pengujian 5 URL + "Gambar 1. 12 Output yang diharapkan".
- 1.6: 3 soal (2 praktik koding + 1 esai analisis), ditutup baris `Gambar hasil pengujian:`
  lalu 2 gambar tanpa nomor caption.
- Proyek induk dan penamaan tabel/berkas konsisten dengan Modul 1 (db_inventaris,
  inventaris-mvc) — acuan keterhubungan untuk Modul 2–12.

## 6. Dampak untuk Modul 2 dan seterusnya

1. Caption gambar ditulis inline dengan format `Gambar 2. 1 <judul sub-bab>` —
   bukan dikumpulkan di DAFTAR GAMBAR.
2. Naskah yang diserahkan tidak boleh memuat catatan internal
   (mis. "berkas gambar tersedia di folder _gambar/"), DAFTAR GAMBAR, maupun front matter.
3. Daftar bernomor ditulis sebagai list bernomor.
4. Placeholder bersudut `<...>` di prosa wajib di dalam *code span* supaya tidak dimakan pandoc.
5. Gambar tetap dibuat sendiri oleh agen (terbukti dipertahankan pada final).
6. **Perlu keputusan Anda**: baris "Hardware : PC laboratorium." menimpa aturan lama
   ("praktikan membawa laptop masing-masing"). Untuk Modul 2 dan seterusnya ini menentukan,
   karena instalasi Laravel 13 menuntut **PHP 8.3+, Composer, dan unduhan internet**
   di PC laboratorium (hak akses admin, cache Composer, dan koneksi harus dipastikan).
