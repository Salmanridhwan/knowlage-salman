#!/usr/bin/env python3
"""Hasilkan gambar Modul 6 (Membangun REST API dengan Laravel).

Sumber tiap gambar:
  * keluaran NYATA perintah dan permintaan HTTP pada proyek inventaris-laravel
  * berkas NYATA proyek (routes/api.php, controller, ApiResponse, bootstrap)
  * satu diagram alur request API yang digambar sendiri

Jalankan dari folder kerja `modul pabw`, dengan `php artisan serve` aktif:
    python _tools/buat-gambar-modul6.py
"""
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_gambar import (FONT_UI, FONT_UI_B, SKALA, _font, jalankan, kotak,
                           panah, render_kode, render_terminal, render_tree,
                           simpan)
from PIL import Image as ImageBaru
from PIL import ImageDraw as ImageDrawBaru

PHP = r"C:\Salman\Aplikasi\laragon\bin\php\php-8.3.26-Win32-vs16-x64\php.exe"
CURL = r"C:\Windows\System32\curl.exe"
PROYEK = r"C:\Salman\KULIAH\ASPRAK\modul pabw\proyek\inventaris-laravel"
HASIL = r"C:\Salman\KULIAH\ASPRAK\modul pabw\_gambar"
TEKS = os.path.join(HASIL, "_teks_m6")
B = "http://127.0.0.1:8000"
TEMA = "terang"
os.makedirs(TEKS, exist_ok=True)


def arch(nomor, img, nama=None):
    p = os.path.join(HASIL, nama or "Gambar_6_%d.png" % nomor)
    simpan(img, p)
    print("OK", os.path.basename(p), img.size, flush=True)
    return p


def baca(relatif):
    with open(os.path.join(PROYEK, relatif), encoding="utf-8", errors="replace") as f:
        return f.read().replace("\r\n", "\n")


def tulis_teks(nama, isi):
    with open(os.path.join(TEKS, nama + ".txt"), "w", encoding="utf-8") as f:
        f.write(isi)


def php(argumen):
    kel = jalankan([PHP, "artisan"] + argumen, PROYEK, timeout=120)
    return kel.replace("\r\n", "\n").replace("\r", "")


def curl(args):
    kel = subprocess.run([CURL, "-s", "-i"] + args, capture_output=True,
                         text=True, timeout=60)
    return (kel.stdout + kel.stderr).replace("\r\n", "\n").replace("\r", "")


def rapi(teks):
    """Ubah keluaran curl -i menjadi baris status + JSON tertata."""
    kepala, _, badan = teks.partition("\n\n")
    status = kepala.splitlines()[0] if kepala else ""
    try:
        data = json.loads(badan)
        isi = json.dumps(data, indent=2, ensure_ascii=False)
    except Exception:
        isi = badan.strip()
    return status + "\n\n" + isi


def panel_json(nomor, judul, perintah, isi, maks=18):
    """Pecah keluaran JSON panjang menjadi beberapa gambar (6.13, 6.13b, ...)."""
    baris = isi.split("\n")
    bagian = [baris[i:i + maks] for i in range(0, len(baris), maks)]
    for i, potong in enumerate(bagian):
        akhiran = "" if i == 0 else chr(ord("a") + i)
        nama = "Gambar_6_%d%s.png" % (nomor, akhiran)
        label = judul if i == 0 else judul + " (lanjutan)"
        perintah_i = perintah if i == 0 else "(keluaran lanjutan)"
        arch(nomor, render_terminal(label, [(r"C:\inventaris-laravel", perintah_i,
                                             "\n".join(potong))], tema=TEMA),
             nama=nama)


def panel_kode(nomor, berkas, isi, penanda, ukuran=9):
    """Pecah panel kode pada baris yang memuat penanda (nama method)."""
    baris = isi.split("\n")
    batas = [0]
    for tanda in penanda:
        batas.append(next(i for i, b in enumerate(baris) if tanda in b))
    batas.append(len(baris))

    for i in range(len(batas) - 1):
        potong = baris[batas[i]:batas[i + 1]]
        akhiran = "" if i == 0 else chr(ord("a") + i)
        nama = "Gambar_6_%d%s.png" % (nomor, akhiran)
        sisa = "… bersambung ke Gambar 6.%d%s" % (nomor, chr(ord("a") + i + 1)) \
            if i + 1 < len(batas) - 1 else ""
        arch(nomor, render_kode(berkas, "\n".join(potong).rstrip("\n"),
                               sub_label="%d/%d" % (i + 1, len(batas) - 1),
                               tema=TEMA, ukuran=ukuran, mulai=batas[i] + 1,
                               catatan=sisa),
             nama=nama)


def json_saja(teks):
    kepala, _, badan = teks.partition("\n\n")
    try:
        return json.dumps(json.loads(badan), indent=2, ensure_ascii=False)
    except Exception:
        return badan.strip()


H = ["-H", "Accept: application/json"]
HJ = ["-H", "Accept: application/json", "-H", "Content-Type: application/json"]

# --------------------------------------------------------------------------- #
# bersihkan sisa pengujian sebelumnya
# --------------------------------------------------------------------------- #
for nama_berkas in os.listdir(HASIL):
    if nama_berkas.startswith("Gambar_6_") and nama_berkas.endswith(".png"):
        os.remove(os.path.join(HASIL, nama_berkas))

php(["tinker", "--execute",
     "\\App\\Models\\Barang::withTrashed()->whereIn('kode_barang',['BRG-020','BRG-021'])->forceDelete();"])

# --------------------------------------------------------------------------- #
# 1.4.1 — titik tolak proyek
# --------------------------------------------------------------------------- #
versi = jalankan([PHP, "-v"], PROYEK, timeout=60)
framework = php(["--version"])
hitung = php(["tinker", "--execute",
              "echo 'barang='.\\App\\Models\\Barang::count().PHP_EOL.'kategori='.\\App\\Models\\Kategori::count().PHP_EOL.'pengguna='.\\App\\Models\\User::count().PHP_EOL.'total stok='.\\App\\Models\\Barang::sum('stok');"])
bersih = lambda s: s.replace("\r\n", "\n").replace("\r", "").strip("\n")
tulis_teks("01_runtime", bersih(versi) + "\n" + bersih(framework) + "\n" + bersih(hitung))
arch(1, render_terminal("Gambar 6.1 - Pemeriksaan Versi Runtime dan Isi Basis Data", [
    (r"C:\inventaris-laravel", "php -v", bersih(versi)),
    (r"C:\inventaris-laravel", "php artisan --version", bersih(framework)),
    (r"C:\inventaris-laravel", 'php artisan tinker --execute="..."', bersih(hitung)),
], tema=TEMA))

# routes/api.php versi Modul 3 (sebelum diganti)
API_LAMA = '''<?php

use App\\Models\\Barang;
use App\\Models\\Kategori;
use Illuminate\\Http\\Request;
use Illuminate\\Support\\Facades\\Route;

Route::get('/user', function (Request $request) {
    return $request->user();
})->middleware('auth:sanctum');

// Rute API: mengembalikan data barang dalam format JSON (tanpa sesi).
Route::get('/barang', function () {
    return response()->json(Barang::orderBy('kode_barang')->get());
});

// Rute API: data kategori juga dikembalikan sebagai JSON.
Route::get('/kategori', function () {
    return response()->json(Kategori::orderBy('id')->get());
});'''
tulis_teks("02_api_lama", API_LAMA)
arch(2, render_kode("routes/api.php (sebelum Modul 6)", API_LAMA,
                    sub_label="MODUL 3", tema=TEMA, ukuran=10))

daftar = [
    (0, "inventaris-laravel", "folder"),
    (1, "app", "folder"),
    (2, "Http", "folder"),
    (3, "Controllers", "folder"),
    (4, "Api", "folder"),
    (5, "BarangController.php", "file"),
    (5, "KategoriController.php", "file"),
    (3, "Middleware", "folder"),
    (2, "Models", "folder"),
    (3, "Barang.php", "file"),
    (3, "Kategori.php", "file"),
    (2, "Support", "folder"),
    (3, "ApiResponse.php", "file"),
    (1, "lang", "folder"),
    (2, "id", "folder"),
    (3, "validation.php", "file"),
    (1, "postman", "folder"),
    (2, "inventaris-barang-modul6.postman_collection.json", "file"),
    (1, "routes", "folder"),
    (2, "api.php", "file"),
    (2, "web.php", "file"),
]
arch(3, render_tree(daftar, judul_panel="EXPLORER", judul="Struktur Berkas Baru Modul 6"))

# --------------------------------------------------------------------------- #
# 1.4.2 — REST dan JSON
# --------------------------------------------------------------------------- #
satu = curl(H + [B + "/api/barang/1"])
tulis_teks("04_get_satu", satu)
contoh_permintaan = '''{
  "kode_barang": "BRG-020",
  "nama_barang": "Kertas HVS A4 80 g",
  "id_kategori": 1,
  "stok": 25,
  "satuan": "rim",
  "harga": 52000
}'''
arch(4, render_kode("permintaan-tambah-barang.json", contoh_permintaan,
                    sub_label="JSON", tema=TEMA, ukuran=10))
panel_json(5, "Gambar 6.5 - Pertukaran Request dan Response Satu Barang",
           'curl -s -i -H "Accept: application/json" http://127.0.0.1:8000/api/barang/1',
           rapi(satu))

# --------------------------------------------------------------------------- #
# 1.4.3 — routing dan desain endpoint
# --------------------------------------------------------------------------- #
api_baru = baca("routes/api.php")
arch(6, render_kode("routes/api.php", api_baru, sub_label="MODUL 6", tema=TEMA, ukuran=10))

rute = php(["route:list", "--path=api"])
tulis_teks("07_route_list", bersih(rute))
arch(7, render_terminal("Gambar 6.7 - Daftar Rute API Setelah Memakai apiResource", [
    (r"C:\inventaris-laravel", "php artisan route:list --path=api", bersih(rute)),
], tema=TEMA))

salah_metode = curl(H + ["-X", "POST", B + "/api/barang/1"])
tulis_teks("08_salah_metode", salah_metode)
arch(8, render_terminal("Gambar 6.8 - Metode HTTP yang Tidak Didaftarkan", [
    (r"C:\inventaris-laravel",
     'curl -s -i -X POST -H "Accept: application/json" http://127.0.0.1:8000/api/barang/1',
     rapi(salah_metode)),
], tema=TEMA))

# --------------------------------------------------------------------------- #
# 1.4.4 — API Resource Controller
# --------------------------------------------------------------------------- #
kontrol = baca("app/Http/Controllers/Api/BarangController.php")
panel_kode(9, "app/Http/Controllers/Api/BarangController.php", kontrol,
           ["public function index", "public function store", "public function update"],
           ukuran=9)

# --------------------------------------------------------------------------- #
# 1.4.5 — standardisasi response dan status code
# --------------------------------------------------------------------------- #
resp = baca("app/Support/ApiResponse.php")
panel_kode(11, "app/Support/ApiResponse.php", resp,
           ["public static function success", "public static function error"], ukuran=12)

boot = baca("bootstrap/app.php")
awal = boot.index("->withExceptions")
arch(12, render_kode("bootstrap/app.php", boot[awal:],
                     sub_label="penanganan galat", tema=TEMA, ukuran=9,
                     mulai=boot[:awal].count("\n") + 1))

index2 = curl(H + [B + "/api/barang?per_page=2"])
tulis_teks("13_index", index2)
panel_json(13, "Gambar 6.13 - Response 200 OK untuk Daftar Barang",
           'curl -s -i -H "Accept: application/json" "http://127.0.0.1:8000/api/barang?per_page=2"',
           rapi(index2))

POST = ['-X', 'POST'] + HJ + ['-d',
        '{"kode_barang":"BRG-020","nama_barang":"Kertas HVS A4 80 g","id_kategori":1,"stok":25,"satuan":"rim","harga":52000}',
        B + "/api/barang"]
baru = curl(POST)
tulis_teks("14_post_201", baru)
arch(14, render_terminal("Gambar 6.14 - Response 201 Created Setelah Menambah Barang", [
    (r"C:\inventaris-laravel",
     'curl -s -i -X POST -H "Accept: application/json" -H "Content-Type: application/json" \\\n'
     '  -d \'{"kode_barang":"BRG-020", ...}\' http://127.0.0.1:8000/api/barang',
     rapi(baru)),
], tema=TEMA))

id_baru = json.loads(baru.partition("\n\n")[2])["data"]["id"]

tidak_valid = curl(['-X', 'POST'] + HJ + ['-d',
        '{"kode_barang":"","nama_barang":"","id_kategori":99,"stok":-5,"harga":"mahal"}',
        B + "/api/barang"])
tulis_teks("15_post_422", tidak_valid)
arch(15, render_terminal("Gambar 6.15 - Response 422 Ketika Validasi Gagal", [
    (r"C:\inventaris-laravel",
     'curl -s -i -X POST -H "Accept: application/json" -H "Content-Type: application/json" \\\n'
     '  -d \'{"kode_barang":"","nama_barang":"","id_kategori":99,"stok":-5,"harga":"mahal"}\' \\\n'
     '  http://127.0.0.1:8000/api/barang',
     rapi(tidak_valid)),
], tema=TEMA))

hilang = curl(H + [B + "/api/barang/999"])
tulis_teks("16_get_404", hilang)
arch(16, render_terminal("Gambar 6.16 - Response 404 untuk Data yang Tidak Ada", [
    (r"C:\inventaris-laravel",
     'curl -s -i -H "Accept: application/json" http://127.0.0.1:8000/api/barang/999',
     rapi(hilang)),
], tema=TEMA))

tanpa_token = curl(H + [B + "/api/user"])
tulis_teks("17_user_401", tanpa_token)
arch(17, render_terminal("Gambar 6.17 - Response 401 pada Rute Terproteksi", [
    (r"C:\inventaris-laravel",
     'curl -s -i -H "Accept: application/json" http://127.0.0.1:8000/api/user',
     rapi(tanpa_token)),
], tema=TEMA))

konflik = curl(['-X', 'DELETE'] + H + [B + "/api/kategori/1"])
tulis_teks("18_kategori_409", konflik)
arch(18, render_terminal("Gambar 6.18 - Response 409 Ketika Kategori Masih Dipakai", [
    (r"C:\inventaris-laravel",
     'curl -s -i -X DELETE -H "Accept: application/json" http://127.0.0.1:8000/api/kategori/1',
     rapi(konflik)),
], tema=TEMA))

# --------------------------------------------------------------------------- #
# 1.4.6 — pengujian dengan Postman
# --------------------------------------------------------------------------- #
koleksi = baca("postman/inventaris-barang-modul6.postman_collection.json")
potong = koleksi[:koleksi.index('"item": [')] + '''"item": [
    {
      "name": "01 Baca daftar barang",
      "request": {
        "method": "GET",
        "header": [ { "key": "Accept", "value": "application/json" } ],
        "url": { "raw": "{{baseUrl}}/barang?per_page=3",
                 "host": ["{{baseUrl}}"], "path": ["barang"] }
      }
    },
    {
      "name": "05 Tambah barang (201)",
      "request": {
        "method": "POST",
        "header": [
          { "key": "Accept", "value": "application/json" },
          { "key": "Content-Type", "value": "application/json" }
        ],
        "body": { "mode": "raw", "raw":
          "{\\\"kode_barang\\\": \\\"BRG-020\\\", \\\"nama_barang\\\": \\\"Kertas HVS A4 80 g\\\"}" },
        "url": { "raw": "{{baseUrl}}/barang", "host": ["{{baseUrl}}"],
                 "path": ["barang"] }
      }
    }
  ]
}'''
arch(19, render_kode("postman/inventaris-barang-modul6.postman_collection.json", potong,
                     sub_label="koleksi", tema=TEMA, ukuran=9))

ukur = []
for _ in range(3):
    kel = subprocess.run([CURL, "-s", "-o", os.devnull, "-w",
                          "%{http_code} %{time_total}", "-H", "Accept: application/json",
                          B + "/api/barang?per_page=3"],
                         capture_output=True, text=True, timeout=60).stdout
    ukur.append(kel.strip())
tulis_teks("20_waktu", "\n".join(ukur))
arch(20, render_terminal("Gambar 6.20 - Pengukuran Waktu Tanggap Tiga Kali Percobaan", [
    (r"C:\inventaris-laravel",
     'curl -s -o NUL -w "%{http_code} %{time_total} detik" -H "Accept: application/json" \\\n'
     '  "http://127.0.0.1:8000/api/barang?per_page=3"',
     "\n".join("percobaan %d -> %s" % (i + 1, u) for i, u in enumerate(ukur))),
], tema=TEMA))

# --------------------------------------------------------------------------- #
# 1.4.7 — integrasi CRUD
# --------------------------------------------------------------------------- #
cari = curl(H + [B + "/api/barang?search=plastik&per_page=5"])
tulis_teks("21_cari", cari)
panel_json(21, "Gambar 6.21 - Pencarian dan Pagination pada Aksi index",
           'curl -s -i -H "Accept: application/json" \\\n'
           '  "http://127.0.0.1:8000/api/barang?search=plastik&per_page=5"',
           rapi(cari))

ubah = curl(['-X', 'PUT'] + HJ + ['-d', '{"stok":30,"harga":55000}', B + "/api/barang/%d" % id_baru])
tulis_teks("22_put", ubah)
arch(22, render_terminal("Gambar 6.22 - Response 200 Setelah Sebagian Data Diubah", [
    (r"C:\inventaris-laravel",
     'curl -s -i -X PUT -H "Accept: application/json" -H "Content-Type: application/json" \\\n'
     '  -d \'{"stok":30,"harga":55000}\' http://127.0.0.1:8000/api/barang/%d' % id_baru,
     rapi(ubah)),
], tema=TEMA))

hapus = curl(['-X', 'DELETE'] + H + [B + "/api/barang/%d" % id_baru])
sesudah = curl(H + [B + "/api/barang/%d" % id_baru])
tulis_teks("23_hapus", hapus + "\n" + sesudah)
arch(23, render_terminal("Gambar 6.23 - Penghapusan Barang dan Pembacaan Ulang Setelahnya", [
    (r"C:\inventaris-laravel",
     'curl -s -i -X DELETE -H "Accept: application/json" \\\n'
     '  http://127.0.0.1:8000/api/barang/%d' % id_baru,
     rapi(hapus)),
    (r"C:\inventaris-laravel",
     'curl -s -i -H "Accept: application/json" http://127.0.0.1:8000/api/barang/%d' % id_baru,
     rapi(sesudah)),
], tema=TEMA))

# --------------------------------------------------------------------------- #
# keluaran yang diharapkan pada Latihan Jurnal
# --------------------------------------------------------------------------- #
kategori = curl(H + [B + "/api/kategori"])
tulis_teks("24_kategori", kategori)
panel_json(24, "Gambar 6.24 - Keluaran yang Diharapkan pada Latihan Jurnal",
           'curl -s -i -H "Accept: application/json" http://127.0.0.1:8000/api/kategori',
           rapi(kategori))

# --------------------------------------------------------------------------- #
# bersihkan sisa pengujian supaya basis data kembali 19 baris
# --------------------------------------------------------------------------- #
sisa = php(["tinker", "--execute",
            "\\App\\Models\\Barang::withTrashed()->whereIn('kode_barang',['BRG-020','BRG-021'])->forceDelete(); echo 'barang aktif='.\\App\\Models\\Barang::count();"])
print(bersih(sisa))
