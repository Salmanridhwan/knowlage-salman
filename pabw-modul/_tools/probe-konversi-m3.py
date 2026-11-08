#!/usr/bin/env python3
"""Cari tahap konversi mana yang menggantung (untuk naskah Modul 03)."""
import importlib.util
import sys
import time

TOOLS = r"C:/Salman/KULIAH/ASPRAK/modul pabw/_tools"
SUMBER = r"C:/Salman/KULIAH/ASPRAK/modul pabw/_sumber_v2/Modul 03 - Laravel Eloquent ORM dan Blade (SUMBER v2).md"

spec = importlib.util.spec_from_file_location("konv", TOOLS + "/konversi-modul-pabw.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
print("modul dimuat", flush=True)

teks = open(SUMBER, encoding="utf-8").read()
print("sumber dibaca:", len(teks), "karakter,", len(teks.splitlines()), "baris", flush=True)

langkah = [
    ("ke_markdown", m.ke_markdown),
    ("pisah_judul_bagian", m.pisah_judul_bagian),
    ("rapikan_tabel", m.rapikan_tabel),
    ("escape_sudut", m.escape_sudut),
    ("ke_praktikan", m.ke_praktikan),
]
md = teks
for nama, fn in langkah:
    t = time.time()
    print("mulai:", nama, flush=True)
    md = fn(md)
    print("selesai:", nama, "%.2f detik" % (time.time() - t), "->", len(md), "karakter", flush=True)

print(m.periksa("uji", md), flush=True)
