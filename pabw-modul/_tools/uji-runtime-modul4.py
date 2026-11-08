"""Uji runtime Modul 4 PABW - jalankan `php artisan serve` lebih dahulu.

Alur yang diuji (semua bukti dari eksekusi nyata, bukan karangan):
  1. kode status rute-rute baru
  2. validasi gagal -> pesan galat + old() tetap terisi
  3. simpan barang valid -> flash message
  4. ubah data tanpa mengganti kode (aturan unique->ignore)
  5. ubah kode menjadi milik barang lain -> ditolak
  6. halaman detail relasi (kategori + pemasok + kolom pivot)
  7. hapus (soft delete) -> flash + hilang dari daftar + muncul di sampah
  8. pulihkan dari sampah -> flash + kembali muncul

Jalankan: python3 _tools/uji-runtime-modul4.py [--bersihkan]
"""
import http.cookiejar
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE = "http://127.0.0.1:8000"
MYSQL = "C:/Salman/Aplikasi/laragon/bin/mysql/mysql-8.0.30-winx64/bin/mysql.exe"
DB = "db_inventaris_l13uji"

KODE_UJI = "BRG-020"
NAMA_AWAL = "Penghapus Papan Tulis"
NAMA_UBAH = "Penghapus Papan Tulis Besar"

jar = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))


def sql(kueri):
    hasil = subprocess.run(
        [MYSQL, "-u", "root", "-h", "127.0.0.1", "-P", "3307", DB, "-N", "-B", "-e", kueri],
        capture_output=True, text=True,
    )
    return hasil.stdout.strip()


def id_dari_kode(kode):
    keluaran = sql("SELECT id FROM barang WHERE kode_barang='%s'" % kode)
    return int(keluaran.splitlines()[0]) if keluaran else None


def ambil(path):
    try:
        with opener.open(BASE + path) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")


def token_dari(html):
    m = re.search(r'name="_token" value="([^"]+)"', html)
    return m.group(1) if m else None


def kirim(path, data):
    body = urllib.parse.urlencode(data).encode()
    req = urllib.request.Request(BASE + path, data=body, method="POST")
    req.add_header("Content-Type", "application/x-www-form-urlencoded")
    try:
        with opener.open(req) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")


def flash(html):
    m = re.search(r'class="pesan (?:status|galat)">(.*?)</p>', html, re.S)
    return m.group(1).strip() if m else "(tidak ada pesan)"


def langkah(judul):
    print("\n=== %s ===" % judul)


# ---------------------------------------------------------------- 1. rute
langkah("1. Kode status rute Modul 4")
for path in ["/barang", "/barang/create", "/barang/sampah", "/barang/1",
             "/barang/1/edit", "/barang/9999"]:
    kode, _ = ambil(path)
    print("%-18s -> HTTP %s" % (path, kode))

# ---------------------------------------------------- 2. validasi gagal
langkah("2. Validasi gagal: POST /barang dengan isian tidak memenuhi aturan")
_, html = ambil("/barang/create")
kode, html = kirim("/barang", {
    "_token": token_dari(html), "kode_barang": "", "nama_barang": "ab",
    "id_kategori": "99", "stok": "-5", "satuan": "", "harga": "abc",
})
print("status akhir          :", kode)
for pesan in [
    "Kode barang wajib diisi.",
    "Nama barang minimal 3 karakter.",
    "Kategori yang dipilih tidak terdaftar pada tabel kategori.",
    "Stok tidak boleh bernilai negatif.",
    "Satuan wajib diisi.",
    "Harga harus berupa angka.",
]:
    print("%-62s : %s" % (pesan, pesan in html))
print("nilai lama tetap tampil (old):", 'value="ab"' in html)
print("jumlah baris barang tetap    :", sql("SELECT COUNT(*) FROM barang"))

# ---------------------------------------------------- 3. simpan valid
langkah("3. Simpan barang valid: POST /barang (%s)" % KODE_UJI)
_, html = ambil("/barang/create")
kode, html = kirim("/barang", {
    "_token": token_dari(html), "kode_barang": KODE_UJI, "nama_barang": NAMA_AWAL,
    "id_kategori": "1", "stok": "30", "satuan": "pcs", "harga": "7500",
})
id_uji = id_dari_kode(KODE_UJI)
print("status akhir          :", kode)
print("flash                 :", flash(html))
print("baris baru tampil     :", NAMA_AWAL in html)
print("id barang baru        :", id_uji)
print("jumlah baris barang   :", sql("SELECT COUNT(*) FROM barang"))

# ---------------------------------------------------- 4. ubah data
langkah("4. Ubah %s tanpa mengganti kode (aturan unique->ignore)" % KODE_UJI)
_, html = ambil("/barang/%d/edit" % id_uji)
kode, html = kirim("/barang/%d" % id_uji, {
    "_token": token_dari(html), "_method": "PUT", "kode_barang": KODE_UJI,
    "nama_barang": NAMA_UBAH, "id_kategori": "1",
    "stok": "35", "satuan": "pcs", "harga": "8000",
})
print("status akhir          :", kode)
print("flash                 :", flash(html))
print("nama baru di database :", sql("SELECT nama_barang FROM barang WHERE id=%d" % id_uji))
print("stok baru di database :", sql("SELECT stok FROM barang WHERE id=%d" % id_uji))

# ---------------------------------------------------- 5. unique saat update
langkah("5. Ubah kode menjadi BRG-002 (milik barang lain) harus ditolak")
_, html = ambil("/barang/%d/edit" % id_uji)
kode, html = kirim("/barang/%d" % id_uji, {
    "_token": token_dari(html), "_method": "PUT", "kode_barang": "BRG-002",
    "nama_barang": NAMA_UBAH, "id_kategori": "1",
    "stok": "35", "satuan": "pcs", "harga": "8000",
})
print("status akhir          :", kode)
print("pesan unique          :", "Kode barang sudah dipakai, gunakan kode lain." in html)
print("kode di database tetap:", sql("SELECT kode_barang FROM barang WHERE id=%d" % id_uji))

# ---------------------------------------------------- 6. relasi
langkah("6. Halaman detail /barang/1: relasi kategori dan pemasok")
_, html = ambil("/barang/1")
print("nama kategori         :", "Alat Tulis" in html)
for pem in ["PT Sinar Alat Kantor", "CV Sumber Office Supply"]:
    print("pemasok %-22s: %s" % (pem, pem in html))
print("harga beli pivot      :", "48.000" in html and "49.500" in html)

# ---------------------------------------------------- 7. hapus (soft delete)
langkah("7. Hapus %s (soft delete)" % KODE_UJI)
_, html = ambil("/barang")
kode, html = kirim("/barang/%d" % id_uji, {"_token": token_dari(html), "_method": "DELETE"})
print("status akhir          :", kode)
print("flash                 :", flash(html))
print("hilang dari daftar    :", ("/barang/%d/edit" % id_uji) not in html)
print("deleted_at di database:", sql("SELECT IFNULL(deleted_at,'NULL') FROM barang WHERE id=%d" % id_uji))

_, html = ambil("/barang/sampah")
print("tampil di halaman sampah:", KODE_UJI in html)

# ---------------------------------------------------- 8. pulihkan
langkah("8. Pulihkan %s dari sampah" % KODE_UJI)
_, html = ambil("/barang/sampah")
kode, html = kirim("/barang/%d/pulihkan" % id_uji, {"_token": token_dari(html)})
print("status akhir          :", kode)
print("flash                 :", flash(html))
print("deleted_at di database:", sql("SELECT IFNULL(deleted_at,'NULL') FROM barang WHERE id=%d" % id_uji))
_, html = ambil("/barang?page=2")
print("kembali muncul (hlm 2):", ("/barang/%d/edit" % id_uji) in html)
_, html = ambil("/barang/sampah")
print("tidak lagi di sampah  :", ("/barang/%d/pulihkan" % id_uji) not in html)

# ---------------------------------------------------- 9. bersihkan
if "--bersihkan" in sys.argv:
    langkah("9. Membersihkan data uji")
    sql("DELETE FROM barang WHERE kode_barang='%s'" % KODE_UJI)
    print("jumlah baris barang   :", sql("SELECT COUNT(*) FROM barang"))
    print("total stok            :", sql("SELECT SUM(stok) FROM barang"))
