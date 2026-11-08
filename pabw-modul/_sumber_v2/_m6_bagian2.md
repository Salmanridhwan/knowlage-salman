

================================================================================
1.4  DASAR TEORI
================================================================================

Sub-bab ini memuat tujuh bagian yang dikerjakan berurutan pada proyek
inventaris-laravel. Bagian 1.4.1 memeriksa titik tolak proyek, bagian 1.4.2
membahas REST dan JSON, bagian 1.4.3 memisahkan rute web dari rute API,
bagian 1.4.4 membuat API resource controller, bagian 1.4.5 menyeragamkan bentuk
response beserta kode statusnya, bagian 1.4.6 menguji endpoint dengan Postman
dan curl, dan bagian 1.4.7 merangkai seluruh operasi CRUD pada satu sumber daya.

Setiap bagian memuat dasar teori singkat, langkah kerja, kutipan berkas yang
benar-benar dipakai proyek, dan bukti keluaran perintah. Kutipan kode diambil
dari berkas proyek apa adanya, bukan contoh terpisah, sehingga mahasiswa dapat
membandingkan langsung dengan berkas di komputernya.

Satu hal yang perlu diketahui sejak awal: seluruh tangkapan layar pada modul ini
diambil setelah modul selesai dikerjakan. Karena itu beberapa gambar sudah
memperlihatkan berkas dan rute yang baru ditambahkan modul ini, misalnya dua
controller di folder Api dan kelas ApiResponse. Keterangan pada setiap gambar
menyebutkan bagian mana yang merupakan tambahan modul ini.


================================================================================
1.4.1  Pemeriksaan Prasyarat dan Lanjutan Proyek dari Modul 5
================================================================================

a. Titik tolak proyek

Proyek inventaris-laravel pada akhir Modul 5 sudah memiliki autentikasi lengkap:
registrasi, login, logout, middleware auth pada halaman data, middleware peran
admin, dan dashboard yang menampilkan ringkasan dari tabel proyek. Basis data
db_inventaris_l13uji berisi 19 baris barang, 3 baris kategori, dan 4 baris
pengguna, dengan total stok 438.

Kebutuhan yang belum terpenuhi terletak di sisi program lain. Aplikasi mobile,
antarmuka JavaScript, atau sistem pihak ketiga tidak dapat memakai halaman HTML
yang dilindungi sesi dan token CSRF. Mereka membutuhkan jalur data terpisah yang
menjawab JSON. Sejak Modul 3, proyek ini memang sudah memiliki routes/api.php,
tetapi isinya belum memadai. Modul ini menyelesaikan jalur tersebut.

Empat hal yang perlu diperiksa sebelum mulai:

1. Versi PHP dan Laravel masih memenuhi kebutuhan Laravel 13.
2. Seluruh migrasi lama masih berstatus berjalan sehingga tidak ada pekerjaan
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
sehingga klien tidak dapat menambah, mengubah, atau menghapus data. Kedua, logika
ditulis sebagai closure di dalam berkas rute, bukan di controller, sehingga tidak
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
| bootstrap/app.php | diubah | menangani galat terpusat agar API selalu menjawab JSON |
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

Sebelum berkas baru dibuat, tidak ada yang perlu dicadangkan. Modul ini tidak
memasang paket pihak ketiga dan tidak menimpa berkas tampilan, sehingga risiko
kehilangan pekerjaan modul sebelumnya jauh lebih kecil dibanding Modul 5. Tetap
disarankan menyalin routes/api.php dan bootstrap/app.php ke folder terpisah
sebelum keduanya diubah, karena isi lamanya dipakai sebagai pembanding pada
laporan jurnal.
