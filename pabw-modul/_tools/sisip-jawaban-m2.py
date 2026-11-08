#!/usr/bin/env python3
"""Sisipkan JAWABAN 1.5 (Latihan Jurnal) dan 1.6 (Tugas Akhir) ke naskah final M2.

Berkas sasaran = naskah final yang sudah dirapikan user. Semua keluaran di dalam
jawaban diambil dari eksekusi nyata pada proyek inventaris-laravel (PHP 8.3.26,
Laravel 13.33.0, basis data db_inventaris berisi 3 kategori + 5 barang).

Jalankan dengan python3 (punya python-docx).
"""

import os
import shutil
import sys

from docx import Document
from docx.shared import Cm

DOCX = r"C:\Salman\KULIAH\ASPRAK\modul pabw\Modul 02 - Memulai dengan Laravel (PRAKTIKAN).docx"
CADANGAN = r"C:\Salman\KULIAH\ASPRAK\modul pabw\_sumber_v2\Modul 02 (final user, sebelum jawaban).docx"
GAMBAR = r"C:\Salman\KULIAH\ASPRAK\modul pabw\_gambar"

MODEL_BARANG = """<?php

namespace App\\Models;

use Illuminate\\Database\\Eloquent\\Model;

class Barang extends Model
{
    // Tabel `barang` diwarisi dari proyek Modul 1, bukan bentuk jamak
    // `barangs`, sehingga namanya harus ditulis eksplisit.
    protected $table = 'barang';

    // Tabel barang hanya memiliki kolom created_at (tanpa updated_at),
    // jadi penanda waktu otomatis Eloquent dimatikan.
    public $timestamps = false;

    protected $fillable = [
        'kode_barang',
        'nama_barang',
        'id_kategori',
        'stok',
        'satuan',
        'harga',
    ];
}"""

CONTROLLER_BARANG = """<?php

namespace App\\Http\\Controllers;

use App\\Models\\Barang;

class BarangController extends Controller
{
    public function index()
    {
        $barang = Barang::orderBy('kode_barang')->get();

        return view('barang.index', compact('barang'));
    }

    // create(), store(), show(), edit(), update(), dan destroy() masih kerangka
    // kosong dari make:controller; belum dipakai pada modul ini.
}"""

VIEW_BARANG = """<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <title>{{ config('app.name') }} - Daftar Barang</title>
</head>
<body>
    <h1>{{ config('app.name') }}</h1>

    <h2>Daftar Barang</h2>
    <table border="1" cellpadding="8" cellspacing="0">
        <thead>
            <tr>
                <th>No</th>
                <th>Kode</th>
                <th>Nama Barang</th>
                <th>Stok</th>
                <th>Satuan</th>
                <th>Harga</th>
            </tr>
        </thead>
        <tbody>
            @forelse ($barang as $item)
                <tr>
                    <td>{{ $loop->iteration }}</td>
                    <td>{{ $item->kode_barang }}</td>
                    <td>{{ $item->nama_barang }}</td>
                    <td>{{ $item->stok }}</td>
                    <td>{{ $item->satuan }}</td>
                    <td>Rp{{ number_format($item->harga, 0, ',', '.') }}</td>
                </tr>
            @empty
                <tr><td colspan="6">Belum ada data barang.</td></tr>
            @endforelse
        </tbody>
    </table>
</body>
</html>"""

MODEL_KATEGORI = """<?php

namespace App\\Models;

use Illuminate\\Database\\Eloquent\\Model;

class Kategori extends Model
{
    // Tabel `kategori` diwarisi dari proyek Modul 1.
    protected $table = 'kategori';

    public $timestamps = false;

    protected $fillable = ['nama_kategori', 'keterangan'];
}"""

CONTROLLER_KATEGORI = """<?php

namespace App\\Http\\Controllers;

use App\\Models\\Kategori;

class KategoriController extends Controller
{
    public function index()
    {
        $kategori = Kategori::orderBy('id')->get();

        return view('kategori.index', compact('kategori'));
    }
}"""

VIEW_KATEGORI = """<h2>Daftar Kategori</h2>
<table border="1" cellpadding="8" cellspacing="0">
    <thead>
        <tr>
            <th>No</th>
            <th>ID</th>
            <th>Nama Kategori</th>
            <th>Keterangan</th>
        </tr>
    </thead>
    <tbody>
        @forelse ($kategori as $item)
            <tr>
                <td>{{ $loop->iteration }}</td>
                <td>{{ $item->id }}</td>
                <td>{{ $item->nama_kategori }}</td>
                <td>{{ $item->keterangan }}</td>
            </tr>
        @empty
            <tr><td colspan="4">Belum ada data kategori.</td></tr>
        @endforelse
    </tbody>
</table>"""

ESAI = """Laravel disebut framework opinionated karena keputusan besar sudah ditetapkan oleh kerangka kerjanya, bukan diserahkan kepada penulis kode: struktur direktori app/, routes/, dan resources/, cara mendefinisikan rute, ORM Eloquent, penamaan berkas migrasi, sampai konvensi nama tabel. Dua keuntungannya bagi proyek Sistem Inventaris Barang sampai modul akhir: pertama, pekerjaan berulang menjadi otomatis - model, controller, dan migrasi cukup dibangkitkan satu perintah Artisan, sehingga waktu praktikan tersisa untuk logika bisnis seperti aturan stok minimum dan relasi barang ke kategori; kedua, pertahanan keamanan dasar ikut terbawa, karena Eloquent memakai prepared statement PDO dan Blade meng-escape keluaran secara bawaan. Dua risikonya juga nyata: kurva belajar konvensi - kesalahan sekecil menamai tabel barangs ketika tabel sebenarnya barang membuat data tidak tampil tanpa pesan kesalahan yang jelas - dan ketergantungan pada ekosistem, karena proyek terikat Laravel 13/PHP 8.3 beserta pustaka pihak ketiga seperti Sanctum untuk API, sehingga setiap pemutakhiran versi menuntut pengujian ulang pada seluruh modul.

Kerja sama PSR-4 dan Composer menjelaskan mengapa kelas seperti App\\Http\\Controllers\\BarangController dapat dipanggil tanpa require. PSR-4 menetapkan pemetaan namespace ke folder: pada composer.json proyek ini namespace App\\ dipetakan ke direktori app/, sehingga nama kelas App\\Http\\Controllers\\BarangController selalu beralamat app/Http/Controllers/BarangController.php dan App\\Models\\Barang beralamat app/Models/Barang.php. Composer membaca pemetaan itu, menuliskannya ke vendor/composer/autoload_psr4.php, dan mendaftarkan autoloader sekali saja melalui require vendor/autoload.php di public/index.php. Sejak pendaftaran itu, satu baris use App\\Http\\Controllers\\BarangController; sudah cukup. Konsekuensinya, identitas kelas ditentukan namespace dan bukan letak berkas: memindahkan berkas tanpa menyesuaikan namespace membuat autoloader gagal menemukannya dan muncul Class not found - persis jenis kesalahan yang pernah muncul di Modul 1 ketika path tidak sesuai namespace.

Dari sisi keamanan, Laravel memindahkan tiga pertahanan yang di Modul 1 dikerjakan manual. SQL Injection: pada Modul 1 setiap query harus disiapkan dengan mysqli_prepare lalu diikat dengan bind_param; di Laravel, Eloquent dan query builder selalu memakai prepared statement, dan raw query pun tetap disarankan memakai pengikatan parameter. XSS: di Modul 1 keluaran wajib dibungkus htmlspecialchars() pada setiap echo; di Laravel tanda {{ }} otomatis meng-escape keluaran, sedangkan {{ }} ganda dengan tanda seru dipakai hanya bila teks memang sengaja dipercaya sebagai HTML. CSRF: Modul 1 belum memilikinya sehingga form rentan dikirim dari situs lain; Laravel memasang middleware VerifyCsrfToken pada grup web, jadi setiap POST/PUT/DELETE wajib memuat token dari @csrf, dan permintaan tanpa token ditolak. Rute pada grup api berbeda karena tidak memakai cookie sesi (stateless), sehingga tidak ada CSRF yang perlu dilindungi; penggantinya adalah autentikasi token seperti Sanctum. Kesimpulannya, Laravel mengambil alih pekerjaan berulang dan pertahanan dasar, tetapi tanggung jawab akhir tetap pada penulis kode: memilih kolom yang ditampilkan, menghindari keluaran mentah, serta menjaga berkas .env dan kunci aplikasi tetap rahasia."""

# (penambat, daftar isi) -- isi disisipkan TEPAT SEBELUM paragraf penambat
JAWABAN = [
    ("Tugas 2 — Mengarahkan Laravel", [
        ("judul", "Jawaban Tugas 1 — Audit environment dan instalasi proyek"),
        ("teks", "1. Versi PHP, ekstensi wajib, dan Composer diperiksa lebih dulu; Laravel 13 mensyaratkan PHP 8.3+:"),
        ("kode", "php -v\nPHP 8.3.26 (cli) (built: Sep 23 2025 18:38:53) (ZTS Visual C++ 2019 x64)\n\nphp -m\nbcmath\nctype\njson\nmbstring\nopenssl\npdo_mysql\ntokenizer\nxml\n\ncomposer --version\nComposer version 2.8.11 2025-08-21 11:29:39"),
        ("teks", "Kedelapan ekstensi wajib pada 1.4.1 tersedia, jadi Laravel 13 dapat dipasang. Proyek praktikum dibangkitkan dari document root:"),
        ("kode", "composer create-project laravel/laravel inventaris-laravel\n\nphp artisan --version\nLaravel Framework 13.33.0"),
        ("teks", "Proses pemasangan paket dan penulisan kerangka proyek tampak pada Gambar 2.3; hasilnya direktori inventaris-laravel berisi app/, bootstrap/, config/, database/, public/, resources/, routes/, storage/, .env, dan artisan. Nama aplikasi disetel pada .env, lalu kunci enkripsi dibangkitkan:"),
        ("kode", '# .env\nAPP_NAME="Inventaris Barang - 607012430004"\nAPP_ENV=local\nAPP_DEBUG=true\nAPP_KEY=\n\nphp artisan key:generate\n   INFO  Application key set successfully.'),
        ("teks", "4. Server pengembangan dijalankan dan halaman sambutan Laravel tampil pada peramban (Gambar 2.5). Permintaan GET / dijawab dengan status HTTP 200:"),
        ("kode", "php artisan serve\n   INFO  Server running on [http://127.0.0.1:8000]."),
    ]),
    ("Tugas 3 — Memindahkan satu halaman", [
        ("judul", "Jawaban Tugas 2 — Mengarahkan Laravel ke basis data Modul 1"),
        ("teks", "1. MySQL (Laragon) berjalan pada port 3306 dan basis data db_inventaris warisan Modul 1 tersedia; isinya diperiksa sebelum dipakai:"),
        ("kode", "mysql> USE db_inventaris;\nmysql> SELECT (SELECT COUNT(*) FROM kategori) AS kategori,\n    ->        (SELECT COUNT(*) FROM barang)   AS barang;\n+----------+--------+\n| kategori | barang |\n+----------+--------+\n|        3 |      5 |\n+----------+--------+"),
        ("teks", "2. Tabel users sisa Modul 1 dihapus lebih dulu (langkah 1.4.4 bagian 3.4) supaya migrasi Laravel dapat membuatnya kembali secara lengkap:"),
        ("kode", "DROP TABLE users;"),
        ("teks", "3. Empat variabel DB_ pada .env diarahkan ke basis data Modul 1, lalu cache konfigurasi dibersihkan dan migrasi dijalankan:"),
        ("kode", "# .env\nDB_CONNECTION=mysql\nDB_HOST=127.0.0.1\nDB_PORT=3306\nDB_DATABASE=db_inventaris\nDB_USERNAME=root\nDB_PASSWORD=\n\nphp artisan config:clear\n   INFO  Configuration cache cleared successfully.\n\nphp artisan migrate\n   INFO  Running migrations.\n   0001_01_01_000000_create_users_table .................... DONE\n   0001_01_01_000001_create_cache_table .................... DONE\n   0001_01_01_000002_create_jobs_table ..................... DONE"),
        ("teks", "4. Bukti: tabel kategori (3 baris) dan barang (5 baris) tetap utuh, sedangkan Laravel menambahkan users, cache, cache_locks, jobs, job_batches, failed_jobs, sessions, password_reset_tokens, dan migrations seperti tampak pada phpMyAdmin (Gambar 2.11). Migrasi yang sudah dijalankan tercatat pada tabel migrations (batch 1 untuk users, cache, dan jobs), sehingga menjalankan perintah yang sama sekali lagi tidak mengulanginya:"),
        ("kode", "php artisan migrate\n   INFO  Nothing to migrate."),
        ("teks", "Catatan: tabel personal_access_tokens masuk pada batch 2 karena dibuat belakangan oleh php artisan install:api (lihat Tugas 4)."),
    ]),
    ("Tugas 4 — Menelusuri route, view, dan API", [
        ("judul", "Jawaban Tugas 3 — Memindahkan satu halaman dari native ke Laravel"),
        ("teks", "1. Model dan controller dibangkitkan lewat Artisan, bukan berkas manual:"),
        ("kode", "php artisan make:model Barang\n   INFO  Model [app/Models/Barang.php] created successfully.\n\nphp artisan make:controller BarangController\n   INFO  Controller [app/Http/Controllers/BarangController.php] created successfully."),
        ("teks", "2. Model Barang menuliskan nama tabel secara eksplisit - tabel warisan Modul 1 bernama barang, bukan bentuk jamak barangs - dan mematikan penanda waktu otomatis karena tabel hanya memiliki kolom created_at:"),
        ("kode", MODEL_BARANG),
        ("teks", "3. Method index() mengambil data terurut berdasarkan kode_barang lalu mengopernya ke view:"),
        ("kode", CONTROLLER_BARANG),
        ("teks", "4. View Blade menampilkan kolom No, Kode, Nama Barang, Stok, Satuan, dan Harga; nomor baris memakai $loop->iteration dan harga diformat dengan number_format:"),
        ("kode", VIEW_BARANG),
        ("teks", "5. Rute didaftarkan pada routes/web.php:"),
        ("kode", "use App\\Http\\Controllers\\BarangController;\n\nRoute::get('/barang', [BarangController::class, 'index']);"),
        ("teks", "6. Bukti: http://127.0.0.1:8000/barang menampilkan lima barang warisan Modul 1 (BRG-001 Kertas HVS A4 sampai BRG-005) dengan status HTTP 200 - Gambar 2.16."),
    ]),
    ("Tabel pengujian:", [
        ("judul", "Jawaban Tugas 4 — Menelusuri route, view, dan API"),
        ("teks", "1. route:list menampilkan seluruh rute terdaftar beserta aksi penanganannya; proyek ini memiliki 11 rute, di antaranya rute praktikum:"),
        ("kode", "php artisan route:list\nGET|HEAD  /              routes/web.php:8\nGET|HEAD  barang         BarangController@index\nGET|HEAD  halo           HaloController@index\nGET|HEAD  kategori       KategoriController@index\nGET|HEAD  api/barang     routes/api.php:13\nGET|HEAD  api/kategori   routes/api.php:18\nGET|HEAD  api/user       routes/api.php:8\nGET|HEAD  sanctum/csrf-cookie  sanctum.csrf-cookie\nGET|HEAD  storage/{path} storage.local\nGET|HEAD  up             vendor/laravel/framework/.../ApplicationBuilder.php:224\n\nShowing [11] routes"),
        ("teks", "2. install:api memasang Sanctum, membuat routes/api.php, dan memigrasi tabel personal_access_tokens:"),
        ("kode", "php artisan install:api\n   INFO  API scaffolding installed. Please add the [Laravel\\Sanctum\\HasApiTokens] trait to your User model."),
        ("teks", "3. Perbandingan respons web dan API. Rute web /barang berada pada middleware group web sehingga memakai cookie sesi dan proteksi CSRF, dan jawabannya berupa HTML hasil render Blade berisi tabel lima barang. Rute API /api/barang berada pada middleware group api yang stateless tanpa sesi, dan jawabannya berupa JSON; satu barisnya berbentuk:"),
        ("kode", 'curl http://127.0.0.1:8000/api/barang\n[\n  {\n    "id": 1,\n    "kode_barang": "BRG-001",\n    "nama_barang": "Kertas HVS A4",\n    "id_kategori": 1,\n    "stok": 25,\n    "satuan": "rim",\n    "harga": "55000.00",\n    "created_at": "2026-09-27 09:59:01"\n  },\n  ... lima objek\n]'),
        ("teks", "4. Jumlah baris tabel diperiksa lewat Tinker; hasilnya 5 barang dan 3 kategori, sejalan dengan basis data Modul 1:"),
        ("kode", "php artisan tinker\n> DB::table('barang')->count();\n= 5\n> App\\Models\\Kategori::count();\n= 3"),
    ]),
    ("Soal 2 — Rute web dan rute API", [
        ("judul", "Jawaban Soal 1 — Halaman daftar kategori"),
        ("teks", "a dan b. Model dibangkitkan lewat Artisan (php artisan make:model Kategori), diberi nama tabel eksplisit, dan penanda waktu otomatis dimatikan:"),
        ("kode", MODEL_KATEGORI),
        ("teks", "c. Controller mengoper seluruh kategori ke view, dan view menampilkan kolom No, ID, Nama Kategori, serta Keterangan:"),
        ("kode", CONTROLLER_KATEGORI + "\n\n// resources/views/kategori/index.blade.php (bagian tabel)\n" + VIEW_KATEGORI),
        ("teks", "d. Rute didaftarkan pada routes/web.php:"),
        ("kode", "Route::get('/kategori', [KategoriController::class, 'index']);"),
        ("teks", "Bukti: halaman /kategori menjawab HTTP 200 dan memuat tiga kategori warisan Modul 1 beserta keterangannya - Alat Tulis (Perlengkapan tulis kantor), Elektronik (Perangkat elektronik dan aksesorisnya), dan Rumah Tangga (Perlengkapan kebersihan dan rumah tangga):"),
        ("gambar", ("Gambar_2_17.png", "Gambar 2.17 Jawaban Soal 1 — Halaman Daftar Kategori")),
    ]),
    ("Soal 3 — Analisis arsitektur", [
        ("judul", "Jawaban Soal 2 — Rute web dan rute API untuk data yang sama"),
        ("teks", "Rute API ditambahkan pada routes/api.php; penanganannya cukup mengembalikan larik kategori sebagai JSON:"),
        ("kode", "use App\\Models\\Kategori;\n\nRoute::get('/kategori', function () {\n    return response()->json(Kategori::orderBy('id')->get());\n});"),
        ("teks", "a. Dua perbedaan mendasar rute /kategori dan /api/kategori:"),
        ("teks", "Middleware: /kategori memakai middleware group web (EncryptCookies, StartSession, VerifyCsrfToken, SubstituteBindings), sedangkan /api/kategori memakai middleware group api (throttle 60 permintaan per menit) tanpa middleware sesi. Sesi: /kategori menyimpan keadaan pada cookie sesi sehingga bisa berkembang menjadi fitur login, sedangkan /api/kategori stateless - tidak ada sesi maupun cookie sehingga setiap permintaan berdiri sendiri dan cocok untuk aplikasi lain (aplikasi mobile atau layanan lain). Format respons: /kategori mengembalikan HTML hasil render Blade (text/html), sedangkan /api/kategori mengembalikan JSON (application/json)."),
        ("teks", "b. Rute API tidak perlu perlindungan CSRF karena permintaannya tidak memakai cookie sesi: pemalsuan lintas situs bertumpu pada cookie yang dikirim otomatis oleh peramban, dan tanpa cookie tidak ada kredensial yang bisa dipakai ulang oleh situs penyerang. Rute web sebaliknya bergantung pada cookie sesi, sehingga Laravel memasang middleware VerifyCsrfToken: setiap POST/PUT/DELETE wajib memuat token dari @csrf, dan permintaan tanpa token ditolak. Karena itu rute /kategori sebuah form hanya aman bila memuat @csrf, sedangkan /api/kategori dilindungi dengan kunci API atau token (Sanctum) bila memang perlu autentikasi."),
        ("teks", "c. Bukti keluaran kedua rute: /kategori menghasilkan halaman HTML (Gambar 2.17), sedangkan /api/kategori menghasilkan JSON berikut (Gambar 2.18) dengan header application/json:"),
        ("kode", 'curl http://127.0.0.1:8000/api/kategori\n[{"id":1,"nama_kategori":"Alat Tulis","keterangan":"Perlengkapan tulis kantor"},\n {"id":2,"nama_kategori":"Elektronik","keterangan":"Perangkat elektronik dan aksesorisnya"},\n {"id":3,"nama_kategori":"Rumah Tangga","keterangan":"Perlengkapan kebersihan dan rumah tangga"}]'),
        ("gambar", ("Gambar_2_18.png", "Gambar 2.18 Jawaban Soal 2 — Keluaran JSON /api/kategori")),
    ]),
    ("Gambar hasil pengujian:", [
        ("judul", "Jawaban Soal 3 — Analisis arsitektur (esai)"),
        ("teks", "a. Laravel sebagai framework opinionated, keuntungan, dan risikonya."),
        ("teks", ESAI),
    ]),
]


def main() -> int:
    if not os.path.exists(DOCX):
        print("!! berkas tidak ada:", DOCX)
        return 1
    if not os.path.exists(CADANGAN):
        shutil.copyfile(DOCX, CADANGAN)
        print("cadangan dibuat:", os.path.basename(CADANGAN))

    doc = Document(DOCX)
    gaya = {nama: doc.styles[nama] for nama in
            ("Body Text", "Source Code", "Captioned Figure", "Image Caption")}

    def tambah(penambat, isi):
        for jenis, nilai in isi:
            if jenis == "gambar":
                berkas, caption = nilai
                p = penambat.insert_paragraph_before("", style=gaya["Captioned Figure"])
                p.add_run().add_picture(os.path.join(GAMBAR, berkas), width=Cm(14.82))
                penambat.insert_paragraph_before(caption, style=gaya["Image Caption"])
            elif jenis == "kode":
                for l in nilai.split("\n"):
                    penambat.insert_paragraph_before(l, style=gaya["Source Code"])
            else:
                for potongan in nilai.split("\n\n"):        # teks panjang -> paragraf terpisah
                    p = penambat.insert_paragraph_before(potongan.strip(), style=gaya["Body Text"])
                    if jenis == "judul":
                        for r in p.runs:
                            r.bold = True

    jml = 0
    for awalan, isi in JAWABAN:
        target = next((p for p in doc.paragraphs if p.text.strip().startswith(awalan)), None)
        if target is None:
            print(f"!! penambat tidak ditemukan: {awalan!r}")
            return 1
        tambah(target, isi)
        jml += 1
        print(f"   jawaban disisipkan sebelum: {awalan}")

    doc.save(DOCX)
    print(f"selesai — {jml} jawaban disisipkan ke {os.path.basename(DOCX)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
