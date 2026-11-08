#!/usr/bin/env python3
"""Hasilkan gambar 1.1-1.5, 1.7, 1.13 dari keluaran NYATA, plus 1.6 & 1.8 diagram."""
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_gambar import (jalankan, render_mvc, render_routing, render_terminal,
                           render_tree, simpan)

PROYEK = r"C:\Salman\Aplikasi\laragon\www\modul 1 pabw\modul-1-pabw"
HASIL = r"C:\Salman\KULIAH\ASPRAK\modul pabw\_gambar"
os.makedirs(HASIL, exist_ok=True)

DT = os.path.join(PROYEK, "jawaban", "dasar-teori")
TA = os.path.join(PROYEK, "jawaban", "tugas-akhir")


def php(nama, cwd, judul_tab, blok):
    """blok = [(prompt, perintah, argv, cwd)] -> jalankan nyata lalu render."""
    baris = []
    for prompt, perintah, argv, c in blok:
        kel = jalankan(["php"] + argv, c)
        baris.append((prompt, perintah, kel))
    img = render_terminal(judul_tab, baris)
    t = blok[0][2][0]
    p = os.path.join(HASIL, judul_tab.split(" — ")[0].replace("Gambar ", "Gambar_")
                     .replace(".", "_") + "__" + os.path.basename(t).replace(".php", "") + ".png")
    simpan(img, p)
    print("OK", p)
    return baris


print("== Gambar 1.1 ==")
php(None, DT, "Gambar 1.1 — barang_oop.php",
    [("C:\\laragon\\www\\modul-1-pabw\\jawaban\\dasar-teori", " php 1.4.1a-barang-oop.php",
      ["1.4.1a-barang-oop.php"], DT)])

print("== Gambar 1.2 ==")
php(None, DT, "Gambar 1.2 — stok_barang.php",
    [("C:\\...\\jawaban\\dasar-teori", " php 1.4.1b-stok-barang.php",
      ["1.4.1b-stok-barang.php"], DT),
     ("C:\\...\\jawaban\\dasar-teori", " php 1.4.1b-stok-barang-error.php",
      ["1.4.1b-stok-barang-error.php"], DT)])

print("== Gambar 1.3 ==")
php(None, DT, "Gambar 1.3 — barang_constructor.php",
    [("C:\\...\\jawaban\\dasar-teori", " php 1.4.1c-barang-constructor.php",
      ["1.4.1c-barang-constructor.php"], DT)])

print("== Gambar 1.4 ==")
php(None, DT, "Gambar 1.4 — pewarisan_barang.php",
    [("C:\\...\\jawaban\\dasar-teori", " php 1.4.1d-pewarisan-barang.php",
      ["1.4.1d-pewarisan-barang.php"], DT)])

print("== Gambar 1.5 ==")
psr = os.path.join(DT, "1.4.1e-psr4")
kel = jalankan(["php", "index.php"], psr)
img = render_terminal("Gambar 1.5 — namespace & autoloader PSR-4",
                      [("C:\\...\\dasar-teori\\1.4.1e-psr4", " php index.php", kel)])
simpan(img, os.path.join(HASIL, "Gambar_1_5__psr4-terminal.png"))

tree_psr = [
    (0, "1.4.1e-psr4", "folder"),
    (1, "index.php", "file"),
    (1, "src", "folder"),
    (2, "Models", "folder"),
    (3, "Barang.php", "file"),
]
simpan(render_tree(tree_psr, judul="Explorer — 1.4.1e-psr4", lebar=560),
       os.path.join(HASIL, "Gambar_1_5__psr4-tree.png"))
print("OK gambar 1.5 (terminal + tree)")

print("== Gambar 1.6 ==")
simpan(render_mvc(), os.path.join(HASIL, "Gambar_1_6__diagram-mvc.png"))

print("== Gambar 1.7 ==")
tree_inv = [
    (0, "modul-1-pabw", "folder"),
    (1, "app", "folder"),
    (2, "Controllers", "folder"),
    (3, "BarangController.php", "file"),
    (3, "HomeController.php", "file"),
    (3, "KategoriController.php", "file"),
    (2, "Models", "folder"),
    (3, "BarangModel.php", "file"),
    (3, "BaseModel.php", "file"),
    (3, "KategoriModel.php", "file"),
    (2, "Views", "folder"),
    (3, "barang", "folder"),
    (4, "detail.php", "file"),
    (4, "index.php", "file"),
    (3, "kategori", "folder"),
    (4, "index.php", "file"),
    (3, "layouts", "folder"),
    (4, "footer.php", "file"),
    (4, "header.php", "file"),
    (1, "config", "folder"),
    (2, "config.php", "file"),
    (1, "core", "folder"),
    (2, "App.php", "file"),
    (2, "Autoloader.php", "file"),
    (2, "Controller.php", "file"),
    (2, "Database.php", "file"),
    (1, "database", "folder"),
    (2, "db_inventaris.sql", "file"),
    (1, "public", "folder"),
    (2, "assets/css/style.css", "file"),
    (2, "index.php", "file"),
    (1, ".htaccess", "file"),
]
simpan(render_tree(tree_inv, judul="Explorer — modul-1-pabw", lebar=620),
       os.path.join(HASIL, "Gambar_1_7__struktur-proyek.png"))

print("== Gambar 1.8 ==")
simpan(render_routing(), os.path.join(HASIL, "Gambar_1_8__diagram-routing.png"))

print("== Gambar 1.13 ==")
php(None, TA, "Gambar 1.13 — KategoriInventaris",
    [("C:\\...\\jawaban\\tugas-akhir", " php 1.6-soal1-kategori-inventaris.php",
      ["1.6-soal1-kategori-inventaris.php"], TA)])

print("\n=== isi _gambar ===")
for f in sorted(os.listdir(HASIL)):
    print("  ", f, os.path.getsize(os.path.join(HASIL, f)), "byte")