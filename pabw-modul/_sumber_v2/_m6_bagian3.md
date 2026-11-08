

================================================================================
1.4.2  Pengantar Arsitektur REST API dan Format JSON
================================================================================

a. API dan Web API

Application Programming Interface (API) adalah kesepakatan tentang cara dua
perangkat lunak saling meminta dan memberi data. Pemanggil tidak perlu mengetahui
isi internal pemanggil yang lain, cukup bentuk permintaan dan bentuk jawabannya.
Ketika API dijalankan di atas protokol HTTP, sebutannya menjadi Web API. Ketika
Web API mengikuti gaya arsitektur REST, sebutannya menjadi RESTful API.

Pada proyek ini, halaman /barang dan endpoint /api/barang menyajikan data yang
sama. Bedanya, halaman mengembalikan HTML yang sudah tersusun untuk dibaca
manusia, sedangkan endpoint mengembalikan JSON yang akan diolah program lain.

b. Batasan arsitektur REST

REST diperkenalkan Roy Fielding pada tahun 2000 sebagai gaya arsitektur, bukan
protokol. Sebuah sistem disebut RESTful bila memenuhi batasan berikut.

1. Client-server. Antarmuka pengguna dipisahkan dari penyimpanan dan pemrosesan
   data, sehingga keduanya dapat berkembang sendiri-sendiri.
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

c. Sumber daya dan URI

Sumber daya adalah entitas yang dapat diambil atau diubah, misalnya barang,
kategori, atau pengguna. Setiap sumber daya ditunjuk satu URI. Aturannya, URI
memakai kata benda dan aksi dinyatakan oleh metode HTTP.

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

e. Kode status HTTP

Kode status adalah jawaban singkat yang dibaca mesin sebelum isi body dibaca.

| Kelompok | Arti | Kode yang dipakai modul ini |
|---|---|---|
| 2xx | permintaan berhasil | 200 OK, 201 Created |
| 3xx | sumber daya berpindah | tidak dipakai pada API |
| 4xx | kesalahan dari sisi klien | 401, 404, 405, 409, 422 |
| 5xx | kesalahan dari sisi server | 500 |

Kode 409 Conflict dipakai proyek ini ketika kategori yang masih dipakai barang
hendak dihapus. Kode itu tidak muncul pada contoh materi umum, tetapi tepat
secara semantik: permintaan sah, namun bertentangan dengan keadaan data saat
itu.

f. Format JSON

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

Dokumen itu memuat tiga tipe data JSON, yaitu string pada kode_barang, number
pada stok dan harga, serta tidak ada nilai boolean maupun null karena kedua tipe
itu tidak diperlukan tabel barang. Nama kunci memakai huruf kecil dan garis bawah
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

Jawaban itu tetap berbentuk JSON karena penanganan galat terpusat yang dibahas
pada bagian 1.4.5. Tanpa penanganan itu, Laravel akan mengembalikan halaman HTML
berisi daftar metode yang diizinkan, dan klien yang mengharapkan JSON gagal
membaca jawabannya.

g. Penamaan, versi, dan batas penyarangan

Tiga keputusan penamaan diambil pada proyek ini. Pertama, nama sumber daya
memakai bentuk yang sama dengan nama tabel, yaitu `barang` dan `kategori`, bukan
bentuk jamak bahasa Inggris. Alasan praktisnya, nama tabel sudah dipakai sejak
Modul 1 dan seluruh modul berikutnya harus tetap terhubung. Kedua, awalan versi
`/api/v1` belum dipakai karena modul ini masih satu-satunya konsumen. Bila pada
Modul 12 frontend membutuhkan versi berbeda, penambahannya cukup satu pembungkus
`Route::prefix('v1')->group(...)` tanpa mengubah URI yang sudah dipakai. Ketiga,
penyarangan sumber daya dibatasi satu tingkat. Proyek ini tidak memakai URI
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
