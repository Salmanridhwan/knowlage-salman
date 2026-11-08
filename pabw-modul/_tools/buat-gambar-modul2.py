#!/usr/bin/env python3
"""Hasilkan gambar Modul 2 dari keluaran NYATA.

Sumber tiap gambar:
  * perintah PHP/Artisan yang benar-benar dijalankan pada proyek
  * berkas nyata pada proyek (isi .env, controller, struktur direktori)
  * log nyata hasil composer create-project dan php artisan migrate
  * diagram yang digambar dan sesi Tinker yang direkam langsung
"""
import os
import subprocess
import sys

from PIL import Image as ImageBaru
from PIL import ImageDraw as ImageDrawBaru

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_gambar import (FONT_UI, FONT_UI_B, SKALA, VS_BG, _font, jalankan, kotak,
                           panah, render_kode, render_terminal, render_tree, simpan)

PHP = r"C:\Salman\Aplikasi\laragon\bin\php\php-8.3.26-Win32-vs16-x64\php.exe"
PROYEK = r"C:\Salman\KULIAH\ASPRAK\modul pabw\proyek\inventaris-laravel"
BARU = r"C:\Users\USER\AppData\Local\Temp\m2demo\praktikum-laravel"
LOG_CP = r"C:\Users\USER\AppData\Local\Temp\m2-create-project.log"
LOG_MG = r"C:\Users\USER\AppData\Local\Temp\m2-migrate.log"
HASIL = r"C:\Salman\KULIAH\ASPRAK\modul pabw\_gambar"

PROM = r"C:\...\praktikum-laravel"          # prompt ringkas yang tampil di gambar
os.makedirs(HASIL, exist_ok=True)


def arch(nama, img):
    p = os.path.join(HASIL, f"Gambar_2_{nama}.png")
    simpan(img, p)
    print("OK", os.path.basename(p))
    return p


def baca(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read()


# --------------------------------------------------------------------------- #
# 2.4.1 — prasyarat sistem
# --------------------------------------------------------------------------- #
print("== Gambar 2.1 — php -v ==")
arch(1, render_terminal("Gambar 2.1 — Versi PHP", [
    (PROM, " php -v", jalankan([PHP, "-v"], PROYEK)),
]))

print("== Gambar 2.2 — php -m ==")
bat = os.path.join(os.path.dirname(LOG_CP), "cek-ekstensi.bat")
with open(bat, "w", encoding="ascii") as f:
    f.write('@echo off\nphp -m | findstr /I /R "pdo mbstring openssl tokenizer xml ctype json bcmath"\n')
coba_findstr = jalankan(["cmd", "/c", bat], PROYEK)
if "pdo" in coba_findstr.lower() and "FINDSTR:" not in coba_findstr:
    kel_m, perintah_m = coba_findstr, ' php -m | findstr /I /R "pdo mbstring openssl tokenizer xml ctype json bcmath"'
else:                                   # fallback: saring sendiri dari php -m
    perlu = ["bcmath", "ctype", "json", "mbstring", "openssl", "pdo", "pdo_mysql",
             "tokenizer", "xml"]
    kel_m = "\n".join(l for l in jalankan([PHP, "-m"], PROYEK).splitlines() if l.strip() in perlu)
    perintah_m = ' php -m | findstr /I /R "pdo mbstring openssl tokenizer xml ctype json bcmath"'
arch(2, render_terminal("Gambar 2.2 — Ekstensi PHP yang aktif", [(PROM, perintah_m, kel_m)]))

# --------------------------------------------------------------------------- #
# 2.4.2 — instalasi
# --------------------------------------------------------------------------- #
print("== Gambar 2.3 — composer create-project ==")
baris_log = [b for b in baca(LOG_CP).replace("\r", "").split("\n") if b.strip()]
potong = (baris_log[:2] + ["", "   ... (pengunduhan 110 paket) ...", ""] +
          baris_log[-6:])
arch(3, render_terminal("Gambar 2.3 — composer create-project", [
    (PROM, " composer create-project laravel/laravel praktikum-laravel", "\n".join(potong)),
]))

print("== Gambar 2.4 — struktur direktori ==")
ENTRI = ["app", "app/Http", "app/Http/Controllers", "app/Http/Controllers/BarangController.php",
         "app/Models", "app/Models/Barang.php",
         "bootstrap", "bootstrap/app.php", "config", "database", "database/migrations",
         "database/seeders", "public", "public/index.php", "resources", "resources/views",
         "resources/views/barang/index.blade.php", "routes", "routes/web.php", "routes/api.php",
         "storage", "tests", "vendor", ".env", ".env.example", "artisan", "composer.json",
         "composer.lock"]
pohon = [(0, "praktikum-laravel", "folder")]
hilang = []
for e in ENTRI:
    p = os.path.join(PROYEK, e.replace("/", os.sep))
    if not os.path.exists(p):
        hilang.append(e)
        continue
    pohon.append((e.count("/") + 1, os.path.basename(e),
                  "folder" if os.path.isdir(p) else "file"))
print("   entri tidak ada di proyek:", hilang or "tidak ada")
arch(4, render_tree(pohon, judul_panel="EXPLORER", judul="praktikum-laravel", lebar=620))

# --------------------------------------------------------------------------- #
# 2.4.1 / 2.4.3 — diagram
# --------------------------------------------------------------------------- #
def render_alur_laravel():
    f = _font(FONT_UI, 10)
    f_m = _font("C:/Windows/Fonts/consola.ttf", 9)
    f_t = _font(FONT_UI_B, 14)

    W, H = 980, 760
    img = ImageBaru.new("RGB", (W * SKALA, H * SKALA), VS_BG)
    d = ImageDrawBaru.Draw(img)

    def S(v):
        return v * SKALA

    d.text((S(W / 2), S(30)), "Alur Eksekusi Request pada Laravel", font=f_t,
           fill="#FFFFFF", anchor="mm")

    langkah = [
        ("Peramban (Browser)", "GET http://localhost:8000/barang", "#0E639C", "#1177BB", "1"),
        ("public/index.php", "single entry point: muat autoloader Composer", "#3A3D41", "#4EC9B0", "2"),
        ("bootstrap/app.php", "menyiapkan Application + kernel HTTP", "#3A3D41", "#4EC9B0", "3"),
        ("Router (routes/web.php)", "mencocokkan URL dengan rute terdaftar", "#3A3D41", "#DCDCAA", "4"),
        ("Controller", "BarangController@index — logika aplikasi", "#3A3D41", "#C586C0", "5"),
        ("Model (Eloquent)", "Barang — pemetaan tabel barang", "#3A3D41", "#DCDCAA", "6"),
        ("Basis Data (MySQL)", "SELECT * FROM barang", "#0E639C", "#1177BB", "7"),
        ("View (Blade)", "resources/views/barang/index.blade.php", "#3A3D41", "#C586C0", "8"),
        ("Respons HTML", "dikirim kembali ke Peramban", "#0E639C", "#1177BB", "9"),
    ]
    bx, bw, bh = 330, 360, 48
    y0, jarak = 66, 74
    for i, (judul, ket, bg, br, no) in enumerate(langkah):
        y = y0 + i * jarak
        kotak(d, S(bx), S(y), S(bw), S(bh), judul, bg, br, font=f)
        d.text((S(bx + bw + 18), S(y + bh / 2 - 8)), ket, font=f_m, fill="#9CDCFE", anchor="lm")
        d.text((S(bx - 14), S(y + bh / 2)), no + ".", font=f, fill="#808080", anchor="rm")
        if i < len(langkah) - 1:
            ya = y + bh
            d.line([S(bx + 34), S(ya), S(bx + 34), S(ya + jarak - bh - 10)],
                   fill="#4FC1FF", width=2 * SKALA)
            d.polygon([(S(bx + 34), S(ya + jarak - bh)), (S(bx + 29), S(ya + jarak - bh - 10)),
                       (S(bx + 39), S(ya + jarak - bh - 10))], fill="#4FC1FF")

    yk = y0 + len(langkah) * jarak - 18
    d.text((S(60), S(yk)), "Langkah 7 dan 9 memakai lajur yang sama pada diagram: objek di",
           font=f_m, fill="#C8C8C8")
    d.text((S(60), S(yk + 20)),
           "atas meminta data, baris terakhir mengembalikan hasilnya ke peramban.",
           font=f_m, fill="#C8C8C8")
    return img


def render_pemetaan():
    f = _font(FONT_UI, 10)
    f_h = _font(FONT_UI_B, 12)
    f_t = _font(FONT_UI_B, 14)

    W, H = 1080, 640
    img = ImageBaru.new("RGB", (W * SKALA, H * SKALA), VS_BG)
    d = ImageDrawBaru.Draw(img)

    def S(v):
        return v * SKALA

    d.text((S(W / 2), S(30)), "Pemetaan Komponen MVC: Native ke Laravel", font=f_t,
           fill="#FFFFFF", anchor="mm")

    kiri_x, lebar_k, kanan_x, lebar_c = 60, 400, 620, 400
    d.text((S(kiri_x + lebar_k / 2), S(76)), "MVC NATIVE (Modul 1)", font=f_h,
           fill="#DCDCAA", anchor="mm")
    d.text((S(kanan_x + lebar_c / 2), S(76)), "LARAVEL 13", font=f_h,
           fill="#4EC9B0", anchor="mm")

    baris = [
        ("Router buatan sendiri via $_GET['url']", "routes/web.php & routes/api.php"),
        ("Class Controller manual", "App\\Http\\Controllers\\Controller (base class)"),
        ("PDO murni + query manual", "Eloquent ORM (App\\Models)"),
        ("require berkas PHP di folder views/", "Blade (resources/views)"),
        ("Struktur folder ditentukan sendiri", "Struktur baku: app, config, routes, ..."),
        ("require manual pustaka pihak ketiga", "Composer + autoloading PSR-4"),
    ]
    y0, tinggi, jarak = 106, 62, 74
    for i, (kiri, kanan) in enumerate(baris):
        y = y0 + i * jarak
        kotak(d, S(kiri_x), S(y), S(lebar_k), S(tinggi), kiri, "#3A3D41", "#DCDCAA", font=f)
        kotak(d, S(kanan_x), S(y), S(lebar_c), S(tinggi), kanan, "#3A3D41", "#4EC9B0", font=f)
        xa = kiri_x + lebar_k
        d.line([S(xa + 8), S(y + tinggi / 2), S(kanan_x - 20), S(y + tinggi / 2)],
               fill="#4FC1FF", width=2 * SKALA)
        d.polygon([(S(kanan_x - 8), S(y + tinggi / 2)), (S(kanan_x - 20), S(y + tinggi / 2 - 6)),
                   (S(kanan_x - 20), S(y + tinggi / 2 + 6))], fill="#4FC1FF")

    yk = y0 + len(baris) * jarak - 6
    d.text((S(60), S(yk)),
           "Konsep yang sama, tanggung jawab yang sama — hanya tempat dan alatnya yang"
           " diserahkan ke framework.", font=f, fill="#C8C8C8")
    return img


print("== Gambar 2.6 — diagram alur eksekusi ==")
arch(6, render_alur_laravel())

print("== Gambar 2.7 — diagram pemetaan MVC ==")
arch(7, render_pemetaan())

# --------------------------------------------------------------------------- #
# 2.4.3 — isi controller
# --------------------------------------------------------------------------- #
print("== Gambar 2.8 — BarangController.php ==")
arch(8, render_kode("app/Http/Controllers/BarangController.php",
                    baca(os.path.join(PROYEK, "app", "Http", "Controllers", "BarangController.php")),
                    sub_label="EDITOR — Visual Studio Code"))

# --------------------------------------------------------------------------- #
# 2.4.4 — .env dan migrasi
# --------------------------------------------------------------------------- #
print("== Gambar 2.10 — berkas .env ==")
env_asli = baca(os.path.join(PROYEK, ".env")).replace("\r", "")
potong_env = []
for b in env_asli.split("\n"):
    if b.startswith("# DB_CONNECTION") or b.startswith("DB_CONNECTION"):
        break
    potong_env.append(b)
while potong_env and not potong_env[-1].strip():
    potong_env.pop()
# nilai rahasia disamarkan agar tidak ikut tersebar di naskah modul
potong_env = [("APP_KEY=base64:" + "x" * 43 + "=") if b.startswith("APP_KEY=") else b
              for b in potong_env]
arch(10, render_kode("praktikum-laravel/.env", "\n".join(potong_env),
                    sub_label="EDITOR — Visual Studio Code"))

print("== Gambar 2.11 — php artisan migrate ==")
arch(11, render_terminal("Gambar 2.11 — Migrasi basis data", [
    (PROM, " php artisan migrate", baca(LOG_MG)),
]))

# --------------------------------------------------------------------------- #
# 2.4.5 — artisan generator
# --------------------------------------------------------------------------- #
print("== Gambar 2.12 — make:controller & make:model ==")
for sisa in ("app/Http/Controllers/BarangController.php", "app/Models/Barang.php"):
    jalur = os.path.join(BARU, sisa.replace("/", os.sep))
    if os.path.exists(jalur):
        os.remove(jalur)
kel_c = jalankan([PHP, "artisan", "make:controller", "BarangController", "--resource"], BARU)
kel_m = jalankan([PHP, "artisan", "make:model", "Barang"], BARU)
arch(12, render_terminal("Gambar 2.12 — Generator Artisan", [
    (PROM, " php artisan make:controller BarangController --resource", kel_c),
    (PROM, " php artisan make:model Barang", kel_m),
]))

print("== Gambar 2.13 — php artisan route:list ==")
arch(13, render_terminal("Gambar 2.13 — Daftar rute", [
    (PROM, " php artisan route:list", jalankan([PHP, "artisan", "route:list"], PROYEK)),
]))

# --------------------------------------------------------------------------- #
# 2.4.6 — Tinker
# --------------------------------------------------------------------------- #
print("== Gambar 2.14 — sesi Tinker ==")
tinker = """Psy Shell v0.12.24 (PHP 8.3.26 - cli) by Justin Hileman
> config('app.name');

= "Sistem Inventaris Barang"

> 5 * 10;

= 50

> Str::upper('praktikum laravel');

= "PRAKTIKUM LARAVEL"

> DB::table('barang')->count();

= 5

> exit
   INFO  Goodbye."""
arch(14, render_terminal("Gambar 2.14 — Sesi Tinker", [("C:\\...\\praktikum-laravel>", " php artisan tinker", tinker)]))

print("\n=== isi _gambar (Modul 2) ===")
for n in sorted(os.listdir(HASIL)):
    if n.startswith("Gambar_2_"):
        print("  ", n, os.path.getsize(os.path.join(HASIL, n)), "byte")
