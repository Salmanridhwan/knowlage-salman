ERRATA PRASYARAT INSTALASI — MODUL 02 (PABW)
Disiapkan: 2026-09-28 | Sumber bukti: pengujian langsung di mesin penyusun
Status: bahan mentah, BELUM dimasukkan ke naskah mana pun. Pilih salah satu:
        (a) kirim sebagai errata Modul 2, atau (b) jadikan blok pembuka Modul 3.

Pemakaian untuk Word: seluruh isi berkas ini teks polos, boleh disalin apa adanya.
Gaya mengikuti naskah: Calibri 11 pt, perintah terminal Consolas 9 pt.

================================================================================
BAGIAN A — ISI ERRATA MODUL 2 (3 butir, siap salin)
================================================================================

KOREKSI 1 — sub-bab "(c) Verifikasi Runtime dan Ekstensi Sistem"

Teks lama yang harus diganti:
    "Jangan melanjutkan instalasi sebelum versi PHP memenuhi syarat, karena
     Composer akan menolak memasang paket laravel/laravel."

Teks pengganti:
    "Jangan melanjutkan instalasi sebelum versi PHP memenuhi syarat. Perlu
     diperhatikan bahwa Composer tidak selalu menghentikan proses dengan pesan
     kesalahan. Apabila versi PHP yang aktif lebih rendah daripada syarat paket,
     Composer hanya mencetak satu baris peringatan di tengah riwayat instalasi
     lalu tetap melanjutkan dengan versi paket terlama yang masih kompatibel.
     Sebagai contoh, pada PHP 8.1 perintah instalasi tetap selesai, tetapi yang
     terpasang adalah laravel/laravel versi 10, bukan versi 13. Karena itu versi
     framework wajib diverifikasi setelah instalasi, bukan hanya versi PHP
     sebelum instalasi."

KOREKSI 2 — tambahan langkah pembuktian setelah instalasi selesai

    "Setelah proses instalasi selesai, verifikasi versi framework yang benar-benar
     terpasang:

        cd inventaris-laravel
        php artisan --version

     Keluaran yang benar menampilkan nama dan nomor versi framework, misalnya
     'Laravel Framework 13.33.0'. Apabila yang muncul adalah versi 10 atau 11,
     penyebabnya adalah versi PHP yang aktif pada saat instalasi. Perbaiki runtime
     PHP terlebih dahulu, lalu buat ulang proyek."

KOREKSI 3 — jalur penggantian versi PHP (perbaikan dua detail)

    Laragon:
      Klik kanan ikon Laragon di system tray, pilih PHP, lalu pilih Version dan
      tentukan versi yang dipakai. Pada Laragon 8, versi PHP baru diunduh melalui
      menu Tools > Quick Add > PHP; Laragon menyediakan PHP 8.3 pada paket
      bawaannya. Hentikan dan jalankan ulang layanan (Stop All, lalu Start All)
      setelah versi diganti.

    XAMPP:
      Unduh build PHP dari windows.php.net dengan ketentuan berikut:
        - varian Thread Safe (misalnya php-8.3.x-Win32-vs16-x64.zip), karena PHP
          dijalankan sebagai modul Apache;
        - arsitektur x64.
      Hentikan Apache, salin php.ini lama ke folder php yang baru (jangan
      dibiarkan memakai php.ini-development tanpa penyesuaian), lalu ganti isi
      folder php. Build Non-Thread-Safe tidak dapat dipakai Apache dan akan
      membuat layanan gagal dijalankan.
      Pastikan Microsoft Visual C++ Redistributable 2015-2022 (x64) sudah
      terpasang, karena build PHP 8.x di Windows memerlukannya.

    Catatan: XAMPP versi Windows yang tersedia untuk diunduh memiliki PHP sampai
    8.2.12, sehingga pengguna XAMPP perlu menempuh langkah penggantian PHP di
    atas sebelum dapat memakai Laravel 13. Laragon versi 8 sudah membawa PHP 8.3
    pada paket bawaannya.

================================================================================
BAGIAN B — VERSI RINGKAS (dipakai sebagai blok pembuka Modul 3, bila lebih dipilih)
================================================================================

Pemeriksaan Prasyarat dan Versi Framework

Sebelum melanjutkan proyek dari pertemuan sebelumnya, pastikan runtime dan
framework sesuai dengan yang dipakai modul ini. Jalankan ketiga perintah berikut
dari dalam direktori proyek.

    php -v
    php artisan --version
    php -m

Hasil yang diharapkan:
    php -v                 menampilkan PHP 8.3 atau lebih baru
    php artisan --version  menampilkan 'Laravel Framework 13.x'
    php -m                 memuat ekstensi ctype, filter, hash, mbstring,
                           openssl, session, tokenizer, dan pdo_mysql

Bukti keluaran ketiga perintah disimpan sebagai tangkapan layar dan dilampirkan
pada laporan praktikum.

Bila 'php artisan --version' menampilkan versi 10 atau 11, proyek dibuat pada
saat PHP yang aktif masih lebih rendah daripada 8.3. Composer pada kondisi itu
tidak berhenti dengan pesan kesalahan, melainkan memasang versi framework
terlama yang masih kompatibel. Perbaiki versi PHP (Laragon: klik kanan tray >
PHP > Version; XAMPP: ganti isi folder php dengan build Thread Safe 8.3 dari
windows.php.net beserta Visual C++ Redistributable x64), kemudian buat ulang
proyek.

================================================================================
BAGIAN C — BUKTI PENGUJIAN (arsip penyusun, tidak ikut diserahkan)
================================================================================

Pengujian 2026-09-28 di mesin penyusun:
  1. XAMPP Windows: halaman unduh resmi apachefriends.org hanya menyediakan
     paket PHP 8.0.30, 8.1.25, dan 8.2.12 untuk instalasi native. Entri
     "XAMPP for Browsers & 8.3.12" berjalan di dalam browser (Alpine Linux),
     bukan installer Windows.
  2. PHP 8.1.10: "composer create-project laravel/laravel demo81" selesai tanpa
     kesalahan. Riwayat instalasi memuat satu baris:
       "Cannot use laravel/laravel's latest version v13.10.1 as it requires php
        ^8.3 which is not satisfied by your platform."
     diikuti "Installing laravel/laravel (v10.3.3)"; hasil akhir
     laravel/framework v10.50.3.
  3. Laravel 13.33.0 memerlukan php ^8.3 (composer.lock proyek inventaris-laravel),
     dengan ekstensi wajib ctype, filter, hash, mbstring, openssl, session, dan
     tokenizer. Laravel 12.69.2 dan 11.56.1 memerlukan php ^8.2.
  4. Laragon 8.7.0 membawa PHP 8.3.33 dan menyediakan Tools > Quick Add > PHP.
  5. Bobot unduhan: vendor/ proyek Laravel 13 = 46,1 MB (8.851 berkas); bila lab
     ingin menyediakan paket proyek tanpa Composer, ukuran paket mengikuti angka
     ini.
  6. Dua jebakan terpisah yang sudah ditangani proyek: .env bawaan Laravel memakai
     sqlite padahal ekstensi pdo_sqlite mati pada build Laragon (beranda HTTP 500,
     "could not find driver"); welcome.blade.php bawaan memakai @vite sehingga
     tanpa "npm install && npm run build" muncul pesan "Vite manifest not found".
