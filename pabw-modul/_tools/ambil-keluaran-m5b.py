#!/usr/bin/env python3
"""Ambil keluaran NYATA untuk sub-bab 1.4.3 dan 1.4.5 (Modul 5).

Dijalankan pada SALINAN proyek, bukan proyek induk, karena
`php artisan breeze:install` menimpa routes/web.php dan layouts/app.blade.php.

Yang diambil:
  04_composer_require.txt  -- composer remove + composer require (keluaran asli)
  05_breeze_install.txt    -- php artisan breeze:install blade (keluaran asli)
  06_npm_build.txt         -- npm install + npm run build (keluaran asli)
  07_route_list.txt        -- php artisan route:list -v (dari proyek induk)

Salinan dihapus memakai shutil.rmtree (bukan rm -rf).

    python _tools/ambil-keluaran-m5b.py
"""
import os
import shutil
import subprocess
import sys
import time

PHP = r"C:\Salman\Aplikasi\laragon\bin\php\php-8.3.26-Win32-vs16-x64\php.exe"
COMPOSER = r"C:\ProgramData\ComposerSetup\bin\composer.phar"
PROYEK = r"C:\Salman\KULIAH\ASPRAK\modul pabw\proyek\inventaris-laravel"
TEKS = r"C:\Salman\KULIAH\ASPRAK\modul pabw\_gambar\_teks_m5"
UJI = r"C:\Salman\KULIAH\ASPRAK\modul pabw\_uji_breeze"

os.makedirs(TEKS, exist_ok=True)


def jalan(perintah, cwd, timeout=600):
    try:
        p = subprocess.run(perintah, cwd=cwd, capture_output=True, text=True,
                           timeout=timeout, shell=False)
        kel = (p.stdout or "") + (p.stderr or "")
        return kel.replace("\r\n", "\n").replace("\r", "")
    except subprocess.TimeoutExpired as e:
        kel = (e.stdout or "") + (e.stderr or "")
        if isinstance(kel, bytes):
            kel = kel.decode("utf-8", "replace")
        return kel + "\n[perintah dihentikan setelah %d detik]" % timeout


def simpan(nama, isi):
    jalur = os.path.join(TEKS, nama + ".txt")
    with open(jalur, "w", encoding="utf-8", newline="\n") as f:
        f.write(isi)
    print("  ->", nama + ".txt", len(isi), "karakter", flush=True)
    for baris in isi.split("\n")[:12]:
        print("     ", baris, flush=True)


# ------------------------------------------------------------------ salinan
if os.path.isdir(UJI):
    shutil.rmtree(UJI, ignore_errors=True)
print("menyalin proyek ke", UJI, flush=True)
t0 = time.time()
shutil.copytree(PROYEK, UJI, symlinks=True,
                ignore=shutil.ignore_patterns("node_modules", ".git",
                                              "*.log", "framework/cache/*",
                                              "framework/sessions/*",
                                              "framework/views/*"))
print("  selesai dalam %.1f detik" % (time.time() - t0), flush=True)

# ------------------------------------------------- 04 composer remove/require
lepas = jalan([PHP, COMPOSER, "remove", "laravel/breeze", "--dev", "--no-interaction"], UJI)
pasang = jalan([PHP, COMPOSER, "require", "laravel/breeze", "--dev", "--no-interaction"], UJI)
simpan("04_composer_require",
       "C:\\inventaris-laravel> composer remove laravel/breeze --dev\n" + lepas.strip() +
       "\n\nC:\\inventaris-laravel> composer require laravel/breeze --dev\n" + pasang.strip())

# ------------------------------------------------------ 05 breeze:install
instal = jalan([PHP, "artisan", "breeze:install", "blade", "--no-interaction"], UJI, timeout=900)
simpan("05_breeze_install",
       "C:\\inventaris-laravel> php artisan breeze:install blade\n" + instal.strip())

# ------------------------------------------------------------ 06 npm build
npm_install = jalan(["npm", "install", "--no-audit", "--no-fund"], UJI, timeout=900)
npm_build = jalan(["npm", "run", "build"], UJI, timeout=900)
simpan("06_npm_build",
       "C:\\inventaris-laravel> npm install\n" + npm_install.strip() +
       "\n\nC:\\inventaris-laravel> npm run build\n" + npm_build.strip())

# ------------------------------------------- 07 route:list pada proyek induk
rute = jalan([PHP, "artisan", "route:list", "-v", "--except-vendor"], PROYEK)
simpan("07_route_list", "C:\\> php artisan route:list -v\n" + rute.strip())

print("\nmenghapus salinan ...", flush=True)
shutil.rmtree(UJI, ignore_errors=True)
print("salinan terhapus:", not os.path.isdir(UJI), flush=True)
print("SELESAI", flush=True)
