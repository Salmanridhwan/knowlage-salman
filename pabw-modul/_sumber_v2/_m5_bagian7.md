

================================================================================
1.4.6  Perancangan Dashboard Sederhana Pasca-Login
================================================================================

a. Peran dashboard dalam alur aplikasi

Dashboard adalah halaman pertama yang dilihat pengguna setelah login berhasil.
Fungsinya bukan sekadar halaman sambutan, melainkan pusat kendali: menampilkan
ringkasan keadaan data, menyediakan jalan menuju fitur lain, dan menegaskan
identitas pengguna yang sedang aktif. Karena itulah dashboard selalu berada di
dalam middleware `auth`, dan rute bernama `dashboard` menjadi tujuan pengalihan
bawaan setelah login maupun registrasi.

b. Prinsip perancangan yang dipakai

Empat prinsip berikut menentukan bentuk dashboard pada modul ini:

1. Ringkas. Hanya angka yang benar-benar dipakai untuk mengambil keputusan yang
   ditampilkan, yaitu jumlah barang, total stok, nilai persediaan, dan jumlah
   barang yang stoknya menipis.
2. Berasal dari data nyata. Seluruh angka dihitung dari tabel barang dan kategori
   yang sudah ada sejak Modul 3, bukan dari data contoh yang ditulis di dalam
   tampilan.
3. Konsisten dengan halaman lain. Dashboard memakai layout yang sama dengan
   halaman barang dan kategori sehingga navigasi tidak berubah bentuk.
4. Menyesuaikan peran. Bagian khusus admin hanya dirender untuk pengguna
   berperan admin, sedangkan pengguna berperan staf menerima keterangan
   pengganti.

c. Menyiapkan data di controller

Perhitungan angka dilakukan di controller, bukan di dalam tampilan. Tujuannya
agar tampilan tetap berisi penyajian, sedangkan logika pengambilan data berada di
tempat yang dapat diuji.

```php
<?php

namespace App\Http\Controllers;

use App\Models\Barang;
use App\Models\Kategori;
use Illuminate\Http\Request;
use Illuminate\View\View;

class DashboardController extends Controller
{
    public function index(Request $request): View
    {
        $batasStokMenipis = 10;

        $jumlahBarang = Barang::count();
        $jumlahKategori = Kategori::count();
        $totalStok = (int) Barang::sum('stok');
        $nilaiPersediaan = (float) Barang::selectRaw('COALESCE(SUM(stok * harga), 0) as n')->value('n');

        $barangTerbaru = Barang::with('kategori')
            ->latest('id')
            ->take(5)
            ->get();

        $stokMenipis = Barang::with('kategori')
            ->where('stok', '<=', $batasStokMenipis)
            ->orderBy('stok')
            ->take(5)
            ->get();

        $jumlahStokMenipis = Barang::where('stok', '<=', $batasStokMenipis)->count();
        $jumlahSampah = Barang::onlyTrashed()->count();

        return view('dashboard', [
            'pengguna' => $request->user(),
            'jumlahBarang' => $jumlahBarang,
            'jumlahKategori' => $jumlahKategori,
            'totalStok' => $totalStok,
            'nilaiPersediaan' => $nilaiPersediaan,
            'jumlahStokMenipis' => $jumlahStokMenipis,
            'jumlahSampah' => $jumlahSampah,
            'batasStokMenipis' => $batasStokMenipis,
            'barangTerbaru' => $barangTerbaru,
            'stokMenipis' => $stokMenipis,
        ]);
    }
}
```

Beberapa keputusan pada potongan di atas perlu dijelaskan:

1. `Barang::count()` dan `Barang::sum('stok')` memakai metode Eloquent sehingga
   tidak ada SQL mentah yang ditulis tangan.
2. `selectRaw('COALESCE(SUM(stok * harga), 0) as n')` dipakai untuk menghitung
   nilai persediaan, yaitu perkalian dua kolom. `COALESCE` mencegah hasil kosong
   ketika tabel belum berisi data, sehingga tampilan tidak perlu menangani nilai
   null.
3. `with('kategori')` melakukan eager loading relasi dari Modul 4, sehingga dua
   tabel yang ditampilkan pada dashboard hanya memicu satu kueri tambahan, bukan
   satu kueri per baris.
4. `take(5)` membatasi jumlah baris. Dashboard tidak perlu menampilkan seluruh
   isi tabel; untuk daftar lengkap sudah ada halaman /barang.
5. `Barang::onlyTrashed()->count()` hanya berfungsi karena model `Barang` memakai
   `SoftDeletes` dari Modul 4, sehingga baris yang dihapus sementara tetap dapat
   dihitung terpisah.

[GAMBAR 5.17 — Panel editor kode yang menampilkan berkas DashboardController
beserta perhitungan jumlah barang, total stok, nilai persediaan, dan daftar
barang dengan stok menipis.]
Gambar 5.17 Perancangan Dashboard Sederhana Pasca-Login

d. Menyusun tampilan dashboard

Breeze menghasilkan berkas `resources/views/dashboard.blade.php` yang memakai
`<x-app-layout>`. Layout itu berbasis komponen dengan `{{ $slot }}`, sedangkan
seluruh halaman proyek sejak Modul 3 memakai layout berbasis `@extends` dan
`@yield('isi')`. Karena Breeze juga menimpa `layouts/app.blade.php`, layout
proyek dipulihkan dengan nama baru, yaitu `layouts/inventaris.blade.php`, dan
sembilan tampilan lama diarahkan ke sana. Dashboard mengikuti layout proyek agar
navigasi dan gaya halaman tetap seragam.

Bagian penting dari tampilan dashboard adalah sebagai berikut.

```blade
@extends('layouts.inventaris')

@section('judul', 'Dashboard')

@section('isi')
    <p class="text-muted mb-0">
        Selamat datang kembali,
        <strong>{{ $pengguna->name }}</strong>
        <span class="badge {{ $pengguna->is_admin ? 'bg-warning text-dark' : 'bg-secondary' }}">
            {{ $pengguna->is_admin ? 'admin' : 'staf' }}
        </span>
    </p>

    <div class="row g-3 mb-4">
        <div class="col-12 col-md-6 col-xl-3">
            <div class="card h-100">
                <div class="card-body">
                    <div class="text-muted small mb-1">Nilai Persediaan</div>
                    <div class="kartu-angka text-dark">
                        Rp {{ number_format($nilaiPersediaan, 0, ',', '.') }}
                    </div>
                    <div class="small text-muted">stok &times; harga</div>
                </div>
            </div>
        </div>
    </div>

    @if ($pengguna->is_admin)
        <a href="{{ url('/barang/sampah') }}" class="btn btn-sm btn-outline-danger">Buka Sampah</a>
    @else
        <div class="alert alert-secondary mt-3 mb-0 small">
            Anda masuk sebagai <strong>staf</strong>. Menu Sampah dan pemulihan data
            hanya tersedia untuk pengguna berperan admin.
        </div>
    @endif
@endsection
```

Tiga hal yang perlu diperhatikan pada tampilan tersebut:

1. `{{ $pengguna->name }}` dan `{{ $pengguna->email }}` diisi dari objek pengguna
   yang sedang login, yang diteruskan controller melalui `$request->user()`.
   Kurung kurawal ganda melakukan escaping sehingga aman terhadap penyisipan
   HTML.
2. `number_format()` memformat angka rupiah dan jumlah stok agar terbaca, tanpa
   mengubah nilainya.
3. `@if ($pengguna->is_admin)` memisahkan tampilan admin dan staf. Bagian ini
   hanya mengatur tampilan; penolakan akses tetap dikerjakan middleware pada
   sub-bab sebelumnya.

e. Hasil yang tampil

Dashboard akun admin menampilkan empat kartu ringkasan, dua tabel, dan satu area
khusus admin. Angka pada gambar berikut berasal dari basis data proyek, yaitu 19
barang, 438 unit stok, dan nilai persediaan Rp 16.492.000.

[GAMBAR 5.18 — Tangkapan layar dashboard akun admin yang memperlihatkan empat
kartu ringkasan, tabel Barang Terbaru, tabel Perlu Ditambah, dan area admin
beserta tombol Buka Sampah.]
Gambar 5.18 Perancangan Dashboard Sederhana Pasca-Login

f. Kesalahan yang sering terjadi

1. Menghitung angka di dalam tampilan dengan memanggil model langsung dari
   Blade. Cara itu membuat tampilan bergantung pada basis data dan sulit diuji.
2. Melupakan eager loading sehingga halaman memicu puluhan kueri untuk tabel
   yang hanya berisi lima baris.
3. Menampilkan seluruh isi tabel pada dashboard tanpa batas, sehingga halaman
   menjadi panjang dan lambat ketika data bertambah.
4. Menaruh tautan ke halaman khusus admin tanpa memeriksa peran, sehingga
   pengguna berperan staf melihat tombol yang akan menolaknya dengan 403.
