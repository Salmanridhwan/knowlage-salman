#!/usr/bin/env python3
"""Salin semua gambar yang sudah jadi ke _gambar/ dengan nama kanonik Gambar_<n>_<m>.png"""
import os
import shutil

GAL = r"C:\Salman\KULIAH\ASPRAK\modul pabw\_gambar"
TMP = os.path.expandvars(r"%LOCALAPPDATA%\Temp\shot")

RENDER = {
    "Gambar_1_1.png":  "Gambar_1_1__1.4.1a-barang-oop.png",
    "Gambar_1_2.png":  "Gambar_1_2__1.4.1b-stok-barang.png",
    "Gambar_1_3.png":  "Gambar_1_3__1.4.1c-barang-constructor.png",
    "Gambar_1_4.png":  "Gambar_1_4__1.4.1d-pewarisan-barang.png",
    "Gambar_1_5.png":  "Gambar_1_5__psr4-terminal.png",
    "Gambar_1_5b.png": "Gambar_1_5__psr4-tree.png",
    "Gambar_1_6.png":  "Gambar_1_6__diagram-mvc.png",
    "Gambar_1_7.png":  "Gambar_1_7__struktur-proyek.png",
    "Gambar_1_8.png":  "Gambar_1_8__diagram-routing.png",
    "Gambar_1_13.png": "Gambar_1_13__1.6-soal1-kategori-inventaris.png",
}
BROWSER = {
    "Gambar_1_9.png":   "g109.png",
    "Gambar_1_10.png":  "g110.png",
    "Gambar_1_11.png":  "g111_struktur_db.png",
    "Gambar_1_11b.png": "g111_tabel_barang.png",
    "Gambar_1_12.png":  "g112.png",
    "Gambar_1_14a.png": "g114a.png",
    "Gambar_1_14b.png": "g114b.png",
}

for nama, asal in RENDER.items():
    shutil.copy(os.path.join(GAL, asal), os.path.join(GAL, nama))
    print("render ->", nama)
for nama, asal in BROWSER.items():
    shutil.copy(os.path.join(TMP, asal), os.path.join(GAL, nama))
    print("browser ->", nama)

print("\n== isi _gambar ==")
for f in sorted(os.listdir(GAL)):
    if f.startswith("Gambar_"):
        print("  ", f, os.path.getsize(os.path.join(GAL, f)))