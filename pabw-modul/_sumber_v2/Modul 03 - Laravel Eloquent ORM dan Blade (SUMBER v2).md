MODUL 3 — LARAVEL: ELOQUENT ORM DAN BLADE


================================================================================
1.1  TUJUAN
================================================================================

Setelah mengikuti praktikum ini mahasiswa diharapkan dapat:

1. Menjelaskan pemetaan kelas Model Eloquent ke tabel `kategori` dan `barang`
   pada basis data `db_inventaris`.
2. Mengambil, menyaring, mengurutkan, dan membatasi data barang memakai
   Eloquent Query Builder.
3. Menambahkan data barang secara aman dengan validasi dan `$fillable`.
4. Menyusun laporan agregat barang per kategori memakai `count()`, `sum()`,
   `groupBy()`, `having()`, dan `leftJoin()`.
5. Mengirimkan data dari Controller ke Blade dan menampilkannya dengan
   escaping yang benar beserta pagination.


================================================================================
1.2  ALAT DAN BAHAN
================================================================================

Hardware   : PC laboratorium.
Software   : Web server lokal XAMPP atau Laragon dengan PHP 8.3 (minimal 8.3.0),
             Composer 2.8 atau lebih baru, Laravel 13, MySQL 8.0, Visual Studio
             Code + ekstensi PHP Intelephense, peramban (Chrome/Firefox/Edge).
Berkas     : Modul 3 Praktikum — Laravel: Eloquent ORM dan Blade.

Proyek Lanjutan : inventaris-laravel — Sistem Inventaris Barang versi Laravel,
lanjutan Modul 2. Letakkan di dalam document root web server, misalnya
C:\xampp\htdocs\inventaris-laravel atau C:\laragon\www\inventaris-laravel.

Gunakan kembali basis data db_inventaris beserta tabel barang dan kategori dari
Modul 1 dan Modul 2. Jangan menjalankan migrasi yang menghapus atau mengganti
tabel warisan. Model Barang dan Kategori sudah ada sejak Modul 2 dan sudah
menetapkan nama tabel secara eksplisit, sehingga seluruh latihan modul ini
dikerjakan di atas data yang sama.


================================================================================
1.3  LATIHAN TUGAS PENDAHULUAN
================================================================================

Kerjakan sebelum sesi praktikum dan kumpulkan jawabannya kepada asisten
praktikum pada awal sesi.

1.  Jelaskan perbedaan Model, tabel, baris, atribut, dan Collection pada
    Eloquent.
2.  Apa perbedaan Barang::all() dengan Barang::where(...)->get() ditinjau dari
    penyaringan dan pemakaian memori?
3.  Mengapa model Barang menetapkan protected $table = 'barang'; padahal
    Eloquent sudah punya konvensi penamaan tabel?
4.  Tabel barang hanya memiliki kolom created_at. Apa akibatnya bila
    $timestamps tidak dimatikan pada model?
5.  Apa fungsi $fillable dan apa risiko meneruskan $request->all() langsung ke
    create()?
6.  Jelaskan perbedaan $fillable dan $guarded.
7.  Apa perbedaan find(), findOrFail(), first(), dan firstOrFail()?
8.  Berikan contoh kueri yang tepat memakai whereNull() dan jelaskan mengapa
    where('kolom', null) tidak menghasilkan kueri yang sama.
9.  Apa perbedaan join() dan leftJoin()? Sebutkan satu kasus inventaris yang
    menuntut leftJoin().
10. Apa perbedaan where() dan having() pada kueri yang memakai groupBy()?
11. Mengapa nilai dari input pengguna tidak boleh disisipkan ke dalam
    DB::raw()?
12. Mengapa nama kolom pengurutan tidak boleh diambil mentah dari query string,
    dan bagaimana cara mengamankannya?
13. Apa perbedaan escaping {{ $nilai }} dan {!! $nilai !!} di Blade? Sertakan
    satu contoh risiko XSS.
14. Mengapa kueri basis data sebaiknya berada di Controller atau Model, bukan
    di berkas Blade?
15. Apa fungsi withQueryString() pada paginator dan apa yang terjadi bila tidak
    dipakai?

Jawaban Latihan Tugas Pendahuluan

1.  Model adalah kelas PHP yang mewakili satu tabel, misalnya kelas Barang
    mewakili tabel `barang`. Tabel adalah wadah baris data pada basis data.
    Baris adalah satu catatan di dalam tabel, dan satu baris itu diwakili satu
    objek model. Atribut adalah kolom tabel yang dibaca sebagai properti objek,
    misalnya `$barang->nama_barang`. Collection adalah objek pembungkus hasil
    kueri yang berisi banyak model sekaligus dan masih menyediakan metode
    pengolahan seperti `map()`, `filter()`, dan `count()`.
2.  `Barang::all()` mengambil seluruh baris tabel tanpa penyaringan, sehingga
    seluruh baris menjadi objek di memori sekaligus. `Barang::where(...)->get()`
    menyaring lebih dahulu di basis data, sehingga hanya baris yang memenuhi
    kondisi yang dikirim ke aplikasi. Untuk tabel yang besar, bentuk kedua jauh
    lebih hemat memori dan waktu karena pekerjaan penyaringan dilakukan MySQL,
    bukan PHP.
3.  Eloquent memakai konvensi nama tabel bentuk jamak, sehingga kelas Barang
    akan mencari tabel `barangs`. Tabel warisan proyek ini bernama `barang`
    (bentuk tunggal), sehingga nama itu harus ditulis eksplisit pada properti
    `$table`. Tanpa itu Eloquent mencari tabel yang tidak ada dan kueri gagal
    dengan pesan `Base table or view not found`.
4.  Bila `$timestamps` dibiarkan aktif, setiap operasi penyimpanan akan mengisi
    kolom `updated_at`. Kolom itu tidak ada pada skema warisan, sehingga kueri
    `INSERT` maupun `UPDATE` gagal. Karena itu `public $timestamps = false;`
    dipasang pada model Barang.
5.  `$fillable` adalah daftar putih atribut yang boleh diisi sekaligus melalui
    `create()` atau `update()`. Risiko meneruskan `$request->all()` langsung ke
    `create()` adalah atribut yang tidak ditampilkan pada form, misalnya nilai
    primary key atau kolom internal lain, ikut tersimpan bila atribut itu
    termasuk daftar yang boleh diisi massal.
6.  Keduanya sama-sama mengatur mass assignment, tetapi berlawanan arah.
    `$fillable` adalah daftar putih: hanya atribut yang tercantum di dalamnya
    yang boleh diisi massal. `$guarded` adalah daftar hitam: atribut yang
    tercantum di dalamnya justru dilarang. Cukup pakai salah satu, dan pada
    model yang menerima input pengguna lebih aman memakai `$fillable`.
7.  `find($id)` mencari berdasarkan kunci utama dan mengembalikan model atau
    `null`, sedangkan `findOrFail($id)` melempar `ModelNotFoundException` yang
    dijawab Laravel dengan respons 404. `first()` mengambil satu baris pertama
    hasil kueri dan mengembalikan model atau `null`, sedangkan `firstOrFail()`
    melempar pengecualian yang sama bila tidak ada baris yang cocok. Bentuk
    `find` memakai kunci utama, sedangkan `first` memakai kondisi apa pun.
8.  Contoh yang tepat adalah
    `Barang::whereNull('keterangan')->get();` untuk mencari baris yang kolom
    `keterangan`-nya kosong. `where('keterangan', null)` tidak sama karena
    pembandingan dengan `null` pada SQL memakai `IS NULL`, bukan tanda sama
    dengan. Laravel menerjemahkan `whereNull()` menjadi `IS NULL`, sedangkan
    pembandingan biasa dengan nilai `null` tidak menghasilkan kueri yang
    diharapkan.
9.  `join()` hanya mengembalikan baris yang pasangan kuncinya ada di kedua
    tabel, sedangkan `leftJoin()` tetap mengembalikan seluruh baris tabel kiri
    walaupun tidak ada pasangannya di tabel kanan (kolom kanan bernilai `NULL`).
    Kasus inventaris yang menuntut `leftJoin()` adalah laporan jumlah jenis dan
    total stok per kategori: kategori yang belum memiliki barang harus tetap
    muncul dengan angka nol.
10. `where()` menyaring baris sebelum pengelompokan, sedangkan `having()`
    menyaring kelompok sesudah agregasi dihitung. Penyaringan atas hasil
    agregat, misalnya `total_stok`, harus memakai `having()` karena alias
    agregat belum ada saat baris disaring.
11. Karena `DB::raw()` diteruskan ke SQL tanpa parameter binding. Nama tabel,
    nama kolom, dan fungsi agregat aman selama ditulis pengembang, tetapi input
    pengguna yang masuk ke sana dapat mengubah bentuk kueri. Nilai dari
    pengguna harus dikirim sebagai parameter binding, bukan ditempel ke dalam
    `DB::raw()`.
12. Karena identifier SQL seperti nama kolom tidak dilindungi parameter
    binding. Bila nilainya diambil mentah dari query string, pengguna dapat
    mengirim nama kolom yang tidak ada atau menyisipkan perintah lain. Cara
    mengamankannya adalah menyimpan daftar putih kolom yang boleh diurutkan,
    memeriksa nilai yang diterima terhadap daftar itu, lalu memakai nilai baku
    bila tidak cocok.
13. `{{ $nilai }}` mengubah karakter HTML khusus menjadi entitas sebelum
    dikirim ke peramban, sehingga data ditampilkan sebagai teks biasa.
    `{!! $nilai !!}` mencetak HTML tanpa escaping. Contoh risikonya: nama barang
    berisi `<script>alert(1)</script>` yang disimpan dari form. Bila ditampilkan
    dengan `{!! !!}`, skrip itu dijalankan setiap halaman daftar dibuka; itulah
    celah Cross-Site Scripting.
14. Karena tanggung jawabnya terpisah: Controller atau Model mengambil dan
    menyiapkan data, sedangkan Blade hanya merender HTML. Pemisahan itu
    memudahkan pengujian dan pemeliharaan, serta memusatkan seluruh akses basis
    data pada satu tempat sehingga pengamanan kuerinya lebih mudah diperiksa.
15. `withQueryString()` menambahkan parameter query string yang sedang aktif
    pada setiap tautan halaman paginator. Tanpa itu, filter seperti
    `tersedia=1` akan hilang saat pengguna berpindah halaman, sehingga halaman
    berikutnya menampilkan seluruh data tanpa filter.

================================================================================
1.4  DASAR TEORI
================================================================================


================================================================================
1.4.1  Pemeriksaan Prasyarat dan Versi Framework
================================================================================

Sebelum melanjutkan proyek dari pertemuan sebelumnya, pastikan runtime dan
framework yang aktif sesuai dengan yang dipakai modul ini. Jalankan ketiga
perintah berikut dari dalam direktori proyek inventaris-laravel.

```
php -v
php artisan --version
php -m
```

Hasil yang diharapkan:

- `php -v` menampilkan PHP 8.3 atau lebih baru.
- `php artisan --version` menampilkan versi framework Laravel 13.x.
- `php -m` memuat ekstensi ctype, filter, hash, mbstring, openssl, session,
  tokenizer, dan pdo_mysql.

Pemeriksaan itu perlu dilakukan karena perilaku Composer pada kasus versi PHP
ini tidak selalu seperti yang diharapkan. Apabila versi PHP yang aktif lebih
rendah daripada syarat paket,
Composer tidak selalu berhenti dengan pesan kesalahan; ia hanya mencetak satu
baris peringatan di tengah riwayat instalasi lalu tetap menyelesaikan proses
dengan versi paket terlama yang masih kompatibel. Pada PHP 8.2, perintah
`composer create-project laravel/laravel` tetap selesai, tetapi yang terpasang
adalah laravel/laravel versi 11, bukan versi 13. Karena itu versi framework
wajib diverifikasi setelah instalasi, bukan hanya versi PHP sebelum instalasi.

[GAMBAR 3.1 — Tangkapan layar terminal berisi keluaran perintah php -v dan
php artisan --version pada proyek inventaris-laravel, menampilkan PHP 8.3.26 dan
Laravel Framework 13.33.0]
Gambar 3.1 Pemeriksaan Prasyarat dan Versi Framework

[GAMBAR 3.2 — Tangkapan layar terminal berisi hasil penyaringan daftar ekstensi
PHP aktif yang diwajibkan Laravel (ctype, filter, hash, mbstring, openssl,
session, tokenizer, pdo_mysql)]
Gambar 3.2 Pemeriksaan Prasyarat dan Versi Framework

Apabila keluaran `php artisan --version` menampilkan versi 10 atau 11, proyek
terbentuk pada saat PHP yang aktif masih lebih rendah daripada 8.3. Perbaiki
versi PHP terlebih dahulu, lalu buat ulang proyek. Pada Laragon, versi PHP
diganti melalui klik kanan ikon tray > PHP > Version, atau diunduh lewat
Tools > Quick Add > PHP. Pada XAMPP, isi folder `php` diganti dengan build
Thread Safe dari windows.php.net (misalnya php-8.3.x-Win32-vs16-x64.zip) beserta
Microsoft Visual C++ Redistributable 2015-2022 (x64), lalu layanan Apache
dihentikan dan dijalankan ulang. Jalur kedua ditempuh karena paket XAMPP untuk
Windows hanya menyediakan PHP sampai 8.2.12.


================================================================================
1.4.2  Konsep Dasar & Konfigurasi Eloquent ORM
================================================================================

Eloquent adalah ORM bawaan Laravel yang memetakan kelas Model PHP ke tabel
relasional. Satu kelas mewakili satu tabel, satu objek mewakili satu baris, dan
kolom tabel dapat dibaca sebagai atribut objek. Hasil kueri tidak dikembalikan
sebagai array biasa, melainkan sebagai objek koleksi yang masih menyimpan
kemampuan Eloquent.

a. Konvensi penamaan dan penyimpangannya

Eloquent memakai konvensi: nama kelas tunggal dengan PascalCase, nama tabel
jamak dengan snake_case, kunci utama `id`, serta kolom `created_at` dan
`updated_at`. Proyek inventaris mewarisi skema Modul 1 yang tidak mengikuti
seluruh konvensi itu, sehingga penyimpangan harus dinyatakan eksplisit pada
model:

- Nama tabel `barang` dan `kategori` berbentuk tunggal, bukan `barangs` dan
  `kategoris`, sehingga properti `$table` wajib diisi.
- Kunci utama tetap `id` sehingga `$primaryKey` dan `$incrementing` tidak perlu
  diubah.
- Tabel `barang` hanya memiliki kolom `created_at` tanpa `updated_at`, sehingga
  penanda waktu otomatis dimatikan dengan `$timestamps = false`.

Abaikan penyimpangan ini dan Eloquent akan mencari tabel yang tidak ada, dengan
pesan kesalahan `Base table or view not found`. Perhatikan juga akibat
`$timestamps`: bila dibiarkan aktif, setiap operasi penyimpanan akan mengisi
`updated_at` yang tidak ada pada skema warisan dan kueri gagal.

[GAMBAR 3.3 — Tangkapan layar isi berkas database/db_inventaris.sql bagian
pembuatan tabel kategori dan tabel barang, memperlihatkan kolom, tipe data,
kunci utama, kunci unik kode_barang, dan kunci asing id_kategori]
Gambar 3.3 Konsep Dasar & Konfigurasi Eloquent ORM

b. Menulis model

Model warisan proyek disimpan di direktori `app/Models`.

```php
<?php
// app/Models/Barang.php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class Barang extends Model
{
    // Tabel `barang` diwarisi dari proyek Modul 1, bukan bentuk jamak
    // `barangs`, sehingga namanya harus ditulis eksplisit.
    protected $table = 'barang';

    // Tabel barang hanya memiliki kolom created_at (tanpa updated_at),
    // jadi penanda waktu otomatis Eloquent dimatikan.
    public $timestamps = false;

    protected $fillable = [
        'kode_barang',
        'nama_barang',
        'id_kategori',
        'stok',
        'satuan',
        'harga',
    ];
}
```

Model Kategori menunjuk tabel warisan yang sama dengan pola serupa.

```php
<?php
// app/Models/Kategori.php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class Kategori extends Model
{
    // Tabel `kategori` diwarisi dari proyek Modul 1.
    protected $table = 'kategori';

    public $timestamps = false;

    protected $fillable = ['nama_kategori', 'keterangan'];
}
```

[GAMBAR 3.4 — Tangkapan layar editor kode yang menampilkan isi berkas
app/Models/Barang.php beserta properti $table, $timestamps, dan $fillable]
Gambar 3.4 Konsep Dasar & Konfigurasi Eloquent ORM

c. Mass assignment: $fillable dan $guarded

Properti `$fillable` adalah daftar putih atribut yang boleh diisi sekaligus
melalui `create()` atau `update()`. Properti `$guarded` adalah daftar
hitamnya. Keduanya tidak perlu dipakai bersama: bila `$fillable` sudah diisi,
atribut di luar daftar itu akan diabaikan Eloquent, sehingga kolom penting
seperti primary key tidak dapat ditimpa dari luar.

Jangan mengosongkan `$guarded` pada model yang menerima input pengguna. Pola
`protected $guarded = [];` memang membuat semua kolom dapat diisi massal,
tetapi sekaligus membuat atribut yang tidak pernah ditampilkan pada form ikut
tersimpan.

d. Membuat berkas dengan Artisan

Model baru sebaiknya dibuat lewat Artisan dari direktori proyek, bukan ditulis
manual, supaya namespace dan struktur direktorinya benar.

```
php artisan make:model Barang
php artisan make:model Barang -m
php artisan make:model Barang -mc
```

Perintah pertama membuat berkas model saja. Opsi `-m` sekaligus membuat berkas
migration, sedangkan opsi `-mc` juga menambahkan resource controller. Pada
praktikum ini, jangan menjalankan migration baru untuk membuat ulang tabel
`barang` karena tabel itu sudah diwarisi dari Modul 1. Ketiga perintah di atas
hanya sebagai contoh; model Barang dan Kategori sudah tersedia di proyek.


================================================================================
1.4.3  Operasi Read Data Menggunakan Eloquent
================================================================================

a. Membaca seluruh baris

Metode `all()` mengambil seluruh baris tabel tanpa penyaringan, sedangkan
`get()` mengeksekusi builder yang sudah disusun lebih dahulu. Keduanya
menghasilkan objek Collection, sehingga hasilnya dapat diulang dengan
`foreach`.

```php
<?php

namespace App\Models;

use App\Models\Barang;

$barang = Barang::orderBy('kode_barang')->get();

foreach ($barang as $item) {
    echo $item->kode_barang . ' - ' . $item->nama_barang . PHP_EOL;
}
```

Membaca seluruh tabel dengan `all()` membebani memori karena semua baris
menjadi objek sekaligus. Bila hanya sebagian kolom yang dibutuhkan, batasi
kolomnya dan tambahkan pagination.

b. Menyaring dan memilih kolom

```php
$barang = Barang::query()
    ->select('kode_barang', 'nama_barang', 'stok', 'harga')
    ->where('stok', '>', 0)
    ->orderBy('nama_barang')
    ->limit(10)
    ->get();
```

Nilai pembanding pada `where()` dikirim sebagai parameter binding, bukan
disambung ke string SQL, sehingga input pengguna tidak dapat mengubah bentuk
kueri. Nilai `select()`, `orderBy()`, dan `limit()` pada contoh di atas adalah
nilai tetap yang ditulis pengembang.

c. Mengambil satu baris

`find($id)` mengambil baris berdasarkan kunci utama dan mengembalikan model
atau `null`. `findOrFail($id)` melempar `ModelNotFoundException` sehingga
Laravel mengirim respons 404. Untuk pencarian berdasarkan kondisi, gunakan
`first()` atau `firstOrFail()`.

```php
$barang = Barang::find(3);                 // model atau null
$barang = Barang::findOrFail(3);           // 404 bila tidak ada
$termahal = Barang::orderByDesc('harga')->first();
$barang = Barang::where('kode_barang', 'BRG-001')->firstOrFail();
```

Perbedaan `get()` dan `first()` terletak pada tipe hasil: `get()` selalu
mengembalikan Collection (walaupun kosong), sedangkan `first()` mengembalikan
satu model atau `null`.

d. Membatasi jumlah baris dengan paginator

Halaman daftar barang tidak boleh memuat seluruh tabel sekaligus.
`paginate($perHalaman)` menghitung jumlah halaman dan menyiapkan navigasi,
sedangkan `simplePaginate()` hanya menyediakan tombol sebelumnya dan
berikutnya tanpa menghitung total baris.

```php
$barang = Barang::orderBy('kode_barang')->paginate(10)->withQueryString();

return view('barang.index', compact('barang'));
```

e. Menguji kueri dari terminal

Sebelum menulis tampilan, uji kueri lewat Tinker supaya kesalahan model atau
nama kolom cepat terlihat.

```
php artisan tinker --execute="dump(App\Models\Barang::count());"
php artisan tinker --execute="dump(App\Models\Barang::find(3)->nama_barang);"
php artisan tinker --execute="dump(App\Models\Barang::where('stok','>',0)->count());"
php artisan tinker --execute="dump(App\Models\Barang::orderByDesc('harga')->limit(3)->get(['kode_barang','nama_barang','harga'])->toArray());"
```

[GAMBAR 3.5 — Tangkapan layar sesi Tinker yang menampilkan jumlah baris tabel
barang, satu baris hasil find(), jumlah barang berstok lebih dari nol, dan tiga
barang dengan harga tertinggi]
Gambar 3.5 Operasi Read Data Menggunakan Eloquent

Berdasarkan pengujian pada proyek penyusun, tabel `barang` berisi 19 baris,
`find(3)` menghasilkan "Tinta Printer 664", penyaringan `stok > 0` menghasilkan
17 baris (dua barang stoknya nol), dan tiga barang termahal berurutan adalah
Proyektor Mini (Rp1.750.000), Mouse Wireless (Rp125.000), dan Flashdisk 32 GB
(Rp95.000). Angka pada laporan praktikum menyesuaikan isi basis data masing-
masing.


================================================================================
1.4.4  Operasi Create Data & Mass Assignment
================================================================================

a. Memvalidasi data dari form

Data yang dikirim melalui form berasal dari pengguna, sehingga belum tentu
benar dan belum tentu lengkap. Sebelum disimpan, setiap nilai diperiksa dengan
`$request->validate()`. Metode itu sekaligus menentukan atribut mana yang boleh
diteruskan ke model, karena hasilnya hanya memuat kolom yang benar-benar
divalidasi.

```php
<?php
// app/Http/Controllers/BarangController.php

use Illuminate\Http\Request;

public function store(Request $request)
{
    $data = $request->validate([
        'kode_barang' => ['required', 'string', 'max:20', 'unique:barang,kode_barang'],
        'nama_barang' => ['required', 'string', 'max:150'],
        'id_kategori' => ['required', 'integer', 'exists:kategori,id'],
        'stok' => ['required', 'integer', 'min:0'],
        'satuan' => ['required', 'string', 'max:20'],
        'harga' => ['required', 'numeric', 'min:0'],
    ], [
        'kode_barang.required' => 'Kode barang wajib diisi.',
        'kode_barang.unique' => 'Kode barang sudah dipakai, gunakan kode lain.',
        'nama_barang.required' => 'Nama barang wajib diisi.',
        'id_kategori.required' => 'Kategori wajib dipilih.',
        'id_kategori.exists' => 'Kategori yang dipilih tidak terdaftar pada tabel kategori.',
        'stok.required' => 'Stok wajib diisi.',
        'stok.integer' => 'Stok harus berupa angka bulat.',
        'stok.min' => 'Stok tidak boleh bernilai negatif.',
        'satuan.required' => 'Satuan wajib diisi.',
        'harga.required' => 'Harga wajib diisi.',
        'harga.numeric' => 'Harga harus berupa angka.',
        'harga.min' => 'Harga tidak boleh bernilai negatif.',
    ]);

    Barang::create($data);

    return redirect('/barang')->with(
        'status',
        'Barang ' . $data['kode_barang'] . ' — ' . $data['nama_barang'] . ' berhasil ditambahkan.'
    );
}
```

Aturan `exists:kategori,id` mengandalkan kolom kunci tabel `kategori` bernama
`id`. Periksa dahulu kesesuaiannya dengan skema nyata (lihat Gambar 3.3); bila
nama kuncinya berbeda, ganti nama kolom pada aturan tersebut. Larangan
`min:0` pada stok dan harga mencegah nilai negatif yang tidak masuk akal untuk
inventaris.

b. Dua cara menyimpan data

Massa assignment memakai `create()` dengan array hasil validasi.

```php
$barang = Barang::create($data);
```

Pengisian manual memberi kendali per atribut dan tetap melewati `$fillable`
karena dilakukan lewat properti, bukan array.

```php
$barang = new Barang();
$barang->kode_barang = 'BRG-020';
$barang->nama_barang = 'Penghapus Papan Tulis';
$barang->id_kategori = 1;
$barang->stok = 8;
$barang->satuan = 'buah';
$barang->harga = 6500;
$barang->save();
```

c. Kesalahan yang harus dihindari

Jangan menulis `Barang::create($request->all())`. Isi request dikendalikan
klien dan dapat memuat kolom yang tidak ditampilkan pada form, misalnya nilai
primary key atau kolom internal lain. Bila atribut itu termasuk `$fillable`,
penyerang berpotensi mengubah data yang seharusnya dikendalikan aplikasi.
Validasi lalu kirimkan hanya `$data`.

Jangan pula memakai `DB::table('barang')->insert($data)` untuk input form.
Metode itu melewati proteksi mass assignment, mematikan penanda waktu, dan tidak
menjalankan event model, sehingga perubahan data tidak terekam.

[GAMBAR 3.6 — Tangkapan layar halaman form Tambah Barang berisi kolom kode
barang, nama barang, pilihan kategori, stok, satuan, dan harga beserta tombol
Simpan]
Gambar 3.6 Operasi Create Data & Mass Assignment

[GAMBAR 3.7 — Tangkapan layar halaman form Tambah Barang setelah pengiriman data
tidak valid, memperlihatkan daftar pesan kesalahan validasi dan nilai yang sudah
diisi sebelumnya tetap tersimpan pada kolom kode barang]
Gambar 3.7 Operasi Create Data & Mass Assignment

Pesan pada Gambar 3.7 muncul berurutan: kode barang sudah dipakai, nama barang
wajib diisi, kategori wajib dipilih, stok wajib diisi, satuan wajib diisi, dan
harga wajib diisi. Nilai lama pada kolom kode barang tetap terisi karena view
memakai `old('kode_barang')`, sedangkan kolom yang gagal divalidasi tidak
mengubah baris apa pun pada tabel `barang`.


================================================================================
1.4.5  Query Builder Dasar: Filtering & Sorting
================================================================================

a. Eloquent Query Builder dan DB Query Builder

Kedua pendekatan memakai binding parameter, tetapi hasilnya berbeda. Kueri
Eloquent menghasilkan objek model yang masih membawa kemampuan relasi,
sedangkan `DB::table()` menghasilkan objek baris biasa. Pakai Eloquent untuk
pekerjaan yang berhubungan dengan satu model, dan `DB::table()` untuk kueri
yang menyentuh beberapa tabel sekaligus seperti laporan.

```php
<?php

use Illuminate\Support\Facades\DB;

$barang = DB::table('barang')
    ->select('kode_barang', 'nama_barang', 'stok', 'harga')
    ->where('stok', '>', 0)
    ->orderBy('harga', 'desc')
    ->orderBy('nama_barang', 'asc')
    ->limit(10)
    ->get();
```

b. Menggabungkan kondisi

Beberapa pemanggilan `where()` dirangkai dengan operator AND. Kelompok kondisi
OR harus dibungkus closure supaya logikanya tidak meluas ke kondisi lain.

```php
$barang = DB::table('barang')
    ->where('stok', '>', 0)
    ->where(function ($query) {
        $query->where('nama_barang', 'like', 'K%')
            ->orWhere('nama_barang', 'like', 'P%');
    })
    ->orderBy('kode_barang')
    ->get();
```

Untuk daftar nilai gunakan `whereIn()`, untuk kolom kosong gunakan `whereNull()`
dan `whereNotNull()`. Nilai `null` tidak dibandingkan dengan tanda sama dengan
pada SQL, sehingga `where('kolom', null)` bukan pengganti `whereNull('kolom')`.

c. Mengurutkan, membatasi, dan mengamankan nama kolom

`take()` setara dengan `limit()`, sedangkan `skip()` setara dengan `offset()`.
Offset sebaiknya selalu dipasangkan dengan `orderBy()` agar urutan hasil
konsisten antar pemanggilan.

Nilai kondisi dilindungi parameter binding, tetapi **identifier SQL seperti nama
kolom dan arah pengurutan tidak diikat**. Karena itu nama kolom dari query
string tidak boleh dipakai langsung. Simpan daftar kolom yang diizinkan, lalu
periksa nilainya sebelum dipakai.

```php
$kolomDiizinkan = ['kode_barang', 'nama_barang', 'stok', 'harga'];

$urut = (string) request('urut', 'kode_barang');
if (! in_array($urut, $kolomDiizinkan, true)) {
    $urut = 'kode_barang';
}

$arah = request('arah') === 'desc' ? 'desc' : 'asc';

$barang = DB::table('barang')->orderBy($urut, $arah)->get();
```

[GAMBAR 3.8 — Tangkapan layar halaman Daftar Barang setelah pengurutan harga
menurun dengan kendali filter pencarian, kategori, kolom urut, arah, dan pilihan
hanya stok tersedia]
Gambar 3.8 Query Builder Dasar: Filtering & Sorting

Pada Gambar 3.8 halaman menampilkan 10 baris pertama dari 19 baris data dengan
urutan harga tertinggi ke terendah, dimulai dari Proyektor Mini (Rp1.750.000).
Halaman yang sama juga mempertahankan kata kunci dan filter pada URL saat
berpindah halaman.


================================================================================
1.4.6  Query Builder Dasar: Agregasi & Join
================================================================================

a. Fungsi agregat

Fungsi agregat menghasilkan satu nilai ringkasan tanpa harus mengambil seluruh
baris ke aplikasi.

```php
$totalJenis = DB::table('barang')->count();
$totalStok = DB::table('barang')->sum('stok');
$hargaTertinggi = DB::table('barang')->max('harga');
$hargaTerendah = DB::table('barang')->min('harga');
$rataHarga = DB::table('barang')->avg('harga');
```

Hasil agregat dari MySQL dikembalikan sebagai string, misalnya `"438"` untuk
`sum('stok')`. Yang perlu diperhatikan bukan hanya tipe nilainya, tetapi
kemungkinan hasil kosong: `max()` dan `min()` mengembalikan `null` bila tabel
tidak berisi baris, sehingga nilai itu harus diperiksa sebelum diformat di
antarmuka.

b. Menggabungkan tabel dengan join

Tabel `barang` menyimpan `id_kategori`, sedangkan nama kategori tersimpan pada
tabel `kategori`. Keduanya digabungkan melalui kolom yang sudah dipakai proyek
sejak Modul 1.

```php
$daftar = DB::table('barang')
    ->leftJoin('kategori', 'barang.id_kategori', '=', 'kategori.id')
    ->select('barang.kode_barang', 'barang.nama_barang', 'kategori.nama_kategori', 'barang.stok')
    ->orderBy('barang.kode_barang')
    ->get();
```

`join()` adalah inner join: hanya baris yang memiliki pasangan di kedua tabel
yang muncul. `leftJoin()` mempertahankan seluruh baris tabel kiri dan mengisi
`null` pada kolom yang tidak berpasangan. Laporan inventaris memakai
`leftJoin()` supaya kategori yang belum memiliki barang tetap terlihat.

Sertakan nama tabel pada setiap kolom yang dipilih saat join. Nama kolom yang
sama pada dua tabel, misalnya `id` dan `nama`, membuat hasil ambigu dan dapat
menimbulkan kesalahan `Column 'id' in field list is ambiguous`.

c. Mengelompokkan dan menyaring hasil agregat

```php
$ringkasan = DB::table('barang')
    ->select('id_kategori', DB::raw('COUNT(*) as jumlah_jenis'), DB::raw('SUM(stok) as total_stok'))
    ->groupBy('id_kategori')
    ->having('total_stok', '>', 0)
    ->get();
```

`where()` menyaring baris sebelum pengelompokan, sedangkan `having()` menyaring
kelompok setelah agregasi dihitung. Karena itu memakai `where('total_stok', ...)`
pada kueri di atas akan menimbulkan kesalahan: nama `total_stok` baru ada
setelah `SUM()` dijalankan.

`DB::raw()` menerima ekspresi SQL yang tidak mendapat perlindungan binding.
Isi ekspresi harus selalu ditulis pengembang. Jangan pernah menyisipkan input
pengguna ke dalamnya, misalnya pada nama kolom atau argumen fungsi.

[GAMBAR 3.9 — Tangkapan layar sesi Tinker yang menampilkan hasil agregasi
count, sum, max, min, dan avg pada tabel barang beserta hasil leftJoin antara
barang dan kategori]
Gambar 3.9 Query Builder Dasar: Agregasi & Join

Hasil pada Gambar 3.9 memperlihatkan 19 baris barang dengan total stok 438,
harga tertinggi Rp1.750.000, harga terendah Rp3.500, dan rata-rata harga
Rp128.631,58. Hasil `leftJoin()` menampilkan pasangan kode barang dan nama
kategori, misalnya BRG-001 dengan Alat Tulis.


================================================================================
1.4.7  Passing & Menampilkan Data ke Blade Template
================================================================================

a. Controller menyiapkan, Blade menampilkan

Pada pola MVC, Controller mengambil data dan mengirimkannya ke view. Blade
bertugas merender HTML, bukan menjalankan kueri. Variabel dikirim sebagai array
asosiatif atau lewat `compact()`.

```php
<?php
// potongan app/Http/Controllers/BarangController.php

use App\Models\Barang;
use App\Models\Kategori;
use Illuminate\Http\Request;

public function index(Request $request)
{
    $keyword = trim((string) $request->query('q', ''));
    $idKategori = trim((string) $request->query('kategori', ''));

    $urut = (string) $request->query('urut', 'kode_barang');
    if (! in_array($urut, self::KOLOM_URUT, true)) {
        $urut = 'kode_barang';
    }
    $arah = $request->query('arah') === 'desc' ? 'desc' : 'asc';
    $tersedia = $request->query('tersedia') === '1';

    $barang = Barang::query()
        ->when($keyword !== '', function ($query) use ($keyword) {
            $query->where('nama_barang', 'like', '%' . $keyword . '%');
        })
        ->when($idKategori !== '', function ($query) use ($idKategori) {
            $query->where('id_kategori', (int) $idKategori);
        })
        ->when($tersedia, function ($query) {
            $query->where('stok', '>', 0);
        })
        ->orderBy($urut, $arah)
        ->paginate(10)
        ->withQueryString();

    $kategori = Kategori::orderBy('nama_kategori')->get();

    return view('barang.index', [
        'barang' => $barang,
        'kategori' => $kategori,
        'namaKategori' => $kategori->pluck('nama_kategori', 'id'),
        'keyword' => $keyword,
        'idKategori' => $idKategori,
        'urut' => $urut,
        'arah' => $arah,
        'tersedia' => $tersedia,
    ]);
}
```

Metode `when()` menerapkan kondisi hanya bila syaratnya benar, sehingga satu
method dapat melayani daftar tanpa filter maupun daftar dengan filter tanpa
menulis percabangan. Nama kategori pada kolom daftar diambil dari peta
`id` ke `nama_kategori` hasil `pluck()`. Relasi Eloquent antara Barang dan
Kategori baru dibangun pada Modul 4, jadi modul ini tidak memanggil relasi
tersebut.

[GAMBAR 3.10 — Diagram alur perjalanan permintaan halaman daftar barang dari
peramban melalui routes/web.php dan BarangController::index() ke Model Barang
dan tabel barang, lalu ke view Blade dan kembali menjadi HTML ke peramban]
Gambar 3.10 Passing & Menampilkan Data ke Blade Template

b. Escaping keluaran

Blade menyediakan dua bentuk keluaran. `{{ $nilai }}` meng-escape karakter HTML
khusus sebelum dikirim ke peramban, sedangkan `{!! $nilai !!}` mencetaknya
mentah. Seluruh data inventaris yang berasal dari form ditampilkan dengan
`{{ }}`. Gunakan `{!! !!}` hanya untuk HTML yang benar-benar tepercaya dan sudah
disanitasi, misalnya keluaran editor teks internal.

```blade
<td>{{ $item->kode_barang }}</td>
<td>{{ $item->nama_barang }}</td>
<td>{{ $namaKategori[$item->id_kategori] ?? 'Tanpa kategori' }}</td>
<td>Rp{{ number_format($item->harga, 0, ',', '.') }}</td>
```

Nilai `$namaKategori[...] ?? 'Tanpa kategori'` memberi nilai cadangan saat
`id_kategori` tidak menemukan pasangan, sehingga tidak ada galat undefined key
pada halaman.

c. Perulangan dan keadaan kosong

```blade
@forelse ($barang as $item)
    <tr>
        <td>{{ $barang->firstItem() + $loop->index }}</td>
        <td>{{ $item->kode_barang }}</td>
        <td>{{ $item->nama_barang }}</td>
    </tr>
@empty
    <tr><td colspan="7">Belum ada data barang.</td></tr>
@endforelse
```

`@forelse` menjalankan blok perulangan dan menyediakan `@empty` untuk keadaan
tanpa data. Nomor baris memakai `firstItem()` agar penomoran berlanjut di
halaman kedua, karena `$loop->iteration` selalu mulai dari satu di setiap
halaman.

[GAMBAR 3.11 — Tangkapan layar editor kode yang menampilkan potongan berkas
resources/views/barang/index.blade.php pada bagian tabel data, perulangan
@forelse, escaping keluaran, dan penanganan keadaan kosong]
Gambar 3.11 Passing & Menampilkan Data ke Blade Template

d. Pagination dan pemisahan tanggung jawab

Paginator mengembalikan objek yang menyimpan data halaman aktif beserta
navigasinya. Metode `previousPageUrl()` dan `nextPageUrl()` dapat dipakai untuk
menyusun navigasi sendiri, sedangkan `links()` menyediakan navigasi siap pakai
yang tampilannya mengikuti kerangka CSS tertentu.

```blade
<p>
    Menampilkan {{ $barang->count() }} dari {{ $barang->total() }} barang.
    Halaman {{ $barang->currentPage() }} dari {{ $barang->lastPage() }}.
</p>

@if ($barang->hasPages())
    <p>
        @if (! $barang->onFirstPage())
            <a href="{{ $barang->previousPageUrl() }}">Sebelumnya</a>
        @endif
        @if ($barang->hasMorePages())
            <a href="{{ $barang->nextPageUrl() }}">Berikutnya</a>
        @endif
    </p>
@endif
```

`withQueryString()` menyertakan kembali parameter URL aktif pada tautan halaman
berikutnya. Tanpa itu, berpindah halaman akan menghapus kata kunci dan filter
yang sedang dipakai, sehingga mahasiswa melihat daftar penuh kembali. Jangan
lupa bahwa kueri tetap berada di Controller: Blade hanya menampilkan variabel
yang sudah disiapkan.


================================================================================
1.5  LATIHAN JURNAL
================================================================================

Studi kasus: MENAMBAHKAN DAN MENYAJIKAN DATA BARANG INVENTARIS

Lanjutkan proyek inventaris-laravel beserta tabel warisan pada db_inventaris.
Laporan memuat perubahan source, keluaran perintah, dan tangkapan layar halaman.

Tugas 1 — Memeriksa model dan membaca data

1. Jalankan php artisan --version dan pastikan proyek memakai Laravel 13.
2. Baca app/Models/Barang.php dan app/Models/Kategori.php; catat nilai
   $table, $timestamps, dan $fillable pada keduanya.
3. Uji koneksi basis data, jumlah baris, dan satu baris tertentu lewat Tinker;
   simpan keluaran yang diperoleh.
4. Pastikan rute GET /barang dibaca dari Eloquent dan menampilkan kolom kode,
   nama, kategori, stok, satuan, serta harga.

Jawaban Tugas 1 — Memeriksa model dan membaca data

Versi yang terverifikasi pada proyek penyusun adalah Laravel Framework 13.33.0
dengan PHP 8.3.26. Model Barang menetapkan `$table = 'barang'`,
`$timestamps = false`, dan `$fillable` berisi `kode_barang`, `nama_barang`,
`id_kategori`, `stok`, `satuan`, serta `harga`. Model Kategori menetapkan
`$table = 'kategori'`, `$timestamps = false`, dan `$fillable` berisi
`nama_kategori` serta `keterangan`. Kedua nama tabel ditulis eksplisit karena
nama warisan Modul 1 berbentuk tunggal.

Kueri pembacaan data diuji lewat Tinker:

```
php artisan tinker --execute="dump(App\Models\Barang::count());"
php artisan tinker --execute="dump(App\Models\Barang::find(3)->nama_barang);"
php artisan tinker --execute="dump(App\Models\Barang::orderBy('kode_barang')->limit(3)->get(['kode_barang','nama_barang','stok'])->toArray());"
```

Keluaran yang diperoleh: jumlah baris 19, `find(3)` menghasilkan
"Tinta Printer 664", dan tiga baris pertama berurutan BRG-001 Kertas HVS A4,
BRG-002 Pulpen Gel Hitam, serta BRG-003 Tinta Printer 664. Rute GET /barang
memakai `Barang::orderBy('kode_barang')` dengan pengambilan data per halaman
sebanyak sepuluh baris, lalu hasilnya dikirim ke `barang.index`.

[GAMBAR 3.12 — Tangkapan layar halaman Daftar Barang yang memuat kolom kode,
nama barang, kategori, stok, satuan, dan harga beserta keterangan jumlah baris
yang ditampilkan]
Gambar 3.12 Output Latihan Jurnal — Halaman Daftar Barang

Tugas 2 — Menyaring, mengurutkan, dan mengamankan kendali pengurutan

1. Tambahkan penyaringan "hanya stok tersedia" pada kueri daftar barang.
2. Tambahkan pengurutan berdasarkan kode, nama, stok, atau harga beserta arah
   naik dan turun.
3. Batasi nama kolom pengurutan memakai daftar putih di Controller.
4. Buktikan pengurutan berjalan dan buktikan kendali pengurutan tidak dapat
   dipakai untuk menyisipkan perintah SQL.

Jawaban Tugas 2 — Menyaring, mengurutkan, dan mengamankan kendali pengurutan

Penyaringan dan pengurutan ditambahkan pada method index() dengan daftar putih
kolom sebagai pengaman.

```php
private const KOLOM_URUT = ['kode_barang', 'nama_barang', 'stok', 'harga'];

$urut = (string) $request->query('urut', 'kode_barang');
if (! in_array($urut, self::KOLOM_URUT, true)) {
    $urut = 'kode_barang';
}
$arah = $request->query('arah') === 'desc' ? 'desc' : 'asc';
$tersedia = $request->query('tersedia') === '1';

$barang = Barang::query()
    ->when($tersedia, function ($query) {
        $query->where('stok', '>', 0);
    })
    ->orderBy($urut, $arah)
    ->paginate(10)
    ->withQueryString();
```

Bukti pengujian: dengan `?tersedia=1&urut=harga&arah=desc` halaman menampilkan
10 baris pertama dari 17 barang berstok lebih dari nol, diurutkan dari harga
tertinggi, dan jumlah itu berkurang dua baris dibanding daftar tanpa filter
karena dua barang memiliki stok nol.

Pengujian keamanan dilakukan dengan mengirim nilai kolom yang tidak sah:

```
http://127.0.0.1:8000/barang?urut=nama_barang;%20DROP%20TABLE%20barang&arah=asc
```

Hasil yang diperoleh: halaman tetap berstatus 200, tabel tetap utuh berisi 19
baris, dan urutan yang dipakai jatuh ke `kode_barang` sehingga baris pertama
adalah BRG-001. Nilai yang tidak ada pada daftar putih tidak pernah masuk ke
kueri, karena nama kolom dan arah pengurutan memang tidak dilindungi parameter
binding.

[GAMBAR 3.13 — Tangkapan layar halaman Daftar Barang dengan filter hanya stok
tersedia dan pengurutan harga menurun, menampilkan keterangan jumlah baris
hasil filter]
Gambar 3.13 Output Latihan Jurnal — Penyaringan Stok dan Pengurutan Harga

[GAMBAR 3.14 — Tangkapan layar halaman Daftar Barang setelah kolom pengurutan
diisi nilai tidak sah, memperlihatkan halaman tetap tampil normal dan urutan
jatuh ke kode barang]
Gambar 3.14 Output Latihan Jurnal — Kolom Pengurutan Tidak Sah

Tugas 3 — Menambahkan barang dengan validasi

1. Tambahkan form POST barang dengan field kode, nama, kategori, stok, satuan,
   dan harga.
2. Validasi seluruh field; pakai aturan unik untuk kode, keberadaan kategori,
   serta batas minimum nol untuk stok dan harga.
3. Simpan hanya array hasil validasi memakai Barang::create($data).
4. Buktikan pesan berhasil tampil, baris baru tersimpan, dan pengiriman data
   tidak valid tidak menambah baris.

Jawaban Tugas 3 — Menambahkan barang dengan validasi

```php
$data = $request->validate([
    'kode_barang' => ['required', 'string', 'max:20', 'unique:barang,kode_barang'],
    'nama_barang' => ['required', 'string', 'max:150'],
    'id_kategori' => ['required', 'integer', 'exists:kategori,id'],
    'stok' => ['required', 'integer', 'min:0'],
    'satuan' => ['required', 'string', 'max:20'],
    'harga' => ['required', 'numeric', 'min:0'],
]);

Barang::create($data);

return redirect('/barang')->with(
    'status',
    'Barang ' . $data['kode_barang'] . ' — ' . $data['nama_barang'] . ' berhasil ditambahkan.'
);
```

Pemetaan `$fillable` pada model Barang mengizinkan keenam atribut tersebut,
sehingga `create($data)` menyimpan tepat kolom yang divalidasi. Bukti
penyimpanan: pengiriman kode BRG-019 dengan nama Stabilo Kuning, kategori Alat
Tulis, stok 14, satuan pcs, dan harga Rp11.000 menampilkan pesan
"Barang BRG-019 — Stabilo Kuning berhasil ditambahkan." serta menambah jumlah
baris tabel `barang` dari 18 menjadi 19.

Pengujian data tidak valid memperlihatkan enam pesan sekaligus: kode barang
sudah dipakai, nama barang wajib diisi, kategori wajib dipilih, stok wajib
diisi, satuan wajib diisi, dan harga wajib diisi. Tidak ada baris baru pada
tabel `barang` setelah pengiriman itu, dan seluruh nilai yang sah tetap terisi
pada form karena view memakai `old()`.

[GAMBAR 3.15 — Tangkapan layar halaman Daftar Barang setelah penyimpanan
berhasil, memperlihatkan pesan berhasil penambahan barang pada bagian atas
halaman]
Gambar 3.15 Output Latihan Jurnal — Pesan Berhasil Penambahan Barang

Tugas 4 — Menampilkan ringkasan dan penggabungan data

1. Buat kueri agregat yang menghitung jumlah jenis barang dan total stok.
2. Buat daftar jumlah jenis serta total stok per kategori memakai leftJoin()
   agar kategori tanpa barang tetap tampil.
3. Kirim kedua hasil dari Controller ke Blade.
4. Tampilkan angka dengan escaping dan sediakan pesan saat daftar kosong.

Jawaban Tugas 4 — Menampilkan ringkasan dan penggabungan data

```php
public function laporanStok()
{
    $laporan = DB::table('kategori')
        ->leftJoin('barang', 'kategori.id', '=', 'barang.id_kategori')
        ->select(
            'kategori.id',
            'kategori.nama_kategori',
            DB::raw('COUNT(barang.id) as jumlah_jenis'),
            DB::raw('COALESCE(SUM(barang.stok), 0) as total_stok')
        )
        ->groupBy('kategori.id', 'kategori.nama_kategori')
        ->orderBy('kategori.nama_kategori')
        ->get();

    $totalJenis = DB::table('barang')->count();
    $totalStok = (int) DB::table('barang')->sum('stok');

    return view('laporan.stok', compact('laporan', 'totalJenis', 'totalStok'));
}
```

Arah join dibalik menjadi dari tabel `kategori` ke `barang` supaya kategori yang
belum memiliki barang tetap muncul dengan `jumlah_jenis` nol. Fungsi
`COALESCE(SUM(...), 0)` mengubah nilai `NULL` hasil agregasi menjadi angka nol.

Hasil pengujian: jumlah jenis barang 19 dengan total stok 438, terbagi menjadi
Alat Tulis 8 jenis dan 299 stok, Elektronik 6 jenis dan 60 stok, serta Rumah
Tangga 5 jenis dan 79 stok. Jumlah jenis pada ketiga baris bila dijumlahkan
menghasilkan 19, dan total stoknya menghasilkan 438, sehingga angka ringkasan
dan angka per kategori saling konsisten.

[GAMBAR 3.16 — Tangkapan layar halaman Laporan Stok per Kategori yang
menampilkan baris ringkasan jumlah jenis dan total stok beserta tabel tiga
kategori]
Gambar 3.16 Output Latihan Jurnal — Laporan Stok per Kategori

Tabel pengujian:

URL | Jenis Rute | Yang Harus Tampil
----+-----------------------------+-----------------------------------------------
/barang | GET web | Daftar sepuluh baris pertama beserta kolom kategori dan navigasi halaman
/barang?tersedia=1&urut=harga&arah=desc | GET web | Hanya barang berstok lebih dari nol, urut harga tertinggi
/barang?q=tinta | GET web | Satu baris, yaitu Tinta Printer 664
/barang/create | GET web | Form tambah barang beserta pilihan kategori
/barang | POST web | Data valid tersimpan dengan pesan berhasil; data tidak valid kembali dengan pesan kesalahan
/laporan/stok | GET web | Jumlah jenis dan total stok tiap kategori beserta total keseluruhan

Catatan: uji dengan php artisan serve pada port 8000. Bila halaman menampilkan
galat koneksi basis data, periksa kembali blok DB_ pada .env lalu jalankan
php artisan config:clear.


================================================================================
1.6  TUGAS AKHIR
================================================================================

Kerjakan soal berikut pada proyek inventaris-laravel yang sama. Jawab dengan
kalimat sendiri, bukan dengan menyalin ulang kode dari Dasar Teori. Kumpulkan
jawaban dalam satu berkas, misalnya format .docx atau .pdf, lalu serahkan
kepada asisten praktikum pada akhir sesi.

Soal 1 — Pilihan pendekatan pengambilan data (esai)

Pada satu sesi praktikum, dua mahasiswa mengerjakan laporan stok per kategori
dengan cara yang berbeda. Mahasiswa pertama memakai Eloquent
(`Kategori::with('barang')->get()`) lalu menjumlahkan stok memakai koleksi PHP;
mahasiswa kedua memakai `DB::table()` dengan `leftJoin()` dan `groupBy()`
seperti pada Latihan Jurnal. Jelaskan perbedaan kedua pendekatan itu dari sisi
kemudahan penulisan, jumlah kueri yang dikirim ke basis data, dan ketepatan
hasil ketika ada kategori yang belum memiliki barang. Tentukan pendekatan mana
yang lebih tepat untuk laporan tersebut, dan sebutkan satu keadaan pada proyek
inventaris yang justru lebih cocok memakai pendekatan satunya.

Jawaban Soal 1 — Pilihan pendekatan pengambilan data

Pendekatan pertama, `Kategori::with('barang')->get()`, lebih ringkas ditulis
karena Eloquent sudah menangani penggabungan tabel. Eager loading `with()`
membuat Laravel mengirim dua kueri saja, yaitu satu untuk tabel kategori dan
satu untuk seluruh barang yang berelasi, lalu hasilnya disatukan menjadi
koleksi model. Kekurangannya, seluruh baris barang ditarik lebih dulu ke
aplikasi, sehingga penjumlahan stok dikerjakan di PHP dan memori yang terpakai
sebanding dengan jumlah barang. Relasi itu juga hanya menjangkau kategori yang
benar-benar memiliki barang, sehingga kategori kosong tidak membawa barang apa
pun dan jumlahnya harus dihitung terpisah.

Pendekatan kedua, `DB::table()` dengan `leftJoin()` dan `groupBy()`, menyerahkan
perhitungan kepada basis data. Satu kueri sudah menghasilkan baris ringkas per
kategori, dan `COUNT()` maupun `COALESCE(SUM(...), 0)` menghitung langsung di
MySQL. Arah join dari kategori ke barang membuat kategori yang belum memiliki
barang tetap tampil dengan angka nol. Karena yang berpindah ke aplikasi hanya
satu baris per kategori, pendekatan ini lebih hemat memori dan lebih tepat
untuk laporan agregat seperti pada Latihan Jurnal.

Pendekatan pertama lebih cocok bila yang dibutuhkan bukan angka ringkasan,
melainkan rincian tiap barang. Misalnya halaman detail kategori yang harus
menampilkan nama dan harga seluruh barang di dalamnya. Di situ `with('barang')`
langsung menyediakan koleksi model yang siap diulang di Blade, sedangkan kueri
agregat justru membuang rincian yang diperlukan.

Soal 2 — Analisis kendali pengurutan dan penyaringan (esai)

Halaman daftar barang menerima kata kunci pencarian, pilihan kategori, nama
kolom pengurutan, arah pengurutan, dan penanda "hanya stok tersedia" dari query
string. Uraikan data mana saja yang sudah dilindungi parameter binding dan data
mana yang belum, lalu jelaskan mengapa nama kolom dan arah pengurutan termasuk
yang belum terlindungi. Rancang langkah pengamanan untuk kendali yang belum
terlindungi itu, dan jelaskan akibatnya bila penyaringan `stok > 0` diganti
menjadi `where('stok', '>', 0)` yang ditulis dengan nilai dari pengguna.
Hubungkan uraian itu dengan daftar putih kolom yang dipakai pada Latihan
Jurnal.

Jawaban Soal 2 — Analisis kendali pengurutan dan penyaringan

Nilai yang dikirim sebagai data sudah dilindungi parameter binding. Kata kunci
pencarian, pilihan kategori, dan penanda hanya stok tersedia semuanya masuk ke
kueri sebagai nilai pembanding pada `where()`, sehingga Laravel mengirimkannya
terpisah dari teks SQL. Pengguna tidak dapat mengubah bentuk kueri lewat nilai
itu, walaupun isinya memuat tanda kutip atau potongan perintah SQL.

Yang belum terlindungi adalah identifier SQL, yaitu nama kolom pada `orderBy()`
beserta arah pengurutan `asc` dan `desc`. Keduanya bukan nilai pembanding,
melainkan bagian dari struktur kueri, sehingga Laravel tidak menyediakan
binding untuknya. Bila nama kolom diambil mentah dari query string, pengguna
dapat mengirim nama kolom yang tidak ada atau menyisipkan perintah lain,
sehingga kueri gagal atau berubah maksudnya. Karena itu kendali ini harus
diperiksa lebih dahulu di aplikasi.

Langkah pengamanannya adalah menyimpan daftar putih kolom yang boleh diurutkan,
lalu memeriksa nilai yang diterima. Bila nilainya tidak ada dalam daftar,
sistem memakai nilai baku, misalnya `kode_barang`. Untuk arah pengurutan cukup
tersedia dua pilihan tetap, sehingga nilai selain `desc` diperlakukan sebagai
`asc`. Cara ini dipakai pada Latihan Jurnal: daftar `kode_barang`,
`nama_barang`, `stok`, dan `harga` menjadi satu-satunya kolom yang sah, dan
pengujian dengan kolom pengurutan berisi perintah `DROP TABLE barang` tetap
menampilkan halaman normal dengan urutan jatuh ke `kode_barang`.

Penyaringan stok pun harus memakai nilai tetap yang ditentukan pengembang.
Bentuk `stok > 0` seperti itu aman karena seluruh ekspresinya ditulis di dalam
kode. Bila angka nol pada perbandingan tersebut diganti dengan nilai dari
pengguna tanpa pemeriksaan, nilainya memang tetap diikat sebagai data, tetapi
aturan bisnisnya menjadi tidak menentu: pengguna dapat meminta batas stok
negatif dan menampilkan barang yang seharusnya tidak tersedia. Nilai dari
pengguna hanya boleh dipakai sebagai pembanding yang diikat, bukan sebagai
penentu struktur kueri.

Soal 3 — Analisis keamanan Blade dan Mass Assignment (esai)

Tulis esai 300-400 kata yang membahas hal berikut.
a. Risiko memakai $request->all() bersama create().
b. Peran $fillable dan validasi pada model Barang.
c. Perbedaan escaping {{ }} dan {!! !!} beserta satu contoh risiko XSS.
d. Alasan kueri ditempatkan pada Controller atau Model, bukan pada view Blade.
Hubungkan penjelasan dengan model Barang dan berkas view pada proyek ini.

Jawaban Soal 3 — Analisis keamanan Blade dan Mass Assignment

Pada proyek Sistem Inventaris Barang, form tambah barang menerima data yang
berasal dari permintaan HTTP. Data itu tidak boleh langsung diteruskan ke
`Barang::create($request->all())`. Isi request dikendalikan klien dan dapat
memuat atribut yang tidak ditampilkan pada form, misalnya nilai primary key atau
kolom internal lain. Bila atribut tersebut termasuk daftar yang boleh diisi
massal, pengguna berpotensi menimpa data yang seharusnya dikendalikan aplikasi.
Karena itu Controller memvalidasi setiap field dengan `$request->validate()`
dan meneruskan hanya array hasil validasi kepada model. Pada model Barang,
`$fillable` berisi `kode_barang`, `nama_barang`, `id_kategori`, `stok`,
`satuan`, dan `harga`. Dua lapisan itu memiliki fungsi berbeda: validasi
memeriksa kelengkapan, format, batas nilai, dan aturan bisnis seperti kode unik
serta kategori yang benar-benar ada; `$fillable` membatasi atribut yang dapat
diisi melalui mass assignment sekaligus melindungi kolom di luar daftar itu.
Mematikan `$fillable` dengan `$guarded = []` menghapus lapisan kedua tersebut.

Blade juga memerlukan perlindungan saat menampilkan data. Ekspresi
`{{ $item->nama_barang }}` mengubah karakter HTML khusus menjadi entitas
sebelum dikirim ke peramban, sehingga nama barang yang berisi markup seperti
`<script>alert(1)</script>` ditampilkan sebagai teks biasa. Hal itu terbukti pada
pengujian modul ini: kata kunci berisi tag skrip tidak menghasilkan elemen
`script` apa pun pada halaman. Sebaliknya, `{!! $nilai !!}` mencetak HTML tanpa
escaping. Bila sintaks itu dipakai untuk data dari form, skrip yang tersimpan
pada nama barang akan dijalankan setiap halaman daftar dibuka; itulah celah
Cross-Site Scripting. Karena itu data inventaris selalu ditampilkan dengan
`{{ }}`, sedangkan `{!! !!}` hanya untuk HTML tepercaya.

Kueri sebaiknya berada di Controller atau Model agar tanggung jawab terpisah:
lapisan aplikasi mengambil dan menyiapkan data, Blade hanya merender HTML.
Pemisahan itu memudahkan pengujian, pemeliharaan, dan pengamanan kueri, karena
seluruh akses basis data terkumpul pada satu tempat dan dapat diperiksa
binding-nya. View menerima variabel siap pakai, bukan membuka koneksi basis
data sendiri. Pada proyek ini Controller mengambil data Barang dan Kategori
lalu mengirimkannya ke view `barang.index`, sementara Blade menampilkan kode,
nama, kategori, stok, dan harga dengan escaping. Dengan validasi, daftar putih
mass assignment, parameter binding, dan escaping keluaran, alur data inventaris
menjadi lebih terkontrol.
