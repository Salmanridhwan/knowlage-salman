MODUL 1 — PHP OOP DAN IMPLEMENTASI MVC


================================================================================
1.1  TUJUAN
================================================================================
Setelah mengikuti praktikum ini mahasiswa diharapkan dapat:

1. Menjelaskan konsep dasar OOP pada PHP: class, object, properties, methods,
   visibilitas data, constructor, pewarisan, namespace, dan autoloader.
2. Menjelaskan arsitektur MVC beserta prinsip Separation of Concerns.
3. Membangun struktur direktori proyek MVC dengan single entry point, konfigurasi,
   dan autoloading class.
4. Mengimplementasikan router sederhana, controller, dan render view dinamis.
5. Membangun lapisan Model berbasis PDO yang aman terhadap SQL Injection.


================================================================================
1.2  ALAT DAN BAHAN
================================================================================
Hardware   : Laptop masing-masing praktikan (bukan PC laboratorium).
Software   : Web server lokal XAMPP atau Laragon (PHP 8.1+), MySQL/MariaDB,
             Visual Studio Code + ekstensi PHP Intelephense, peramban
             (Chrome/Firefox/Edge).
Berkas     : Modul 1 Praktikum — PHP OOP dan Implementasi MVC.

Proyek Baru : inventaris-mvc — Sistem Inventaris Barang (fondasi MVC native).
Letakkan di dalam document root web server, misalnya C:\xampp\htdocs\inventaris-mvc
atau C:\laragon\www\inventaris-mvc. Proyek ini dilanjutkan sampai Modul 12.


================================================================================
1.3  LATIHAN TUGAS PENDAHULUAN
================================================================================
Kerjakan sebelum sesi praktikum. Jawaban ditulis pada lembar terpisah dan
dikumpulkan kepada asisten praktikum pada awal sesi.

1.  Apa perbedaan class dan object?
<!--KUNCI-->
    Jawaban: Class adalah blueprint yang mendefinisikan properties dan methods,
    sedangkan object adalah instansiasi nyata dari class tersebut.
<!--/KUNCI-->

2.  Sebutkan tiga tingkat visibilitas property/method PHP dan cakupan aksesnya.
<!--KUNCI-->
    Jawaban: public (dari mana saja), protected (class sendiri dan turunannya),
    private (hanya class sendiri).
<!--/KUNCI-->

3.  Kapan __construct dan __destruct dipanggil?
<!--KUNCI-->
    Jawaban: __construct otomatis saat object dibuat (inisialisasi); __destruct
    otomatis saat object dihancurkan (membersihkan resource).
<!--/KUNCI-->

4.  Apa kegunaan keyword extends dan parent:: ?
<!--KUNCI-->
    Jawaban: extends mewarisi properties/methods class induk; parent:: memanggil
    method class induk yang di-override.
<!--/KUNCI-->

5.  Apa itu namespace dan mengapa diperlukan?
<!--KUNCI-->
    Jawaban: Cara mengelompokkan kode dan mencegah konflik nama class, function,
    atau constant yang sama dari bagian proyek yang berbeda.
<!--/KUNCI-->

6.  Apa itu autoloader dan fungsi PHP apa yang mendaftarkannya?
<!--KUNCI-->
    Jawaban: Mekanisme memuat berkas class otomatis saat class dipanggil.
    Fungsinya spl_autoload_register().
<!--/KUNCI-->

7.  Standar autoloading apa yang umum di industri dan apa prinsipnya?
<!--KUNCI-->
    Jawaban: PSR-4 — struktur namespace dipetakan langsung ke struktur direktori.
<!--/KUNCI-->

8.  Sebutkan tiga komponen MVC dan tanggung jawab masing-masing.
<!--KUNCI-->
    Jawaban: Model (data dan akses basis data), View (menampilkan antarmuka),
    Controller (perantara yang menerima request dan memilih View).
<!--/KUNCI-->

9.  Apa yang dimaksud Separation of Concerns pada MVC? Beri satu contoh
    pelanggarannya.
<!--KUNCI-->
    Jawaban: Pemisahan logika sesuai tanggung jawabnya. Contoh pelanggaran:
    menulis query basis data di dalam berkas View.
<!--/KUNCI-->

10. Apa itu Front Controller Pattern?
<!--KUNCI-->
    Jawaban: Pola di mana seluruh permintaan diarahkan melalui satu berkas masuk
    tunggal (public/index.php), sehingga routing dan keamanan terpusat.
<!--/KUNCI-->

11. Apa keunggulan PDO dibandingkan mysqli prosedural?
<!--KUNCI-->
    Jawaban: Portabel antar-DBMS, mendukung prepared statement bawaan sehingga
    lebih aman, berorientasi objek, dan penanganan error via exception.
<!--/KUNCI-->

12. Mengapa sanitasi segmen URL sebaiknya memakai whitelist, bukan blacklist?
<!--KUNCI-->
    Jawaban: Whitelist hanya mengizinkan karakter yang memang dibutuhkan sehingga
    karakter lain otomatis ditolak; blacklist mengharuskan menebak semua karakter
    berbahaya sehingga selalu ada yang terlewat.
<!--/KUNCI-->


================================================================================
1.4  DASAR TEORI
================================================================================

Modul ini adalah fondasi seluruh rangkaian praktikum. Sistem Inventaris Barang
dibangun dengan PHP murni berarsitektur MVC pada Modul 1, dipindahkan ke Laravel
pada Modul 2 sampai 7, lalu diimplementasikan ulang sebagai REST API pada Modul 8
sampai 12. Struktur direktori, penamaan class, dan skema basis data yang dibuat di
sini dipakai terus sampai akhir semester.

Dasar teori mengikuti enam materi pembelajaran: Fondasi PHP OOP (1.4.1), Konsep MVC
(1.4.2), Struktur Direktori & Arsitektur MVC (1.4.3), Routing & Parsing URL (1.4.4),
Controller & Render View Dinamis (1.4.5), dan Model & PDO (1.4.6).


================================================================================
1.4.1  FONDASI PHP OOP
================================================================================

(a) Class, Object, Properties, dan Methods
OOP mengorganisir kode berdasarkan objek yang merepresentasikan entitas nyata.
Class adalah blueprint untuk membuat object; object adalah instansiasi class;
properties adalah variabel di dalam class; methods adalah fungsi yang mengoperasikan
data tersebut. Class ditulis dengan keyword class berformat PascalCase, object
dibuat dengan operator new, dan properties/methods diakses dengan operator ->.

<?php
// File: latihan/barang_oop.php
class Barang
{
    public string $kodeBarang;
    public string $namaBarang;
    public int $stok;

    public function tampilkanInfo(): void
    {
        echo "{$this->kodeBarang} - {$this->namaBarang} ({$this->stok} unit)\n";
    }

    public function tambahStok(int $jumlah): void
    {
        $this->stok += $jumlah;
    }
}

$barang1 = new Barang();
$barang1->kodeBarang = "BRG-001";
$barang1->namaBarang = "Kertas HVS A4";
$barang1->stok = 25;

$barang1->tambahStok(5);
$barang1->tampilkanInfo();
?>

[GAMBAR 1.1 — Tangkapan layar terminal saat menjalankan php latihan/barang_oop.php
yang menampilkan "BRG-001 - Kertas HVS A4 (30 unit)"]
Gambar 1.1 Class, Object, Properties, dan Methods

(b) Visibilitas Data (public, protected, private)
public dapat diakses dari mana saja; protected hanya dari class sendiri dan class
turunannya; private hanya dari dalam class itu sendiri. Stok barang tidak boleh
diubah sembarangan, sehingga property dibuat private dan perubahannya hanya lewat
method yang memvalidasi. Inilah penerapan enkapsulasi.

<?php
// File: latihan/stok_barang.php
class StokBarang
{
    private int $stok = 0;

    public function tambahStok(int $jumlah): void
    {
        if ($jumlah <= 0) {
            throw new InvalidArgumentException("Jumlah penambahan harus lebih dari nol");
        }
        $this->stok += $jumlah;
    }

    public function getStok(): int
    {
        return $this->stok;
    }
}

$stok = new StokBarang();
$stok->tambahStok(100);
echo "Stok tersedia: " . $stok->getStok() . " unit\n";

// $stok->stok = 5000; // Fatal error: Cannot access private property
?>

[GAMBAR 1.2 — Tangkapan layar terminal dengan output "Stok tersedia: 100 unit",
beserta baris komentar yang memunculkan pesan Fatal error ketika property private
diakses langsung]
Gambar 1.2 Visibilitas Data (public, protected, private)

(c) Constructor dan Destructor
Constructor (__construct) dipanggil otomatis saat object dibuat untuk menginisialisasi
properties. Destructor (__destruct) dipanggil otomatis saat object dihancurkan untuk
membersihkan resource. Keduanya tidak mengembalikan nilai.

<?php
// File: latihan/barang_constructor.php
class Barang
{
    public string $kodeBarang;
    public string $namaBarang;
    public float $harga;

    public function __construct(string $kodeBarang, string $namaBarang, float $harga)
    {
        $this->kodeBarang = $kodeBarang;
        $this->namaBarang = $namaBarang;
        $this->harga      = $harga;
        echo "Barang {$this->kodeBarang} berhasil dimuat ke memori\n";
    }

    public function __destruct()
    {
        echo "Barang {$this->kodeBarang} telah dihapus dari memori\n";
    }
}

$barang1 = new Barang("BRG-001", "Kertas HVS A4", 55000);
unset($barang1);
?>

[GAMBAR 1.3 — Tangkapan layar terminal yang memperlihatkan pesan constructor saat
object dibuat, lalu pesan destructor setelah unset()]
Gambar 1.3 Constructor dan Destructor

Catatan: Jangan melakukan operasi berat di destructor, karena eksekusinya tidak
dijamin berjalan pada semua kondisi.

(d) Pewarisan (Inheritance) dan Overriding Method
Class turunan mewarisi properties dan methods class induk menggunakan keyword
extends. Class turunan dapat menimpa (override) method induk dan memanggil versi
induknya dengan parent::namaMethod(). Konsep inilah yang dipakai untuk membuat
Base Controller pada sub-bab 1.4.5.

<?php
// File: latihan/pewarisan_barang.php
class ItemInventaris
{
    protected string $kode;
    protected float $hargaDasar;

    public function __construct(string $kode, float $hargaDasar)
    {
        $this->kode       = $kode;
        $this->hargaDasar = $hargaDasar;
    }

    public function hitungNilai(): float
    {
        return $this->hargaDasar;
    }
}

class BarangElektronik extends ItemInventaris
{
    private float $biayaGaransi = 250000;

    public function hitungNilai(): float
    {
        return parent::hitungNilai() + $this->biayaGaransi;   // override + parent::
    }
}

$elektronik = new BarangElektronik("ELK-001", 8000000);
echo "Nilai inventaris: Rp" . number_format($elektronik->hitungNilai(), 0, ',', '.') . "\n";
?>

[GAMBAR 1.4 — Tangkapan layar terminal dengan output "Nilai inventaris: Rp8.250.000",
hasil penggabungan nilai induk dan biaya garansi class turunan]
Gambar 1.4 Pewarisan (Inheritance) dan Overriding Method

(e) Namespace dan Autoloader
Namespace mengorganisir kode ke dalam grup dan mencegah konflik nama. Autoloader
memuat berkas class otomatis saat class dipanggil. Standar industri adalah PSR-4,
yaitu prefix namespace dipetakan ke direktori dasar tertentu.

<?php
// File: src/Models/Barang.php
namespace App\Models;

class Barang
{
    public function __construct(public string $kodeBarang) {}
}
?>

<?php
// File: index.php — autoloader PSR-4
spl_autoload_register(function (string $namaClass): void {
    $prefix  = 'App\\';
    $baseDir = __DIR__ . '/src/';

    if (strncmp($prefix, $namaClass, strlen($prefix)) !== 0) {
        return;
    }

    $relatif  = substr($namaClass, strlen($prefix));
    $pathFile = $baseDir . str_replace('\\', '/', $relatif) . '.php';

    if (file_exists($pathFile)) {
        require $pathFile;
    }
});
?>

[GAMBAR 1.5 — Tangkapan layar struktur direktori proyek latihan pada VS Code
(folder src/Models) beserta output program yang berhasil memuat class Barang
tanpa perintah require manual]
Gambar 1.5 Namespace dan autoloader PSR-4

Catatan: Prefix namespace harus dipetakan konsisten ke direktori dasarnya. Jika
namespace App\Models dipetakan ke direktori src/, berkasnya harus berada di
src/Models/Barang.php — ketidakkonsistenan ini penyebab paling umum galat
"Class not found".


================================================================================
1.4.2  PENGENALAN & ALUR KERJA KONSEP MVC
================================================================================
MVC (Model-View-Controller) adalah pola desain yang memisahkan aplikasi menjadi
tiga komponen sesuai fungsinya. Pola ini menjadi standar de facto pada framework PHP
modern seperti Laravel, CodeIgniter, dan Symfony.

Model bertanggung jawab atas data, logika bisnis, dan interaksi dengan basis data.
View bertanggung jawab menampilkan antarmuka dan tidak memproses logika bisnis.
Controller menjadi perantara: menerima input pengguna, memanggil Model, lalu memilih
View yang sesuai.

[GAMBAR 1.6 — Diagram alur data MVC: Pengguna menuju Controller, Controller menuju
Model, Model menuju Basis Data, lalu Controller menuju View dan kembali ke Pengguna]
Gambar 1.6 Anatomi arsitektur MVC

Inti MVC adalah Separation of Concerns: kode koneksi basis data tidak boleh ada di
berkas View, dan tag HTML tidak boleh ada di Model. Dengan pemisahan ini, mengubah
tampilan halaman daftar barang cukup dilakukan pada berkas View tanpa menyentuh
logika pengambilan data.

Siklus request-response pada aplikasi PHP MVC:

1. Pengguna mengakses URL melalui peramban, misalnya
   http://localhost/inventaris-mvc/public/barang
2. Router memetakan URL ke controller dan method yang sesuai (BarangController::index())
3. Controller memproses permintaan dan memanggil Model
4. Model mengeksekusi query ke basis data lalu mengembalikan data
5. Controller mengirimkan data tersebut ke View
6. View merender data menjadi HTML dan mengirimkannya kembali sebagai respons

Keunggulan MVC dibanding skrip prosedural: mudah dipelihara karena tiap komponen
punya tanggung jawab terpisah, mendukung kerja tim, kode dapat dipakai ulang, mudah
diuji, dan logika validasi serta otorisasi dapat dipusatkan.


================================================================================
1.4.3  PEMBUATAN STRUKTUR DIREKTORI & ARSITEKTUR MVC
================================================================================
Buat direktori proyek bernama inventaris-mvc, lalu susun struktur berikut.

  inventaris-mvc/
  ├── app/
  │   ├── Controllers/
  │   ├── Models/
  │   └── Views/
  │       ├── layouts/
  │       ├── home/
  │       └── barang/
  ├── config/
  │   └── config.php
  ├── core/
  │   ├── App.php
  │   ├── Controller.php
  │   ├── Database.php
  │   └── Autoloader.php
  ├── public/
  │   ├── index.php
  │   ├── .htaccess
  │   └── assets/css/
  └── .htaccess

app/ menyimpan seluruh kode aplikasi (Controllers, Models, Views). public/ adalah
satu-satunya direktori yang diakses langsung peramban, berisi entry point dan aset
statis. config/ menyimpan konfigurasi. core/ menyimpan class inti: router, controller
induk, autoloader, dan pengelola koneksi basis data.

Penting: hanya public/ yang boleh diakses melalui URL. Direktori app/, config/, dan
core/ harus tetap tertutup demi keamanan.

[GAMBAR 1.7 — Tangkapan layar panel Explorer VS Code yang memperlihatkan seluruh isi
struktur direktori proyek inventaris-mvc sesuai diagram di atas]
Gambar 1.7 Struktur direktori proyek inventaris-mvc

(a) Konfigurasi aplikasi
<?php
// File: config/config.php
define('BASEURL', 'http://localhost/inventaris-mvc/public');
define('APP_NAME', 'Sistem Inventaris Barang');

define('DB_HOST', 'localhost');
define('DB_USER', 'root');
define('DB_PASS', '');
define('DB_NAME', 'db_inventaris');
?>

(b) Entry point tunggal
<?php
// File: public/index.php
require_once __DIR__ . '/../config/config.php';
require_once __DIR__ . '/../core/Autoloader.php';

$app = new Core\App();
$app->run();
?>

Dengan single entry point, seluruh permintaan diproses melalui satu berkas sehingga
kontrol keamanan dan penanganan permintaan menjadi terpusat.

(c) URL rewriting
<?apache
# File: public/.htaccess
Options -MultiViews
RewriteEngine On

RewriteCond %{REQUEST_FILENAME} !-d
RewriteCond %{REQUEST_FILENAME} !-f
RewriteRule ^(.*)$ index.php?url=$1 [QSA,L]

<?apache
# File: .htaccess (akar proyek)
RewriteEngine On
RewriteRule ^(.*)$ public/$1 [L]

Baris RewriteCond !-d dan !-f memastikan permintaan ke direktori atau berkas yang
benar-benar ada (misalnya CSS) tidak ditulis ulang, sedangkan RewriteRule mengarahkan
sisanya ke index.php.

(d) Autoloader
Autoloader proyek ini memetakan dua prefix: Core\ ke direktori core/ (class inti) dan
App\ ke direktori app/ (controller dan model), sehingga tidak diperlukan perintah
require untuk memuat keduanya.

<?php
// File: core/Autoloader.php
spl_autoload_register(function (string $class): void {
    $peta = [
        'Core\\' => __DIR__ . '/',
        'App\\'  => __DIR__ . '/../app/',
    ];

    foreach ($peta as $prefix => $baseDir) {
        if (strncmp($prefix, $class, strlen($prefix)) !== 0) {
            continue;
        }

        $relatif  = substr($class, strlen($prefix));
        $pathFile = $baseDir . str_replace('\\', '/', $relatif) . '.php';

        if (file_exists($pathFile)) {
            require_once $pathFile;
            return;
        }
    }
});
?>

(e) Verifikasi struktur
Jalankan php -S localhost:8000 -t public pada direktori akar proyek, lalu buka
http://localhost:8000. Pastikan halaman utama tampil tanpa galat dan berkas di dalam
app/ tidak dapat diakses langsung melalui URL.

================================================================================
1.4.4  MEKANISME ROUTING SEDERHANA & PARSING URL
================================================================================
Routing adalah mekanisme yang menerjemahkan URL menjadi pasangan controller, method,
dan parameter yang dieksekusi server. Tanpa routing, setiap halaman butuh berkas
fisiknya sendiri (login.php, barang.php) sehingga sulit dipelihara. Dengan routing,
seluruh permintaan lewat satu pintu masuk (Front Controller Pattern), sehingga routing,
sesi, dan keamanan dapat dipusatkan.

Analogi: router seperti resepsionis kantor yang membaca alamat tamu, memecahnya, lalu
mengarahkan ke ruangan yang tepat — dan memberi tahu "tidak ditemukan" bila alamatnya
tidak ada.

[GAMBAR 1.8 — Diagram alur request dari peramban menuju public/index.php, diproses
router menjadi controller, method, dan parameter, lalu dieksekusi]
Gambar 1.8 Alur request dari peramban menuju index.php melalui router

(a) Mengambil URL dari request
Ada dua pendekatan. Pertama, $_GET['url'] yang mengandalkan URL rewriting .htaccess
sehingga lebih sederhana:

<?php
// URL: http://localhost/inventaris-mvc/public/barang
echo $_GET['url'];   // Output: barang
?>

Kedua, $_SERVER['REQUEST_URI'] yang menyimpan seluruh bagian URL termasuk query string
sehingga lebih portabel, tetapi perlu dibersihkan manual:

<?php
// URL: http://localhost/inventaris-mvc/public/barang?cari=kertas
echo $_SERVER['REQUEST_URI'];   // Output: /inventaris-mvc/public/barang?cari=kertas
?>

Pada modul ini keduanya dipakai berdampingan: $_SERVER['REQUEST_URI'] untuk memproses
rute, dan .htaccess untuk menghasilkan URL bersih.

(b) Sanitasi dan pemecahan segmen
Input pengguna tidak boleh dipercaya. Buang base path dan query string, pecah menjadi
segmen, lalu bersihkan setiap segmen dengan whitelist karakter.

<?php
function ambilSegmenUrl(): array
{
    $uri = parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH);

    $basePath = '/inventaris-mvc/public';
    if (strpos($uri, $basePath) === 0) {
        $uri = substr($uri, strlen($basePath));
    }

    $uri = trim($uri, '/');

    return $uri === '' ? ['home'] : explode('/', $uri);
}

function sanitasiSegmen(array $segmen): array
{
    $hasil = [];
    foreach ($segmen as $bagian) {
        $bersih = preg_replace('/[^a-zA-Z0-9_-]/', '', $bagian);
        if ($bersih !== '') {
            $hasil[] = $bersih;
        }
    }
    return $hasil;
}
?>

Hasilnya: barang/detail/5 menjadi ['barang','detail','5'], sedangkan ../../etc/passwd
menjadi ['etc','passwd'] karena titik dan garis miring dibuang.

Peringatan Keamanan: gunakan whitelist karakter, bukan blacklist. Whitelist hanya
mengizinkan karakter yang dibutuhkan; blacklist mengharuskan menebak semua karakter
berbahaya sehingga selalu ada yang terlewat.

(c) Menentukan peran segmen
Konvensinya /controller/method/parameter1/parameter2/... sehingga segmen ke-0 adalah
controller, ke-1 method, dan sisanya parameter.

<?php
$segmen     = sanitasiSegmen(ambilSegmenUrl());
$controller = $segmen[0] ?? 'home';
$method     = $segmen[1] ?? 'index';
$parameter  = array_slice($segmen, 2);
?>

Segmen URL dikonversi menjadi nama class dengan format Title Case: URL barang menjadi
class App\Controllers\BarangController, URL detail menjadi method detail().

(d) Menjalankan controller dan fallback 404
Gunakan class_exists() dan method_exists() untuk memvalidasi sebelum memanggil, dan
http_response_code(404) bila rute tidak valid. Rute /barang/detail/5 diproses oleh
call_user_func_array([$objek, 'detail'], ['5']).

Catatan: Nama class controller harus menyertakan namespace-nya
(App\Controllers\BarangController) karena autoloader memetakan namespace ke struktur
direktori. Tanpa namespace, class_exists() tidak akan menemukan berkasnya.

(e) Router lengkap: core/App.php
<?php
// File: core/App.php
namespace Core;

class App
{
    protected string $controller = 'home';
    protected string $method     = 'index';
    protected array  $parameter  = [];

    public function run(): void
    {
        $segmen           = $this->sanitasiSegmen($this->ambilSegmenUrl());
        $this->controller = $segmen[0] ?? 'home';
        $this->method     = $segmen[1] ?? 'index';
        $this->parameter  = array_slice($segmen, 2);

        $namaController = $this->bentukNamaController($this->controller);

        if (!class_exists($namaController)) {
            $this->halamanTidakDitemukan();
        }

        $objek = new $namaController();

        if (!method_exists($objek, $this->method)) {
            $this->halamanTidakDitemukan();
        }

        call_user_func_array([$objek, $this->method], $this->parameter);
    }

    protected function ambilSegmenUrl(): array
    {
        $uri = parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH);

        $basePath = '/inventaris-mvc/public';
        if (strpos($uri, $basePath) === 0) {
            $uri = substr($uri, strlen($basePath));
        }

        $uri = trim($uri, '/');

        return $uri === '' ? ['home'] : explode('/', $uri);
    }

    protected function sanitasiSegmen(array $segmen): array
    {
        $hasil = [];
        foreach ($segmen as $bagian) {
            $bersih = preg_replace('/[^a-zA-Z0-9_-]/', '', $bagian);
            if ($bersih !== '') {
                $hasil[] = $bersih;
            }
        }
        return $hasil;
    }

    protected function bentukNamaController(string $segmen): string
    {
        $nama = str_replace('-', ' ', $segmen);
        $nama = ucwords($nama);
        $nama = str_replace(' ', '', $nama);

        return 'App\\Controllers\\' . $nama . 'Controller';
    }

    protected function halamanTidakDitemukan(): void
    {
        http_response_code(404);

        echo "<h1>404 - Halaman Tidak Ditemukan</h1>";
        echo "<p>Maaf, rute yang Anda tuju tidak tersedia.</p>";
        echo "<a href='" . BASEURL . "/home'>Kembali ke Beranda</a>";
        exit;
    }
}
?>

[GAMBAR 1.9 — Tangkapan layar peramban yang menampilkan halaman 404 dengan judul
"404 - Halaman Tidak Ditemukan" dan tautan kembali ke beranda, saat mengakses
http://localhost/inventaris-mvc/public/rute/salah]
Gambar 1.9 Halaman 404 Not Found

Catatan Penting: Jangan menampilkan error bawaan PHP (Warning atau Fatal Error) kepada
pengguna. Aktifkan mode debug hanya di lingkungan pengembangan.


================================================================================
1.4.5  CONTROLLER & RENDER VIEW DINAMIS
================================================================================
Controller menerima request, memprosesnya, lalu menentukan view mana yang ditampilkan
beserta datanya. Agar tidak berulang, fungsionalitas umum seperti merender view ditulis
sekali pada Base Controller dan diwarisi seluruh controller turunan.

(a) Base Controller: core/Controller.php
Method view() memuat layout header, berkas konten, lalu footer. Fungsi extract()
mengubah key array menjadi variabel lokal sehingga view tidak perlu menyiapkan
variabel satu per satu.

<?php
// File: core/Controller.php
namespace Core;

abstract class Controller
{
    protected function view(string $view, array $data = []): void
    {
        extract($data);

        $viewFile = __DIR__ . '/../app/Views/' . $view . '.php';

        if (!file_exists($viewFile)) {
            http_response_code(500);
            exit("View tidak ditemukan: {$view}");
        }

        require __DIR__ . '/../app/Views/layouts/header.php';
        require $viewFile;
        require __DIR__ . '/../app/Views/layouts/footer.php';
    }
}
?>

Method view() ditandai protected agar hanya dapat dipakai class turunannya.

(b) Controller turunan: HomeController
<?php
// File: app/Controllers/HomeController.php
namespace App\Controllers;

use Core\Controller;

class HomeController extends Controller
{
    public function index(): void
    {
        $data = [
            'title'      => 'Beranda',
            'nama'       => 'Praktikan',
            'mataKuliah' => 'Pengembangan Aplikasi Berbasis Web',
            'daftarMenu' => ['Beranda', 'Barang', 'Kategori'],
        ];

        $this->view('home/index', $data);
    }
}
?>

(c) Layout dan view
<?php
// File: app/Views/layouts/header.php
?>
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <title><?= htmlspecialchars($title ?? APP_NAME) ?></title>
    <link rel="stylesheet" href="<?= BASEURL ?>/assets/css/style.css">
</head>
<body>
    <header>
        <h1><?= htmlspecialchars(APP_NAME) ?></h1>
        <nav>
            <a href="<?= BASEURL ?>/home">Beranda</a> |
            <a href="<?= BASEURL ?>/barang">Barang</a>
        </nav>
    </header>
    <main>

<!-- File: app/Views/home/index.php -->
<h2>Selamat datang, <?= htmlspecialchars($nama) ?></h2>
<p>Anda sedang mengikuti mata kuliah
   <strong><?= htmlspecialchars($mataKuliah) ?></strong>.</p>

<h3>Daftar Menu</h3>
<ul>
    <?php foreach ($daftarMenu as $menu): ?>
        <li><?= htmlspecialchars($menu) ?></li>
    <?php endforeach; ?>
</ul>

<!-- File: app/Views/layouts/footer.php -->
    </main>
    <footer>
        <p>&copy; <?= date('Y') ?> Laboratorium Sistem Informasi — Praktikum PABW</p>
    </footer>
</body>
</html>

View hanya menampilkan data; tidak ada logika bisnis di dalamnya. Pemisahan header dan
footer membuat halaman baru cukup membuat berkas kontennya saja, dan perubahan header
otomatis berlaku pada seluruh halaman.

Tips Keamanan: bungkus seluruh data yang ditampilkan dengan htmlspecialchars() untuk
mencegah Cross-Site Scripting (XSS).

(d) Menguji render view
Akses http://localhost/inventaris-mvc/public/home, lalu ubah nilai 'nama' pada
HomeController dan muat ulang halaman untuk membuktikan view menampilkan data dinamis.

[GAMBAR 1.10 — Tangkapan layar halaman beranda pada peramban yang menampilkan judul
aplikasi dan menu navigasi dari header, konten sambutan dinamis, serta footer]
Gambar 1.10 Render view dinamis dengan templating header-konten-footer


================================================================================
1.4.6  MODEL, KONEKSI DATABASE (PDO), & OPERASI DATA
================================================================================
Model adalah lapisan yang merepresentasikan data dan aturan bisnis. Seluruh query
(SELECT, INSERT, UPDATE, DELETE) diisolasi di sini sehingga Controller tidak perlu tahu
detail SQL, dan View tidak boleh berisi query sama sekali.

PDO dipilih karena portabel antar-DBMS, mendukung prepared statement bawaan sehingga
aman dari SQL Injection, berorientasi objek, dan penanganan error-nya dapat
dikonfigurasi melalui exception.

(a) Koneksi basis data: core/Database.php
Koneksi dibuat sekali untuk seluruh siklus aplikasi menggunakan pola singleton.

<?php
// File: core/Database.php
namespace Core;

use PDO;
use PDOException;

class Database
{
    private static ?PDO $instance = null;

    private string $host;
    private string $dbName;
    private string $username;
    private string $password;
    private string $charset = 'utf8mb4';

    public function __construct()
    {
        $this->host     = DB_HOST;
        $this->dbName   = DB_NAME;
        $this->username = DB_USER;
        $this->password = DB_PASS;
    }

    public function getConnection(): PDO
    {
        if (self::$instance === null) {
            $dsn = "mysql:host={$this->host};dbname={$this->dbName};charset={$this->charset}";

            $options = [
                PDO::ATTR_ERRMODE            => PDO::ERRMODE_EXCEPTION,
                PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
                PDO::ATTR_EMULATE_PREPARES   => false,
            ];

            try {
                self::$instance = new PDO($dsn, $this->username, $this->password, $options);
            } catch (PDOException $e) {
                die('Koneksi basis data gagal: ' . $e->getMessage());
            }
        }

        return self::$instance;
    }
}
?>

Tiga opsi di atas berfungsi: memunculkan exception setiap error query, mengembalikan
hasil sebagai array asosiatif, dan memastikan prepared statement dieksekusi native oleh
basis data (bukan disimulasikan PHP).

(b) Base Model dan skema basis data
Base Model menampung operasi query umum sehingga tidak ditulis berulang di setiap Model
(prinsip DRY). Seluruh modul memakai satu basis data, yaitu db_inventaris.

<?php
// File: app/Models/BaseModel.php
namespace App\Models;

use Core\Database;
use PDO;

abstract class BaseModel
{
    protected PDO $db;

    public function __construct()
    {
        $this->db = (new Database())->getConnection();
    }

    protected function fetchAll(string $sql, array $params = []): array
    {
        $stmt = $this->db->prepare($sql);
        $stmt->execute($params);
        return $stmt->fetchAll();
    }

    protected function fetchOne(string $sql, array $params = []): ?array
    {
        $stmt = $this->db->prepare($sql);
        $stmt->execute($params);
        $result = $stmt->fetch();
        return $result === false ? null : $result;
    }

    protected function execute(string $sql, array $params = []): bool
    {
        $stmt = $this->db->prepare($sql);
        return $stmt->execute($params);
    }
}
?>

<?sql
CREATE DATABASE IF NOT EXISTS db_inventaris
    CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;

CREATE TABLE kategori (
    id            INT AUTO_INCREMENT PRIMARY KEY,
    nama_kategori VARCHAR(100) NOT NULL,
    keterangan    VARCHAR(255) DEFAULT NULL
);

CREATE TABLE barang (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    kode_barang VARCHAR(20)  NOT NULL UNIQUE,
    nama_barang VARCHAR(150) NOT NULL,
    id_kategori INT          NOT NULL,
    stok        INT          NOT NULL DEFAULT 0,
    satuan      VARCHAR(20)  NOT NULL DEFAULT 'unit',
    harga       DECIMAL(12,2) NOT NULL DEFAULT 0.00,
    created_at  TIMESTAMP    DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_barang_kategori FOREIGN KEY (id_kategori) REFERENCES kategori(id)
);

CREATE TABLE users (
    id         INT AUTO_INCREMENT PRIMARY KEY,
    nama       VARCHAR(100) NOT NULL,
    email      VARCHAR(100) NOT NULL UNIQUE,
    password   VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO kategori (nama_kategori, keterangan) VALUES
('Alat Tulis',   'Perlengkapan tulis kantor'),
('Elektronik',   'Perangkat elektronik dan aksesorisnya'),
('Rumah Tangga', 'Perlengkapan kebersihan dan rumah tangga');

INSERT INTO barang (kode_barang, nama_barang, id_kategori, stok, satuan, harga) VALUES
('BRG-001', 'Kertas HVS A4',     1,  25, 'rim',   55000.00),
('BRG-002', 'Pulpen Gel Hitam',  1, 120, 'pcs',    3500.00),
('BRG-003', 'Tinta Printer 664', 2,  10, 'botol', 89000.00),
('BRG-004', 'Kabel HDMI 1.5 m',  2,   7, 'pcs',   45000.00),
('BRG-005', 'Sabun Cuci Lantai', 3,  40, 'botol', 18000.00);

[GAMBAR 1.11 — Tangkapan layar phpMyAdmin yang memperlihatkan basis data
db_inventaris dengan tabel barang, kategori, dan users, serta lima baris data pada
tabel barang]
Gambar 1.11 Skema dan data awal db_inventaris

(c) Model spesifik: BarangModel
<?php
// File: app/Models/BarangModel.php
namespace App\Models;

class BarangModel extends BaseModel
{
    public function getAll(): array
    {
        $sql = "SELECT b.id, b.kode_barang, b.nama_barang, b.stok, b.satuan, b.harga,
                       k.nama_kategori
                FROM barang b
                JOIN kategori k ON k.id = b.id_kategori
                ORDER BY b.kode_barang ASC";
        return $this->fetchAll($sql);
    }

    public function findById(int $id): ?array
    {
        $sql = "SELECT b.id, b.kode_barang, b.nama_barang, b.stok, b.satuan, b.harga,
                       k.nama_kategori
                FROM barang b
                JOIN kategori k ON k.id = b.id_kategori
                WHERE b.id = ?";
        return $this->fetchOne($sql, [$id]);
    }
}
?>

(d) Prepared statement dan SQL Injection
Menyisipkan input pengguna langsung ke string query berbahaya. Bandingkan kedua bentuk
berikut.

<?php
// BERBAHAYA — input disisipkan langsung ke dalam query.
$id    = $_GET['id'];
$sql   = "SELECT * FROM barang WHERE id = " . $id;
$hasil = $pdo->query($sql);
// Jika $_GET['id'] bernilai "1 OR 1=1", seluruh data akan terekspos.

// AMAN — gunakan placeholder (?).
$stmt = $pdo->prepare("SELECT * FROM barang WHERE id = ?");
$stmt->execute([$id]);
$hasil = $stmt->fetch(PDO::FETCH_ASSOC);
?>

Query dan data dikirim terpisah ke basis data, sehingga nilai yang dikirim melalui
execute() diperlakukan sebagai data murni, bukan bagian perintah SQL.

Ingat: prepared statement hanya mengamankan nilai, bukan nama tabel atau kolom. Untuk
nama tabel/kolom dinamis, gunakan whitelist yang divalidasi lebih dahulu.

(e) Menghubungkan Model dengan Controller dan View
<?php
// File: app/Controllers/BarangController.php
namespace App\Controllers;

use Core\Controller;
use App\Models\BarangModel;

class BarangController extends Controller
{
    private BarangModel $barangModel;

    public function __construct()
    {
        $this->barangModel = new BarangModel();
    }

    public function index(): void
    {
        $data = [
            'title'  => 'Daftar Barang',
            'barang' => $this->barangModel->getAll(),
        ];

        $this->view('barang/index', $data);
    }

    public function detail(string $id = null): void
    {
        $barang = $this->barangModel->findById((int) $id);

        if ($barang === null) {
            http_response_code(404);
            exit('Barang tidak ditemukan.');
        }

        $this->view('barang/detail', ['title' => 'Detail Barang', 'barang' => $barang]);
    }
}
?>

Alur datanya: request pengguna menuju BarangController, Controller memanggil
BarangModel, Model mengeksekusi query via PDO, hasil dikembalikan ke Controller, lalu
diteruskan ke View untuk dirender menjadi HTML. View tidak mengetahui detail basis data,
dan Model tidak mengetahui bagaimana data ditampilkan.

Praktik Terbaik: selalu gunakan htmlspecialchars() saat menampilkan data dari basis data
di dalam View.


================================================================================
1.5  LATIHAN JURNAL
================================================================================
Sifat: dikerjakan di dalam sesi praktikum (65 menit, terbimbing).

STUDI KASUS — MELENGKAPI FONDASI SISTEM INVENTARIS BARANG

Pada sesi ini praktikan merangkai fondasi proyek Sistem Inventaris Barang sesuai
sub-bab 1.4.3 sampai 1.4.6, lalu menambahkan satu halaman baru. Hasilnya menjadi titik
awal yang dilanjutkan pada Modul 2 sampai 12.

Tugas 1 — Struktur dan basis data
  Bangun struktur direktori inventaris-mvc sesuai sub-bab 1.4.3, buat berkas
  config/config.php, public/index.php, public/.htaccess, .htaccess akar proyek, dan
  core/Autoloader.php. Buat basis data db_inventaris beserta tabel kategori, barang,
  dan users, lalu isi data awalnya.

Tugas 2 — Router, controller, dan view
  Buat core/App.php, core/Controller.php, app/Controllers/HomeController.php, serta
  layout header/footer dan view home/index sesuai sub-bab 1.4.4 dan 1.4.5.
  Pastikan halaman beranda tampil dan rute yang salah menghasilkan halaman 404.

Tugas 3 — Model dan halaman daftar barang
  Buat core/Database.php, app/Models/BaseModel.php, app/Models/BarangModel.php, dan
  BarangController::index() sehingga daftar barang tampil dalam tabel lengkap dengan
  nama kategorinya.

Tugas 4 — Halaman kategori
  Tambahkan halaman baru /kategori tanpa menduplikasi kode HTML dasar:
    a. Buat KategoriModel dengan method getAll() yang membaca tabel kategori.
    b. Buat KategoriController::index() yang mengirim data kategori ke view.
    c. Buat view kategori/index yang menampilkan daftar kategori dalam bentuk tabel.
    d. Tambahkan tautan "Kategori" pada navigasi di layout header.

  Buktikan bahwa penambahan halaman ini tidak memerlukan perintah require baru, karena
  autoloader sudah memetakan namespace App\ ke direktori app/.

Uji seluruh URL berikut dan catat hasilnya.

  No | URL yang diakses                                        | Hasil yang diharapkan
  ---+---------------------------------------------------------+--------------------------------
  1  | http://localhost/inventaris-mvc/public/                 | Halaman beranda tampil
  2  | http://localhost/inventaris-mvc/public/barang           | Daftar barang tampil
  3  | http://localhost/inventaris-mvc/public/kategori         | Daftar kategori tampil
  4  | http://localhost/inventaris-mvc/public/barang/detail/1  | Detail barang ID 1 tampil
  5  | http://localhost/inventaris-mvc/public/rute/salah       | Halaman 404 tampil

[GAMBAR 1.12 — Tangkapan layar halaman Daftar Barang pada peramban yang memperlihatkan
tabel berisi lima baris data barang (No, Kode, Nama Barang, Kategori, Stok, Satuan,
Harga) beserta menu navigasi dari layout header]
Gambar 1.12 Output Latihan Jurnal — halaman daftar barang

<!--KUNCI-->
KUNCI JAWABAN (SOURCE CODE)

Seluruh berkas proyek sudah dituliskan pada Dasar Teori: config/config.php (1.4.3),
core/Autoloader.php (1.4.3), core/App.php (1.4.4), core/Controller.php dan layout
(1.4.5), core/Database.php, app/Models/BaseModel.php, app/Models/BarangModel.php,
BarangController, dan script SQL db_inventaris (1.4.6). Bagian berikut hanya memuat
berkas yang belum muncul, yaitu berkas baru untuk Tugas 4.

1. app/Models/KategoriModel.php

<?php
// File: app/Models/KategoriModel.php
namespace App\Models;

class KategoriModel extends BaseModel
{
    public function getAll(): array
    {
        $sql = "SELECT id, nama_kategori, keterangan FROM kategori ORDER BY id ASC";
        return $this->fetchAll($sql);
    }
}
?>

2. app/Controllers/KategoriController.php

<?php
// File: app/Controllers/KategoriController.php
namespace App\Controllers;

use Core\Controller;
use App\Models\KategoriModel;

class KategoriController extends Controller
{
    private KategoriModel $kategoriModel;

    public function __construct()
    {
        $this->kategoriModel = new KategoriModel();
    }

    public function index(): void
    {
        $data = [
            'title'    => 'Daftar Kategori',
            'kategori' => $this->kategoriModel->getAll(),
        ];

        $this->view('kategori/index', $data);
    }
}
?>

3. app/Views/kategori/index.php

<!-- File: app/Views/kategori/index.php -->
<h2>Daftar Kategori</h2>
<table border="1" cellpadding="8" cellspacing="0">
    <thead>
        <tr>
            <th>No</th>
            <th>Nama Kategori</th>
            <th>Keterangan</th>
        </tr>
    </thead>
    <tbody>
        <?php if (empty($kategori)): ?>
            <tr><td colspan="3">Belum ada data kategori.</td></tr>
        <?php else: ?>
            <?php $no = 1; foreach ($kategori as $item): ?>
                <tr>
                    <td><?= $no++ ?></td>
                    <td><?= htmlspecialchars($item['nama_kategori']) ?></td>
                    <td><?= htmlspecialchars((string) $item['keterangan']) ?></td>
                </tr>
            <?php endforeach; ?>
        <?php endif; ?>
    </tbody>
</table>

4. app/Views/layouts/header.php — tambahan di dalam elemen <nav>

<a href="<?= BASEURL ?>/kategori">Kategori</a>

5. app/Views/barang/index.php

<!-- File: app/Views/barang/index.php -->
<h2>Daftar Barang</h2>
<table border="1" cellpadding="8" cellspacing="0">
    <thead>
        <tr>
            <th>No</th>
            <th>Kode</th>
            <th>Nama Barang</th>
            <th>Kategori</th>
            <th>Stok</th>
            <th>Satuan</th>
            <th>Harga</th>
        </tr>
    </thead>
    <tbody>
        <?php if (empty($barang)): ?>
            <tr><td colspan="7">Belum ada data barang.</td></tr>
        <?php else: ?>
            <?php $no = 1; foreach ($barang as $item): ?>
                <tr>
                    <td><?= $no++ ?></td>
                    <td><?= htmlspecialchars($item['kode_barang']) ?></td>
                    <td><?= htmlspecialchars($item['nama_barang']) ?></td>
                    <td><?= htmlspecialchars($item['nama_kategori']) ?></td>
                    <td><?= htmlspecialchars((string) $item['stok']) ?></td>
                    <td><?= htmlspecialchars($item['satuan']) ?></td>
                    <td>Rp<?= number_format((float) $item['harga'], 0, ',', '.') ?></td>
                </tr>
            <?php endforeach; ?>
        <?php endif; ?>
    </tbody>
</table>

6. app/Views/barang/detail.php

<!-- File: app/Views/barang/detail.php -->
<h2>Detail Barang</h2>
<table border="1" cellpadding="8" cellspacing="0">
    <tr><th align="left">Kode Barang</th><td><?= htmlspecialchars($barang['kode_barang']) ?></td></tr>
    <tr><th align="left">Nama Barang</th><td><?= htmlspecialchars($barang['nama_barang']) ?></td></tr>
    <tr><th align="left">Kategori</th><td><?= htmlspecialchars($barang['nama_kategori']) ?></td></tr>
    <tr><th align="left">Stok</th><td><?= htmlspecialchars((string) $barang['stok']) ?> <?= htmlspecialchars($barang['satuan']) ?></td></tr>
    <tr><th align="left">Harga</th><td>Rp<?= number_format((float) $barang['harga'], 0, ',', '.') ?></td></tr>
</table>

7. public/assets/css/style.css

body { font-family: Arial, Helvetica, sans-serif; margin: 0; color: #222; }
header { background: #1f4e79; color: #fff; padding: 16px 24px; }
header h1 { margin: 0 0 8px 0; font-size: 22px; }
header nav a { color: #fff; text-decoration: none; }
main { padding: 24px; }
footer { border-top: 1px solid #ddd; padding: 12px 24px; font-size: 13px; color: #666; }
table { border-collapse: collapse; }
<!--/KUNCI-->


================================================================================
1.6  TUGAS AKHIR
================================================================================
Sifat: dikerjakan sendiri, tanpa berdiskusi dengan praktikan lain (20 menit).
Kumpulkan berkas kode sumber dan tangkapan layar hasil keluarannya.

Soal 1 — OOP Dasar
  Buat class KategoriInventaris dengan ketentuan:
    a. Property private: id, namaKategori, keterangan.
    b. Constructor untuk mengisi ketiga property tersebut.
    c. Method label() yang mengembalikan string dengan format
       "KAT-<id> | <namaKategori>".
    d. Buat tiga object dengan data berbeda lalu tampilkan hasil label() masing-masing.

<!--KUNCI-->
  Kunci Jawaban:

  <?php
  class KategoriInventaris
  {
      private int $id;
      private string $namaKategori;
      private string $keterangan;

      public function __construct(int $id, string $namaKategori, string $keterangan)
      {
          $this->id           = $id;
          $this->namaKategori = $namaKategori;
          $this->keterangan   = $keterangan;
      }

      public function label(): string
      {
          return "KAT-{$this->id} | {$this->namaKategori}";
      }
  }

  $k1 = new KategoriInventaris(1, "Alat Tulis", "Perlengkapan tulis kantor");
  $k2 = new KategoriInventaris(2, "Elektronik", "Perangkat elektronik");
  $k3 = new KategoriInventaris(3, "Rumah Tangga", "Perlengkapan kebersihan");

  echo $k1->label() . "\n";
  echo $k2->label() . "\n";
  echo $k3->label() . "\n";
  ?>

  Output: KAT-1 | Alat Tulis / KAT-2 | Elektronik / KAT-3 | Rumah Tangga

  Penilaian: property private, constructor tepat, format label() sesuai, tiga object
  ditampilkan.
<!--/KUNCI-->

Soal 2 — Halaman Detail Barang
  Lengkapi proyek inventaris-mvc dengan method BarangController::detail($id) yang
  memanggil BarangModel::findById(). Jika barang tidak ditemukan, kembalikan kode status
  HTTP 404 dan tampilkan pesan "Barang tidak ditemukan.". Jika ditemukan, tampilkan
  detail barang pada view barang/detail. Uji dengan /barang/detail/1 dan
  /barang/detail/99.

<!--KUNCI-->
  Kunci Jawaban: lihat BarangController::detail() pada sub-bab 1.4.6(e) dan view
  app/Views/barang/detail.php pada Kunci Jawaban Latihan Jurnal bagian 6.

  Poin penilaian: parameter di-cast (int) sebelum dipakai; percabangan if ($barang ===
  null) mengembalikan http_response_code(404); data dibungkus htmlspecialchars(); kedua
  kondisi diuji dan dilampirkan.
<!--/KUNCI-->

Soal 3 — Analisis
  Jelaskan mengapa query basis data tidak boleh dituliskan di dalam berkas View,
  kaitkan dengan prinsip Separation of Concerns, dan sertakan satu contoh skenario
  perubahan yang membuktikan jawaban Anda.

<!--KUNCI-->
  Kunci Jawaban (poin yang diharapkan):

  1. View hanya bertanggung jawab menampilkan data. Menuliskan query di View membuatnya
     memikul dua tanggung jawab sekaligus sehingga prinsip Separation of Concerns
     dilanggar dan kode kembali menjadi spaghetti code.
  2. Perubahan skema basis data — misalnya menambah kolom baru pada tabel barang —
     mengharuskan pencarian dan pengubahan di banyak berkas View, bukan hanya di satu
     berkas Model.
  3. Contoh skenario: jika query diletakkan pada Model, mengganti DBMS dari MySQL ke
     PostgreSQL hanya menuntut perubahan pada kelas Database dan query di Model,
     sedangkan berkas View tidak perlu disentuh.
<!--/KUNCI-->


================================================================================
DAFTAR GAMBAR YANG PERLU DIAMBIL
================================================================================
Gambar 1.1  Class, Object, Properties, dan Methods
Gambar 1.2  Visibilitas Data (public, protected, private)
Gambar 1.3  Constructor dan Destructor
Gambar 1.4  Pewarisan (Inheritance) dan Overriding Method
Gambar 1.5  Namespace dan autoloader PSR-4
Gambar 1.6  Anatomi arsitektur MVC
Gambar 1.7  Struktur direktori proyek inventaris-mvc
Gambar 1.8  Alur request dari peramban menuju index.php melalui router
Gambar 1.9  Halaman 404 Not Found
Gambar 1.10 Render view dinamis dengan templating header-konten-footer
Gambar 1.11 Skema dan data awal db_inventaris
Gambar 1.12 Output Latihan Jurnal - halaman daftar barang
Gambar 1.13 Output Tugas Akhir Soal 1
Gambar 1.14 Output Tugas Akhir Soal 2 - detail barang (data ada dan tidak ada)
