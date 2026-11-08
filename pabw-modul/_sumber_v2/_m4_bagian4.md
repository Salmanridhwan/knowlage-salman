

================================================================================
1.4.6  Jenis & Implementasi Relasi Eloquent
================================================================================

a. Konsep dasar relasi

Relasi menghubungkan satu model dengan model lain berdasarkan kunci asing.
Dengan relasi, data yang tersebar pada beberapa tabel dapat dibaca sebagai
properti objek, tanpa menulis `join` secara manual. Tiga relasi yang dipakai
pada proyek inventaris adalah `hasMany`, `belongsTo`, dan `belongsToMany`.

| Relasi | Arah | Contoh pada proyek |
|---|---|---|
| hasMany | satu ke banyak | satu kategori memiliki banyak barang |
| belongsTo | banyak ke satu | satu barang dimiliki satu kategori |
| belongsToMany | banyak ke banyak | barang dipasok banyak pemasok |

Nama kolom kunci asing pada proyek ini menyimpang dari konvensi Eloquent.
Konvensi Eloquent menurunkan nama kolom dari nama model, misalnya `kategori_id`,
sedangkan tabel warisan Modul 1 memakai `id_kategori`. Karena itu nama kolom
ditulis eksplisit pada argumen method relasi.

b. Relasi hasMany

Relasi `hasMany` dipasang pada model yang menjadi pihak "satu". Pada model
Kategori, satu kategori memiliki banyak barang.

```php
<?php
// app/Models/Kategori.php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Relations\HasMany;

class Kategori extends Model
{
    protected $table = 'kategori';

    public $timestamps = false;

    protected $fillable = ['nama_kategori', 'keterangan'];

    public function barang(): HasMany
    {
        return $this->hasMany(Barang::class, 'id_kategori');
    }
}
```

Argumen kedua `'id_kategori'` adalah nama kolom kunci asing pada tabel `barang`.
Tanpa argumen itu, Eloquent mencari kolom `kategori_id` dan relasi gagal.

c. Relasi belongsTo

Relasi `belongsTo` adalah kebalikan `hasMany` dan dipasang pada model yang
menjadi pihak "banyak". Pada model Barang, satu barang dimiliki satu kategori.

```php
public function kategori(): BelongsTo
{
    return $this->belongsTo(Kategori::class, 'id_kategori');
}
```

d. Relasi belongsToMany dan tabel pivot

Relasi banyak ke banyak memerlukan tabel perantara yang disebut tabel pivot.
Pada proyek inventaris, tabel `barang_pemasok` menyimpan pasangan
`barang_id` dan `pemasok_id` beserta kolom tambahan `harga_beli`.

```php
<?php
// app/Models/Pemasok.php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Relations\BelongsToMany;

class Pemasok extends Model
{
    protected $table = 'pemasok';

    protected $fillable = [
        'kode_pemasok',
        'nama_pemasok',
        'kota',
        'telepon',
    ];

    public function barang(): BelongsToMany
    {
        return $this->belongsToMany(Barang::class, 'barang_pemasok', 'pemasok_id', 'barang_id')
            ->withPivot('harga_beli')
            ->withTimestamps();
    }
}
```

Empat argumen `belongsToMany` berurutan: kelas model tujuan, nama tabel pivot,
nama kolom kunci asing milik model ini, dan nama kolom kunci asing milik model
tujuan. Pemanggilan `withPivot('harga_beli')` membuat kolom tambahan pada tabel
pivot ikut terbaca, dan `withTimestamps()` mengisi `created_at` serta
`updated_at` pada tabel pivot. Kolom pivot diakses lewat properti `pivot`.

```php
foreach ($barang->pemasok as $pemasok) {
    echo $pemasok->nama_pemasok . ' — Rp' . $pemasok->pivot->harga_beli;
}
```

[GAMBAR 4.18 — Tangkapan layar editor kode yang menampilkan isi berkas
Pemasok.php berisi relasi belongsToMany ke model Barang melalui tabel pivot
barang_pemasok]
Gambar 4.18 Jenis & Implementasi Relasi Eloquent

e. Membaca relasi lewat Tinker

Ketiga relasi diuji langsung pada data nyata. `withCount('barang')` menghitung
jumlah barang per kategori tanpa memuat seluruh baris barang, sedangkan akses
properti relasi memuat data yang berelasi.

```
php artisan tinker --execute="dump(App\Models\Kategori::orderBy('id')->withCount('barang')->get(['id','nama_kategori'])->toArray());"
php artisan tinker --execute="dump(App\Models\Barang::find(3)->kategori->nama_kategori);"
php artisan tinker --execute="dump(App\Models\Barang::find(1)->pemasok->map(fn($p) => [$p->nama_pemasok, $p->pivot->harga_beli])->toArray());"
```

Keluaran yang diperoleh: Alat Tulis berisi 9 barang, Elektronik 6 barang, dan
Rumah Tangga 5 barang sehingga jumlahnya 20 baris termasuk barang uji; barang
id 3 termasuk kategori "Elektronik"; dan barang id 1 dipasok oleh dua pemasok,
yaitu PT Sinar Alat Kantor dengan harga beli 48.000 serta CV Sumber Office
Supply dengan harga beli 49.500.

[GAMBAR 4.19 — Tangkapan layar sesi Tinker yang menampilkan jumlah barang per
kategori, kategori dari satu barang, dan daftar pemasok beserta harga beli dari
tabel pivot]
Gambar 4.19 Jenis & Implementasi Relasi Eloquent

f. Relasi one to one

Relasi satu ke satu dipakai ketika satu baris hanya berpasangan dengan satu
baris pada tabel lain. Contohnya satu barang memiliki satu catatan stok opname
terakhir. Pasangan method-nya adalah `hasOne` pada pihak pertama dan `belongsTo`
pada pihak kedua.

```php
// app/Models/Barang.php
public function stokOpname(): HasOne
{
    return $this->hasOne(StokOpname::class, 'barang_id');
}

// app/Models/StokOpname.php
public function barang(): BelongsTo
{
    return $this->belongsTo(Barang::class, 'barang_id');
}
```

Perbedaan `hasOne` dengan `hasMany` hanya pada jumlah baris yang diambil.
`hasOne` menambahkan `LIMIT 1` pada kueri relasi, sedangkan `hasMany`
mengembalikan seluruh baris yang cocok. Bila tabel tujuan ternyata memuat lebih
dari satu baris, `hasOne` tetap hanya mengambil satu baris pertama sehingga
pemakaiannya menuntut jaminan keunikan pada basis data, misalnya lewat indeks
`UNIQUE` pada kolom `barang_id`.

g. Relasi melalui tabel perantara

Relasi `hasOneThrough` dan `hasManyThrough` menghubungkan dua model yang
dipisahkan satu tabel perantara, sehingga pengembang tidak perlu menulis `join`
sendiri. Contohnya satu kategori memiliki banyak pemasok lewat barang yang
berada pada kategori tersebut.

```php
// app/Models/Kategori.php
public function pemasok(): HasManyThrough
{
    return $this->hasManyThrough(
        Pemasok::class,
        Barang::class,
        'id_kategori',  // kunci asing pada tabel barang
        'id',           // kunci utama pada tabel pemasok
        'id',           // kunci lokal pada tabel kategori
        'id'            // kunci lokal pada tabel barang
    );
}
```

Empat argumen terakhir menentukan jalur penghubungnya. Karena jalur itu melewati
tabel pivot `barang_pemasok` yang bukan tabel model, hubungan kategori ke
pemasok pada proyek ini sebenarnya lebih tepat ditulis sebagai relasi banyak ke
banyak, bukan `hasManyThrough`. Relasi through dipakai ketika tabel perantaranya
adalah tabel model biasa dengan satu kunci asing, misalnya kategori ke pemasok
utama bila setiap barang hanya memiliki satu pemasok utama.

h. Relasi polimorfik

Relasi polimorfik dipakai ketika satu tabel dapat menjadi milik beberapa jenis
model. Contohnya tabel `komentar` yang dapat berisi komentar atas barang maupun
atas kategori, tanpa memerlukan dua tabel komentar terpisah.

```php
// app/Models/Komentar.php
public function komentarbisa(): MorphTo
{
    return $this->morphTo();
}
```

```php
// app/Models/Barang.php
public function komentar(): MorphMany
{
    return $this->morphMany(Komentar::class, 'komentarbisa');
}

// app/Models/Kategori.php
public function komentar(): MorphMany
{
    return $this->morphMany(Komentar::class, 'komentarbisa');
}
```

Tabel `komentar` memuat kolom `komentarbisa_type` berisi nama kelas model dan
`komentarbisa_id` berisi kunci barisnya. Pasangan kedua kolom itu yang membuat
satu tabel dapat menampung komentar dari dua jenis model sekaligus. Bentuk
`morphToMany` adalah padanannya untuk hubungan banyak ke banyak, misalnya tabel
`tag` yang dapat dipasang pada barang maupun kategori.

i. Tabel ringkasan jenis relasi

| Relasi | Arah | Contoh pemakaian |
|---|---|---|
| hasOne | satu ke satu | satu barang memiliki satu catatan stok opname |
| hasMany | satu ke banyak | satu kategori memiliki banyak barang |
| belongsTo | banyak ke satu | satu barang dimiliki satu kategori |
| belongsToMany | banyak ke banyak | barang dan pemasok melalui tabel pivot |
| hasOneThrough | satu ke satu lewat perantara | kategori memiliki satu pemasok utama lewat barang |
| hasManyThrough | satu ke banyak lewat perantara | kategori memiliki banyak pemasok lewat barang |
| morphMany | satu ke banyak polimorfik | satu barang memiliki banyak komentar |
| morphToMany | banyak ke banyak polimorfik | satu barang memiliki banyak tag |

Relasi polimorfik, through, dan one to one tidak dipakai pada proyek inventaris
karena setiap kebutuhan di sini sudah terpenuhi oleh tiga relasi dasar. Memilih
relasi yang paling sederhana membuat kueri lebih mudah dibaca dan diperiksa.

[GAMBAR 4.20 — Tangkapan layar halaman Detail Barang yang menampilkan data
barang beserta kategori dan tabel daftar pemasok beserta harga belinya]
Gambar 4.20 Jenis & Implementasi Relasi Eloquent

[GAMBAR 4.21 — Diagram ringkasan jenis relasi Eloquent beserta contoh pasangan
tabelnya pada proyek inventaris]
Gambar 4.21 Jenis & Implementasi Relasi Eloquent


================================================================================
1.4.7  Pengenalan Relasi Eloquent dan Eager Loading
================================================================================

a. Masalah N+1 pada pembacaan relasi

Masalah N+1 muncul ketika satu kueri untuk mengambil daftar baris diikuti satu
kueri tambahan untuk setiap baris ketika relasinya diakses. Untuk sepuluh barang
beserta kategorinya, Laravel mengirim satu kueri daftar barang ditambah sepuluh
kueri kategori, sehingga seluruhnya sebelas kueri.

```php
use Illuminate\Support\Facades\DB;

DB::enableQueryLog();

$barang = Barang::orderBy('kode_barang')->limit(10)->get();
foreach ($barang as $item) {
    $namaKategori = $item->kategori->nama_kategori;
}

echo count(DB::getQueryLog());
```

b. Mengatasi N+1 dengan eager loading

Eager loading memuat relasi lebih dahulu dalam satu kueri tambahan untuk seluruh
baris, bukan satu kueri per baris. Caranya dengan `with()`.

```php
DB::flushQueryLog();

$barang = Barang::with('kategori')->orderBy('kode_barang')->limit(10)->get();
foreach ($barang as $item) {
    $namaKategori = $item->kategori->nama_kategori;
}

echo count(DB::getQueryLog());
```

Hasil pengujian pada proyek: tanpa eager loading jumlah kuerinya 11, sedangkan
dengan `with('kategori')` jumlahnya 2. Selisihnya menjadi semakin besar ketika
jumlah baris bertambah; untuk seluruh 19 barang, bentuk tanpa eager loading
mengirim 20 kueri dan bentuk dengan eager loading tetap 2 kueri.

[GAMBAR 4.22 — Tangkapan layar sesi Tinker yang menampilkan jumlah kueri tanpa
eager loading dan dengan eager loading beserta harga beli dari tabel pivot]
Gambar 4.22 Pengenalan Relasi Eloquent dan Eager Loading

c. Menerapkan eager loading pada Controller

Controller daftar barang memuat relasi kategori bersama kueri utamanya, sehingga
view dapat mengakses `$item->kategori->nama_kategori` tanpa kueri tambahan.

```php
$barang = Barang::query()
    ->with('kategori')
    ->when($keyword !== '', function ($query) use ($keyword) {
        $query->where('nama_barang', 'like', '%' . $keyword . '%');
    })
    ->orderBy($urut, $arah)
    ->paginate(10)
    ->withQueryString();
```

Eager loading juga dapat dibatasi pada kolom tertentu, misalnya
`with('kategori:id,nama_kategori')`, dan dapat memuat beberapa relasi sekaligus
dengan `with(['kategori', 'pemasok'])`. Pada halaman detail, relasi dimuat
setelah model ditemukan memakai `load()`.

```php
public function show(Barang $barang)
{
    $barang->load(['kategori', 'pemasok']);

    return view('barang.show', compact('barang'));
}
```

d. Memilih bentuk kueri yang tepat

Eager loading tepat dipakai ketika relasi akan diakses untuk setiap baris,
misalnya daftar barang yang menampilkan nama kategori. Untuk kebutuhan yang
hanya berupa angka, `withCount()` lebih hemat karena hanya menambah satu kolom
hasil hitung. Sebaliknya, lazy loading masih wajar untuk satu baris tunggal,
misalnya halaman detail yang hanya membaca satu barang.

```php
$kategori = Kategori::withCount('barang')->orderBy('nama_kategori')->get();
```

Pada halaman daftar kategori, `withCount('barang')` menghasilkan kolom
`barang_count` yang dipakai untuk menampilkan jumlah barang per kategori, yaitu
Alat Tulis 9, Elektronik 6, dan Rumah Tangga 5 pada keadaan data saat pengujian.

[GAMBAR 4.23 — Tangkapan layar halaman Daftar Kategori yang menampilkan kolom
jumlah barang pada setiap kategori]
Gambar 4.23 Pengenalan Relasi Eloquent dan Eager Loading

e. Ringkasan jenis relasi dan pengaruhnya pada kueri

| Kebutuhan | Bentuk kueri | Jumlah kueri untuk 10 baris |
|---|---|---|
| Daftar tanpa relasi | `Barang::limit(10)->get()` | 1 |
| Relasi diakses per baris | lazy loading | 11 |
| Relasi dimuat lebih dahulu | `with('kategori')` | 2 |
| Hanya butuh jumlah | `withCount('barang')` | 2 |

Tabel itu menjelaskan sebab masalah N+1: setiap akses relasi pada baris yang
belum dimuat memicu kueri baru. Memuat relasi lebih dahulu memindahkan seluruh
pekerjaan itu menjadi satu kueri tambahan yang sama untuk semua baris.

f. Kesalahan umum pada relasi

Kesalahan pertama adalah salah nama kolom kunci asing, sehingga relasi
mengembalikan `null` tanpa pesan galat. Kesalahan kedua adalah memakai `hasMany`
pada pihak yang seharusnya `belongsTo`, sehingga hasilnya kosong. Kesalahan
ketiga adalah melupakan `withPivot()` sehingga kolom tambahan pada tabel pivot
tidak terbaca. Kesalahan keempat adalah mengakses relasi di dalam perulangan
tanpa eager loading, yang memunculkan masalah N+1.

Cara memeriksanya adalah melihat jumlah kueri memakai `DB::getQueryLog()` dan
memastikan jumlahnya tidak bertambah seiring jumlah baris. Bila jumlah kueri
naik mengikuti jumlah baris, berarti relasi masih dibaca satu per satu.
