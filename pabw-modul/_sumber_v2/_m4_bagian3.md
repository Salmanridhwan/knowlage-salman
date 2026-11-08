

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
{{-- pembacaan: kunci yang sama + kelas CSS menurut jenisnya --}}
@if (session('status'))
    <p class="pesan status">{{ session('status') }}</p>
@endif
```

Kelas `pesan status` itulah yang menentukan warna hijau, sedangkan `pesan galat`
menentukan warna merah. Karena kunci dan kelasnya berpasangan, menambah jenis
pesan baru cukup menambah satu pasangan kunci dan satu aturan CSS.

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
    echo '<p class="pesan status">' . htmlspecialchars($pesan) . '</p>';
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

@if (session($tipe))
    <p class="pesan {{ $tipe }}">{{ session($tipe) }}</p>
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
