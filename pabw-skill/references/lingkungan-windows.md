# Lingkungan Windows — Pitfalls Mesin Ini (PABW)

## PHP, MySQL, Composer

- **`php` dan `mysql` TIDAK ada di PATH bash.** Pakai jalur eksplisit:
  - PHP  : `C:/Salman/Aplikasi/laragon/bin/php/php-8.3.26-Win32-vs16-x64/php.exe`
  - MySQL: `C:/Salman/Aplikasi/laragon/bin/mysql/mysql-8.0.30-winx64/bin/mysql.exe`
    (client) dan `.../bin/mysqld.exe` (server)
  - Lint proyek: loop `php.exe -l` atas `find . -name "*.php"`.
- **Composer** ada di `C:/ProgramData/ComposerSetup/bin/composer.phar` (2.8.11); panggil
  `php "C:/ProgramData/ComposerSetup/bin/composer.phar" ...`. Shim `composer`/`laravel` di
  bash gagal ("Could not open input file: /c/..."). Ekstensi `curl` PHP mati → composer
  mencetak peringatan lambat; `mysqli`/`pdo_mysql` aktif, `sqlite3`/`pdo_sqlite` MATI.
- **MySQL sering tidak jalan** (tanpa service; Laragon di-start manual). Kalau
  `ERROR 2003 (HY000)`:
  ```
  mysqld.exe --datadir="C:/Salman/Aplikasi/laragon/data/mysql-8" --port=3307 --console --bind-address=127.0.0.1
  ```
  sebagai background, tunggu ~15 detik. **Pakai port 3307** (hindari bentrok dengan Laragon
  GUI di 3306). Data dir: `data/mysql-8` (8.0.30) atau `data/mysql-8.4`. Matikan lagi setelah
  selesai supaya tidak bentrok dengan Laragon GUI.
- **Jangan hapus tabel/database user untuk "membersihkan" saat verifikasi** — aksi destruktif
  kena safety-gate. Uji di database terpisah (mis. `CREATE DATABASE db_inventaris_l13`).
- **`.env` tidak bisa dibaca `read_file`** (dianggap berkas rahasia); `terminal` bisa.
  Untuk mengubah nilai `.env` secara idempoten, pakai skrip Python kecil
  (`re.sub(r"(?m)^KEY=.*$", ...)`, tambahkan kalau belum ada) — jangan penyunting baris shell.

## Prasyarat instalasi praktikan (terverifikasi 2026-09-28)

- **XAMPP Windows native mentok di PHP 8.2.12** (apachefriends.org/download.html, dicek
  2026-09-28: hanya 8.0.30 / 8.1.25 / 8.2.12). Entri "XAMPP for Browsers & 8.3.12" adalah
  XAMPP versi browser (Alpine/WASM) — **bukan** installer native, tidak bisa dipakai praktikum.
  Jadi praktikan ber-XAMPP wajib menukar folder `php` ke build 8.3+ dari windows.php.net
  (TS, `php-8.3.x-Win32-vs16-x64.zip`, salin `php.ini` lama, butuh VC++ Redistributable).
- **Laragon 8.x membundel PHP 8.3**, dan `Tools > Quick Add > PHP` mengunduh+daftar versi
  PHP lain otomatis. Laragon memakai "Free License Policy" (tanpa paywall, ada lisensi
  komersial tahunan terpisah) → pilihan paling ringan untuk praktikan.
- **Composer GAGAL SENYAP ke Laravel lama kalau PHP < 8.3.** Diuji di mesin ini dengan PHP
  8.1.10: `composer create-project laravel/laravel demo81` tidak error, hanya mencetak
  `Cannot use laravel/laravel's latest version v13.10.1 as it requires php ^8.3 which is not
  satisfied by your platform.` lalu **memasang `laravel/laravel` v10.3.3** → `laravel/framework`
  v10.50.3. Praktikan bisa mengerjakan modul Laravel 13 di atas Laravel 10 tanpa sadar.
  **Setiap naskah modul wajib memuat langkah pembuktian versi**: `php -v` harus 8.3+,
  `php artisan --version` harus `Laravel Framework 13.x`; kalau keluar 10.x = gejala PHP lama.
- **`laravel/framework` per minor** (packagist, 2026-09-28): v13.x → `php ^8.3`; v12.69.2 dan
  v11.56.1 → `php ^8.2` (jadi mundur ke Laravel 12 = XAMPP 8.2.12 bawaan langsung jalan).
- **Ekstensi wajib v13.33.0** (dari `composer.lock`): `ext-ctype`, `ext-filter`, `ext-hash`,
  `ext-mbstring`, `ext-openssl`, `ext-session`, `ext-tokenizer`, plus `pdo_mysql` untuk MySQL.
  Semua sudah aktif di bawaan XAMPP/Laragon — bukan sumber masalah.
- **`welcome.blade.php` Laravel 13 memakai `@vite([...])`** → tanpa `npm install && npm run
  build` halaman pertama praktikan menampilkan `Vite manifest not found`. Solusi modul:
  view sendiri tidak memakai `@vite` (proyek `inventaris-laravel` sudah begitu).
- **Perkiraan bobot & waktu**: `vendor/` proyek Laravel 13 = **46,1 MB / 8.851 berkas**;
  110 paket + autoload butuh ~2 menit di koneksi mesin ini. Angka ini dipakai untuk paket
  proyek offline (tanpa Composer) bila lab menuntut instalasi mandiri ditiadakan.

## Laravel 13 (terverifikasi 2026-09-26)

- Laravel **13.33.0** berjalan di Laragon **PHP 8.3.26**; `laravel/framework` v13 butuh
  `php ^8.3` → praktikan harus memakai PHP 8.3+ (XAMPP/Laragon).
- **`composer create-project` JANGAN dijalankan sebagai proses background Hermes.** Gagal
  senyap: skeleton tersalin tetapi `vendor/` dan `composer.lock` tidak ada, exit 1, dan satu-
  satunya keluaran `stdin is not a tty`. Jalankan **foreground**, stdout dialihkan ke berkas log.
- **Sebagian `vendor/` bisa kosong** setelah instalasi besar → `dump-autoload`/`install`
  berhenti dengan `Could not scan for classes inside ".../symfony/polyfill-phpNN/Resources/stubs"`
  dan `artisan` mati (`Class "Illuminate\Foundation\Application" not found`). Perbaikan:
  `php composer.phar reinstall <paket> --no-autoloader` tiap paket kosong, lalu `dump-autoload`.
- **Bawaan `.env` Laravel = `DB_CONNECTION=sqlite`**, padahal `extension=sqlite3` masih
  dikomentari di `php.ini` Laragon (DLL ada di `ext/`) → beranda **HTTP 500**
  `could not find driver (Connection: sqlite ...)`. Jalur yang dipakai modul: ubah `.env` ke
  MySQL lalu `php artisan migrate` → beranda 200 (sudah terbukti).
- **Tabrakan tabel `users` M1 vs migration Laravel**: `db_inventaris` hasil Modul 1 sudah
  berisi `users` buatan sendiri (kolom `nama`), sedangkan migration bawaan Laravel membuat
  `users` (kolom `name`) → `SQLSTATE[42S01] Table 'users' already exists`. Harus diselesaikan
  sebelum `migrate`; Laravel mengambil alih tabel `users` (fondasi auth Modul 5).

## Tangkapan layar aplikasi (Chrome headless)

- **WAJIB pakai `--virtual-time-budget=10000`.** Tanpa itu tangkapan diambil sebelum halaman
  selesai dilukis: halaman sambutan Laravel tersimpan sebagai PNG hitam kosong (rata-RGB 9,
  nol piksel terang, 42 warna unik) dan praktikan melihat "gambar blank hitam".
  ```
  "C:/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu \
    --hide-scrollbars --window-size=1200,780 --virtual-time-budget=10000 \
    --screenshot="$LOCALAPPDATA/Temp/shot.png" "http://127.0.0.1:8000/"
  ```
- Cek hasil tangkapan secara terprogram (model ini tanpa vision): piksel terang (`max(p)>120`)
  harus > 1%; nol piksel terang + warna unik < 120 = tangkapan gagal, ulangi.

## Uji live di Laragon `www/`

- Laragon Apache+MySQL sering sudah jalan di port 80. Setelah menyalin proyek ke
  `www/<folder>`, muat basis data dengan
  `mysql.exe -u root -h 127.0.0.1 -P 3306 < database/db_inventaris.sql`, lalu uji tiap rute
  dengan `curl -s -o /dev/null -w "%{http_code}"`.
- **Gotcha nama folder berspasi** (mis. `modul 1 pabw`): tulis URL dengan `%20`, dan
  `parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH)` yang masih ter-encode harus lewat
  `urldecode()` sebelum dicocokkan dengan `$basePath`, kalau tidak rute jatuh ke 404.
- **`.htaccess` akar (`public/$1`) tidak menimpa `DirectoryIndex`** — untuk URL folder
  Apache tetap melayani `index.php` lalu `index.html` di akar proyek. Jangan beri nama berkas
  template `index.html`, dan turunkan `$basePath` di `core/App.php` dari `dirname(__DIR__)` vs
  `$_SERVER['DOCUMENT_ROOT']` (bukan konstanta hardcode) supaya proyek jalan di `…/public/…`,
  di `…/` (lewat .htaccess akar), maupun di `php -S -t public`. Jangan jadikan `index.php`
  akar sebagai shim redirect — itu menggandakan berkas entri.

## Prosedur verifikasi runtime (lint saja tidak cukup)

1. Salin proyek ke `$LOCALAPPDATA/Temp/<nama>` (jangan uji di proyek asli).
2. Di salinan: `BASEURL` -> `''`, `$basePath` di `core/App.php` -> `''`,
   `DB_HOST` -> `'127.0.0.1;port=3307'`.
3. `php.exe -S 127.0.0.1:8099 -t public public/index.php` (background).
4. `curl -s -o <file> -w "%{http_code}"` per rute, lalu grep penanda data nyata (kode barang,
   nama kategori) untuk membuktikan query DB benar-benar jalan.
5. Jangan pakai `/tmp` untuk keluaran curl — program Windows native tidak memetakannya;
   pakai `$LOCALAPPDATA/Temp`.

Folder uji jalan: `C:\Salman\Aplikasi\laragon\www\modul 1 pabw\` (salinan proyek yang

dijalankan lewat Apache, bukan proyek di folder kerja). Untuk modul berisi source code,
sertakan folder `jawaban/` (kunci yang bisa langsung dijalankan) + `jawaban/README.md`.
