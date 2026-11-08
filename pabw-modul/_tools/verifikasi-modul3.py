#!/usr/bin/env python3
"""Verifikasi akhir docx Modul 03 (mengikuti checklist pipeline PABW)."""
import re
import zipfile
from docx import Document
from docx.shared import Pt

DOCX = r"C:/Salman/KULIAH/ASPRAK/modul pabw/praktikan/Modul 03 - Laravel Eloquent ORM dan Blade (PRAKTIKAN).docx"
MD = r"C:/Salman/KULIAH/ASPRAK/modul pabw/praktikan/Modul 03 - Laravel Eloquent ORM dan Blade (PRAKTIKAN).md"

md = open(MD, encoding="utf-8").read()
baris_gambar = len(re.findall(r"(?m)^!\[", md))

doc = Document(DOCX)
xml = zipfile.ZipFile(DOCX).read("word/document.xml").decode("utf-8")
unduh = xml.count("<w:drawing>")

print("1. tabel di docx          :", len(doc.tables), "| tabel di sumber:", len(re.findall(r"(?m)^\| ", md)) and "1")
print("2. gambar tertanam        :", unduh, "| baris ![ di .md:", baris_gambar)

tanpa_caption = []
for i, p in enumerate(doc.paragraphs[:-1]):
    if p.style.name in ("Captioned Figure", "CaptionedFigure"):
        nxt = doc.paragraphs[i + 1]
        if "Gambar 3." not in nxt.text:
            tanpa_caption.append(i)
print("3. gambar tanpa caption   :", tanpa_caption or "tidak ada")

sec = doc.sections[0]
print("4. halaman                : %.0f x %.0f pt (Letter = 612x792) | margin %.1f cm"
      % (sec.page_width.pt, sec.page_height.pt, sec.left_margin.cm))
st = doc.styles["Normal"].font
print("   Normal                 :", st.name, st.size.pt if st.size else None, "pt")
sk = doc.styles["Source Code"].font
print("   Source Code            :", sk.name, sk.size.pt if sk.size else None, "pt")

isi = "\n".join(p.text for p in doc.paragraphs)
artefak = {
    "![" : isi.count("!["),
    "```": isi.count("```"),
    "[GAMBAR": isi.count("[GAMBAR"),
    "^#": len(re.findall(r"(?m)^#{1,4} ", isi)),
    "|": isi.count("|"),
}
print("5. sisa artefak markdown  :", artefak)

hitung = {}
for p in doc.paragraphs:
    if p.style.name.startswith("Heading"):
        hitung[p.style.name] = hitung.get(p.style.name, 0) + 1
print("6. heading:", hitung)
kata = len(re.findall(r"\S+", isi))
print("   kata docx:", kata, "| kata .md:", len(re.findall(r"\S+", md)))
