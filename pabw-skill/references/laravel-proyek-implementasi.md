# Implementasi Fitur Modul di Proyek Laravel

Cara mengerjakan bagian **praktik** modul (Modul 02–07) pada `proyek/inventaris-laravel`:
memasang paket, menambah tabel/kolom, controller, view, middleware, lalu membuktikan hasilnya
dengan eksekusi nyata — bukan dengan naskah yang belum diuji.

Aturan induk: **naskah hanya boleh memuat yang sudah dijalankan.** Setiap langkah di bawah
dikerjakan dulu di proyek, keluarannya ditangkap, baru ditulis jadi sub-bab.

---

## 1. Cadangkan keadaan modul sebelumnya lebih dulu

```bash
cd ".../modul pabw/proyek/inventaris-laravel"
for d in app routes resources database config bootstrap; do cp -r "$d" "../../_sumber_v2/proyek-m<N>-backup/$d"; done
cp .env ../../_sumber_v2/proyek-m<N>-backup/.env.txt
cp composer.json composer.lock package.json ../../_sumber_v2/proyek-m<N>-backup/
```

Tanpa cadangan, langkah berikutnya bisa menghapus pekerjaan modul sebelumnya secara permanen
(proyek ini tidak memakai git).

## 2. Paket starter kit menimpa berkas proyek

`php artisan breeze:install blade` **menimpa** dua berkas yang sudah berisi hasil modul lalu:

| Berkas | Akibat |
|---|---|
| `routes/web.php` | seluruh rute barang/kategori/laporan hilang, diganti rute dashboard + profile |
| `resources/views/layouts/app.blade.php` | layout Bootstrap lama hilang; view `@extends('layouts.app')` + `@yield('isi')` tidak lagi cocok karena layout Breeze berbasis komponen `{{ $slot }}` |

Prosedur yang terbukti:

1. Cadangkan (langkah 1), baru pasang paket.
2. Pulihkan rute lama, lalu **gabungkan**: beranda publik, grup `auth` untuk halaman data,
   sub-grup peran, `require __DIR__.'/auth.php';` di akhir.
3. Simpan layout proyek dengan nama sendiri — `resources/views/layouts/inventaris.blade.php` —
   dan arahkan seluruh view lama ke situ (`@extends('layouts.inventaris')`).
   Jangan mengonversi view Bootstrap ke Tailwind di tengah modul: itu pekerjaan terpisah dan
   memakan seluruh sesi.
4. Biarkan `layouts/app.blade.php` tetap milik Breeze untuk halaman auth/profile.

Hasilnya dua rumpun tampilan: halaman auth Tailwind (Breeze + Vite) dan halaman aplikasi
Bootstrap lokal `public/vendor/`. Ini disengaja agar tetap jalan tanpa internet, dan tetap
harus dijelaskan di modul supaya praktikan tidak bingung.

`breeze:install blade` pada Laravel 13 **sudah menjalankan `npm install` + `npm run build`
sendiri** — keluarannya memuat jumlah paket npm dan blok `Vite build` beserta nama berkas hasil.
Jangan menulis langkah npm terpisah di modul seolah wajib; sebut keduanya sebagai langkah manual
hanya bila build gagal atau `node_modules` dihapus.

Untuk MEREKAM keluaran `composer require` / `breeze:install` sebagai gambar tanpa merusak proyek:
jalankan pada **salinan** folder proyek (`shutil.copytree` ke `_uji_<nama>`, jalankan di sana,
rekam stdout, lalu `shutil.rmtree`). Pada proyek asli perintah itu menimpa `routes/web.php` dan
`layouts/app.blade.php` untuk kedua kalinya.

## 3. API Laravel 13 berbeda dari tutorial lama

| Hal | Bentuk yang benar di Laravel 13 |
|---|---|
| Daftar kolom terisi | atribut PHP `#[Fillable([...])]`, bukan properti `protected $fillable` |
| Kolom tersembunyi | `#[Hidden([...])]` |
| Cast | method `protected function casts(): array` |
| Alias middleware | `bootstrap/app.php` → `->withMiddleware(fn (Middleware $m) => $m->alias([...]))` |
| `app/Http/Kernel.php` | tidak ada |
| Cast password | `'password' => 'hashed'` sudah default |

Kolom peran (`is_admin`) **jangan** dimasukkan ke `Fillable`: formulir registrasi Breeze memakai
mass assignment, sehingga peran bisa diisi sendiri oleh pendaftar. Isi lewat
`forceFill(['is_admin' => true])->save()` di seeder, dan tambahkan cast `'is_admin' => 'boolean'`.

## 4. Urutan rute: segmen literal sebelum parameter

`/barang/sampah` harus didaftarkan **sebelum** `/barang/{barang}`; kalau tidak, kata `sampah`
dibaca sebagai id dan halaman admin tidak pernah tercapai. Bungkus sub-grup peran di dalam grup
`auth` supaya urutannya tetap terbaca satu tempat:

```php
Route::middleware('auth')->group(function () {
    Route::get('/dashboard', [DashboardController::class, 'index'])->name('dashboard');
    Route::get('/barang', [BarangController::class, 'index']);

    Route::middleware('admin')->group(function () {          // literal dulu
        Route::get('/barang/sampah', [BarangController::class, 'sampah']);
        Route::post('/barang/{id}/pulihkan', [BarangController::class, 'pulihkan'])->whereNumber('id');
    });

    Route::get('/barang/{barang}', [BarangController::class, 'show']);   // parameter kemudian
});
```

## 5. Halaman galat sendiri, bukan bawaan framework

`abort(403)` memakai `resources/views/errors/403.blade.php` bila berkasnya ada. Tanpa itu yang
tertangkap layar adalah halaman galat bawaan: nyaris putih seluruhnya (sekitar 8 KB, puluhan
warna unik) dan tidak layak masuk modul. Halaman 403 buatan sendiri sekaligus jadi tempat
menjelaskan beda autentikasi ("siapa Anda") dan otorisasi ("apa yang boleh Anda lakukan").

## 6. Bukti runtime dengan curl, tanpa peramban

Ambil token CSRF dari form, simpan cookie, lalu POST. Semua status di bawah harus dicatat apa
adanya untuk tabel pengujian di modul.

```bash
T="$LOCALAPPDATA/Temp/m<N>-$(date +%H%M%S)"; mkdir -p "$T"
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:8000/barang          # tanpa login -> 302
curl -s -c "$T/ck.txt" -o "$T/login.html" http://127.0.0.1:8000/login
TOKEN=$(grep -o 'name="_token" value="[^"]*"' "$T/login.html" | head -1 | sed 's/.*value="//;s/"//')
curl -s -b "$T/ck.txt" -c "$T/ck.txt" -o /dev/null -w "%{http_code}\n" \
  -X POST http://127.0.0.1:8000/login -d "_token=$TOKEN" -d "email=..." -d "password=..."
curl -s -b "$T/ck.txt" -o /dev/null -w "%{http_code}\n" http://127.0.0.1:8000/dashboard   # 200
```

- **Jangan membersihkan folder temp dengan `rm -f "$T"/*` di dalam batch uji.** Pola itu
  memicu gerbang keamanan dan seluruh batch tidak dijalankan. Pakai folder baru bernama unik
  tiap kali (`m<N>-$(date +%H%M%S)`), jadi tidak perlu menghapus apa pun.
- Bukti logout terkuat bukan halaman redirect, melainkan isi tabel `sessions`. Kosongkan dulu
  tabelnya (`TRUNCATE TABLE sessions`) sebelum alur uji, lalu tangkap `SELECT COUNT(*) FROM sessions`
  sebelum login dan sesudah `POST /logout` sehingga angkanya **1 lalu 0** — bukan angka sisa sesi
  tamu dari percobaan sebelumnya. Pakai `COUNT(*)`, bukan `SELECT kolom`: `COUNT(*)` selalu
  mengembalikan satu baris, sedangkan hasil kosong tidak mencetak apa pun dan gambarnya tampak
  rusak.

## 7. Tangkapan layar alur login (puppeteer-core)

```bash
NODE_PATH=C:/Salman/PROJEK/JagoAISchool/node_modules node _tools/tangkap-ui-modul<N>.cjs "_gambar/_mentah_m<N>"
```

Skrip memakai `puppeteer-core` + `executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe'`,
`headless: 'new'`, `defaultViewport 1280x900`, `fullPage: true`.

- **Logout wajib mengirim form**, bukan `page.goto('/logout')`. Rute logout hanya menerima POST;
  GET tidak mengakhiri sesi, sehingga langkah berikutnya masih dalam keadaan login dan skrip
  mati di `input tidak ditemukan: email`. Bentuk yang benar:
  `await Promise.all([page.waitForNavigation(), form.evaluate(f => f.submit())])`.
- Periksa setiap PNG sebelum dipasang: ukuran berkas + jumlah warna unik + persentase piksel
  terang. PNG ~8 KB dengan <100 warna unik berarti halaman kosong — ulangi, jangan dipasang.
- Alur yang perlu ditangkap untuk modul autentikasi: register, dashboard setelah register,
  login, redirect saat belum login, `intended()` kembali ke halaman tujuan, dashboard per peran,
  halaman 403, keadaan setelah logout, batas percobaan login, dashboard peran lain.

## 8. Klaim materi diuji, bukan diulang

Materi Praklabs memuat klaim perilaku yang tidak selalu terjadi. Contoh nyata: "halaman
sebelumnya tidak boleh dapat diakses kembali melalui tombol Back setelah logout". Yang terukur:
tombol Back **menampilkan cache peramban** (halaman sama persis), tetapi permintaan sungguhan
tetap ditolak `302` ke halaman login. Tulis dua fakta itu beserta mekanismenya; jangan mengulang
klaim materi dan jangan menyimpulkan hanya dari tangkapan layar.

## 9. Akun uji wajib tercantum di naskah

Setiap modul yang memperkenalkan login harus menuliskan **akun uji beserta kata sandinya** di
naskah — biasanya di jawaban Tugas Jurnal tempat tabel `users` ditampilkan. Kata sandi hanya ada
di dalam seeder; praktikan yang tidak diberi tahu akan berhenti di halaman login dan tidak bisa
mengerjakan sisa jurnal. Sertakan potongan `UserSeeder` (email + `Hash::make('…')` +
`forceFill(['is_admin' => …])`) dan satu kalimat penutup berbentuk "akun uji yang dipakai adalah
<email> dengan kata sandi <…>". Jangan mengandalkan praktikan menebak atau menjalankan
`migrate:fresh --seed` sendiri.

Saat menulis tabel `users` di naskah, hitung barisnya langsung dari basis data (`SELECT id, name,
email, is_admin FROM users ORDER BY id`) — akun hasil registrasi saat menguji ikut tersimpan dan
jumlah barisnya bukan jumlah akun yang Anda buat.

## 10. REST API (Modul 06)

- `php artisan make:controller Api/BarangController --api --model=Barang` menghasilkan LIMA
  method tanpa create/edit, dan karena `--model` parameter method-nya berupa route model binding
  (`show(Barang $barang)`, bukan `string $id`). Stub hasil generate tidak bisa ditimpa
  `write_file` — hapus dulu (`rm -f`), baru tulis isi sebenarnya.
- `Route::apiResource('barang', …)` mendaftarkan 5 rute. Verifikasi jumlahnya dengan
  `php artisan route:list --path=api` (dua resource + rute `/user` = 11 rute), jangan dihitung
  dari berkas rute.
- **Penanganan galat JSON terpusat ada di `bootstrap/app.php` → `withExceptions`,** bukan
  `app/Exceptions/Handler.php` (tidak ada di Laravel 11+). Periksa `ValidationException` SEBELUM
  `HttpExceptionInterface`: `ValidationException` bukan turunan HttpException, jadi urutan
  terbalik mengubah 422 menjadi 500. Kembalikan `null` untuk permintaan non-API supaya halaman
  galat web tetap HTML.
- **Pesan validasi berbahasa Indonesia** tanpa menyalin seluruh terjemahan: `APP_LOCALE=id` di
  `.env` (ubah dengan skrip `re.sub`, jangan lewat baris shell) + `lang/id/validation.php`
  sebagian, hanya aturan yang dipakai plus blok `attributes`. Kunci yang tidak dicantumkan
  otomatis jatuh ke pesan Inggris, jadi tidak perlu menyalin ratusan baris.
- **Baris terhapus lunak tetap memakan aturan `unique`.** Skrip tangkapan gambar yang POST kode
  tetap (mis. `BRG-020`) akan dijawab 422 pada jalan kedua. Bersihkan lebih dulu dan sesudahnya:
  `Model::withTrashed()->whereIn('kode_barang', [...])->forceDelete()` di awal DAN akhir skrip,
  lalu pastikan jumlah baris kembali seperti semula. Perilaku ini juga layak ditulis sebagai
  temuan di naskah, bukan dianggap bug validasi.
- **`Barang` memakai `$timestamps = false` dan hanya memiliki `created_at`** (diisi basis data).
  Setelah `create()` panggil `refresh()->load('kategori')` agar body 201 sama bentuknya dengan
  body PUT. Kolom `decimal` (harga) kembali sebagai string `"55000.00"` — jelaskan di naskah,
  jangan diubah menjadi float.
- **Koleksi Postman v2.1** disimpan di `postman/` dengan variabel koleksi (`baseUrl`, `idBaru`)
  dan skrip `pm.test`. Permintaan POST menyimpan pengenal baru lewat
  `pm.collectionVariables.set('idBaru', pm.response.json().data.id)` sehingga PATCH/DELETE
  berikutnya tidak perlu diedit manual. Newman tidak diperlukan. Sertakan padanan `curl` di
  naskah karena Postman bisa tidak tersedia di laboratorium.

## 11. Lingkungan

MySQL manual port **3307** (datadir `data/mysql-8`), PHP 8.3 di Laragon, cara start/stop dan
verifikasi runtime: `references/lingkungan-windows.md`. Matikan MySQL manual setelah selesai agar
tidak bentrok dengan Laragon GUI.
