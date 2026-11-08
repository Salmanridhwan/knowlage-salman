

================================================================================
1.4  DASAR TEORI
================================================================================


================================================================================
1.4.1  Pemeriksaan Prasyarat dan Lanjutan Proyek dari Modul 3
================================================================================

a. Memastikan versi PHP, Laravel, dan basis data

Modul ini melanjutkan proyek yang sama, sehingga lingkungan kerja harus
diperiksa lebih dahulu. Perbedaan versi PHP dapat mengubah perilaku validasi
maupun tipe data yang diterima MySQL.

```
php -v
php artisan --version
```

Keluaran yang diharapkan menyebut PHP 8.3.26 dan Laravel Framework 13.33.0.
Bila versi PHP lebih rendah dari 8.3, Laravel 13 menolak berjalan. Periksa juga
ekstensi yang dibutuhkan Laravel, yaitu ctype, filter, hash, mbstring, openssl,
session, tokenizer, dan pdo_mysql. Seluruh ekstensi itu sudah aktif pada
pemasangan XAMPP maupun Laragon yang lengkap.

[GAMBAR 4.1 — Tangkapan layar terminal berisi keluaran perintah php -v dan
php artisan --version yang menyebut versi PHP 8.3.26 dan Laravel Framework
13.33.0]
Gambar 4.1 Pemeriksaan Prasyarat dan Versi Framework

b. Menjalankan migrasi baru tanpa merusak tabel warisan

Tiga berkas migrasi ditambahkan pada Modul 4: kolom `deleted_at` pada tabel
`barang`, tabel `pemasok`, dan tabel pivot `barang_pemasok`. Migrasi hanya
menambah, tidak membuat ulang tabel warisan, sehingga 19 baris barang dan
3 baris kategori dari Modul 3 tetap utuh.

```
php artisan migrate
php artisan migrate:status
```

Status yang benar memperlihatkan ketiga migrasi Modul 4 berstatus Ran pada batch
yang sama. Bila muncul pesan bahwa tabel sudah ada, berarti migrasi pernah
dijalankan; jangan memakai `migrate:fresh` karena perintah itu membuang seluruh
data.

[GAMBAR 4.2 — Tangkapan layar terminal berisi keluaran perintah migrate:status
yang memperlihatkan tiga migrasi Modul 4 berstatus Ran]
Gambar 4.2 Status Migrasi Proyek

c. Memeriksa struktur tabel setelah migrasi

Kolom `deleted_at` bertipe timestamp dan boleh bernilai NULL. Selama nilainya
NULL, Eloquent menganggap baris masih aktif. Struktur lengkap tabel dapat
diperiksa langsung dari MySQL.

```
SHOW CREATE TABLE barang\G
```

Keluaran perintah itu memperlihatkan kolom `deleted_at timestamp NULL DEFAULT
NULL` berada setelah kolom `created_at`, sedangkan kolom `updated_at` memang
tidak ada sejak Modul 1. Karena itu properti `$timestamps` pada model Barang
tetap dimatikan.

[GAMBAR 4.3 — Tangkapan layar terminal berisi keluaran perintah SHOW CREATE
TABLE barang yang memperlihatkan kolom deleted_at bertipe timestamp NULL]
Gambar 4.3 Struktur Tabel barang Setelah Migrasi Modul 4

d. Tabel pivot dan kesesuaian tipe kolom

Tabel pivot `barang_pemasok` menghubungkan barang dengan pemasok. Kolom
`barang_id` sengaja dideklarasikan sebagai `integer` biasa, bukan `foreignId`
yang bertipe bigint unsigned, karena kolom `barang.id` warisan Modul 1 bertipe
INT. Tipe kolom acuan dan kolom foreign key harus sama, kalau tidak constraint
gagal dibuat.

```php
<?php
// database/migrations/2026_09_29_100200_create_barang_pemasok_table.php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    public function up(): void
    {
        Schema::create('barang_pemasok', function (Blueprint $table) {
            $table->id();
            $table->integer('barang_id');
            $table->foreignId('pemasok_id');
            $table->decimal('harga_beli', 12, 2)->nullable();
            $table->timestamps();

            $table->foreign('barang_id')->references('id')->on('barang')->cascadeOnDelete();
            $table->foreign('pemasok_id')->references('id')->on('pemasok')->cascadeOnDelete();
        });
    }

    public function down(): void
    {
        Schema::dropIfExists('barang_pemasok');
    }
};
```

[GAMBAR 4.4 — Tangkapan layar editor kode yang menampilkan isi berkas migrasi
pembuatan tabel pivot barang_pemasok beserta deklarasi foreign key]
Gambar 4.4 Tabel Pivot dan Kesesuaian Tipe Kolom


================================================================================
1.4.2  Validasi Form
================================================================================

a. Pengertian dan tujuan validasi form

Validasi form adalah proses memeriksa data yang dimasukkan pengguna ke dalam
sebuah formulir sebelum data itu diproses lebih lanjut. Pemeriksaan itu
memastikan data memenuhi aturan, format, dan batasan yang ditetapkan aplikasi.
Tanpa validasi, data yang salah bentuk, tidak lengkap, atau bernilai di luar
batas akan langsung masuk ke basis data dan baru ketahuan ketika menimbulkan
kesalahan pada perhitungan stok maupun laporan.

Validasi pada proyek inventaris memiliki lima tujuan yang dapat diamati
langsung:

1. Menjaga integritas data, sehingga stok tidak pernah bernilai negatif dan
   harga tidak berisi teks.
2. Memberi umpan balik cepat, sehingga pengguna mengetahui kolom yang salah
   sebelum menunggu proses penyimpanan selesai.
3. Mencegah kegagalan tahap berikutnya, misalnya laporan agregat yang
   menghasilkan angka keliru karena satu kolom berisi `NULL`.
4. Meningkatkan keamanan, karena masukan yang tidak diperiksa membuka peluang
   penyisipan perintah ke dalam kueri.
5. Menghemat sumber daya server, sebab permintaan yang jelas tidak valid dapat
   ditolak sebelum menyentuh basis data.

b. Jenis validasi menurut lokasi dan sifat pemeriksaan

Menurut lokasi eksekusinya, validasi dibedakan menjadi dua jenis. Validasi sisi
klien dijalankan di peramban pengguna, sedangkan validasi sisi server dijalankan
di PHP setelah data dikirim. Keduanya saling melengkapi dan tidak saling
menggantikan.

Menurut sifat pemeriksaannya, validasi dibagi menjadi validasi sintaksis dan
validasi semantik. Validasi sintaksis memeriksa bentuk data, misalnya apakah
stok berupa angka bulat. Validasi semantik memeriksa kebenaran data terhadap
keadaan sistem, misalnya apakah kode barang yang dikirim sudah dipakai barang
lain. Validasi semantik hanya dapat dilakukan server karena menuntut akses ke
basis data.

c. Validasi sisi klien dan batas kemampuannya

Validasi sisi klien diperiksa peramban sebelum data dikirim ke server. Atribut
HTML5 pada elemen input sudah menjalankan sebagian pemeriksaan tanpa satu baris
JavaScript.

```html
<input type="text" id="kode_barang" name="kode_barang"
       minlength="3" maxlength="20" required>
<input type="number" id="stok" name="stok" min="0" max="100000" step="1" required>
```

Atribut `required` menolak kolom kosong, `minlength` dan `maxlength` membatasi
panjang teks, sedangkan `min` dan `max` membatasi nilai angka. Semua atribut itu
hanya berupa petunjuk bagi peramban. Atribut dapat dihapus lewat alat pengembang,
JavaScript dapat dimatikan, dan permintaan tetap dapat dikirim langsung memakai
alat seperti curl. Karena itu server wajib memeriksa ulang seluruh nilai.

Dua bentuk validasi klien lain dibahas pada butir berikut.

d. Validasi menggunakan JavaScript

JavaScript dipakai ketika pemeriksaan menuntut logika yang tidak dapat
dinyatakan lewat atribut HTML5, misalnya membandingkan dua kolom sekaligus atau
menyusun pesan galat sendiri. Pemeriksaan dijalankan pada peristiwa `submit`,
sehingga pengiriman dapat dibatalkan ketika ada kolom yang salah.

```html
<form id="formBarang" method="POST" action="/barang">
    <input type="text" id="kode_barang" name="kode_barang">
    <input type="number" id="stok" name="stok" min="0">
    <button type="submit">Simpan</button>
</form>

<script>
document.getElementById('formBarang').addEventListener('submit', function (e) {
    const kode = document.getElementById('kode_barang').value.trim();
    const stok = Number(document.getElementById('stok').value);

    if (kode.length < 3) {
        alert('Kode barang minimal 3 karakter.');
        e.preventDefault();
        return;
    }

    if (Number.isNaN(stok) || stok < 0) {
        alert('Stok tidak boleh bernilai negatif.');
        e.preventDefault();
    }
});
</script>
```

Pemanggilan `e.preventDefault()` membatalkan pengiriman form, sehingga data
tidak pernah sampai ke server. Sifat itulah yang menjadi batas kemampuannya:
pengguna dapat mematikan JavaScript, dan seluruh pemeriksaan di atas langsung
tidak berjalan.

e. Validasi menggunakan regular expression

Regular expression memeriksa pola teks. Pada proyek inventaris, pola itu dipakai
untuk memastikan kode barang berbentuk `BRG-` diikuti tepat tiga angka, misalnya
`BRG-020`. Pola yang sama dapat dipakai di JavaScript maupun di PHP, sehingga
aturan pada kedua sisi tidak berbeda.

```javascript
const polaKode = /^BRG-\d{3}$/;
console.log(polaKode.test('BRG-020'));  // true
console.log(polaKode.test('BRG-1'));    // false
```

Di sisi server, pola yang sama dijalankan PHP memakai `preg_match()`. Pengujian
berikut dijalankan pada PHP 8.3.26 proyek.

```php
<?php
$pola = '/^BRG-\d{3}$/';
$uji = ['BRG-020', 'BRG-1', 'brg-020', 'BRG-0200', 'BRG-ABC', 'BRG-003'];

foreach ($uji as $kode) {
    $hasil = preg_match($pola, $kode) === 1 ? 'cocok' : 'tidak cocok';
    echo str_pad($kode, 10) . ' => ' . $hasil . PHP_EOL;
}
```

Keluaran yang diperoleh:

```
BRG-020    => cocok
BRG-1      => tidak cocok
brg-020    => tidak cocok
BRG-0200   => tidak cocok
BRG-ABC    => tidak cocok
BRG-003    => cocok
```

Pola itu menolak kode yang terlalu pendek, terlalu panjang, berhuruf kecil, dan
berisi huruf selain `BRG`. Pada Laravel, aturan yang sama ditulis sebagai
`'kode_barang' => ['required', 'regex:/^BRG-\d{3}$/']`. Bila aturan itu
ditambahkan, pesan galatnya perlu disesuaikan pada `messages()` supaya pengguna
tidak melihat pola mentah.

f. Memindahkan aturan validasi ke Form Request

Sejak Modul 4, aturan validasi tidak lagi ditulis di dalam method Controller.
Aturan itu dipindahkan ke kelas Form Request agar terpisah dari logika
penyimpanan dan dapat dipakai ulang.

```php
<?php
// app/Http/Requests/StoreBarangRequest.php

namespace App\Http\Requests;

use Illuminate\Foundation\Http\FormRequest;

class StoreBarangRequest extends FormRequest
{
    public function authorize(): bool
    {
        return true;
    }

    public function rules(): array
    {
        return [
            'kode_barang' => ['required', 'string', 'min:3', 'max:20', 'unique:barang,kode_barang'],
            'nama_barang' => ['required', 'string', 'min:3', 'max:150'],
            'id_kategori' => ['required', 'integer', 'exists:kategori,id'],
            'stok' => ['required', 'integer', 'min:0', 'max:100000'],
            'satuan' => ['required', 'string', 'max:20'],
            'harga' => ['required', 'numeric', 'min:0', 'max:99999999999'],
        ];
    }

    public function messages(): array
    {
        return [
            'kode_barang.required' => 'Kode barang wajib diisi.',
            'kode_barang.min' => 'Kode barang minimal 3 karakter.',
            'kode_barang.unique' => 'Kode barang sudah dipakai, gunakan kode lain.',
            'nama_barang.required' => 'Nama barang wajib diisi.',
            'id_kategori.required' => 'Kategori wajib dipilih.',
            'id_kategori.exists' => 'Kategori yang dipilih tidak terdaftar pada tabel kategori.',
            'stok.required' => 'Stok wajib diisi.',
            'stok.min' => 'Stok tidak boleh bernilai negatif.',
            'satuan.required' => 'Satuan wajib diisi.',
            'harga.required' => 'Harga wajib diisi.',
            'harga.numeric' => 'Harga harus berupa angka.',
            'harga.min' => 'Harga tidak boleh bernilai negatif.',
        ];
    }
}
```

Metode `authorize()` menentukan siapa yang boleh menjalankan permintaan. Proyek
inventaris belum memiliki autentikasi (materi Modul 5), sehingga seluruh
permintaan diizinkan. Metode `messages()` menyediakan pesan berbahasa Indonesia
untuk setiap aturan yang gagal, sedangkan `attributes()` memberi nama atribut
yang dipakai Laravel saat menyusun pesan bawaan.

Aturan `exists:kategori,id` memeriksa bahwa nilai `id_kategori` benar-benar ada
pada tabel `kategori`. Aturan `unique:barang,kode_barang` memeriksa bahwa kode
yang dikirim belum dipakai baris lain pada tabel `barang`.

[GAMBAR 4.5 — Tangkapan layar editor kode yang menampilkan isi berkas
StoreBarangRequest.php berisi aturan validasi dan pesan galat berbahasa
Indonesia]
Gambar 4.5 Validasi Form

g. Menyesuaikan aturan unique saat pengubahan data

Aturan `unique` pada kolom `kode_barang` menimbulkan masalah pada form ubah.
Ketika kode tidak diganti, nilai yang dikirim sama dengan nilai yang sudah
tersimpan pada baris itu sendiri, sehingga aturan tersebut menganggapnya
duplikat dan menolak penyimpanan. Kelas `UpdateBarangRequest` mewarisi seluruh
aturan penambahan, lalu hanya mengganti aturan `kode_barang`.

```php
<?php
// app/Http/Requests/UpdateBarangRequest.php

namespace App\Http\Requests;

use Illuminate\Validation\Rule;

class UpdateBarangRequest extends StoreBarangRequest
{
    public function rules(): array
    {
        $barang = $this->route('barang');

        return array_merge(parent::rules(), [
            'kode_barang' => [
                'required',
                'string',
                'min:3',
                'max:20',
                Rule::unique('barang', 'kode_barang')->ignore($barang?->id),
            ],
        ]);
    }
}
```

`$this->route('barang')` berisi objek model yang disuntikkan route model
binding. Pemanggilan `ignore($barang->id)` membuat pemeriksaan unik mengecualikan
baris yang sedang diubah, sehingga menyimpan tanpa mengganti kode tetap berhasil,
tetapi memakai kode milik barang lain tetap ditolak.

[GAMBAR 4.6 — Tangkapan layar editor kode yang menampilkan isi berkas
UpdateBarangRequest.php yang mewarisi StoreBarangRequest dan memakai
Rule::unique dengan ignore]
Gambar 4.6 Validasi Form

h. Umpan balik dan pesan kesalahan

Ketika validasi gagal, Laravel mengalihkan permintaan kembali ke halaman form
sebelumnya dan menyimpan seluruh pesan pada session dengan kunci `errors`.
Objek `$errors` tersedia di semua view, sehingga ringkasan galat dapat
ditampilkan sekali untuk seluruh kolom.

```blade
{{-- resources/views/components/galat-validasi.blade.php --}}
@if ($errors->any())
    <div class="galat-validasi">
        <strong>Periksa kembali isian berikut:</strong>
        <ul>
            @foreach ($errors->all() as $error)
                <li>{{ $error }}</li>
            @endforeach
        </ul>
    </div>
@endif
```

Pesan untuk satu kolom ditampilkan tepat di bawah kolomnya memakai `@error`.
Nilai yang sudah diisi dipertahankan dengan `old()` supaya pengguna tidak perlu
mengetik ulang.

```blade
<input type="text" id="kode_barang" name="kode_barang"
       value="{{ old('kode_barang', $barang->kode_barang) }}"
       minlength="3" maxlength="20" required>
@error('kode_barang')
    <span class="galat-bidang">{{ $message }}</span>
@enderror
```

Pada pengujian, pengiriman form kosong menghasilkan enam pesan sekaligus: kode
barang minimal 3 karakter, nama barang minimal 3 karakter, kategori wajib
dipilih, stok tidak boleh bernilai negatif, satuan wajib diisi, dan harga tidak
boleh bernilai negatif. Jumlah baris tabel `barang` tetap 19, sehingga
pengiriman yang gagal tidak meninggalkan data apa pun.

[GAMBAR 4.7 — Tangkapan layar halaman form Tambah Barang setelah pengiriman data
tidak valid, memperlihatkan ringkasan enam pesan kesalahan dan pesan pada
masing-masing kolom]
Gambar 4.7 Validasi Form

i. Praktik terbaik penulisan aturan validasi

Aturan disusun dari yang paling murah ke yang paling mahal, misalnya `required`
dan `string` sebelum `exists` dan `unique` yang menuntut kueri ke basis data.
Batasan panjang kolom pada aturan validasi harus sama dengan panjang kolom pada
tabel, sehingga data tidak terpotong diam-diam oleh MySQL. Untuk kolom yang
boleh kosong, pakai `nullable`, bukan menghapus aturan; dan untuk kolom yang
hanya diperiksa bila dikirim, pakai `sometimes`. Pesan galat ditulis dari sudut
pandang pengguna, misalnya "Stok tidak boleh bernilai negatif", bukan
menampilkan nama aturan seperti "min:0 failed".


================================================================================
1.4.3  Update Data
================================================================================

a. Perintah UPDATE pada SQL

Pengubahan data pada tingkat basis data memakai perintah `UPDATE` dengan klausa
`WHERE` yang menentukan baris sasaran. Tanpa `WHERE`, seluruh baris tabel ikut
berubah.

```sql
UPDATE barang
SET stok = 15, harga = 92000
WHERE kode_barang = 'BRG-003';
```

Nilai baru juga dapat dihitung dari nilai lama, misalnya penambahan stok barang
yang baru datang.

```sql
UPDATE barang
SET stok = stok + 5
WHERE kode_barang = 'BRG-003';
```

Pembaruan harus selalu diverifikasi dengan `SELECT` sebelum dan sesudah
perintah dijalankan. Pada pengujian, baris BRG-003 semula berstok 10 dengan
harga 89.000, lalu berubah menjadi stok 15 dengan harga 92.000 setelah perintah
dijalankan. Setelah pengujian selesai, nilainya dikembalikan ke 10 dan 89.000
agar angka pembanding modul tetap 19 barang dan 438 stok.

b. Pembaruan berdasarkan beberapa kondisi

Satu perintah `UPDATE` dapat menyasar beberapa baris sekaligus memakai kondisi
gabungan. Operator `AND` mempersempit sasaran, sedangkan `OR` memperluasnya.
Karena `OR` memperluas, tanda kurung wajib dipakai ketika kondisinya dicampur,
kalau tidak seluruh baris tabel berpotensi ikut berubah.

```sql
-- hanya barang berkategori 2 yang stoknya nol
UPDATE barang
SET satuan = 'unit'
WHERE id_kategori = 2 AND stok = 0;

-- barang berkategori 1 atau yang stoknya nol
UPDATE barang
SET satuan = 'unit'
WHERE id_kategori = 1 OR stok = 0;
```

Bentuk yang aman untuk kondisi campuran menempatkan kelompok `OR` di dalam
tanda kurung.

```sql
UPDATE barang
SET satuan = 'unit'
WHERE id_kategori = 2 AND (stok = 0 OR stok IS NULL);
```

Pada Query Builder, kondisi gabungan ditulis sebagai rantai `where()` yang
secara bawaan digabung dengan `AND`. Untuk kelompok `OR`, gunakan closure agar
Laravel menambahkan tanda kurung sendiri.

```php
Barang::where('id_kategori', 2)
    ->where(function ($query) {
        $query->where('stok', 0)->orWhereNull('stok');
    })
    ->update(['satuan' => 'unit']);
```

Pengujian pada proyek: perintah
`UPDATE barang SET stok = stok + 5, harga = 92000 WHERE kode_barang = 'BRG-003'`
mengubah baris BRG-003 dari stok 10 harga 89.000 menjadi stok 15 harga 92.000.
Setelah pengujian, nilainya dikembalikan ke 10 dan 89.000 sehingga total stok
tetap 438.

c. Memahami alur pengubahan data di aplikasi

Alur pengubahan pada aplikasi web terdiri atas tiga langkah. Pertama, pengguna
membuka form ubah melalui GET. Kedua, form dikirim melalui POST dengan kolom
`_method` bernilai PUT. Ketiga, Controller memvalidasi data, menyimpan
perubahan, lalu mengalihkan pengguna ke halaman daftar beserta flash message.

HTML hanya mengenal metode GET dan POST pada elemen form, sehingga metode PUT
disimulasikan memakai direktif `@method('PUT')`. Laravel membaca kolom `_method`
itu dan mencocokkannya dengan rute yang dideklarasikan sebagai `Route::put`.

```blade
<form method="POST" action="{{ url('/barang/' . $barang->id) }}">
    @csrf
    @method('PUT')
```

d. Route model binding

Rute `/barang/{barang}/edit` dan `/barang/{barang}` tidak menerima angka biasa,
melainkan objek model. Laravel mencocokkan nama parameter rute dengan nama
variabel pada method Controller, lalu mencari baris dengan kunci utama yang
sama.

```php
// routes/web.php
Route::get('/barang/{barang}/edit', [BarangController::class, 'edit']);
Route::put('/barang/{barang}', [BarangController::class, 'update']);
```

```php
public function edit(Barang $barang)
{
    $kategori = Kategori::orderBy('nama_kategori')->get();

    return view('barang.edit', compact('barang', 'kategori'));
}
```

Bila id pada URL tidak ditemukan, Laravel menjawab dengan status 404. Pengujian
terhadap `/barang/9999` menghasilkan HTTP 404, bukan halaman galat PHP. Pada
model yang memakai `SoftDeletes`, binding juga menyaring baris yang bertanda
terhapus, sehingga barang di sampah tidak dapat dibuka lewat rute biasa.

[GAMBAR 4.8 — Tangkapan layar editor kode yang menampilkan method edit dan
update pada BarangController beserta penggunaan route model binding]
Gambar 4.8 Update Data

e. Mengubah data dengan Query Builder dan Eloquent

Query Builder mengirim perintah `UPDATE` langsung ke tabel dan mengembalikan
jumlah baris yang terpengaruh.

```php
use Illuminate\Support\Facades\DB;

$terpengaruh = DB::table('barang')
    ->where('kode_barang', 'BRG-003')
    ->update(['stok' => 15, 'harga' => 92000]);
```

Eloquent mengubah data melalui objek model, sehingga event model tetap berjalan
dan nilai baliknya berupa boolean.

```php
$barang = Barang::where('kode_barang', 'BRG-003')->first();
$barang->stok = 15;
$barang->harga = 92000;
$berhasil = $barang->save();
```

Bentuk paling ringkas memakai `update()` pada objek model dengan array atribut.
Metode ini tetap melewati pemeriksaan `$fillable` karena dijalankan pada objek
yang sudah ada.

```php
public function update(UpdateBarangRequest $request, Barang $barang)
{
    $barang->update($request->validated());

    return redirect('/barang')->with(
        'status',
        'Barang ' . $barang->kode_barang . ' berhasil diperbarui.'
    );
}
```

`validated()` hanya mengembalikan kolom yang lolos aturan validasi. Kolom lain
yang mungkin disisipkan ke dalam permintaan, misalnya `id`, tidak pernah ikut
tersimpan. Inilah bedanya dengan `$request->all()` yang meneruskan seluruh isi
permintaan.

[GAMBAR 4.9 — Tangkapan layar halaman form Ubah Barang berisi kolom kode barang,
nama barang, pilihan kategori, stok, satuan, dan harga yang sudah terisi nilai
sebelumnya]
Gambar 4.9 Update Data

f. Mass assignment dan pengamanannya

Mass assignment adalah pengisian banyak atribut sekaligus dari sebuah array.
Perlindungannya diatur oleh properti `$fillable` (daftar putih) atau `$guarded`
(daftar hitam) pada model.

```php
protected $fillable = [
    'kode_barang',
    'nama_barang',
    'id_kategori',
    'stok',
    'satuan',
    'harga',
];
```

Dengan daftar itu, `Barang::create($data)` dan `$barang->update($data)` hanya
menyimpan enam kolom tersebut. Jangan memakai `$request->all()` karena isi
permintaan dikendalikan klien dan dapat memuat kolom di luar form. Jangan pula
memakai `DB::table('barang')->update($data)` untuk input form, karena metode itu
melewati proteksi mass assignment dan tidak menjalankan event model.

g. Pengubahan massal berdasarkan kondisi

Untuk mengubah banyak baris dengan nilai yang sama, `update()` dapat dipanggil
langsung pada kueri. Cara ini tidak memuat model satu per satu sehingga lebih
hemat, tetapi event model juga tidak berjalan.

```php
Barang::where('id_kategori', 2)->update(['satuan' => 'unit']);
```

Bila pengubahan menyentuh lebih dari satu tabel, misalnya tabel `barang` dan
tabel pivot `barang_pemasok`, bungkus keduanya dengan transaksi agar tidak ada
keadaan setengah selesai ketika salah satu perintah gagal.

```php
use Illuminate\Support\Facades\DB;

DB::transaction(function () use ($barang, $data, $pemasokIds) {
    $barang->update($data);
    $barang->pemasok()->sync($pemasokIds);
});
```

Pada pengujian, pengubahan BRG-020 tanpa mengganti kode berhasil dengan pesan
"Barang BRG-020 berhasil diperbarui.", nama di basis data berubah menjadi
"Penghapus Papan Tulis Besar" dan stoknya menjadi 35. Ketika kode diubah menjadi
BRG-002 yang sudah dipakai barang lain, penyimpanan ditolak oleh aturan `unique`
dan kode di basis data tetap BRG-020.

[GAMBAR 4.10 — Tangkapan layar halaman Daftar Barang yang memperlihatkan pesan
berhasil setelah data barang diubah]
Gambar 4.10 Update Data

h. Kesalahan umum pada pengubahan data

Kesalahan pertama adalah menulis `UPDATE` tanpa `WHERE`, sehingga seluruh baris
tabel berubah. Kesalahan kedua adalah memakai `$request->all()` alih-alih
`$request->validated()`, sehingga kolom di luar form ikut tersimpan. Kesalahan
ketiga adalah melupakan `@method('PUT')` pada form, sehingga rute PUT tidak
pernah cocok dan halaman berakhir dengan galat metode tidak diizinkan.
Kesalahan keempat adalah menulis aturan `unique` tanpa `ignore()`, sehingga
penyimpanan tanpa mengganti kode selalu ditolak.

Cara memeriksanya: jalankan `SELECT` dengan kondisi yang sama sebelum `UPDATE`,
periksa jumlah baris yang terpengaruh, lalu pastikan jumlah baris tabel tidak
berubah bila perintah hanya dimaksudkan mengubah nilai.
