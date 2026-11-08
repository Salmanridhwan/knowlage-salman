MODUL 4 — PENGELOLAAN DATA DI LARAVEL


================================================================================
1.1  TUJUAN
================================================================================

Setelah mengikuti praktikum ini mahasiswa diharapkan dapat:

1. Menjelaskan perbedaan validasi sisi klien dan validasi sisi server serta
   menerapkan keduanya pada form barang.
2. Memindahkan aturan validasi dari Controller ke kelas Form Request dan
   menyesuaikan aturan `unique` saat pengubahan data.
3. Mengubah data barang memakai Query Builder, Eloquent, mass assignment, dan
   route model binding.
4. Menghapus data dengan membedakan hard delete dan soft delete, lalu memulihkan
   baris yang terhapus.
5. Menerapkan flash message berbasis session pada pola redirect setelah
   pengiriman form.
6. Menyusun relasi `hasMany`, `belongsTo`, dan `belongsToMany` beserta eager
   loading untuk menghindari masalah N+1.


================================================================================
1.2  ALAT DAN BAHAN
================================================================================

Hardware   : PC laboratorium.
Software   : Web server lokal XAMPP atau Laragon dengan PHP 8.3 (minimal 8.3.0),
             Composer 2.8 atau lebih baru, Laravel 13, MySQL 8.0, Visual Studio
             Code + ekstensi PHP Intelephense, peramban (Chrome/Firefox/Edge).
Berkas     : Modul 4 Praktikum — Pengelolaan Data di Laravel.

Proyek Lanjutan : inventaris-laravel — Sistem Inventaris Barang versi Laravel,
lanjutan Modul 3. Letakkan di dalam document root web server, misalnya
C:\xampp\htdocs\inventaris-laravel atau C:\laragon\www\inventaris-laravel.

Gunakan kembali basis data db_inventaris beserta tabel barang dan kategori dari
Modul 1 sampai Modul 3. Modul ini menambah satu kolom pada tabel barang, yaitu
deleted_at, serta dua tabel baru, yaitu pemasok dan barang_pemasok. Seluruh
perubahan itu dilakukan lewat berkas migrasi, sehingga tabel warisan tidak
dibuat ulang dan data yang sudah ada tetap utuh.

Sebelum mulai, pastikan proyek Modul 3 masih berjalan: halaman /barang terbuka,
tabel barang berisi 19 baris dengan total stok 438, dan tabel kategori berisi
3 baris. Angka itu dipakai sebagai pembanding pada seluruh pengujian modul ini.


================================================================================
1.3  LATIHAN TUGAS PENDAHULUAN
================================================================================

Kerjakan sebelum sesi praktikum dan kumpulkan jawabannya kepada asisten
praktikum pada awal sesi.

1.  Jelaskan perbedaan validasi sisi klien dan validasi sisi server, lalu
    sebutkan mengapa validasi sisi klien saja tidak cukup untuk form barang.
2.  Apa yang dimaksud atribut required, minlength, maxlength, min, dan max pada
    elemen input HTML5, dan mengapa atribut itu dapat dilewati pengguna?
3.  Jelaskan perbedaan aturan validasi required, nullable, dan sometimes.
4.  Apa fungsi aturan exists dan unique pada validasi Laravel? Sebutkan satu
    kolom pada tabel barang yang tepat memakai masing-masing aturan.
5.  Mengapa aturan unique pada kolom kode_barang harus diabaikan untuk baris
    yang sedang diubah, dan apa akibatnya bila tidak diabaikan?
6.  Apa keuntungan menempatkan aturan validasi pada kelas Form Request
    dibandingkan menulisnya langsung di dalam method Controller?
7.  Jelaskan perbedaan method update() pada Query Builder dan pada Eloquent
    model, terutama pada nilai balik dan penanganan penanda waktu.
8.  Apa itu mass assignment, dan mengapa $request->validated() lebih aman
    daripada $request->all() saat menyimpan hasil form?
9.  Apa fungsi route model binding, dan apa yang terjadi bila id pada URL tidak
    ditemukan di tabel?
10. Jelaskan perbedaan hard delete dan soft delete, serta sebutkan satu
    keuntungan soft delete pada aplikasi inventaris.
11. Apa fungsi method withTrashed(), onlyTrashed(), restore(), dan forceDelete()
    pada model yang memakai trait SoftDeletes?
12. Mengapa pemulihan data yang sudah di-soft delete tidak dapat memakai route
    model binding biasa?
13. Apa yang dimaksud flash message, dan mengapa pesan itu harus disimpan di
    session, bukan dikirim sebagai variabel biasa ke view?
14. Jelaskan pola redirect setelah pengiriman form (POST–Redirect–GET) dan apa
    masalah yang muncul bila sebuah form POST langsung mengembalikan view.
15. Jelaskan perbedaan relasi hasMany, belongsTo, dan belongsToMany, lalu
    berikan satu contoh pasangan tabel pada proyek inventaris untuk
    masing-masing.

Jawaban Latihan Tugas Pendahuluan

1.  Validasi sisi klien diperiksa oleh peramban memakai HTML5 atau JavaScript
    sebelum data dikirim, sedangkan validasi sisi server diperiksa oleh PHP
    setelah data tiba di server. Validasi sisi klien saja tidak cukup karena
    peramban dapat mematikan JavaScript, atribut HTML dapat dihapus lewat alat
    pengembang, dan permintaan dapat dikirim langsung tanpa melewati form.
    Server harus tetap memeriksa seluruh data karena server adalah pihak yang
    menyimpan data ke basis data.
2.  `required` mewajibkan kolom terisi, `minlength` dan `maxlength` membatasi
    panjang teks, sedangkan `min` dan `max` membatasi nilai angka. Semua atribut
    itu hanya diperiksa peramban, sehingga dapat dilewati dengan menghapus
    atributnya melalui alat pengembang atau dengan mengirim permintaan HTTP
    langsung memakai alat seperti curl. Karena itu aturan yang sama harus
    ditulis ulang pada validasi server.
3.  `required` menolak nilai kosong dan gagal bila kolom tidak dikirim.
    `nullable` mengizinkan nilai kosong, tetapi bila kolom berisi nilai, aturan
    lain setelahnya tetap diperiksa. `sometimes` hanya menjalankan aturan lain
    bila kolom tersebut benar-benar ada di dalam data yang dikirim, sehingga
    kolom yang tidak dikirim tidak dianggap salah.
4.  `exists` memeriksa bahwa nilai yang dikirim benar-benar ada pada tabel dan
    kolom acuan, misalnya `exists:kategori,id` pada kolom `id_kategori` agar
    kategori yang dipilih terdaftar. `unique` memeriksa bahwa nilai belum
    dipakai baris lain, misalnya `unique:barang,kode_barang` pada kolom
    `kode_barang` agar tidak ada dua barang berkode sama.
5.  Karena saat form ubah disimpan tanpa mengganti kode, nilai `kode_barang`
    yang dikirim sama dengan nilai yang sudah tersimpan pada baris itu sendiri.
    Aturan `unique` akan menganggapnya duplikat dan menolak penyimpanan, padahal
    tidak ada perubahan kode sama sekali. Karena itu aturan tersebut diberi
    `Rule::unique('barang', 'kode_barang')->ignore($barang->id)` supaya baris
    yang sedang diubah dikecualikan dari pemeriksaan.
6.  Aturan validasi menjadi terpisah dari logika tampilan dan penyimpanan,
    sehingga Controller tetap ringkas. Kelas Form Request dapat dipakai ulang,
    misalnya kelas aturan penambahan diwarisi oleh kelas aturan pengubahan yang
    hanya mengganti satu aturan. Pesan galat berbahasa Indonesia juga
    terkumpul pada satu tempat sehingga lebih mudah dirawat.
7.  `update()` pada Query Builder mengembalikan jumlah baris yang terpengaruh
    dan tidak menjalankan event model maupun penanda waktu otomatis.
    `update()` pada model Eloquent mengembalikan nilai boolean dan mengisi
    kolom penanda waktu bila model memakainya. Pada proyek inventaris penanda
    waktu dimatikan karena tabel `barang` hanya memiliki kolom `created_at`.
8.  Mass assignment adalah pengisian banyak atribut model sekaligus dari sebuah
    array. `$request->all()` memuat seluruh isian yang dikirim klien, termasuk
    kolom yang tidak ada pada form, misalnya `id` atau kolom internal lain.
    `$request->validated()` hanya memuat kolom yang lolos aturan validasi,
    sehingga kolom di luar daftar itu tidak pernah ikut tersimpan.
9.  Route model binding mengisi parameter rute dengan objek model secara
    otomatis berdasarkan kunci utama pada URL, misalnya `/barang/3` menjadi
    `Barang $barang` berisi baris id 3. Bila id tidak ditemukan, Laravel
    menghentikan permintaan dengan respons 404, bukan mengirim objek kosong.
10. Hard delete menghapus baris dari tabel secara permanen, sedangkan soft
    delete hanya mengisi kolom `deleted_at` sehingga baris tetap ada di tabel.
    Keuntungannya pada inventaris adalah data barang yang salah dihapus masih
    dapat dipulihkan dan riwayat mutasi tidak hilang, sementara daftar utama
    tetap bersih karena baris bertanda terhapus disaring otomatis.
11. `withTrashed()` mengambil seluruh baris termasuk yang sudah di-soft delete,
    `onlyTrashed()` hanya mengambil baris yang bertanda terhapus, `restore()`
    mengosongkan kembali kolom `deleted_at`, dan `forceDelete()` menghapus baris
    dari tabel secara permanen.
12. Karena route model binding otomatis menyaring baris yang bertanda terhapus,
    sehingga id barang di sampah tidak ditemukan dan permintaan berakhir dengan
    404. Pencarian harus dilakukan manual memakai `onlyTrashed()->findOrFail()`
    sebelum `restore()` dipanggil.
13. Flash message adalah pesan singkat yang ditampilkan satu kali setelah
    sebuah aksi berhasil atau gagal, misalnya konfirmasi penambahan barang.
    Pesan itu disimpan di session karena permintaan berikutnya adalah permintaan
    baru hasil pengalihan halaman, sehingga variabel biasa dari permintaan
    sebelumnya sudah tidak ada.
14. Pola POST–Redirect–GET berarti permintaan POST yang mengubah data diakhiri
    dengan pengalihan ke halaman lain memakai GET. Bila form POST langsung
    mengembalikan view, halaman terakhir yang dipegang peramban adalah hasil
    POST, sehingga menekan tombol muat ulang akan mengirim ulang data dan dapat
    menyimpan baris yang sama dua kali.
15. `hasMany` menyatakan satu baris memiliki banyak baris lain, misalnya satu
    kategori memiliki banyak barang. `belongsTo` adalah kebalikannya, misalnya
    satu barang dimiliki satu kategori. `belongsToMany` menyatakan hubungan
    banyak ke banyak melalui tabel pivot, misalnya satu barang dipasok banyak
    pemasok dan satu pemasok memasok banyak barang melalui tabel
    `barang_pemasok`.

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

e. Menyiapkan Bootstrap sebagai berkas lokal

Tampilan halaman pada Modul 3 baru memakai CSS seadanya, sehingga tabel dan form
belum tertata dan tombol tampil sebagai kotak bawaan peramban. Modul 4
memperbaikinya dengan Bootstrap 5.3.3. Berkas Bootstrap disimpan di dalam
proyek, bukan diambil dari jaringan, supaya aplikasi tetap tampil rapi ketika
komputer laboratorium tidak terhubung internet.

```text
public/vendor/bootstrap.min.css
public/vendor/bootstrap.bundle.min.js
```

Kedua berkas itu dimuat sekali pada layout, sehingga seluruh halaman yang
memakai layout tersebut langsung memperoleh gaya yang sama.

```blade
{{-- resources/views/layouts/app.blade.php --}}
<link rel="stylesheet" href="{{ asset('vendor/bootstrap.min.css') }}">
...
<script src="{{ asset('vendor/bootstrap.bundle.min.js') }}"></script>
```

Berkas `bootstrap.bundle.min.js` diperlukan, bukan `bootstrap.min.js`, karena
hanya versi bundle memuat Popper. Tanpa Popper, menu navbar yang mengecil pada
layar sempit dan tombol penutup alert tidak berfungsi.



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

[GAMBAR 4.5 — Tangkapan layar editor kode yang menampilkan isi berkas
StoreBarangRequest.php berisi aturan validasi dan pesan galat berbahasa
Indonesia]
Gambar 4.5 Validasi Form

Metode `authorize()` menentukan siapa yang boleh menjalankan permintaan. Proyek
inventaris belum memiliki autentikasi (materi Modul 5), sehingga seluruh
permintaan diizinkan. Metode `messages()` menyediakan pesan berbahasa Indonesia
untuk setiap aturan yang gagal, sedangkan `attributes()` memberi nama atribut
yang dipakai Laravel saat menyusun pesan bawaan.

Aturan `exists:kategori,id` memeriksa bahwa nilai `id_kategori` benar-benar ada
pada tabel `kategori`. Aturan `unique:barang,kode_barang` memeriksa bahwa kode
yang dikirim belum dipakai baris lain pada tabel `barang`.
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
    <div class="alert alert-danger" role="alert">
        <h6 class="alert-heading fw-bold mb-2">Periksa kembali isian berikut:</h6>
        <ul class="mb-0 ps-3">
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
<label for="kode_barang" class="form-label">Kode Barang</label>
<input type="text" class="form-control @error('kode_barang') is-invalid @enderror"
       id="kode_barang" name="kode_barang"
       value="{{ old('kode_barang', $barang->kode_barang) }}"
       minlength="3" maxlength="20" required>
@error('kode_barang')
    <div class="invalid-feedback">{{ $message }}</div>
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

================================================================================
1.4.4  Delete Data
================================================================================

a. Perintah DELETE pada SQL

Penghapusan baris memakai perintah `DELETE` dengan klausa `WHERE`. Sama seperti
`UPDATE`, penghapusan tanpa `WHERE` membuang seluruh isi tabel.

```sql
DELETE FROM barang WHERE kode_barang = 'BRG-020';
```

Beberapa baris dapat dihapus sekaligus memakai operator `IN`, atau berdasarkan
rentang memakai `BETWEEN`.

```sql
DELETE FROM barang WHERE id IN (20, 21, 22);
DELETE FROM barang WHERE id BETWEEN 20 AND 22;
```

Penghapusan berdasarkan kondisi gabungan memakai operator logika. Sama seperti
pada `UPDATE`, `OR` memperluas sasaran sehingga tanda kurung wajib dipakai bila
kondisinya dicampur.

```sql
-- hanya barang berkategori 2 yang stoknya nol
DELETE FROM barang WHERE id_kategori = 2 AND stok = 0;

-- barang berkategori 1 atau yang stoknya nol
DELETE FROM barang WHERE id_kategori = 1 OR stok = 0;

-- bentuk aman untuk kondisi campuran
DELETE FROM barang WHERE id_kategori = 2 AND (stok = 0 OR stok IS NULL);
```

Kondisi gabungan memakai operator logika. Perhatikan bahwa `DELETE` hanya
menghapus baris, tidak mengembalikan datanya; karena itu jalankan `SELECT`
dengan kondisi yang sama sebelum perintah `DELETE` dijalankan.

b. Hard delete dan soft delete

Hard delete membuang baris dari tabel secara permanen. Soft delete hanya
mengisi kolom `deleted_at`, sehingga baris tetap berada di tabel tetapi
disaring dari kueri biasa.

| Aspek | Hard delete | Soft delete |
|---|---|---|
| Perintah | `DELETE FROM` | `UPDATE ... SET deleted_at` |
| Data di tabel | Hilang | Tetap ada |
| Dapat dipulihkan | Tidak | Ya, dengan `restore()` |
| Kueri biasa | Baris tidak ditemukan | Baris tersaring otomatis |
| Pemakaian | Data salah input permanen | Data yang mungkin dibutuhkan kembali |

Pada aplikasi inventaris, soft delete lebih tepat untuk penghapusan yang
dilakukan pengguna, karena kekeliruan menghapus masih dapat diperbaiki tanpa
memulihkan cadangan basis data.

[GAMBAR 4.11 — Tangkapan layar editor kode yang menampilkan isi berkas migrasi
penambahan kolom deleted_at pada tabel barang]
Gambar 4.11 Delete Data

c. Mengaktifkan soft delete pada model

Soft delete diaktifkan dengan menambahkan trait `SoftDeletes` pada model.
Kolom `deleted_at` dibuat lewat `$table->softDeletes()` pada migrasi.

```php
<?php
// app/Models/Barang.php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\SoftDeletes;

class Barang extends Model
{
    use SoftDeletes;

    protected $table = 'barang';
    public $timestamps = false;
```

Setelah trait itu dipasang, `delete()` tidak lagi menjalankan `DELETE FROM`,
melainkan mengisi kolom `deleted_at` dengan waktu sekarang. Seluruh kueri biasa
otomatis menambahkan syarat `deleted_at IS NULL`, sehingga baris yang terhapus
hilang dari daftar tanpa mengubah satu baris pun pada view.

[GAMBAR 4.12 — Tangkapan layar halaman Sampah Barang yang menampilkan satu baris
barang terhapus beserta kolom Dihapus Pada dan tombol Pulihkan]
Gambar 4.12 Delete Data

d. Menghapus, menampilkan sampah, dan memulihkan

Penghapusan dilakukan pada objek model hasil route model binding. Kode barang
disimpan lebih dahulu karena setelah `delete()` objek masih dapat dibaca, tetapi
menyimpannya di awal membuat pesan tidak bergantung pada keadaan objek.

```php
public function destroy(Barang $barang)
{
    $kode = $barang->kode_barang;

    $barang->delete();

    return redirect('/barang')->with(
        'status',
        'Barang ' . $kode . ' dipindahkan ke sampah dan masih dapat dipulihkan.'
    );
}
```

Daftar barang terhapus diambil dengan `onlyTrashed()`. Untuk mengambil seluruh
baris termasuk yang terhapus dipakai `withTrashed()`, dan untuk membuang
permanen dipakai `forceDelete()`.

```php
public function sampah()
{
    $barang = Barang::onlyTrashed()
        ->with('kategori')
        ->orderByDesc('deleted_at')
        ->get();

    return view('barang.sampah', compact('barang'));
}
```

Pemulihan tidak dapat memakai route model binding, karena binding otomatis
menyaring baris bertanda terhapus sehingga id barang di sampah berakhir 404.
Pencarian dilakukan manual dengan `onlyTrashed()`.

```php
public function pulihkan(int $id)
{
    $barang = Barang::onlyTrashed()->findOrFail($id);

    $barang->restore();

    return redirect('/barang/sampah')->with(
        'status',
        'Barang ' . $barang->kode_barang . ' berhasil dipulihkan dari sampah.'
    );
}
```

Rute pemulihan didaftarkan dengan pembatas angka supaya hanya menerima id
berupa digit.

```php
Route::post('/barang/{id}/pulihkan', [BarangController::class, 'pulihkan'])->whereNumber('id');
```

Urutan pendaftaran rute juga penting. Rute `/barang/sampah` harus ditulis
sebelum `/barang/{barang}`, karena Laravel mencocokkan rute sesuai urutan
pendaftaran; bila terbalik, kata "sampah" akan dibaca sebagai id barang dan
halaman berakhir 404.

Pada pengujian, penghapusan BRG-020 menghasilkan pesan "Barang BRG-020
dipindahkan ke sampah dan masih dapat dipulihkan.", baris itu hilang dari daftar
utama, kolom `deleted_at` terisi 2026-10-17 23:11:41, dan baris tersebut muncul
di halaman sampah. Setelah pemulihan, kolom `deleted_at` kembali NULL dan barang
muncul lagi pada halaman kedua daftar.

[GAMBAR 4.13 — Tangkapan layar sesi Tinker yang menampilkan jumlah baris sebelum
dan sesudah penghapusan lunak beserta nilai kolom deleted_at]
Gambar 4.13 Delete Data

e. Hard delete dalam diagram

Diagram berikut membandingkan keadaan tabel pada kedua cara penghapusan.
Kotak atas memperlihatkan baris yang benar-benar hilang setelah hard delete,
sedangkan kotak bawah memperlihatkan baris yang tetap ada dengan kolom
`deleted_at` terisi setelah soft delete.

[GAMBAR 4.14 — Diagram perbandingan hard delete dan soft delete yang
memperlihatkan keadaan baris tabel sebelum dan sesudah masing-masing cara]
Gambar 4.14 Delete Data

f. Penanganan relasi dengan foreign key

Foreign key menentukan apa yang terjadi pada baris anak ketika baris induk
dihapus. Perilaku itu diatur oleh opsi `ON DELETE` pada constraint.

| Opsi | Perilaku saat baris induk dihapus |
|---|---|
| RESTRICT | Penghapusan ditolak selama masih ada baris anak |
| CASCADE | Baris anak ikut dihapus |
| SET NULL | Kolom foreign key pada baris anak diisi NULL |

Pada tabel `barang`, constraint `fk_barang_kategori` memakai perilaku bawaan
MySQL, yaitu RESTRICT. Kategori yang masih memiliki barang tidak dapat dihapus
sebelum barangnya dipindahkan atau dihapus. Pada tabel pivot `barang_pemasok`,
kedua foreign key memakai `cascadeOnDelete()`, sehingga baris pivot ikut hilang
ketika barang atau pemasoknya dihapus permanen.

Perlu diperhatikan bahwa soft delete tidak menjalankan aturan foreign key,
karena tidak ada baris yang benar-benar dibuang. Baris pivot milik barang yang
di-soft delete tetap ada sampai barang itu dihapus permanen dengan
`forceDelete()`.


g. Praktik terbaik dalam penghapusan data

Penghapusan sebaiknya selalu didahului pemeriksaan sasaran dengan `SELECT`
memakai kondisi yang sama. Untuk data yang dihapus pengguna, pakai soft delete
agar kekeliruan masih dapat diperbaiki; sisakan `forceDelete()` untuk data uji
atau data yang memang wajib dibuang permanen. Penghapusan yang melibatkan
beberapa tabel dibungkus transaksi agar tidak ada keadaan setengah selesai.
Sertakan flash message yang menyebut kode barang, bukan hanya "Data berhasil
dihapus", supaya pengguna tahu baris mana yang terpengaruh.

Kesalahan yang paling sering terjadi adalah menulis `DELETE FROM barang` tanpa
`WHERE` sehingga seluruh isi tabel hilang, dan mengira soft delete ikut
menghapus baris pivot. Baris pivot baru terhapus ketika barang benar-benar
dibuang permanen, karena hanya saat itulah aturan foreign key dijalankan.


================================================================================
1.4.5  Pengenalan Flash Message
================================================================================

a. Konsep dasar dan alasan pemakaian session

Flash message adalah pesan singkat yang ditampilkan satu kali setelah sebuah
aksi dijalankan, misalnya konfirmasi bahwa data berhasil disimpan. Pesan itu
disimpan di session dengan masa hidup satu permintaan, lalu dihapus otomatis
setelah ditampilkan.

Pesan tidak dapat dikirim sebagai variabel biasa ke view karena pengubahan data
diakhiri dengan pengalihan halaman. Pengalihan membuat peramban mengirim
permintaan baru, sehingga seluruh variabel dari permintaan sebelumnya sudah
tidak ada. Session bertahan lintas permintaan, sehingga pesan dari permintaan
POST masih dapat dibaca pada permintaan GET berikutnya.

Pola ini disebut POST–Redirect–GET. Bila form POST langsung mengembalikan view,
halaman terakhir yang dipegang peramban adalah hasil POST, sehingga menekan
tombol muat ulang akan mengirim ulang data dan berpotensi menyimpan baris yang
sama dua kali.

b. Jenis-jenis flash message

Pesan sementara dibedakan menurut maksudnya, dan tiap jenis biasanya memakai
kunci session serta warna tampilan sendiri.

| Jenis | Kunci session | Isi | Contoh pada proyek |
|---|---|---|---|
| Berhasil | status | aksi selesai | Barang BRG-020 berhasil diperbarui. |
| Galat | galat | aksi gagal | Barang tidak dapat dihapus karena masih dipakai. |
| Peringatan | peringatan | aksi selesai dengan catatan | Stok barang ini sudah di bawah batas minimum. |
| Informasi | info | keterangan tanpa tindakan | Data ditampilkan dari halaman kedua. |
| Galat validasi | errors | hasil pemeriksaan kolom | Kode barang minimal 3 karakter. |

Kunci `errors` berbeda dari empat kunci lainnya karena tidak ditulis manual oleh
Controller, melainkan diisi mesin validasi Laravel.

c. Anatomi sebuah pesan flash

Satu pesan flash terdiri atas empat bagian: kunci session sebagai alamat pesan,
isi pesan berupa kalimat, jenis yang menentukan gaya tampilan, dan masa hidup
satu permintaan. Pada implementasinya, keempat bagian itu terlihat pada
pemanggilan penulisan dan pembacaan pesan.

```php
// penulisan: kunci 'status' + isi pesan
return redirect('/barang')->with('status', 'Barang BRG-020 berhasil diperbarui.');
```

```blade
{{-- pembacaan: kunci yang sama + kelas alert menurut jenisnya --}}
@if (session('status'))
    <div class="alert alert-success" role="alert">{{ session('status') }}</div>
@endif
```

Kelas `alert-success` itulah yang menentukan warna hijau, sedangkan `alert-danger`
menentukan warna merah. Karena kunci session dan kelas alert berpasangan,
menambah jenis pesan baru cukup menambah satu pasangan kunci dan satu baris pada
peta kelas di komponen.

d. Implementasi flash message pada PHP native

Sebelum memakai Laravel, penting melihat bahwa mekanisme ini dibangun dari
session biasa. Pada PHP native, pesan disimpan ke `$_SESSION`, lalu dihapus
setelah dibaca.

```php
<?php
// menyimpan pesan sebelum pengalihan
session_start();
$_SESSION['status'] = 'Barang BRG-020 berhasil diperbarui.';
header('Location: /barang.php');
exit;
```

```php
<?php
// membaca lalu menghapus pesan
session_start();
if (isset($_SESSION['status'])) {
    $pesan = $_SESSION['status'];
    unset($_SESSION['status']);
    echo '<div class="alert alert-success" role="alert">' . htmlspecialchars($pesan) . '</div>';
}
```

Pemanggilan `unset()` itulah yang membuat pesan hanya tampil sekali.
`htmlspecialchars()` wajib dipakai karena isi pesan dapat memuat teks dari data
pengguna. Laravel melakukan kedua pekerjaan itu secara otomatis: `with()`
menyimpan pesan, dan `session()` menghapusnya setelah dibaca.

e. Menulis flash message dari Controller

Pesan ditulis dengan merangkai `with()` pada objek pengalihan. Argumen pertama
adalah kunci session, argumen kedua isi pesannya.

```php
return redirect('/barang')->with(
    'status',
    'Barang ' . $barang->kode_barang . ' berhasil diperbarui.'
);
```

Kunci `status` dipakai untuk pesan berhasil, sedangkan kunci `galat` dipakai
untuk pesan kegagalan yang bukan kesalahan validasi. Pemisahan kunci itu membuat
tampilan pesan berhasil dan pesan galat dapat dibedakan warnanya.

f. Menampilkan pesan di Blade

Pesan dibaca dari session memakai kunci yang sama. Karena hanya ditampilkan
sekali, pembacaan dilakukan dengan `session($tipe)` tanpa menyimpan ulang
nilainya.

```blade
{{-- resources/views/components/pesan.blade.php --}}
@props(['tipe' => 'status'])

@php
    // Pemetaan kunci session ke kelas alert Bootstrap.
    $kelas = [
        'status' => 'alert-success',
        'galat' => 'alert-danger',
        'peringatan' => 'alert-warning',
        'info' => 'alert-info',
    ][$tipe] ?? 'alert-secondary';
@endphp

@if (session($tipe))
    <div class="alert {{ $kelas }} alert-dismissible fade show" role="alert">
        {{ session($tipe) }}
        <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Tutup"></button>
    </div>
@endif
```

Komponen itu dipasang sekali pada layout, sehingga seluruh halaman yang memakai
layout tersebut memperoleh pesan tanpa menambah kode pada setiap view.

```blade
{{-- resources/views/layouts/app.blade.php --}}
<x-pesan tipe="status" />
<x-pesan tipe="galat" />

{{-- Ringkasan galat validasi: objek $errors dibagikan ke seluruh view --}}
<x-galat-validasi />
```

[GAMBAR 4.15 — Tangkapan layar editor kode yang menampilkan isi berkas layout
app.blade.php beserta pemasangan komponen pesan dan ringkasan galat validasi]
Gambar 4.15 Pengenalan Flash Message

g. Flash message untuk kesalahan validasi

Kesalahan validasi tidak ditulis manual oleh Controller. Laravel menyimpannya
sendiri pada session dengan kunci `errors` ketika pengalihan balik ke form
dijalankan. Objek `$errors` selalu tersedia di view, sehingga pesan dapat
ditampilkan per kolom dengan `@error` atau seluruhnya dengan `$errors->all()`.

Perbedaan pentingnya: `with('status', ...)` adalah pesan yang ditulis sendiri
oleh Controller, sedangkan `$errors` adalah pesan yang dihasilkan mesin validasi.
Keduanya memakai session, tetapi kuncinya berbeda.

h. Flash message yang dapat dipakai ulang

Komponen `<x-pesan>` adalah contoh pesan yang dapat dipakai ulang. Seluruh view
memanggil komponen yang sama, sehingga bentuk dan kelas CSS pesan konsisten.
Pesan juga dapat dipertahankan satu putaran lagi memakai `reflash()` atau
disimpan lebih lama dengan `now()->addMinutes(10)` pada session, tetapi untuk
kebutuhan praktikum bentuk satu permintaan sudah memadai.

Pada pengujian, penambahan BRG-020 menampilkan pesan "Barang BRG-020 — Penghapus
Papan Tulis berhasil ditambahkan.", pengubahan menampilkan "Barang BRG-020
berhasil diperbarui.", penghapusan menampilkan "Barang BRG-020 dipindahkan ke
sampah dan masih dapat dipulihkan.", dan pemulihan menampilkan "Barang BRG-020
berhasil dipulihkan dari sampah.". Keempat pesan muncul sekali dan hilang
setelah halaman dimuat ulang.

[GAMBAR 4.16 — Tangkapan layar halaman Daftar Barang yang memperlihatkan pesan
berhasil penambahan barang pada bagian atas halaman]
Gambar 4.16 Pengenalan Flash Message

[GAMBAR 4.17 — Diagram alur perjalanan flash message dari pengiriman form,
penyimpanan pada session, pengalihan halaman, sampai pesan ditampilkan sekali
lalu dihapus]
Gambar 4.17 Pengenalan Flash Message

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

================================================================================
1.5  LATIHAN JURNAL
================================================================================

Studi kasus: MENGUBAH, MENGHAPUS, DAN MEMULIHKAN DATA BARANG INVENTARIS

Lanjutkan proyek inventaris-laravel beserta tabel warisan pada db_inventaris.
Laporan memuat perubahan source, keluaran perintah, dan tangkapan layar halaman.

Tugas 1 — Memeriksa prasyarat dan memindahkan validasi ke Form Request

1. Jalankan php artisan migrate:status dan pastikan tiga migrasi Modul 4
   berstatus Ran.
2. Pindahkan aturan validasi penambahan barang dari method store() ke kelas
   StoreBarangRequest; sertakan pesan galat berbahasa Indonesia.
3. Buat kelas UpdateBarangRequest yang mewarisi StoreBarangRequest dan hanya
   mengganti aturan kode_barang memakai Rule::unique()->ignore().
4. Buktikan pengiriman data tidak valid ditolak dan tidak menambah baris pada
   tabel barang.

Jawaban Tugas 1 — Memeriksa prasyarat dan memindahkan validasi ke Form Request

Status migrasi pada proyek penyusun memperlihatkan ketiga migrasi Modul 4
berada pada batch yang sama dan berstatus Ran, yaitu
`2026_09_29_100000_add_deleted_at_to_barang_table`,
`2026_09_29_100100_create_pemasok_table`, dan
`2026_09_29_100200_create_barang_pemasok_table`. Migrasi Modul 1 sampai Modul 3
tetap berstatus Ran dan tidak dijalankan ulang, sehingga tabel warisan tidak
tersentuh.

Aturan validasi dipindahkan ke `app/Http/Requests/StoreBarangRequest.php`
dengan enam aturan dan pesan Indonesia, lalu Controller hanya memanggil
`$request->validated()`.

```php
public function store(StoreBarangRequest $request)
{
    $data = $request->validated();

    $barang = Barang::create($data);

    return redirect('/barang')->with(
        'status',
        'Barang ' . $barang->kode_barang . ' — ' . $barang->nama_barang . ' berhasil ditambahkan.'
    );
}
```

Kelas `UpdateBarangRequest` mewarisi seluruh aturan dan pesan dari
`StoreBarangRequest`, kemudian hanya mengganti aturan `kode_barang`.

```php
class UpdateBarangRequest extends StoreBarangRequest
{
    public function rules(): array
    {
        $barang = $this->route('barang');

        return array_merge(parent::rules(), [
            'kode_barang' => [
                'required', 'string', 'min:3', 'max:20',
                Rule::unique('barang', 'kode_barang')->ignore($barang?->id),
            ],
        ]);
    }
}
```

Bukti penolakan data tidak valid: pengiriman form kosong menghasilkan enam
pesan sekaligus, yaitu kode barang wajib diisi, nama barang minimal 3 karakter,
kategori yang dipilih tidak terdaftar pada tabel kategori, stok tidak boleh
bernilai negatif, satuan wajib diisi, dan harga harus berupa angka. Jumlah baris
tabel `barang` tetap 19 sebelum dan sesudah pengiriman itu, sehingga tidak ada
baris yang tersimpan. Nilai yang sudah sah tetap terisi pada form karena view
memakai `old()`.

[GAMBAR 4.24 — Tangkapan layar halaman Daftar Barang hasil pencarian yang
memperlihatkan satu baris barang baru setelah penyimpanan berhasil]
Gambar 4.24 Output Latihan Jurnal — Baris Baru Hasil Penambahan

Tugas 2 — Mengubah data barang dengan aturan unique yang disesuaikan

1. Tambahkan rute GET /barang/{barang}/edit dan PUT /barang/{barang}.
2. Tambahkan method edit() dan update() pada Controller memakai route model
   binding serta UpdateBarangRequest.
3. Buktikan penyimpanan tanpa mengganti kode barang tetap berhasil.
4. Buktikan penggantian kode menjadi milik barang lain ditolak dan kode di
   basis data tidak berubah.

Jawaban Tugas 2 — Mengubah data barang dengan aturan unique yang disesuaikan

Rute pengubahan didaftarkan memakai parameter `{barang}` agar route model
binding mengisi objek model secara otomatis.

```php
Route::get('/barang/{barang}/edit', [BarangController::class, 'edit']);
Route::put('/barang/{barang}', [BarangController::class, 'update']);
```

Form ubah mengirim POST dengan kolom `_method` bernilai PUT, karena elemen form
HTML hanya mengenal GET dan POST.

```blade
<form method="POST" action="{{ url('/barang/' . $barang->id) }}">
    @csrf
    @method('PUT')
```

Method `update()` hanya menyimpan kolom hasil validasi, sehingga kolom lain yang
mungkin disisipkan ke dalam permintaan tidak ikut tersimpan.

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

Bukti pertama: barang uji BRG-020 yang semula bernama "Penghapus Papan Tulis"
dengan stok 30 dan harga Rp7.500 diubah menjadi "Penghapus Papan Tulis Besar"
dengan stok 35 dan harga Rp8.000 tanpa mengganti kode. Penyimpanan berhasil
dengan pesan "Barang BRG-020 berhasil diperbarui." dan nilai baru terbaca pada
basis data. Tanpa `ignore($barang->id)`, penyimpanan itu akan ditolak karena
kode yang dikirim dianggap duplikat dirinya sendiri.

Bukti kedua: ketika kode diubah menjadi BRG-002 yang sudah dipakai barang lain,
muncul pesan "Kode barang sudah dipakai, gunakan kode lain." dan kode pada basis
data tetap BRG-020. Pengujian `/barang/9999` menghasilkan HTTP 404 karena route
model binding tidak menemukan baris dengan id tersebut.

[GAMBAR 4.25 — Tangkapan layar halaman Daftar Barang hasil pencarian yang
memperlihatkan nama, stok, dan harga barang setelah diubah]
Gambar 4.25 Output Latihan Jurnal — Data Barang Setelah Diubah

Tugas 3 — Menghapus lunak, menampilkan sampah, dan memulihkan data

1. Aktifkan trait SoftDeletes pada model Barang dan tambahkan kolom deleted_at
   lewat migrasi.
2. Tambahkan method destroy() yang menghapus lunak beserta flash message.
3. Tambahkan halaman /barang/sampah memakai onlyTrashed() dan method pulihkan()
   memakai onlyTrashed()->findOrFail().
4. Buktikan kolom deleted_at terisi setelah penghapusan, baris muncul di
   halaman sampah, dan kembali NULL setelah pemulihan.

Jawaban Tugas 3 — Menghapus lunak, menampilkan sampah, dan memulihkan data

Penghapusan lunak diaktifkan dengan trait `SoftDeletes` pada model Barang.
Setelah trait itu dipasang, `delete()` mengisi kolom `deleted_at` alih-alih
menjalankan `DELETE FROM`, dan seluruh kueri biasa otomatis menambahkan syarat
`deleted_at IS NULL`.

```php
public function destroy(Barang $barang)
{
    $kode = $barang->kode_barang;

    $barang->delete();

    return redirect('/barang')->with(
        'status',
        'Barang ' . $kode . ' dipindahkan ke sampah dan masih dapat dipulihkan.'
    );
}
```

Halaman sampah mengambil baris terhapus dengan `onlyTrashed()`, sedangkan
pemulihan tidak memakai route model binding karena binding otomatis menyaring
baris terhapus sehingga id barang di sampah akan berakhir 404.

```php
public function pulihkan(int $id)
{
    $barang = Barang::onlyTrashed()->findOrFail($id);

    $barang->restore();

    return redirect('/barang/sampah')->with(
        'status',
        'Barang ' . $barang->kode_barang . ' berhasil dipulihkan dari sampah.'
    );
}
```

Rute `/barang/sampah` didaftarkan sebelum `/barang/{barang}`. Bila urutannya
terbalik, kata "sampah" dibaca Laravel sebagai id barang dan halaman berakhir
404.

```php
Route::get('/barang/sampah', [BarangController::class, 'sampah']);
Route::post('/barang/{id}/pulihkan', [BarangController::class, 'pulihkan'])->whereNumber('id');
Route::get('/barang/{barang}', [BarangController::class, 'show']);
```

Bukti pengujian: setelah penghapusan, muncul pesan "Barang BRG-020 dipindahkan
ke sampah dan masih dapat dipulihkan.", baris itu hilang dari daftar utama,
kolom `deleted_at` terisi `2026-10-17 23:11:41`, dan baris tersebut tampil pada
halaman sampah beserta tombol Pulihkan. Setelah pemulihan dijalankan, muncul
pesan "Barang BRG-020 berhasil dipulihkan dari sampah.", kolom `deleted_at`
kembali NULL, barang muncul lagi pada halaman kedua daftar, dan halaman sampah
kembali kosong.

[GAMBAR 4.26 — Tangkapan layar halaman Daftar Barang yang memperlihatkan pesan
berhasil penghapusan lunak dan baris barang yang sudah hilang dari daftar]
Gambar 4.26 Output Latihan Jurnal — Pesan Berhasil Penghapusan Lunak

Tugas 4 — Menampilkan relasi dan mengukur jumlah kueri

1. Tambahkan relasi kategori() pada model Barang dan barang() pada model
   Kategori, serta pemasok() pada model Barang dan barang() pada model Pemasok.
2. Tampilkan nama kategori pada daftar barang dan daftar pemasok pada halaman
   detail barang.
3. Ukur jumlah kueri daftar barang dengan dan tanpa eager loading memakai
   DB::getQueryLog().
4. Buktikan jumlah kueri tidak bertambah ketika jumlah baris bertambah.

Jawaban Tugas 4 — Menampilkan relasi dan mengukur jumlah kueri

Nama kolom kunci asing ditulis eksplisit karena tabel warisan memakai
`id_kategori`, bukan `kategori_id` seperti konvensi Eloquent.

```php
// app/Models/Kategori.php
public function barang(): HasMany
{
    return $this->hasMany(Barang::class, 'id_kategori');
}

// app/Models/Barang.php
public function kategori(): BelongsTo
{
    return $this->belongsTo(Kategori::class, 'id_kategori');
}

public function pemasok(): BelongsToMany
{
    return $this->belongsToMany(Pemasok::class, 'barang_pemasok', 'barang_id', 'pemasok_id')
        ->withPivot('harga_beli')
        ->withTimestamps();
}
```

Controller memuat relasi bersama kueri utamanya memakai `with('kategori')`,
sehingga view dapat membaca `$item->kategori->nama_kategori` tanpa kueri
tambahan per baris.

```php
$barang = Barang::query()
    ->with('kategori')
    ->orderBy($urut, $arah)
    ->paginate(10)
    ->withQueryString();
```

Pengukuran jumlah kueri dilakukan dengan pencatat kueri Laravel.

```php
DB::enableQueryLog();

$barang = Barang::orderBy('kode_barang')->limit(10)->get();
foreach ($barang as $item) {
    $namaKategori = $item->kategori->nama_kategori;
}
echo count(DB::getQueryLog());
```

Hasil pengukuran pada proyek penyusun: sepuluh baris barang tanpa eager loading
mengirim 11 kueri, yaitu satu kueri daftar ditambah sepuluh kueri kategori.
Dengan `with('kategori')` jumlahnya turun menjadi 2 kueri. Untuk seluruh 19
baris, bentuk tanpa eager loading mengirim 20 kueri sedangkan bentuk dengan
eager loading tetap 2 kueri, sehingga jumlah kueri tidak lagi bertambah
mengikuti jumlah baris.

Halaman detail memuat relasi setelah model ditemukan. Barang BRG-001 menampilkan
kategori Alat Tulis, nilai persediaan Rp1.375.000, serta dua pemasok yaitu
PT Sinar Alat Kantor dengan harga beli Rp48.000 dan CV Sumber Office Supply
dengan harga beli Rp49.500. Harga beli itu dibaca dari kolom tambahan tabel
pivot melalui properti `pivot`.

```php
public function show(Barang $barang)
{
    $barang->load(['kategori', 'pemasok']);

    return view('barang.show', compact('barang'));
}
```

Tabel pengujian:

URL | Jenis Rute | Yang Harus Tampil
----+---------------------+-----------------------------------------------------
/barang | GET web | Daftar sepuluh baris beserta nama kategori dan navigasi halaman
/barang/1 | GET web | Detail barang, nama kategori, dan tabel dua pemasok beserta harga beli
/barang/1/edit | GET web | Form ubah berisi nilai barang yang sudah terisi sebelumnya
/barang/9999 | GET web | Halaman 404 karena id tidak ditemukan
/barang | PUT web | Data berubah dengan pesan berhasil; kode milik barang lain ditolak
/barang/sampah | GET web | Hanya baris bertanda terhapus beserta kolom Dihapus Pada
/barang/{id}/pulihkan | POST web | Baris kembali aktif dan halaman sampah menjadi kosong
/kategori | GET web | Tiga kategori beserta jumlah barang pada masing-masing baris

Catatan: uji dengan php artisan serve pada port 8000. Barang uji BRG-020 dipakai
untuk seluruh pengujian pada modul ini, lalu dihapus permanen memakai
forceDelete() setelah pengujian selesai agar keadaan basis data kembali menjadi
19 barang dengan total stok 438 seperti akhir Modul 3. Bila halaman menampilkan
galat koneksi basis data, periksa kembali blok DB_ pada .env lalu jalankan
php artisan config:clear.


================================================================================
1.6  TUGAS AKHIR
================================================================================

Kerjakan soal berikut pada proyek inventaris-laravel yang sama. Jawab dengan
kalimat sendiri, bukan dengan menyalin ulang kode dari Dasar Teori. Kumpulkan
jawaban dalam satu berkas, misalnya format .docx atau .pdf, lalu serahkan
kepada asisten praktikum pada akhir sesi.

Soal 1 — Penghapusan data dan akibatnya pada laporan (esai)

Pada proyek inventaris, seorang staf menghapus satu barang yang ternyata masih
memiliki catatan pemasok pada tabel pivot. Jelaskan apa yang terjadi bila
penghapusan itu dilakukan dengan soft delete dan apa yang terjadi bila
dilakukan dengan forceDelete(), ditinjau dari isi tabel barang, isi tabel
barang_pemasok, dan angka pada halaman Laporan Stok. Jelaskan juga mengapa
angka total stok pada laporan dapat berubah setelah penghapusan lunak, padahal
tidak ada baris yang benar-benar dibuang dari tabel.

Jawaban Soal 1 — Penghapusan data dan akibatnya pada laporan

Bila barang dihapus dengan soft delete, baris pada tabel `barang` tidak hilang.
Kolom `deleted_at` diisi waktu penghapusan, sedangkan kolom lain tetap seperti
semula, termasuk stok dan harga. Baris pada tabel `barang_pemasok` juga tetap
utuh, karena soft delete tidak menjalankan perintah `DELETE` sehingga aturan
foreign key tidak pernah diperiksa. Akibatnya, dari sudut pandang basis data
hubungan barang dengan pemasoknya masih ada, tetapi hubungan itu tidak lagi
terlihat melalui Eloquent karena kueri relasi memakai model Barang yang sudah
menyaring baris bertanda terhapus.

Bila penghapusan dilakukan dengan `forceDelete()`, baris benar-benar dibuang
dari tabel `barang`. Pada saat itu aturan `cascadeOnDelete()` pada foreign key
`barang_id` di tabel `barang_pemasok` dijalankan, sehingga seluruh baris pivot
milik barang tersebut ikut terhapus. Hubungan dengan pemasok hilang, dan pemasok
yang tadinya memasok barang itu tidak lagi memiliki catatan pasokan untuk barang
tersebut. Perbedaan ini penting ketika suatu saat data pemasok perlu ditelusuri
kembali: setelah forceDelete, jejaknya tidak dapat dipulihkan tanpa memulihkan
cadangan basis data.

Angka pada halaman Laporan Stok berubah setelah penghapusan lunak karena laporan
tersebut disusun dari kueri agregat yang hanya membaca baris aktif. Laporan
memakai `DB::table('barang')` dengan `COUNT()` dan `SUM(stok)`, dan kueri itu
tidak menyertakan syarat `deleted_at IS NULL`, sehingga baris terhapus justru
masih terhitung. Sebaliknya, laporan yang disusun memakai model Eloquent
otomatis menyaring baris terhapus, sehingga jumlah jenis dan total stok
berkurang walaupun barisnya masih ada di tabel.

Keadaan yang tampak bertentangan itu sebenarnya bukan kesalahan, melainkan
akibat dua sumber kueri yang berbeda aturan penyaringannya. Karena itu laporan
yang memakai Query Builder harus menulis syarat `whereNull('deleted_at')`
sendiri agar angkanya sebanding dengan daftar barang yang dilihat pengguna.
Tanpa syarat itu, total stok pada laporan bisa lebih besar daripada jumlah stok
pada daftar barang, dan selisihnya berasal dari barang yang sudah dipindahkan ke
sampah.

[GAMBAR 4.27 — Tangkapan layar halaman Daftar Barang hasil pencarian setelah
barang uji dihapus permanen, memperlihatkan tidak ada baris yang cocok]
Gambar 4.27 Output Tugas Akhir — Daftar Barang Setelah Penghapusan Permanen

[GAMBAR 4.28 — Tangkapan layar halaman Sampah Barang yang memperlihatkan pesan
berhasil pemulihan dan daftar sampah yang sudah kosong]
Gambar 4.28 Output Tugas Akhir — Pemulihan Data dari Sampah

Soal 2 — Batas kemampuan validasi klien (esai)

Sebuah form barang dilengkapi atribut `required`, `minlength`, `maxlength`,
`min`, dan `max`, serta satu skrip JavaScript yang memeriksa format kode barang.
Seorang mahasiswa berpendapat bahwa dengan kedua lapisan itu validasi server
tidak diperlukan lagi. Bantahlah pendapat tersebut dengan menunjukkan cara
atribut dan skrip itu dilewati, lalu jelaskan aturan mana pada proyek inventaris
yang tidak mungkin diperiksa oleh peramban sama sekali.

Jawaban Soal 2 — Batas kemampuan validasi klien

Pendapat itu tidak dapat diterima karena seluruh pemeriksaan sisi klien berjalan
di komputer pengguna, dan pengguna memegang kendali penuh atas komputernya.
Atribut HTML5 dapat dihapus lewat alat pengembang peramban sebelum form dikirim,
JavaScript dapat dimatikan seluruhnya dari pengaturan peramban, dan permintaan
tetap dapat dikirim langsung memakai alat seperti curl tanpa membuka halaman
form sama sekali. Dalam ketiga keadaan itu, tidak ada satu pun pemeriksaan klien
yang dijalankan, tetapi server tetap menerima data dan menyimpannya bila tidak
ada pemeriksaan di sisi server.

Selain itu, validasi klien tidak memiliki akses ke data yang diperlukan untuk
sebagian aturan. Peramban tidak dapat mengetahui apakah kode barang sudah dipakai
barang lain, karena informasi itu hanya ada di tabel `barang` pada server.
Peramban juga tidak dapat memastikan bahwa kategori yang dipilih benar-benar
terdaftar, karena daftar kategori yang sah hanya diketahui basis data. Karena
itu aturan `unique:barang,kode_barang` dan `exists:kategori,id` sama sekali
tidak mungkin diperiksa di sisi klien; keduanya menuntut kueri ke basis data
yang hanya dapat dilakukan server.

Kesimpulannya, kedua lapisan itu memiliki tugas berbeda dan tidak saling
menggantikan. Validasi klien berfungsi memberi umpan balik cepat agar pengguna
tidak menunggu pengiriman data hanya untuk mengetahui satu kolom salah, sedangkan
validasi server adalah penentu terakhir apakah data boleh disimpan. Karena
server adalah pihak yang menulis ke basis data, server pula yang wajib memeriksa
ulang seluruh nilai tanpa mempercayai apa pun yang datang dari klien.

Soal 3 — Memilih bentuk kueri relasi (esai)

Pada halaman daftar kategori, seorang mahasiswa menampilkan jumlah barang dengan
cara memuat seluruh barang setiap kategori memakai `Kategori::all()` lalu
menghitung `$kategori->barang->count()` di dalam Blade. Mahasiswa lain memakai
`Kategori::withCount('barang')->get()`. Bandingkan kedua cara itu dari jumlah
kueri dan jumlah data yang diangkut, lalu tentukan cara mana yang tepat untuk
halaman tersebut dan kapan cara pertama masih dapat diterima.

Jawaban Soal 3 — Memilih bentuk kueri relasi

Cara pertama menimbulkan masalah N+1. Satu kueri dipakai untuk mengambil seluruh
kategori, lalu setiap akses `$kategori->barang` memicu satu kueri tambahan
karena relasi belum dimuat. Untuk tiga kategori, jumlah kuerinya menjadi empat,
dan untuk dua puluh kategori menjadi dua puluh satu. Selain itu, seluruh kolom
setiap barang ikut diangkut dari basis data ke PHP walaupun yang dibutuhkan
hanya jumlahnya, sehingga pemakaian memori tumbuh mengikuti jumlah barang, bukan
mengikuti jumlah kategori.

Cara kedua hanya mengirim satu kueri. `withCount('barang')` menambahkan
subkueri hitung pada kueri kategori, sehingga hasilnya berupa kolom tambahan
`barang_count` yang berisi angka. Tidak ada objek barang yang dibuat dan tidak
ada data barang yang diangkut, karena pekerjaan menghitung dilakukan MySQL.
Untuk tiga kategori pada proyek inventaris, hasilnya tetap satu kueri dengan
angka 9, 6, dan 5, yaitu jumlah barang per kategori pada keadaan data saat
pengujian.

Untuk halaman daftar kategori yang hanya menampilkan angka, cara kedua jelas
lebih tepat: satu kueri, data yang diangkut sedikit, dan kode Blade menjadi
ringkas karena hanya membaca `$kategori->barang_count`. Cara pertama masih dapat
diterima bila barang yang berelasi memang akan ditampilkan seluruhnya, misalnya
halaman kategori yang memuat daftar nama barang beserta stoknya, asalkan relasi
dimuat lebih dahulu dengan `with('barang')` agar jumlah kuerinya tetap dua.
Bentuk pertama juga wajar untuk satu baris tunggal, misalnya halaman detail satu
kategori, karena lazy loading di sana hanya menambah satu kueri.

Kesalahan yang perlu dihindari pada kedua cara adalah mengakses relasi di dalam
perulangan tanpa memuatnya lebih dahulu. Cara memeriksanya adalah mencatat jumlah
kueri memakai `DB::getQueryLog()` dan memastikan jumlahnya tidak bertambah ketika
jumlah baris bertambah. Bila jumlah kueri naik mengikuti jumlah baris, berarti
relasi masih dibaca satu per satu.
