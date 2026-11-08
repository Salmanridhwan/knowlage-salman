

================================================================================
1.4.3  Instalasi dan Konfigurasi Laravel Breeze
================================================================================

a. Kedudukan Breeze sebagai paket pengembangan

Breeze adalah paket yang hanya dipakai pada tahap pengembangan. Kode yang
dihasilkannya disalin ke dalam proyek, lalu paketnya sendiri tidak lagi
dibutuhkan saat aplikasi berjalan. Karena itu pemasangannya memakai pilihan
`--dev` sehingga tercatat pada bagian require-dev di composer.json, bukan pada
bagian require.

Perbedaan itu penting untuk dipahami: yang dipasang bukan sebuah pustaka yang
dipanggil pada setiap permintaan, melainkan sebuah pembangkit berkas. Setelah
perintah instalasi selesai, seluruh controller, request, rute, dan tampilan
autentikasi menjadi milik proyek dan boleh diubah sesuka hati.

b. Langkah pertama: memasang paket

Pemasangan dilakukan dari dalam folder proyek.

```text
C:\inventaris-laravel> composer require laravel/breeze --dev
```

[GAMBAR 5.6 — Tangkapan layar terminal berisi keluaran perintah
composer require laravel/breeze --dev yang memperlihatkan satu paket terkunci
dan terpasang, yaitu laravel/breeze versi 2.4.2.]
Gambar 5.6 Instalasi dan Konfigurasi Laravel Breeze

Tiga baris pada keluaran itu perlu dibaca dengan saksama:

1. `Lock file operations: 1 install, 0 updates, 0 removals` menunjukkan hanya
   satu paket yang berubah. Bila angka pada bagian updates besar, artinya
   pemasangan ikut memperbarui paket lain dan proyek perlu diuji ulang.
2. `Installing laravel/breeze (v2.4.2): Extracting archive` menunjukkan versi
   yang terpasang. Versi ini yang menentukan bentuk berkas hasil instalasi.
3. `Using version ^2.4 for laravel/breeze` menunjukkan batas versi yang ditulis
   ke composer.json. Tanda `^` berarti pembaruan kecil diperbolehkan, tetapi
   tidak sampai versi 3.

c. Langkah kedua: menjalankan pembangkit berkas

Perintah berikut menyalin seluruh berkas autentikasi ke dalam proyek. Pilihan
`blade` menentukan stack tampilan yang dipakai, yaitu Blade dengan Tailwind CSS.

```text
C:\inventaris-laravel> php artisan breeze:install blade
```

[GAMBAR 5.7 — Tangkapan layar terminal berisi keluaran perintah
php artisan breeze:install blade yang memperlihatkan pemasangan 131 paket Node,
pembangunan aset Vite, dan pesan bahwa scaffolding berhasil dipasang.]
Gambar 5.7 Instalasi dan Konfigurasi Laravel Breeze

Keluaran itu memperlihatkan bahwa Breeze versi ini menjalankan dua pekerjaan
sekaligus. Selain menyalin berkas PHP dan Blade, ia juga menjalankan
`npm install` dan `npm run build` sendiri. Karena itu perintah `npm install` dan
`npm run build` tidak perlu dijalankan terpisah seperti pada panduan Breeze versi
lama. Bila keduanya dijalankan lagi, tidak ada kerusakan yang terjadi, hanya
pekerjaan yang diulang.

Baris `✓ built in 3.84s` menandakan aset Tailwind berhasil dikompilasi ke folder
`public/build`. Folder itu yang dirujuk layout Breeze melalui direktif
`@vite(['resources/css/app.css', 'resources/js/app.js'])`.

d. Berkas yang dihasilkan

Setelah instalasi, proyek bertambah beberapa kelompok berkas. Daftar berikut
diperoleh dengan menelusuri folder hasil instalasi.

[GAMBAR 5.8 — Panel struktur direktori yang memperlihatkan berkas hasil
instalasi Breeze, yaitu routes/auth.php, sembilan controller pada
app/Http/Controllers/Auth, LoginRequest, enam tampilan pada resources/views/auth,
dua layout, dan komponen Blade.]
Gambar 5.8 Instalasi dan Konfigurasi Laravel Breeze

Kelompok berkas itu dapat diringkas sebagai berikut:

1. `routes/auth.php` memuat seluruh rute autentikasi: login, logout, registrasi,
   lupa kata sandi, reset kata sandi, verifikasi email, dan konfirmasi kata
   sandi.
2. `app/Http/Controllers/Auth/` memuat sembilan controller, satu untuk setiap
   tahap autentikasi. Perhatikan bahwa tiap tahap dipisah ke controller sendiri,
   bukan ditumpuk pada satu controller besar.
3. `app/Http/Requests/Auth/LoginRequest.php` memuat aturan validasi dan logika
   percobaan login beserta pembatas jumlah percobaan.
4. `resources/views/auth/` memuat enam tampilan: login, register,
   forgot-password, reset-password, confirm-password, dan verify-email.
5. `resources/views/layouts/` bertambah `app.blade.php`, `guest.blade.php`, dan
   `navigation.blade.php`.
6. `resources/views/components/` bertambah komponen antarmuka seperti
   `text-input`, `input-label`, `input-error`, `primary-button`, dan `modal`.
7. `app/Http/Controllers/ProfileController.php` dan `resources/views/profile/`
   menambahkan halaman pengaturan profil.

e. Konfigurasi yang perlu diperiksa

Breeze tidak membuat berkas konfigurasi baru. Yang dipakainya adalah konfigurasi
yang sudah ada, sehingga tiga hal berikut perlu dipastikan benar.

Pertama, nama aplikasi pada berkas `.env`. Nilai ini muncul pada judul halaman
login dan registrasi.

```text
APP_NAME="Sistem Inventaris Barang"
APP_URL=http://localhost:8000
```

Kedua, penyimpanan sesi. Autentikasi berbasis sesi hanya dapat diperiksa di sisi
server bila sesi disimpan di tempat yang dapat dibaca server. Proyek ini memakai
driver database.

```text
SESSION_DRIVER=database
SESSION_LIFETIME=120
```

Dengan nilai itu, setiap sesi menjadi satu baris pada tabel sessions. Tabelnya
sudah ikut terbentuk pada migrasi bawaan Laravel, dengan kolom id, user_id,
ip_address, user_agent, payload, dan last_activity. Kolom user_id yang membuat
pemeriksaan seperti pada sub-bab 1.4.7 dapat dilakukan.

Ketiga, guard dan provider pada `config/auth.php`.

```php
'defaults' => [
    'guard' => env('AUTH_GUARD', 'web'),
    'passwords' => env('AUTH_PASSWORD_BROKER', 'users'),
],
```

Guard `web` menentukan bahwa autentikasi memakai sesi, sedangkan provider
`users` menentukan bahwa data pengguna diambil dari model `App\Models\User`.
Keduanya sudah bernilai benar sejak awal, sehingga tidak perlu diubah. Yang
perlu dipahami adalah pembagian tugasnya: guard menjawab "bagaimana pengguna
dikenali pada setiap permintaan", provider menjawab "dari mana datanya diambil".

f. Dua berkas proyek yang tertimpa dan cara memulihkannya

Inilah bagian yang paling perlu diperhatikan pada modul ini. Perintah
`breeze:install` tidak sekadar menambah berkas; ia menyalin berkas contoh dengan
nama yang sama seperti berkas yang sudah ada, sehingga dua berkas proyek
tertimpa.

| Berkas | Sebelum instalasi | Sesudah instalasi |
+--------+-------------------+------------------+
| routes/web.php | berisi seluruh rute barang, kategori, dan laporan dari Modul 3 dan 4 | berisi rute beranda, dashboard, dan profile saja |
| resources/views/layouts/app.blade.php | layout Bootstrap proyek dengan `@yield('isi')` | layout Tailwind berbasis komponen dengan `{{ $slot }}` |

Akibatnya seluruh rute hasil modul sebelumnya hilang, dan sembilan tampilan lama
yang memakai `@extends('layouts.app')` tidak lagi menemukan bagian yang dituju.
Gejala yang muncul membingungkan karena halaman autentikasi justru tampil normal.

Pemulihan dilakukan dengan dua langkah berikut.

Langkah pertama, menyusun ulang `routes/web.php` dari cadangan, lalu
mengelompokkan rutenya ke dalam middleware `auth` seperti pada sub-bab 1.4.5.
Langkah kedua, memulihkan layout proyek dengan nama baru, yaitu
`resources/views/layouts/inventaris.blade.php`, agar tidak bertabrakan dengan
layout Breeze. Isinya sama dengan layout lama ditambah bilah navigasi yang sadar
status login: nama pengguna, badge peran, dan tombol Keluar berupa formulir POST.

Setelah layout baru tersedia, arah `@extends` pada sembilan tampilan lama diubah
dari `layouts.app` menjadi `layouts.inventaris`. Perubahan itu dilakukan
sekaligus dengan skrip agar tidak ada berkas yang terlewat.

```text
C:\inventaris-laravel> php artisan route:list --except-vendor
```

Perintah itu dipakai untuk memastikan rute lama benar-benar kembali. Bila daftar
rute masih hanya berisi tiga rute bawaan Breeze, berarti berkas `routes/web.php`
belum dipulihkan.

g. Kesalahan yang sering terjadi

1. Menjalankan `breeze:install` tanpa mencadangkan proyek, sehingga rute dan
   layout lama hilang tanpa salinan.
2. Menjalankan perintah itu berulang kali. Pada jalan kedua, berkas yang sudah
   disesuaikan akan ditimpa lagi oleh berkas contoh.
3. Memakai `npm run dev` lalu menutup terminalnya, sehingga aset Tailwind hilang
   dan halaman autentikasi tampil tanpa gaya. Untuk praktikum, `npm run build`
   lebih tepat karena hasilnya berupa berkas tetap.
4. Mengubah `SESSION_DRIVER` menjadi database tanpa menjalankan migrasi, sehingga
   muncul galat bahwa tabel sessions tidak ditemukan.
5. Mengira Breeze menambahkan kolom peran. Breeze hanya menyediakan autentikasi;
   peran seperti admin harus dibuat sendiri, dan itulah pekerjaan sub-bab 1.4.5.
