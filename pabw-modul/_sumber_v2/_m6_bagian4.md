

================================================================================
1.4.4  Implementasi API Resource Controller
================================================================================

a. Kedudukan controller pada API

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
server hanya menerima data jadi. Menyediakan method create dan edit akan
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
pengecualian yang berujung pada kode 404.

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
setiap kategori membawa jumlah barang yang memakainya. Kedua, method destroy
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
controller lebih mudah dipahami mahasiswa daripada pesan galat batasan kunci
asing dari basis data.

h. Batas kemampuan controller

Controller pada modul ini memuat validasi dan pemanggilan model secara langsung.
Untuk proyek kecil, susunan itu memadai dan mudah ditelusuri. Pada proyek yang
lebih besar, logika bisnis biasanya dipindahkan ke lapisan service dan aturan
validasi dipindahkan ke kelas FormRequest. Pemindahan itu tidak dilakukan di sini
supaya jumlah berkas yang harus dibaca mahasiswa tetap sedikit. Yang perlu
dipegang, controller tidak boleh memuat kueri basis data yang rumit. Kueri
tersebut tempatnya di model.
