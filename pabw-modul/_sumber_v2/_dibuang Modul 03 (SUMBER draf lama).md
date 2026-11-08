MODUL 3 — LARAVEL: ELOQUENT ORM DAN BLADE

1.1 TUJUAN

Setelah mengikuti praktikum ini mahasiswa diharapkan dapat:

1. Menjelaskan pemetaan Model Eloquent ke tabel `barang` dan `kategori` pada basis data `db_inventaris`.
2. Mengambil dan menyaring data inventaris dengan Eloquent serta Query Builder.
3. Menambahkan data barang dengan aman menggunakan `$fillable` dan validasi input.
4. Mengolah agregasi serta menggabungkan data barang dan kategori.
5. Mengirimkan data dari Controller ke Blade dan menampilkannya secara aman.

1.2 ALAT DAN BAHAN

Hardware   : PC laboratorium.
Software   : PHP 8.3 atau lebih baru (`php -v`), Composer 2.x (`composer --version`), Laravel 13 (`php artisan --version`), MySQL 8.0 atau MariaDB yang kompatibel, Visual Studio Code, dan peramban.
Berkas     : Modul 3 Praktikum — Laravel: Eloquent ORM dan Blade.

Proyek Lanjutan : `inventaris-laravel` — Sistem Inventaris Barang versi Laravel, lanjutan Modul 2.
Letakkan proyek pada document root, misalnya `C:\xampp\htdocs\inventaris-laravel` atau `C:\laragon\www\inventaris-laravel`.

Gunakan kembali basis data `db_inventaris` dan tabel `barang` serta `kategori` dari Modul 2/Modul 1. Jangan menjalankan migrasi yang menghapus atau mengganti tabel warisan. Model `Barang` dan `Kategori` telah menetapkan nama tabel eksplisit; tabel `barang` tidak menggunakan timestamps otomatis.

1.3 LATIHAN TUGAS PENDAHULUAN

Kerjakan sebelum sesi praktikum dan kumpulkan jawabannya kepada asisten praktikum pada awal sesi.

1. Jelaskan perbedaan Model, tabel, baris, atribut, dan Collection dalam Eloquent.
2. Apa perbedaan `Barang::all()` dengan `Barang::where(...)->get()` dalam hal filter dan memori?
3. Mengapa model `Barang` menetapkan `protected $table = 'barang';`?
4. Apa fungsi `$fillable`? Jelaskan risiko penggunaan `$request->all()` pada `create()`.
5. Apa perbedaan `find()` dan `findOrFail()`?
6. Jelaskan perbedaan `get()` dan `first()` berdasarkan tipe hasilnya.
7. Mengapa `whereNull()` tepat untuk mencari kolom yang bernilai `NULL`?
8. Apa perbedaan `where()` dan `having()` pada kueri yang menggunakan `groupBy()`?
9. Jelaskan perbedaan `join()` dan `leftJoin()`.
10. Apa perbedaan escaping `{{ $nilai }}` dan `{!! $nilai !!}` di Blade?
11. Mengapa kueri basis data sebaiknya berada di Controller/Model, bukan di berkas Blade?
12. Apa fungsi `withQueryString()` pada paginator?

1.4 DASAR TEORI

1.4.1 Konsep Dasar & Konfigurasi Eloquent ORM

Eloquent adalah ORM Laravel yang memetakan kelas Model PHP ke tabel relasional. Model `Barang` pada proyek ini mewakili tabel `barang`; setiap baris dapat diakses sebagai objek dan kolom sebagai atribut. Eloquent menggunakan konvensi penamaan, tetapi proyek warisan memiliki tabel singular `barang`, sehingga nama tabel ditetapkan secara eksplisit.

Periksa model yang telah tersedia:

```php
<?php
// app/Models/Barang.php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class Barang extends Model
{
    protected $table = 'barang';
    public $timestamps = false;

    protected $fillable = [
        'kode_barang', 'nama_barang', 'id_kategori',
        'stok', 'satuan', 'harga',
    ];
}
```

Properti `$timestamps = false` diperlukan karena skema tabel warisan tidak mengikuti pasangan timestamp standar Eloquent. `$fillable` menjadi daftar atribut yang boleh diisi secara massal; isinya harus cocok dengan kolom yang benar-benar ada pada tabel.

Model `Kategori` juga menunjuk tabel lama secara eksplisit:

```php
<?php
// app/Models/Kategori.php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class Kategori extends Model
{
    protected $table = 'kategori';
    public $timestamps = false;
    protected $fillable = ['nama_kategori', 'keterangan'];
}
```

Berkas di atas merupakan potongan dari source proyek. Jika membuat model baru, gunakan Artisan dari direktori proyek:

```text
php artisan make:model Barang
php artisan make:model Barang -m
php artisan make:model Barang -mc
```

Opsi `-m` membuat migration dan `-mc` membuat migration serta controller. Pada praktikum ini jangan menjalankan migration baru untuk membuat ulang tabel `barang`; tabel tersebut sudah diwarisi dari modul sebelumnya.

Konvensi umum Eloquent: model tunggal PascalCase, tabel jamak snake_case, primary key `id`, dan kolom `created_at` serta `updated_at`. Pengecualian skema warisan diatasi melalui `$table`, `$primaryKey`, `$incrementing`, `$keyType`, dan `$timestamps`. Jangan menyalin nama kolom contoh model generik: gunakan skema inventaris yang nyata.

1.4.2 Operasi Read Data Menggunakan Eloquent

Sebelum query, pastikan koneksi di `.env` mengarah ke `db_inventaris` dan layanan MySQL hidup. Uji versi serta rute proyek:

```text
php artisan --version
php artisan route:list
```

Jika kredensial DB tersedia, uji koneksi dan jumlah data melalui Tinker:

```text
php artisan tinker --execute="dump(DB::connection()->getPdo());"
php artisan tinker --execute="dump(App\\Models\\Barang::count(), App\\Models\\Kategori::count());"
```

`all()` mengambil seluruh baris tanpa filter; `get()` mengeksekusi builder yang dapat disaring. Data inventaris ditampilkan dengan kolom nyata proyek:

```php
use App\Models\Barang;

$barang = Barang::orderBy('kode_barang')->get();

foreach ($barang as $item) {
    echo $item->kode_barang . ' — ' . $item->nama_barang . PHP_EOL;
}
```

Query dapat dibatasi kolom dan disaring. Nilai dari input pengguna harus dikirim sebagai parameter binding, bukan digabung sebagai SQL mentah:

```php
$barang = Barang::query()
    ->select('kode_barang', 'nama_barang', 'stok', 'harga')
    ->where('stok', '>', 0)
    ->orderBy('nama_barang')
    ->limit(10)
    ->get();
```

`find($id)` mencari berdasarkan primary key dan menghasilkan model atau `null`; `findOrFail($id)` melempar `ModelNotFoundException` bila tidak ditemukan sehingga Laravel dapat mengirim respons 404. Gunakan `first()` untuk satu hasil dari kondisi, atau `firstOrFail()` bila ketiadaan data harus menjadi 404.

Untuk data banyak, hindari memuat seluruh tabel. `paginate(10)` menyediakan jumlah halaman; `simplePaginate(10)` menyediakan navigasi sebelumnya/berikutnya tanpa menghitung total. Controller dapat mengirim paginator ke view:

```php
$barang = Barang::orderBy('kode_barang')->paginate(10)->withQueryString();
return view('barang.index', compact('barang'));
```

1.4.3 Operasi Create Data & Mass Assignment

Data barang dibuat dari atribut tabel `barang`, bukan contoh `Mahasiswa`. Sebelum penyimpanan, validasi setiap nilai pada batas kepercayaan:

```php
use App\Models\Barang;
use Illuminate\Http\Request;

public function store(Request $request)
{
    $data = $request->validate([
        'kode_barang' => ['required', 'string', 'max:50', 'unique:barang,kode_barang'],
        'nama_barang' => ['required', 'string', 'max:150'],
        'id_kategori' => ['required', 'integer', 'exists:kategori,id'],
        'stok' => ['required', 'integer', 'min:0'],
        'satuan' => ['required', 'string', 'max:30'],
        'harga' => ['required', 'numeric', 'min:0'],
    ]);

    $barang = Barang::create($data);
    return redirect('/barang')->with('status', 'Barang berhasil ditambahkan.');
}
```

Aturan `exists:kategori,id` mengasumsikan kolom kunci kategori bernama `id`; cocokkan dahulu dengan skema aktif sebelum dipakai. Jika bukan `id`, sesuaikan nama kolom tersebut. `create()` menggunakan `$fillable`; properti model pada source proyek mengizinkan atribut barang yang diperlukan.

Cara manual memberi kontrol per atribut:

```php
$barang = new Barang();
$barang->kode_barang = 'ATK-001';
$barang->nama_barang = 'Buku Tulis';
$barang->id_kategori = 1;
$barang->stok = 20;
$barang->satuan = 'buah';
$barang->harga = 5000;
$barang->save();
```

Jangan gunakan `Barang::create($request->all())`. Request dapat memuat kolom yang tidak dimaksudkan, misalnya primary key atau atribut internal. Validasi lalu kirim hanya `$data` tervalidasi. `$fillable` adalah whitelist; `$guarded` adalah blacklist. Jangan mengosongkan `$guarded` pada model yang menerima input pengguna. `insert()` melewati proteksi mass assignment, timestamps, dan event model; jangan gunakan untuk input form.

1.4.4 Query Builder Dasar: Filtering & Sorting

Query Builder dapat mengakses tabel secara langsung melalui `DB::table()`. Berbeda dari Eloquent yang menghasilkan objek model, Query Builder menghasilkan baris hasil. Kedua pendekatan menggunakan binding parameter untuk nilai.

```php
use Illuminate\Support\Facades\DB;

$barang = DB::table('barang')
    ->select('kode_barang', 'nama_barang', 'stok', 'harga')
    ->where('stok', '>', 0)
    ->orderBy('harga', 'desc')
    ->orderBy('nama_barang', 'asc')
    ->limit(10)
    ->get();
```

`where('stok', '>', 0)` menyaring stok positif. Beberapa `where()` digabung dengan AND; kelompok kondisi OR perlu closure agar logika tidak meluas tanpa sengaja:

```php
$barang = DB::table('barang')
    ->where('stok', '>', 0)
    ->where(function ($query) {
        $query->where('nama_barang', 'like', 'B%')
            ->orWhere('nama_barang', 'like', 'K%');
    })
    ->orderBy('kode_barang')
    ->get();
```

Gunakan `whereIn()` untuk daftar nilai, `whereNull()`/`whereNotNull()` untuk NULL, `orderBy()` untuk pengurutan. `take()` setara limit, `skip()` setara offset. Pasangkan offset dengan `orderBy()` agar urutan hasil konsisten. Jangan memasukkan nama kolom atau arah urut langsung dari request; nilai identifier SQL tidak diikat sebagai parameter. Pilih kolom/arah melalui daftar yang diizinkan.

```php
$kolom = request('urut') === 'harga' ? 'harga' : 'kode_barang';
$arah = request('arah') === 'desc' ? 'desc' : 'asc';

$barang = DB::table('barang')->orderBy($kolom, $arah)->get();
```

1.4.5 Query Builder Dasar: Agregasi & Join

Agregasi menghasilkan ringkasan tanpa mengambil semua baris. Contoh berikut menghitung inventaris dari tabel yang sama:

```php
$totalJenis = DB::table('barang')->count();
$totalStok = DB::table('barang')->sum('stok');
$hargaTertinggi = DB::table('barang')->max('harga');
$hargaTerendah = DB::table('barang')->min('harga');
$rataHarga = DB::table('barang')->avg('harga');
```

Pastikan nama kolom tersedia pada skema. Periksa null/hasil kosong sebelum memformat angka pada antarmuka.

Tabel `barang` menyimpan `id_kategori`, sedangkan `kategori` menyimpan nama kategori. Gabungkan keduanya melalui kolom kunci yang sudah dipakai proyek:

```php
$daftar = DB::table('barang')
    ->leftJoin('kategori', 'barang.id_kategori', '=', 'kategori.id')
    ->select('barang.kode_barang', 'barang.nama_barang', 'kategori.nama_kategori', 'barang.stok')
    ->orderBy('barang.kode_barang')
    ->get();
```

Pastikan `kategori.id` sesuai skema nyata; jika nama kunci berbeda, ubah kolom join. `join()` (inner join) hanya menampilkan baris berpasangan; `leftJoin()` tetap menampilkan semua barang dan menghasilkan NULL untuk kategori yang tidak cocok.

`groupBy()` mengelompokkan baris untuk agregasi; `having()` menyaring hasil agregat. Contoh jumlah jenis barang per kategori:

```php
$ringkasan = DB::table('barang')
    ->select('id_kategori', DB::raw('COUNT(*) as jumlah_jenis'), DB::raw('SUM(stok) as total_stok'))
    ->groupBy('id_kategori')
    ->having('total_stok', '>', 0)
    ->get();
```

Nilai `DB::raw()` harus berupa ekspresi tetap yang ditulis pengembang. Jangan menyisipkan input pengguna ke dalam ekspresi raw karena tidak mendapat perlindungan binding otomatis.

1.4.6 Passing & Menampilkan Data ke Blade Template

Pada MVC, Controller mengambil data dan mengirimkannya ke View; Blade bertugas merender HTML. Controller proyek Modul 2 telah menggunakan pola ini:

```php
public function index()
{
    $barang = Barang::orderBy('kode_barang')->get();
    return view('barang.index', compact('barang'));
}
```

Berkas `resources/views/barang/index.blade.php` menerima variabel `$barang`. Sintaks `{{ }}` melakukan escaping HTML, sedangkan `{!! !!}` tidak. Gunakan `{{ }}` untuk data inventaris yang bisa dipengaruhi pengguna.

```blade
<h1>Daftar Barang</h1>
<table>
    <thead><tr><th>Kode</th><th>Nama</th><th>Kategori</th><th>Stok</th><th>Harga</th></tr></thead>
    <tbody>
        @forelse ($barang as $item)
            <tr>
                <td>{{ $item->kode_barang }}</td>
                <td>{{ $item->nama_barang }}</td>
                <td>{{ $item->kategori->nama_kategori ?? 'Tanpa kategori' }}</td>
                <td>{{ $item->stok }} {{ $item->satuan }}</td>
                <td>Rp {{ number_format($item->harga, 0, ',', '.') }}</td>
            </tr>
        @empty
            <tr><td colspan="5">Belum ada data barang.</td></tr>
        @endforelse
    </tbody>
</table>
```

Akses `$item->kategori` memerlukan relasi Eloquent `kategori()` yang belum ada pada source proyek saat ini. Untuk contoh yang langsung bekerja tanpa menambah relasi, kirim hasil `leftJoin()` dari Controller dengan alias kolom yang tidak ambigu, lalu render `$item->nama_kategori`. Jangan memanggil relasi sebelum didefinisikan.

Dengan paginator, tampilkan navigasi dari view:

```blade
@foreach ($barang as $item)
    <p>{{ $item->kode_barang }} — {{ $item->nama_barang }}</p>
@endforeach
{{ $barang->links() }}
```

`withQueryString()` mempertahankan filter URL saat berpindah halaman. Hindari kueri DB di Blade; pertahankan pemisahan tanggung jawab dan kirim data siap tampil dari Controller.

1.5 LATIHAN JURNAL

Studi kasus: MENAMBAHKAN DAN MENYAJIKAN DATA BARANG INVENTARIS

Lanjutkan `inventaris-laravel` dan tabel warisan pada `db_inventaris`. Catat perubahan source, hasil perintah, serta tangkapan layar halaman.

Tugas 1 — Memeriksa model dan membaca data

1. Jalankan `php artisan --version` dan pastikan proyek memakai Laravel 13.
2. Baca `app/Models/Barang.php` serta `Kategori.php`; catat tabel, timestamps, dan `$fillable`.
3. Uji koneksi dan jumlah baris melalui Tinker; simpan keluaran aktual.
4. Pastikan `/barang` memakai `Barang::orderBy('kode_barang')->get()` dan tampilkan kolom kode, nama, stok, satuan, serta harga.

Jawaban Tugas 1 — Memeriksa model dan membaca data

Versi yang terverifikasi dari proyek: Laravel Framework 13.33.0. Source `Barang.php` menetapkan `$table = 'barang'`, `$timestamps = false`, serta `$fillable` berisi `kode_barang`, `nama_barang`, `id_kategori`, `stok`, `satuan`, dan `harga`. Source `Kategori.php` menetapkan `$table = 'kategori'`, `$timestamps = false`, serta `$fillable` berisi `nama_kategori` dan `keterangan`.

Pada mesin penyusun, query jumlah baris gagal karena layanan MySQL pada `127.0.0.1:3307` menolak koneksi (basis data `db_inventaris_l13uji`). Jalankan perintah berikut setelah MySQL/DB sesuai `.env` aktif; catat hasilnya sendiri, jangan mengganti dengan angka contoh:

```text
php artisan tinker --execute="dump(DB::connection()->getPdo());"
php artisan tinker --execute="dump(App\\Models\\Barang::count(), App\\Models\\Kategori::count());"
```

Tugas 2 — Menyaring dan mengurutkan barang

1. Pada Controller, ambil barang dengan stok lebih dari nol.
2. Urutkan berdasarkan harga tertinggi, lalu nama barang.
3. Batasi tampilan menjadi 10 baris dan kirimkan ke Blade.
4. Tunjukkan bahwa parameter pencarian yang diuji tidak digabungkan ke SQL mentah.

Jawaban Tugas 2 — Menyaring dan mengurutkan barang

```php
$barang = Barang::query()
    ->where('stok', '>', 0)
    ->orderByDesc('harga')
    ->orderBy('nama_barang')
    ->limit(10)
    ->get();

return view('barang.index', compact('barang'));
```

Kueri memakai binding Laravel untuk nilai kondisi. Verifikasi halaman pada `/barang` setelah perubahan dan lampirkan tangkapan layar hasil aktual.

Tugas 3 — Menambahkan barang dengan validasi

1. Tambahkan form POST barang dengan field kode, nama, kategori, stok, satuan, dan harga.
2. Validasi input; gunakan aturan unik untuk kode serta batas minimum nol untuk stok/harga.
3. Simpan hanya `$data` hasil validasi menggunakan `Barang::create($data)`.
4. Tampilkan pesan berhasil dan buktikan baris baru tersimpan di basis data.

Jawaban Tugas 3 — Menambahkan barang dengan validasi

```php
$data = $request->validate([
    'kode_barang' => ['required', 'string', 'max:50', 'unique:barang,kode_barang'],
    'nama_barang' => ['required', 'string', 'max:150'],
    'id_kategori' => ['required', 'integer'],
    'stok' => ['required', 'integer', 'min:0'],
    'satuan' => ['required', 'string', 'max:30'],
    'harga' => ['required', 'numeric', 'min:0'],
]);

$barang = Barang::create($data);
```

Pemetaan `$fillable` pada source proyek mengizinkan enam atribut barang tersebut. Verifikasi harus dilakukan pada DB aktif: kirim form, lihat pesan berhasil, lalu cari `kode_barang` baru di tabel `barang`. Keluaran DB tidak dicantumkan di sini karena koneksi DB saat penyusunan tidak tersedia.

Tugas 4 — Menampilkan ringkasan inventaris di Blade

1. Buat query yang menghitung jumlah jenis barang dan total stok.
2. Buat daftar barang beserta nama kategorinya melalui `leftJoin()`.
3. Kirim kedua hasil dari Controller ke Blade.
4. Tampilkan data dengan escaping Blade dan sediakan pesan saat daftar kosong.

Jawaban Tugas 4 — Menampilkan ringkasan inventaris di Blade

```php
$ringkasan = [
    'jenis' => DB::table('barang')->count(),
    'stok' => DB::table('barang')->sum('stok'),
];

$barang = DB::table('barang')
    ->leftJoin('kategori', 'barang.id_kategori', '=', 'kategori.id')
    ->select('barang.kode_barang', 'barang.nama_barang', 'barang.stok', 'barang.satuan', 'barang.harga', 'kategori.nama_kategori')
    ->orderBy('barang.kode_barang')
    ->paginate(10)
    ->withQueryString();

return view('barang.index', compact('ringkasan', 'barang'));
```

```blade
<p>Jenis barang: {{ $ringkasan['jenis'] }}</p>
<p>Total stok: {{ $ringkasan['stok'] }}</p>
@forelse ($barang as $item)
    <p>{{ $item->kode_barang }} — {{ $item->nama_barang }} — {{ $item->nama_kategori ?? 'Tanpa kategori' }}</p>
@empty
    <p>Belum ada barang.</p>
@endforelse
{{ $barang->links() }}
```

Pastikan nama primary key kategori benar-benar `id`. Bukti akhir berupa halaman aktual dan query jumlah baris dari DB aktif.

Tabel pengujian:

| URL | Jenis Rute | Yang Harus Tampil |
|---|---|---|
| `/barang` | GET web | Daftar barang terurut; pesan kosong jika belum ada data |
| `/barang/create` | GET web | Form tambah barang |
| `/barang` | POST web | Validasi gagal menampilkan error; data valid disimpan |

Catatan: URL form dapat disesuaikan dengan rute yang dibuat. Jangan mengklaim penyimpanan berhasil sebelum DB aktif dan baris baru diperiksa.

[GAMBAR 3.1 — Halaman daftar barang inventaris setelah data aktual berhasil dimuat]
Gambar 3.1 Daftar Barang Inventaris

1.6 TUGAS AKHIR

Kerjakan soal berikut pada proyek `inventaris-laravel` yang sama; kumpulkan berkas jawaban, keluaran terminal, serta tangkapan layar dari eksekusi aktual.

Soal 1 — Pencarian dan pagination barang

Buat fitur pencarian barang berdasarkan `nama_barang` pada halaman daftar. a. Validasi atau batasi panjang kata kunci; b. gunakan Eloquent `where()` dengan binding dan `paginate(10)`; c. pertahankan kata kunci saat berpindah halaman dengan `withQueryString()`; d. tampilkan kondisi hasil kosong dan input pencarian yang sudah di-escape. Lampirkan bukti pencarian serta perpindahan halaman.

Jawaban Soal 1 — Pencarian dan pagination barang

```php
$keyword = (string) request('q', '');

$barang = Barang::query()
    ->where('nama_barang', 'like', '%' . $keyword . '%')
    ->orderBy('kode_barang')
    ->paginate(10)
    ->withQueryString();

return view('barang.index', compact('barang', 'keyword'));
```

```blade
<form method="GET" action="/barang">
    <input name="q" value="{{ $keyword }}" maxlength="100">
    <button type="submit">Cari</button>
</form>

@forelse ($barang as $item)
    <p>{{ $item->kode_barang }} — {{ $item->nama_barang }}</p>
@empty
    <p>Tidak ada barang yang cocok.</p>
@endforelse

{{ $barang->links() }}
```

Validasi panjang query dapat dilakukan sebelum query (misalnya melalui Request validation). Lampirkan hasil aktual; jumlah hasil bergantung pada isi DB.

Soal 2 — Laporan stok per kategori

Buat laporan total stok per kategori. a. Gunakan `leftJoin()` agar kategori tetap terlihat walaupun tidak memiliki barang; b. kelompokkan hasil berdasarkan ID dan nama kategori; c. gunakan agregasi `SUM`; d. jelaskan perbedaan `where()` dan `having()` serta keamanan penggunaan `DB::raw()`. Sertakan kode dan keluaran aktual.

Jawaban Soal 2 — Laporan stok per kategori

```php
$laporan = DB::table('kategori')
    ->leftJoin('barang', 'kategori.id', '=', 'barang.id_kategori')
    ->select(
        'kategori.id',
        'kategori.nama_kategori',
        DB::raw('COALESCE(SUM(barang.stok), 0) as total_stok')
    )
    ->groupBy('kategori.id', 'kategori.nama_kategori')
    ->havingRaw('COALESCE(SUM(barang.stok), 0) >= ?', [0])
    ->orderBy('kategori.nama_kategori')
    ->get();
```

`where()` menyaring baris sebelum pengelompokan; `having()` menyaring kelompok setelah agregasi. Parameter pada `havingRaw()` diikat, sedangkan nama tabel/kolom dan ekspresi SQL harus tetap berasal dari kode tepercaya. Sesuaikan kunci kategori terhadap skema proyek, lalu sertakan hasil run aktual.

Soal 3 — Analisis keamanan Blade dan Mass Assignment

Tulis esai 300–400 kata dengan membahas: a. risiko penggunaan `$request->all()` bersama `create()`; b. peran `$fillable` dan validasi; c. perbedaan escaping `{{ }}` dan `{!! !!}` serta contoh risiko XSS; d. alasan kueri ditempatkan di Controller/Model, bukan Blade. Hubungkan penjelasan dengan model `Barang` pada proyek.

Jawaban Soal 3 — Analisis keamanan Blade dan Mass Assignment

Pada proyek Sistem Inventaris Barang, form tambah barang menerima data yang berasal dari permintaan HTTP. Data tersebut tidak boleh langsung diteruskan ke `Barang::create($request->all())`. Isi request dikendalikan klien dan dapat memuat atribut tambahan yang tidak ditampilkan pada form, misalnya nilai primary key atau kolom internal. Jika atribut tersebut dapat diisi massal, pengguna berpotensi mengubah data yang seharusnya dikendalikan aplikasi. Karena itu Controller perlu memvalidasi setiap field dengan `$request->validate()` dan meneruskan hanya array hasil validasi kepada model. Pada model `Barang`, `$fillable` menjadi whitelist atribut yang boleh diisi massal: `kode_barang`, `nama_barang`, `id_kategori`, `stok`, `satuan`, dan `harga`. Dua lapisan ini memiliki fungsi berbeda: validasi memeriksa kelengkapan, format, batas nilai, dan aturan bisnis; `$fillable` membatasi atribut yang dapat diisi melalui mass assignment.

Blade juga memerlukan perlindungan saat menampilkan data. Ekspresi `{{ $item->nama_barang }}` meng-escape karakter HTML khusus sebelum mengirimkannya ke browser. Jika nama barang berisi markup seperti tag `<script>`, browser memperlakukannya sebagai teks, bukan menjalankan skrip. Sebaliknya, `{!! $nilai !!}` menghasilkan HTML tanpa escaping. Penggunaan sintaks tersebut terhadap data yang berasal dari pengguna dapat membuka celah Cross-Site Scripting (XSS), misalnya skrip yang dijalankan ketika halaman daftar dibuka. Oleh sebab itu, data inventaris yang berasal dari form ditampilkan dengan `{{ }}`; `{!! !!}` hanya layak untuk HTML tepercaya yang sudah disanitasi secara benar.

Kueri sebaiknya ditempatkan di Controller atau Model agar tanggung jawab terpisah: lapisan aplikasi menyiapkan dan mengambil data, sedangkan Blade merendernya. Pemisahan ini memudahkan pengujian, pemeliharaan, serta pengamanan query. View menerima variabel yang sudah disiapkan, bukan mengakses DB sendiri. Untuk proyek ini, Controller mengambil `Barang` dan mengirimkannya ke `barang.index`; Blade menampilkan kode, nama, stok, dan harga dengan escaping. Dengan validasi, whitelist mass assignment, parameter binding, serta escaping output, alur data inventaris menjadi lebih terkontrol.

Gambar hasil pengujian:

![](../_gambar/Tugas_Akhir_3_1.png)
