

================================================================================
1.4.5  Proteksi Sistem Menggunakan Middleware auth
================================================================================

a. Kedudukan middleware dalam permintaan HTTP

Middleware adalah lapisan kode yang dijalankan di antara permintaan dari
peramban dan logika aplikasi pada controller. Middleware dapat memeriksa
permintaan, mengubahnya, meneruskannya, atau menghentikannya dan mengembalikan
respons lain. Karena posisinya sebelum controller, middleware menjadi tempat yang
tepat untuk pemeriksaan keamanan: bila pemeriksaan gagal, permintaan tidak
pernah mencapai kode yang membaca atau mengubah data.

Empat karakteristik middleware yang perlu diingat:

1. Dapat memeriksa permintaan sebelum mencapai controller, misalnya memeriksa
   sesi login atau token.
2. Dapat menghentikan permintaan dan langsung mengembalikan respons, misalnya
   mengalihkan ke halaman login.
3. Dapat dijalankan berantai sehingga beberapa pemeriksaan dilakukan berurutan.
4. Dapat diberi nama pendek (alias) agar dapat dipanggil pada definisi rute.

b. Middleware autentikasi bawaan Laravel

Laravel menyediakan beberapa middleware autentikasi yang siap dipakai:

1. `auth` memastikan permintaan berasal dari pengguna yang sudah login. Pengguna
   yang belum login dialihkan ke halaman login.
2. `guest` memastikan pengguna belum login. Dipasang pada halaman login dan
   registrasi agar pengguna yang sudah masuk tidak membukanya lagi.
3. `verified` memastikan alamat email pengguna sudah diverifikasi.
4. `password.confirm` meminta pengguna memasukkan ulang kata sandi sebelum
   membuka area sensitif.

Middleware `auth` dan `guest` bekerja sebagai pasangan: yang satu menutup
halaman untuk pengguna anonim, yang lain menutup halaman untuk pengguna yang
sudah masuk. Keduanya membaca keadaan yang sama, yaitu sesi, tetapi menuntut
keadaan yang berlawanan.

c. Tiga cara memasang middleware pada rute

Cara pertama adalah menempelkan middleware pada satu rute.

```php
Route::get('/laporan/stok', [BarangController::class, 'laporanStok'])
    ->middleware('auth');
```

Cara kedua adalah membungkus sekelompok rute. Cara ini yang dipakai pada modul
ini karena seluruh halaman data memang harus terlindungi.

```php
Route::middleware('auth')->group(function () {
    Route::get('/barang', [BarangController::class, 'index']);
    Route::get('/kategori', [KategoriController::class, 'index']);
});
```

Cara ketiga adalah memasang middleware dari dalam controller melalui method
`__construct()`. Cara ini berguna bila satu controller memuat aksi publik dan
aksi privat sekaligus, tetapi membuat pemeriksaan tersembunyi dari berkas rute
sehingga lebih sulit ditelusuri. Untuk proyek ini, cara kedua dipilih agar
seluruh aturan akses terbaca di satu tempat.

d. Menerapkan proteksi pada proyek

Berkas `routes/web.php` proyek disusun ulang menjadi tiga bagian: rute publik,
rute untuk pengguna yang sudah login, dan rute khusus admin. Perhatikan bahwa
rute `/barang/sampah` didaftarkan sebelum `/barang/{barang}`.

```php
Route::get('/', function () {
    return view('beranda', [ /* ringkasan angka */ ]);
})->name('beranda');

Route::get('/halo', [HaloController::class, 'index']);

Route::middleware('auth')->group(function () {
    Route::get('/dashboard', [DashboardController::class, 'index'])->name('dashboard');

    Route::get('/barang', [BarangController::class, 'index']);
    Route::get('/barang/create', [BarangController::class, 'create']);
    Route::post('/barang', [BarangController::class, 'store']);
    Route::get('/laporan/stok', [BarangController::class, 'laporanStok']);

    Route::get('/kategori', [KategoriController::class, 'index']);

    Route::middleware('admin')->group(function () {
        Route::get('/barang/sampah', [BarangController::class, 'sampah']);
        Route::post('/barang/{id}/pulihkan', [BarangController::class, 'pulihkan'])->whereNumber('id');
    });

    Route::get('/barang/{barang}', [BarangController::class, 'show']);
    Route::get('/barang/{barang}/edit', [BarangController::class, 'edit']);
    Route::put('/barang/{barang}', [BarangController::class, 'update']);
    Route::delete('/barang/{barang}', [BarangController::class, 'destroy']);

    Route::get('/profile', [ProfileController::class, 'edit'])->name('profile.edit');
    Route::patch('/profile', [ProfileController::class, 'update'])->name('profile.update');
    Route::delete('/profile', [ProfileController::class, 'destroy'])->name('profile.destroy');
});

require __DIR__.'/auth.php';
```

Urutan pendaftaran rute berpengaruh. Laravel mencocokkan alamat dari rute yang
didaftarkan lebih dulu, sehingga `/barang/sampah` harus berada di atas
`/barang/{barang}`. Bila urutannya terbalik, kata "sampah" akan dibaca sebagai
nilai parameter `{barang}` dan halaman sampah tidak pernah tercapai.

Untuk memastikan middleware benar-benar menempel pada rute yang tepat, jalankan
perintah berikut dan periksa kolom Middleware.

```text
php artisan route:list -v
```

[GAMBAR 5.13 — Tangkapan layar terminal berisi keluaran perintah php artisan
route:list -v yang memperlihatkan kolom Middleware untuk rute dashboard, barang,
sampah, dan logout.]
Gambar 5.13 Proteksi Sistem Menggunakan Middleware auth

e. Middleware otorisasi berbasis peran

Middleware `auth` berhenti pada pertanyaan "sudah login atau belum". Pertanyaan
berikutnya, yaitu "boleh atau tidak", memerlukan middleware tersendiri. Pada
proyek ini dibuat middleware `EnsureUserIsAdmin` yang memeriksa kolom is_admin.

```php
<?php

namespace App\Http\Middleware;

use Closure;
use Illuminate\Http\Request;
use Symfony\Component\HttpFoundation\Response;

class EnsureUserIsAdmin
{
    public function handle(Request $request, Closure $next): Response
    {
        if (! $request->user() || ! $request->user()->is_admin) {
            abort(403, 'Halaman ini hanya dapat dibuka oleh pengguna berperan admin.');
        }

        return $next($request);
    }
}
```

Middleware itu belum dapat dipanggil dengan nama pendek sebelum didaftarkan
sebagai alias. Sejak Laravel 11, pendaftaran dilakukan pada berkas
`bootstrap/app.php`, bukan lagi pada `app/Http/Kernel.php`.

```php
->withMiddleware(function (Middleware $middleware): void {
    $middleware->alias([
        'admin' => \App\Http\Middleware\EnsureUserIsAdmin::class,
    ]);
})
```

[GAMBAR 5.14 — Panel editor kode yang menampilkan berkas middleware
EnsureUserIsAdmin beserta potongan pendaftaran alias pada bootstrap/app.php.]
Gambar 5.14 Proteksi Sistem Menggunakan Middleware auth

f. Kode status yang tepat

Middleware `auth` dan middleware peran menolak dengan cara yang berbeda, dan
perbedaan itu disengaja:

| Keadaan pengguna | Penolakan | Alasan |
| Belum login | 302 ke halaman login | Pengguna belum dikenal, jadi diminta mengenalkan diri |
| Sudah login, bukan admin | 403 Forbidden | Pengguna sudah dikenal, tetapi tidak berhak |
| Sudah login, bukan admin (rute auth saja) | 200 | Rute memang tidak dibatasi peran |

Membedakan keduanya membuat perilaku aplikasi dapat diprediksi: pengguna yang
belum login selalu dibawa ke halaman login, sedangkan pengguna yang sudah login
tidak dibawa ke mana-mana ketika ditolak, cukup diberi tahu bahwa ia tidak
berhak.

g. Membuktikan penolakan terjadi di sisi server

Bukti pertama adalah tanggapan server ketika akun berperan staf membuka halaman
khusus admin. Halaman yang tampil bukan halaman login, melainkan halaman 403,
karena middleware `auth` sudah lolos dan middleware `admin` yang menolak.

[GAMBAR 5.15 — Tangkapan layar halaman 403 yang tampil ketika akun berperan staf
membuka alamat /barang/sampah.]
Gambar 5.15 Proteksi Sistem Menggunakan Middleware auth

Bukti kedua adalah tampilan dashboard akun staf. Menu Sampah tidak dirender sama
sekali karena kondisi `@if (auth()->user()->is_admin)` tidak terpenuhi. Namun
menghilangnya menu itu bukan alasan halaman aman; keamanannya datang dari
middleware, sedangkan penyembunyian menu hanya mencegah kekeliruan bagi pengguna.

[GAMBAR 5.16 — Tangkapan layar dashboard akun berperan staf yang tidak memuat
menu Sampah, dengan keterangan bahwa menu itu hanya tersedia untuk admin.]
Gambar 5.16 Proteksi Sistem Menggunakan Middleware auth

h. Kesalahan yang sering terjadi

1. Menyembunyikan menu lalu menganggap halaman sudah aman. Alamat tetap dapat
   diketik langsung, sehingga middleware tetap wajib dipasang.
2. Memasang middleware pada rute yang salah karena rute berparameter didaftarkan
   lebih dulu, seperti kasus `/barang/sampah` di atas.
3. Memakai `abort(401)` untuk pengguna yang sudah login tetapi tidak berhak.
   Kode 401 berarti belum terautentikasi, sedangkan keadaan itu seharusnya 403.
4. Lupa mendaftarkan alias middleware sehingga muncul galat bahwa middleware
   `admin` tidak ditemukan.
