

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

Tugas 3 — Menyeragamkan response dan menangani galat

a.  Buat kelas ApiResponse dengan dua method, yaitu `success` dan `error`.
b.  Tambahkan penanganan galat terpusat pada bootstrap/app.php memakai
    `withExceptions`, dan pastikan halaman web tidak ikut berubah menjadi JSON.
c.  Uji empat kondisi gagal, yaitu data tidak ditemukan, validasi gagal, tanpa
    token, dan kategori yang masih dipakai.
d.  Jelaskan mengapa urutan pemeriksaan pengecualian memengaruhi hasil.

Jawaban Tugas 3 — Menyeragamkan response dan menangani galat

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

b.  Penanganan galat diletakkan pada bootstrap/app.php. Fungsi penangan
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
    pengecualian validasi jatuh ke penanganan galat umum dan dijawab 500, bukan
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
