

================================================================================
1.4  DASAR TEORI
================================================================================

Sub-bab ini memuat tujuh bagian yang dikerjakan berurutan pada proyek
inventaris-laravel. Bagian 1.4.1 memeriksa titik tolak proyek, bagian 1.4.2
membahas konsep autentikasi dan kedudukan Breeze, bagian 1.4.3 memasang Breeze,
bagian 1.4.4 menelusuri alur registrasi dan login, bagian 1.4.5 memasang
proteksi rute, bagian 1.4.6 merancang dashboard, dan bagian 1.4.7 menutup siklus
pengguna dengan logout.

Setiap bagian memuat dasar teori singkat, langkah kerja, kutipan berkas yang
benar-benar dipakai proyek, dan bukti keluaran perintah. Kutipan kode diambil
dari berkas proyek apa adanya, bukan contoh terpisah, sehingga mahasiswa dapat
membandingkan langsung dengan berkas di komputernya.

Satu hal yang perlu diketahui sejak awal: seluruh tangkapan layar pada modul ini
diambil setelah modul selesai dikerjakan. Karena itu beberapa gambar sudah
memperlihatkan berkas dan kolom yang baru ditambahkan modul ini, misalnya
middleware `EnsureUserIsAdmin`, `DashboardController`, dan kolom is_admin.
Keterangan pada setiap gambar menyebutkan bagian mana yang merupakan tambahan
modul ini.


================================================================================
1.4.1  Pemeriksaan Prasyarat dan Lanjutan Proyek dari Modul 4
================================================================================

a. Titik tolak proyek

Proyek inventaris-laravel pada akhir Modul 4 sudah memiliki pengelolaan data
lengkap: daftar, pencarian, penambahan, pengubahan, penghapusan lunak,
pemulihan data terhapus, relasi antar tabel, validasi form, dan flash message.
Basis data db_inventaris_l13uji berisi 19 baris barang, 3 baris kategori, serta
tabel pemasok dan barang_pemasok hasil relasi banyak ke banyak.

Yang belum ada justru bagian yang paling depan dilihat pengguna: tidak ada
halaman login, tidak ada pembedaan peran, dan tidak ada halaman sambutan setelah
masuk. Siapa pun yang mengetahui alamat aplikasi dapat langsung membuka
/barang, mengubah data, bahkan menghapusnya. Modul ini menutup celah tersebut.

Empat hal yang perlu diperiksa sebelum mulai:

1. Versi PHP, Laravel, Node.js, dan npm memenuhi syarat Breeze.
2. Seluruh migrasi lama masih berstatus berjalan sehingga tidak ada pekerjaan
   Modul 3 dan Modul 4 yang tertinggal.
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
menunjukkan gelombang penjalanan: batch 1 adalah migrasi bawaan Laravel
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

e. Berkas dan direktori yang akan disentuh

Pekerjaan modul ini menyentuh beberapa direktori sekaligus. Struktur berikut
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
