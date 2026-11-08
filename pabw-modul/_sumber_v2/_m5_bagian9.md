

================================================================================
1.5  LATIHAN JURNAL
================================================================================

Studi kasus: MEMASANG AUTENTIKASI DAN MEMBATASI AKSES PADA SISTEM INVENTARIS
BARANG

Laporan jurnal berisi langkah kerja beserta bukti keluaran terminal dan
tangkapan layar. Seluruh pekerjaan dilakukan pada proyek inventaris-laravel
lanjutan Modul 4, bukan pada proyek baru.

Tugas 1 — Memeriksa prasyarat dan mencadangkan proyek

a.  Jalankan `php -v`, `php artisan --version`, `node -v`, dan `npm -v`, lalu
    catat versinya.
b.  Periksa isi tabel users dan catat jumlah barisnya sebelum modul dikerjakan.
c.  Cadangkan folder app, routes, resources, database, config, dan bootstrap
    beserta berkas .env, composer.json, composer.lock, dan package.json ke
    folder terpisah.
d.  Jelaskan mengapa pencadangan dilakukan sebelum pemasangan paket pihak
    ketiga.

Jawaban Tugas 1 — Memeriksa prasyarat dan mencadangkan proyek

a.  Versi yang terbaca pada mesin praktikum:

```text
C:\> php -v
PHP 8.3.26 (cli) (built: Sep 23 2025 18:38:53) (ZTS Visual C++ 2019 x64)

C:\> php artisan --version
Laravel Framework 13.33.0

C:\> node -v
v24.15.0

C:\> npm -v
12.0.2
```

b.  Tabel users masih kosong karena sejak Modul 2 sampai Modul 4 belum ada fitur
    login. Pemeriksaan dilakukan lewat MySQL.

```text
mysql> USE db_inventaris_l13uji;
mysql> SELECT COUNT(*) AS jumlah FROM users;
+--------+
| jumlah |
+--------+
|      0 |
+--------+
```

c.  Pencadangan dilakukan dengan menyalin folder dan berkas berikut:

```text
C:\> mkdir _sumber_v2\proyek-m4-backup
C:\> copy app routes resources database config bootstrap _sumber_v2\proyek-m4-backup
C:\> copy .env _sumber_v2\proyek-m4-backup\.env.txt
C:\> copy composer.json composer.lock package.json _sumber_v2\proyek-m4-backup
```

d.  Pencadangan perlu dilakukan karena `php artisan breeze:install` menulis ke
    berkas yang sudah ada, bukan hanya menambah berkas baru. Berdasarkan
    pengujian pada modul ini, dua berkas milik modul sebelumnya tertimpa, yaitu
    `routes/web.php` (seluruh rute barang, kategori, dan laporan hilang) dan
    `resources/views/layouts/app.blade.php` (layout Bootstrap proyek diganti
    layout Tailwind berbasis komponen). Tanpa cadangan, pekerjaan Modul 3 dan
    Modul 4 harus disusun ulang dari ingatan.

Tugas 2 — Memasang Breeze dan memulihkan rute serta tampilan modul sebelumnya

a.  Pasang paket dengan `composer require laravel/breeze --dev`.
b.  Jalankan `php artisan breeze:install blade`.
c.  Jalankan `npm install` dan `npm run build`.
d.  Periksa berkas yang dihasilkan, lalu pulihkan rute dan layout proyek.
e.  Jelaskan perbedaan layout Breeze dan layout proyek sehingga pemulihan
    dilakukan dengan cara itu.

Jawaban Tugas 2 — Memasang Breeze dan memulihkan rute serta tampilan modul sebelumnya

a.  Pemasangan paket berhasil dengan versi berikut:

```text
C:\> composer require laravel/breeze --dev
./composer.json has been updated
Running composer update laravel/breeze
Loading composer repositories with package information
Updating dependencies
Lock file operations: 1 install, 0 updates, 0 removals
  - Locking laravel/breeze (v2.4.2)
Writing lock file
Installing dependencies from lock file (including require-dev)
Package operations: 1 install, 0 updates, 0 removals
  - Installing laravel/breeze (v2.4.2): Extracting archive
```

b.  Perintah instalasi dijalankan dengan pilihan stack Blade agar tidak ada
    pertanyaan pilihan tampilan.

```text
C:\inventaris-laravel> php artisan breeze:install blade
```

c.  Berkas tampilan Breeze memakai Tailwind CSS yang harus dikompilasi Vite.

```text
C:\> npm install
C:\> npm run build
vite v7.x building for production...
✓ built in 4.21s
```

d.  Berkas hasil instalasi yang perlu dikenali:

```text
routes/auth.php
app/Http/Controllers/Auth/AuthenticatedSessionController.php
app/Http/Controllers/Auth/RegisteredUserController.php
app/Http/Controllers/Auth/PasswordResetLinkController.php
app/Http/Controllers/Auth/NewPasswordController.php
app/Http/Controllers/Auth/ConfirmablePasswordController.php
app/Http/Controllers/Auth/EmailVerificationPromptController.php
app/Http/Controllers/Auth/VerifyEmailController.php
app/Http/Requests/Auth/LoginRequest.php
resources/views/auth/login.blade.php
resources/views/auth/register.blade.php
resources/views/layouts/app.blade.php
resources/views/layouts/guest.blade.php
resources/views/dashboard.blade.php
```

Setelah daftar itu diperiksa, rute proyek disusun ulang pada `routes/web.php`
seperti pada sub-bab 1.4.5, dan layout proyek dipulihkan sebagai
`resources/views/layouts/inventaris.blade.php`. Sembilan tampilan lama yang
semula memakai `@extends('layouts.app')` diarahkan ke layout baru itu.

e.  Perbedaannya terletak pada cara layout menerima isi. Layout Breeze berbasis
    komponen: isi halaman dikirim sebagai slot dan dicetak dengan `{{ $slot }}`,
    sehingga halaman harus dibuka dengan `<x-app-layout>`. Layout proyek sejak
    Modul 3 berbasis pewarisan: halaman memakai `@extends('layouts.app')` dan
    mengisi bagian `@yield('isi')`. Kedua cara tidak dapat memakai satu berkas
    yang sama. Karena halaman barang, kategori, dan laporan berjumlah sembilan
    berkas dan memakai Bootstrap lokal, yang dipulihkan adalah layout proyek,
    sedangkan layout Breeze dibiarkan untuk halaman autentikasi.

Tugas 3 — Membuat peran admin, middleware, dan akun uji

a.  Buat migrasi penambah kolom is_admin pada tabel users, lalu jalankan
    migrasi.
b.  Buat middleware EnsureUserIsAdmin dan daftarkan aliasnya sebagai `admin`.
c.  Buat seeder yang mengisi satu akun admin dan satu akun staf.
d.  Jelaskan mengapa kolom is_admin tidak dimasukkan ke properti Fillable pada
    model User.

Jawaban Tugas 3 — Membuat peran admin, middleware, dan akun uji

a.  Migrasi dibuat dengan perintah artisan, lalu diisi dan dijalankan.

```text
C:\> php artisan make:migration add_is_admin_to_users_table --table=users
C:\> php artisan migrate
   INFO  Running migrations.

  2026_10_24_130817_add_is_admin_to_users_table ............... 42.11ms DONE
```

Isi method `up()` sebagai berikut.

```php
Schema::table('users', function (Blueprint $table) {
    $table->boolean('is_admin')->default(false)->after('password');
});
```

Nilai default false membuat setiap pengguna baru hasil registrasi otomatis
berperan staf sampai perannya diubah.

b.  Middleware dibuat dengan `php artisan make:middleware EnsureUserIsAdmin`,
    diisi seperti pada sub-bab 1.4.5, lalu didaftarkan pada `bootstrap/app.php`
    melalui `$middleware->alias(['admin' => EnsureUserIsAdmin::class])`.

c.  Seeder dijalankan dan hasilnya diperiksa langsung pada tabel users. Dua baris
    pertama berasal dari seeder, sedangkan dua baris berikutnya adalah akun yang
    dibuat melalui halaman registrasi saat pengujian pada sub-bab 1.4.4.

```text
C:\> php artisan db:seed --class=UserSeeder
   INFO  Seeding database.

mysql> SELECT id, name, email, is_admin FROM users ORDER BY id;
+----+--------------------+-------------------------------+----------+
| id | name               | email                         | is_admin |
+----+--------------------+-------------------------------+----------+
|  1 | Rani Administrator | admin@inventaris.test         |        1 |
|  2 | Budi Staf Gudang   | staf@inventaris.test          |        0 |
|  3 | Sari Petugas Baru  | petugas546563@inventaris.test |        0 |
|  4 | Sari Petugas Baru  | petugas614288@inventaris.test |        0 |
+----+--------------------+-------------------------------+----------+
```

Perhatikan bahwa akun hasil registrasi otomatis bernilai is_admin 0. Itu adalah
akibat dari nilai default kolom pada migrasi, dan sekaligus bukti bahwa peran
tidak dapat diisi dari formulir registrasi.

d.  Kolom is_admin sengaja tidak dimasukkan ke `$fillable` agar tidak dapat
    diisi melalui mass assignment. Formulir registrasi mengirim data dari luar
    aplikasi; bila is_admin dapat diisi massal, penyerang dapat mendaftar
    sebagai admin dengan menambahkan satu isian tersembunyi pada formulir. Pada
    seeder, pengisian peran dilakukan dengan `forceFill()` yang memang
    diperuntukkan bagi kode internal.

Tugas 4 — Menguji proteksi rute, dashboard, dan logout

a.  Uji setiap alamat pada tabel pengujian di bawah dan catat kode tanggapan
    server.
b.  Uji logout, lalu periksa isi tabel sessions sebelum dan sesudahnya.
c.  Uji tombol Back setelah logout dan jelaskan hasilnya.
d.  Simpulkan alamat mana yang masih perlu diperbaiki bila ada yang tidak
    sesuai.

Jawaban Tugas 4 — Menguji proteksi rute, dashboard, dan logout

a.  Hasil pengujian tercatat pada tabel pengujian di bawah. Seluruh alamat
    berperilaku sesuai rancangan.

b.  Sebelum logout, tabel sessions memuat satu baris dengan user_id terisi.
    Sesudah logout, kueri yang sama tidak mengembalikan baris, seperti
    diperlihatkan Gambar 5.20.

c.  Tombol Back masih dapat menampilkan halaman dashboard dari cache peramban,
    tetapi permintaan baru ke alamat yang sama ditolak dengan kode 302 menuju
    halaman login. Kesimpulannya, logout berhasil di sisi server dan yang tidak
    dijamin adalah pembersihan cache peramban. Penjelasan lengkap ada pada
    sub-bab 1.4.7 huruf d.

d.  Tidak ada alamat yang perlu diperbaiki. Satu catatan penting: rute
    /barang/sampah harus tetap didaftarkan sebelum /barang/{barang}, karena bila
    urutannya terbalik halaman sampah akan menghasilkan galat 404 dan bukan 403.

Tabel pengujian:

| URL | Jenis Rute | Yang Harus Tampil |
+-----+------------+------------------+
| / | publik | Halaman beranda berisi ringkasan jumlah barang dan kategori |
| /login | guest | Formulir login, dan pengguna yang sudah login dialihkan ke dashboard |
| /register | guest | Formulir registrasi dengan isian nama, email, kata sandi, konfirmasi |
| /dashboard | auth | Dashboard berisi empat kartu ringkasan dan dua tabel |
| /barang | auth | Daftar 19 barang; tanpa login dialihkan ke /login |
| /barang/sampah | auth + admin | Halaman sampah untuk admin; akun staf menerima 403 |
| /profile | auth | Halaman pengaturan profil bawaan Breeze |
| /logout | POST + auth | Sesi dihapus, pengguna dialihkan ke halaman utama |

Catatan: pengujian dilakukan dengan dua akun berbeda karena satu akun tidak
dapat membuktikan pembedaan peran. Akun admin@inventaris.test dipakai untuk
menguji halaman yang seharusnya terbuka, sedangkan akun staf@inventaris.test
dipakai untuk menguji halaman yang seharusnya ditolak.

[GAMBAR 5.22 — Tangkapan layar halaman daftar barang yang terbuka setelah login,
memperlihatkan nama pengguna pada bilah navigasi dan tombol Keluar, sebagai
bukti bahwa pengguna dikembalikan ke alamat yang tadi dituju.]
Gambar 5.22 Latihan Jurnal
