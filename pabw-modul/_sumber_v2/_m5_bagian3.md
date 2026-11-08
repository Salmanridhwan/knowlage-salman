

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
artinya status login disimpan pada sesi; provider users memakai driver eloquent,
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
disimpan dalam bentuk teks biasa; Laravel memakai bcrypt melalui `Hash::make()`.
Kedua, hashing bersifat satu arah sehingga kata sandi asli tidak dapat
dikembalikan, bahkan oleh administrator basis data. Ketiga, pemeriksaan hak
akses harus dilakukan di sisi server; menyembunyikan menu pada tampilan hanya
memindahkan jalan pintas, bukan menutup alamatnya.
