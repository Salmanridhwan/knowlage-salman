"""Verifikasi naskah final Modul 04 (.docx) terhadap aturan format PABW.

Memeriksa: ukuran halaman Letter, margin, jenis & ukuran huruf, warna teks,
gambar tertanam, tabel, heading, dan jumlah halaman.
"""
import re
import zipfile

from docx import Document
from docx.shared import Pt

P = r"C:\Salman\KULIAH\ASPRAK\modul pabw\praktikan\Modul 04 - Pengelolaan Data di Laravel (PRAKTIKAN).docx"

d = Document(P)
sec = d.sections[0]
print("=== HALAMAN ===")
print("  lebar x tinggi : %.1f x %.1f pt" % (sec.page_width.pt, sec.page_height.pt))
print("  Letter 612x792 :", abs(sec.page_width.pt - 612) < 2 and abs(sec.page_height.pt - 792) < 2)
print("  margin (cm)    : atas %.2f bawah %.2f kiri %.2f kanan %.2f" % (
    sec.top_margin.cm, sec.bottom_margin.cm, sec.left_margin.cm, sec.right_margin.cm))

print("\n=== HURUF ===")
from collections import Counter
font, size, warna = Counter(), Counter(), Counter()
for p in d.paragraphs:
    for r in p.runs:
        if r.text.strip():
            font[r.font.name] += 1
            if r.font.size:
                size[round(r.font.size.pt, 1)] += 1
            c = r.font.color
            if c and c.rgb is not None:
                warna[str(c.rgb)] += 1
print("  jenis   :", font.most_common(6))
print("  ukuran  :", size.most_common(6))
print("  warna   :", warna.most_common(4))

print("\n=== ISI ===")
print("  paragraf :", len(d.paragraphs))
print("  tabel    :", len(d.tables))
h = Counter(p.style.name for p in d.paragraphs if p.style.name.startswith("Heading"))
print("  heading  :", dict(h))
with zipfile.ZipFile(P) as z:
    media = [n for n in z.namelist() if n.startswith("word/media/")]
print("  gambar   :", len(media))

print("\n=== JUDUL BLOK ===")
for p in d.paragraphs:
    s = p.text.strip()
    if re.match(r"^(MODUL|1\.[1-6]\s)", s):
        print("  ", s[:80])

print("\n=== LABEL TUGAS/SOAL ===")
for p in d.paragraphs:
    s = p.text.strip()
    if re.match(r"^(Jawaban Latihan Tugas Pendahuluan|Tugas \d+ —|Jawaban Tugas \d+ —|Soal \d+ —|Jawaban Soal \d+ —)", s):
        print("  ", s[:78])
