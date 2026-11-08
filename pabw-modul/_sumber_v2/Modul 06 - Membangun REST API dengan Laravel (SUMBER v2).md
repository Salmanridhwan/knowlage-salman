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
5. Menangani kesalahan validasi dan kesalahan lain di satu tempat sehingga API selalu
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


================================================================================
1.4  DASAR TEORI
================================================================================

Sub-bab ini memuat tujuh bagian yang dikerjakan berurutan pada proyek
inventaris-laravel. Bagian 1.4.1 memeriksa kondisi proyek di akhir Modul 5, bagian 1.4.2
membahas REST dan JSON, bagian 1.4.3 memisahkan rute web dari rute API,
bagian 1.4.4 membuat API resource controller, bagian 1.4.5 menyeragamkan bentuk
response beserta kode statusnya, bagian 1.4.6 menguji endpoint dengan Postman
dan curl, dan bagian 1.4.7 merangkai seluruh operasi CRUD pada satu sumber daya.

Setiap bagian memuat dasar teori singkat, langkah kerja, kutipan berkas yang
benar-benar dipakai proyek, dan bukti keluaran perintah. Kutipan kode diambil
dari berkas proyek apa adanya, bukan contoh terpisah, sehingga mahasiswa dapat
membandingkan langsung dengan berkas di komputernya.

Beberapa gambar pada modul ini memperlihatkan berkas dan rute yang baru
ditambahkan, misalnya dua controller di folder Api dan kelas ApiResponse.
Keterangan pada setiap gambar
menyebutkan bagian mana yang merupakan tambahan modul ini.


================================================================================
1.4.1  Pemeriksaan Prasyarat dan Lanjutan Proyek dari Modul 5
================================================================================

a. Kondisi proyek di akhir Modul 5

Proyek inventaris-laravel pada akhir Modul 5 sudah memiliki autentikasi lengkap:
registrasi, login, logout, middleware auth pada halaman data, middleware peran
admin, dan dashboard yang menampilkan ringkasan dari tabel proyek. Basis data
db_inventaris_l13uji berisi 19 baris barang, 3 baris kategori, dan 4 baris
pengguna, dengan total stok 438.

Kebutuhan yang belum terpenuhi datang dari program lain. Aplikasi mobile,
antarmuka JavaScript, atau sistem pihak ketiga tidak dapat memakai halaman HTML
yang dilindungi sesi dan token CSRF. Aplikasi semacam itu membutuhkan jalur
data tersendiri yang menjawab JSON. Sejak Modul 3, proyek ini memang sudah
memiliki routes/api.php,
tetapi isinya belum memadai. Modul ini melengkapi jalur tersebut.

Empat hal yang perlu diperiksa sebelum mulai:

1. Versi PHP dan Laravel masih memenuhi kebutuhan Laravel 13.
2. Seluruh migrasi lama sudah dijalankan (berstatus Ran) sehingga tidak ada pekerjaan
   Modul 3 dan Modul 4 yang tertinggal.
3. Isi tabel barang, kategori, dan users masih sama seperti akhir Modul 5.
4. Koleksi Postman atau curl tersedia untuk menguji endpoint.

b. Pemeriksaan versi dan isi basis data

Versi dibaca dari terminal proyek. Isi tabel dihitung dari sisi aplikasi memakai
Tinker supaya yang terbaca adalah data yang benar-benar dilihat Eloquent.

```text
C:\inventaris-laravel> php -v
C:\inventaris-laravel> php artisan --version
C:\inventaris-laravel> php artisan tinker --execute="..."
```

[GAMBAR 6.1 — Tangkapan layar terminal berisi keluaran perintah php -v,
php artisan --version, dan satu perintah Tinker yang menghitung isi tabel barang,
kategori, users, serta total stok.]
Gambar 6.1 Pemeriksaan Prasyarat dan Lanjutan Proyek dari Modul 5

Keluaran itu memperlihatkan PHP 8.3.26 dan Laravel 13.33.0, serta 19 baris
barang, 3 baris kategori, 4 baris pengguna, dan total stok 438. Angka-angka itu
menjadi pembanding pada seluruh pengujian modul ini. Bila jumlah baris berbeda,
periksa kembali pekerjaan Modul 4 dan Modul 5 sebelum melanjutkan, karena
pengujian pada modul ini memakai data yang sama.

c. Rute API warisan Modul 3

Berkas routes/api.php pada akhir Modul 5 masih berisi tiga rute sederhana. Isinya
sebagai berikut.

```php
<?php

use App\Models\Barang;
use App\Models\Kategori;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\Route;

Route::get('/user', function (Request $request) {
    return $request->user();
})->middleware('auth:sanctum');

// Rute API: mengembalikan data barang dalam format JSON (tanpa sesi).
Route::get('/barang', function () {
    return response()->json(Barang::orderBy('kode_barang')->get());
});

// Rute API: data kategori juga dikembalikan sebagai JSON.
Route::get('/kategori', function () {
    return response()->json(Kategori::orderBy('id')->get());
});
```

[GAMBAR 6.2 — Panel editor kode yang menampilkan isi lengkap routes/api.php
sebelum Modul 6, berisi tiga rute closure untuk /user, /barang, dan /kategori.]
Gambar 6.2 Pemeriksaan Prasyarat dan Lanjutan Proyek dari Modul 5

Ada empat kekurangan pada berkas itu. Pertama, hanya operasi baca yang tersedia,
sehingga klien tidak dapat menambah, mengubah, atau menghapus data. Kedua, logika ditulis sebagai closure, yaitu fungsi tanpa nama, di dalam berkas rute, bukan di controller, sehingga tidak
dapat diuji terpisah dan tidak dapat dipakai ulang. Ketiga, seluruh baris
dikirim sekaligus tanpa pagination. Keempat, bentuk response berbeda antar rute:
`/barang` mengembalikan array polos, sedangkan `/user` mengembalikan objek
pengguna, sehingga klien harus menulis penanganan berbeda untuk setiap endpoint.
Keempat kekurangan itu diselesaikan pada modul ini.

d. Berkas yang ditambahkan modul ini

Seluruh penambahan berada di dalam proyek yang sama. Tabel berikut merangkum
berkasnya beserta tugas masing-masing.

| Berkas | Keadaan | Tugas |
|---|---|---|
| routes/api.php | diubah | mendaftarkan dua resource controller memakai apiResource |
| bootstrap/app.php | diubah | menangani kesalahan di satu tempat agar API selalu menjawab JSON |
| app/Support/ApiResponse.php | baru | pembungkus response success dan error |
| app/Http/Controllers/Api/BarangController.php | baru | lima method standar untuk tabel barang |
| app/Http/Controllers/Api/KategoriController.php | baru | lima method standar untuk tabel kategori |
| lang/id/validation.php | baru | pesan validasi berbahasa Indonesia |
| postman/inventaris-barang-modul6.postman_collection.json | baru | koleksi pengujian siap impor |

Satu baris juga ditambahkan pada .env, yaitu `APP_LOCALE=id`, supaya pesan
validasi yang dibaca klien memakai bahasa Indonesia. Penambahan itu dibahas pada
bagian 1.4.5.

[GAMBAR 6.3 — Panel struktur direktori proyek yang memperlihatkan folder Api
berisi BarangController.php dan KategoriController.php, folder Support berisi
ApiResponse.php, folder lang/id berisi validation.php, serta folder postman
berisi berkas koleksi pengujian.]
Gambar 6.3 Pemeriksaan Prasyarat dan Lanjutan Proyek dari Modul 5

Tidak ada berkas lama yang perlu dicadangkan sebelum mulai. Modul ini tidak
memasang paket pihak ketiga dan tidak menimpa berkas tampilan, sehingga risiko
kehilangan pekerjaan modul sebelumnya jauh lebih kecil dibanding Modul 5. Tetap
disarankan menyalin routes/api.php dan bootstrap/app.php ke folder terpisah
sebelum keduanya diubah, karena isi lamanya dipakai sebagai pembanding pada
laporan jurnal.


================================================================================
1.4.2  Pengantar Arsitektur REST API dan Format JSON
================================================================================

a. Pengertian API dan Web API

Application Programming Interface (API) adalah kesepakatan tentang cara dua
perangkat lunak saling meminta dan memberi data. Pihak yang memanggil tidak
perlu mengetahui isi internal pihak yang dipanggil, cukup bentuk permintaan dan
bentuk jawabannya.
Ketika API dijalankan di atas protokol HTTP, sebutannya menjadi Web API. Ketika
Web API mengikuti gaya arsitektur REST, sebutannya menjadi RESTful API.

Pada proyek ini, halaman /barang dan endpoint /api/barang menyajikan data yang
sama. Bedanya, halaman mengembalikan HTML yang sudah tersusun untuk dibaca
manusia, sedangkan endpoint mengembalikan JSON yang akan diolah program lain.

b. Batasan arsitektur REST

REST diperkenalkan Roy Fielding pada tahun 2000 sebagai gaya arsitektur, bukan
protokol. Sebuah sistem disebut RESTful bila memenuhi batasan berikut.

1. Client-server. Antarmuka pengguna dipisahkan dari penyimpanan dan pemrosesan
   data, sehingga keduanya dapat dikembangkan secara terpisah.
2. Stateless. Setiap permintaan memuat seluruh informasi yang dibutuhkan server.
   Server tidak menyimpan status percakapan antar permintaan.
3. Cacheable. Response dapat ditandai boleh atau tidak boleh disimpan sementara
   oleh klien.
4. Uniform interface. Seluruh sumber daya diakses dengan cara yang sama, yaitu
   lewat URI dan metode HTTP standar.
5. Layered system. Klien tidak perlu tahu apakah permintaan melewati lapisan
   keamanan, proksi, atau penyeimbang beban.
6. Code on demand. Server boleh mengirim kode yang dijalankan klien. Batasan ini
   opsional dan tidak dipakai pada proyek ini.

Batasan stateless yang paling terasa pada praktikum ini. Rute API tidak memakai
sesi, sehingga tidak ada cookie yang menyimpan status login. Rute yang
memerlukan identitas memakai token, dan pada proyek ini rute /api/user dilindungi
middleware `auth:sanctum`.

c. Sumber daya dan penamaan URI

Sumber daya adalah entitas yang dapat diambil atau diubah, misalnya barang, kategori, atau pengguna. Setiap sumber daya ditunjuk satu URI (Uniform Resource Identifier), yaitu alamat yang menjadi pengenal sumber daya itu di dalam API. Aturan penamaannya, URI memakai kata benda yang menyebut sumber daya, sedangkan aksi dinyatakan oleh metode HTTP.

| Kurang tepat | Tepat | Alasan |
|---|---|---|
| GET /api/ambilBarang | GET /api/barang | aksi sudah diwakili metode GET |
| POST /api/tambahBarang | POST /api/barang | aksi sudah diwakili metode POST |
| GET /api/hapusBarang/5 | DELETE /api/barang/5 | penghapusan memakai metode DELETE |
| POST /api/ubahBarang/5 | PUT /api/barang/5 | pengubahan memakai PUT atau PATCH |

Penamaan yang dipakai proyek ini mengikuti bentuk jamak, huruf kecil, dan tanda
hubung bila terdiri atas dua kata. Tabel barang memakai endpoint `/api/barang`
dan tabel kategori memakai `/api/kategori`. Keduanya memakai bentuk yang sama
dengan nama tabel agar mahasiswa mudah menghubungkan URI dengan tabelnya.

d. Metode HTTP dan pemetaan CRUD

| Operasi | Metode | URI | Aksi controller |
|---|---|---|---|
| Baca seluruh data | GET | /api/barang | index |
| Baca satu data | GET | /api/barang/{barang} | show |
| Tambah data | POST | /api/barang | store |
| Ubah data | PUT atau PATCH | /api/barang/{barang} | update |
| Hapus data | DELETE | /api/barang/{barang} | destroy |

PUT dan PATCH sama-sama menjalankan method update. Bedanya, PUT mengirim
representasi lengkap sehingga kolom yang tidak disertakan dianggap dikosongkan,
sedangkan PATCH hanya mengirim kolom yang berubah. Pada modul ini aturan validasi
memakai `sometimes`, sehingga kedua metode diperlakukan sama dan kolom yang tidak
dikirim tidak diubah. Perilaku itu diuji pada bagian 1.4.7.

e. Kode status HTTP dan pengelompokannya

Kode status adalah jawaban singkat yang dibaca mesin sebelum isi body dibaca.

| Kelompok | Arti | Kode yang dipakai modul ini |
|---|---|---|
| 2xx | permintaan berhasil | 200 OK, 201 Created |
| 3xx | sumber daya berpindah | tidak dipakai pada API |
| 4xx | kesalahan dari sisi klien | 401, 404, 405, 409, 422 |
| 5xx | kesalahan dari sisi server | 500 |

Kode 409 Conflict dipakai proyek ini ketika kategori yang masih dipakai barang
hendak dihapus. Kode itu jarang dipakai pada contoh sederhana, tetapi tepat
secara semantik: permintaannya sah, hanya bertentangan dengan keadaan data saat
itu.

f. Struktur dan aturan penulisan JSON

JSON adalah format pertukaran data berbasis teks. Ada dua struktur dasar, yaitu
objek di antara kurung kurawal dan array di antara kurung siku. Aturan
sintaksisnya: kunci wajib berupa string bertanda petik ganda, nilai string juga
bertanda petik ganda, antar pasangan dipisahkan koma, koma tidak boleh mendahului
kurung penutup, dan komentar tidak diizinkan.

Contoh berikut adalah body permintaan yang benar-benar dikirim ke endpoint
/api/barang pada pengujian modul ini.

```json
{
  "kode_barang": "BRG-020",
  "nama_barang": "Kertas HVS A4 80 g",
  "id_kategori": 1,
  "stok": 25,
  "satuan": "rim",
  "harga": 52000
}
```

[GAMBAR 6.4 — Panel editor kode yang menampilkan contoh dokumen JSON berisi enam
kunci data barang, dengan kunci bertanda petik ganda dan angka tanpa petik.]
Gambar 6.4 Pengantar Arsitektur REST API dan Format JSON

Dokumen itu memakai dua tipe data JSON, yaitu string pada kode_barang dan
number pada stok serta harga. Tipe boolean dan null tidak dipakai karena tidak
ada kolom yang memerlukannya. Nama kunci memakai huruf kecil dan garis bawah
mengikuti nama kolom tabel, sehingga tidak ada penerjemahan nama antara JSON dan
basis data. Satu gaya penamaan dipakai secara konsisten di seluruh endpoint.

g. Satu pertukaran request dan response

Pertukaran berikut diambil dari permintaan nyata ke proyek, bukan contoh
rekaan. Perintahnya meminta satu barang dengan pengenal 1, dan server menjawab
dengan kode 200 beserta isi barang itu.

```text
C:\inventaris-laravel> curl -s -i -H "Accept: application/json" http://127.0.0.1:8000/api/barang/1
```

[GAMBAR 6.5 — Tangkapan layar terminal berisi baris status HTTP/1.1 200 OK dan
awal isi JSON jawaban untuk satu barang, memuat kunci success, message, dan data.]
Gambar 6.5 Pengantar Arsitektur REST API dan Format JSON

[GAMBAR 6.5b — Lanjutan tangkapan layar yang sama, memperlihatkan sisa objek data
beserta objek kategori di dalamnya.]
Gambar 6.5 Pengantar Arsitektur REST API dan Format JSON

Tiga hal terbaca dari gambar itu. Pertama, baris status berada di atas body dan
menyebut 200 OK. Kedua, header `Content-Type: application/json` menyatakan bentuk
body. Ketiga, body berbentuk objek dengan tiga kunci tetap, yaitu success,
message, dan data. Bentuk tiga kunci itulah yang dibakukan pada bagian 1.4.5.


================================================================================
1.4.3  Konfigurasi Routing dan Desain API Endpoint
================================================================================

a. Dua jalur komunikasi yang dipisahkan

Laravel memisahkan rute untuk peramban dan rute untuk program sejak berkas rute
dibagi menjadi routes/web.php dan routes/api.php. Pemisahan ini bukan sekadar
kerapian folder. Kedua jalur memakai middleware yang berbeda, sehingga perilakunya
berbeda.

| Aspek | routes/web.php | routes/api.php |
|---|---|---|
| Pengguna | peramban dan manusia | aplikasi, skrip, sistem lain |
| Status | menyimpan sesi | stateless, tanpa sesi |
| CSRF | wajib pada POST, PUT, DELETE | tidak dipakai |
| Autentikasi | cookie sesi | token, pada proyek ini Sanctum |
| Bentuk jawaban | HTML dan Blade | JSON |
| Awalan URL | tidak ada | /api |

Konsekuensi praktisnya terlihat pada pengujian Modul 5. Permintaan halaman
/barang tanpa login dijawab 302 ke halaman login karena middleware auth memakai
sesi. Permintaan /api/barang tanpa token tetap dijawab 200 karena rute itu tidak
memakai sesi dan tidak dibatasi middleware auth. Pembatasan pada rute API harus
ditulis eksplisit, dan itulah yang dilakukan pada rute /api/user.

b. Cara Laravel mendaftarkan kedua berkas rute

Pendaftaran dilakukan pada bootstrap/app.php. Berkas proyek memuat pemanggilan
berikut.

```php
return Application::configure(basePath: dirname(__DIR__))
    ->withRouting(
        web: __DIR__.'/../routes/web.php',
        api: __DIR__.'/../routes/api.php',
        commands: __DIR__.'/../routes/console.php',
        health: '/up',
    )
```

Awalan `/api` tidak ditulis di dalam routes/api.php karena Laravel menambahkannya
saat berkas itu didaftarkan. Bila awalan perlu diubah, misalnya menjadi `/layanan`,
kuncinya adalah `apiPrefix: 'layanan'` pada pemanggilan yang sama. Modul ini
memakai awalan bawaan supaya mahasiswa melihat hubungan langsung antara rute di
berkas dan URL yang diuji.

c. Desain endpoint proyek

Sebelas rute didaftarkan pada modul ini, terdiri atas lima rute barang, lima rute
kategori, dan satu rute identitas pemilik token.

| Metode | URI | Aksi | Kegunaan |
|---|---|---|---|
| GET | /api/barang | index | daftar barang, mendukung pencarian dan pagination |
| POST | /api/barang | store | menambah barang baru |
| GET | /api/barang/{barang} | show | detail satu barang |
| PUT, PATCH | /api/barang/{barang} | update | mengubah barang |
| DELETE | /api/barang/{barang} | destroy | menghapus barang secara lunak |
| GET | /api/kategori | index | daftar kategori beserta jumlah barangnya |
| POST | /api/kategori | store | menambah kategori |
| GET | /api/kategori/{kategori} | show | detail satu kategori |
| PUT, PATCH | /api/kategori/{kategori} | update | mengubah kategori |
| DELETE | /api/kategori/{kategori} | destroy | menghapus kategori bila tidak dipakai |
| GET | /api/user | closure | identitas pemilik token |

d. Isi routes/api.php setelah diubah

```php
<?php

use App\Http\Controllers\Api\BarangController;
use App\Http\Controllers\Api\KategoriController;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\Route;

/*
|--------------------------------------------------------------------------
| Rute API Sistem Inventaris Barang (Modul 6)
|--------------------------------------------------------------------------
| Berkas ini khusus melayani klien program, bukan peramban. Semua rute di
| sini otomatis berawalan /api, tanpa session, dan tanpa token CSRF.
| Sejak Modul 6 rute closure dari Modul 3 diganti resource controller.
*/

// Identitas pemilik token. Dilindungi Sanctum, dipakai untuk menguji 401.
Route::get('/user', function (Request $request) {
    return $request->user();
})->middleware('auth:sanctum');

// Lima rute standar CRUD untuk barang.
Route::apiResource('barang', BarangController::class);

// Lima rute standar CRUD untuk kategori.
Route::apiResource('kategori', KategoriController::class);
```

[GAMBAR 6.6 — Panel editor kode yang menampilkan isi lengkap routes/api.php
setelah Modul 6, berisi satu rute user terlindungi dan dua pemanggilan
apiResource.]
Gambar 6.6 Konfigurasi Routing dan Desain API Endpoint

Dua baris `apiResource` menggantikan tiga closure lama. Baris pertama menghasilkan
lima rute untuk barang, baris kedua menghasilkan lima rute untuk kategori. Rute
/user tetap dipertahankan karena dipakai untuk membuktikan perilaku 401 pada
bagian 1.4.5.

e. Verifikasi rute yang terdaftar

Rute yang benar-benar aktif diperiksa lewat Artisan, bukan dengan membaca berkas.

```text
C:\inventaris-laravel> php artisan route:list --path=api
```

[GAMBAR 6.7 — Tangkapan layar terminal berisi keluaran php artisan route:list
--path=api yang memperlihatkan sebelas rute API beserta nama aksi controller dan
nama rutenya.]
Gambar 6.7 Konfigurasi Routing dan Desain API Endpoint

Keluaran itu memperlihatkan sebelas rute. Kolom nama rute memperlihatkan pola
bawaan `barang.index`, `barang.store`, dan seterusnya. Kolom aksi memperlihatkan
controller mana yang menangani. Perhatikan juga bahwa PUT dan PATCH berbagi satu
baris. Laravel mendaftarkan keduanya ke method update yang sama.

f. Metode yang tidak terdaftar

Rute hanya menerima metode yang didaftarkan. Permintaan POST ke alamat yang hanya
melayani GET, PUT, PATCH, dan DELETE ditolak sebelum sampai ke controller.

```text
C:\inventaris-laravel> curl -s -i -X POST -H "Accept: application/json" http://127.0.0.1:8000/api/barang/1
```

[GAMBAR 6.8 — Tangkapan layar terminal berisi baris status HTTP/1.0 405 Method Not
Allowed beserta body JSON berisi success bernilai false dan pesan bahwa metode
HTTP tidak diizinkan.]
Gambar 6.8 Konfigurasi Routing dan Desain API Endpoint

Jawaban itu tetap berbentuk JSON karena penanganan kesalahan di satu tempat yang dibahas
pada bagian 1.4.5. Tanpa penanganan itu, Laravel akan mengembalikan halaman HTML
berisi daftar metode yang diizinkan, dan klien yang mengharapkan JSON gagal
membaca jawabannya.

g. Penamaan, versi, dan sumber daya bersarang

Tiga keputusan penamaan diambil pada proyek ini. Pertama, nama sumber daya
memakai bentuk yang sama dengan nama tabel, yaitu `barang` dan `kategori`, bukan
bentuk jamak bahasa Inggris. Alasan praktisnya, nama tabel sudah dipakai sejak
Modul 1 dan seluruh modul berikutnya harus tetap terhubung. Kedua, awalan versi
`/api/v1` belum dipakai karena modul ini masih satu-satunya konsumen. Bila pada
Modul 12 frontend membutuhkan versi berbeda, penambahannya cukup satu pembungkus
`Route::prefix('v1')->group(...)` tanpa mengubah URI yang sudah dipakai.
Ketiga, sumber daya bersarang dibatasi satu tingkat. Proyek ini tidak memakai
URI
seperti `/api/kategori/1/barang/2`, karena hubungan barang dan kategori sudah
diwakili kolom `id_kategori` dan dapat dibaca lewat objek `kategori` di dalam
response barang.

h. Kesalahan yang perlu dihindari

Kesalahan yang paling sering terjadi adalah menaruh rute API di routes/web.php
supaya tidak perlu menulis awalan `/api`. Cara itu membuat permintaan ikut
melewati middleware web, sehingga wajib membawa token CSRF dan membuka sesi yang
tidak diperlukan. Akibatnya klien program menerima 419 Page Expired, bukan
jawaban data. Kesalahan kedua adalah menulis kata kerja di dalam URI, misalnya
`/api/barang/tambah`. URI seperti itu menyulitkan pemetaan otomatis dan membuat
setiap endpoint memerlukan nama rute sendiri.


================================================================================
1.4.4  Implementasi API Resource Controller
================================================================================

a. Peran controller pada API

Controller menerima permintaan, memanggil model, lalu menyusun jawaban. Resource
controller menyeragamkan nama method mengikuti pola REST, sehingga controller
untuk sumber daya apa pun memiliki susunan yang sama. Pola itu memudahkan
pembacaan kode dan pemetaan rute.

b. Perbedaan web controller dan API controller

| Aspek | Web controller | API controller |
|---|---|---|
| Jumlah method | tujuh | lima |
| Method tambahan | create dan edit | tidak ada |
| Bentuk jawaban | HTML dan Blade | JSON |
| Status dan sesi | memakai sesi dan token CSRF | stateless |
| Data masukan | form HTML | body JSON atau form-data |

Method create dan edit tidak ada pada API controller karena keduanya bertugas
mengembalikan form HTML. Pada API, form disusun oleh aplikasi klien, sedangkan
server hanya menerima data yang sudah tersusun. Menyediakan method create dan edit akan
menghasilkan dua endpoint yang tidak pernah dipanggil.

c. Membuat controller dengan Artisan

Perintah pembuatan controller memakai opsi `--api` agar hanya lima method yang
dihasilkan, ditambah `--model` agar tipe parameter method langsung terhubung ke
model.

```text
C:\inventaris-laravel> php artisan make:controller Api/BarangController --api --model=Barang
C:\inventaris-laravel> php artisan make:controller Api/KategoriController --api --model=Kategori
```

Keluaran perintah pertama sebagai berikut.

```text
INFO Controller [C:\inventaris-laravel\app\Http\Controllers\Api\BarangController.php] created successfully.
```

Berkas yang dihasilkan berisi lima method kosong. Bagian pembukanya sebagai
berikut.

```php
<?php

namespace App\Http\Controllers\Api;

use App\Http\Controllers\Controller;
use App\Models\Barang;
use Illuminate\Http\Request;

class BarangController extends Controller
{
    /**
     * Display a listing of the resource.
     */
    public function index()
    {
        //
    }

    /**
     * Store a newly created resource in storage.
     */
    public function store(Request $request)
    {
        //
    }

    /**
     * Display the specified resource.
     */
    public function show(Barang $barang)
    {
        //
    }
```

Perhatikan dua hal. Pertama, tidak ada method create dan edit. Kedua, karena
opsi `--model` dipakai, parameter method show, update, dan destroy bertipe
`Barang $barang`, bukan `string $id`. Laravel mengenali nama parameter itu
sebagai penanda route model binding, yaitu pencarian baris tabel berdasarkan
nilai segmen URI. Bila data tidak ditemukan, Laravel langsung melempar
pengecualian yang menghasilkan kode 404.

d. Method index: daftar dengan pencarian dan pagination

Method index pada proyek ini menerima dua parameter opsional dari query string,
yaitu `search` dan `per_page`. Nilai `per_page` dibatasi paling kecil 1 dan
paling besar 100 supaya klien tidak dapat meminta seluruh tabel sekaligus.

[GAMBAR 6.9 — Panel editor kode yang menampilkan bagian pembuka berkas
BarangController.php beserta method index yang memuat pencarian, pengurutan, dan
pagination.]
Gambar 6.9 Implementasi API Resource Controller

Kata kunci pencarian diperiksa pada dua kolom, yaitu `nama_barang` dan
`kode_barang`. Pembungkusan `where(function ($q) ...)` diperlukan karena tanpa
tanda kurung, kondisi `orWhere` akan lepas dari kondisi lain bila nanti ada
filter tambahan. Method `paginate()` mengembalikan objek paginator yang memuat
potongan data beserta informasi halaman. Informasi itulah yang dikirim pada kunci
meta.

e. Method store: validasi sebelum menyimpan

Data dari klien tidak boleh langsung disimpan. Method store memvalidasi enam
kolom, lalu menyimpan hasil validasi saja. Pemakaian `$validated` membuat kolom
yang tidak lolos validasi tidak pernah masuk ke basis data.

[GAMBAR 6.9b — Panel editor kode yang menampilkan method store beserta aturan
validasi untuk kode barang, nama barang, kategori, stok, satuan, dan harga.]
Gambar 6.9 Implementasi API Resource Controller

Baris `$barang->refresh()->load('kategori')` perlu dijelaskan. Model Barang pada
proyek ini mematikan penanda waktu otomatis karena tabelnya hanya memiliki kolom
`created_at`, tanpa `updated_at`. Akibatnya, nilai `created_at` diisi oleh basis
data, bukan oleh Eloquent. Tanpa `refresh()`, response 201 tidak memuat kolom
itu. Setelah `refresh()`, seluruh kolom terbaca ulang dari basis data sehingga
bentuk response sama dengan hasil aksi show.

f. Method show, update, dan destroy

Method show hanya mengembalikan satu barang beserta kategorinya. Pencarian baris
dan penanganan data yang tidak ditemukan sudah dikerjakan route model binding,
sehingga isi method menjadi pendek.

[GAMBAR 6.9c — Panel editor kode yang menampilkan method show dan method update
beserta aturan validasi sometimes dan pengecualian id pada aturan unique.]
Gambar 6.9 Implementasi API Resource Controller

Method update memakai dua aturan khusus. Aturan `sometimes` membuat kolom yang
tidak dikirim klien tidak dianggap salah, sehingga PATCH sebagian diperbolehkan.
Aturan `unique:barang,kode_barang,' . $barang->id` mengecualikan baris yang sedang
diubah, sebab tanpa pengecualian itu, menyimpan kode barang yang sama akan
ditolak sebagai duplikat milik dirinya sendiri.

[GAMBAR 6.9d — Panel editor kode yang menampilkan method destroy yang menyimpan
pengenal lebih dulu, menghapus baris secara lunak, lalu mengembalikan pengenal
itu pada response.]
Gambar 6.9 Implementasi API Resource Controller

Method destroy menyimpan nilai `$barang->id` ke variabel lebih dulu karena
setelah `delete()` dijalankan, model masih ada di memori tetapi barisnya sudah
bertanda terhapus. Pengembalian pengenal pada response berguna bagi klien untuk
memperbarui daftar tanpa meminta ulang. Penghapusan pada proyek ini bersifat
lunak karena model Barang memakai trait SoftDeletes sejak Modul 4.

g. Controller kategori dan aturan tambahan

KategoriController memakai pola yang sama dengan lima method standar. Ada dua
perbedaan. Pertama, method index menambahkan `withCount('barang')` sehingga
setiap kategori memuat jumlah barang yang memakainya. Kedua, method destroy
menolak penghapusan bila kategori masih dipakai, dan menjawab dengan kode 409.

```php
public function destroy(Kategori $kategori): JsonResponse
{
    if ($kategori->barang()->exists()) {
        return ApiResponse::error(
            'Kategori masih dipakai oleh barang sehingga tidak dapat dihapus.',
            409
        );
    }

    $id = $kategori->id;
    $kategori->delete();

    return ApiResponse::success(
        ['id' => $id],
        'Kategori berhasil dihapus.'
    );
}
```

Penolakan itu bukan sekadar kehati-hatian. Tabel barang memiliki kolom
`id_kategori` yang wajib terisi, sehingga menghapus kategori yang masih dipakai
akan menyisakan barang dengan kategori yang tidak ada. Pemeriksaan di dalam
controller lebih mudah dipahami mahasiswa daripada pesan kesalahan batasan kunci asing dari basis data.

h. Batas kemampuan controller

Controller pada modul ini memuat validasi dan pemanggilan model secara langsung.
Untuk proyek kecil, susunan itu memadai dan mudah ditelusuri. Pada proyek yang
lebih besar, logika bisnis biasanya dipindahkan ke lapisan service dan aturan
validasi dipindahkan ke kelas FormRequest. Pemindahan itu tidak dilakukan di sini
supaya jumlah berkas yang harus dibaca mahasiswa tetap sedikit. Yang perlu
diingat, controller tidak boleh memuat kueri basis data yang rumit. Kueri
seperti itu tempatnya di model.


================================================================================
1.4.5  Standardisasi API Response dan HTTP Status Codes
================================================================================

a. Alasan bentuk response dibakukan

Klien API menulis satu bagian kode untuk membaca jawaban. Bila setiap endpoint
memakai bentuk berbeda, klien memerlukan penanganan khusus per endpoint, dan
kesalahan pembacaan terjadi justru pada kondisi gagal ketika informasi paling
dibutuhkan. Proyek ini membakukan satu bentuk untuk seluruh endpoint.

b. Komponen bentuk response

| Kunci | Wajib | Isi |
|---|---|---|
| success | ya | true bila permintaan berhasil, false bila gagal |
| message | ya | keterangan singkat untuk dibaca pengembang |
| data | ya | muatan, berupa objek, array, atau null |
| errors | tidak | rincian kesalahan per kolom, hanya pada kegagalan validasi |
| meta | tidak | informasi halaman, hanya pada response berdaftar |

Kunci `data` tetap dikirim walaupun isinya null supaya klien tidak perlu memeriksa
keberadaan kunci sebelum membacanya. Kunci `errors` dan `meta` hanya dikirim saat
relevan agar body tidak memuat bagian kosong yang tidak dipakai.

c. Kelas pembungkus ApiResponse

Supaya bentuk di atas tidak ditulis ulang di setiap method, proyek ini memakai
satu kelas pembungkus, yaitu app/Support/ApiResponse.php.

[GAMBAR 6.11 — Panel editor kode yang menampilkan bagian pembuka kelas
ApiResponse beserta method success yang menyusun kunci success, message, data,
dan meta opsional.]
Gambar 6.11 Standardisasi API Response dan HTTP Status Codes

[GAMBAR 6.11b — Panel editor kode yang menampilkan method success secara lengkap,
termasuk pemeriksaan agar kunci meta hanya ditambahkan ketika berisi data.]
Gambar 6.11 Standardisasi API Response dan HTTP Status Codes

[GAMBAR 6.11c — Panel editor kode yang menampilkan method error yang menyusun
kunci success bernilai false, message, data bernilai null, dan errors.]
Gambar 6.11 Standardisasi API Response dan HTTP Status Codes

Method `success` menerima empat parameter, yaitu data, message, kode status, dan
meta. Nilai bawaannya 200 sehingga pemanggil hanya perlu menyebutkan kode status
ketika berbeda, misalnya 201 pada store. Method `error` selalu mengirim
`data` bernilai null dan menyertakan kunci errors bila rincian kesalahan tersedia.
Dengan susunan itu, mengubah bentuk response cukup dilakukan di satu berkas.

d. Penanganan kesalahan di satu tempat

Laravel melempar validasi yang gagal dan data yang tidak ditemukan sebagai pengecualian (exception). Bila dibiarkan, pengecualian itu dijawab dengan halaman HTML yang
memuat jejak kode. Proyek ini menangkapnya di satu tempat, yaitu bootstrap/app.php.

[GAMBAR 6.12 — Panel editor kode yang menampilkan blok withExceptions pada
bootstrap/app.php, memuat shouldRenderJsonWhen dan penanganan berurutan untuk
ValidationException, AuthenticationException, ModelNotFoundException,
HttpExceptionInterface, dan kesalahan lain.]
Gambar 6.12 Standardisasi API Response dan HTTP Status Codes

Tiga hal perlu diperhatikan dari kutipan itu. Pertama, `shouldRenderJsonWhen`
membuat Laravel memilih jawaban JSON untuk seluruh permintaan ke `api/*`. Kedua,
urutan pemeriksaan penting karena `ValidationException` harus diperiksa sebelum
penanganan umum, sebab kelas itu bukan turunan HttpException. Ketiga, fungsi
penangan mengembalikan null untuk halaman web, sehingga halaman HTML aplikasi
tetap ditangani Laravel seperti biasa dan tidak berubah menjadi JSON.

| Keadaan | Pengecualian | Jawaban |
|---|---|---|
| validasi gagal | ValidationException | 422 dengan rincian errors per kolom |
| tanpa token | AuthenticationException | 401 |
| data tidak ditemukan | ModelNotFoundException | 404 |
| metode atau alamat salah | HttpExceptionInterface | 405 atau 404 sesuai kode aslinya |
| kesalahan tak terduga | Throwable lain | 500 tanpa rincian internal |

e. Kode status untuk setiap kondisi

| Aksi | Kondisi | Kode |
|---|---|---|
| index | berhasil | 200 |
| show | berhasil | 200 |
| show | data tidak ada | 404 |
| store | berhasil dibuat | 201 |
| store | validasi gagal | 422 |
| update | berhasil | 200 |
| update | data tidak ada | 404 |
| destroy | berhasil | 200 |
| destroy | data tidak ada | 404 |
| destroy kategori | masih dipakai barang | 409 |
| rute terlindungi | tanpa token | 401 |
| rute apa pun | salah metode | 405 |

f. Bukti setiap kondisi

Bentuk jawaban untuk daftar data diuji dengan permintaan berikut.

```text
C:\inventaris-laravel> curl -s -i -H "Accept: application/json" "http://127.0.0.1:8000/api/barang?per_page=2"
```

[GAMBAR 6.13 — Tangkapan layar terminal berisi baris status 200 OK dan awal body
JSON berisi kunci success, message, dan permulaan array data.]
Gambar 6.13 Standardisasi API Response dan HTTP Status Codes

[GAMBAR 6.13b — Lanjutan tangkapan layar yang memperlihatkan isi kedua objek
barang beserta objek kategori di dalamnya.]
Gambar 6.13 Standardisasi API Response dan HTTP Status Codes

[GAMBAR 6.13c — Lanjutan tangkapan layar yang memperlihatkan kunci meta berisi
current_page, per_page, total, dan last_page.]
Gambar 6.13 Standardisasi API Response dan HTTP Status Codes

Kunci meta pada gambar terakhir memperlihatkan `total` bernilai 19 dan `per_page`
bernilai 2, sehingga jumlah halaman menjadi 10. Klien dapat memakai angka itu
untuk menyusun tombol halaman tanpa meminta ulang seluruh data.

Penambahan data diuji dengan body JSON yang lengkap. Jawaban yang diharapkan
berkode 201 dan memuat barang yang baru dibuat.

[GAMBAR 6.14 — Tangkapan layar terminal berisi baris status 201 Created dan body
JSON berisi data barang baru, lengkap dengan pengenal, kolom created_at, dan
objek kategori.]
Gambar 6.14 Standardisasi API Response dan HTTP Status Codes

Pengujian kegagalan validasi memakai body yang sengaja salah pada beberapa kolom
sekaligus, yaitu kode barang dan nama barang kosong, kategori bernilai 99 yang
tidak ada, stok bernilai negatif, dan harga berupa teks.

[GAMBAR 6.15 — Tangkapan layar terminal berisi baris status 422 Unprocessable
Content dan body JSON berisi kunci errors dengan pesan untuk kode barang, nama
barang, kategori, stok, dan harga.]
Gambar 6.15 Standardisasi API Response dan HTTP Status Codes

Gambar itu memperlihatkan dua hal. Pertama, kelima kesalahan dilaporkan
sekaligus, bukan satu per satu, sehingga klien dapat menandai seluruh kolom yang
salah. Kedua, pesan yang terbaca berbahasa Indonesia, misalnya "Kolom kode barang
wajib diisi". Pesan bawaan Laravel berbahasa Inggris, sehingga proyek ini
menambahkan `APP_LOCALE=id` pada .env dan berkas lang/id/validation.php yang
memuat aturan yang dipakai proyek. Aturan yang tidak tercantum pada berkas itu
otomatis memakai pesan bawaan, sehingga tidak perlu menyalin seluruh berkas
terjemahan.

Data yang tidak ada diuji dengan pengenal 999.

[GAMBAR 6.16 — Tangkapan layar terminal berisi baris status 404 Not Found dan body
JSON berisi success bernilai false, data bernilai null, serta pesan bahwa sumber
daya tidak ditemukan.]
Gambar 6.16 Standardisasi API Response dan HTTP Status Codes

Yang perlu diperhatikan, kode 404 di sini berasal dari route model binding,
bukan dari pemeriksaan manual di dalam controller. Pesan yang muncul adalah pesan
umum penanganan kesalahan, sedangkan `data` tetap dikirim bernilai null supaya bentuk
response tidak berubah.

Rute terlindungi diuji tanpa menyertakan token.

[GAMBAR 6.17 — Tangkapan layar terminal berisi baris status 401 Unauthorized dan
body JSON berisi pesan bahwa permintaan tidak terautentikasi.]
Gambar 6.17 Standardisasi API Response dan HTTP Status Codes

Penolakan penghapusan kategori diuji pada kategori yang masih dipakai, yaitu
kategori 1 dengan 8 barang.

[GAMBAR 6.18 — Tangkapan layar terminal berisi baris status 409 Conflict dan body
JSON berisi pesan bahwa kategori masih dipakai oleh barang sehingga tidak dapat
dihapus.]
Gambar 6.18 Standardisasi API Response dan HTTP Status Codes

g. Temuan pengujian tentang header Accept

Banyak panduan menyatakan bahwa permintaan tanpa header `Accept:
application/json` akan dijawab dengan pengalihan 302. Pernyataan itu diuji pada
proyek ini, dan hasilnya berbeda untuk rute API. Karena bootstrap/app.php
memaksa jawaban JSON
untuk seluruh alamat `api/*` lewat `shouldRenderJsonWhen`, permintaan POST tanpa
header itu tetap dijawab 422 berisi JSON yang sama.

```text
C:\inventaris-laravel> curl -s -i -X POST -H "Content-Type: application/json" -d "{\"kode_barang\":\"\",\"nama_barang\":\"\"}" http://127.0.0.1:8000/api/barang
```

```text
HTTP/1.1 422 Unprocessable Content
Content-Type: application/json

{"success":false,"message":"Validasi gagal.","data":null,"errors":{"kode_barang":["Kolom kode barang wajib diisi."],"nama_barang":["Kolom nama barang wajib diisi."],"id_kategori":["Kolom kategori wajib diisi."],"harga":["Kolom harga wajib diisi."]}}
```

Kesimpulannya, header Accept tetap perlu dikirim sebagai kebiasaan yang benar,
terutama ketika klien memanggil rute web yang memakai sesi, tetapi pada proyek
ini kebijakan JSON untuk `api/*` sudah menjamin bentuk jawabannya.

h. Praktik yang perlu dihindari

Tiga kebiasaan berikut merusak manfaat standardisasi. Pertama, mengembalikan 200
untuk kegagalan supaya klien tidak menampilkan kesalahan. Kedua, mengirim seluruh
kolom model, termasuk kolom sensitif seperti kata sandi, ke dalam response.
Ketiga, menampilkan pesan pengecualian apa adanya sehingga nama tabel, potongan
kueri, dan lokasi berkas server terbaca klien. Pada proyek ini kolom sensitif
tidak pernah dikirim karena model User tidak dipakai pada endpoint data, dan
kesalahan tak terduga dijawab dengan pesan umum.


================================================================================
1.4.6  Pengujian API Menggunakan Postman
================================================================================

a. Mengapa perlu API client

Peramban hanya mengirim GET ketika alamat diketik pada kolom alamat. Peramban juga
tidak menyediakan cara menyusun body dan header secara bebas. Padahal endpoint
POST, PUT, PATCH, dan DELETE memerlukan body serta header tertentu. Karena itu
pengujian API memakai API client, yaitu program yang menyusun permintaan HTTP
secara terarah. Postman adalah salah satu API client yang paling banyak dipakai.
Insomnia dan curl dapat menggantikannya.

b. Bagian antarmuka Postman yang dipakai

1. Pemilih metode, untuk menentukan GET, POST, PUT, PATCH, atau DELETE.
2. Kolom URL, untuk menuliskan alamat endpoint.
3. Tombol Send, untuk mengirim permintaan.
4. Tab Params, untuk menambahkan query string seperti `per_page` dan `search`.
5. Tab Headers, untuk menambahkan `Accept` dan `Content-Type`.
6. Tab Body, dengan pilihan raw dan format JSON untuk mengirim data.
7. Panel Response, yang menampilkan Body, Cookies, Headers, dan Test Results.
8. Baris status, yang menampilkan kode status, waktu tanggap, dan ukuran respons.

c. Persiapan pengujian

Server pengembangan harus berjalan lebih dulu, karena Postman tidak menjalankan
aplikasi.

```text
C:\inventaris-laravel> php artisan serve
```

Setelah perintah itu, alamat `http://127.0.0.1:8000` siap menerima permintaan.
Postman dibuka, lalu dibuat satu workspace baru bernama Praktikum PABW. Koleksi
pengujian diimpor dari berkas
`postman/inventaris-barang-modul6.postman_collection.json` yang disertakan pada
modul ini.

[GAMBAR 6.19 — Panel editor kode yang menampilkan sebagian isi berkas koleksi
Postman, memuat kunci baseUrl, satu permintaan GET daftar barang, dan satu
permintaan POST tambah barang beserta body JSON-nya.]
Gambar 6.19 Pengujian API Menggunakan Postman

Koleksi itu memuat sebelas permintaan berurutan, mulai dari membaca daftar sampai
menguji penolakan 401. Variabel koleksi `baseUrl` berisi
`http://localhost:8000/api`, sehingga alamat tidak perlu ditulis ulang pada setiap
permintaan. Variabel `idBaru` diisi otomatis oleh permintaan nomor 5 lewat skrip
pengujian.


[GAMBAR 6.19b — Tangkapan layar jendela Postman yang memperlihatkan koleksi
Sistem Inventaris Barang Modul 6, permintaan GET 01 Baca daftar barang dengan
parameter per_page bernilai 3 pada tab Params, dan panel respons berisi kode
200 OK beserta isi JSON.]
Gambar 6.19 Pengujian API Menggunakan Postman

Gambar itu memperlihatkan tiga bagian jendela Postman. Panel kiri berisi koleksi
beserta sebelas permintaan. Panel tengah berisi metode, URL, dan tab Params
dengan `per_page` bernilai 3. Panel bawah berisi kode 200 OK dan isi JSON
jawaban. Angka waktu pada baris status lebih besar daripada pengukuran pada
sub-bab berikutnya karena permintaan itu adalah yang pertama setelah server
dijalankan.

d. Konfigurasi header

Dua header dipakai pada hampir seluruh permintaan. `Accept: application/json`
menyatakan bahwa klien mengharapkan JSON. `Content-Type: application/json`
menyatakan bahwa body yang dikirim berbentuk JSON. Keduanya dapat disimpan pada
tingkat koleksi lewat menu Collection, Edit, Headers, sehingga seluruh permintaan
di dalamnya mewarisi header yang sama.


[GAMBAR 6.19c — Tangkapan layar Postman yang memperlihatkan tab Body dengan
pilihan raw dan format JSON, berisi enam kolom data barang yang akan dikirim.]
Gambar 6.19 Pengujian API Menggunakan Postman

Permintaan POST pada Gambar 6.19c memakai tab Body dengan pilihan raw dan format
JSON. Header `Content-Type: application/json` ditambahkan Postman sendiri ketika
format JSON dipilih, sedangkan header `Accept: application/json` tetap disimpan
pada tingkat koleksi.

e. Simulasi permintaan untuk setiap metode

1. GET daftar. Metode GET, alamat `{{baseUrl}}/barang`, tab Params diisi
   `per_page` bernilai 3.
2. GET dengan pencarian. Metode GET, alamat `{{baseUrl}}/barang`, tab Params diisi
   `search` bernilai plastik.
3. GET satu data. Metode GET, alamat `{{baseUrl}}/barang/1`.
4. POST. Metode POST, alamat `{{baseUrl}}/barang`, tab Body dipilih raw dan JSON,
   lalu diisi enam kolom barang.
5. PATCH. Metode PATCH, alamat `{{baseUrl}}/barang/{{idBaru}}`, body hanya berisi
   `stok`.
6. DELETE. Metode DELETE, alamat `{{baseUrl}}/barang/{{idBaru}}` tanpa body.

Pada langkah 4, tombol Send menghasilkan 201 bila data valid, dan 422 bila data
tidak lolos validasi. Kedua hasil itu diuji pada modul ini, sehingga mahasiswa
melihat sendiri bahwa kode status berubah sesuai isi body, bukan sesuai metode.

f. Membaca response

Panel Response menampilkan body yang sudah ditata, header jawaban, dan hasil
skrip pengujian. Baris status menampilkan kode, waktu tanggap, dan ukuran.
Pembacaan yang benar dimulai dari kode status, lalu kunci `success`, baru kemudian
isi `data`. Urutan itu penting karena body pada kondisi gagal tetap berbentuk
JSON yang sah dan dapat menyesatkan bila dibaca dari isi `data` saja.


[GAMBAR 6.20b — Tangkapan layar Postman yang memperlihatkan kode 201 Created
setelah permintaan POST berhasil, dengan body berisi kunci success, message, dan
data barang yang baru disimpan.]
Gambar 6.20 Pengujian API Menggunakan Postman

Jawaban pada gambar pertama berkode 201 Created dan memuat data yang baru disimpan,
termasuk kolom `created_at` dan objek `kategori`. Keduanya tampil karena method
store memuat ulang baris dari basis data sebelum menyusun jawaban.

[GAMBAR 6.20c — Tangkapan layar Postman yang memperlihatkan kode 422
Unprocessable Entity beserta rincian errors untuk kode barang, nama barang,
kategori, stok, dan harga.]
Gambar 6.20 Pengujian API Menggunakan Postman

Gambar kedua memakai alamat yang sama dengan isi body yang salah. Postman tetap
menampilkan kode 422 dan rincian kesalahan per kolom, sehingga body dapat
diperbaiki tanpa membuka terminal. Perhatikan bahwa isi body yang tampak pada
gambar adalah data uji, bukan data proyek yang sebenarnya.

Skrip pengujian pada koleksi memakai dua bentuk pemeriksaan. Bentuk pertama
memeriksa kode status, misalnya `pm.response.to.have.status(201)`. Bentuk kedua
memeriksa isi body, misalnya `pm.expect(pm.response.json().success).to.eql(true)`.
Hasilnya tampil pada tab Test Results, sehingga satu kali Run Collection
menghasilkan laporan lulus atau gagal untuk seluruh endpoint.

g. Mengukur waktu tanggap

Waktu tanggap dibaca dari baris status Postman. Pada modul ini pengukuran juga
dilakukan dengan curl supaya angkanya dapat dicatat berulang dengan perintah yang
sama.

```text
C:\inventaris-laravel> curl -s -o NUL -w "%{http_code} %{time_total} detik" -H "Accept: application/json" "http://127.0.0.1:8000/api/barang?per_page=3"
```

[GAMBAR 6.20 — Tangkapan layar terminal berisi tiga kali pengukuran waktu tanggap
endpoint daftar barang, seluruhnya berkode 200 dengan waktu antara 0,44 dan 0,52
detik.]
Gambar 6.20 Pengujian API Menggunakan Postman

Angka yang terbaca adalah 0,52 detik, 0,44 detik, dan 0,45 detik. Angka itu wajar
untuk `php artisan serve` yang menjalankan satu proses PHP tanpa penyeimbang
beban. Patokan umum yang dapat dipakai: di bawah 200 milidetik tergolong cepat,
200 sampai 500 milidetik tergolong wajar, dan di atas 1000 milidetik perlu
diperiksa. Angka pada modul ini berada di batas atas rentang wajar, dan sebagian
waktunya terpakai untuk memuat Laravel pada setiap permintaan.

h. Pengujian dengan curl bila Postman tidak tersedia

Seluruh pengujian pada modul ini dapat dikerjakan tanpa Postman. Perintah curl
untuk membaca, menambah, mengubah, dan menghapus data sebagai berikut.

```text
curl -s -i -H "Accept: application/json" "http://127.0.0.1:8000/api/barang?per_page=3"
curl -s -i -X POST -H "Accept: application/json" -H "Content-Type: application/json" -d "{\"kode_barang\":\"BRG-020\",\"nama_barang\":\"Kertas HVS A4 80 g\",\"id_kategori\":1,\"stok\":25,\"satuan\":\"rim\",\"harga\":52000}" http://127.0.0.1:8000/api/barang
curl -s -i -X PATCH -H "Accept: application/json" -H "Content-Type: application/json" -d "{\"stok\":30}" http://127.0.0.1:8000/api/barang/20
curl -s -i -X DELETE -H "Accept: application/json" http://127.0.0.1:8000/api/barang/20
```

Pada Windows, tanda kutip di dalam body perlu ditulis sebagai `\"` seperti contoh
di atas. Bila memakai Command Prompt, seluruh body dapat diapit tanda kutip ganda
dan tanda kutip di dalamnya ditulis dua kali.

i. Kode status yang lazim ditemui saat pengujian

| Kode | Arti pada pengujian |
|---|---|
| 200 | permintaan berhasil, body berisi data |
| 201 | data baru berhasil dibuat |
| 401 | token tidak dikirim atau tidak sah |
| 404 | pengenal data tidak ada, atau alamat salah |
| 405 | metode tidak sesuai dengan rute |
| 409 | permintaan bertentangan dengan keadaan data |
| 422 | data tidak lolos validasi, rincian ada pada kunci errors |
| 500 | kesalahan di sisi server, periksa berkas log |


================================================================================
1.4.7  Praktik Integrasi CRUD melalui REST API
================================================================================

a. Pemetaan operasi ke endpoint

| Operasi | Metode | Endpoint | Aksi |
|---|---|---|---|
| Read daftar | GET | /api/barang | index |
| Read satu | GET | /api/barang/{barang} | show |
| Create | POST | /api/barang | store |
| Update | PUT atau PATCH | /api/barang/{barang} | update |
| Delete | DELETE | /api/barang/{barang} | destroy |

Seluruh operasi bekerja pada tabel yang sudah ada sejak Modul 4. Modul ini tidak
menambah kolom maupun tabel, sehingga tidak ada migrasi yang dijalankan.

b. Tahap baca: daftar dengan pencarian dan pagination

Aksi index menerima kata kunci dan jumlah baris per halaman. Pengujian memakai
kata kunci plastik untuk memastikan filter benar-benar bekerja pada kolom nama.

```text
C:\inventaris-laravel> curl -s -i -H "Accept: application/json" "http://127.0.0.1:8000/api/barang?search=plastik&per_page=5"
```

[GAMBAR 6.21 — Tangkapan layar terminal berisi baris status 200 OK dan awal body
JSON hasil pencarian kata kunci plastik.]
Gambar 6.21 Praktik Integrasi CRUD melalui REST API

[GAMBAR 6.21b — Lanjutan tangkapan layar yang memperlihatkan dua objek barang
hasil pencarian, yaitu Ember Plastik 10 L dan Map Folder Plastik.]
Gambar 6.21 Praktik Integrasi CRUD melalui REST API

[GAMBAR 6.21c — Lanjutan tangkapan layar yang memperlihatkan kunci meta dengan
total bernilai 2 dan last_page bernilai 1.]
Gambar 6.21 Praktik Integrasi CRUD melalui REST API

Hasil itu memperlihatkan filter bekerja: dari 19 baris, hanya dua baris yang
memuat kata plastik. Nilai `total` pada meta juga berubah menjadi 2, bukan 19,
karena paginator menghitung hasil setelah filter diterapkan. Perilaku itu penting
bagi klien, sebab jumlah halaman harus dihitung dari hasil filter, bukan dari
seluruh tabel.

c. Tahap baca: satu data

Aksi show memakai route model binding. Alamat `/api/barang/1` menghasilkan data
barang 1, sedangkan `/api/barang/999` menghasilkan 404 seperti pada Gambar 6.16.
Tidak ada pemeriksaan manual di dalam controller karena Laravel sudah melakukannya
sebelum method dipanggil. Konsekuensinya, method show hanya berisi satu baris
yang mengembalikan response.

d. Tahap tambah data

Body permintaan dikirim dalam bentuk JSON. Validasi memeriksa enam kolom, termasuk
keunikan kode barang dan keberadaan kategori yang dipilih. Jawaban berhasil
berkode 201 seperti pada Gambar 6.14. Bila kode barang sudah dipakai, jawaban
berkode 422 dengan pesan bahwa kode barang sudah dipakai. Bila kategori yang
dipilih tidak ada, pesan yang muncul menyebut kategori tidak ada, bukan pesan
kesalahan dari basis data.

e. Tahap ubah data

Pembaruan diuji dengan PATCH yang hanya mengirim dua kolom, yaitu stok dan harga.
Kolom lain tidak dikirim dan tidak berubah.

```text
C:\inventaris-laravel> curl -s -i -X PUT -H "Accept: application/json" -H "Content-Type: application/json" -d "{\"stok\":30,\"harga\":55000}" http://127.0.0.1:8000/api/barang/20
```

[GAMBAR 6.22 — Tangkapan layar terminal berisi baris status 200 OK dan body JSON
berisi barang yang baru diubah, memperlihatkan stok 30, harga 55000.00, serta
kolom created_at dan deleted_at.]
Gambar 6.22 Praktik Integrasi CRUD melalui REST API

Nilai harga terbaca `"55000.00"` sebagai teks. Itu bukan kesalahan, melainkan
akibat kolom `harga` bertipe decimal di MySQL. Driver basis data mengembalikan
nilai decimal sebagai string untuk menjaga ketepatan angka. Klien yang
memerlukan perhitungan uang sebaiknya mengubahnya ke bilangan dengan bantuan
pustaka desimal, bukan mengubahnya menjadi bilangan pecahan biasa.

Kolom `kode_barang` dan `nama_barang` tetap seperti sebelumnya karena tidak
dikirim. Perilaku itu berasal dari aturan `sometimes` pada method update. Bila
aturan itu diganti menjadi `required`, permintaan yang hanya mengirim stok akan
ditolak 422.

f. Tahap hapus data

Penghapusan diuji dengan metode DELETE, lalu data yang sama dibaca ulang.

```text
C:\inventaris-laravel> curl -s -i -X DELETE -H "Accept: application/json" http://127.0.0.1:8000/api/barang/20
C:\inventaris-laravel> curl -s -i -H "Accept: application/json" http://127.0.0.1:8000/api/barang/20
```

[GAMBAR 6.23 — Tangkapan layar terminal berisi dua permintaan berurutan, yaitu
penghapusan yang dijawab 200 OK dengan pengenal barang, lalu pembacaan ulang yang
dijawab 404 Not Found.]
Gambar 6.23 Praktik Integrasi CRUD melalui REST API

Jawaban pertama berisi kode 200 beserta pengenal barang yang dihapus. Jawaban
kedua berisi 404 karena baris itu sudah bertanda terhapus. Perilaku DELETE pada
modul ini bersifat idempotent dalam arti keadaan akhirnya sama, yaitu data
tidak lagi
tersedia, walaupun permintaan kedua dijawab 404, bukan 200. Pilihan itu diambil
supaya klien mengetahui bahwa data yang hendak dihapus memang sudah tidak ada.

g. Akibat penghapusan lunak pada aturan keunikan

Tabel barang memakai penghapusan lunak, sehingga baris yang dihapus tetap berada
di tabel dengan kolom `deleted_at` terisi. Aturan `unique:barang,kode_barang`
memeriksa seluruh baris, termasuk yang sudah terhapus. Pada pengujian modul ini,
kode barang BRG-020 yang sudah dihapus tidak dapat dipakai lagi dan permintaan
tambah dijawab 422 dengan pesan kode barang sudah dipakai. Untuk memakainya lagi,
baris lama harus dihapus permanen lebih dulu. Perilaku ini perlu diketahui agar
mahasiswa tidak menyimpulkan validasi keunikan rusak.

h. Kesalahan umum pada integrasi CRUD

1. Mempercayai data dari klien dan menyimpannya tanpa validasi.
2. Mengembalikan 200 untuk semua kondisi, termasuk kegagalan.
3. Mengembalikan seluruh isi tabel tanpa pagination.
4. Melewatkan pemeriksaan keberadaan data sebelum mengubah atau menghapus.
5. Menaruh kueri dan logika bisnis yang panjang di dalam controller.
6. Tidak memeriksa hak akses, sehingga pengguna tanpa izin dapat mengubah data.

Poin keenam belum sepenuhnya diselesaikan modul ini. Rute barang dan kategori pada
routes/api.php belum memakai middleware token, sehingga siapa pun yang dapat
mengakses server dapat mengubah data. Pembatasan itu menjadi bahan Tugas Akhir,
dan penyelesaiannya dipelajari pada Modul 10 ketika token JWT dibahas untuk
Node.js.


================================================================================
1.5  LATIHAN JURNAL
================================================================================

Studi kasus: MENYEDIAKAN LAYANAN DATA SISTEM INVENTARIS BARANG

Laporan jurnal berisi langkah kerja beserta bukti keluaran terminal dan tangkapan
layar. Seluruh pekerjaan dilakukan pada proyek inventaris-laravel lanjutan
Modul 5, bukan pada proyek baru. Data pembanding tetap 19 baris barang, 3 baris
kategori, dan 4 baris pengguna.

Tugas 1 — Merancang dan mendaftarkan endpoint

a.  Tuliskan rancangan endpoint untuk barang dan kategori pada laporan, memuat
    metode, URI, aksi controller, dan kode status yang diharapkan.
b.  Buat berkas routes/api.php memakai dua pemanggilan `Route::apiResource`.
c.  Pertahankan rute /user yang dilindungi middleware `auth:sanctum`.
d.  Jalankan `php artisan route:list --path=api` dan catat jumlah rute yang
    terdaftar.

Jawaban Tugas 1 — Merancang dan mendaftarkan endpoint

a.  Rancangan endpoint yang dipakai:

| Metode | URI | Aksi | Kode berhasil |
|---|---|---|---|
| GET | /api/barang | index | 200 |
| POST | /api/barang | store | 201 |
| GET | /api/barang/{barang} | show | 200 |
| PUT, PATCH | /api/barang/{barang} | update | 200 |
| DELETE | /api/barang/{barang} | destroy | 200 |
| GET | /api/kategori | index | 200 |
| POST | /api/kategori | store | 201 |
| GET | /api/kategori/{kategori} | show | 200 |
| PUT, PATCH | /api/kategori/{kategori} | update | 200 |
| DELETE | /api/kategori/{kategori} | destroy | 200 atau 409 |
| GET | /api/user | closure | 200 atau 401 |

b.  Isi routes/api.php setelah diubah memuat dua baris berikut, selain rute user
    yang sudah ada.

```php
Route::apiResource('barang', BarangController::class);
Route::apiResource('kategori', KategoriController::class);
```

c.  Rute /user dipertahankan tanpa perubahan sebagai berikut.

```php
Route::get('/user', function (Request $request) {
    return $request->user();
})->middleware('auth:sanctum');
```

d.  Keluaran pemeriksaan rute:

```text
C:\inventaris-laravel> php artisan route:list --path=api
GET|HEAD  api/barang .......... barang.index › Api\BarangController@index
POST      api/barang .......... barang.store › Api\BarangController@store
GET|HEAD  api/barang/{barang} . barang.show › Api\BarangController@show
PUT|PATCH api/barang/{barang} . barang.update › Api\BarangController@update
DELETE    api/barang/{barang} . barang.destroy › Api\BarangController@destroy
GET|HEAD  api/kategori ........ kategori.index › Api\KategoriController@index
POST      api/kategori ........ kategori.store › Api\KategoriController@store
GET|HEAD  api/kategori/{kategori} kategori.show › Api\KategoriController@show
PUT|PATCH api/kategori/{kategori} kategori.update › Api\KategoriController@update
DELETE    api/kategori/{kategori} kategori.destroy › Api\KategoriController@destroy
GET|HEAD  api/user ............ routes/api.php:18

  Showing [11] routes
```

Jumlahnya sebelas rute, terdiri atas sepuluh rute resource dan satu rute user.
Rincian keluaran lengkap tampak pada Gambar 6.7.

Tugas 2 — Membuat controller API barang dan kategori

a.  Buat kedua controller memakai opsi `--api` dan `--model`.
b.  Lengkapi method index dengan pencarian pada nama barang dan kode barang,
    pengurutan dari data terbaru, serta pagination yang dibatasi 100 baris.
c.  Lengkapi method store dan update dengan validasi enam kolom. Aturan keunikan
    kode barang pada method update wajib mengecualikan id yang sedang diubah.
d.  Uji penambahan data dengan body valid dan body tidak valid, lalu catat kode
    status keduanya.

Jawaban Tugas 2 — Membuat controller API barang dan kategori

a.  Perintah yang dijalankan:

```text
C:\inventaris-laravel> php artisan make:controller Api/BarangController --api --model=Barang
INFO Controller [C:\inventaris-laravel\app\Http\Controllers\Api\BarangController.php] created successfully.

C:\inventaris-laravel> php artisan make:controller Api/KategoriController --api --model=Kategori
INFO Controller [C:\inventaris-laravel\app\Http\Controllers\Api\KategoriController.php] created successfully.
```

b.  Method index yang dipakai:

```php
public function index(Request $request): JsonResponse
{
    $perPage = $request->integer('per_page', 10);
    $perPage = max(1, min($perPage, 100));
    $cari = $request->query('search');

    $barang = Barang::query()
        ->with('kategori')
        ->when($cari, function ($query) use ($cari) {
            $query->where(function ($q) use ($cari) {
                $q->where('nama_barang', 'like', "%{$cari}%")
                    ->orWhere('kode_barang', 'like', "%{$cari}%");
            });
        })
        ->orderByDesc('id')
        ->paginate($perPage);

    return ApiResponse::success(
        $barang->items(),
        'Daftar barang berhasil diambil.',
        200,
        [
            'current_page' => $barang->currentPage(),
            'per_page'     => $barang->perPage(),
            'total'        => $barang->total(),
            'last_page'    => $barang->lastPage(),
        ]
    );
}
```

Pengurutan memakai `orderByDesc('id')`, bukan `latest()`, karena tabel barang
tidak memiliki kolom `updated_at`. Kolom `created_at` dapat bernilai sama pada
beberapa baris hasil impor data, sehingga pengurutan berdasarkan id lebih pasti.

c.  Aturan validasi pada method update:

```php
$validated = $request->validate([
    'kode_barang' => ['sometimes', 'string', 'max:20', 'unique:barang,kode_barang,' . $barang->id],
    'nama_barang' => ['sometimes', 'string', 'max:150'],
    'id_kategori' => ['sometimes', 'integer', 'exists:kategori,id'],
    'stok'        => ['sometimes', 'integer', 'min:0'],
    'satuan'      => ['sometimes', 'string', 'max:20'],
    'harga'       => ['sometimes', 'numeric', 'min:0'],
]);
```

d.  Hasil pengujian penambahan data:

```text
POST /api/barang  body valid
{"success":true,"message":"Barang berhasil ditambahkan.","data":{"id":31,"kode_barang":"BRG-020",...}}
HTTP/1.1 201 Created

POST /api/barang  body tidak valid
{"success":false,"message":"Validasi gagal.","data":null,"errors":{"kode_barang":["Kolom kode barang wajib diisi."],...}}
HTTP/1.1 422 Unprocessable Content
```

Kode statusnya berbeda karena isi body berbeda. Rincian tampak pada Gambar 6.14
dan Gambar 6.15.

Tugas 3 — Menyeragamkan response dan menangani kesalahan

a.  Buat kelas ApiResponse dengan dua method, yaitu `success` dan `error`.
b.  Tambahkan penanganan kesalahan di satu tempat pada bootstrap/app.php memakai
    `withExceptions`, dan pastikan halaman web tidak ikut berubah menjadi JSON.
c.  Uji empat kondisi gagal, yaitu data tidak ditemukan, validasi gagal, tanpa
    token, dan kategori yang masih dipakai.
d.  Jelaskan mengapa urutan pemeriksaan pengecualian memengaruhi hasil.

Jawaban Tugas 3 — Menyeragamkan response dan menangani kesalahan

a.  Bentuk kelas ApiResponse yang dipakai mengirim tiga kunci wajib pada kondisi
    berhasil dan empat kunci pada kondisi gagal.

```php
public static function success(mixed $data = null, string $message = 'Permintaan berhasil diproses.',
                               int $code = 200, array $meta = []): JsonResponse
{
    $body = ['success' => true, 'message' => $message, 'data' => $data];

    if ($meta !== []) {
        $body['meta'] = $meta;
    }

    return response()->json($body, $code);
}
```

b.  Penanganan kesalahan diletakkan pada bootstrap/app.php. Fungsi penangan
    mengembalikan null ketika permintaan bukan dari `api/*` dan tidak mengharapkan
    JSON, sehingga halaman web tetap ditangani Laravel seperti biasa.

```php
$exceptions->render(function (Throwable $e, Request $request) {
    if (! $request->is('api/*') && ! $request->expectsJson()) {
        return null;
    }

    if ($e instanceof ValidationException) {
        return ApiResponse::error('Validasi gagal.', 422, $e->errors());
    }

    if ($e instanceof AuthenticationException) {
        return ApiResponse::error('Tidak terautentikasi. Sertakan token yang sah.', 401);
    }

    if ($e instanceof ModelNotFoundException) {
        return ApiResponse::error('Data tidak ditemukan.', 404);
    }

    if ($e instanceof HttpExceptionInterface) {
        return ApiResponse::error('Permintaan tidak dapat diproses.', $e->getStatusCode());
    }

    return ApiResponse::error('Terjadi kesalahan pada server.', 500);
});
```

Kutipan di atas ditulis ringkas. Berkas asli memetakan pesan per kode status
(403, 404, 405, 429) seperti tampak pada Gambar 6.12, sedangkan kutipan ini hanya
memakai satu pesan umum untuk seluruh turunan HttpException.

c.  Hasil pengujian empat kondisi gagal:

| Kondisi | Permintaan | Kode | Pesan |
|---|---|---|---|
| data tidak ada | GET /api/barang/999 | 404 | Sumber daya tidak ditemukan. |
| validasi gagal | POST /api/barang dengan body salah | 422 | Validasi gagal. |
| tanpa token | GET /api/user | 401 | Tidak terautentikasi. Sertakan token yang sah. |
| kategori dipakai | DELETE /api/kategori/1 | 409 | Kategori masih dipakai oleh barang sehingga tidak dapat dihapus. |

Seluruhnya berbentuk JSON dengan kunci success, message, data, dan errors. Bukti
tampak pada Gambar 6.16 sampai Gambar 6.18.

d.  Urutan pemeriksaan memengaruhi hasil karena `ValidationException` bukan
    turunan HttpException, sehingga penanganan HttpException tidak akan
    menangkapnya. Bila pemeriksaan HttpException diletakkan lebih dulu,
    pengecualian validasi jatuh ke penanganan kesalahan umum dan dijawab 500, bukan
    422. Pemeriksaan AuthenticationException juga harus mendahului penanganan
    umum karena kelas itu membawa kode 401 yang perlu dipertahankan.

Tugas 4 — Menguji endpoint dan mengukur waktu tanggap

a.  Impor koleksi Postman yang disertakan, lalu jalankan seluruh permintaan satu
    per satu.
b.  Catat kode status setiap permintaan ke dalam tabel pengujian.
c.  Ukur waktu tanggap endpoint daftar barang tiga kali, lalu hitung rata-ratanya.
d.  Simpan satu tangkapan layar keluaran yang diharapkan, yaitu daftar kategori
    beserta jumlah barangnya.

Jawaban Tugas 4 — Menguji endpoint dan mengukur waktu tanggap

a.  Koleksi diimpor dari
    `postman/inventaris-barang-modul6.postman_collection.json`. Seluruh
    permintaan berurutan dan tidak memerlukan penulisan alamat manual.

b.  Tabel pengujian:

| No | Metode dan URL | Data | Kode diharapkan | Hasil |
|---|---|---|---|---|
| 1 | GET /api/barang?per_page=3 | tidak ada | 200 | sesuai |
| 2 | GET /api/barang?search=plastik | kata kunci plastik | 200 | sesuai, total 2 |
| 3 | GET /api/barang/1 | tidak ada | 200 | sesuai |
| 4 | GET /api/barang/999 | tidak ada | 404 | sesuai |
| 5 | POST /api/barang | body valid | 201 | sesuai |
| 6 | POST /api/barang | body salah | 422 | sesuai |
| 7 | PUT /api/barang/{id} | stok dan harga | 200 | sesuai |
| 8 | DELETE /api/barang/{id} | tidak ada | 200 | sesuai |
| 9 | GET /api/barang/{id} setelah hapus | tidak ada | 404 | sesuai |
| 10 | GET /api/user tanpa token | tidak ada | 401 | sesuai |
| 11 | POST /api/barang/1 | tidak ada | 405 | sesuai |
| 12 | DELETE /api/kategori/1 | tidak ada | 409 | sesuai |

c.  Hasil pengukuran waktu tanggap endpoint daftar barang:

| Percobaan | Kode | Waktu |
|---|---|---|
| 1 | 200 | 0,52 detik |
| 2 | 200 | 0,44 detik |
| 3 | 200 | 0,45 detik |

Rata-ratanya 0,47 detik. Nilai itu diperoleh dari `php artisan serve` pada mesin
praktikum, bukan dari server produksi, sehingga tidak dapat dipakai sebagai
patokan mutu aplikasi. Yang dapat dibandingkan adalah angka antar percobaan pada
mesin yang sama.

d.  Keluaran yang diharapkan pada tugas ini adalah daftar kategori beserta jumlah
    barang yang memakai setiap kategori.

[GAMBAR 6.24 — Tangkapan layar terminal berisi baris status 200 OK dan body JSON
berisi tiga kategori, masing-masing dengan kunci barang_count bernilai 8, 6, dan
5.]
Gambar 6.24 Menyediakan Layanan Data Sistem Inventaris Barang

[GAMBAR 6.24b — Lanjutan tangkapan layar yang memperlihatkan sisa body JSON
berisi kategori ketiga dan penutup array.]
Gambar 6.24 Menyediakan Layanan Data Sistem Inventaris Barang

Jumlah barang pada ketiga kategori adalah 8, 6, dan 5, sehingga totalnya 19 dan
sesuai dengan jumlah baris tabel barang. Angka itu sekaligus membuktikan bahwa
`withCount('barang')` menghitung relasi dengan benar.


================================================================================
1.6  TUGAS AKHIR
================================================================================

Kerjakan soal berikut secara mandiri dan kumpulkan dalam bentuk laporan singkat.
Jawaban diambil dari keadaan proyek setelah Modul 6 dikerjakan.

Soal 1 — Membandingkan dua cara mengamankan rute API

Rute /api/barang dan /api/kategori pada modul ini belum memakai middleware token,
sehingga siapa pun yang dapat mengakses server dapat membaca bahkan mengubah
data. Ada dua rancangan yang dapat dipilih. Rancangan pertama memasang
middleware
`auth:sanctum` pada seluruh rute resource. Rancangan kedua memasangnya hanya pada
metode tulis, yaitu store, update, dan destroy. Bandingkan kedua rancangan,
tentukan pilihan Anda, dan jelaskan akibatnya pada aplikasi klien.

Jawaban Soal 1 — Membandingkan dua cara mengamankan rute API

Rancangan pertama menutup seluruh operasi, termasuk pembacaan. Klien wajib
mengirim token pada setiap permintaan, dan permintaan tanpa token dijawab 401.
Rancangan kedua membiarkan pembacaan terbuka, sedangkan penulisan ditolak 401
tanpa token.

Pilihan yang lebih tepat untuk proyek ini adalah rancangan kedua, dengan satu
syarat tambahan. Data inventaris mengandung harga dan jumlah stok, sehingga
pembacaan terbuka tetap membocorkan informasi internal. Karena itu pembacaan
sebaiknya dibuka hanya untuk endpoint yang memang dipakai halaman publik, yaitu
ringkasan beranda. Endpoint daftar dan detail tetap ditutup.

Alasannya bersifat teknis dan praktis sekaligus. Token pada proyek ini dikelola
Sanctum dan belum pernah diterbitkan karena belum ada halaman pembuat token.
Menutup seluruh rute tanpa menyediakan cara memperoleh token akan membuat
pengujian mahasiswa berhenti di 401 tanpa jalan keluar. Rancangan kedua
memungkinkan pengujian baca tetap berjalan sambil memperlihatkan perilaku 401 pada
operasi tulis, sehingga materi tetap tersampaikan.

Akibat pada klien perlu dinyatakan dengan jelas. Klien yang hanya membaca tidak
memerlukan token. Klien yang menulis wajib menyimpan token dan mengirimkannya
pada header `Authorization: Bearer <token>`. Bila token kedaluwarsa, klien
menerima 401 dan harus meminta token baru. Rancangan pertama menuntut syarat yang
sama untuk semua permintaan, sehingga lebih sederhana bagi klien, tetapi menutup
pembacaan publik dan menambah satu langkah sebelum pengujian pertama dapat
dilakukan.

Soal 2 — Membandingkan bentuk response berhalaman

Proyek ini mengirim daftar data pada kunci `data` dan informasi halaman pada kunci
`meta`. Laravel menyediakan pilihan lain, yaitu mengirim objek paginator apa
adanya sehingga body berisi kunci `current_page`, `data`, `per_page`, dan `total`
pada satu tingkat. Bandingkan kedua bentuk itu dari sisi klien dan dari sisi
keseragaman, lalu tentukan bentuk yang sebaiknya dipakai pada Modul 12 ketika
frontend mengonsumsi API ini.

Jawaban Soal 2 — Membandingkan bentuk response berhalaman

Bentuk yang dipakai proyek ini menempatkan daftar pada `data` dan informasi
halaman pada `meta`. Kelebihannya, klien hanya perlu satu pola untuk seluruh
endpoint. Endpoint yang tidak berhalaman tetap memakai `data` berisi array atau
objek, dan endpoint berhalaman menambahkan `meta` tanpa mengubah letak `data`.
Kekurangannya, satu lapisan informasi tambahan perlu ditulis dan dirawat sendiri,
yaitu pemetaan current_page, per_page, total, dan last_page dari paginator.

Bentuk paginator apa adanya lebih singkat ditulis di controller karena cukup
mengembalikan objek hasil `paginate()`. Kelemahannya, letak data berpindah. Pada
response berhalaman, daftar berada pada `data.data`, sedangkan pada response satu
objek, data berada pada `data`. Klien harus memeriksa bentuk terlebih dahulu.
Bentuk itu juga membawa kunci lain seperti `first_page_url` dan `links`, yang
jarang dipakai tetapi menambah ukuran body.

Untuk Modul 12, bentuk yang dipakai proyek ini lebih tepat dipertahankan. Frontend
yang mengonsumsi API akan menulis satu fungsi pembaca response untuk seluruh
endpoint. Fungsi itu cukup membaca `success`, `message`, `data`, dan `meta` bila
ada. Dengan bentuk paginator apa adanya, fungsi tersebut harus memiliki cabang
khusus untuk endpoint berhalaman, dan cabang itulah yang biasanya menjadi sumber
kesalahan pada integrasi.

Yang perlu diperbaiki dari bentuk sekarang bukan letak datanya, melainkan
kelengkapan meta. Kunci `meta` sebaiknya selalu ada, walaupun bernilai null, agar
klien tidak perlu memeriksa keberadaan kunci. Pada modul ini `meta` hanya dikirim
ketika berisi data, dan perilaku itu perlu dicatat sebagai keputusan yang dapat
ditinjau ulang.

Soal 3 — Menangani kode barang yang sudah dihapus lunak

Pada pengujian modul ini, kode barang BRG-020 tidak dapat dipakai lagi setelah
barangnya dihapus, karena permintaan tambah dijawab 422 dengan pesan kode barang
sudah dipakai. Jelaskan penyebabnya, lalu usulkan dua cara menanganinya beserta
akibat masing-masing.

Jawaban Soal 3 — Menangani kode barang yang sudah dihapus lunak

Penyebabnya, tabel barang memakai penghapusan lunak. Baris yang dihapus tidak
hilang, melainkan diisi kolom `deleted_at`. Aturan validasi
`unique:barang,kode_barang` menjalankan kueri ke tabel tanpa memandang kolom itu,
sehingga baris bertanda terhapus tetap dihitung sebagai pemakai kode. Eloquent
menyembunyikan baris tersebut dari pembacaan biasa, tetapi validasi tidak memakai
Eloquent, sehingga kedua pandangan itu berbeda.

Cara pertama, baris lama dihapus permanen sebelum kode dipakai lagi. Caranya
dengan `forceDelete()` pada model atau dengan menghapus baris lewat basis data.
Keuntungannya, aturan validasi tidak perlu diubah dan riwayat data tetap bersih
dari baris yatim. Kerugiannya, penghapusan permanen menghilangkan riwayat sehingga
data yang salah terhapus tidak dapat dipulihkan. Cara ini juga tidak dapat
dijalankan pengguna biasa karena membutuhkan akses khusus.

Cara kedua, aturan keunikan dipersempit ke baris yang belum terhapus. Pada Laravel,
hal itu dilakukan dengan menambahkan kondisi pada aturan unique, misalnya
`Rule::unique('barang', 'kode_barang')->whereNull('deleted_at')`. Keuntungannya,
kode barang dapat dipakai ulang tanpa kehilangan riwayat. Kerugiannya, tabel dapat
berisi dua baris dengan kode yang sama, yaitu satu baris aktif dan satu baris
terhapus. Laporan yang menjumlahkan seluruh baris tanpa menyaring `deleted_at`
akan menghitung data ganda.

Pilihan yang lebih aman untuk proyek ini adalah cara kedua dengan satu tambahan,
yaitu memulihkan baris lama alih-alih membuat baris baru ketika kode yang sama
dikirim. Dengan cara itu, satu kode hanya memiliki satu baris pada setiap saat,
riwayat tetap tersimpan, dan laporan tidak menghitung ganda. Konsekuensinya,
method store perlu satu pemeriksaan tambahan sebelum data disimpan.
