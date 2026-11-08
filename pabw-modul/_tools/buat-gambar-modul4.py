#!/usr/bin/env python3
"""Hasilkan gambar Modul 4 (Pengelolaan Data di Laravel) dari eksekusi NYATA.

Sumber tiap gambar:
  * perintah PHP/Artisan/Tinker/mysql yang benar-benar dijalankan pada proyek
  * berkas nyata pada proyek (migrasi, Form Request, model, Blade)
  * diagram yang digambar sendiri (hard vs soft delete, alur flash message,
    jenis relasi Eloquent)

Hanya gambar bagian 1.4 (Dasar Teori) yang dibuat di sini; tangkapan layar
halaman dibuat oleh `_tools/tangkap-ui-modul4.cjs` dan disalin oleh
`_tools/susun-gambar-modul4.py`.

Jalankan dari folder kerja `modul pabw`:
    python3 _tools/buat-gambar-modul4.py
"""
import os
import sys

from PIL import Image as ImageBaru
from PIL import ImageDraw as ImageDrawBaru

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_gambar import (FONT_UI, SKALA, VS_BG, _font, jalankan, kotak,
                           panah, render_kode, render_terminal, simpan)

PHP = r"C:\Salman\Aplikasi\laragon\bin\php\php-8.3.26-Win32-vs16-x64\php.exe"
MYSQL = r"C:\Salman\Aplikasi\laragon\bin\mysql\mysql-8.0.30-winx64\bin\mysql.exe"
PROYEK = r"C:\Salman\KULIAH\ASPRAK\modul pabw\proyek\inventaris-laravel"
HASIL = r"C:\Salman\KULIAH\ASPRAK\modul pabw\_gambar"
DB = "db_inventaris_l13uji"
PROM = r"C:\laragon\www\inventaris-laravel"
EKSTENSI = ["ctype", "filter", "hash", "mbstring", "openssl", "session", "tokenizer", "pdo_mysql"]

# Modul 4 memakai tema TERANG. Alasan: gambar kutipan kode & terminal dicetak
# berdampingan dengan blok kode naskah yang berlatar putih; latar gelap membuat
# halaman terasa berat dan tintanya terbuang. Ukuran font dinaikkan dari 10 ke
# 14 pt karena gambar dipatok tinggi 12 cm, sehingga lebar (dan hurufnya) ikut
# menyusut -- pada 10 pt hasilnya hanya ~3,5 pt di kertas dan tidak terbaca.
TEMA = "terang"
FONT_KODE_PT = 14

os.makedirs(HASIL, exist_ok=True)


def arch(nomor, img, nama=None):
    p = os.path.join(HASIL, nama or "Gambar_4_%d.png" % nomor)
    simpan(img, p)
    print("OK", os.path.basename(p), img.size)
    return p


def baca(relatif):
    with open(os.path.join(PROYEK, relatif), encoding="utf-8", errors="replace") as f:
        return f.read()


def tinker(kode, timeout=120):
    return jalankan([PHP, "artisan", "tinker", "--execute=" + kode], PROYEK, timeout=timeout)


def rapi(kel):
    """Buang keterangan lokasi `// ... eval()'d code:N` di ujung keluaran PsySH
    tanpa ikut membuang nilai yang dicetak pada baris yang sama."""
    hasil = []
    for l in kel.replace("\r", "").split("\n"):
        if "eval()'d code" in l:
            l = l.split(" // ")[0].rstrip()
        hasil.append(l)
    return "\n".join(hasil)


def bersih(kel):
    return kel.replace("\r\n", "\n").replace("\r", "")


def mysql(kueri, tabel=False):
    arg = [MYSQL, "-u", "root", "-h", "127.0.0.1", "-P", "3307", DB, "-e", kueri]
    if tabel:
        arg.insert(7, "-t")
    return bersih(jalankan(arg, PROYEK, timeout=60))


# --------------------------------------------------------------------------- #
# 1.4.1 — prasyarat & lanjutan proyek Modul 3
# --------------------------------------------------------------------------- #
print("== Gambar 4.1 - php -v dan php artisan --version ==")
arch(1, render_terminal("Gambar 4.1 - Pemeriksaan Versi Runtime dan Framework", [
    (PROM, " php -v", bersih(jalankan([PHP, "-v"], PROYEK))),
    (PROM, " php artisan --version", bersih(jalankan([PHP, "artisan", "--version"], PROYEK))),
], tema=TEMA))

print("== Gambar 4.2 - php artisan migrate:status ==")
arch(2, render_terminal("Gambar 4.2 - Status Migrasi Proyek", [
    (PROM, " php artisan migrate:status", bersih(jalankan([PHP, "artisan", "migrate:status"], PROYEK))),
], tema=TEMA))

print("== Gambar 4.3 - DESCRIBE barang ==")
arch(3, render_terminal("Gambar 4.3 - Struktur Tabel barang Setelah Migrasi Modul 4", [
    (PROM, ' mysql -u root -h 127.0.0.1 -P 3307 db_inventaris_l13uji -e "DESCRIBE barang;"',
     mysql("DESCRIBE barang;")),
], tema=TEMA))

print("== Gambar 4.4 - migrasi tabel pemasok dan barang_pemasok ==")
arch(4, render_kode("database/migrations/2026_09_29_100200_create_barang_pemasok_table.php",
                    baca("database/migrations/2026_09_29_100200_create_barang_pemasok_table.php").rstrip("\n"), tema=TEMA, ukuran=FONT_KODE_PT))

# --------------------------------------------------------------------------- #
# 1.4.2 — validasi form
# --------------------------------------------------------------------------- #
print("== Gambar 4.5 - app/Http/Requests/StoreBarangRequest.php (2 bagian) ==")
# Berkas ini 87 baris. Digambar utuh dengan font 14 pt hasilnya 35 cm -- tidak
# muat satu halaman, dan kalau dikecilkan sampai muat hurufnya balik jadi ~3 pt.
# Jadi dipecah pada batas method yang wajar: bagian a memuat authorize() dan
# rules(), bagian b memuat messages() dan attributes(). Nomor baris bagian b
# dilanjutkan (bukan mulai dari 1) supaya pembaca tahu itu berkas yang sama.
_store = baca("app/Http/Requests/StoreBarangRequest.php").rstrip("\n").split("\n")
_batas = next(i for i, l in enumerate(_store) if l.strip() == "public function messages(): array")
arch(5, render_kode("app/Http/Requests/StoreBarangRequest.php",
                    "\n".join(_store[:_batas]).rstrip("\n"),
                    tema=TEMA, ukuran=FONT_KODE_PT,
                    catatan="Gambar 4.5a - bersambung ke Gambar 4.5b"))
arch(5, render_kode("app/Http/Requests/StoreBarangRequest.php",
                    "\n".join(_store[_batas:]).rstrip("\n"),
                    tema=TEMA, ukuran=FONT_KODE_PT, mulai=_batas + 1,
                    catatan="Gambar 4.5b - lanjutan dari Gambar 4.5a"), nama="Gambar_4_5b.png")

print("== Gambar 4.6 - app/Http/Requests/UpdateBarangRequest.php ==")
arch(6, render_kode("app/Http/Requests/UpdateBarangRequest.php",
                    baca("app/Http/Requests/UpdateBarangRequest.php").rstrip("\n"), tema=TEMA, ukuran=FONT_KODE_PT))

# --------------------------------------------------------------------------- #
# 1.4.3 — update data
# --------------------------------------------------------------------------- #
print("== Gambar 4.8 - potongan controller update + model binding ==")
ctrl = baca("app/Http/Controllers/BarangController.php").split("\n")
awal = next(i for i, l in enumerate(ctrl) if "public function update(" in l)
akhir = next(i for i, l in enumerate(ctrl) if i > awal and l.strip() == "}")
arch(8, render_kode("app/Http/Controllers/BarangController.php",
                    "\n".join(ctrl[awal - 8:awal]).rstrip("\n") + "\n\n" +
                    "\n".join(ctrl[awal:akhir + 1]).rstrip("\n"), tema=TEMA, ukuran=FONT_KODE_PT))

# --------------------------------------------------------------------------- #
# 1.4.4 — delete data (soft delete)
# --------------------------------------------------------------------------- #
print("== Gambar 4.11 - migrasi kolom deleted_at ==")
arch(11, render_kode("database/migrations/2026_09_29_100000_add_deleted_at_to_barang_table.php",
                     baca("database/migrations/2026_09_29_100000_add_deleted_at_to_barang_table.php").rstrip("\n"), tema=TEMA, ukuran=FONT_KODE_PT))

print("== Gambar 4.13 - Tinker: soft delete dan pemulihan ==")
K_SOFT = (r"$b = App\Models\Barang::where('kode_barang','BRG-018')->first(); "
          r"dump($b->kode_barang, App\Models\Barang::count()); "
          r"$b->delete(); "
          r"dump(App\Models\Barang::count(), App\Models\Barang::withTrashed()->count(), "
          r"App\Models\Barang::onlyTrashed()->pluck('kode_barang')->toArray()); "
          r"$b->restore(); "
          r"dump(App\Models\Barang::count());")
arch(13, render_terminal("Gambar 4.13 - Sesi Tinker: Penghapusan Lunak dan Pemulihan", [
    (PROM, ' php artisan tinker --execute="%s"' % K_SOFT, rapi(tinker(K_SOFT))),
], tema=TEMA))

print("== Gambar 4.14 - diagram hard delete vs soft delete ==")


def render_hard_soft():
    """Dua alur terpisah: hard delete (kiri) dan soft delete (kanan)."""
    W, H = 664, 250
    img = ImageBaru.new("RGB", (W * SKALA, H * SKALA), "#FFFFFF")
    d = ImageDrawBaru.Draw(img)
    f_k = _font(FONT_UI, 9)
    f_l = _font(FONT_UI, 8)
    f_j = _font(FONT_UI, 10)

    d.text((W / 2 * SKALA, 10 * SKALA), "Dua Cara Menghapus Data pada Tabel barang",
           font=f_j, fill="#1F2328", anchor="ma")

    w, h = 150, 42
    # ---- lajur kiri: hard delete
    xk = 30
    d.text((xk * SKALA, 42 * SKALA), "HARD DELETE (DELETE FROM ...)", font=f_l, fill="#E74856", anchor="la")
    kotak(d, xk * SKALA, 54 * SKALA, w * SKALA, h * SKALA,
          "DELETE FROM barang\nWHERE id = 21", "#FDF2F2", "#CF222E", "#1F2328", f_k)
    panah(d, (xk + w / 2) * SKALA, 96 * SKALA, (xk + w / 2) * SKALA, 124 * SKALA, "#E74856", None, f_l)
    kotak(d, xk * SKALA, 124 * SKALA, w * SKALA, h * SKALA,
          "baris HILANG dari tabel\n(20 baris menjadi 19)", "#FBE9EB", "#CF222E", "#1F2328", f_k)
    panah(d, (xk + w / 2) * SKALA, 166 * SKALA, (xk + w / 2) * SKALA, 194 * SKALA, "#E74856", None, f_l)
    kotak(d, xk * SKALA, 194 * SKALA, w * SKALA, 40 * SKALA,
          "tidak dapat dipulihkan\ndari dalam aplikasi", "#F6F8FA", "#8C959F", "#57606A", f_k)

    # ---- lajur kanan: soft delete
    xr = 384
    d.text((xr * SKALA, 42 * SKALA), "SOFT DELETE (Eloquent + SoftDeletes)", font=f_l, fill="#4EC9B0", anchor="la")
    kotak(d, xr * SKALA, 54 * SKALA, w * SKALA, h * SKALA,
          "$barang->delete();\n(UPDATE ... SET deleted_at = NOW())", "#F2FBF7", "#1A7F37", "#1F2328", f_k)
    panah(d, (xr + w / 2) * SKALA, 96 * SKALA, (xr + w / 2) * SKALA, 124 * SKALA, "#4EC9B0", None, f_l)
    kotak(d, xr * SKALA, 124 * SKALA, w * SKALA, h * SKALA,
          "baris TETAP di tabel,\nkolom deleted_at terisi", "#EAF7EF", "#1A7F37", "#1F2328", f_k)
    panah(d, (xr + w / 2) * SKALA, 166 * SKALA, (xr + w / 2) * SKALA, 194 * SKALA, "#4EC9B0", None, f_l)
    kotak(d, xr * SKALA, 194 * SKALA, w * SKALA, 40 * SKALA,
          "$barang->restore();\nbaris kembali muncul", "#F6F8FA", "#8C959F", "#1F2328", f_k)

    # pemisah dua lajur
    d.line([(W / 2 + 12) * SKALA, 40 * SKALA, (W / 2 + 12) * SKALA, 236 * SKALA],
           fill="#D0D7DE", width=2 * SKALA)
    return img


arch(14, render_hard_soft())

# --------------------------------------------------------------------------- #
# 1.4.5 — flash message
# --------------------------------------------------------------------------- #
print("== Gambar 4.15 - layout utama dan komponen pesan ==")
layout = baca("resources/views/layouts/app.blade.php").split("\n")
i_awal = next(i for i, l in enumerate(layout) if "<body>" in l)
arch(15, render_kode("resources/views/layouts/app.blade.php",
                     "\n".join(layout[i_awal:]).rstrip("\n"), tema=TEMA, ukuran=FONT_KODE_PT))

print("== Gambar 4.17 - diagram alur flash message ==")


def render_flash():
    """Alur flash message: satu lajur turun di kiri, lajur balik di kanan."""
    W, H = 664, 300
    img = ImageBaru.new("RGB", (W * SKALA, H * SKALA), "#FFFFFF")
    d = ImageDrawBaru.Draw(img)
    f_k = _font(FONT_UI, 9)
    f_l = _font(FONT_UI, 8)
    f_j = _font(FONT_UI, 10)

    d.text((W / 2 * SKALA, 10 * SKALA), "Perjalanan Flash Message pada Pola Post/Redirect/Get",
           font=f_j, fill="#1F2328", anchor="ma")

    w, h = 210, 44
    xk, xr = 40, 414
    ys = [44, 116, 188, 252]

    kotak(d, xk * SKALA, ys[0] * SKALA, w * SKALA, h * SKALA,
          "1. Pengguna mengirim formulir\nPOST /barang", "#F2FBF7", "#1A7F37", "#1F2328", f_k)
    kotak(d, xk * SKALA, ys[1] * SKALA, w * SKALA, h * SKALA,
          "2. Controller menyimpan data lalu\nredirect()->with('status', '...')", "#EAF7EF", "#1A7F37", "#1F2328", f_k)
    kotak(d, xk * SKALA, ys[2] * SKALA, w * SKALA, h * SKALA,
          "3. Pesan disimpan di session\nuntuk SATU permintaan berikutnya", "#FFF8E5", "#9A6700", "#1F2328", f_k)
    kotak(d, xk * SKALA, ys[3] * SKALA, w * SKALA, h * SKALA,
          "4. Halaman tujuan membaca\nsession('status') dan menampilkan",
          "#F2FBF7", "#1A7F37", "#1F2328", f_k)

    for i in range(3):
        panah(d, (xk + w / 2) * SKALA, (ys[i] + h) * SKALA,
              (xk + w / 2) * SKALA, ys[i + 1] * SKALA, "#9CDCFE", None, f_l)

    # lajur kanan: pesan dihapus dari session, arah naik kembali ke langkah 1
    kotak(d, xr * SKALA, ys[1] * SKALA, w * SKALA, h * SKALA,
          "Laravel menghapus pesan\ndari session setelah ditampilkan",
          "#FDF2F2", "#CF222E", "#1F2328", f_k)
    kotak(d, xr * SKALA, ys[3] * SKALA, w * SKALA, h * SKALA,
          "Muat ulang halaman:\npesan TIDAK muncul lagi",
          "#F6F8FA", "#8C959F", "#57606A", f_k)

    panah(d, (xk + w) * SKALA, (ys[3] + h / 2) * SKALA,
          xr * SKALA, (ys[3] + h / 2) * SKALA, "#9CDCFE", None, f_l)
    panah(d, (xr + w / 2) * SKALA, ys[3] * SKALA,
          (xr + w / 2) * SKALA, (ys[1] + h) * SKALA, "#9CDCFE", None, f_l)
    return img


arch(17, render_flash())

# --------------------------------------------------------------------------- #
# 1.4.6 — jenis & implementasi relasi
# --------------------------------------------------------------------------- #
print("== Gambar 4.18 - model Pemasok (relasi many to many) ==")
arch(18, render_kode("app/Models/Pemasok.php", baca("app/Models/Pemasok.php").rstrip("\n"), tema=TEMA, ukuran=FONT_KODE_PT))

print("== Gambar 4.19 - Tinker: relasi hasMany, belongsTo, many to many ==")
K_HASMANY = r"dump(App\Models\Kategori::orderBy('id')->withCount('barang')->get(['id','nama_kategori'])->toArray());"
K_BELONGSTO = r"dump(App\Models\Barang::find(3)->kategori->nama_kategori);"
K_M2M = (r"dump(App\Models\Barang::find(1)->pemasok"
         r"->map(fn($p) => [$p->nama_pemasok, $p->pivot->harga_beli])->toArray());")
arch(19, render_terminal("Gambar 4.19 - Sesi Tinker: Tiga Jenis Relasi pada Proyek", [
    (PROM, ' php artisan tinker --execute="%s"' % K_HASMANY, rapi(tinker(K_HASMANY))),
    (PROM, ' php artisan tinker --execute="%s"' % K_BELONGSTO, rapi(tinker(K_BELONGSTO))),
    (PROM, ' php artisan tinker --execute="%s"' % K_M2M, rapi(tinker(K_M2M))),
], tema=TEMA))

# --------------------------------------------------------------------------- #
# 1.4.7 — pengenalan relasi
# --------------------------------------------------------------------------- #
print("== Gambar 4.21 - diagram jenis-jenis relasi Eloquent ==")


def render_jenis_relasi():
    """Lima jenis relasi, satu baris per jenis: tabel kiri -> tabel kanan."""
    W, H = 664, 288
    img = ImageBaru.new("RGB", (W * SKALA, H * SKALA), "#FFFFFF")
    d = ImageDrawBaru.Draw(img)
    f_k = _font(FONT_UI, 9)
    f_l = _font(FONT_UI, 8)
    f_j = _font(FONT_UI, 10)

    d.text((W / 2 * SKALA, 10 * SKALA), "Jenis Relasi Eloquent yang Dipakai Modul 4",
           font=f_j, fill="#1F2328", anchor="ma")

    baris = [
        ("one to one", "kategori (1)", "hasOne", "barang (1)", "#4EC9B0"),
        ("one to many", "kategori (1)", "hasMany", "barang (banyak)", "#4EC9B0"),
        ("kebalikan one to many", "barang (banyak)", "belongsTo", "kategori (1)", "#9CDCFE"),
        ("many to many", "barang (banyak)", "belongsToMany", "pemasok (banyak)", "#DCDCAA"),
        ("many to many (pivot)", "barang_pemasok", "withPivot", "harga_beli", "#CE9178"),
    ]
    w, h = 150, 34
    x_kiri, x_tengah, x_kanan = 26, 240, 456
    y = 42
    for label, kiri, metode, kanan, warna in baris:
        d.text((x_kiri * SKALA, (y - 12) * SKALA), label, font=f_l, fill="#858585", anchor="la")
        kotak(d, x_kiri * SKALA, y * SKALA, w * SKALA, h * SKALA, kiri, "#F6F8FA", warna, "#1F2328", f_k)
        panah(d, (x_kiri + w) * SKALA, (y + h / 2) * SKALA, x_kanan * SKALA, (y + h / 2) * SKALA,
              warna, None, f_l)
        d.text((x_tengah * SKALA, (y + h / 2 - 9) * SKALA), metode, font=f_l, fill=warna, anchor="ma")
        kotak(d, x_kanan * SKALA, y * SKALA, w * SKALA, h * SKALA, kanan, "#F6F8FA", warna, "#1F2328", f_k)
        y += 48
    return img


arch(21, render_jenis_relasi())

print("== Gambar 4.22 - Tinker: N+1 query dan eager loading ==")
K_N1 = (r"DB::enableQueryLog(); $b = App\Models\Barang::orderBy('kode_barang')->limit(10)->get(); "
        r"foreach ($b as $x) { $n = $x->kategori->nama_kategori; } "
        r"dump(count(DB::getQueryLog()) . ' query (lazy loading)');")
K_EAGER = (r"DB::enableQueryLog(); $b = App\Models\Barang::with('kategori')->orderBy('kode_barang')->limit(10)->get(); "
           r"foreach ($b as $x) { $n = $x->kategori->nama_kategori; } "
           r"dump(count(DB::getQueryLog()) . ' query (eager loading)');")
K_NESTED = (r"dump(App\Models\Barang::with(['kategori','pemasok'])->find(1)"
            r"->pemasok->pluck('pivot.harga_beli')->toArray());")
arch(22, render_terminal("Gambar 4.22 - Sesi Tinker: Masalah N+1 dan Eager Loading", [
    (PROM, ' php artisan tinker --execute="%s"' % K_N1, rapi(tinker(K_N1))),
    (PROM, ' php artisan tinker --execute="%s"' % K_EAGER, rapi(tinker(K_EAGER))),
    (PROM, ' php artisan tinker --execute="%s"' % K_NESTED, rapi(tinker(K_NESTED))),
], tema=TEMA))

print("\nselesai - gambar teori tersimpan di", HASIL)
