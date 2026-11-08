MODUL 6 — MEMBANGUN REST API DENGAN LARAVEL


================================================================================
1.1  TUJUAN
================================================================================

Setelah mengikuti praktikum ini mahasiswa diharapkan dapat:

1. Menjelaskan perbedaan rute web dan rute API pada Laravel beserta akibatnya
   pada sesi, token CSRF, awalan URL, dan format response.
2. Merancang URI endpoint yang berorientasi sumber daya serta memetakan metode
   HTTP ke operasi CRUD.
3. Membuat API resource controller dengan Artisan dan mendaftarkannya memakai
   `Route::apiResource`.
4. Membungkus seluruh response API dalam satu format seragam dan memilih kode
   status HTTP yang sesuai untuk kondisi berhasil maupun gagal.
5. Menangani galat validasi dan galat lain secara terpusat sehingga API selalu
   menjawab JSON, bukan halaman HTML.
6. Menguji endpoint API dengan Postman dan curl, termasuk skenario gagal, lalu
   membaca kode status dan waktu tanggapnya.


================================================================================
1.2  ALAT DAN BAHAN
================================================================================

Hardware   : PC laboratorium.
Software   : Web server lokal XAMPP atau Laragon dengan PHP 8.3 (minimal 8.3.0),
             Composer 2.8 atau lebih baru, Laravel 13, MySQL 8.0,
             Visual Studio Code + ekstensi PHP Intelephense, Postman versi
             desktop 11 atau lebih baru, peramban (Chrome/Firefox/Edge).
Berkas     : Modul 6 Praktikum — Membangun REST API dengan Laravel beserta
             berkas koleksi Postman `inventaris-barang-modul6.postman_collection.json`.

Proyek Lanjutan : inventaris-laravel — Sistem Inventaris Barang versi Laravel,
lanjutan Modul 5. Letakkan di dalam document root web server, misalnya
C:\xampp\htdocs\inventaris-laravel atau C:\laragon\www\inventaris-laravel.

Gunakan kembali proyek dan basis data yang sama seperti Modul 5, yaitu
db_inventaris_l13uji berisi tabel barang (19 baris), kategori (3 baris),
pemasok, barang_pemasok, dan users (4 baris). Modul ini tidak membuat tabel
baru dan tidak memasang paket baru. Yang ditambahkan adalah dua berkas
controller, satu kelas pembungkus response, satu berkas pesan validasi
berbahasa Indonesia, satu berkas koleksi Postman, serta perubahan pada
routes/api.php, bootstrap/app.php, dan baris konfigurasi bahasa pada .env.

Modul ini tidak membutuhkan Node.js maupun npm karena tidak ada berkas
tampilan yang dikompilasi. Postman dipakai untuk menguji endpoint. Apabila
Postman belum tersedia atau pemasangannya dibatasi di laboratorium, seluruh
pengujian pada modul ini dapat dikerjakan dengan curl yang sudah ada di
Windows 10 ke atas. Perintah curl untuk setiap pengujian disertakan.

Sebelum mulai, pastikan proyek Modul 5 masih berjalan: halaman /login terbuka,
halaman /barang menampilkan 19 baris barang dengan total stok 438, dan tabel
users berisi 4 baris. Angka itu dipakai sebagai pembanding pada seluruh
pengujian modul ini.


================================================================================
1.3  LATIHAN TUGAS PENDAHULUAN
================================================================================

Kerjakan sebelum sesi praktikum dan kumpulkan jawabannya kepada asisten
praktikum pada awal sesi.

1.  Sebutkan lima batasan arsitektur REST, lalu jelaskan batasan yang paling
    berpengaruh pada desain API Sistem Inventaris Barang.
2.  Mengapa URI REST ditulis memakai kata benda, bukan kata kerja? Berikan dua
    contoh URI yang kurang tepat untuk proyek ini beserta perbaikannya.
3.  Jelaskan perbedaan metode PUT dan PATCH, lalu tentukan metode yang tepat
    untuk mengubah kolom stok saja.
4.  Apa yang dimaksud idempotent? Sebutkan metode HTTP yang bersifat idempotent
    dan metode yang tidak.
5.  Sebutkan tiga perbedaan rute web dan rute API pada Laravel.
6.  Apa fungsi awalan `api` pada `bootstrap/app.php`, dan mengapa rute di dalam
    routes/api.php tidak perlu menuliskan `/api` lagi?
7.  Mengapa API controller tidak memiliki method create dan edit, sedangkan
    web controller memilikinya?
8.  Apa perbedaan `Route::apiResource` dan `Route::resource` ditinjau dari
    jumlah rute yang dihasilkan?
9.  Sebutkan tiga aturan sintaksis JSON yang paling sering dilanggar pemula.
10. Apa fungsi header `Accept: application/json`, dan apa akibatnya bila header
    itu tidak dikirim saat menguji API Laravel?
11. Jelaskan perbedaan kode status 400, 401, 403, dan 422 beserta contoh kasus
    pada proyek inventaris.
12. Kapan kode status 201 dan 204 dipakai? Mengapa mengembalikan 200 untuk semua
    kondisi dianggap praktik yang keliru?
13. Mengapa validasi wajib dilakukan di sisi server meskipun form di sisi klien
    sudah memiliki validasi?
14. Apa fungsi pagination pada aksi index, dan mengapa endpoint daftar tidak
    dianjurkan mengembalikan seluruh isi tabel sekaligus?
15. Apa yang dimaksud penghapusan lunak (soft delete), dan apa akibatnya pada
    aturan validasi `unique`?


Jawaban Latihan Tugas Pendahuluan

1.  Batasan REST adalah client-server, stateless, cacheable, uniform interface,
    layered system, dan code on demand yang bersifat opsional. Yang paling
    berpengaruh pada proyek ini adalah stateless: setiap permintaan ke
    /api/barang harus membawa seluruh informasi yang dibutuhkan server, tanpa
    mengandalkan sesi. Karena itu autentikasi API memakai token, bukan cookie
    sesi seperti halaman web.
2.  URI menunjuk sumber daya, sedangkan aksi ditentukan oleh metode HTTP.
    Contoh yang kurang tepat adalah `/api/ambilBarang` dan
    `/api/hapusBarang/5`. Perbaikannya menjadi `GET /api/barang` dan
    `DELETE /api/barang/5`.
3.  PUT mengirim representasi lengkap sehingga kolom yang tidak disertakan
    dianggap dikosongkan. PATCH hanya mengirim kolom yang berubah. Untuk
    mengubah stok saja, metodenya PATCH dengan body `{"stok": 30}`. Pada modul
    ini keduanya diterima oleh method update yang sama.
4.  Idempotent berarti pemanggilan berulang menghasilkan keadaan akhir yang
    sama. GET, PUT, PATCH, dan DELETE bersifat idempotent. POST tidak, karena
    dua permintaan yang sama dapat membuat dua baris data.
5.  Pertama, rute web memakai middleware web yang menyimpan sesi dan mewajibkan
    token CSRF, sedangkan rute API tidak memakai keduanya. Kedua, rute web
    mengembalikan HTML, sedangkan rute API mengembalikan JSON. Ketiga, rute API
    otomatis berawalan `/api` dan memiliki pembatasan jumlah permintaan.
6.  Awalan itu diatur oleh kunci `api` dan `apiPrefix` pada pemanggilan
    `withRouting()` di bootstrap/app.php. Laravel menambahkan awalan tersebut
    saat mendaftarkan berkas rute, sehingga `Route::get('/barang')` di
    routes/api.php menjadi `/api/barang`.
7.  Method create dan edit bertugas mengembalikan form HTML untuk diisi
    manusia. Pada API tidak ada form yang dikirim server karena data disusun
    oleh aplikasi klien, sehingga kedua method itu tidak diperlukan.
8.  `Route::apiResource` mendaftarkan lima rute (index, store, show, update,
    destroy). `Route::resource` mendaftarkan tujuh rute karena menambahkan
    create dan edit.
9.  Kunci dan nilai string wajib memakai tanda petik ganda, koma tidak boleh
    berada sebelum kurung penutup, dan komentar tidak diizinkan di dalam
    dokumen JSON.
10. Header itu memberi tahu server bahwa klien mengharapkan JSON. Laravel
    memakainya untuk memilih bentuk jawaban. Tanpa header itu, permintaan yang
    diarahkan ke rute web dapat dijawab dengan pengalihan 302 atau halaman HTML,
    bukan 422 berisi rincian kesalahan.
11. 400 berarti permintaan tidak terbaca atau parameternya cacat, misalnya body
    JSON yang rusak. 401 berarti klien belum terautentikasi, misalnya memanggil
    /api/user tanpa token. 403 berarti klien sudah dikenal tetapi tidak berhak,
    misalnya pengguna berperan staf membuka halaman khusus admin. 422 berarti
    permintaan terbaca tetapi datanya tidak lolos validasi, misalnya harga
    dikirim sebagai teks.
12. 201 dipakai setelah data baru berhasil dibuat, 204 dipakai ketika
    penghapusan berhasil dan tidak ada isi yang perlu dikembalikan. Memakai 200
    untuk semua kondisi menyamarkan kegagalan, sehingga klien dan sistem
    pemantauan tidak dapat membedakan permintaan yang berhasil dari yang gagal.
13. Validasi di sisi klien hanya untuk kenyamanan pengisian. Apa pun yang
    dikirim klien dapat diubah dengan alat seperti Postman atau curl, sehingga
    server tetap harus memeriksa data sebelum menyimpannya.
14. Pagination membatasi jumlah baris yang dikirim pada satu permintaan dan
    menyertakan informasi halaman. Tanpa pagination, tabel yang besar memakan
    memori server dan memperlambat response, sementara klien jarang memerlukan
    seluruh baris sekaligus.
15. Penghapusan lunak mengisi kolom `deleted_at` alih-alih menghapus baris.
    Barisnya tetap ada di tabel, sehingga aturan `unique` masih menganggap
    nilainya terpakai. Pada proyek ini kode barang yang sudah dihapus lunak
    tidak dapat dipakai ulang sebelum barisnya dihapus permanen.
