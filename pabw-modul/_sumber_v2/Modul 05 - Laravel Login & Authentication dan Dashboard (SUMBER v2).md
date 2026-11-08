MODUL 5 — LARAVEL LOGIN & AUTHENTICATION DAN DASHBOARD


================================================================================
1.1  TUJUAN
================================================================================

Setelah mengikuti praktikum ini mahasiswa diharapkan dapat:

1. Menjelaskan perbedaan autentikasi dan otorisasi serta membedakan mekanisme
   autentikasi berbasis sesi dan berbasis token.
2. Memasang dan mengonfigurasi Laravel Breeze pada proyek yang sudah berisi
   rute dan tampilan dari modul sebelumnya tanpa kehilangan berkas itu.
3. Menelusuri alur registrasi dan login melalui berkas `routes/auth.php`,
   `RegisteredUserController`, `AuthenticatedSessionController`, dan
   `LoginRequest`.
4. Melindungi rute aplikasi memakai middleware `auth` dan menambahkan
   middleware otorisasi berbasis peran buatan sendiri.
5. Merancang dashboard pasca-login yang menampilkan ringkasan data dari tabel
   proyek, bukan data contoh.
6. Menerapkan proses logout yang menghapus sesi di sisi server dan menjelaskan
   pengelolaan siklus pengguna beserta batas kemampuannya.


================================================================================
1.2  ALAT DAN BAHAN
================================================================================

Hardware   : PC laboratorium.
Software   : Web server lokal XAMPP atau Laragon dengan PHP 8.3 (minimal 8.3.0),
             Composer 2.8 atau lebih baru, Laravel 13, MySQL 8.0, Node.js 20
             atau lebih baru beserta npm, Visual Studio Code + ekstensi PHP
             Intelephense, peramban (Chrome/Firefox/Edge).
Berkas     : Modul 5 Praktikum — Laravel Login & Authentication dan Dashboard.

Proyek Lanjutan : inventaris-laravel — Sistem Inventaris Barang versi Laravel,
lanjutan Modul 4. Letakkan di dalam document root web server, misalnya
C:\xampp\htdocs\inventaris-laravel atau C:\laragon\www\inventaris-laravel.

Gunakan kembali proyek dan basis data yang sama seperti Modul 4, yaitu
db_inventaris_l13uji berisi tabel barang (19 baris), kategori (3 baris),
pemasok, dan barang_pemasok. Modul ini tidak membuat tabel baru. Tabel users
sudah ikut terbentuk sejak migrasi bawaan Laravel pada Modul 2, tetapi sampai
Modul 4 belum dipakai sama sekali karena belum ada fitur login. Modul ini mulai
memakainya dan menambah satu kolom, yaitu is_admin, melalui berkas migrasi.

Modul ini juga memasang satu paket pihak ketiga, yaitu laravel/breeze, dan
menjalankan npm install karena Breeze membawa berkas tampilan berbasis Tailwind
CSS yang harus dikompilasi Vite. Sediakan koneksi internet pada tahap
pemasangan paket. Folder public/vendor berisi Bootstrap lokal dari Modul 3 tetap
dipakai oleh halaman aplikasi, sehingga halaman lama tidak perlu diubah
tampilannya.

Sebelum mulai, pastikan proyek Modul 4 masih berjalan: halaman /barang terbuka
dan menampilkan 19 baris barang dengan total stok 438, serta tabel users masih
kosong (0 baris). Angka itu dipakai sebagai pembanding pada seluruh pengujian
modul ini.


================================================================================
1.3  LATIHAN TUGAS PENDAHULUAN
================================================================================

Kerjakan sebelum sesi praktikum dan kumpulkan jawabannya kepada asisten
praktikum pada awal sesi.

1.  Jelaskan perbedaan autentikasi dan otorisasi, lalu berikan satu contoh
    masing-masing pada Sistem Inventaris Barang.
2.  Jelaskan cara kerja autentikasi berbasis sesi dan alasan server perlu
    menyimpan status login, bukan hanya mengandalkan data di peramban.
3.  Apa yang dimaksud guard dan provider pada berkas config/auth.php, dan apa
    tugas masing-masing?
4.  Jelaskan pengertian starter kit. Apa perbedaan Laravel Breeze dengan
    Laravel Jetstream dari sisi kelengkapan fitur?
5.  Sebutkan tiga berkas atau direktori utama yang dihasilkan perintah
    `php artisan breeze:install` beserta isinya.
6.  Mengapa kata sandi harus disimpan dalam bentuk hash? Jelaskan pula mengapa
    hashing berbeda dengan enkripsi.
7.  Apa fungsi middleware `guest` dan middleware `auth`? Mengapa keduanya
    dipasang berpasangan pada halaman yang berbeda?
8.  Apa yang dimaksud session fixation, dan langkah apa yang dilakukan Laravel
    untuk mencegahnya pada saat login berhasil?
9.  Jelaskan peran kelas LoginRequest dalam alur login Laravel Breeze.
10. Apa itu pembatasan percobaan login (rate limiting), dan mengapa pesan galat
    untuk email yang tidak terdaftar dibuat sama dengan pesan galat untuk kata
    sandi yang salah?
11. Mengapa rute logout wajib memakai metode POST dan menyertakan token CSRF,
    bukan metode GET?
12. Sebutkan tiga langkah wajib pada method destroy() di
    AuthenticatedSessionController dan jelaskan akibat bila salah satunya
    dilewatkan.
13. Apa fungsi `redirect()->intended()` dan apa hubungannya dengan middleware
    `auth`?
14. Apa perbedaan middleware `auth` dengan middleware berbasis peran seperti
    middleware `admin`?
15. Mengapa menyembunyikan menu atau tombol pada tampilan tidak cukup untuk
    mengamankan sebuah halaman?


Jawaban Latihan Tugas Pendahuluan

1.  Autentikasi memverifikasi identitas ("siapa Anda"), misalnya proses login
    dengan email dan kata sandi pada halaman /login. Otorisasi menentukan hak
    akses setelah identitas diketahui ("apa yang boleh Anda lakukan"), misalnya
    hanya pengguna berperan admin yang boleh membuka halaman /barang/sampah dan
    memulihkan data yang terhapus.
2.  Saat login berhasil, server membuat sesi dan menyimpan identitas pengguna di
    sisi server, lalu mengirim penanda sesi berupa cookie ke peramban. Pada
    setiap permintaan berikutnya cookie itu dikirim kembali dan server mencari
    data sesinya. Server perlu menyimpan status login karena peramban tidak
    boleh dipercaya: apa pun yang dikirim peramban dapat diubah pengguna,
    sedangkan data di server tidak.
3.  Guard menentukan cara pengguna diautentikasi pada setiap permintaan. Guard bawaan bernama web memakai driver session. Provider menentukan dari mana
    data pengguna diambil. Provider bawaan bernama users memakai driver eloquent
    dengan model App\Models\User.
4.  Starter kit adalah kerangka awal berisi fitur dasar yang sudah jadi sehingga
    pengembang tidak menulis dari nol. Laravel Breeze menyediakan autentikasi
    minimalis (registrasi, login, reset kata sandi, verifikasi email, konfirmasi
    kata sandi) dengan tampilan Blade dan Tailwind CSS. Jetstream menambahkan
    fitur yang lebih kompleks seperti manajemen tim dan autentikasi dua faktor.
5.  (a) routes/auth.php berisi seluruh definisi rute autentikasi. (b) Direktori
    app/Http/Controllers/Auth berisi controller autentikasi seperti
    AuthenticatedSessionController dan RegisteredUserController. (c) Direktori
    resources/views/auth berisi tampilan Blade untuk login, registrasi, dan
    reset kata sandi.
6.  Kata sandi tidak boleh disimpan dalam bentuk teks biasa karena siapa pun
    yang membaca isi basis data akan langsung mengetahui kata sandi pengguna,
    dan kata sandi yang sama sering dipakai ulang di layanan lain. Hashing
    bersifat satu arah sehingga tidak dapat dikembalikan ke bentuk semula,
    sedangkan enkripsi bersifat dua arah dan dapat dibuka dengan kunci.
7.  Middleware auth memastikan permintaan berasal dari pengguna yang sudah login. Bila belum, pengguna dialihkan ke halaman login. Middleware guest
    melakukan kebalikannya: memastikan pengguna belum login, sehingga halaman
    login dan registrasi tidak perlu dibuka lagi oleh pengguna yang sudah
    masuk. Keduanya dipasang berpasangan agar tidak ada halaman autentikasi yang
    dapat dibuka dalam keadaan yang salah.
8.  Session fixation adalah serangan ketika penyerang memaksa korban memakai ID
    sesi yang sudah diketahui penyerang, lalu memakai ID yang sama setelah
    korban login. Laravel mencegahnya dengan memanggil
    `$request->session()->regenerate()` tepat setelah autentikasi berhasil,
    sehingga ID sesi lama tidak berlaku lagi.
9.  LoginRequest memegang aturan validasi (`rules()`), proses percobaan login
    (`authenticate()` yang memanggil `Auth::attempt()`), pemeriksaan batas
    percobaan (`ensureIsNotRateLimited()`), dan kunci pembatas berbasis email
    serta alamat IP (`throttleKey()`). Controller hanya memanggil
    `$request->authenticate()` sehingga tetap ringkas.
10. Pembatasan percobaan login membatasi jumlah percobaan gagal dalam selang waktu tertentu. Pada Breeze batasnya lima percobaan. Pesan galat dibuat sama
    agar penyerang tidak dapat memakai halaman login untuk memeriksa apakah
    suatu alamat email terdaftar dalam sistem.
11. Rute logout mengubah keadaan di sisi server, sehingga tidak boleh dipicu
    oleh tautan atau gambar biasa. Metode GET dapat dipanggil dari mana saja,
    termasuk dari halaman milik situs lain, sehingga pengguna bisa dikeluarkan
    tanpa sepengetahuannya. Metode POST dengan token CSRF memastikan permintaan
    berasal dari formulir di aplikasi sendiri.
12. (a) `Auth::guard('web')->logout()` menghapus identitas pengguna dari sesi. (b) `$request->session()->invalidate()` menghapus seluruh data sesi dan
    mengganti ID sesi. (c) `$request->session()->regenerateToken()` membuat
    token CSRF baru. Bila logout() saja yang dijalankan, data sesi lain masih tersimpan. Bila invalidate() dilewatkan, ID sesi lama tetap sah sehingga
    berpotensi dipakai ulang. Bila regenerateToken() dilewatkan, token CSRF lama
    masih dapat dipakai.
13. `redirect()->intended()` mengarahkan pengguna ke alamat yang tadi ingin
    dibuka sebelum dialihkan ke halaman login. Middleware auth menyimpan alamat
    itu di sesi ketika menolak permintaan, sehingga setelah login pengguna
    kembali ke halaman yang dituju, bukan selalu ke dashboard.
14. Middleware auth hanya memeriksa status login, sedangkan middleware berbasis
    peran memeriksa peran pengguna yang sudah login. Middleware auth menolak
    dengan pengalihan ke halaman login, sedangkan middleware peran menolak
    dengan kode 403 karena pengguna sudah dikenal namun tidak berhak.
15. Karena tampilan berjalan di peramban pengguna dan dapat diubah sesukanya. Menyembunyikan menu hanya menyembunyikan tautannya, sedangkan alamat URL
    tetap dapat diketik langsung. Pemeriksaan keamanan harus dilakukan di sisi
    server melalui middleware sebelum permintaan mencapai logika aplikasi.

================================================================================
1.4  DASAR TEORI
================================================================================

Sub-bab ini memuat tujuh bagian yang dikerjakan berurutan pada proyek
inventaris-laravel. Bagian 1.4.1 memeriksa kondisi proyek dari Modul 4, bagian
1.4.2 membahas konsep autentikasi dan kedudukan Breeze, bagian 1.4.3 memasang
Breeze, bagian 1.4.4 menelusuri alur registrasi dan login, bagian 1.4.5
memasang proteksi rute, bagian 1.4.6 merancang dashboard, dan bagian 1.4.7
menutup siklus pengguna dengan logout.

Setiap bagian memuat dasar teori singkat, langkah kerja, kutipan berkas yang
benar-benar dipakai proyek, dan bukti keluaran perintah. Kutipan kode diambil
dari berkas proyek apa adanya, bukan contoh terpisah, sehingga mahasiswa dapat
membandingkan langsung dengan berkas di komputernya.

Beberapa gambar pada modul ini memperlihatkan berkas dan kolom yang baru ditambahkan, misalnya middleware `EnsureUserIsAdmin`, `DashboardController`, dan kolom is_admin. Keterangan pada setiap gambar menyebutkan bagian mana yang merupakan tambahan modul ini.


================================================================================
1.4.1  Pemeriksaan Prasyarat dan Lanjutan Proyek dari Modul 4
================================================================================

a. Kondisi proyek di akhir Modul 4

Proyek inventaris-laravel pada akhir Modul 4 sudah dapat mengelola data dari
awal sampai akhir. Yang sudah tersedia: daftar data, pencarian, penambahan,
pengubahan, penghapusan lunak, pemulihan data yang terhapus, relasi antartabel,
validasi formulir, dan pesan hasil aksi (flash message). Basis data
db_inventaris_l13uji berisi 19 baris barang dan 3 baris kategori, ditambah tabel
pemasok dan barang_pemasok yang dihubungkan oleh relasi banyak ke banyak.

Yang justru belum tersedia adalah bagian yang pertama kali dilihat pengguna.
Belum ada halaman login, belum ada pembedaan peran, dan belum ada halaman utama
setelah pengguna masuk. Akibatnya, siapa pun yang mengetahui alamat aplikasi
dapat langsung membuka /barang, mengubah data, bahkan menghapusnya. Modul ini
melengkapi kekurangan itu.

Empat hal yang perlu dipastikan sebelum mulai:

1. Versi PHP, Laravel, Node.js, dan npm memenuhi syarat Breeze.
2. Seluruh migrasi lama sudah dijalankan (berstatus Ran), sehingga tidak ada
   pekerjaan Modul 3 dan Modul 4 yang tertinggal.
3. Tabel users sudah terbentuk tetapi masih kosong.
4. Berkas tampilan lama masih utuh dan masih memakai Bootstrap lokal dari
   Modul 3.

b. Pemeriksaan versi

Breeze mensyaratkan PHP 8.2 atau lebih baru dan Laravel 11, 12, atau 13. Berkas
tampilannya memakai Tailwind CSS yang dikompilasi Vite, sehingga Node.js dan npm
juga harus tersedia.

```text
C:\inventaris-laravel> php -v
C:\inventaris-laravel> php artisan --version
C:\inventaris-laravel> node -v
C:\inventaris-laravel> npm -v
```

[GAMBAR 5.1 — Tangkapan layar terminal berisi keluaran perintah php -v,
php artisan --version, node -v, dan npm -v yang memperlihatkan versi PHP 8.3,
Laravel 13, Node.js 24, dan npm 12.]
Gambar 5.1 Pemeriksaan Prasyarat dan Lanjutan Proyek dari Modul 4

Versi yang terbaca pada mesin praktikum adalah PHP 8.3.26, Laravel 13.33.0,
Node.js 24.15.0, dan npm 12.0.2. Seluruhnya memenuhi syarat, sehingga tidak ada
yang perlu dinaikkan sebelum pemasangan paket.

c. Pemeriksaan status migrasi

Status migrasi diperiksa untuk memastikan tidak ada migrasi lama yang belum
dijalankan. Perintahnya sebagai berikut.

```text
C:\inventaris-laravel> php artisan migrate:status
```

[GAMBAR 5.2 — Tangkapan layar terminal berisi keluaran perintah
php artisan migrate:status yang memperlihatkan delapan migrasi berstatus Ran
beserta nomor batch-nya.]
Gambar 5.2 Pemeriksaan Prasyarat dan Lanjutan Proyek dari Modul 4

Keluaran itu memperlihatkan delapan migrasi berstatus Ran. Kolom batch
menunjukkan kelompok penjalanan migrasi: batch 1 adalah migrasi bawaan Laravel
(tabel users, cache, dan jobs), batch 2 tabel token akses, dan batch 3 tiga
migrasi Modul 4. Baris terakhir, yaitu migrasi penambah kolom is_admin dengan
batch 4, adalah migrasi yang dibuat pada modul ini.

d. Pemeriksaan struktur tabel users

Tabel users sudah ada sejak Modul 2, tetapi belum pernah dipakai. Strukturnya
diperiksa langsung dari MySQL.

```text
mysql> USE db_inventaris_l13uji;
mysql> SHOW CREATE TABLE users\G
```

[GAMBAR 5.3 — Tangkapan layar terminal berisi keluaran SHOW CREATE TABLE users
yang memperlihatkan kolom id, name, email, email_verified_at, password,
is_admin, remember_token, serta kunci utama dan kunci unik pada kolom email.]
Gambar 5.3 Pemeriksaan Prasyarat dan Lanjutan Proyek dari Modul 4

Empat kolom perlu diperhatikan karena perannya baru terasa pada modul ini:

1. `email` diberi kunci unik, sehingga satu alamat email hanya dapat dipakai
   satu akun. Laravel memakai kolom ini sebagai identitas login.
2. `password` bertipe varchar dan berisi hash, bukan kata sandi asli. Panjang
   255 karakter memberi ruang bagi algoritma bcrypt yang menghasilkan 60
   karakter.
3. `email_verified_at` bertipe timestamp dan boleh kosong. Kolom ini hanya
   dipakai bila fitur verifikasi email diaktifkan.
4. `remember_token` menyimpan penanda untuk fitur "ingat saya". Nilainya
   dihapus ketika pengguna logout.

Kolom is_admin bertipe tinyint(1) dengan nilai bawaan 0. Tipe itu adalah bentuk
penyimpanan boolean pada MySQL, sehingga nilainya hanya 0 atau 1 dan dapat
dibaca Eloquent sebagai false atau true setelah di-cast pada model User.

e. Berkas dan direktori yang akan diubah

Pekerjaan modul ini mencakup beberapa direktori sekaligus. Struktur berikut
memperlihatkan berkas yang terlibat beserta kedudukannya.

[GAMBAR 5.4 — Panel struktur direktori proyek yang memperlihatkan folder
app/Http/Controllers, app/Http/Middleware, app/Models, database/migrations,
resources/views, dan routes beserta berkas di dalamnya.]
Gambar 5.4 Pemeriksaan Prasyarat dan Lanjutan Proyek dari Modul 4

Berkas baru yang dibuat modul ini:

1. `app/Http/Middleware/EnsureUserIsAdmin.php` — middleware pemeriksa peran.
2. `app/Http/Controllers/DashboardController.php` — penyedia data dashboard.
3. `database/migrations/2026_10_24_130817_add_is_admin_to_users_table.php` —
   penambah kolom is_admin.
4. `database/seeders/UserSeeder.php` — pembuat dua akun uji.
5. `resources/views/layouts/inventaris.blade.php` — layout proyek yang dipulihkan
   setelah Breeze menimpa layout lama.
6. `resources/views/errors/403.blade.php` — halaman penolakan akses.

Berkas yang diubah:

1. `routes/web.php` — seluruh rute dikelompokkan di dalam middleware auth.
2. `bootstrap/app.php` — pendaftaran alias middleware admin.
3. `app/Models/User.php` — penambahan cast is_admin.
4. `resources/views/dashboard.blade.php` — dashboard baru berisi ringkasan data.
5. Sembilan tampilan lama — arah `@extends` diubah ke layout inventaris.
6. `resources/views/auth/login.blade.php` dan `register.blade.php` — diterjemahkan
   ke Bahasa Indonesia.

Berkas hasil Breeze yang dibiarkan apa adanya: seluruh controller di
`app/Http/Controllers/Auth`, `app/Http/Requests/Auth/LoginRequest.php`,
`routes/auth.php`, dan lima tampilan autentikasi lainnya.

f. Yang tidak boleh diubah

Folder `public/vendor` berisi Bootstrap lokal dari Modul 3 dan tetap dipakai
halaman aplikasi. Breeze membawa Tailwind CSS, dan keduanya tidak dapat dipakai
bersamaan pada satu halaman tanpa saling menimpa aturan gaya. Karena itu
pemisahannya dibuat jelas: halaman autentikasi memakai layout Breeze, sedangkan
halaman aplikasi memakai layout proyek. Halaman aplikasi tidak perlu diubah
tampilannya, dan itulah sebabnya layout proyek dipulihkan pada sub-bab 1.4.3.

================================================================================
1.4.2  Pengenalan Autentikasi dan Starter Kit Laravel Breeze
================================================================================

a. Autentikasi dan otorisasi

Autentikasi adalah proses memverifikasi identitas pengguna sebelum pengguna
diizinkan mengakses sumber daya tertentu. Pada aplikasi web, autentikasi menjadi
lapisan pertama yang menentukan apakah seseorang boleh masuk ke dalam sistem.
Proses ini umumnya melibatkan pertukaran kredensial, yaitu kombinasi informasi
rahasia seperti email dan kata sandi, yang divalidasi terhadap data yang
tersimpan.

Otorisasi adalah proses berikutnya: menentukan apa yang boleh dilakukan oleh
pengguna yang identitasnya sudah diketahui. Autentikasi selalu mendahului
otorisasi karena sistem tidak dapat memutuskan hak akses sebelum mengetahui
siapa penggunanya.

Pada Sistem Inventaris Barang, kedua konsep itu muncul bersamaan. Login ke
halaman /login adalah autentikasi, sedangkan aturan "hanya pengguna berperan
admin yang boleh membuka halaman sampah dan memulihkan data terhapus" adalah
otorisasi. Modul ini menerapkan keduanya: autentikasi memakai Laravel Breeze,
otorisasi memakai middleware peran buatan sendiri.

b. Mekanisme autentikasi berbasis sesi

Laravel secara bawaan memakai autentikasi berbasis sesi (stateful). Ketika
pengguna berhasil login, server membuat sesi dan menyimpan identitas pengguna di
dalamnya, lalu mengirim penanda sesi berupa cookie ke peramban. Pada setiap
permintaan berikutnya, cookie itu dikirim kembali sehingga server dapat mengenali
pengguna tanpa meminta kata sandi berulang kali.

Pendekatan ini berbeda dengan autentikasi berbasis token (stateless) yang
menyimpan klaim pengguna di dalam token, misalnya JSON Web Token. Pada
autentikasi berbasis token, server tidak menyimpan keadaan sesi sehingga setiap
permintaan harus membawa token yang sah. Untuk aplikasi web monolitik seperti
proyek pada modul ini, sesi lebih sederhana dan lebih mudah dibatalkan karena
seluruh keadaan tersimpan di sisi server.

Konsekuensi penting dari pilihan ini: mengakhiri login berarti menghapus data
sesi di server, bukan sekadar menghapus cookie di peramban. Pembahasan itu
menjadi pokok sub-bab 1.4.7.

c. Guard, provider, dan driver

Sistem autentikasi Laravel dibangun di atas dua abstraksi yang dikonfigurasi
pada berkas `config/auth.php`. Guard menentukan bagaimana pengguna diautentikasi
untuk setiap permintaan, sedangkan provider menentukan dari mana data pengguna
diambil.

```php
'guards' => [
    'web' => [
        'driver' => 'session',
        'provider' => 'users',
    ],
],

'providers' => [
    'users' => [
        'driver' => 'eloquent',
        'model' => App\Models\User::class,
    ],
],
```

Konfigurasi di atas dibaca sebagai berikut: guard web memakai driver session,
artinya status login disimpan pada sesi. Provider users memakai driver eloquent,
artinya data pengguna diambil dari model `App\Models\User` melalui ORM Eloquent.
Istilah driver pada provider menunjukkan teknologi akses data yang dipakai,
sedangkan pada guard menunjukkan cara status login dipertahankan.

d. Starter kit dan pilihan yang tersedia

Starter kit adalah kerangka awal yang sudah dilengkapi fitur dasar sehingga
pengembang tidak menulis semuanya dari nol. Laravel menyediakan dua starter kit
autentikasi yang paling dikenal:

1. Laravel Breeze — implementasi autentikasi minimalis namun lengkap, dengan
   pilihan tampilan Blade + Tailwind CSS, React, Vue, atau Livewire.
2. Laravel Jetstream — fitur lebih lengkap, termasuk manajemen tim, autentikasi
   dua faktor, dan dukungan API token melalui Sanctum.

Modul ini memakai Breeze karena strukturnya kecil dan seluruh berkas yang
dihasilkannya dapat dibaca. Tujuannya bukan sekadar memasang fitur login, tetapi
memahami alur kendali di dalamnya: rute apa yang didaftarkan, controller mana
yang menangani, dan di titik mana sesi dibuat maupun dihapus.

e. Fitur yang disediakan Breeze

Setelah terpasang, Breeze menyediakan rangkaian fitur berikut:

1. Registrasi pengguna baru beserta validasi masukan dan aturan email unik.
2. Login dan logout dengan pengelolaan sesi serta pembatasan percobaan login.
3. Permintaan tautan reset kata sandi dan penetapan kata sandi baru.
4. Verifikasi alamat email melalui tautan bertanda tangan (opsional).
5. Konfirmasi kata sandi sebelum membuka area sensitif (opsional).
6. Halaman pengaturan profil beserta penghapusan akun.
7. Tata letak Blade dengan Tailwind CSS yang dikompilasi Vite.

f. Susunan berkas hasil pemasangan

Breeze menambahkan berkas pada beberapa direktori sekaligus. Susunan itu penting
dipahami sebelum membedah alurnya, karena setiap lapisan menempati tempatnya
sendiri.

[GAMBAR 5.5 — Diagram arsitektur Laravel Breeze yang memperlihatkan hubungan
antara berkas rute (routes/auth.php), controller autentikasi, form request
LoginRequest, model User, middleware guest dan auth, serta tampilan Blade pada
resources/views/auth.]
Gambar 5.5 Pengenalan Autentikasi dan Starter Kit Laravel Breeze

Pembagian tugasnya adalah sebagai berikut:

1. `routes/auth.php` mendaftarkan seluruh alamat autentikasi dan mengelompokkannya
   berdasarkan middleware.
2. `app/Http/Controllers/Auth/` berisi controller yang menangani setiap langkah,
   misalnya `RegisteredUserController` untuk registrasi dan
   `AuthenticatedSessionController` untuk login serta logout.
3. `app/Http/Requests/Auth/LoginRequest.php` memegang validasi, percobaan login,
   dan pembatasan jumlah percobaan.
4. `resources/views/auth/` berisi tampilan Blade untuk setiap halaman.
5. `resources/views/layouts/` berisi dua tata letak: `guest.blade.php` untuk
   halaman sebelum login dan `app.blade.php` untuk halaman setelah login.

g. Catatan keamanan

Tiga hal berikut perlu dipegang sejak awal. Pertama, kata sandi tidak pernah
disimpan dalam bentuk teks biasa. Laravel memakai bcrypt melalui `Hash::make()`.
Kedua, hashing bersifat satu arah sehingga kata sandi asli tidak dapat
dikembalikan, bahkan oleh administrator basis data. Ketiga, pemeriksaan hak
akses harus dilakukan di sisi server. Menyembunyikan menu pada tampilan hanya
menyembunyikan tautannya, bukan menutup alamatnya.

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
`breeze:install` tidak sekadar menambah berkas. Ia menyalin berkas contoh dengan
nama yang sama seperti berkas yang sudah ada, sehingga dua berkas proyek
tertimpa.

| Berkas | Sebelum instalasi | Sesudah instalasi |
+--------+-------------------+------------------+
| routes/web.php | berisi seluruh rute barang, kategori, dan laporan dari Modul 3 dan 4 | berisi rute beranda, dashboard, dan profile saja |
| resources/views/layouts/app.blade.php | layout Bootstrap proyek dengan `@yield('isi')` | layout Tailwind berbasis komponen dengan `{{ $slot }}` |

Akibatnya seluruh rute hasil modul sebelumnya hilang, dan sembilan tampilan lama
yang memakai `@extends('layouts.app')` tidak lagi menemukan bagian yang dituju.
Gejala yang muncul membingungkan: halaman autentikasi justru tampil normal.

Pemulihan dilakukan dengan dua langkah berikut.

Langkah pertama, menyusun ulang `routes/web.php` dari cadangan, lalu
mengelompokkan rutenya ke dalam middleware `auth` seperti pada sub-bab 1.4.5.
Langkah kedua, memulihkan layout proyek dengan nama baru, yaitu
`resources/views/layouts/inventaris.blade.php`, agar tidak bertabrakan dengan
layout Breeze. Isinya sama dengan layout lama ditambah bilah navigasi yang menyesuaikan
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
3. Memakai `npm run dev` lalu menutup terminalnya, sehingga aset Tailwind
   tidak tersedia dan halaman autentikasi tampil tanpa gaya. Untuk praktikum,
   `npm run build`
   lebih tepat karena hasilnya berupa berkas tetap.
4. Mengubah `SESSION_DRIVER` menjadi database tanpa menjalankan migrasi, sehingga
   muncul galat bahwa tabel sessions tidak ditemukan.
5. Mengira Breeze menambahkan kolom peran. Breeze hanya menyediakan autentikasi. Peran seperti admin harus dibuat sendiri, dan itulah pekerjaan sub-bab 1.4.5.

================================================================================
1.4.4  Mekanisme Registrasi dan Login (Authentication Flow)
================================================================================

a. Dua jalur masuk ke dalam sistem

Ada dua jalur yang dapat dilalui pengguna untuk memperoleh sesi terautentikasi.
Jalur pertama adalah registrasi, yaitu pembuatan akun baru yang langsung diikuti
login otomatis. Jalur kedua adalah login, yaitu penukaran kredensial yang sudah
tersimpan dengan sebuah sesi baru. Keduanya berakhir di tempat yang sama, yaitu
halaman dashboard, tetapi melewati controller dan kelas permintaan yang berbeda.

Pemisahan itu terlihat pada berkas `routes/auth.php` hasil Breeze. Berkas ini
membagi rute menjadi dua kelompok berdasarkan middleware, dan pembagian itulah
yang menentukan siapa boleh membuka apa.

```php
<?php

use App\Http\Controllers\Auth\AuthenticatedSessionController;
use App\Http\Controllers\Auth\ConfirmablePasswordController;
use App\Http\Controllers\Auth\EmailVerificationNotificationController;
use App\Http\Controllers\Auth\EmailVerificationPromptController;
use App\Http\Controllers\Auth\NewPasswordController;
use App\Http\Controllers\Auth\PasswordController;
use App\Http\Controllers\Auth\PasswordResetLinkController;
use App\Http\Controllers\Auth\RegisteredUserController;
use App\Http\Controllers\Auth\VerifyEmailController;
use Illuminate\Support\Facades\Route;

Route::middleware('guest')->group(function () {
    Route::get('register', [RegisteredUserController::class, 'create'])
        ->name('register');

    Route::post('register', [RegisteredUserController::class, 'store']);

    Route::get('login', [AuthenticatedSessionController::class, 'create'])
        ->name('login');

    Route::post('login', [AuthenticatedSessionController::class, 'store']);

    Route::get('forgot-password', [PasswordResetLinkController::class, 'create'])
        ->name('password.request');

    Route::post('forgot-password', [PasswordResetLinkController::class, 'store'])
        ->name('password.email');

    Route::get('reset-password/{token}', [NewPasswordController::class, 'create'])
        ->name('password.reset');

    Route::post('reset-password', [NewPasswordController::class, 'store'])
        ->name('password.store');
});

Route::middleware('auth')->group(function () {
    Route::get('verify-email', EmailVerificationPromptController::class)
        ->name('verification.notice');

    Route::get('verify-email/{id}/{hash}', VerifyEmailController::class)
        ->middleware(['signed', 'throttle:6,1'])
        ->name('verification.verify');

    Route::post('email/verification-notification', [EmailVerificationNotificationController::class, 'store'])
        ->middleware('throttle:6,1')
        ->name('verification.send');

    Route::get('confirm-password', [ConfirmablePasswordController::class, 'show'])
        ->name('password.confirm');

    Route::post('confirm-password', [ConfirmablePasswordController::class, 'store']);

    Route::put('password', [PasswordController::class, 'update'])->name('password.update');

    Route::post('logout', [AuthenticatedSessionController::class, 'destroy'])
        ->name('logout');
});
```

Empat hal yang perlu diperhatikan dari berkas tersebut:

1. Setiap sumber daya autentikasi diwakili pasangan rute: metode GET untuk
   menampilkan formulir (`create`) dan metode POST untuk memproses data
   (`store`).
2. Grup `guest` hanya boleh dibuka pengguna yang belum login. Pengguna yang sudah
   login dan mencoba membuka /login akan dipindahkan ke halaman lain oleh
   middleware `RedirectIfAuthenticated`.
3. Grup `auth` hanya boleh dibuka pengguna yang sudah login. Inilah bentuk nyata
   proteksi sistem, dan pembahasannya dilanjutkan pada sub-bab 1.4.5.
4. Rute logout memakai metode POST, bukan GET. Alasannya dijelaskan pada
   sub-bab 1.4.7.

Berkas ini tidak dimuat sendiri oleh Laravel. Ia dipanggil dari `routes/web.php`
melalui baris `require __DIR__.'/auth.php';`. Tanpa baris itu, seluruh rute
autentikasi tidak akan terdaftar dan halaman /login akan menghasilkan galat 404.

b. Alur registrasi pengguna

Registrasi ditangani `RegisteredUserController`. Method `create()` hanya
mengembalikan tampilan formulir, sedangkan seluruh logika berada pada method
`store()`.

```php
public function store(Request $request): RedirectResponse
{
    $request->validate([
        'name' => ['required', 'string', 'max:255'],
        'email' => ['required', 'string', 'lowercase', 'email', 'max:255', 'unique:'.User::class],
        'password' => ['required', 'confirmed', Rules\Password::defaults()],
    ]);

    $user = User::create([
        'name' => $request->name,
        'email' => $request->email,
        'password' => Hash::make($request->password),
    ]);

    event(new Registered($user));

    Auth::login($user);

    return redirect(route('dashboard', absolute: false));
}
```

Urutan kerjanya sebagai berikut:

1. Validasi. Aturan `unique:'.User::class` mencegah dua akun memakai email yang
   sama, sedangkan aturan `confirmed` mewajibkan adanya isian
   `password_confirmation` yang nilainya sama dengan `password`.
2. Pembuatan pengguna. `User::create()` menyimpan baris baru, dan
   `Hash::make()` mengubah kata sandi menjadi hash bcrypt. Kata sandi asli tidak
   pernah masuk ke basis data.
3. Event `Registered`. Event ini dipicu agar fitur verifikasi email dapat
   mengirim tautan verifikasi secara otomatis bila model `User` mengimplementasi
   antarmuka `MustVerifyEmail`.
4. Login otomatis. `Auth::login($user)` membuat sesi untuk pengguna baru
   sehingga ia tidak perlu mengetik ulang kredensial.
5. Pengalihan. Pengguna dikirim ke rute bernama `dashboard`.

Langkah 5 menjadi sumber galat yang sering muncul saat praktikum. Bila rute
bernama `dashboard` belum ada, pendaftaran berhasil menyimpan data tetapi
halaman berikutnya menampilkan pesan `Route [dashboard] not defined`. Karena itu
rute dashboard dibuat pada sub-bab 1.4.6, dan urutan pengerjaan modul ini sudah
menempatkannya sebelum pengujian registrasi.

[GAMBAR 5.9 — Tangkapan layar halaman registrasi hasil Breeze yang sudah
diterjemahkan, memperlihatkan isian nama lengkap, email, kata sandi, konfirmasi
kata sandi, dan tombol Daftar.]
Gambar 5.9 Mekanisme Registrasi dan Login (Authentication Flow)

Setelah formulir dikirim dengan data yang sah, pengguna langsung masuk dan
diarahkan ke dashboard. Perhatikan nama pengguna pada bilah navigasi: data itu
diambil dari sesi yang baru dibuat, bukan dari data yang dikirim ulang oleh
peramban.

[GAMBAR 5.10 — Tangkapan layar dashboard tepat setelah registrasi berhasil,
memperlihatkan nama pengguna baru pada bilah navigasi beserta peran staf dan
tombol Keluar.]
Gambar 5.10 Mekanisme Registrasi dan Login (Authentication Flow)

c. Alur login pengguna terdaftar

Login ditangani `AuthenticatedSessionController`. Perhatikan bahwa method
`store()` hanya berisi tiga baris, karena seluruh proses verifikasi kredensial
didelegasikan ke kelas lain.

```php
public function store(LoginRequest $request): RedirectResponse
{
    $request->authenticate();

    $request->session()->regenerate();

    return redirect()->intended(route('dashboard', absolute: false));
}
```

Tiga baris itu bermakna sebagai berikut:

1. `$request->authenticate()` menyerahkan proses verifikasi kredensial kepada
   `LoginRequest`, termasuk pemeriksaan batas percobaan login.
2. `$request->session()->regenerate()` membuat ID sesi baru. Langkah ini wajib
   dilakukan setelah login berhasil untuk mencegah session fixation: bila
   penyerang sempat menanamkan ID sesi tertentu sebelum korban login, ID itu
   tidak berlaku lagi setelah regenerasi.
3. `redirect()->intended()` mengarahkan pengguna ke alamat yang tadi ingin
   dibuka sebelum dialihkan ke halaman login. Bila tidak ada alamat tersimpan,
   pengguna dikirim ke dashboard.

Logika autentikasi sebenarnya berada pada `app/Http/Requests/Auth/LoginRequest.php`.
Kelas ini memegang tiga hal sekaligus: aturan validasi, percobaan login, dan
pembatasan jumlah percobaan.

```php
public function authenticate(): void
{
    $this->ensureIsNotRateLimited();

    if (! Auth::attempt($this->only('email', 'password'), $this->boolean('remember'))) {
        RateLimiter::hit($this->throttleKey());

        throw ValidationException::withMessages([
            'email' => trans('auth.failed'),
        ]);
    }

    RateLimiter::clear($this->throttleKey());
}

public function ensureIsNotRateLimited(): void
{
    if (! RateLimiter::tooManyAttempts($this->throttleKey(), 5)) {
        return;
    }

    event(new Lockout($this));

    $seconds = RateLimiter::availableIn($this->throttleKey());

    throw ValidationException::withMessages([
        'email' => trans('auth.throttle', [
            'seconds' => $seconds,
            'minutes' => ceil($seconds / 60),
        ]),
    ]);
}

public function throttleKey(): string
{
    return Str::transliterate(Str::lower($this->string('email')).'|'.$this->ip());
}
```

[GAMBAR 5.11 — Panel editor kode yang menampilkan isi lengkap berkas
app/Http/Requests/Auth/LoginRequest.php, dengan method rules, authenticate,
ensureIsNotRateLimited, dan throttleKey.]
Gambar 5.11 Mekanisme Registrasi dan Login (Authentication Flow)

Poin penting pada kelas tersebut:

1. `Auth::attempt()` mencocokkan email dan kata sandi terhadap tabel users.
   Argumen kedua menentukan apakah sesi login dibuat permanen (fitur ingat saya).
2. Setiap kegagalan menambah hitungan melalui `RateLimiter::hit()`, dan hitungan
   dibersihkan melalui `RateLimiter::clear()` ketika login berhasil.
3. Batas percobaan adalah lima kali. Setelah itu permintaan ditolak dengan pesan
   yang memuat sisa waktu tunggu, dan event `Lockout` dipicu agar dapat dicatat.
4. `throttleKey()` menggabungkan email dalam huruf kecil dengan alamat IP,
   sehingga pembatasan berlaku per pasangan email dan IP.
5. Pesan galat untuk email yang tidak terdaftar dan untuk kata sandi yang salah
   sengaja dibuat sama, yaitu `trans('auth.failed')`, agar halaman login tidak
   dapat dipakai menebak email mana yang terdaftar.

Batas lima percobaan itu dapat dibuktikan. Kirim kata sandi yang salah berulang
kali pada satu akun, lalu perhatikan pesan yang muncul pada percobaan keenam.

[GAMBAR 5.12 — Tangkapan layar halaman login yang menampilkan pesan pembatasan
percobaan login setelah enam kali percobaan dengan kata sandi salah.]
Gambar 5.12 Mekanisme Registrasi dan Login (Authentication Flow)

d. Perbedaan mendasar registrasi dan login

Kedua jalur terlihat mirip karena sama-sama berakhir di dashboard, tetapi
mekanismenya berbeda pada satu titik: registrasi membuat baris baru lalu memanggil
`Auth::login($user)`, sedangkan login tidak membuat baris apa pun dan memakai
`Auth::attempt()` untuk mencocokkan kredensial yang sudah ada. Perbedaan ini
penting diingat karena berpengaruh pada pengujian: registrasi menambah jumlah
baris tabel users, sedangkan login tidak.

================================================================================
1.4.5  Proteksi Sistem Menggunakan Middleware auth
================================================================================

a. Kedudukan middleware dalam permintaan HTTP

Middleware adalah lapisan kode yang dijalankan di antara permintaan dari
peramban dan logika aplikasi pada controller. Middleware dapat memeriksa
permintaan, mengubahnya, meneruskannya, atau menghentikannya dan mengembalikan
respons lain. Karena posisinya sebelum controller, middleware menjadi tempat yang
tepat untuk pemeriksaan keamanan: bila pemeriksaan gagal, permintaan tidak
pernah mencapai kode yang membaca atau mengubah data.

Empat karakteristik middleware yang perlu diingat:

1. Dapat memeriksa permintaan sebelum mencapai controller, misalnya memeriksa
   sesi login atau token.
2. Dapat menghentikan permintaan dan langsung mengembalikan respons, misalnya
   mengalihkan ke halaman login.
3. Dapat dijalankan berantai sehingga beberapa pemeriksaan dilakukan berurutan.
4. Dapat diberi nama pendek (alias) agar dapat dipanggil pada definisi rute.

b. Middleware autentikasi bawaan Laravel

Laravel menyediakan beberapa middleware autentikasi yang siap dipakai:

1. `auth` memastikan permintaan berasal dari pengguna yang sudah login. Pengguna
   yang belum login dialihkan ke halaman login.
2. `guest` memastikan pengguna belum login. Dipasang pada halaman login dan
   registrasi agar pengguna yang sudah masuk tidak membukanya lagi.
3. `verified` memastikan alamat email pengguna sudah diverifikasi.
4. `password.confirm` meminta pengguna memasukkan ulang kata sandi sebelum
   membuka area sensitif.

Middleware `auth` dan `guest` bekerja sebagai pasangan: yang satu menutup
halaman untuk pengguna anonim, yang lain menutup halaman untuk pengguna yang
sudah masuk. Keduanya membaca keadaan yang sama, yaitu sesi, tetapi menuntut
keadaan yang berlawanan.

c. Tiga cara memasang middleware pada rute

Cara pertama adalah menempelkan middleware pada satu rute.

```php
Route::get('/laporan/stok', [BarangController::class, 'laporanStok'])
    ->middleware('auth');
```

Cara kedua adalah membungkus sekelompok rute. Cara ini yang dipakai pada modul
ini karena seluruh halaman data memang harus terlindungi.

```php
Route::middleware('auth')->group(function () {
    Route::get('/barang', [BarangController::class, 'index']);
    Route::get('/kategori', [KategoriController::class, 'index']);
});
```

Cara ketiga adalah memasang middleware dari dalam controller melalui method
`__construct()`. Cara ini berguna bila satu controller memuat aksi publik dan
aksi privat sekaligus, tetapi membuat pemeriksaan tersembunyi dari berkas rute
sehingga lebih sulit ditelusuri. Untuk proyek ini, cara kedua dipilih agar
seluruh aturan akses terbaca di satu tempat.

d. Menerapkan proteksi pada proyek

Berkas `routes/web.php` proyek disusun ulang menjadi tiga bagian: rute publik,
rute untuk pengguna yang sudah login, dan rute khusus admin. Perhatikan bahwa
rute `/barang/sampah` didaftarkan sebelum `/barang/{barang}`.

```php
Route::get('/', function () {
    return view('beranda', [ /* ringkasan angka */ ]);
})->name('beranda');

Route::get('/halo', [HaloController::class, 'index']);

Route::middleware('auth')->group(function () {
    Route::get('/dashboard', [DashboardController::class, 'index'])->name('dashboard');

    Route::get('/barang', [BarangController::class, 'index']);
    Route::get('/barang/create', [BarangController::class, 'create']);
    Route::post('/barang', [BarangController::class, 'store']);
    Route::get('/laporan/stok', [BarangController::class, 'laporanStok']);

    Route::get('/kategori', [KategoriController::class, 'index']);

    Route::middleware('admin')->group(function () {
        Route::get('/barang/sampah', [BarangController::class, 'sampah']);
        Route::post('/barang/{id}/pulihkan', [BarangController::class, 'pulihkan'])->whereNumber('id');
    });

    Route::get('/barang/{barang}', [BarangController::class, 'show']);
    Route::get('/barang/{barang}/edit', [BarangController::class, 'edit']);
    Route::put('/barang/{barang}', [BarangController::class, 'update']);
    Route::delete('/barang/{barang}', [BarangController::class, 'destroy']);

    Route::get('/profile', [ProfileController::class, 'edit'])->name('profile.edit');
    Route::patch('/profile', [ProfileController::class, 'update'])->name('profile.update');
    Route::delete('/profile', [ProfileController::class, 'destroy'])->name('profile.destroy');
});

require __DIR__.'/auth.php';
```

Urutan pendaftaran rute berpengaruh. Laravel mencocokkan alamat dari rute yang
didaftarkan lebih dulu, sehingga `/barang/sampah` harus berada di atas
`/barang/{barang}`. Bila urutannya terbalik, kata "sampah" akan dibaca sebagai
nilai parameter `{barang}` dan halaman sampah tidak pernah tercapai.

Untuk memastikan middleware benar-benar menempel pada rute yang tepat, jalankan
perintah berikut dan periksa kolom Middleware.

```text
php artisan route:list -v
```

[GAMBAR 5.13 — Tangkapan layar terminal berisi keluaran perintah php artisan
route:list -v yang memperlihatkan kolom Middleware untuk rute dashboard, barang,
sampah, dan logout.]
Gambar 5.13 Proteksi Sistem Menggunakan Middleware auth

e. Middleware otorisasi berbasis peran

Middleware `auth` berhenti pada pertanyaan "sudah login atau belum". Pertanyaan
berikutnya, yaitu "boleh atau tidak", memerlukan middleware tersendiri. Pada
proyek ini dibuat middleware `EnsureUserIsAdmin` yang memeriksa kolom is_admin.

```php
<?php

namespace App\Http\Middleware;

use Closure;
use Illuminate\Http\Request;
use Symfony\Component\HttpFoundation\Response;

class EnsureUserIsAdmin
{
    public function handle(Request $request, Closure $next): Response
    {
        if (! $request->user() || ! $request->user()->is_admin) {
            abort(403, 'Halaman ini hanya dapat dibuka oleh pengguna berperan admin.');
        }

        return $next($request);
    }
}
```

Middleware itu belum dapat dipanggil dengan nama pendek sebelum didaftarkan
sebagai alias. Sejak Laravel 11, pendaftaran dilakukan pada berkas
`bootstrap/app.php`, bukan lagi pada `app/Http/Kernel.php`.

```php
->withMiddleware(function (Middleware $middleware): void {
    $middleware->alias([
        'admin' => \App\Http\Middleware\EnsureUserIsAdmin::class,
    ]);
})
```

[GAMBAR 5.14 — Panel editor kode yang menampilkan berkas middleware
EnsureUserIsAdmin beserta potongan pendaftaran alias pada bootstrap/app.php.]
Gambar 5.14 Proteksi Sistem Menggunakan Middleware auth

f. Kode status yang tepat

Middleware `auth` dan middleware peran menolak dengan cara yang berbeda, dan
perbedaan itu disengaja:

| Keadaan pengguna | Penolakan | Alasan |
| Belum login | 302 ke halaman login | Pengguna belum dikenal, jadi diminta mengenalkan diri |
| Sudah login, bukan admin | 403 Forbidden | Pengguna sudah dikenal, tetapi tidak berhak |
| Sudah login, bukan admin (rute auth saja) | 200 | Rute memang tidak dibatasi peran |

Membedakan keduanya membuat perilaku aplikasi dapat diprediksi: pengguna yang
belum login selalu dibawa ke halaman login, sedangkan pengguna yang sudah login tetap
berada di halaman yang sama ketika ditolak, cukup diberi tahu bahwa ia tidak
berhak.

g. Membuktikan penolakan terjadi di sisi server

Bukti pertama adalah tanggapan server ketika akun berperan staf membuka halaman
khusus admin. Halaman yang tampil bukan halaman login, melainkan halaman 403,
karena middleware `auth` sudah lolos dan middleware `admin` yang menolak.

[GAMBAR 5.15 — Tangkapan layar halaman 403 yang tampil ketika akun berperan staf
membuka alamat /barang/sampah.]
Gambar 5.15 Proteksi Sistem Menggunakan Middleware auth

Bukti kedua adalah tampilan dashboard akun staf. Menu Sampah tidak dirender sama
sekali karena kondisi `@if (auth()->user()->is_admin)` tidak terpenuhi. Namun
menghilangnya menu itu bukan alasan halaman aman. Keamanannya datang dari
middleware, sedangkan penyembunyian menu hanya mencegah kekeliruan bagi pengguna.

[GAMBAR 5.16 — Tangkapan layar dashboard akun berperan staf yang tidak memuat
menu Sampah, dengan keterangan bahwa menu itu hanya tersedia untuk admin.]
Gambar 5.16 Proteksi Sistem Menggunakan Middleware auth

h. Kesalahan yang sering terjadi

1. Menyembunyikan menu lalu menganggap halaman sudah aman. Alamat tetap dapat
   diketik langsung, sehingga middleware tetap wajib dipasang.
2. Memasang middleware pada rute yang salah karena rute berparameter didaftarkan
   lebih dulu, seperti kasus `/barang/sampah` di atas.
3. Memakai `abort(401)` untuk pengguna yang sudah login tetapi tidak berhak.
   Kode 401 berarti belum terautentikasi, sedangkan keadaan itu seharusnya 403.
4. Lupa mendaftarkan alias middleware sehingga muncul galat bahwa middleware
   `admin` tidak ditemukan.

================================================================================
1.4.6  Perancangan Dashboard Sederhana Pasca-Login
================================================================================

a. Peran dashboard dalam alur aplikasi

Dashboard adalah halaman pertama yang dilihat pengguna setelah login berhasil.
Fungsinya bukan sekadar halaman sambutan, melainkan pusat kendali: menampilkan
ringkasan keadaan data, menyediakan jalan menuju fitur lain, dan menegaskan
identitas pengguna yang sedang aktif. Karena itulah dashboard selalu berada di
dalam middleware `auth`, dan rute bernama `dashboard` menjadi tujuan pengalihan
bawaan setelah login maupun registrasi.

b. Prinsip perancangan yang dipakai

Empat prinsip berikut menentukan bentuk dashboard pada modul ini:

1. Ringkas. Hanya angka yang benar-benar dipakai untuk mengambil keputusan yang
   ditampilkan, yaitu jumlah barang, total stok, nilai persediaan, dan jumlah
   barang yang stoknya menipis.
2. Berasal dari data nyata. Seluruh angka dihitung dari tabel barang dan kategori
   yang sudah ada sejak Modul 3, bukan dari data contoh yang ditulis di dalam
   tampilan.
3. Konsisten dengan halaman lain. Dashboard memakai layout yang sama dengan
   halaman barang dan kategori sehingga navigasi tidak berubah bentuk.
4. Menyesuaikan peran. Bagian khusus admin hanya dirender untuk pengguna
   berperan admin, sedangkan pengguna berperan staf menerima keterangan
   pengganti.

c. Menyiapkan data di controller

Perhitungan angka dilakukan di controller, bukan di dalam tampilan. Tujuannya
agar tampilan tetap berisi penyajian, sedangkan logika pengambilan data berada di
tempat yang dapat diuji.

```php
<?php

namespace App\Http\Controllers;

use App\Models\Barang;
use App\Models\Kategori;
use Illuminate\Http\Request;
use Illuminate\View\View;

class DashboardController extends Controller
{
    public function index(Request $request): View
    {
        $batasStokMenipis = 10;

        $jumlahBarang = Barang::count();
        $jumlahKategori = Kategori::count();
        $totalStok = (int) Barang::sum('stok');
        $nilaiPersediaan = (float) Barang::selectRaw('COALESCE(SUM(stok * harga), 0) as n')->value('n');

        $barangTerbaru = Barang::with('kategori')
            ->latest('id')
            ->take(5)
            ->get();

        $stokMenipis = Barang::with('kategori')
            ->where('stok', '<=', $batasStokMenipis)
            ->orderBy('stok')
            ->take(5)
            ->get();

        $jumlahStokMenipis = Barang::where('stok', '<=', $batasStokMenipis)->count();
        $jumlahSampah = Barang::onlyTrashed()->count();

        return view('dashboard', [
            'pengguna' => $request->user(),
            'jumlahBarang' => $jumlahBarang,
            'jumlahKategori' => $jumlahKategori,
            'totalStok' => $totalStok,
            'nilaiPersediaan' => $nilaiPersediaan,
            'jumlahStokMenipis' => $jumlahStokMenipis,
            'jumlahSampah' => $jumlahSampah,
            'batasStokMenipis' => $batasStokMenipis,
            'barangTerbaru' => $barangTerbaru,
            'stokMenipis' => $stokMenipis,
        ]);
    }
}
```

Beberapa keputusan pada potongan di atas perlu dijelaskan:

1. `Barang::count()` dan `Barang::sum('stok')` memakai metode Eloquent sehingga
   tidak ada SQL mentah yang ditulis tangan.
2. `selectRaw('COALESCE(SUM(stok * harga), 0) as n')` dipakai untuk menghitung
   nilai persediaan, yaitu perkalian dua kolom. `COALESCE` mencegah hasil kosong
   ketika tabel belum berisi data, sehingga tampilan tidak perlu menangani nilai
   null.
3. `with('kategori')` melakukan eager loading relasi dari Modul 4, sehingga dua
   tabel yang ditampilkan pada dashboard hanya memicu satu kueri tambahan, bukan
   satu kueri per baris.
4. `take(5)` membatasi jumlah baris. Dashboard tidak perlu menampilkan seluruh
   isi tabel. Untuk daftar lengkap sudah ada halaman /barang.
5. `Barang::onlyTrashed()->count()` hanya berfungsi karena model `Barang` memakai
   `SoftDeletes` dari Modul 4, sehingga baris yang dihapus sementara tetap dapat
   dihitung terpisah.

[GAMBAR 5.17 — Panel editor kode yang menampilkan berkas DashboardController
beserta perhitungan jumlah barang, total stok, nilai persediaan, dan daftar
barang dengan stok menipis.]
Gambar 5.17 Perancangan Dashboard Sederhana Pasca-Login

d. Menyusun tampilan dashboard

Breeze menghasilkan berkas `resources/views/dashboard.blade.php` yang memakai
`<x-app-layout>`. Layout itu berbasis komponen dengan `{{ $slot }}`, sedangkan
seluruh halaman proyek sejak Modul 3 memakai layout berbasis `@extends` dan
`@yield('isi')`. Karena Breeze juga menimpa `layouts/app.blade.php`, layout
proyek dipulihkan dengan nama baru, yaitu `layouts/inventaris.blade.php`, dan
sembilan tampilan lama diarahkan ke sana. Dashboard mengikuti layout proyek agar
navigasi dan gaya halaman tetap seragam.

Bagian penting dari tampilan dashboard adalah sebagai berikut.

```blade
@extends('layouts.inventaris')

@section('judul', 'Dashboard')

@section('isi')
    <p class="text-muted mb-0">
        Selamat datang kembali,
        <strong>{{ $pengguna->name }}</strong>
        <span class="badge {{ $pengguna->is_admin ? 'bg-warning text-dark' : 'bg-secondary' }}">
            {{ $pengguna->is_admin ? 'admin' : 'staf' }}
        </span>
    </p>

    <div class="row g-3 mb-4">
        <div class="col-12 col-md-6 col-xl-3">
            <div class="card h-100">
                <div class="card-body">
                    <div class="text-muted small mb-1">Nilai Persediaan</div>
                    <div class="kartu-angka text-dark">
                        Rp {{ number_format($nilaiPersediaan, 0, ',', '.') }}
                    </div>
                    <div class="small text-muted">stok &times; harga</div>
                </div>
            </div>
        </div>
    </div>

    @if ($pengguna->is_admin)
        <a href="{{ url('/barang/sampah') }}" class="btn btn-sm btn-outline-danger">Buka Sampah</a>
    @else
        <div class="alert alert-secondary mt-3 mb-0 small">
            Anda masuk sebagai <strong>staf</strong>. Menu Sampah dan pemulihan data
            hanya tersedia untuk pengguna berperan admin.
        </div>
    @endif
@endsection
```

Tiga hal yang perlu diperhatikan pada tampilan tersebut:

1. `{{ $pengguna->name }}` dan `{{ $pengguna->email }}` diisi dari objek pengguna
   yang sedang login, yang diteruskan controller melalui `$request->user()`.
   Kurung kurawal ganda melakukan escaping sehingga aman terhadap penyisipan
   HTML.
2. `number_format()` memformat angka rupiah dan jumlah stok agar terbaca, tanpa
   mengubah nilainya.
3. `@if ($pengguna->is_admin)` memisahkan tampilan admin dan staf. Bagian ini
   hanya mengatur tampilan. Penolakan akses tetap dikerjakan middleware pada
   sub-bab sebelumnya.

e. Hasil yang tampil

Dashboard akun admin menampilkan empat kartu ringkasan, dua tabel, dan satu area
khusus admin. Angka pada gambar berikut berasal dari basis data proyek, yaitu 19
barang, 438 unit stok, dan nilai persediaan Rp 16.492.000.

[GAMBAR 5.18 — Tangkapan layar dashboard akun admin yang memperlihatkan empat
kartu ringkasan, tabel Barang Terbaru, tabel Perlu Ditambah, dan area admin
beserta tombol Buka Sampah.]
Gambar 5.18 Perancangan Dashboard Sederhana Pasca-Login

f. Kesalahan yang sering terjadi

1. Menghitung angka di dalam tampilan dengan memanggil model langsung dari
   Blade. Cara itu membuat tampilan bergantung pada basis data dan sulit diuji.
2. Melupakan eager loading sehingga halaman memicu puluhan kueri untuk tabel
   yang hanya berisi lima baris.
3. Menampilkan seluruh isi tabel pada dashboard tanpa batas, sehingga halaman
   menjadi panjang dan lambat ketika data bertambah.
4. Menaruh tautan ke halaman khusus admin tanpa memeriksa peran, sehingga
   pengguna berperan staf melihat tombol yang akan menolaknya dengan 403.

================================================================================
1.4.7  Proses Logout dan Pengelolaan Siklus Pengguna
================================================================================

a. Siklus hidup pengguna

Siklus hidup pengguna adalah rangkaian tahapan yang dilalui satu akun sejak
dibuat hingga keluar dari sistem. Pada proyek ini tahapannya sebagai berikut:

1. Registrasi. Akun dibuat dan kata sandi disimpan dalam bentuk hash.
2. Verifikasi email. Tahap opsional, aktif bila model User mengimplementasi
   `MustVerifyEmail`.
3. Login. Kredensial ditukar dengan sebuah sesi terautentikasi.
4. Sesi aktif. Pengguna membuka halaman yang dilindungi middleware `auth`.
5. Konfirmasi kata sandi. Tahap opsional sebelum membuka area sensitif.
6. Logout. Sesi diakhiri dan identitas dilepas dari peramban.
7. Pemulihan kata sandi. Tahap yang dipakai ketika pengguna lupa kata sandi.

Logout menempati posisi penutup, dan justru karena itu paling sering
dikerjakan tidak tuntas. Padahal kesalahan pada tahap ini berdampak
langsung pada keamanan: sesi yang tidak dihapus di server tetap sah meskipun
peramban sudah menutup halaman.

b. Tiga langkah wajib pada proses logout

Logout pada Breeze ditangani method `destroy()` di
`AuthenticatedSessionController`. Isinya tiga baris pemanggilan, dan ketiganya
bekerja untuk tujuan berbeda.

```php
public function destroy(Request $request): RedirectResponse
{
    Auth::guard('web')->logout();

    $request->session()->invalidate();

    $request->session()->regenerateToken();

    return redirect('/');
}
```

[GAMBAR 5.19 — Panel editor kode yang menampilkan method destroy pada
AuthenticatedSessionController beserta tiga langkah logout dan pengalihan ke
halaman utama.]
Gambar 5.19 Proses Logout dan Pengelolaan Siklus Pengguna

Arti tiap langkah:

1. `Auth::guard('web')->logout()` menghapus identitas pengguna dari guard web dan
   sekaligus menghapus cookie "ingat saya" bila ada. Setelah langkah ini,
   `auth()->user()` mengembalikan null.
2. `$request->session()->invalidate()` menghapus seluruh data sesi dan
   menghasilkan ID sesi baru yang kosong. Langkah ini yang membuat ID sesi lama
   tidak dapat dipakai ulang.
3. `$request->session()->regenerateToken()` menerbitkan token CSRF baru, sehingga
   token yang tertanam pada halaman lama tidak lagi diterima.

Akibat bila salah satu dilewatkan: tanpa `logout()`, pengguna masih dikenali
sebagai pengguna yang login. Tanpa `invalidate()`, ID sesi lama tetap sah dan
berpotensi dipakai ulang. Tanpa `regenerateToken()`, token CSRF lama masih
berlaku pada formulir yang sudah terbuka.

c. Membuktikan sesi benar-benar terhapus di server

Proyek ini memakai `SESSION_DRIVER=database`, sehingga setiap sesi tercatat
sebagai satu baris pada tabel sessions. Keadaan tabel itu dapat diperiksa
sebelum dan sesudah logout.

```text
mysql> SELECT id, user_id, ip_address FROM sessions WHERE user_id IS NOT NULL;

mysql> POST /logout  (dari halaman dashboard)

mysql> SELECT id, user_id, ip_address FROM sessions WHERE user_id IS NOT NULL;
```

[GAMBAR 5.20 — Tangkapan layar terminal berisi dua kali kueri ke tabel sessions:
sebelum logout menampilkan satu baris dengan user_id terisi, sesudah logout
kueri yang sama tidak mengembalikan baris apa pun.]
Gambar 5.20 Proses Logout dan Pengelolaan Siklus Pengguna

Hasil itu menunjukkan bahwa logout bekerja di sisi server, bukan hanya di
peramban. Baris sesi milik pengguna hilang, sehingga cookie lama yang masih
tersimpan di peramban tidak lagi dapat dipakai untuk mengakses halaman
terlindungi.

d. Batas kemampuan tombol Back pada peramban

Berkas materi Praklabs menyatakan bahwa setelah logout halaman sebelumnya tidak
dapat dibuka lagi melalui tombol Back. Pernyataan itu perlu diluruskan karena
tidak sepenuhnya tepat, dan pengujian pada modul ini menunjukkan mengapa.

Ketika tombol Back ditekan, peramban dapat menampilkan halaman dashboard dari
cache tampilannya sendiri tanpa mengirim permintaan ke server. Halaman itu
terlihat, tetapi tidak berisi data baru dan tidak dapat dipakai: setiap tautan
atau aksi di dalamnya akan mengirim permintaan yang ditolak middleware `auth`
dengan pengalihan ke halaman login. Yang benar-benar dijamin oleh logout adalah
penolakan di sisi server, bukan pembersihan cache peramban.

Bukti penolakan itu dapat diperiksa langsung dengan permintaan HTTP biasa,
misalnya memakai curl, terhadap halaman yang dilindungi setelah logout.

```text
C:\> curl -s -o NUL -w "%{http_code} %{redirect_url}\n" http://127.0.0.1:8000/dashboard
302 http://127.0.0.1:8000/login
```

Kode 302 dengan tujuan halaman login menunjukkan permintaan ditolak. Inilah
ukuran yang dapat diandalkan, sedangkan tampilan cache pada peramban bukan bukti
bahwa sesi masih berlaku.

[GAMBAR 5.21 — Tangkapan layar halaman utama setelah logout, memperlihatkan
bilah navigasi kembali menampilkan tautan Masuk dan Daftar.]
Gambar 5.21 Proses Logout dan Pengelolaan Siklus Pengguna

e. Fitur ingat saya dan pengelolaan sesi lanjutan

Kotak centang "Ingat saya" pada halaman login mengaktifkan cookie berumur
panjang yang ditandai pada kolom `remember_token` tabel users. Memanggil
`Auth::logout()` menghapus token itu, sehingga cookie tidak dapat dipakai lagi.

Untuk kebutuhan yang lebih ketat, Laravel menyediakan
`Auth::logoutOtherDevices($kata_sandi)` yang mengakhiri sesi pengguna pada
perangkat lain tanpa mengubah kata sandi. Metode itu menuntut middleware
`AuthenticateSession` terdaftar pada grup middleware web. Fitur ini berguna
ketika pengguna mencurigai akunnya dipakai di perangkat lain, dan pada proyek
nyata biasanya disertai halaman daftar sesi aktif.

Masa berlaku sesi diatur pada berkas `.env` melalui `SESSION_LIFETIME` (dalam
menit). Nilai kecil seperti 30 menit cocok untuk aplikasi yang menangani data
keuangan, sedangkan nilai besar mempermudah pengembangan tetapi menambah risiko
bila perangkat dipakai bersama.

f. Kesalahan yang sering terjadi

1. Menghapus cookie di peramban saja tanpa memanggil `invalidate()` di server.
   Sesi tetap sah di penyimpanan server meskipun cookie sudah hilang.
2. Membuat rute logout dengan metode GET sehingga dapat dipicu tautan atau
   gambar dari situs lain.
3. Lupa menyertakan `@csrf` pada formulir logout sehingga permintaan ditolak
   dengan galat 419.
4. Menempatkan rute logout di luar grup `auth`, sehingga pengguna yang belum
   login pun dapat memicunya.
5. Menyimpulkan logout gagal hanya karena tombol Back masih menampilkan halaman
   lama, tanpa memeriksa tanggapan server terhadap permintaan baru.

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

Kedua akun uji dibuat oleh seeder dengan kata sandi yang ditetapkan di dalam
kodenya, sehingga dapat langsung dipakai untuk masuk pada percobaan berikutnya.

```php
$admin = User::updateOrCreate(
    ['email' => 'admin@inventaris.test'],
    ['name' => 'Rani Administrator', 'password' => Hash::make('admin12345')]
);
$admin->forceFill(['is_admin' => true])->save();

$staf = User::updateOrCreate(
    ['email' => 'staf@inventaris.test'],
    ['name' => 'Budi Staf Gudang', 'password' => Hash::make('staf12345')]
);
$staf->forceFill(['is_admin' => false])->save();
```

Jadi akun uji yang dipakai pada seluruh pengujian modul ini adalah
admin@inventaris.test dengan kata sandi admin12345, dan staf@inventaris.test
dengan kata sandi staf12345.

d.  Kolom is_admin sengaja tidak dimasukkan ke `$fillable` agar tidak dapat
    diisi melalui mass assignment. Formulir registrasi mengirim data dari luar aplikasi. Bila is_admin dapat diisi massal, penyerang dapat mendaftar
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
| /barang | auth | Daftar 19 barang, tanpa login dialihkan ke /login |
| /barang/sampah | auth + admin | Halaman sampah untuk admin, akun staf menerima 403 |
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

================================================================================
1.6  TUGAS AKHIR
================================================================================

Kerjakan soal berikut pada proyek inventaris-laravel yang sama. Kumpulkan berkas
jawaban, keluaran terminal, dan tangkapan layar.

Soal 1 — Menilai kecukupan proteksi yang hanya mengatur tampilan

Sebuah kelompok mahasiswa mengamankan halaman /barang/sampah dengan cara
menyembunyikan tautan menu bagi akun berperan staf, tanpa memasang middleware
`admin` pada rutenya. Jelaskan mengapa cara itu belum mengamankan halaman
tersebut, uraikan langkah yang dapat dilakukan pengguna biasa untuk tetap
membukanya, lalu bandingkan akibatnya dengan pemasangan middleware dari sisi
kode tanggapan server dan dari sisi pengalaman pengguna. Jelaskan pula mengapa
penolakan untuk pengguna yang sudah login sebaiknya memakai kode 403 dan bukan
401, serta kaitkan jawaban Anda dengan prinsip bahwa keamanan harus diperiksa di
sisi server. Tulis dalam 300 sampai 400 kata.

Jawaban Soal 1 — Menilai kecukupan proteksi yang hanya mengatur tampilan

Menyembunyikan tautan menu tidak mengamankan halaman, karena yang disembunyikan
hanya jalan pintas menuju halaman itu, bukan halamannya. Tautan pada bilah
navigasi dirender oleh Blade di sisi server, tetapi hasilnya dikirim sebagai
HTML ke peramban pengguna. Pengguna berperan staf tetap dapat mengetik alamat
`http://127.0.0.1:8000/barang/sampah` pada bilah alamat, menyimpan alamat itu
dari sesi sebelumnya, atau membuka riwayat peramban. Bila rute itu tidak
dilindungi middleware, permintaan tersebut diproses seperti permintaan biasa:
controller `BarangController@method sampah` dijalankan, data barang terhapus
dibaca dari basis data, dan halaman lengkap dikembalikan dengan kode 200.

Akibatnya berbeda jauh dibandingkan pemasangan middleware. Dengan middleware
`admin`, permintaan berhenti sebelum mencapai controller. Server menjawab dengan
kode 403 dan halaman penolakan, sehingga tidak ada satu baris data pun yang
dibaca atau dikirim. Pada pengujian modul ini, akun staf menerima kode 403 pada
alamat tersebut, sedangkan akun admin menerima kode 200. Perbedaan kode
tanggapan itu penting karena menjadi bukti bahwa pemeriksaan terjadi di server,
bukan di tampilan.

Dari sisi pengalaman pengguna, kedua cara memang terlihat serupa bagi pengguna
yang menaati alur: menu tidak tampak, sehingga ia tidak pernah membuka halaman
itu. Perbedaannya baru terasa ketika seseorang mencoba membukanya langsung. Pada
cara pertama, halaman terbuka dan data bocor. Pada cara kedua, pengguna menerima
penjelasan bahwa ia tidak berhak. Karena itu praktik yang benar adalah
melakukan keduanya: menyembunyikan menu agar pengguna tidak salah langkah, dan
memasang middleware agar permintaan langsung tetap ditolak.

Kode penolakan yang tepat bergantung pada keadaan pengguna. Kode 401 Unauthorized
berarti permintaan belum disertai bukti identitas yang sah, sehingga tanggapan
yang tepat adalah meminta pengguna login. Kode 403 Forbidden berarti identitas
pengguna sudah diketahui dan sah, tetapi ia tidak memiliki izin. Memakai 401
untuk pengguna yang sudah login akan menyesatkan, karena aplikasi akan
mengarahkannya ke halaman login berulang kali tanpa pernah menjelaskan bahwa
masalahnya adalah peran, bukan status login. Inilah sebabnya middleware `auth`
dan middleware peran dipisahkan: yang pertama menangani identitas, yang kedua
menangani izin.

Soal 2 — Menganalisis risiko pemasangan paket yang menimpa berkas proyek

Pada praktikum ini, `php artisan breeze:install blade` menimpa `routes/web.php`
dan `resources/views/layouts/app.blade.php`. Uraikan mengapa hal itu terjadi,
apa dampaknya bagi pekerjaan Modul 3 dan Modul 4, dan bagaimana prosedur
pemasangan yang aman. Jelaskan pula mengapa dokumentasi paket tidak selalu
menyebutkan berkas yang akan ditimpa, serta apa yang sebaiknya dilakukan sebelum
memasang paket apa pun pada proyek yang sudah berjalan.

Jawaban Soal 2 — Menganalisis risiko pemasangan paket yang menimpa berkas proyek

Perintah `breeze:install` bekerja dengan menyalin berkas contoh ke dalam proyek.
Berkas contoh itu ditulis dengan nama yang sama seperti berkas yang sudah ada,
yaitu `routes/web.php` dan `resources/views/layouts/app.blade.php`, sehingga
proses penyalinan mengganti isi berkas lama tanpa bertanya. Perilaku ini masuk
akal dari sudut pandang paket: Breeze dirancang untuk proyek baru yang belum
memiliki rute dan layout, dan ia perlu memastikan rute dashboard serta layout
autentikasi benar-benar terpasang.

Dampaknya pada proyek ini terlihat langsung. Seluruh rute hasil Modul 3 dan Modul 4, yaitu
rute barang, kategori, laporan stok, sampah, dan pemulihan data, hilang dari
`routes/web.php`. Layout Bootstrap yang dipakai sembilan tampilan juga diganti
layout Tailwind berbasis komponen, sehingga halaman lama yang memakai
`@extends('layouts.app')` dan `@yield('isi')` tidak lagi menemukan bagian yang
dituju. Bila tidak ada cadangan, gejala yang muncul membingungkan: halaman
/barang menghasilkan galat, sedangkan halaman /login justru tampil normal.

Prosedur yang aman terdiri atas empat langkah. Pertama, cadangkan folder app,
routes, resources, database, config, dan bootstrap beserta berkas .env,
composer.json, composer.lock, dan package.json. Kedua, jalankan pemasangan pada
salinan proyek lebih dahulu bila ingin melihat berkas apa saja yang berubah.
Ketiga, setelah pemasangan, bandingkan hasilnya dengan cadangan, lalu gabungkan
kembali rute dan layout lama. Keempat, jalankan pengujian seluruh alamat lama
sebelum melanjutkan pekerjaan baru.

Dokumentasi paket jarang menyebutkan daftar berkas yang ditimpa karena daftar
itu berubah setiap versi dan bergantung pada pilihan stack. Yang didokumentasikan
biasanya hanya perintah pemasangan. Karena itu pemeriksaan berkas hasil
pemasangan menjadi tanggung jawab pemakai paket. Pada proyek yang sudah berjalan,
kebiasaan yang perlu dibangun adalah mencatat keadaan awal, memeriksa perubahan
berkas setelah pemasangan, dan menyimpan pekerjaan dalam sistem kendali versi
seperti Git agar setiap berkas yang tertimpa dapat dipulihkan.

Soal 3 — Memilih penyimpanan sesi untuk aplikasi inventaris

Sistem Inventaris Barang akan dipakai pada tiga komputer gudang yang mengakses
satu server yang sama, dan bagian keuangan meminta kemampuan menampilkan daftar
sesi aktif per pengguna agar dapat mengakhiri sesi di perangkat lain.
Bandingkan pilihan `SESSION_DRIVER` bernilai file, database, dan redis untuk
kebutuhan tersebut, lalu tentukan pilihan yang paling tepat beserta alasannya.
Sertakan penjelasan tentang apa yang hilang bila pilihan itu salah.

Jawaban Soal 3 — Memilih penyimpanan sesi untuk aplikasi inventaris

Driver file menyimpan data sesi sebagai berkas pada `storage/framework/sessions`.
Cara ini paling mudah karena tidak memerlukan persiapan apa pun, dan itulah
sebabnya menjadi nilai bawaan Laravel. Kelemahannya muncul ketika aplikasi
berjalan pada lebih dari satu server: setiap server memiliki folder sendiri,
sehingga sesi yang dibuat di server pertama tidak dikenali server kedua.
Kelemahan lain yang lebih relevan di sini adalah tidak adanya kolom user_id,
sehingga daftar sesi per pengguna tidak dapat ditampilkan tanpa membaca isi
berkas satu per satu.

Driver database menyimpan sesi pada tabel sessions dengan kolom id, user_id,
ip_address, user_agent, payload, dan last_activity. Kolom user_id itulah yang
membuat permintaan bagian keuangan dapat dipenuhi: daftar sesi aktif per
pengguna cukup diambil dengan satu kueri, dan pengakhiran sesi di perangkat lain
dapat dilakukan dengan menghapus baris milik pengguna tersebut atau memanggil
`Auth::logoutOtherDevices()`. Kelebihan lain adalah sesi bertahan meskipun
aplikasi dijalankan ulang, dan isinya dapat diperiksa langsung memakai klien
MySQL seperti pada Gambar 5.20.

Driver redis menyimpan sesi di memori sehingga pembacaan dan penulisan jauh
lebih cepat. Kecepatan itu bermanfaat pada aplikasi dengan lalu lintas tinggi,
tetapi untuk tiga komputer gudang kecepatan bukan kendala utama. Redis juga
menambah satu layanan yang harus dipasang, dijalankan, dan dipantau, serta
datanya dapat hilang bila tidak dikonfigurasi untuk bertahan. Selain itu,
memeriksa isi sesi tidak semudah membuka tabel.

Pilihan yang paling tepat untuk kebutuhan ini adalah database. Alasannya bukan
kecepatan, melainkan kecocokan dengan kebutuhan: pencatatan sesi per pengguna
sudah tersedia sebagai kolom tabel, pemeriksaan dapat dilakukan dengan alat yang
sudah dipakai sepanjang praktikum, dan tidak ada layanan tambahan yang perlu
dipelihara. Bila kelak jumlah pengguna bertambah besar dan pembacaan sesi
menjadi beban, pemindahan ke redis dapat dilakukan hanya dengan mengubah satu
nilai pada berkas .env, karena seluruh kode logout dan autentikasi tidak
bergantung pada driver yang dipakai.

Yang hilang bila pilihan ini salah cukup jelas. Dengan driver file, permintaan
bagian keuangan tidak dapat dipenuhi tanpa pekerjaan tambahan, dan bila proyek
dipindahkan ke beberapa server, pengguna akan terlempar ke halaman login secara
tidak terduga ketika permintaannya sampai ke server yang berbeda.
