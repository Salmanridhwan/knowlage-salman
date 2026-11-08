#!/usr/bin/env python3
"""Tampilkan kandidat baris 'a./b.' di Modul 02 beserta paragraf sekitarnya,
untuk menilai apakah itu judul anak sub-bab atau butir daftar."""
import os
import re

from docx import Document

F = r"C:/Salman/KULIAH/ASPRAK/modul pabw/praktikan/Modul 02 - Memulai dengan Laravel (PRAKTIKAN).docx"
AWAL = re.compile(r"^(?:[a-z]\.|\d+\))\s+\S")
BUTIR = re.compile(r"\s(?:[a-z]\.|\d+\))\s")

d = Document(F)
ps = d.paragraphs
for i, p in enumerate(ps):
    t = p.text.strip()
    if not AWAL.match(t) or BUTIR.search(t) or t[-1:] in ".,;:":
        continue
    print("--- paragraf %d  [%s]" % (i, p.style.name))
    print("    SEBELUM: %r" % ps[i - 1].text.strip()[:70])
    print("    BARIS  : %r" % t[:90])
    print("    SESUDAH: %r" % ps[i + 1].text.strip()[:70])
