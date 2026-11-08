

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
