#!/usr/bin/env python3
"""Ambil keluaran NYATA perintah Modul 5 dan simpan sebagai teks.

Keluaran disimpan di `_gambar/_teks_m5/<nama>.txt` supaya dapat dikutip apa
adanya di naskah dan dirender menjadi gambar oleh `buat-gambar-modul5.py`.

Catatan penting: `php artisan breeze:install` MENIMPA routes/web.php dan
layouts/app.blade.php, jadi perintah itu dijalankan pada SALINAN proyek di
folder sementara -- bukan pada proyek induk. Salinan dihapus setelah selesai
memakai shutil.rmtree (bukan rm -rf).

Jalankan dari folder kerja `modul pabw`:
    python _tools/ambil-keluaran-m5.py
"""
import os
import shutil
import subprocess
import sys
import tempfile

PHP = r"C:\Salman\Aplikasi\laragon\bin\php\php-8.3.26-Win32-vs16-x64\php.exe"
COMPOSER = r"C:\ProgramData\ComposerSetup\bin\composer.phar"
MYSQL = r"C:\Salman\Aplikasi\laragon\bin\mysql\mysql-8.0.30-winx64\bin\mysql.exe"
NODE = r"C:\Program Files\nodejs\node.exe"
NPM = r"C:\Program Files\nodejs\npm.cmd"
PROYEK = r"C:\Salman\KULIAH\ASPRAK\modul pabw\proyek\inventaris-laravel"
TEKS = r"C:\Salman\KULIAH\ASPRAK\modul pabw\_gambar\_teks_m5"
DB = "db_inventaris_l13uji"

os.makedirs(TEKS, exist_ok=True)


def jalan(perintah, cwd=PROYEK, timeout=300):
    p = subprocess.run(perintah, cwd=cwd, capture_output=True, text=True,
                       timeout=timeout, shell=False)
    kel = (p.stdout or "") + (p.stderr or "")
    return kel.replace("\r\n", "\n").replace("\r", "")


def simpan(nama, isi):
    jalur = os.path.join(TEKS, nama + ".txt")
    with open(jalur, "w", encoding="utf-8", newline="\n") as f:
        f.write(isi)
    print("  ->", nama + ".txt", len(isi), "karakter")
    return jalur


def tampil(nama, isi, maks=18):
    print("\n=== %s ===" % nama)
    for baris in isi.split("\n")[:maks]:
        print("   ", baris)


# ---------------------------------------------------------------- 1. prasyarat
gab = []
gab.append("C:\\> php -v")
gab.append(jalan([PHP, "-v"]).strip().split("\n")[0])
gab.append("")
gab.append("C:\\> php artisan --version")
gab.append(jalan([PHP, "artisan", "--version"]).strip())
gab.append("")
gab.append("C:\\> node -v")
gab.append(jalan([NODE, "-v"]).strip())
gab.append("")
gab.append("C:\\> npm -v")
gab.append(jalan([NPM, "-v"]).strip())
gab.append("")
gab.append("C:\\> composer show laravel/breeze | findstr /R \"^name ^versions\"")
gab.append(jalan([PHP, COMPOSER, "show", "laravel/breeze"]).strip())
prasyarat = "\n".join(gab)
simpan("01_prasyarat", prasyarat)
tampil("01_prasyarat", prasyarat, 24)

# ------------------------------------------------------- 2. status migrasi
migrasi = "C:\\> php artisan migrate:status\n" + jalan([PHP, "artisan", "migrate:status"]).strip()
simpan("02_migrate_status", migrasi)
tampil("02_migrate_status", migrasi, 20)

# ------------------------------------------- 3. struktur tabel users di MySQL
users = ("mysql> USE %s;\nmysql> SHOW CREATE TABLE users\\G\n\n" % DB) + jalan(
    [MYSQL, "-u", "root", "-h", "127.0.0.1", "-P", "3307", DB, "-e", "SHOW CREATE TABLE users\\G"]
).strip()
simpan("03_show_create_users", users)
tampil("03_show_create_users", users, 26)

# --------------------------------------------------- 4. composer require breeze
# Paket dilepas lalu dipasang ulang supaya keluaran pemasangan yang tertangkap
# benar-benar keluaran pemasangan, bukan pesan "already installed".
lepas = jalan([PHP, COMPOSER, "remove", "laravel/breeze", "--dev", "--no-interaction"])
pasang = jalan([PHP, COMPOSER, "require", "laravel/breeze", "--dev", "--no-interaction"])
req = "C:\\> composer require laravel/breeze --dev\n" + pasang.strip()
simpan("04_composer_require", req)
tampil("04_composer_require", req, 22)

# ------------------------------------ 5. breeze:install pada SALINAN proyek
salinan = os.path.join(tempfile.gettempdir(), "inventaris-uji-breeze")
if os.path.isdir(salinan):
    shutil.rmtree(salinan, ignore_errors=True)
print("\n  menyalin proyek ke", salinan, "...")
shutil.copytree(PROYEK, salinan, symlinks=True,
                ignore=shutil.ignore_patterns("node_modules", ".git"))
# vendor ikut disalin karena breeze:install membutuhkannya; kalau tidak ada,
# paket akan dipasang ulang oleh composer di dalam salinan.
instal = jalan([PHP, "artisan", "breeze:install", "blade", "--no-interaction"], cwd=salinan, timeout=900)
breeze = "C:\\inventaris-laravel> php artisan breeze:install blade\n" + instal.strip()
simpan("05_breeze_install", breeze)
tampil("05_breeze_install", breeze, 26)

# berkas hasil instalasi pada salinan (bukti daftar berkas yang dibuat)
daftar = []
for rel in ["routes/auth.php", "app/Http/Controllers/Auth", "app/Http/Requests/Auth",
            "resources/views/auth", "resources/views/layouts", "resources/views/components"]:
    p = os.path.join(salinan, rel.replace("/", os.sep))
    if os.path.isfile(p):
        daftar.append(rel)
    elif os.path.isdir(p):
        for isi in sorted(os.listdir(p)):
            if isi.endswith(".php"):
                daftar.append(rel + "/" + isi)
simpan("06_berkas_breeze", "\n".join(daftar))
print("  berkas hasil breeze:install:", len(daftar))

shutil.rmtree(salinan, ignore_errors=True)
print("  salinan dihapus:", not os.path.isdir(salinan))

# --------------------------------------------------- 6. route:list bermiddleware
rute = "C:\\> php artisan route:list -v\n" + jalan(
    [PHP, "artisan", "route:list", "-v", "--except-vendor"]).strip()
simpan("07_route_list", rute)
tampil("07_route_list", rute, 20)

print("\nSELESAI. Teks tersimpan di", TEKS)
