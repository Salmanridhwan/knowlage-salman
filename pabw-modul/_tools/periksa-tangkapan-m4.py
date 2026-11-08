"""Periksa tangkapan layar Modul 4: bukan gambar kosong/gagal.

Dipanggil dari folder kerja `modul pabw`:
    python3 _tools/periksa-tangkapan-m4.py

Model sesi ini TIDAK punya vision, jadi pemeriksaan memakai angka:
rata-rata kecerahan, jumlah piksel terang, jumlah warna unik, dan ukuran berkas.
Halaman terang (form/tabel) rata-rata > 150; rata-rata < 60 atau piksel terang
< 1% menandakan tangkapan gagal (mis. halaman belum terlukis).
"""
import glob
import json
import os

from PIL import Image, ImageStat

FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_gambar", "_mentah_m4")
AMBANG_GELAP = 60
AMBANG_TERANG = 150

catatan_path = os.path.join(FOLDER, "catatan.json")
catatan = {}
if os.path.exists(catatan_path):
    with open(catatan_path, encoding="utf-8") as f:
        catatan = {c["nama"]: c for c in json.load(f)}

print("%-26s %7s %7s %6s %7s %8s  %s" %
      ("berkas", "mean", "terang%", "warna", "kB", "ukuran", "status"))
gagal = []
for berkas in sorted(glob.glob(os.path.join(FOLDER, "m4_*.png"))):
    nama = os.path.basename(berkas)
    img = Image.open(berkas).convert("RGB")
    stat = ImageStat.Stat(img)
    mean = sum(stat.mean) / 3
    kecil = img.resize((img.width // 4 or 1, img.height // 4 or 1))
    piksel = list(kecil.getdata())
    terang = sum(1 for r, g, b in piksel if max(r, g, b) > 120) / len(piksel) * 100
    warna = len(set(piksel))
    kb = os.path.getsize(berkas) / 1024
    status = "OK"
    if mean < AMBANG_GELAP or terang < 1:
        status = "GAGAL (gelap/kosong)"
        gagal.append(nama)
    if not catatan.get(nama, {}).get("teks"):
        status = "GAGAL (tanpa rekaman teks)"
        gagal.append(nama)
    print("%-26s %7.1f %6.1f%% %6d %7.0f %8s  %s" %
          (nama, mean, terang, warna, kb, "%dx%d" % img.size, status))

print()
print("jumlah tangkapan :", len(glob.glob(os.path.join(FOLDER, "m4_*.png"))))
print("tangkapan gagal  :", len(gagal), gagal)
print("uraian gambar    :")
for nama in sorted(catatan):
    c = catatan[nama]
    print("  %-26s %s" % (nama, c["url"]))
