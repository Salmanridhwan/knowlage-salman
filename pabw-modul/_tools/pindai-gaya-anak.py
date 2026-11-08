#!/usr/bin/env python3
"""Pindai naskah praktikan: mana yang sudah punya gaya 'Anak Sub-bab' (Bold 12),
mana yang baris a./b. judulnya masih belum digayakan."""
import fnmatch
import os
import re

from docx import Document

DIR = r"C:/Salman/KULIAH/ASPRAK/modul pabw/praktikan"
berkas = sorted(n for n in os.listdir(DIR)
                if n.startswith("Modul") and n.endswith(".docx") and "PRAKTIKAN" in n)

AWAL = re.compile(r"^(?:[a-z]\.|\d+\))\s+\S")
BUTIR = re.compile(r"\s(?:[a-z]\.|\d+\))\s")

for f in berkas:
    d = Document(os.path.join(DIR, f))
    gaya = [p for p in d.paragraphs if p.style.name == "Anak Sub-bab"]
    calon = []
    for p in d.paragraphs:
        if p.style.name in ("Source Code", "Anak Sub-bab"):
            continue
        t = p.text.strip()
        if not AWAL.match(t) or BUTIR.search(t) or t[-1:] in ".,;:":
            continue
        calon.append(p)
    ket = ""
    if calon:
        p = calon[0]
        r = p.runs[0] if p.runs else None
        ket = " | contoh belum: %r bold=%s size=%s" % (
            p.text[:38], r.bold if r else "?", (r.font.size.pt if r and r.font.size else None))
    print("%-58s gaya=%-3d belum=%-3d%s" % (os.path.basename(f)[:58], len(gaya), len(calon), ket))
