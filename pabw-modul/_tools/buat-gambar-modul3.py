#!/usr/bin/env python3
"""Hasilkan gambar Modul 3 (Laravel: Eloquent ORM dan Blade) dari eksekusi NYATA.

Sumber tiap gambar:
  * perintah PHP/Artisan/Tinker yang benar-benar dijalankan pada proyek
  * berkas nyata pada proyek (model, view Blade, dump skema Modul 1)
  * diagram yang digambar sendiri (alur Controller ke View)

Dijalankan dari folder kerja `modul pabw`:
    python3 _tools/buat-gambar-modul3.py
"""
import os
import re
import sys

from PIL import Image as ImageBaru
from PIL import ImageDraw as ImageDrawBaru

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_gambar import (FONT_UI, FONT_UI_B, SKALA, VS_BG, _font, jalankan, kotak,
                           panah, render_kode, render_terminal, simpan)

PHP = r"C:\Salman\Aplikasi\laragon\bin\php\php-8.3.26-Win32-vs16-x64\php.exe"
PROYEK = r"C:\Salman\KULIAH\ASPRAK\modul pabw\proyek\inventaris-laravel"
DUMP = r"C:\Salman\KULIAH\ASPRAK\modul pabw\proyek\inventaris-mvc\database\db_inventaris.sql"
HASIL = r"C:\Salman\KULIAH\ASPRAK\modul pabw\_gambar"
PROM = r"C:\laragon\www\inventaris-laravel"
EKSTENSI = ["ctype", "filter", "hash", "mbstring", "openssl", "session", "tokenizer", "pdo_mysql"]

os.makedirs(HASIL, exist_ok=True)


def arch(nomor, img):
    p = os.path.join(HASIL, f"Gambar_3_{nomor}.png")
    simpan(img, p)
    print("OK", os.path.basename(p), img.size)
    return p


def baca(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read()


def tinker(kode, prompt=None):
    """Jalankan satu perintah Tinker dan kembalikan keluaran apa adanya."""
    kel = jalankan([PHP, "artisan", "tinker", "--execute=" + kode], PROYEK, timeout=90)
    return kel


def rapi(kel):
    """Buang keterangan lokasi `// ... eval()'d code:N` di ujung keluaran PsySH,
    tanpa ikut membuang nilai yang dicetak pada baris yang sama."""
    hasil = []
    for l in kel.replace("\r", "").split("\n"):
        if "eval()'d code" in l:
            l = l.split(" // ")[0].rstrip()
        hasil.append(l)
    return "\n".join(hasil)


def bersih(kel):
    return kel.replace("\r\n", "\n").replace("\r", "")


# --------------------------------------------------------------------------- #
# 1.4 pembuka — prasyarat
# --------------------------------------------------------------------------- #
print("== Gambar 3.1 — php -v dan php artisan --version ==")
arch(1, render_terminal("Gambar 3.1 — Pemeriksaan Versi Runtime dan Framework", [
    (PROM, " php -v", bersih(jalankan([PHP, "-v"], PROYEK))),
    (PROM, " php artisan --version", bersih(jalankan([PHP, "artisan", "--version"], PROYEK))),
]))

print("== Gambar 3.2 — php -m (ekstensi wajib) ==")
kel_m = bersih(jalankan([PHP, "-m"], PROYEK))
baris_m = [l for l in kel_m.split("\n")
           if any(l.strip().lower() == e for e in EKSTENSI)]
arch(2, render_terminal("Gambar 3.2 — Ekstensi PHP yang Wajib Aktif", [
    (PROM, ' php -m | findstr /I "ctype filter hash mbstring openssl session tokenizer pdo_mysql"',
     "\n".join(baris_m)),
]))

# --------------------------------------------------------------------------- #
# 1.4.1 — skema tabel warisan + model
# --------------------------------------------------------------------------- #
print("== Gambar 3.3 — skema tabel warisan Modul 1 ==")
sql = baca(DUMP)
awal = sql.index("CREATE TABLE kategori")
akhir = sql.index("CREATE TABLE users")
arch(3, render_kode("database/db_inventaris.sql (Modul 1)",
                    sql[awal:akhir].rstrip("\n"), sub_label="SCHEMA"))

print("== Gambar 3.4 — app/Models/Barang.php ==")
arch(4, render_kode("app/Models/Barang.php",
                    baca(os.path.join(PROYEK, "app", "Models", "Barang.php")).rstrip("\n")))

# --------------------------------------------------------------------------- #
# 1.4.2 — membaca data dengan Eloquent (Tinker)
# --------------------------------------------------------------------------- #
print("== Gambar 3.5 — Tinker: membaca data barang ==")
arch(5, render_terminal("Gambar 3.5 — Sesi Tinker: Operasi Read Eloquent", [
    (PROM, ' php artisan tinker --execute="dump(App\\Models\\Barang::count());"',
     rapi(tinker(r"dump(App\Models\Barang::count());"))),
    (PROM, ' php artisan tinker --execute="dump(App\\Models\\Barang::find(3)->nama_barang);"',
     rapi(tinker(r"dump(App\Models\Barang::find(3)->nama_barang);"))),
    (PROM, ' php artisan tinker --execute="dump(App\\Models\\Barang::where(\'stok\',\'>\',0)->count());"',
     rapi(tinker(r"dump(App\Models\Barang::where('stok','>',0)->count());"))),
    (PROM, ' php artisan tinker --execute="dump(App\\Models\\Barang::orderByDesc(\'harga\')->limit(3)->get([\'kode_barang\',\'nama_barang\',\'harga\'])->toArray());"',
     rapi(tinker(r"dump(App\Models\Barang::orderByDesc('harga')->limit(3)->get(['kode_barang','nama_barang','harga'])->toArray());"))),
]))

# --------------------------------------------------------------------------- #
# 1.4.5 — agregasi & join (Tinker)
# --------------------------------------------------------------------------- #
print("== Gambar 3.9 — Tinker: agregasi dan join ==")
K_AGREGAT = (r"dump(DB::table('barang')->count(), DB::table('barang')->sum('stok'), "
             r"DB::table('barang')->max('harga'), DB::table('barang')->min('harga'), "
             r"round(DB::table('barang')->avg('harga'), 2));")
K_JOIN = (r"dump(DB::table('barang')->leftJoin('kategori','barang.id_kategori','=','kategori.id')"
          r"->select('barang.kode_barang','kategori.nama_kategori','barang.stok')"
          r"->orderBy('barang.kode_barang')->limit(4)->get());")
arch(9, render_terminal("Gambar 3.9 — Sesi Tinker: Agregasi dan Join", [
    (PROM, ' php artisan tinker --execute="%s"' % K_AGREGAT, rapi(tinker(K_AGREGAT))),
    (PROM, ' php artisan tinker --execute="%s"' % K_JOIN, rapi(tinker(K_JOIN))),
]))

# --------------------------------------------------------------------------- #
# 1.4.6 — diagram alur Controller ke View
# --------------------------------------------------------------------------- #
def render_alur_blade():
    """Diagram alur Controller ke View; koordinat logis (SKALA ditangani helper)."""
    W, H = 664, 236
    img = ImageBaru.new("RGB", (W * SKALA, H * SKALA), VS_BG)
    d = ImageDrawBaru.Draw(img)
    f_k = _font(FONT_UI, 9)
    f_l = _font(FONT_UI, 8)

    w, h, y1 = 104, 46, 26
    xs = [10 + i * (w + 30) for i in range(5)]
    kotak_ = [
        ("Peramban\nGET /barang", "#252526"),
        ("routes/web.php\nRoute::get()", "#252526"),
        ("BarangController\nindex()", "#2B3A2B"),
        ("Model Barang\n(Eloquent)", "#252526"),
        ("tabel barang\ndan kategori", "#252526"),
    ]
    for (teks, bg), x in zip(kotak_, xs):
        kotak(d, x * SKALA, y1 * SKALA, w * SKALA, h * SKALA, teks, bg, "#4EC9B0", "#CCCCCC", f_k)

    for i in range(4):
        panah(d, (xs[i] + w) * SKALA, (y1 + h / 2) * SKALA,
              xs[i + 1] * SKALA, (y1 + h / 2) * SKALA, "#9CDCFE", None, f_l)

    # turun dari controller ke view Blade
    xt, y2, wb, hb = xs[2] + w / 2, 146, 230, 48
    panah(d, xt * SKALA, (y1 + h) * SKALA, xt * SKALA, y2 * SKALA,
          "#9CDCFE", "$barang, $kategori", f_l)
    kotak(d, (xt - wb / 2) * SKALA, y2 * SKALA, wb * SKALA, hb * SKALA,
          "Blade: resources/views/barang/index.blade.php\n{{ $item->nama_barang }} (di-escape)",
          "#2B2B3A", "#DCDCAA", "#CCCCCC", f_k)

    # lajur bawah: HTML kembali ke peramban (satu lajur, arah balik)
    yb = 216
    kanan = (xt + wb / 2) * SKALA
    d.line([kanan, (y2 + hb) * SKALA, kanan, yb * SKALA], fill="#9CDCFE", width=2 * SKALA)
    panah(d, kanan, yb * SKALA, (xs[0] + w / 2) * SKALA, yb * SKALA, "#9CDCFE",
          "HTML berisi data barang", f_l)
    panah(d, (xs[0] + w / 2) * SKALA, yb * SKALA, (xs[0] + w / 2) * SKALA,
          (y1 + h) * SKALA, "#9CDCFE", None, f_l)
    return img


print("== Gambar 3.10 — diagram alur Controller ke View ==")
arch(10, render_alur_blade())

# --------------------------------------------------------------------------- #
# 1.4.6 — potongan view Blade
# --------------------------------------------------------------------------- #
print("== Gambar 3.11 — potongan index.blade.php ==")
blade = baca(os.path.join(PROYEK, "resources", "views", "barang", "index.blade.php")).split("\n")
i_awal = next(i for i, l in enumerate(blade) if "<table border" in l)
i_akhir = next(i for i, l in enumerate(blade) if i > i_awal and l.strip() == "@endforelse")
arch(11, render_kode("resources/views/barang/index.blade.php",
                     "\n".join(blade[i_awal:i_akhir + 1]).rstrip("\n")))

# --------------------------------------------------------------------------- #
# 1.6 Soal 2 — laporan stok per kategori lewat Tinker
# --------------------------------------------------------------------------- #
print("== Gambar 3.18 — Tinker: laporan stok per kategori ==")
K_LAP = (r"dump(DB::table('kategori')->leftJoin('barang','kategori.id','=','barang.id_kategori')"
         r"->select('kategori.id','kategori.nama_kategori', DB::raw('COUNT(barang.id) as jumlah_jenis'), "
         r"DB::raw('COALESCE(SUM(barang.stok),0) as total_stok'))"
         r"->groupBy('kategori.id','kategori.nama_kategori')"
         r"->orderBy('kategori.nama_kategori')->get());")
arch(18, render_terminal("Gambar 3.18 — Sesi Tinker: Laporan Stok per Kategori", [
    (PROM, ' php artisan tinker --execute="%s"' % K_LAP, rapi(tinker(K_LAP))),
]))

print("\nselesai — gambar tersimpan di", HASIL)
