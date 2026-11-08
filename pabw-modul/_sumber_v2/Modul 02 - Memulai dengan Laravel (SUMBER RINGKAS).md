MODUL 2 — MEMULAI DENGAN LARAVEL


================================================================================
1.1  TUJUAN
================================================================================

Setelah mengikuti praktikum ini mahasiswa diharapkan dapat:

1. Menjelaskan transisi MVC native (Modul 1) ke framework beserta sifat
   opinionated.
2. Memverifikasi versi PHP, ekstensi wajib, Composer, dan autoloading PSR-4.
3. Memasang Laravel via Composer atau Laravel Installer beserta konfigurasi
   awal.
4. Memetakan routing, controller, model, dan view ke struktur direktori
   Laravel.
5. Memindahkan konfigurasi sensitif ke .env, mengamankan APP_KEY, dan
   menghubungkan db_inventaris.
6. Memakai Artisan dan Tinker untuk membangkitkan berkas, memeriksa rute,
   mengelola cache, dan menguji koneksi.


================================================================================
1.2  ALAT DAN BAHAN
================================================================================

Hardware   : PC laboratorium.
Software   : Web server lokal XAMPP atau Laragon dengan PHP 8.3 (minimal 8.3.0),
             Composer 2.8 (atau lebih baru), MySQL/MariaDB 8.0, Visual Studio
             Code + ekstensi PHP Intelephense, peramban (Chrome/Firefox/Edge).
Berkas     : Modul 2 Praktikum — Memulai dengan Laravel.

Proyek Lanjutan : inventaris-laravel — Sistem Inventaris Barang versi Laravel.
Letakkan di dalam document root web server, misalnya C:\xampp\htdocs\inventaris-laravel
atau C:\laragon\www\inventaris-laravel.

Proyek ini melanjutkan inventaris-mvc (Modul 1). Basis data db_inventaris beserta
tabel kategori dan barang dipakai ulang. Jangan hapus hasil Modul 1; modul
berikutnya memakai basis data yang sama.


================================================================================
1.3  LATIHAN TUGAS PENDAHULUAN
================================================================================

Kerjakan sebelum sesi praktikum dan kumpulkan jawabannya kepada asisten
praktikum pada awal sesi.

1.  Apa perbedaan utama framework dan pustaka (library)?
2.  Sebutkan padanan router $_GET['url'] Modul 1 di Laravel dan dua berkas
    rutenya.
3.  Berapa versi PHP minimal untuk Laravel 13 dan apa akibatnya bila versi PHP
    lebih rendah?
4.  Sebutkan minimal enam ekstensi PHP wajib dan fungsi dua di antaranya.
5.  Jelaskan perbedaan vendor/, composer.json, dan composer.lock, serta berkas
    mana yang harus masuk Git.
6.  Jelaskan aturan pemetaan namespace ke direktori pada standar PSR-4.
7.  Kelas App\Services\Barang disimpan di direktori mana bila App\ dipetakan ke
    app/?
8.  Sebutkan tiga penyebab umum error Class not found dan cara memeriksanya.
9.  Jelaskan perbedaan .env dan .env.example serta berkas mana yang tidak boleh
    di-commit.
10. Apa fungsi APP_KEY dan mengapa nilainya berbeda di setiap mesin?
11. Jelaskan perbedaan rute routes/web.php dan routes/api.php ditinjau dari
    sesi, CSRF, dan format respons.
12. Apa itu Tinker dan kapan lebih tepat daripada rute atau controller
    sementara?

================================================================================
1.4  DASAR TEORI
================================================================================

================================================================================
1.4.1  Transisi Native MVC ke Framework & System Prerequisites
================================================================================

(a) Refleksi Arsitektur MVC pada Modul 1

Pada Modul 1 seluruh komponen MVC dibangun manual: router, base controller, koneksi PDO, dan view. Transparan, tetapi berulang:

- Boilerplate: router, koneksi basis data, dan penanganan error ditulis ulang tiap proyek.
- Keamanan manual: SQL Injection, XSS, dan CSRF ditangani sendiri.
- Struktur tidak konsisten sehingga kolaborasi sulit.
- Ekosistem tertutup: pustaka pihak ketiga sulit dipakai.

(b) Pengertian Framework Opinionated

Laravel adalah framework opinionated: konvensi baku untuk penempatan controller, penamaan model, dan migrasi basis data. Kebebasan berkurang, efisiensi naik.

(c) Verifikasi Runtime dan Ekstensi Sistem

Laravel 13 mensyaratkan PHP 8.3 dan ekstensi bawaan; bila satu tidak aktif, aplikasi gagal berjalan.

```
php -v
```

[GAMBAR 2.1 — Tangkapan layar terminal yang menampilkan keluaran perintah php -v,
berupa versi PHP 8.3.26 beserta keterangan build-nya]
Gambar 2.1 Pengecekan Versi PHP

Bila versi di bawah 8.3, perbarui runtime (Laragon: Preferences > PHP; XAMPP: ganti isi folder php); Composer menolak laravel/laravel bila syarat versi belum terpenuhi.

Ekstensi wajib aktif:

- pdo — koneksi basis data (fondasi Modul 1).
- mbstring — string multibyte (UTF-8).
- openssl — enkripsi, hashing, session.
- tokenizer — token kode (Blade).
- xml — data XML.
- ctype — validasi karakter.
- json — enkode/dekode JSON.
- bcmath — aritmetika presisi tinggi.

Semua ekstensi:

```
php -m
```

Saring (Windows):

```
php -m | findstr /I /R "pdo mbstring openssl tokenizer xml ctype json bcmath"
```

Pada Linux/macOS:

```
php -m | grep -E "pdo|mbstring|openssl|tokenizer|xml|ctype|json|bcmath"
```

[GAMBAR 2.2 — Tangkapan layar terminal berisi hasil penyaringan daftar ekstensi,
memperlihatkan bcmath, ctype, json, mbstring, openssl, pdo_mysql, tokenizer, dan
xml sebagai ekstensi yang aktif]
Gambar 2.2 Memeriksa Ekstensi yang Aktif

findstr bersifat substring (xml juga menampilkan xmlreader dan xmlwriter).

Alternatif: phpinfo() via skrip sementara:

<?php
// simpan sebagai info.php lalu akses via browser
phpinfo();
?>

Hapus info.php setelahnya.

Bila belum aktif, hilangkan komentar barisnya di php.ini (php --ini):

```
; Sebelum (tidak aktif)
;extension=pdo_mysql
;extension=mbstring
;extension=openssl
;extension=bcmath

; Sesudah (aktif)
extension=pdo_mysql
extension=mbstring
extension=openssl
extension=bcmath
```

Setelah disimpan, restart layanan web.

Panduan per environment:

- Laragon: versi PHP via Preferences > PHP; ekstensi di php.ini folder versi (mis. bin/php/php8.3/php.ini).
- XAMPP: sunting xampp/php/php.ini lalu restart Apache.
- Laravel Herd: versi PHP dan ekstensi terkelola dari menu Herd.

(d) Composer sebagai Dependency Manager

Composer adalah dependency manager PHP (padanan npm/pip): mengunduh pustaka dari Packagist, dan membangun autoloader sehingga kelas dipanggil tanpa require manual. Verifikasi:

```
composer --version
```

Keluaran benar: "Composer version 2.8.x".

composer.json adalah manifest proyek: identitas, dependensi, konfigurasi autoloading.

```json
{
    "name": "praktikum/inventaris-laravel",
    "description": "Proyek praktikum Sistem Inventaris Barang berbasis Laravel",
    "type": "project",
    "require": {
        "php": "^8.3",
        "laravel/framework": "^13.0"
    },
    "autoload": {
        "psr-4": {
            "App\\": "app/"
        }
    },
    "config": {
        "optimize-autoloader": true
    }
}
```

Elemen penting:

- require — dependensi dan batasan versi (^8.3 berarti minimal 8.3, tidak sampai versi 9).
- autoload — pemetaan namespace ke direktori.
- config — opsi tambahan (optimasi autoloader).

composer install menghasilkan composer.lock dan vendor/. vendor/ tidak masuk Git; yang di-commit composer.json dan composer.lock; composer update mengubah composer.lock.

(e) Autoloading Standar PSR-4

PSR-4 (standar PHP-FIG) memetakan namespace ke struktur direktori. Contoh pemetaan:

```
"autoload": {
    "psr-4": {
        "App\\": "app/"
    }
}
```

Aturan konversinya:

- Namespace App\ dipetakan ke direktori app/.
- Setiap pemisah \ pada namespace menjadi pemisah direktori (/).
- Nama kelas identik dengan nama berkas (peka huruf besar-kecil).

Kelas pada namespace App\Services:

<?php

namespace App\Services;

class Greeter
{
    public function halo(string $nama): string
    {
        return "Halo, {$nama}! Selamat datang di Laravel.";
    }
}

Berkas disimpan pada app/Services/Greeter.php dan dipakai tanpa require:

<?php

require __DIR__ . '/vendor/autoload.php';

use App\Services\Greeter;

$greeter = new Greeter();
echo $greeter->halo('Mahasiswa');
?>

Bila pemetaan autoload diubah, perbarui peta autoloader:

```
composer dump-autoload
```

Kesalahan umum: Class not found akibat path tidak sesuai namespace, nama berkas beda huruf besar-kecil, atau dump-autoload belum dijalankan.

Kesimpulan: transisi ke Laravel memindahkan pekerjaan berulang kepada framework; pondasinya PHP 8.3+, ekstensi wajib, serta Composer dan autoloading PSR-4.

================================================================================
1.4.2  Workflow Instalasi Laravel di Environment Lab
================================================================================

Ketidaksesuaian versi prasyarat adalah penyebab kegagalan instalasi tersering:
PHP 8.3+ (openssl, pdo, mbstring, tokenizer, xml, ctype, json, bcmath), Composer 2.x,
web server lokal atau built-in PHP, MySQL/MariaDB/PostgreSQL/SQLite, serta
Node.js dan NPM untuk kompilasi aset front-end (Vite). Verifikasi dengan php -v dan
composer -V.

Metode 1: Instalasi via Composer Project
Cara standar; konfigurasi global tidak diubah.

Langkah 1: Arahkan terminal ke direktori kerja laboratorium.

```
cd C:\laragon\www
pwd
```

Langkah 2: Jalankan create-project; nama proyek praktikum: inventaris-laravel.

```
composer create-project laravel/laravel inventaris-laravel
```

Untuk versi Laravel tertentu:

```
composer create-project laravel/laravel inventaris-laravel "^13.0"
```

[GAMBAR 2.3 — Tangkapan layar terminal yang menampilkan proses composer
create-project laravel/laravel beserta hasil akhirnya, mulai dari pesan Creating
a "laravel/laravel" project, pembuatan Application key, hingga peringatan sqlite]
Gambar 2.3 Instalasi via Composer Project

Catatan: Application key dan migrasi dibuat otomatis. Peringatan "could not
find driver (Connection: sqlite ...)" berarti sqlite3/pdo_sqlite belum aktif;
instalasi tetap berhasil (sub-bab 1.4.4).

Langkah 3: Periksa isi direktori proyek.

```
cd inventaris-laravel
ls -la
```

Struktur utama: app/, config/, database/, public/, resources/, routes/, .env,
composer.json.

[GAMBAR 2.4 — Tangkapan layar panel Explorer yang memperlihatkan struktur direktori
proyek inventaris-laravel beserta berkas-berkas penting di dalamnya]
Gambar 2.4 Struktur Direktori Proyek

Langkah 4: Konfigurasi environment dan application key.

```
cp .env.example .env
php artisan key:generate
```

Metode 2: Instalasi via Laravel Installer CLI
Lebih ringkas, tetapi pada PC laboratorium bersama metode 1 lebih dianjurkan.

Langkah 1: Instal Laravel Installer global.

```
composer global require laravel/installer
```

Langkah 2: Daftarkan %APPDATA%\Composer\vendor\bin pada PATH lewat System
Properties (butuh hak administrator); bila tidak diizinkan, gunakan metode 1.

Peringatan: restart terminal setelah perubahan PATH.

Langkah 3: Verifikasi installer.

```
laravel --version
```

Langkah 4: Buat proyek baru.

```
laravel new inventaris-laravel
```

Opsi tambahan:

```
laravel new inventaris-laravel --git
laravel new inventaris-laravel --branch=main
```

Opsi Interaktif Setup

1. Framework pengujian: Pest (ringkas, ekspresif) atau PHPUnit (klasik, referensi
   banyak).

```
Which testing framework do you prefer?
  [0] Pest
  [1] PHPUnit
> 1
```

2. Driver database default (SQLite, MySQL, MariaDB, PostgreSQL, SQL Server).

```
Which database will your application use?
  [0] SQLite
  [1] MySQL
  [2] MariaDB
  [3] PostgreSQL
  [4] SQL Server
> 1
```

Installer memperbarui .env dan migrasi otomatis.

```
Would you like to run the default database migrations? (yes/no) [yes]:
> yes
```

3. Starter kit (opsional): kerangka awal dengan autentikasi dan antarmuka siap
   pakai (None, React, Vue, Livewire).

```
Would you like to install a starter kit? (yes/no) [no]:
> no
```

Verifikasi Instalasi
Pastikan proyek berjalan.

1. Masuk ke direktori proyek.

```
cd inventaris-laravel
```

2. Jalankan server pengembangan lokal.

```
php artisan serve
```

3. Akses http://127.0.0.1:8000 di peramban.

4. Halaman sambutan Laravel muncul; instalasi berhasil.

[GAMBAR 2.5 — Tangkapan layar peramban yang menampilkan halaman sambutan Laravel
13 beserta menu dokumentasi dan tautan Laracasts]
Gambar 2.5 Verifikasi Instalasi

Periksa juga daftar rute:

```
php artisan route:list
```

================================================================================
1.4.3  Bedah Arsitektur & Pemetaan Direktori (MVC Mapping)
================================================================================

1. Memahami Konsep MVC

1.1 Konsep dasar MVC
Pola MVC Laravel sama seperti Modul 1: tanggung jawab dipisah agar kode mudah dipelihara.

- Model — data dan interaksi basis data via Eloquent ORM.
- View — antarmuka pengguna via Blade (.blade.php).
- Controller — menerima request, memproses logika, memanggil model, lalu mengembalikan view atau JSON.

1.2 Alur eksekusi request dalam Laravel
Semua request HTTP melewati titik masuk tunggal public/index.php, lalu diteruskan ke routing; berkas ini pada Modul 1 kita tulis sendiri.

[GAMBAR 2.6 — Diagram alur eksekusi request pada Laravel, mulai dari peramban,
public/index.php, bootstrap/app.php, router, controller, model, basis data, view
Blade, hingga respons HTML yang kembali ke peramban]
Gambar 2.6 Alur Eksekusi Request pada Laravel

2. Pemetaan Komponen Inti MVC (Direktori app/ dan resources/)

Komponen | MVC Native (Modul 1) | Laravel 13
---------+------------------------------------------+--------------------------------
Routing  | Router buatan sendiri via $_GET['url']   | routes/web.php & routes/api.php
Controller | Class Controller manual                | App\Http\Controllers\Controller
Model / Database | PDO murni dan query manual       | Eloquent ORM (App\Models)
View | require berkas PHP di folder views/       | Blade (resources/views)
Struktur Folder | Ditentukan sendiri                | Terstruktur baku (app, config, routes, dll.)
Manajemen Dependensi | Manual (require berkas)       | Composer + autoloading PSR-4

[GAMBAR 2.7 — Diagram pemetaan enam komponen MVC native Modul 1 ke padanannya di
Laravel 13, memperlihatkan bahwa konsepnya sama meskipun tempat dan alatnya berbeda]
Gambar 2.7 Pemetaan Komponen Inti MVC

2.1 app/Http/Controllers/ — penanganan request dan logika kontrol
Menampung kelas Controller sebagai perantara request dan logika bisnis: setiap method (action) menangani satu permintaan, memanggil Model, lalu mengembalikan view — bukan kueri PDO mentah seperti Modul 1.

<?php

namespace App\Http\Controllers;

use App\Models\Barang;
use Illuminate\Http\Request;

class BarangController extends Controller
{
    /**
     * Menampilkan daftar barang dari tabel `barang` (warisan Modul 1).
     */
    public function index()
    {
        $barang = Barang::orderBy('kode_barang')->get();

        return view('barang.index', compact('barang'));
    }

    public function show(string $id)
    {
        //
    }
}

[GAMBAR 2.8 — Tangkapan layar editor Visual Studio Code yang menampilkan isi
berkas app/Http/Controllers/BarangController.php beserta nomor barisnya]
Gambar 2.8 Penanganan Request dan Logika Kontrol

2.2 app/Models/ — kelas entitas data (Eloquent ORM)
Kelas Model mewakili tabel basis data tanpa menulis SQL langsung: pengganti PDO murni Modul 1 dan landasan Modul 3.

<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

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
}

Konvensi: nama model tunggal berhuruf kapital dipetakan Eloquent ke tabel bentuk jamak (produk), sehingga tabel warisan Modul 1 bernama barang harus ditulis eksplisit pada $table.

2.3 resources/views/ — penyimpanan tampilan frontend (Blade)
Menampung seluruh berkas tampilan; Blade memadukan HTML dengan data dinamis, kondisi, dan perulangan — pengganti require berkas PHP di folder views/ Modul 1.

```
<!-- resources/views/barang/index.blade.php -->

<h1>Daftar Barang</h1>

<ul>
    @foreach ($barang as $item)
        <li>{{ $item->nama_barang }} - Rp {{ number_format($item->harga, 0, ',', '.') }}</li>
    @endforeach
</ul>
```

{ ... } menampilkan data dengan escaping otomatis (anti-XSS) dan @foreach untuk perulangan; di Modul 1 keduanya masih manual.

3. Routing & Entry Point (Direktori routes/ dan public/)

3.1 routes/web.php — routing berbasis sesi/browser
Rute permintaan peramban: grup middleware web yang mengaktifkan sesi, perlindungan CSRF, dan cookie terenkripsi, serta mengembalikan HTML.

<?php

use App\Http\Controllers\BarangController;
use Illuminate\Support\Facades\Route;

Route::get('/', function () {
    return view('welcome');
});

Route::get('/barang', [BarangController::class, 'index']);
Route::get('/barang/{id}', [BarangController::class, 'show']);

3.2 routes/api.php — routing stateless untuk REST API
Rute keperluan API: stateless (tanpa sesi), berada dalam grup middleware api, dan mengembalikan JSON — fondasi REST API modul lanjutan.

<?php

use App\Models\Barang;
use Illuminate\Support\Facades\Route;

Route::get('/barang', function () {
    return response()->json(Barang::orderBy('kode_barang')->get());
});

[GAMBAR 2.9 — Tangkapan layar peramban yang menampilkan respons JSON dari rute
/api/barang, berisi lima objek barang dengan kunci id, kode_barang, nama_barang,
id_kategori, stok, satuan, dan harga]
Gambar 2.9 Routing Stateless untuk REST API

Salah menempatkan rute (HTML di api.php atau sebaliknya) merupakan sumber bug pemula.

Catatan Laravel 13: sejak Laravel 11 routes/api.php tidak dibuat otomatis. Jalankan dari direktori proyek:

```
php artisan install:api
```

Perintah itu membuat routes/api.php, memasang Sanctum, dan menjalankan migrasi tabel personal_access_tokens.

3.3 public/index.php — single entry point
Titik masuk tunggal seluruh permintaan HTTP: memuat autoloader Composer, menginisialisasi application kernel, dan mengirimkan respons kembali.

<?php

define('LARAVEL_START', microtime(true));

require __DIR__.'/../vendor/autoload.php';

$app = require_once __DIR__.'/../bootstrap/app.php';

$kernel = $app->make(Illuminate\Contracts\Http\Kernel::class);

$response = $kernel->handle(
    $request = Illuminate\Http\Request::capture()
)->send();

$kernel->terminate($request, $response);

public/ satu-satunya direktori yang terekspos ke internet: web server diarahkan ke sana agar .env dan vendor/ aman — via .htaccess di Modul 1, via virtual host di Laravel.

4. Direktori Pendukung

4.1 config/ — pengaturan terpusat
Berkas konfigurasi (database.php, session.php, mail.php) yang nilainya diambil dari .env lewat fungsi env() — pengganti config/config.php Modul 1.

4.2 database/ — manajemen skema basis data
Tiga sub-direktori penting:

- database/migrations/ — kontrol versi skema tabel.
- database/seeders/ — data awal atau data uji.
- database/factories/ — data dummy untuk pengujian.

<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    public function up(): void
    {
        Schema::create('produk', function (Blueprint $table) {
            $table->id();
            $table->string('nama');
            $table->integer('harga');
            $table->integer('stok')->default(0);
            $table->timestamps();
        });
    }
};

4.3 storage/ — penyimpanan runtime
Berkas yang dihasilkan saat aplikasi berjalan:

- storage/framework/cache/ — cache aplikasi.
- storage/framework/sessions/ — sesi pengguna.
- storage/logs/ — log untuk debugging.
- storage/app/public/ — unggahan publik setelah php artisan storage:link.

storage/ dan bootstrap/cache/ wajib berizin tulis; galat saat aplikasi dimulai biasanya berasal darinya.

================================================================================
1.4.4  Manajemen Environment (.env) & Security Base
================================================================================

1. Prinsip Isolasi Konfigurasi

Laravel memisahkan konfigurasi umum dari konfigurasi spesifik lingkungan melalui berkas .env.

1.1 Perbedaan .env dan .env.example

- .env — nilai nyata di mesin lokal berisi kredensial rahasia (password basis data, kunci enkripsi, API key); wajib diabaikan Git dan tidak dibagikan.
- .env.example — template nama variabel tanpa nilai rahasia; wajib di-commit.

Setelah git clone, salin .env.example menjadi .env.

1.2 Memastikan .env diabaikan Git
Laravel menyertakan .env di dalam .gitignore. Verifikasi:

```
cat .gitignore
```

Pastikan terdapat baris:

```
.env
.env.backup
.phpunit.result.cache
```

Pastikan .env.example muncul, .env tidak:

```
git ls-files | grep "env"
```

2. Konfigurasi Identitas & Enkripsi Aplikasi

Konfigurasikan nama aplikasi, mode lingkungan, dan kunci enkripsi.

2.1 Menyiapkan berkas .env
Buat berkas .env dari template:

```
cp .env.example .env
```

2.2 Memahami variabel inti identitas
Tiga variabel teratas .env:

```
APP_NAME="Praktikum Sistem Inventaris Barang"
APP_ENV=local
APP_DEBUG=true
```

[GAMBAR 2.10 — Tangkapan layar editor kode yang menampilkan berkas .env proyek
inventaris-laravel pada bagian identitas aplikasi, memuat APP_NAME, APP_ENV,
APP_KEY yang sudah terisi, dan APP_DEBUG beserta nilai bawaan lainnya]
Gambar 2.10 Konfigurasi Identitas dan Enkripsi Aplikasi

- APP_NAME — nama aplikasi di antarmuka; pakai tanda kutip ganda bila berspasi.
- APP_ENV — mode lingkungan aktif: local, production, testing.
- APP_DEBUG — true menampilkan halaman error detail; false menyembunyikannya.

Peringatan: di produksi APP_ENV harus production dan APP_DEBUG harus false; jika tidak, kode, basis data, dan kredensial terbuka.

2.3 Membuat kunci enkripsi (APP_KEY)
APP_KEY mengenkripsi session dan cookie; bila kosong, jalankan dari root proyek:

```
php artisan key:generate
```

Laravel menghasilkan string acak 32 byte base64 untuk APP_KEY:

```
APP_KEY=base64:x1wYc4F7vN2mP9qRsT8uV6wX0yZaB3cDeFgHiJkLmNo=
```

Nilai hanya contoh; kunci tiap mesin harus berbeda. Bila cache konfigurasi belum diperbarui:

```
php artisan config:clear
```

Catatan: tiap anggota tim menjalankan key:generate sendiri; jangan bagikan APP_KEY ke .env.example.

3. Integrasi Database Local (MySQL)

Hubungkan Laravel dengan db_inventaris dari Modul 1.

3.1 Memastikan service MySQL berjalan
Pastikan MySQL aktif di XAMPP Control Panel atau Laragon; tandanya tombol hijau bernomor port, umumnya 3306. Bila diinstal terpisah:

```
sudo systemctl status mysql
```

3.2 Menyiapkan database
Bila db_inventaris belum ada (misalnya di PC laboratorium lain), buat via phpMyAdmin atau terminal:

```
mysql -u root -p
CREATE DATABASE db_inventaris CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
exit;
```

Lanjutkan dengan database/db_inventaris.sql dari Modul 1.

3.3 Mengonfigurasi variabel koneksi di .env
Sesuaikan blok basis data pada berkas .env:

```
DB_CONNECTION=mysql
DB_HOST=127.0.0.1
DB_PORT=3306
DB_DATABASE=db_inventaris
DB_USERNAME=root
DB_PASSWORD=
```

- DB_CONNECTION — driver basis data: mysql; alternatif sqlite, pgsql, sqlsrv.
- DB_HOST — alamat server: 127.0.0.1, lebih dianjurkan daripada localhost.
- DB_PORT — port MySQL, baku 3306.
- DB_DATABASE — nama basis data, yaitu db_inventaris.
- DB_USERNAME — user root bawaan XAMPP/Laragon tanpa password.
- DB_PASSWORD — kosong pada XAMPP bawaan; di produksi wajib password kuat.

Tips: hindari spasi setelah tanda sama dengan; DB_PASSWORD= dianggap bernilai spasi.

3.4 Menyelaraskan tabel users dengan Laravel
Tabel users Modul 1 (nama, email, password) setara tabel users bawaan Laravel (name, email, password), fondasi autentikasi Modul 5; migrasi gagal dengan pesan "Table 'users' already exists".

Tabel itu belum dipakai aplikasi apa pun, jadi aman digantikan. Hapus lewat phpMyAdmin (tab SQL) atau terminal MySQL:

```
USE db_inventaris;
DROP TABLE users;
```

Peringatan: pastikan yang dihapus benar-benar users buatan Modul 1 dan kategori/barang tidak tersentuh; bila ragu, cek SHOW TABLES; lebih dahulu.

3.5 Menguji koneksi basis data
Bersihkan cache konfigurasi lalu jalankan migrasi:

```
php artisan config:clear
php artisan migrate
```

[GAMBAR 2.11 — Tangkapan layar terminal hasil perintah php artisan migrate yang
memperlihatkan pembuatan tabel migration, users, cache, jobs, dan
personal_access_tokens dengan status DONE]
Gambar 2.11 Integrasi Database Lokal

Jika berhasil, tampil daftar tabel yang dibuat dan muncul di phpMyAdmin; tabel kategori dan barang warisan Modul 1 tetap utuh karena migrasi hanya dijalankan dari database/migrations. Bila muncul "Access denied for user", periksa DB_USERNAME dan DB_PASSWORD; bila "Unknown database", periksa DB_DATABASE.

================================================================================
1.4.5  Artisan CLI Dasar & Code Generators
================================================================================

Artisan adalah antarmuka baris perintah Laravel di atas komponen Symfony Console.
Struktur umum perintahnya:

```
php artisan [nama:perintah] [argumen] [--opsi]
```

- php artisan — memanggil interpreter PHP untuk mengeksekusi berkas artisan.
- nama:perintah — aksi yang dijalankan, misalnya serve atau make:controller.
- argumen — nilai yang diperlukan perintah, misalnya nama kelas.
- --opsi — penanda yang mengubah perilaku perintah, misalnya --resource.

Daftar seluruh perintah:

```
php artisan list
```

Bantuan satu perintah:

```
php artisan help make:controller
```

Langkah 1 — Menjalankan development server (php artisan serve)
Laravel menyertakan built-in development server berbasis server bawaan PHP, sehingga
aplikasi dapat diuji secara lokal tanpa mengonfigurasi Apache atau Nginx.

```
cd C:\laragon\www\inventaris-laravel
php artisan serve
```

Jika berhasil, terminal menampilkan:

```
   INFO  Server running on [http://127.0.0.1:8000].

  Press Ctrl+C to stop the server
```

Buka peramban di http://127.0.0.1:8000; hentikan server dengan Ctrl+C.

Catatan penting: port bawaan 8000; ganti dengan opsi --port, dan atur host untuk akses
dari jaringan lain.

```
php artisan serve --port=8080
php artisan serve --host=0.0.0.0 --port=8080
```

Langkah 2 — Membuat controller (make:controller)
Perintah make:controller membuat kerangka controller di app/Http/Controllers.

```
php artisan make:controller BarangController
php artisan make:controller BarangController --resource
php artisan make:controller Admin/DashboardController
```

- Opsi --resource menyediakan method CRUD: index, create, store, show, edit, update,
  dan destroy.
- Nama dengan garis miring membuat sub-folder, misalnya Admin/DashboardController
  tersimpan di app/Http/Controllers/Admin/.

Contoh isi kerangka controller yang dihasilkan:

<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;

class BarangController extends Controller
{
    //
}

Langkah 3 — Membuat model (make:model)
Model merepresentasikan tabel basis data; berkasnya dibuat di app/Models.

```
php artisan make:model Barang
php artisan make:model Barang -m
php artisan make:model Barang -a
```

- Opsi -m atau --migration sekaligus membuat berkas migrasi basis datanya.
- Opsi -a atau --all sekaligus membuat migrasi, seeder, dan factory.

Catatan penting: Laravel memetakan model Mahasiswa ke tabel mahasiswas (jamak); karena
tabel kita bernama barang, tulis protected $table = 'barang'; eksplisit di dalam model.

[GAMBAR 2.12 — Tangkapan layar terminal hasil dua perintah generator Artisan,
yaitu make:controller BarangController --resource dan make:model Barang, keduanya
melaporkan berkas yang berhasil dibuat]
Gambar 2.12 Code Generators

Langkah 4 — Memeriksa daftar rute (route:list)
Perintah route:list menampilkan seluruh rute terdaftar beserta metode HTTP dan
controller yang menanganinya.

```
php artisan route:list
php artisan route:list --path=barang
php artisan route:list --name=barang
```

[GAMBAR 2.13 — Tangkapan layar terminal hasil perintah php artisan route:list yang
memperlihatkan sembilan rute terdaftar, termasuk rute /, /barang, /halo, dan rute
API pada berkas routes/api.php]
Gambar 2.13 Memeriksa Daftar Rute

Langkah 5 — Utilitas cache konfigurasi
Perubahan .env atau config/ kadang tidak langsung terasa karena cache lama. Bersihkan
dengan:

```
php artisan config:clear
php artisan cache:clear
php artisan route:clear
php artisan view:clear
php artisan optimize:clear
```

- config:clear — menghapus cache konfigurasi (.env, config/).
- cache:clear — menghapus cache aplikasi.
- route:clear — menghapus cache rute.
- view:clear — menghapus cache template Blade.
- optimize:clear — membersihkan semua jenis cache.

Catatan penting: jika perubahan .env tidak berpengaruh, jalankan php artisan
config:clear lebih dahulu.

Ringkasan perintah penting:

- php artisan serve — development server port 8000.
- php artisan make:controller --resource, make:model -m — controller CRUD dan model
  beserta migrasi.
- php artisan route:list, config:clear, cache:clear, optimize:clear — rute dan cache.

================================================================================
1.4.6  Eksekusi Interaktif (Tinker) & Alur Kerja Request-Response
================================================================================

1. Alur Kerja Request-to-Response

Permintaan peramban diproses melalui tiga komponen berurutan: route, controller, dan view.

a. Route (routes/web.php)

Route menangkap URL permintaan dan mengarahkannya ke controller atau closure yang tepat.

<?php

use App\Http\Controllers\HaloController;

Route::get('/halo', [HaloController::class, 'index']);

b. Controller (app/Http/Controllers/)

Controller menjalankan logika bisnis: memanggil model untuk mengambil atau menyimpan data (Modul 3), memvalidasi, dan memproses input pengguna.

<?php

namespace App\Http\Controllers;

class HaloController extends Controller
{
    public function index()
    {
        return view('halo');
    }
}

c. View (resources/views/)

Controller mengembalikan berkas .blade.php yang dirender Laravel menjadi HTML. View bertanggung jawab murni pada tampilan, bukan logika.

```
<!-- resources/views/halo.blade.php -->
<h1>Halo Laravel</h1>
```

[GAMBAR 2.14 — Tangkapan layar peramban yang menampilkan halaman /halo berisi
judul Halo Laravel dan satu paragraf keterangan, hasil rangkaian route, controller,
dan view]
Gambar 2.14 Alur Kerja Request-to-Response

Pemisahan tanggung jawab ini disebut separation of concerns: route mengatur lalu lintas, controller logika, view tampilan. Ketiganya dijaga terpisah agar kode mudah dipelihara.

Secara ringkas:

1. Peramban mengirim request ke alamat http://localhost:8000/halo
2. Router mencocokkan URL tersebut dengan definisi route pada routes/web.php
3. Route memanggil method index() pada HaloController
4. Controller mengembalikan view halo.blade.php
5. Blade merender view menjadi HTML, lalu HTML dikirim kembali ke peramban

2. Pengenalan Laravel Tinker (REPL)

Tinker adalah command-line interface interaktif Laravel dengan konsep REPL (Read-Eval-Print Loop): setiap ekspresi dibaca, dievaluasi, dicetak hasilnya, lalu prompt siap menerima input berikutnya. Logika dapat diuji langsung di terminal tanpa membuat route, controller, atau memuat ulang peramban.

Jalankan dari direktori akar proyek Laravel.

```
php artisan tinker
```

Prompt karakter > menandakan Tinker siap. Keluar dengan exit lalu Enter atau Ctrl + C.

3. Menguji Kode Cepat dengan Tinker

Sintaks PHP native maupun helper Laravel dapat dijalankan bebas.

a. Mengecek konfigurasi aplikasi

Konfigurasi berkas .env dapat diverifikasi langsung.

```
>>> config('app.name');
=> "Sistem Inventaris Barang"
```

Nilai yang keluar mengikuti variabel APP_NAME pada .env; bila tidak sesuai, konfigurasinya salah.

b. Menjalankan sintaks PHP sederhana

Logika PHP diuji tanpa membuat berkas apa pun.

```
>>> 5 * 10;
=> 50
```

c. Memeriksa koneksi basis data

Pastikan koneksi basis data pada .env berhasil sebelum menulis kode pengakses data.

```
>>> DB::connection()->getPdo();
=> PDO {#...}
```

Objek PDO menandakan koneksi berhasil. Pemeriksaan ringkas: hitung baris tabel warisan Modul 1.

```
>>> DB::table('barang')->count();
=> 5
```

Pesan kesalahan berarti konfigurasi basis data bermasalah (nama basis data, username, atau password).

d. Mengakses helper Laravel

Helper Laravel, misalnya pengubah string atau pembuat URL, dapat diuji langsung.

```
>>> Str::upper('praktikum laravel');
=> "PRAKTIKUM LARAVEL"
```

[GAMBAR 2.15 — Tangkapan layar sesi Tinker yang memperlihatkan prompt Psy Shell
beserta hasil empat perintah: config('app.name'), 5 * 10, Str::upper(), dan
DB::table('barang')->count() yang mengembalikan nilai 5]
Gambar 2.15 Pengenalan Laravel Tinker (REPL)

Catatan penting: Tinker berguna pada tahap pengembangan dan debugging. Hindari operasi destruktif pada data produksi karena perubahan langsung memengaruhi data nyata tanpa konfirmasi.

================================================================================
1.5  LATIHAN JURNAL
================================================================================

Studi kasus: MEMINDAHKAN PROYEK INVENTARIS BARANG KE LARAVEL

Proyek inventaris-mvc (Modul 1) dipindahkan ke Laravel memakai db_inventaris;
laporan memuat langkah, keluaran terminal, tangkapan layar.

Tugas 1 — Audit environment dan instalasi proyek

1. Cek php -v, php -m, composer --version (Laravel 13).
2. Buat proyek inventaris-laravel (composer create-project) di document root.
3. Setel APP_NAME ("Inventaris Barang - <NIM Anda>") di .env; jalankan
   php artisan key:generate.
4. Jalankan php artisan serve; buktikan halaman sambutan Laravel.

Tugas 2 — Mengarahkan Laravel ke basis data Modul 1

1. Pastikan MySQL jalan; db_inventaris (tabel kategori, barang) tersedia.
2. Hapus tabel users Modul 1 (1.4.4 bagian 3.4).
3. Sesuaikan blok DB_ di .env; jalankan php artisan config:clear dan
   php artisan migrate.
4. Buktikan kategori dan barang utuh; users, cache, jobs dibuat Laravel
   (screenshot phpMyAdmin).

Tugas 3 — Memindahkan satu halaman dari native ke Laravel

1. Bangkitkan model dan controller:
   php artisan make:model Barang
   php artisan make:controller BarangController
2. Model Barang: protected $table = 'barang'; matikan timestamps (hanya
   created_at).
3. index() BarangController: Barang::orderBy('kode_barang')->get() ke view.
4. View resources/views/barang/index.blade.php: kolom No, Kode, Nama Barang, Stok,
   Satuan, Harga (Blade).
5. Daftarkan rute GET /barang di routes/web.php.
6. Buktikan http://127.0.0.1:8000/barang menampilkan lima barang Modul 1.

Tugas 4 — Menelusuri route, view, dan API

1. Jalankan php artisan route:list; catat rute dan controller.
2. Jalankan php artisan install:api; tambah rute API JSON barang.
3. Bandingkan respons API dan web (format, peran sesi).
4. Jalankan DB::table('barang')->count(); di Tinker.

Tabel pengujian:

URL | Jenis Rute | Yang Harus Tampil
----+-------------------------------+------------------------------------------
/ | web (closure) | Halaman sambutan Laravel
/barang | web (controller) | Tabel berisi lima barang dari Modul 1
/api/barang | api (closure) | Data JSON berisi lima barang
Tidak ada | - | -

Catatan: uji via php artisan serve (port 8000); bila error, jalankan
php artisan config:clear.

[GAMBAR 2.16 — Tangkapan layar halaman Daftar Barang, memuat BRG-001 sampai
BRG-005 dengan stok, satuan, dan harga]
Gambar 2.16 Output Latihan Jurnal — Halaman Daftar Barang

================================================================================
================================================================================
1.6  TUGAS AKHIR
================================================================================

Kerjakan soal berikut pada proyek inventaris-laravel yang sama; kumpulkan berkas
jawaban, keluaran terminal, dan tangkapan layar.

Soal 1 — Halaman daftar kategori

Tabel kategori Modul 1 memuat tiga kategori. Buat halaman /kategori yang memuat
seluruh kategori itu dengan pola MVC Laravel.
a. Bangkitkan model Kategori dan controller KategoriController lewat Artisan, bukan
   berkas manual.
b. Tetapkan nama tabel secara eksplisit pada model dan matikan penanda waktu
   otomatis.
c. Tampilkan kolom No, ID, Nama Kategori, dan Keterangan memakai view Blade.
d. Daftarkan rutenya pada routes/web.php.
Buktikan halaman memuat data Alat Tulis, Elektronik, dan Rumah Tangga.

Soal 2 — Rute web dan rute API untuk data yang sama

Tambahkan rute API /api/kategori pada routes/api.php yang mengembalikan data
kategori dalam format JSON.
a. Sebutkan dua perbedaan mendasar rute /kategori dan /api/kategori: middleware,
   sesi, dan format respons.
b. Jelaskan mengapa rute API tidak perlu perlindungan CSRF, sedangkan rute web
   perlu.
c. Tunjukkan keluaran kedua rute sebagai bukti.

Soal 3 — Analisis arsitektur (esai)

Tulis esai 300-400 kata menjawab pertanyaan berikut.
a. Jelaskan mengapa Laravel disebut framework opinionated, plus dua keuntungan dan
   dua risikonya bagi proyek Sistem Inventaris Barang sampai modul akhir.
b. Uraikan kerja sama PSR-4 dan Composer sehingga kelas seperti
   App\Http\Controllers\BarangController dapat dipanggil tanpa require.
c. Bandingkan penanganan keamanan (SQL Injection, XSS, CSRF) secara manual di
   Modul 1 dengan cara Laravel.

Gambar hasil pengujian:

![](../_gambar/Tugas_Akhir_2_1.png)

![](../_gambar/Tugas_Akhir_2_2.png)
