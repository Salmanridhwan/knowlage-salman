#!/usr/bin/env python3
"""Hasilkan 22 gambar Modul 5 (Laravel Login & Authentication dan Dashboard).

Sumber tiap gambar:
  * keluaran NYATA perintah pada proyek (disimpan di _gambar/_teks_m5/)
  * berkas NYATA proyek (routes/auth.php, middleware, controller)
  * tangkapan layar halaman dari _gambar/_mentah_m5/ (dibuat tangkap-ui-modul5.cjs)
  * satu diagram arsitektur Breeze yang digambar sendiri

Jalankan dari folder kerja `modul pabw`:
    python _tools/buat-gambar-modul5.py
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

from PIL import Image as ImageBaru
from PIL import ImageDraw as ImageDrawBaru

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_gambar import (FONT_UI, FONT_UI_B, SKALA, _font, jalankan, kotak,
                           panah, render_kode, render_terminal, render_tree,
                           simpan)

PHP = r"C:\Salman\Aplikasi\laragon\bin\php\php-8.3.26-Win32-vs16-x64\php.exe"
MYSQL = r"C:\Salman\Aplikasi\laragon\bin\mysql\mysql-8.0.30-winx64\bin\mysql.exe"
NODE = r"C:\Program Files\nodejs\node.exe"
NPM = r"C:\Program Files\nodejs\npm.cmd"
PROYEK = r"C:\Salman\KULIAH\ASPRAK\modul pabw\proyek\inventaris-laravel"
HASIL = r"C:\Salman\KULIAH\ASPRAK\modul pabw\_gambar"
TEKS = os.path.join(HASIL, "_teks_m5")
MENTAH = os.path.join(HASIL, "_mentah_m5")
DB = "db_inventaris_l13uji"
PROM = r"C:\laragon\www\inventaris-laravel"
TEMA = "terang"
FONT_KODE_PT = 14

os.makedirs(HASIL, exist_ok=True)


def arch(nomor, img, nama=None):
    p = os.path.join(HASIL, nama or "Gambar_5_%d.png" % nomor)
    simpan(img, p)
    print("OK", os.path.basename(p), img.size, flush=True)
    return p


def baca(relatif):
    with open(os.path.join(PROYEK, relatif), encoding="utf-8", errors="replace") as f:
        return f.read()


def teks(nama):
    with open(os.path.join(TEKS, nama + ".txt"), encoding="utf-8") as f:
        return f.read().replace("\r\n", "\n")


def badan(nama):
    """Isi berkas teks tanpa baris judul perintah pertama."""
    isi = teks(nama).split("\n")
    if isi and isi[0].lstrip().startswith(("C:\\", "mysql>")):
        isi = isi[1:]
    return "\n".join(isi).strip("\n")


def bersih(kel):
    return kel.replace("\r\n", "\n").replace("\r", "")


def mysql(kueri):
    return bersih(jalankan([MYSQL, "-u", "root", "-h", "127.0.0.1", "-P", "3307",
                            DB, "-t", "-e", kueri], PROYEK, timeout=60))


# --------------------------------------------------------------------------- #
# 1.4.1 — prasyarat & lanjutan proyek Modul 4
# --------------------------------------------------------------------------- #
print("== 5.1 versi runtime ==", flush=True)
arch(1, render_terminal("Gambar 5.1 - Pemeriksaan Versi Runtime dan Framework", [
    (PROM, " php -v", bersih(jalankan([PHP, "-v"], PROYEK)).split("\n")[0]),
    (PROM, " php artisan --version", bersih(jalankan([PHP, "artisan", "--version"], PROYEK))),
    (PROM, " node -v", bersih(jalankan([NODE, "-v"], PROYEK))),
    (PROM, " npm -v", bersih(jalankan([NPM, "-v"], PROYEK))),
], tema=TEMA))

print("== 5.2 migrate:status ==", flush=True)
arch(2, render_terminal("Gambar 5.2 - Status Migrasi Proyek", [
    (PROM, " php artisan migrate:status",
     bersih(jalankan([PHP, "artisan", "migrate:status"], PROYEK))),
], tema=TEMA))

print("== 5.3 SHOW CREATE TABLE users ==", flush=True)
arch(3, render_terminal("Gambar 5.3 - Struktur Tabel users", [
    ("mysql", " USE %s;" % DB, ""),
    ("mysql", " SHOW CREATE TABLE users\\G", mysql("SHOW CREATE TABLE users\\G")),
], tema=TEMA))

print("== 5.4 struktur direktori proyek ==", flush=True)
TREE_PROYEK = [
    (0, "inventaris-laravel", "folder"),
    (1, "app", "folder"),
    (2, "Http", "folder"),
    (3, "Controllers", "folder"),
    (4, "Auth  (9 controller Breeze)", "folder"),
    (4, "BarangController.php", "file"),
    (4, "DashboardController.php", "file"),
    (3, "Middleware", "folder"),
    (4, "EnsureUserIsAdmin.php", "file"),
    (2, "Models", "folder"),
    (3, "Barang.php   Kategori.php   User.php", "file"),
    (1, "database", "folder"),
    (2, "migrations", "folder"),
    (3, "0001_01_01_000000_create_users_table.php", "file"),
    (3, "2026_09_29_100000_add_deleted_at_to_barang_table.php", "file"),
    (3, "2026_10_24_130817_add_is_admin_to_users_table.php", "file"),
    (2, "seeders", "folder"),
    (3, "UserSeeder.php", "file"),
    (1, "resources/views", "folder"),
    (2, "auth  (6 tampilan Breeze)", "folder"),
    (2, "barang   kategori   laporan", "folder"),
    (2, "layouts", "folder"),
    (3, "app.blade.php  (Breeze)", "file"),
    (3, "guest.blade.php  (Breeze)", "file"),
    (3, "inventaris.blade.php  (proyek)", "file"),
    (1, "routes", "folder"),
    (2, "auth.php   web.php", "file"),
]
arch(4, render_tree(TREE_PROYEK, judul_panel="EXPLORER", lebar=660,
                    judul="Struktur Proyek Setelah Modul 5"))

# --------------------------------------------------------------------------- #
# 1.4.2 — diagram arsitektur Breeze
# --------------------------------------------------------------------------- #
print("== 5.5 diagram arsitektur Breeze ==", flush=True)


def render_arsitektur_breeze():
    W, H = 780, 470
    img = ImageBaru.new("RGB", (W * SKALA, H * SKALA), "#FFFFFF")
    d = ImageDrawBaru.Draw(img)
    f_k = _font(FONT_UI, 9)
    f_l = _font(FONT_UI, 8)
    f_j = _font(FONT_UI_B, 11)

    d.text((W / 2 * SKALA, 14 * SKALA), "Susunan Berkas dan Alur Autentikasi Laravel Breeze",
           font=f_j, fill="#1F2328", anchor="ma")

    h = 52

    def K(x, y, w, isi, bg="#F6F8FA", garis="#8C959F", warna="#1F2328"):
        kotak(d, x * SKALA, y * SKALA, w * SKALA, h * SKALA, isi, bg, garis, warna, f_k)

    # baris 1 — peramban
    K(270, 40, 240, "Peramban\nPOST /login", "#EAF2FB", "#0969DA")
    panah(d, 390 * SKALA, 92 * SKALA, 390 * SKALA, 126 * SKALA, "#0969DA", None, f_l)
    d.text((398 * SKALA, 109 * SKALA), "1. kirim formulir", font=f_l, fill="#0969DA", anchor="lm")

    # baris 2 — rute
    K(230, 126, 320, "routes/auth.php\nmiddleware guest", "#F6F8FA", "#8250DF")
    # Jalur siku dari rute ke controller: turun, belok kiri, lalu masuk ke kotak
    # controller. Panah lurus akan mendarat di celah antar kotak.
    d.line([390 * SKALA, 178 * SKALA, 390 * SKALA, 196 * SKALA], fill="#8250DF", width=2 * SKALA)
    d.line([390 * SKALA, 196 * SKALA, 134 * SKALA, 196 * SKALA], fill="#8250DF", width=2 * SKALA)
    d.line([134 * SKALA, 196 * SKALA, 134 * SKALA, 206 * SKALA], fill="#8250DF", width=2 * SKALA)
    d.polygon([(134 * SKALA, 212 * SKALA), (129 * SKALA, 203 * SKALA),
               (139 * SKALA, 203 * SKALA)], fill="#8250DF")
    d.text((400 * SKALA, 187 * SKALA), "2. cocokkan alamat", font=f_l, fill="#8250DF", anchor="lm")

    # baris 3 — controller, request, attempt
    K(16, 212, 236, "Auth\\AuthenticatedSession\nController@store", "#F2FBF7", "#1A7F37")
    K(272, 212, 236, "LoginRequest\nvalidasi + throttle 5x", "#FFF8E5", "#9A6700")
    K(528, 212, 236, "Auth::attempt()\nguard web", "#F2FBF7", "#1A7F37")
    panah(d, 252 * SKALA, 238 * SKALA, 272 * SKALA, 238 * SKALA, "#1A7F37", None, f_l)
    panah(d, 508 * SKALA, 238 * SKALA, 528 * SKALA, 238 * SKALA, "#9A6700", None, f_l)

    # baris 4 — provider/model dan session
    panah(d, 646 * SKALA, 264 * SKALA, 646 * SKALA, 298 * SKALA, "#1A7F37", None, f_l)
    d.text((654 * SKALA, 281 * SKALA), "3. cek kredensial", font=f_l, fill="#1A7F37", anchor="lm")
    K(506, 298, 258, "Provider users\nModel User - tabel users", "#EAF2FB", "#0969DA")
    K(16, 298, 300, "Session driver = database\ntabel sessions", "#FDF2F2", "#CF222E")
    panah(d, 506 * SKALA, 324 * SKALA, 316 * SKALA, 324 * SKALA, "#CF222E", None, f_l)
    d.text((411 * SKALA, 310 * SKALA), "4. hash cocok, simpan sesi", font=f_l,
           fill="#CF222E", anchor="ma")

    # baris 5 — pengalihan
    panah(d, 166 * SKALA, 350 * SKALA, 166 * SKALA, 384 * SKALA, "#0969DA", None, f_l)
    K(60, 384, 520, "5. Redirect ke /dashboard\nintended() bila sebelumnya ditolak middleware auth",
      "#EAF2FB", "#0969DA")
    return img


arch(5, render_arsitektur_breeze())

# --------------------------------------------------------------------------- #
# 1.4.3 — instalasi Breeze
# --------------------------------------------------------------------------- #
print("== 5.6 composer require ==", flush=True)
_comp = badan("04_composer_require")
# Blok "INFO Discovering packages" adalah kebisingan composer; dipotong supaya
# gambar tidak melebihi tinggi area teks (16,5 cm).
if "./composer.json has been updated" in _comp:
    _comp = _comp[_comp.index("./composer.json has been updated"):]
arch(6, render_terminal("Gambar 5.6 - Pemasangan Paket laravel/breeze", [
    (PROM, " composer require laravel/breeze --dev", _comp),
], tema=TEMA))

print("== 5.7 breeze:install ==", flush=True)
_brz = badan("05_breeze_install")
# Laporan plugin Vite dipotong: isinya rincian waktu kompilasi, bukan hasil.
if "[PLUGIN_TIMINGS]" in _brz:
    _brz = _brz[:_brz.index("[PLUGIN_TIMINGS]")].rstrip()
arch(7, render_terminal("Gambar 5.7 - Pembangkit Berkas Autentikasi Breeze", [
    (PROM, " php artisan breeze:install blade", _brz),
], tema=TEMA))

print("== 5.8 daftar berkas hasil instalasi ==", flush=True)
TREE_BREEZE = [
    (0, "inventaris-laravel", "folder"),
    (1, "routes", "folder"),
    (2, "auth.php", "file"),
    (1, "app/Http/Controllers", "folder"),
    (2, "Auth  (9 controller)", "folder"),
    (2, "ProfileController.php", "file"),
    (1, "app/Http/Requests/Auth", "folder"),
    (2, "LoginRequest.php", "file"),
    (1, "resources/views/auth", "folder"),
    (2, "login, register, forgot-password", "file"),
    (2, "reset-password, confirm-password, verify-email", "file"),
    (1, "resources/views/layouts", "folder"),
    (2, "app.blade.php   guest.blade.php", "file"),
    (2, "navigation.blade.php", "file"),
    (1, "resources/views/components", "folder"),
    (2, "14 komponen antarmuka", "folder"),
    (1, "resources/views/profile", "folder"),
    (2, "partials  (3 berkas)   edit.blade.php", "file"),
]
arch(8, render_tree(TREE_BREEZE, judul_panel="EXPLORER", lebar=700,
                    judul="Berkas Hasil php artisan breeze:install blade"))

# --------------------------------------------------------------------------- #
# 1.4.4 — alur registrasi & login
# --------------------------------------------------------------------------- #
print("== 5.11 routes/auth.php (2 bagian) ==", flush=True)
_auth = baca("routes/auth.php").rstrip("\n").split("\n")
_pisah = next(i for i, l in enumerate(_auth) if "Route::middleware('auth')" in l)
arch(11, render_kode("routes/auth.php", "\n".join(_auth[:_pisah]).rstrip("\n"),
                     tema=TEMA, ukuran=FONT_KODE_PT,
                     catatan="Gambar 5.11a - bersambung ke Gambar 5.11b"))
arch(11, render_kode("routes/auth.php", "\n".join(_auth[_pisah:]).rstrip("\n"),
                     tema=TEMA, ukuran=FONT_KODE_PT, mulai=_pisah + 1,
                     catatan="Gambar 5.11b - lanjutan dari Gambar 5.11a"),
     nama="Gambar_5_11b.png")

# --------------------------------------------------------------------------- #
# 1.4.5 — proteksi middleware
# --------------------------------------------------------------------------- #
print("== 5.13 route:list -v (2 bagian) ==", flush=True)
rute_sampah = bersih(jalankan([PHP, "artisan", "route:list", "-v", "--path=barang/sampah"], PROYEK))
rute_dash = bersih(jalankan([PHP, "artisan", "route:list", "-v", "--path=dashboard"], PROYEK))
rute_logout = bersih(jalankan([PHP, "artisan", "route:list", "-v", "--path=logout"], PROYEK))
rute_param = bersih(jalankan([PHP, "artisan", "route:list", "-v", "--path=barang/{barang}"], PROYEK))
arch(13, render_terminal("Gambar 5.13 - Middleware pada Rute Khusus Admin, Dashboard, dan Logout", [
    (PROM, " php artisan route:list -v --path=barang/sampah", rute_sampah),
    (PROM, " php artisan route:list -v --path=dashboard", rute_dash),
    (PROM, " php artisan route:list -v --path=logout", rute_logout),
], tema=TEMA))
arch(13, render_terminal("Gambar 5.13 - Middleware pada Rute Berparameter", [
    (PROM, " php artisan route:list -v --path=barang/{barang}", rute_param),
], tema=TEMA), nama="Gambar_5_13b.png")

print("== 5.14 middleware EnsureUserIsAdmin ==", flush=True)
mwr = baca("app/Http/Middleware/EnsureUserIsAdmin.php").rstrip("\n")
boot = baca("bootstrap/app.php").rstrip("\n")
i_alias = boot.find("alias([")
if i_alias > 0:
    awal_alias = boot.rfind("\n", 0, boot.rfind("$middleware->", 0, i_alias))
    potongan_boot = boot[awal_alias:i_alias + 160].strip("\n")
else:
    potongan_boot = ""
gabung = (mwr + "\n\n// ---------------------------------------------------------------\n"
          "// bootstrap/app.php - pendaftaran alias middleware\n"
          "// ---------------------------------------------------------------\n" + potongan_boot)
arch(14, render_kode("app/Http/Middleware/EnsureUserIsAdmin.php", gabung,
                     tema=TEMA, ukuran=FONT_KODE_PT))

# --------------------------------------------------------------------------- #
# 1.4.6 — dashboard
# --------------------------------------------------------------------------- #
print("== 5.17 DashboardController (2 bagian) ==", flush=True)
_dash = baca("app/Http/Controllers/DashboardController.php").rstrip("\n").split("\n")
_pisah_dash = next(i for i, l in enumerate(_dash) if "return view(" in l)
arch(17, render_kode("app/Http/Controllers/DashboardController.php",
                     "\n".join(_dash[:_pisah_dash]).rstrip("\n"),
                     tema=TEMA, ukuran=FONT_KODE_PT,
                     catatan="Gambar 5.17a - bersambung ke Gambar 5.17b"))
arch(17, render_kode("app/Http/Controllers/DashboardController.php",
                     "\n".join(_dash[_pisah_dash:]).rstrip("\n"),
                     tema=TEMA, ukuran=FONT_KODE_PT, mulai=_pisah_dash + 1,
                     catatan="Gambar 5.17b - lanjutan dari Gambar 5.17a"),
     nama="Gambar_5_17b.png")

# --------------------------------------------------------------------------- #
# 1.4.7 — logout
# --------------------------------------------------------------------------- #
print("== 5.19 method destroy ==", flush=True)
auth_ctrl = baca("app/Http/Controllers/Auth/AuthenticatedSessionController.php").split("\n")
awal = next(i for i, l in enumerate(auth_ctrl) if "public function destroy(" in l)
akhir = next(i for i, l in enumerate(auth_ctrl) if i > awal and l.strip() == "}")
arch(19, render_kode("app/Http/Controllers/Auth/AuthenticatedSessionController.php",
                     "\n".join(auth_ctrl[awal - 1:akhir + 1]).rstrip("\n"),
                     tema=TEMA, ukuran=FONT_KODE_PT, mulai=awal))

print("== 5.20 bukti sesi terhapus ==", flush=True)


def curl(args, timeout=60):
    return bersih(jalankan(["curl", "-s"] + args, PROYEK, timeout=timeout))


def token(html):
    m = re.search(r'name="_token"\s+value="([^"]+)"', html)
    if not m:
        m = re.search(r'name="_token" value="([^"]+)"', html)
    return m.group(1) if m else ""


jar = os.path.join(tempfile.gettempdir(), "sesi-m5.txt")
if os.path.exists(jar):
    os.remove(jar)

# Tabel sessions dikosongkan lebih dulu supaya hitungan pada gambar benar-benar
# memperlihatkan satu sesi milik pengguna uji, bukan sisa sesi pengujian lain.
mysql("TRUNCATE TABLE sessions;")

halaman_login = curl(["-c", jar, "http://127.0.0.1:8000/login"])
tok_login = token(halaman_login)
kode_login = curl(["-c", jar, "-b", jar, "-o", os.devnull, "-w", "%{http_code}",
                   "-d", "_token=" + tok_login,
                   "-d", "email=admin@inventaris.test",
                   "-d", "password=admin12345",
                   "http://127.0.0.1:8000/login"]).strip()
sesi_sebelum = mysql("SELECT COUNT(*) AS sesi_aktif FROM sessions WHERE user_id IS NOT NULL;")

halaman_dash = curl(["-c", jar, "-b", jar, "http://127.0.0.1:8000/dashboard"])
tok_logout = token(halaman_dash)
kode_logout = curl(["-c", jar, "-b", jar, "-o", os.devnull, "-w", "%{http_code}",
                    "-d", "_token=" + tok_logout,
                    "http://127.0.0.1:8000/logout"]).strip()
sesi_sesudah = mysql("SELECT COUNT(*) AS sesi_aktif FROM sessions WHERE user_id IS NOT NULL;")

print("   login:", kode_login, "| logout:", kode_logout, flush=True)
print(sesi_sebelum, flush=True)
print(sesi_sesudah, flush=True)

arch(20, render_terminal("Gambar 5.20 - Sesi pada Tabel sessions Sebelum dan Sesudah Logout", [
    (PROM, " curl -s -o NUL -w \"%{http_code}\" -c sesi.txt -d \"email=...&password=...&_token=...\""
           " http://127.0.0.1:8000/login", kode_login),
    ("mysql", " SELECT COUNT(*) AS sesi_aktif FROM sessions WHERE user_id IS NOT NULL;", sesi_sebelum),
    (PROM, " curl -s -o NUL -w \"%{http_code}\" -b sesi.txt -d \"_token=...\""
           " http://127.0.0.1:8000/logout", kode_logout),
    ("mysql", " SELECT COUNT(*) AS sesi_aktif FROM sessions WHERE user_id IS NOT NULL;", sesi_sesudah),
], tema=TEMA))

if os.path.exists(jar):
    os.remove(jar)

# --------------------------------------------------------------------------- #
# tangkapan layar halaman (dari _gambar/_mentah_m5/)
# --------------------------------------------------------------------------- #
TANGKAPAN = {
    9: "M5_01_register.png",
    10: "M5_02_dashboard_setelah_register.png",
    12: "M5_10_batas_percobaan_login.png",
    15: "M5_11_staf_403.png",
    16: "M5_12_dashboard_staf.png",
    18: "M5_06_dashboard_admin.png",
    21: "M5_08_setelah_logout.png",
    22: "M5_05_intended_kembali_ke_barang.png",
}
print("== menyalin tangkapan layar ==", flush=True)
for nomor, berkas in sorted(TANGKAPAN.items()):
    asal = os.path.join(MENTAH, berkas)
    tujuan = os.path.join(HASIL, "Gambar_5_%d.png" % nomor)
    if not os.path.exists(asal):
        print("  HILANG:", berkas, flush=True)
        continue
    shutil.copyfile(asal, tujuan)
    print("  Gambar_5_%-3d <- %s" % (nomor, berkas), flush=True)

print("\nselesai - gambar Modul 5 tersimpan di", HASIL, flush=True)
