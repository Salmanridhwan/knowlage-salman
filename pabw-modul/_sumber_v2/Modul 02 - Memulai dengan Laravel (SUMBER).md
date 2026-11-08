MODUL 2 — MEMULAI DENGAN LARAVEL


================================================================================
1.1  TUJUAN
================================================================================
Setelah mengikuti praktikum ini mahasiswa diharapkan dapat:

1. Menjelaskan alasan transisi dari MVC native (Modul 1) menuju framework beserta
   konsekuensi framework yang bersifat opinionated.
2. Memverifikasi prasyarat sistem: versi PHP, ekstensi wajib, Composer, dan
   autoloading PSR-4.
3. Memasang proyek Laravel pada environment laboratorium, baik melalui Composer
   maupun melalui Laravel Installer, beserta konfigurasi awalnya.
4. Memetakan komponen MVC yang telah dibangun pada Modul 1 ke padanannya di
   Laravel: routing, controller, model, view, dan struktur direktori.
5. Memindahkan konfigurasi sensitif ke berkas .env, mengamankan APP_KEY, dan
   menghubungkan Laravel ke basis data db_inventaris warisan Modul 1.
6. Menggunakan Artisan CLI dan Tinker untuk membangkitkan berkas, memeriksa rute,
   mengelola cache, serta menguji konfigurasi dan koneksi basis data.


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

Proyek ini adalah kelanjutan langsung proyek Modul 1 (inventaris-mvc). Basis data
db_inventaris beserta tabel kategori dan barang yang dibuat pada Modul 1 dipakai
ulang, sehingga aplikasi Laravel yang dibangun pada modul ini langsung menyajikan
data yang sudah ada. Simpan hasil Modul 1 jangan dihapus — seluruh modul berikutnya
memakai basis data yang sama.


================================================================================
1.3  LATIHAN TUGAS PENDAHULUAN
================================================================================
Kerjakan sebelum sesi praktikum. Jawaban ditulis pada lembar terpisah dan
dikumpulkan kepada asisten praktikum pada awal sesi.

1.  Apa perbedaan utama antara framework dan pustaka (library) biasa?
2.  Jelaskan istilah framework opinionated dan sebutkan dua konsekuensinya bagi
    developer.
3.  Pada Modul 1 kita menulis router sendiri memakai $_GET['url']. Sebutkan
    padanan berkas router tersebut di Laravel serta dua berkas rutenya.
4.  Berapa versi PHP minimal yang disyaratkan Laravel 13, dan apa yang terjadi
    bila versi PHP pada PC laboratorium lebih rendah?
5.  Sebutkan minimal enam ekstensi PHP yang wajib aktif agar Laravel berjalan,
    dan jelaskan fungsi dua di antaranya.
6.  Apa fungsi Composer dalam proyek PHP modern? Bandingkan dengan posisi npm
    pada Node.js atau pip pada Python.
7.  Jelaskan perbedaan vendor/ , composer.json, dan composer.lock, lalu jelaskan
    berkas mana yang harus masuk ke repositori Git.
8.  Jelaskan aturan pemetaan namespace ke direktori pada standar PSR-4.
9.  Sebuah kelas berada pada namespace App\Services\Barang dengan nama kelas
    Barang. Di direktori mana berkas tersebut harus disimpan bila autoload
    memetakan App\ dengan app/ ?
10. Sebutkan tiga penyebab umum error Class not found pada Laravel dan cara
    memeriksanya satu per satu.
11. Jelaskan perbedaan berkas .env dan .env.example, serta berkas mana yang
    tidak boleh di-commit ke Git.
12. Apa fungsi APP_KEY dan mengapa nilainya harus berbeda di setiap mesin?
13. Jelaskan perbedaan rute yang ditulis pada routes/web.php dan routes/api.php,
    ditinjau dari sesi, CSRF, dan format respons.
14. Apa itu Tinker dan dalam situasi seperti apa ia lebih tepat dipakai
    dibandingkan membuat rute atau controller sementara?


================================================================================
1.4  DASAR TEORI
================================================================================

================================================================================
1.4.1  Transisi Native MVC ke Framework & System Prerequisites
================================================================================
(a) Refleksi Arsitektur MVC pada Modul 1
Pada Modul 1 kita membangun sendiri seluruh komponen MVC secara manual. Praktikan
menulis router, membuat base controller, menghubungkan model ke basis data melalui
PDO, dan menyusun view. Pendekatan ini sangat baik untuk memahami cara kerja
sebuah aplikasi, karena setiap lapisan terlihat transparan dan dapat ditelusuri
baris demi baris.

Namun pendekatan native menyisakan beberapa masalah berulang yang harus
diselesaikan sendiri setiap kali memulai proyek baru:

- Boilerplate berulang: router, koneksi basis data, dan penanganan error ditulis
  ulang dari nol pada setiap proyek.
- Keamanan manual: perlindungan terhadap SQL Injection, XSS, dan CSRF harus
  diimplementasikan sendiri, dan kesalahan kecil pada satu berkas dapat membuka
  celah pada seluruh aplikasi.
- Struktur tidak konsisten: setiap developer dapat menempatkan berkas di lokasi
  yang berbeda sehingga kolaborasi menjadi sulit.
- Ekosistem tertutup: sulit memanfaatkan pustaka pihak ketiga secara rapi tanpa
  manajemen dependensi.

(b) Pengertian Framework Opinionated
Laravel disebut sebagai framework opinionated, yaitu framework yang telah
menetapkan konvensi dan aturan baku mengenai cara menyusun aplikasi. Framework ini
"berpendapat" tentang di mana controller diletakkan, bagaimana penamaan model, dan
bagaimana migrasi basis data dijalankan.

Konsekuensinya kebebasan developer sedikit berkurang, tetapi sebagai gantinya
diperoleh efisiensi dan konsistensi. Konvensi yang sama berlaku di seluruh dunia,
sehingga kode mudah dipahami oleh developer lain dan dokumentasi framework dapat
langsung diterapkan.

Analogi: MVC native seperti membangun rumah dari batu bata satu per satu —
fleksibel, tetapi melelahkan. Framework opinionated seperti rumah prefab
berkualitas: tata letaknya sudah ditentukan, Anda tinggal menyesuaikan
interiornya. Tugas kita bukan lagi membuat fondasi, melainkan membangun fitur
bisnis di atasnya.

(c) Verifikasi Runtime dan Ekstensi Sistem
Laravel modern menetapkan syarat minimum versi PHP dan bergantung pada sejumlah
ekstensi bawaan. Jika salah satu ekstensi tidak aktif, aplikasi dapat gagal
berjalan dengan pesan error yang membingungkan. Oleh karena itu langkah pertama
sebelum instalasi adalah audit environment.

Praktikum ini memakai Laravel 13, sehingga versi PHP minimal yang disyaratkan
adalah PHP 8.3. Periksa versi PHP yang aktif melalui terminal atau Command Prompt:

```
php -v
```

[GAMBAR 2.1 — Tangkapan layar terminal yang menampilkan keluaran perintah php -v,
berupa versi PHP 8.3.26 beserta keterangan build-nya]
Gambar 2.1 Pengecekan Versi PHP

Bila keluaran menunjukkan versi di bawah 8.3 (misalnya 8.0 atau 7.4), runtime PHP
harus diperbarui lebih dahulu. Pada Laragon, versi PHP diganti melalui menu
Preferences > PHP; pada XAMPP, unduh rilis PHP yang lebih baru dan ganti isi
folder php. Jangan melanjutkan instalasi sebelum versi PHP memenuhi syarat, karena
Composer akan menolak memasang paket laravel/laravel.

Ekstensi berikut harus aktif pada konfigurasi PHP. Masing-masing memiliki peran
spesifik:

- pdo — lapisan abstraksi koneksi basis data; pondasi yang sama dengan yang
  dipakai pada Modul 1.
- mbstring — penanganan string multibyte (UTF-8), penting untuk teks berbahasa
  Indonesia dan karakter non-ASCII.
- openssl — kriptografi, enkripsi, dan hashing; dibutuhkan untuk cookie, session,
  serta HTTPS.
- tokenizer — memungkinkan PHP membaca token kode; dipakai Blade dan berbagai
  komponen internal.
- xml — pemrosesan data berformat XML, termasuk konfigurasi dan paket tertentu.
- ctype — validasi karakter dan pemeriksaan tipe data teks.
- json — enkode/dekode JSON; krusial untuk interaksi API dan konfigurasi.
- bcmath — aritmetika presisi tinggi untuk bilangan besar; dibutuhkan oleh
  beberapa pustaka keamanan dan validasi.

Catatan: sejak PHP 8, ekstensi json menjadi bagian inti (selalu aktif) dan tidak
lagi dapat dinyatakan terpisah pada php.ini. Meskipun demikian, pastikan fungsi
json_encode() dan json_decode() dapat dipanggil tanpa error.

Jalankan perintah berikut untuk menampilkan daftar seluruh ekstensi yang aktif:

```
php -m
```

Untuk menyaring hanya ekstensi tertentu, gunakan pencarian. Pada Windows (Command
Prompt/PowerShell):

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

Perlu diketahui, findstr mencocokkan kata kunci sebagai bagian dari teks sehingga
kata "xml" juga menampilkan xmlreader dan xmlwriter. Daftar yang muncul bisa
sedikit lebih panjang dari yang dicari; yang penting seluruh ekstensi wajib di
atas ada di dalamnya.

Cara alternatif yang lebih ringkas adalah memeriksa fungsi phpinfo() melalui skrip
sementara:

<?php
// simpan sebagai info.php lalu akses via browser
phpinfo();
?>

Peringatan Keamanan: berkas info.php hanya untuk keperluan pengecekan. Hapus
berkas tersebut segera setelah selesai agar tidak menjadi celah kebocoran
informasi.

Bila ada ekstensi yang belum aktif, buka berkas php.ini (cari lokasinya dengan
php --ini) dan hilangkan tanda komentar pada baris yang sesuai:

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

Setelah menyimpan perubahan, restart layanan web (Apache/Nginx) atau hentikan dan
jalankan ulang server lokal Laragon/XAMPP, lalu jalankan kembali php -m untuk
memastikan ekstensi sudah terdeteksi.

Panduan cepat per environment:

- Laragon: pilih versi PHP melalui menu Preferences > PHP. Ekstensi diaktifkan
  melalui php.ini pada folder versi PHP terkait (mis. bin/php/php8.3/php.ini).
- XAMPP: sunting php.ini pada folder xampp/php/php.ini, kemudian restart Apache
  melalui Control Panel.
- Laravel Herd: versi PHP dan ekstensi sudah terkelola otomatis. Ganti versi PHP
  melalui menu Herd, lalu jalankan php -m untuk konfirmasi.

(d) Composer sebagai Dependency Manager
Pada Modul 1, jika membutuhkan pustaka pihak ketiga kita mengunduh berkasnya
secara manual lalu menuliskan require di awal skrip. Cara ini rapuh: sulit
melacak versi, tidak ada pembaruan otomatis, dan rentan konflik antar-pustaka.

Composer adalah dependency manager untuk PHP, berperan layaknya npm pada Node.js
atau pip pada Python. Composer akan membaca daftar kebutuhan pustaka yang kita
deklarasikan, mengunduh pustaka beserta dependensinya secara otomatis dari
repositori Packagist, mencatat versi pasti yang terpasang agar konsisten di setiap
mesin, dan membangun autoloader sehingga kelas dapat dipanggil tanpa require
manual.

Verifikasi instalasi Composer:

```
composer --version
```

Keluaran yang benar kurang lebih berupa "Composer version 2.8.x". Pastikan
Composer yang dipakai adalah versi 2.x.

Berkas composer.json adalah manifest proyek: di sinilah identitas proyek,
dependensi, dan konfigurasi autoloading dinyatakan. Contoh minimalnya:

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

Penjelasan elemen penting:

- require — daftar dependensi beserta batasan versi. Tanda ^8.3 berarti "minimal
  8.3, tetapi tidak sampai versi 9".
- autoload — pemetaan namespace ke direktori, dibahas pada bagian berikutnya.
- config — opsi tambahan seperti mengoptimalkan autoloader untuk performa.

Saat composer install dijalankan pertama kali, Composer membuat berkas
composer.lock (mengunci versi pasti) dan folder vendor/ (berisi pustaka yang
terunduh).

Penting: folder vendor/ tidak boleh dimasukkan ke dalam Git. Yang di-commit adalah
composer.json dan composer.lock. Developer lain cukup menjalankan composer install
untuk mereplikasi lingkungan yang identik. Perintah composer update berbeda: ia
akan memperbarui pustaka sesuai batasan versi dan mengubah composer.lock.

(e) Autoloading Standar PSR-4
PSR-4 adalah standar penamaan dan pemetaan namespace ke struktur direktori yang
ditetapkan oleh PHP-FIG. Aturan intinya: sebuah namespace dipetakan ke sebuah base
directory, dan sisa namespace merepresentasikan sub-folder relatif terhadap base
tersebut.

Contoh pemetaan:

```
"autoload": {
    "psr-4": {
        "App\\": "app/"
    }
}
```

Dengan pemetaan tersebut, aturan konversinya adalah sebagai berikut:

- Namespace App\ dipetakan ke direktori app/.
- Setiap pemisah \ pada namespace menjadi pemisah direktori (/).
- Nama kelas sama persis dengan nama berkas (peka huruf besar-kecil).

Sebagai contoh, kelas berikut berada pada namespace App\Services:

<?php

namespace App\Services;

class Greeter
{
    public function halo(string $nama): string
    {
        return "Halo, {$nama}! Selamat datang di Laravel.";
    }
}

Berkas ini harus disimpan pada path app/Services/Greeter.php. Setelah autoloader
dibuat, kelas dapat dipakai tanpa require:

<?php

require __DIR__ . '/vendor/autoload.php';

use App\Services\Greeter;

$greeter = new Greeter();
echo $greeter->halo('Mahasiswa');
?>

Jika konfigurasi autoload pada composer.json diubah, jalankan perintah berikut
agar peta autoloader diperbarui:

```
composer dump-autoload
```

Kesalahan umum: error Class not found hampir selalu disebabkan oleh (1) path
berkas yang tidak sesuai struktur namespace, (2) huruf besar-kecil nama berkas
yang tidak cocok, atau (3) lupa menjalankan composer dump-autoload setelah
mengubah pemetaan. Periksa ketiganya secara berurutan.

Kesimpulan sub-bab: transisi dari MVC native menuju Laravel bukan berarti
meninggalkan konsep yang telah dipelajari, melainkan memindahkan pekerjaan teknis
berulang kepada framework agar kita dapat berfokus pada logika bisnis. Pondasi
keberhasilan terletak pada prasyarat sistem yang terpenuhi: runtime PHP 8.3+,
ekstensi wajib yang aktif, serta Composer dan autoloading PSR-4 yang berfungsi
dengan benar.


================================================================================
1.4.2  Workflow Instalasi Laravel di Environment Lab
================================================================================
Prasyarat environment laboratorium. Sebelum memulai instalasi, pastikan seluruh
prasyarat berikut telah terpenuhi pada komputer laboratorium. Ketidaksesuaian
versi prasyarat merupakan penyebab paling umum kegagalan instalasi.

- PHP 8.3 atau lebih baru beserta ekstensi wajib: openssl, pdo, mbstring,
  tokenizer, xml, ctype, json, dan bcmath.
- Composer versi terbaru (2.x).
- Web server lokal seperti Apache/Nginx, atau cukup menggunakan built-in server
  PHP saat pengembangan.
- Database server seperti MySQL/MariaDB, PostgreSQL, atau SQLite sebagai opsi
  ringan.
- Node.js dan NPM, dibutuhkan bila ingin mengompilasi aset front-end dengan Vite.

Jalankan perintah php -v dan composer -V di terminal untuk memverifikasi versi.

Metode 1: Instalasi via Composer Project
Metode ini merupakan cara standar yang paling direkomendasikan untuk lingkungan
laboratorium. Perintah composer create-project mengunduh paket laravel/laravel
beserta seluruh dependensinya secara bersih ke dalam sebuah direktori baru.
Keunggulannya adalah sifatnya yang self-contained sehingga tidak mengubah
konfigurasi global pada komputer laboratorium yang dipakai bersama.

Langkah 1: Menentukan lokasi proyek. Buka terminal, kemudian arahkan ke direktori
kerja laboratorium.

```
cd C:\laragon\www
pwd
```

Langkah 2: Menjalankan perintah create-project. Ganti nama-proyek dengan nama
proyek yang diinginkan, pada praktikum ini inventaris-laravel.

```
composer create-project laravel/laravel inventaris-laravel
```

Apabila ingin memilih versi Laravel tertentu, tambahkan argumen versi di akhir
perintah.

```
composer create-project laravel/laravel inventaris-laravel "^13.0"
```

[GAMBAR 2.3 — Tangkapan layar terminal yang menampilkan proses composer
create-project laravel/laravel beserta hasil akhirnya, mulai dari pesan Creating
a "laravel/laravel" project, pembuatan Application key, hingga peringatan sqlite]
Gambar 2.3 Instalasi via Composer Project

Catatan: pada akhir proses, composer create-project menjalankan beberapa skrip
otomatis, termasuk membuat Application key dan mencoba menjalankan migrasi awal.
Bila muncul peringatan "could not find driver (Connection: sqlite ...)" berarti
ekstensi sqlite3 belum aktif pada PC laboratorium. Peringatan ini tidak
menggagalkan instalasi dan akan hilang setelah basis data diarahkan ke MySQL pada
sub-bab 1.4.4.

Tips: proses create-project membutuhkan koneksi internet stabil karena mengunduh
paket dari repositori Packagist. Jika jaringan laboratorium menggunakan proxy,
konfigurasikan terlebih dahulu melalui composer config -g http-proxy.

Langkah 3: Masuk ke direktori proyek dan periksa isinya.

```
cd inventaris-laravel
ls -la
```

Struktur direktori utama yang akan terlihat mencakup app/, config/, database/,
public/, resources/, routes/, serta berkas .env dan composer.json.

[GAMBAR 2.4 — Tangkapan layar panel Explorer yang memperlihatkan struktur direktori
proyek inventaris-laravel beserta berkas-berkas penting di dalamnya]
Gambar 2.4 Struktur Direktori Proyek

Langkah 4: Konfigurasi environment. Composer biasanya menyalin berkas .env.example
menjadi .env secara otomatis. Jika belum ada, salin secara manual lalu buat
application key.

```
cp .env.example .env
php artisan key:generate
```

Metode 2: Instalasi via Laravel Installer CLI
Metode ini memanfaatkan paket laravel/installer yang dipasang secara global.
Setelah terpasang, perintah laravel new dapat digunakan untuk membuat proyek baru
dengan langkah yang lebih ringkas. Metode ini ideal bila komputer laboratorium
bersifat dedicated dan sering dipakai untuk membuat banyak proyek. Pada PC
laboratorium yang dibagi pakai, metode 1 lebih dianjurkan karena tidak mengubah
konfigurasi global.

Langkah 1: Instal Laravel Installer secara global.

```
composer global require laravel/installer
```

Langkah 2: Pastikan direktori bin global Composer terdaftar pada variabel PATH.
Pada Windows, tambahkan folder %APPDATA%\Composer\vendor\bin ke dalam variabel
Environment PATH melalui System Properties. Langkah ini umumnya menuntut hak akses
administrator; bila tidak diizinkan, gunakan metode 1.

Peringatan: setelah proses instalasi, lakukan logout/login atau restart terminal
agar perubahan variabel PATH dikenali oleh sistem. Jika tidak, terminal akan terus
menampilkan pesan "command not found: laravel" meskipun instalasi telah berhasil.

Langkah 3: Verifikasi instalasi installer.

```
laravel --version
```

Langkah 4: Membuat proyek baru.

```
laravel new inventaris-laravel
```

Bila ingin menggunakan repositori awal tertentu atau mengaktifkan Git secara
otomatis, gunakan opsi berikut.

```
laravel new inventaris-laravel --git
laravel new inventaris-laravel --branch=main
```

Opsi Interaktif Setup
Pada versi Laravel modern, proses instalasi awal tidak lagi sepenuhnya otomatis.
Installer menampilkan beberapa pertanyaan interaktif untuk menentukan konfigurasi
dasar proyek. Memahami setiap opsi penting agar struktur proyek sesuai kebutuhan
praktikum.

1. Pemilihan testing framework default. Installer menanyakan kerangka pengujian
   yang akan dipakai. Pilihan umumnya adalah Pest dan PHPUnit.

- Pest: framework pengujian modern dengan sintaks ringkas dan ekspresif.
  Direkomendasikan untuk proyek baru.
- PHPUnit: framework pengujian klasik bawaan PHP, lebih banyak referensi dan
  dokumentasi, cocok untuk pembelajaran konsep dasar pengujian.

```
Which testing framework do you prefer?
  [0] Pest
  [1] PHPUnit
> 1
```

Catatan: untuk keperluan praktikum yang menekankan pemahaman dasar, memilih
PHPUnit seringkali lebih tepat karena sintaksnya eksplisit dan banyak ditemukan
pada referensi akademik.

2. Pemilihan database driver default. Installer menanyakan basis data yang akan
   digunakan. Pilihan yang tersedia umumnya mencakup SQLite, MySQL, MariaDB,
   PostgreSQL, dan SQL Server.

```
Which database will your application use?
  [0] SQLite
  [1] MySQL
  [2] MariaDB
  [3] PostgreSQL
  [4] SQL Server
> 1
```

Setelah memilih, installer akan memperbarui berkas .env dan menjalankan migrasi
basis data secara otomatis bila diizinkan.

```
Would you like to run the default database migrations? (yes/no) [yes]:
> yes
```

3. Pemilihan starter kit (opsional). Installer menawarkan starter kit, yaitu
   kerangka awal yang sudah menyertakan fitur autentikasi dan antarmuka siap pakai.
   Opsi yang umum adalah None, React, Vue, dan Livewire.

```
Would you like to install a starter kit? (yes/no) [no]:
> no
```

Tips: untuk praktikum instalasi dan konfigurasi dasar, pilih None agar struktur
proyek tetap minimal dan mudah dianalisis. Starter kit dapat ditambahkan kemudian
pada pertemuan lanjutan.

Verifikasi Instalasi
Setelah seluruh proses selesai, lakukan verifikasi untuk memastikan proyek dapat
dijalankan dengan baik.

1. Masuk ke direktori proyek.

```
cd inventaris-laravel
```

2. Jalankan server pengembangan lokal.

```
php artisan serve
```

3. Buka peramban dan akses alamat http://127.0.0.1:8000

4. Halaman sambutan (welcome page) Laravel akan muncul. Jika demikian, instalasi
   dinyatakan berhasil.

[GAMBAR 2.5 — Tangkapan layar peramban yang menampilkan halaman sambutan Laravel
13 beserta menu dokumentasi dan tautan Laracasts]
Gambar 2.5 Verifikasi Instalasi

Daftar rute yang terdaftar juga dapat diperiksa dengan perintah berikut.

```
php artisan route:list
```


================================================================================
1.4.3  Bedah Arsitektur & Pemetaan Direktori (MVC Mapping)
================================================================================

1. Memahami Konsep MVC

1.1 Konsep dasar MVC
Model-View-Controller (MVC) adalah pola arsitektur perangkat lunak yang memisahkan
aplikasi menjadi tiga komponen utama dengan tanggung jawab berbeda. Tujuan
utamanya adalah menjaga keterbacaan kode serta memudahkan pemeliharaan
(maintainability) dengan menerapkan prinsip separation of concerns. Laravel
mengadopsi pola ini secara konsisten di seluruh lapisan aplikasinya.

Secara garis besar, ketiga komponen tersebut bekerja sebagai berikut:

- Model bertanggung jawab atas representasi data dan interaksi dengan basis data.
  Dalam Laravel, model dibangun di atas Eloquent ORM yang memetakan tabel basis
  data menjadi kelas objek.
- View bertanggung jawab atas penyajian antarmuka pengguna. Laravel menggunakan
  mesin templating Blade dengan ekstensi berkas .blade.php.
- Controller bertanggung jawab menerima request, memproses logika aplikasi,
  memanggil model bila diperlukan, lalu mengembalikan respons berupa view atau
  data JSON.

Analogi sederhana: bayangkan sebuah restoran. Controller adalah pelayan yang
menerima pesanan dari pelanggan. Model adalah dapur yang mengolah bahan mentah
menjadi hidangan. View adalah piring saji yang menyajikan hidangan tersebut agar
tampak menarik di hadapan pelanggan.

1.2 Alur eksekusi request dalam Laravel
Seluruh lalu lintas request HTTP pada aplikasi Laravel bermuara pada satu titik
masuk tunggal (single entry point), yaitu berkas public/index.php. Berkas ini
berperan sebagai gerbang yang menginisialisasi kerangka kerja, memuat autoloader
Composer, menyalakan kernel aplikasi, dan meneruskan request ke sistem routing.
Setelah rute ditemukan, request diteruskan ke controller yang sesuai, kemudian
respons dikirimkan kembali ke peramban.

[GAMBAR 2.6 — Diagram alur eksekusi request pada Laravel, mulai dari peramban,
public/index.php, bootstrap/app.php, router, controller, model, basis data, view
Blade, hingga respons HTML yang kembali ke peramban]
Gambar 2.6 Alur Eksekusi Request pada Laravel

Perhatikan bahwa perbedaan besar dengan Modul 1 terletak pada langkah 2 dan 3:
pada proyek native, berkas public/index.php kita isi sendiri untuk memanggil
Autoloader dan App; pada Laravel berkas tersebut sudah disediakan dan hanya perlu
dipahami isinya.

2. Pemetaan Komponen Inti MVC (Direktori app/ dan resources/)

Bagian ini merupakan inti dari praktikum. Mahasiswa akan membedah dua direktori
utama yang menampung komponen-komponen MVC, lalu membandingkannya dengan komponen
sejenis yang dibangun manual pada Modul 1.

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
Direktori ini menampung seluruh kelas Controller yang berfungsi sebagai perantara
antara request pengguna dan logika bisnis aplikasi. Setiap controller umumnya
berisi beberapa method (disebut juga action) yang masing-masing menangani jenis
permintaan tertentu, seperti menampilkan daftar, menyimpan data baru,
memperbarui, atau menghapus data.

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

Perhatikan bahwa controller tidak berisi kueri basis data mentah, melainkan
memanggil Model (Barang) dan mengembalikan view. Inilah wujud nyata pemisahan
tanggung jawab. Bandingkan dengan BarangController pada Modul 1 yang masih memuat
pemanggilan PDO secara langsung.

2.2 app/Models/ — kelas entitas data (Eloquent ORM)
Direktori ini menyimpan kelas-kelas Model yang merepresentasikan tabel pada basis
data. Model dibangun di atas Eloquent ORM, sebuah pustaka yang memungkinkan
interaksi dengan basis data memakai sintaks berorientasi objek tanpa menulis
kueri SQL secara langsung. Direktori ini menjadi landasan utama untuk Modul 3.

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

Tips penamaan: secara konvensi, nama model memakai bentuk tunggal (singular) dan
berhuruf kapital di awal, seperti Barang atau User. Eloquent otomatis memetakan
model Produk ke tabel produk (bentuk jamak). Karena tabel warisan Modul 1 sudah
bernama barang, properti $table perlu ditulis eksplisit seperti contoh di atas.

2.3 resources/views/ — penyimpanan tampilan frontend (Blade)
Direktori ini menampung seluruh berkas tampilan aplikasi. Laravel memakai mesin
templating Blade yang ditandai dengan ekstensi .blade.php. Blade memungkinkan
penulisan HTML yang dipadukan dengan sintaks khusus untuk menampilkan data
dinamis, membuat kondisi, dan melakukan perulangan.

```
<!-- resources/views/barang/index.blade.php -->

<h1>Daftar Barang</h1>

<ul>
    @foreach ($barang as $item)
        <li>{{ $item->nama_barang }} - Rp {{ number_format($item->harga, 0, ',', '.') }}</li>
    @endforeach
</ul>
```

Sintaks {{ ... }} berfungsi menampilkan data sekaligus melakukan escaping otomatis
untuk mencegah serangan XSS, sedangkan @foreach merupakan direktif Blade untuk
melakukan perulangan. Pada Modul 1, pencegahan XSS dilakukan manual memakai
htmlspecialchars(); pada Blade hal itu sudah menjadi perilaku bawaan.

3. Routing & Entry Point (Direktori routes/ dan public/)

3.1 routes/web.php — routing berbasis sesi/browser
Berkas ini mendefinisikan rute yang ditujukan untuk permintaan dari peramban. Rute
web berada dalam grup middleware web, yang secara otomatis mengaktifkan fitur
seperti manajemen sesi, perlindungan CSRF, dan cookie terenkripsi. Rute jenis ini
mengembalikan HTML.

<?php

use App\Http\Controllers\BarangController;
use Illuminate\Support\Facades\Route;

Route::get('/', function () {
    return view('welcome');
});

Route::get('/barang', [BarangController::class, 'index']);
Route::get('/barang/{id}', [BarangController::class, 'show']);

3.2 routes/api.php — routing stateless untuk REST API
Berkas ini mendefinisikan rute untuk keperluan API. Berbeda dengan rute web, rute
API bersifat stateless (tanpa sesi) dan berada dalam grup middleware api. Rute ini
umumnya mengembalikan data berformat JSON dan menjadi fondasi penting saat
membangun REST API pada modul lanjutan.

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

Perbedaan kunci: rute di web.php mengembalikan view HTML dan menjaga status sesi
pengguna. Rute di api.php mengembalikan data JSON tanpa menyimpan status sesi.
Kesalahan menempatkan rute pada berkas yang salah sering menjadi sumber bug yang
membingungkan bagi pemula.

Catatan penting untuk Laravel 13: berkas routes/api.php tidak lagi dibuat otomatis
sejak Laravel 11. Jalankan perintah berikut dari direktori proyek untuk
membuatnya:

```
php artisan install:api
```

Perintah tersebut membuat berkas routes/api.php, memasang paket Sanctum, dan
menjalankan migrasi tabel personal_access_tokens. Struktur proyek hasil create-project
pada Laravel 13 hanya memuat routes/web.php dan routes/console.php sebelum perintah
ini dijalankan.

3.3 public/index.php — single entry point
Seluruh permintaan HTTP, terlepas dari URL yang diakses, akan melewati berkas ini
sebagai titik masuk tunggal. Berkas ini bertugas memuat autoloader dari Composer,
menginisialisasi application kernel, lalu menangkap request dan mengirimkan
respons kembali.

<?php

define('LARAVEL_START', microtime(true));

require __DIR__.'/../vendor/autoload.php';

$app = require_once __DIR__.'/../bootstrap/app.php';

$kernel = $app->make(Illuminate\Contracts\Http\Kernel::class);

$response = $kernel->handle(
    $request = Illuminate\Http\Request::capture()
)->send();

$kernel->terminate($request, $response);

Catatan keamanan: karena public/ merupakan satu-satunya direktori yang terekspos
ke internet, konfigurasi web server harus diarahkan ke direktori ini. Berkas
sensitif seperti .env dan vendor/ berada di luar jangkauan langsung publik.
Pada Modul 1 hal ini diatur melalui .htaccess; pada Laravel pengaturan yang sama
dilakukan pada konfigurasi virtual host Apache/Nginx.

4. Direktori Pendukung

4.1 config/ — pengaturan terpusat
Direktori ini menampung seluruh berkas konfigurasi aplikasi, seperti pengaturan
basis data (database.php), sesi (session.php), layanan surat elektronik (mail.php),
dan lain sebagainya. Nilai pada berkas ini umumnya mengambil data dari berkas .env
melalui fungsi env(), sehingga pengaturan sensitif tidak perlu ditulis langsung di
dalam kode. Inilah pengganti berkas config/config.php pada proyek Modul 1.

4.2 database/ — manajemen skema basis data
Direktori ini berisi tiga sub-direktori penting untuk manajemen skema dan data:

- database/migrations/ — berkas migrasi yang berfungsi sebagai kontrol versi untuk
  skema basis data, memungkinkan pembuatan dan perubahan tabel secara terstruktur.
- database/seeders/ — kelas untuk mengisi basis data dengan data awal atau data uji
  secara otomatis.
- database/factories/ — kelas untuk menghasilkan data palsu (dummy) dalam jumlah
  banyak, biasanya dipakai untuk pengujian atau seeding.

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
Direktori ini menampung berkas yang dihasilkan saat aplikasi berjalan, antara lain:

- storage/framework/cache/ — penyimpanan berkas cache aplikasi.
- storage/framework/sessions/ — penyimpanan berkas sesi pengguna.
- storage/logs/ — berkas catatan (log) aplikasi yang sangat berguna saat proses
  debugging.
- storage/app/public/ — lokasi penyimpanan berkas unggahan pengguna yang dapat
  diakses publik setelah perintah php artisan storage:link dijalankan.

Tips praktis: direktori storage/ dan bootstrap/cache/ harus memiliki izin tulis
(write permission). Jika aplikasi menampilkan galat saat dimulai, periksa terlebih
dahulu izin kedua direktori ini. Pada Windows hal ini jarang terjadi, tetapi pada
Linux — termasuk bila proyek dijalankan pada server praktikum — kasus ini umum.


================================================================================
1.4.4  Manajemen Environment (.env) & Security Base
================================================================================

1. Prinsip Isolasi Konfigurasi

Dalam arsitektur aplikasi modern, konfigurasi dipisahkan menjadi dua kategori
besar: konfigurasi yang berlaku umum (sama untuk semua lingkungan) dan
konfigurasi spesifik lingkungan (berbeda di setiap mesin). Laravel menangani hal
ini melalui mekanisme environment variables yang dimuat dari berkas .env.

1.1 Perbedaan .env dan .env.example
Banyak mahasiswa menganggap kedua berkas ini sama. Padahal keduanya memiliki peran
yang sangat berbeda dalam alur kerja tim:

- Berkas .env — berisi nilai konfigurasi sebenarnya yang dipakai pada mesin lokal
  Anda. Berkas ini memuat kredensial rahasia seperti password basis data, kunci
  enkripsi, dan API key. Berkas ini wajib diabaikan oleh Git dan tidak boleh
  dibagikan ke siapa pun.
- Berkas .env.example — berfungsi sebagai template atau cetak biru. Isinya adalah
  daftar nama variabel tanpa nilai rahasia (atau dengan nilai kosong/placeholder).
  Berkas ini wajib di-commit ke repositori agar anggota tim lain tahu variabel apa
  saja yang perlu diisi.

Analogi sederhananya: .env.example adalah formulir kosong yang dibagikan ke semua
anggota tim, sedangkan .env adalah formulir yang sudah diisi oleh masing-masing
orang sesuai data pribadinya.

Aturan emas kolaborasi: saat anggota tim baru melakukan git clone, langkah pertama
yang harus dilakukan adalah menyalin .env.example menjadi .env, kemudian mengisi
nilainya. Tanpa langkah ini aplikasi tidak akan berjalan.

1.2 Memastikan .env diabaikan Git
Laravel secara default sudah menyertakan berkas .env di dalam .gitignore.
Verifikasi terlebih dahulu untuk memastikan keamanan dasar ini benar-benar aktif.

```
cat .gitignore
```

Pastikan terdapat baris berikut di dalamnya:

```
.env
.env.backup
.phpunit.result.cache
```

Untuk memverifikasi bahwa Git benar-benar mengabaikan berkas .env, jalankan
perintah berikut. Jika keamanan sudah benar, .env.example akan muncul sedangkan
.env tidak akan tercantum.

```
git ls-files | grep "env"
```

2. Konfigurasi Identitas & Enkripsi Aplikasi

Langkah pertama setelah instalasi Laravel adalah mengonfigurasi "identitas"
aplikasi. Ini mencakup nama aplikasi, mode lingkungan, dan yang paling krusial
yaitu kunci enkripsi.

2.1 Menyiapkan berkas .env
Jika Anda melakukan git clone atau baru saja menginstal Laravel, langkah pertama
adalah membuat berkas .env dari template yang tersedia.

```
cp .env.example .env
```

Tips: bila Laravel dipasang melalui composer create-project, berkas .env biasanya
sudah dibuat otomatis. Perintah cp di atas tetap berguna untuk kasus git clone.

2.2 Memahami variabel inti identitas
Buka berkas .env memakai editor kode, lalu perhatikan tiga variabel berikut pada
bagian paling atas:

```
APP_NAME="Praktikum Sistem Inventaris Barang"
APP_ENV=local
APP_DEBUG=true
```

[GAMBAR 2.10 — Tangkapan layar editor kode yang menampilkan berkas .env proyek
inventaris-laravel pada bagian identitas aplikasi, memuat APP_NAME, APP_ENV,
APP_KEY yang sudah terisi, dan APP_DEBUG beserta nilai bawaan lainnya]
Gambar 2.10 Konfigurasi Identitas dan Enkripsi Aplikasi

Makna masing-masing variabel:

- APP_NAME — nama aplikasi yang akan ditampilkan di antarmuka, misalnya pada judul
  halaman. Gunakan tanda kutip ganda jika nama memuat spasi.
- APP_ENV — mode lingkungan yang sedang aktif. Nilai local berarti aplikasi
  berjalan di komputer pengembang. Nilai umum lainnya adalah production (server
  publik) dan testing (saat menjalankan unit test).
- APP_DEBUG — jika bernilai true, Laravel menampilkan halaman error secara detail
  (stack trace lengkap). Nilai false menyembunyikan detail error demi keamanan.

Peringatan keamanan kritis: pada lingkungan produksi, APP_ENV harus diubah menjadi
production dan APP_DEBUG harus diubah menjadi false. Jika tidak, penyerang dapat
melihat isi kode, struktur basis data, bahkan kredensial melalui halaman error
yang terbuka.

2.3 Membuat kunci enkripsi (APP_KEY)
Laravel memakai APP_KEY untuk mengenkripsi data sensitif seperti session, cookie,
dan nilai yang di-enkripsi melalui fitur Crypt. Tanpa kunci ini aplikasi tidak
dapat berjalan dengan aman. Perhatikan variabel APP_KEY pada berkas .env; jika
masih kosong, jalankan perintah Artisan berikut dari direktori root proyek:

```
php artisan key:generate
```

Setelah perintah dijalankan, Laravel menghasilkan string acak sepanjang 32 byte
(encoded base64) dan otomatis mengisinya ke dalam variabel APP_KEY. Hasilnya
kurang lebih berbentuk:

```
APP_KEY=base64:x1wYc4F7vN2mP9qRsT8uV6wX0yZaB3cDeFgHiJkLmNo=
```

Nilai tersebut hanyalah contoh. Kunci yang dihasilkan pada PC laboratorium Anda
akan berbeda, dan memang harus berbeda.

Verifikasi bahwa kunci telah dibuat dengan memeriksa kembali berkas .env. Kadang
perlu menjalankan perintah berikut agar konfigurasi yang tersimpan di cache
diperbarui:

```
php artisan config:clear
```

Catatan penting: setiap anggota tim harus menjalankan php artisan key:generate
sendiri di mesinnya masing-masing. Jangan membagikan APP_KEY yang sama antar
lingkungan, dan jangan memasukkannya ke .env.example.

3. Integrasi Database Local (MySQL)

Bagian ini adalah inti dari praktikum. Aplikasi Laravel akan dihubungkan dengan
basis data db_inventaris yang sudah dibuat pada Modul 1 sehingga tabel kategori
dan barang beserta isinya langsung dapat dipakai.

3.1 Memastikan service MySQL berjalan
Sebelum mengonfigurasi Laravel, pastikan service MySQL sudah aktif. Buka XAMPP
Control Panel lalu klik tombol Start pada modul MySQL, atau jalankan MySQL melalui
panel Laragon. Tanda modul sudah berjalan adalah tombol berwarna hijau dan muncul
keterangan nomor port, umumnya 3306.

Alternatif jika MySQL diinstal terpisah, periksa status service melalui terminal:

```
sudo systemctl status mysql
```

3.2 Menyiapkan database
Pada Modul 1 basis data db_inventaris sudah dibuat. Bila basis data tersebut
belum ada (misalnya praktikum dikerjakan pada PC laboratorium lain), buat terlebih
dahulu melalui phpMyAdmin pada alamat http://localhost/phpmyadmin atau melalui
terminal:

```
mysql -u root -p
CREATE DATABASE db_inventaris CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
exit;
```

Dilanjutkan dengan menjalankan berkas database/db_inventaris.sql dari Modul 1.

3.3 Mengonfigurasi variabel koneksi di .env
Kembali ke berkas .env, temukan blok konfigurasi basis data dan sesuaikan
nilainya:

```
DB_CONNECTION=mysql
DB_HOST=127.0.0.1
DB_PORT=3306
DB_DATABASE=db_inventaris
DB_USERNAME=root
DB_PASSWORD=
```

Penjelasan setiap variabel:

- DB_CONNECTION — menentukan driver basis data. Untuk MySQL/MariaDB nilainya
  mysql. Pilihan lain termasuk sqlite, pgsql, dan sqlsrv.
- DB_HOST — alamat server basis data. Gunakan 127.0.0.1 atau localhost untuk
  basis data yang berjalan di mesin yang sama. Secara teknis 127.0.0.1 lebih
  dianjurkan karena langsung menunjuk ke alamat IP dan menghindari konflik
  resolusi socket.
- DB_PORT — port tempat MySQL mendengarkan koneksi. Nilai baku adalah 3306. Bila
  port pada XAMPP/Laragon diubah, sesuaikan nilai ini.
- DB_DATABASE — nama basis data, yaitu db_inventaris.
- DB_USERNAME — username untuk mengakses MySQL. Pada instalasi XAMPP/Laragon
  bawaan, user root tersedia tanpa password.
- DB_PASSWORD — password untuk user tersebut. Pada XAMPP bawaan kolom ini
  dibiarkan kosong. Pada server produksi nilai ini wajib diisi dengan password
  yang kuat.

Tips debugging: bila kolom DB_PASSWORD dibiarkan kosong, pastikan tidak ada spasi
setelah tanda sama dengan. Menuliskan DB_PASSWORD= (dengan spasi) dapat dianggap
sebagai nilai berisi spasi dan menyebabkan kegagalan autentikasi.

3.4 Menyelaraskan tabel users dengan Laravel
Proyek Modul 1 membuat tabel users versi manual (kolom nama, email, password).
Laravel memiliki tabel users bawaannya sendiri (kolom name, email, password) yang
akan menjadi fondasi fitur autentikasi pada Modul 5. Karena kedua tabel memakai
nama yang sama pada satu basis data, migrasi Laravel akan gagal dengan pesan
"Table 'users' already exists".

Tabel users buatan Modul 1 tidak dipakai oleh aplikasi apa pun (Modul 1 belum
memiliki fitur login), sehingga aman digantikan. Jalankan perintah berikut pada
phpMyAdmin (tab SQL) atau melalui terminal MySQL untuk menghapusnya:

```
USE db_inventaris;
DROP TABLE users;
```

Peringatan: pastikan yang dihapus benar-benar tabel users buatan Modul 1 pada
basis data db_inventaris, dan pastikan tabel kategori serta barang tidak tersentuh.
Bila ragu, tampilkan lebih dahulu daftar tabel dengan perintah SHOW TABLES;.

3.5 Menguji koneksi basis data
Setelah konfigurasi selesai, bersihkan cache konfigurasi lalu jalankan migrasi.
Jika konfigurasi benar, Laravel akan membuat tabel-tabel bawaannya.

```
php artisan config:clear
php artisan migrate
```

[GAMBAR 2.11 — Tangkapan layar terminal hasil perintah php artisan migrate yang
memperlihatkan pembuatan tabel migration, users, cache, jobs, dan
personal_access_tokens dengan status DONE]
Gambar 2.11 Integrasi Database Lokal

Jika berhasil, akan tampil daftar tabel yang sedang dibuat. Untuk verifikasi lebih
lanjut, buka phpMyAdmin dan periksa apakah tabel-tabel tersebut sudah muncul di
dalam basis data db_inventaris. Perhatikan bahwa tabel kategori dan barang warisan
Modul 1 tidak tersentuh karena Laravel hanya menjalankan migrasi yang
didefinisikan pada direktori database/migrations.

Bila muncul pesan error yang memuat frasa "Access denied for user", periksa
kembali variabel DB_USERNAME dan DB_PASSWORD. Bila muncul "Unknown database",
periksa kembali nilai DB_DATABASE apakah sudah sesuai dengan nama basis data yang
dibuat.


================================================================================
1.4.5  Artisan CLI Dasar & Code Generators
================================================================================
Artisan adalah antarmuka baris perintah yang dibangun di atas komponen Symfony
Console. Setiap perintah Artisan pada dasarnya adalah sebuah kelas PHP yang
diregistrasikan ke dalam aplikasi. Laravel menyediakan puluhan perintah siap pakai,
dan kita juga dapat membuat perintah kustom sendiri. Struktur umum perintah
Artisan adalah sebagai berikut:

```
php artisan [nama:perintah] [argumen] [--opsi]
```

- php artisan — memanggil interpreter PHP untuk mengeksekusi berkas artisan.
- nama:perintah — aksi yang ingin dijalankan, misalnya serve atau make:controller.
- argumen — nilai yang diperlukan perintah, misalnya nama kelas.
- --opsi — penanda tambahan yang mengubah perilaku perintah, misalnya --resource.

Untuk melihat seluruh daftar perintah yang tersedia:

```
php artisan list
```

Untuk melihat bantuan detail mengenai suatu perintah, gunakan kata kunci help:

```
php artisan help make:controller
```

Tips: perintah help sangat berguna saat Anda lupa opsi apa saja yang tersedia pada
sebuah perintah. Anda tidak perlu menghafal semuanya.

Langkah 1 — Menjalankan development server (php artisan serve)
Laravel menyertakan built-in development server yang memanfaatkan server bawaan
PHP. Fitur ini memungkinkan pengujian aplikasi secara lokal tanpa perlu
mengonfigurasi Apache atau Nginx.

```
cd C:\laragon\www\inventaris-laravel
php artisan serve
```

Jika berhasil, terminal akan menampilkan output seperti berikut.

```
   INFO  Server running on [http://127.0.0.1:8000].

  Press Ctrl+C to stop the server
```

Buka peramban lalu akses alamat http://127.0.0.1:8000. Untuk menghentikan server,
tekan Ctrl+C pada terminal.

Catatan penting: secara bawaan server berjalan pada port 8000. Jika port tersebut
sudah dipakai proses lain, ganti dengan opsi --port, dan atur host bila aplikasi
perlu diakses dari perangkat lain pada jaringan yang sama.

```
php artisan serve --port=8080
php artisan serve --host=0.0.0.0 --port=8080
```

Langkah 2 — Membuat controller (make:controller)
Perintah make:controller menghasilkan kerangka berkas controller secara otomatis
di dalam direktori app/Http/Controllers, sehingga Anda tidak perlu membuat berkas
dan menuliskan boilerplate secara manual.

```
php artisan make:controller BarangController
php artisan make:controller BarangController --resource
php artisan make:controller Admin/DashboardController
```

- Opsi --resource otomatis menyediakan method CRUD: index, create, store, show,
  edit, update, dan destroy.
- Nama dengan garis miring membuat sub-folder, misalnya Admin/DashboardController
  akan tersimpan pada app/Http/Controllers/Admin/.

Contoh isi kerangka controller yang dihasilkan:

<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;

class BarangController extends Controller
{
    //
}

Tips: gunakan opsi --resource ketika akan membangun fitur CRUD lengkap. Laravel
akan menyiapkan seluruh method standar sehingga Anda hanya perlu mengisi logikanya.

Langkah 3 — Membuat model (make:model)
Model merepresentasikan tabel pada basis data. Perintah make:model membuat berkas
model di dalam direktori app/Models.

```
php artisan make:model Barang
php artisan make:model Barang -m
php artisan make:model Barang -a
```

- Opsi -m atau --migration sekaligus membuat berkas migrasi basis datanya.
- Opsi -a atau --all sekaligus membuat migrasi, seeder, dan factory.

Catatan penting: secara konvensi Laravel menganggap model Mahasiswa memetakan ke
tabel mahasiswas (bentuk jamak). Karena tabel kita bernama barang (bukan barangs),
properti protected $table = 'barang'; harus ditulis eksplisit di dalam model.

[GAMBAR 2.12 — Tangkapan layar terminal hasil dua perintah generator Artisan,
yaitu make:controller BarangController --resource dan make:model Barang, keduanya
melaporkan berkas yang berhasil dibuat]
Gambar 2.12 Code Generators

Langkah 4 — Memeriksa daftar rute (route:list)
Perintah route:list menampilkan seluruh rute yang terdaftar beserta metode HTTP dan
controller yang menanganinya. Perintah ini sangat membantu saat debugging untuk
memastikan alur URL sudah benar.

```
php artisan route:list
php artisan route:list --path=barang
php artisan route:list --name=barang
```

[GAMBAR 2.13 — Tangkapan layar terminal hasil perintah php artisan route:list yang
memperlihatkan sembilan rute terdaftar, termasuk rute /, /barang, /halo, dan rute
API pada berkas routes/api.php]
Gambar 2.13 Memeriksa Daftar Rute

Tips: biasakan menjalankan route:list setelah menambahkan rute baru. Jika rute yang
diharapkan tidak muncul, berarti ada kesalahan penulisan pada berkas routes/web.php
atau routes/api.php.

Langkah 5 — Utilitas cache konfigurasi
Laravel melakukan caching terhadap konfigurasi agar aplikasi berjalan lebih cepat.
Namun ketika berkas .env atau berkas di dalam direktori config/ diubah, perubahan
tersebut kadang tidak langsung terasa karena cache lama masih tersimpan. Inilah
saatnya menjalankan perintah pembersihan cache.

```
php artisan config:clear
php artisan cache:clear
php artisan route:clear
php artisan view:clear
php artisan optimize:clear
```

- config:clear — menghapus cache konfigurasi agar perubahan pada .env dan config/
  langsung diterapkan.
- cache:clear — menghapus cache aplikasi secara umum.
- route:clear — menghapus cache rute, berguna ketika definisi rute yang diubah
  tidak terdeteksi.
- view:clear — menghapus cache template Blade, berguna ketika perubahan tampilan
  tidak muncul.
- optimize:clear — membersihkan seluruh jenis cache sekaligus sebagai langkah
  cepat troubleshooting.

Catatan penting: jika aplikasi terasa "stuck" dan perubahan pada .env tidak
berpengaruh (misalnya koneksi basis data masih mengarah ke basis data lama),
penyebab paling umum adalah cache konfigurasi yang belum dibersihkan. Jalankan
php artisan config:clear terlebih dahulu sebelum mencari penyebab lain.

Ringkasan perintah penting:

- php artisan serve — menjalankan development server pada port 8000.
- php artisan make:controller NamaController — membuat controller baru.
- php artisan make:controller NamaController --resource — membuat controller dengan
  method CRUD.
- php artisan make:model NamaModel — membuat model baru.
- php artisan make:model NamaModel -m — membuat model beserta migrasinya.
- php artisan route:list — menampilkan seluruh rute terdaftar.
- php artisan config:clear — menghapus cache konfigurasi.
- php artisan cache:clear — menghapus cache aplikasi.
- php artisan optimize:clear — membersihkan semua jenis cache.


================================================================================
1.4.6  Eksekusi Interaktif (Tinker) & Alur Kerja Request-Response
================================================================================

1. Alur Kerja Request-to-Response

Sebelum masuk ke praktik, mari petakan kembali konsep request-response yang telah
diperkenalkan pada Modul 1 ke dalam ekosistem Laravel. Ketika pengguna mengetikkan
sebuah URL di peramban, Laravel memprosesnya melalui tiga komponen utama secara
berurutan.

a. Route (routes/web.php)
Route adalah pintu masuk pertama. Komponen ini bertugas menangkap URL yang diminta
pengguna dan mengarahkannya ke controller atau closure yang tepat. Route dapat
diibaratkan resepsionis yang membaca alamat tujuan lalu mengarahkan tamu ke ruangan
yang sesuai.

<?php

use App\Http\Controllers\HaloController;

Route::get('/halo', [HaloController::class, 'index']);

b. Controller (app/Http/Controllers/)
Controller menerima permintaan tersebut, lalu menjalankan logika bisnis aplikasi.
Pada tahap ini controller dapat memanggil model untuk mengambil atau menyimpan data
(dibahas pada Modul 3), melakukan validasi, hingga memproses input dari pengguna.
Controller berperan sebagai "otak" yang menentukan apa yang harus dilakukan atas
sebuah permintaan.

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
Setelah logika selesai dijalankan, controller mengembalikan sebuah berkas
.blade.php. Berkas inilah yang kemudian dirender oleh Laravel menjadi HTML utuh
yang tampil di layar pengguna. View bertanggung jawab murni pada tampilan, bukan
pada logika.

```
<!-- resources/views/halo.blade.php -->
<h1>Halo Laravel</h1>
```

[GAMBAR 2.14 — Tangkapan layar peramban yang menampilkan halaman /halo berisi
judul Halo Laravel dan satu paragraf keterangan, hasil rangkaian route, controller,
dan view]
Gambar 2.14 Alur Kerja Request-to-Response

Catatan penting: pola pemisahan tanggung jawab ini dikenal sebagai separation of
concerns. Route mengatur lalu lintas, controller mengatur logika, dan view mengatur
tampilan. Menjaga ketiga komponen ini tetap terpisah akan membuat kode jauh lebih
mudah dipelihara seiring bertambahnya kompleksitas aplikasi.

Secara ringkas, alur perjalanan sebuah permintaan pada aplikasi Laravel adalah
sebagai berikut:

1. Peramban mengirim request ke alamat http://localhost:8000/halo
2. Router mencocokkan URL tersebut dengan definisi route pada routes/web.php
3. Route memanggil method index() pada HaloController
4. Controller mengembalikan view halo.blade.php
5. Blade merender view menjadi HTML, lalu HTML dikirim kembali ke peramban

2. Pengenalan Laravel Tinker (REPL)

Tinker adalah fitur Laravel berupa command-line interface interaktif yang
menerapkan konsep REPL (Read-Eval-Print Loop). REPL adalah lingkungan di mana
setiap ekspresi yang diketikkan langsung dibaca, dievaluasi, dicetak hasilnya, lalu
kembali siap menerima input berikutnya.

Bayangkan betapa merepotkannya jika untuk menguji satu baris kode PHP saja harus
membuat route baru, membuat controller baru, membuka peramban, dan memuat ulang
halaman. Dengan Tinker semua itu tidak diperlukan; logika dapat diuji langsung di
terminal.

Cara masuk ke Tinker: pastikan terminal berada di direktori akar proyek Laravel,
lalu jalankan perintah berikut.

```
php artisan tinker
```

Jika berhasil, terminal akan menampilkan prompt khusus berupa karakter > yang
menandakan Tinker siap menerima perintah. Untuk keluar, ketik exit lalu tekan
Enter, atau gunakan kombinasi tombol Ctrl + C.

3. Menguji Kode Cepat dengan Tinker

Di dalam Tinker, sintaks PHP native maupun fungsi bawaan Laravel (helper) dapat
dijalankan bebas. Berikut beberapa contoh pemanfaatan yang paling sering dipakai.

a. Mengecek konfigurasi aplikasi
Salah satu kegunaan paling praktis adalah memverifikasi apakah konfigurasi dari
berkas .env telah terbaca dengan benar oleh aplikasi.

```
>>> config('app.name');
=> "Sistem Inventaris Barang"
```

Perintah di atas mengembalikan nilai nama aplikasi sesuai pengaturan variabel
APP_NAME pada berkas .env. Jika nilai yang keluar tidak sesuai harapan, berarti
terdapat kesalahan pada konfigurasi.

b. Menjalankan sintaks PHP sederhana
Potongan logika PHP dapat langsung diuji tanpa membuat berkas apa pun.

```
>>> 5 * 10;
=> 50
```

c. Memeriksa koneksi basis data
Ini salah satu penggunaan Tinker yang paling bermanfaat. Sebelum menulis kode untuk
mengakses basis data, pastikan koneksi ke basis data pada berkas .env sudah
berhasil.

```
>>> DB::connection()->getPdo();
=> PDO {#...}
```

Apabila muncul objek PDO, koneksi basis data dinyatakan berhasil. Sebagai
pemeriksaan yang lebih ringkas, hitung jumlah baris pada tabel warisan Modul 1:

```
>>> DB::table('barang')->count();
=> 5
```

Bila muncul pesan kesalahan, berarti terdapat masalah pada konfigurasi basis data
(misalnya nama basis data, username, atau password yang salah).

d. Mengakses helper Laravel
Laravel menyediakan banyak helper yang dapat diuji langsung di Tinker, misalnya
untuk mengubah bentuk string atau membuat URL.

```
>>> Str::upper('praktikum laravel');
=> "PRAKTIKUM LARAVEL"
```

[GAMBAR 2.15 — Tangkapan layar sesi Tinker yang memperlihatkan prompt Psy Shell
beserta hasil empat perintah: config('app.name'), 5 * 10, Str::upper(), dan
DB::table('barang')->count() yang mengembalikan nilai 5]
Gambar 2.15 Pengenalan Laravel Tinker (REPL)

Catatan penting: Tinker sangat berguna pada tahap pengembangan dan debugging.
Namun hindari menggunakannya untuk operasi yang bersifat destruktif pada data
produksi, karena perubahan yang dilakukan akan langsung memengaruhi data secara
nyata tanpa konfirmasi tambahan.


================================================================================
1.5  LATIHAN JURNAL
================================================================================
Studi kasus: MEMINDAHKAN PROYEK INVENTARIS BARANG KE LARAVEL

Pada Modul 1 kita membangun proyek inventaris-mvc secara manual. Pada jurnal ini
proyek tersebut dipindahkan ke Laravel, tetapi basis datanya tetap db_inventaris
sehingga data barang dan kategori yang sudah ada langsung dapat ditampilkan.

Kerjakan seluruh tugas secara berurutan, dan kumpulkan laporan singkat berisi
langkah, keluaran terminal, serta tangkapan layar yang diminta.

Tugas 1 — Audit environment dan instalasi proyek
1. Jalankan php -v, php -m, dan composer --version. Catat versinya dan pastikan
   memenuhi syarat Laravel 13.
2. Buat proyek baru bernama inventaris-laravel memakai composer create-project
   pada document root web server.
3. Setel APP_NAME pada berkas .env menjadi "Inventaris Barang - <NIM Anda>", lalu
   jalankan php artisan key:generate.
4. Jalankan php artisan serve dan buktikan halaman sambutan Laravel terbuka di
   peramban. Sertakan tangkapan layarnya.

Tugas 2 — Mengarahkan Laravel ke basis data Modul 1
1. Pastikan service MySQL berjalan dan basis data db_inventaris dari Modul 1 ada
   beserta tabel kategori dan barang.
2. Hapus tabel users buatan Modul 1 (lihat sub-bab 1.4.4 bagian 3.4) karena
   Laravel akan mengambil alih nama tabel tersebut.
3. Sesuaikan blok DB_ pada berkas .env, lalu jalankan php artisan config:clear dan
   php artisan migrate.
4. Buktikan bahwa tabel kategori dan barang dari Modul 1 tetap ada dan tidak
   kehilangan data, sementara tabel users, cache, dan jobs dibuat oleh Laravel.
   Sertakan tangkapan layar daftar tabel pada phpMyAdmin.

Tugas 3 — Memindahkan satu halaman dari native ke Laravel
Buat satu halaman daftar barang memakai pola MVC Laravel.
1. Bangkitkan model dan controller dengan perintah Artisan:
   php artisan make:model Barang
   php artisan make:controller BarangController
2. Pada model Barang, tetapkan protected $table = 'barang'; dan matikan penanda
   waktu otomatis karena tabel warisan Modul 1 hanya memiliki kolom created_at.
3. Pada method index() di BarangController, ambil seluruh data memakai Eloquent
   (Barang::orderBy('kode_barang')->get()) lalu kirimkan ke view.
4. Buat view resources/views/barang/index.blade.php yang menampilkan kolom No,
   Kode, Nama Barang, Stok, Satuan, dan Harga memakai perulangan Blade.
5. Daftarkan rute GET /barang pada routes/web.php.
6. Buktikan halaman http://127.0.0.1:8000/barang menampilkan lima data barang dari
   Modul 1. Sertakan tangkapan layarnya.

Tugas 4 — Menelusuri route, view, dan API
1. Jalankan php artisan route:list dan catat rute apa saja yang muncul beserta
   controller penanganannya.
2. Jalankan php artisan install:api untuk menyediakan berkas routes/api.php,
   kemudian tambahkan satu rute API yang mengembalikan data barang dalam format
   JSON.
3. Buka rute API tersebut di peramban dan bandingkan hasilnya dengan rute web:
   jelaskan perbedaan format respons dan peran sesi pada kedua jenis rute itu.
4. Buka Tinker dan jalankan DB::table('barang')->count(); untuk memastikan koneksi
   basis data bekerja. Catat hasilnya pada laporan.

Tabel pengujian: periksa setiap URL berikut dan catat hasilnya pada laporan.

URL | Jenis Rute | Yang Harus Tampil
----+-------------------------------+------------------------------------------
/ | web (closure) | Halaman sambutan Laravel
/barang | web (controller) | Tabel berisi lima barang dari Modul 1
/api/barang | api (closure) | Data JSON berisi lima barang
Tidak ada | - | -

Catatan: seluruh URL diuji dengan php artisan serve aktif pada port 8000. Bila
muncul halaman error, jalankan php artisan config:clear lalu muat ulang halaman.

[GAMBAR 2.16 — Tangkapan layar peramban yang menampilkan halaman Daftar Barang
hasil pemindahan proyek ke Laravel, memuat lima baris data BRG-001 sampai BRG-005
beserta stok, satuan, dan harga]
Gambar 2.16 Output Latihan Jurnal — Halaman Daftar Barang


================================================================================
1.6  TUGAS AKHIR
================================================================================
Kerjakan soal berikut pada proyek inventaris-laravel yang sama. Kumpulkan berkas
jawaban, keluaran terminal, dan tangkapan layar hasil pengujian.

Soal 1 — Halaman daftar kategori
Tabel kategori pada basis data Modul 1 berisi tiga kategori. Buat halaman baru
pada alamat /kategori yang menampilkan seluruh kategori tersebut memakai pola MVC
Laravel.
Ketentuan:
a. Bangkitkan model Kategori dan controller KategoriController memakai perintah
   Artisan, bukan dengan membuat berkas manual.
b. Tetapkan nama tabel secara eksplisit pada model dan matikan penanda waktu
   otomatis.
c. Tampilkan kolom No, ID, Nama Kategori, dan Keterangan memakai view Blade.
d. Daftarkan rutenya pada routes/web.php.
Buktikan halaman tersebut memuat data Alat Tulis, Elektronik, dan Rumah Tangga.

Soal 2 — Rute web dan rute API untuk data yang sama
Tambahkan rute API /api/kategori pada routes/api.php yang mengembalikan data
kategori dalam format JSON.
a. Sebutkan dua perbedaan mendasar antara rute /kategori dan rute /api/kategori
   ditinjau dari middleware, sesi, dan format respons.
b. Jelaskan mengapa rute API tidak memerlukan perlindungan CSRF, sedangkan rute
   web memerlukannya.
c. Tunjukkan keluaran kedua rute tersebut sebagai bukti.

Soal 3 — Analisis arsitektur (esai)
Tulis esai singkat 300-400 kata yang menjawab pertanyaan berikut.
a. Jelaskan mengapa Laravel disebut framework opinionated, dan sebutkan dua
   keuntungan serta dua risikonya bagi proyek Sistem Inventaris Barang yang akan
   dikembangkan sampai modul akhir.
b. Uraikan bagaimana standar PSR-4 dan Composer bekerja sama sehingga kelas
   seperti App\Http\Controllers\BarangController dapat dipanggil tanpa require.
c. Bandingkan pengalaman Anda menangani keamanan (SQL Injection, XSS, CSRF) pada
   Modul 1 secara manual dengan cara Laravel menanganinya.

Gambar hasil pengujian:

![](../_gambar/Tugas_Akhir_2_1.png)

![](../_gambar/Tugas_Akhir_2_2.png)
