#!/usr/bin/env python3
"""Cari baris sumber yang membuat ke_markdown masuk loop tak berujung."""
import importlib.util

TOOLS = r"C:/Salman/KULIAH/ASPRAK/modul pabw/_tools"
SUMBER = r"C:/Salman/KULIAH/ASPRAK/modul pabw/_sumber_v2/Modul 03 - Laravel Eloquent ORM dan Blade (SUMBER v2).md"

spec = importlib.util.spec_from_file_location("konv", TOOLS + "/konversi-modul-pabw.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

lines = open(SUMBER, encoding="utf-8").read().split("\n")
head = m.indeks_heading(lines)

pagar = False
for i, l in enumerate(lines):
    if m.PAGAR_RE.match(l):
        pagar = not pagar
        continue
    if pagar:
        continue
    if i in head:
        continue
    awal = m.START_PAT.match(l.strip()) or (l.startswith("  ") and m.TREE.search(l))
    if awal and m.akhir_kode(l):
        print(f"baris {i+1}: awal-blok DAN akhir-blok -> {l[:90]!r}")
print("selesai pemindaian")
