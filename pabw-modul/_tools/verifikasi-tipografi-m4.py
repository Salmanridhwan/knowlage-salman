"""Verifikasi tipografi Modul 04: baca gaya langsung dari styles.xml + XML paragraf."""
import re
import zipfile
from collections import Counter

P = r"C:\Salman\KULIAH\ASPRAK\modul pabw\praktikan\Modul 04 - Pengelolaan Data di Laravel (PRAKTIKAN).docx"

with zipfile.ZipFile(P) as z:
    styles = z.read("word/styles.xml").decode("utf-8")
    doc = z.read("word/document.xml").decode("utf-8")
    num = z.read("word/numbering.xml").decode("utf-8")

print("=== GAYA PADA styles.xml ===")
for m in re.finditer(r'<w:style [^>]*w:styleId="([^"]+)"[^>]*>(.*?)</w:style>', styles, re.S):
    sid, isi = m.group(1), m.group(2)
    if sid in ("Normal", "Heading1", "Heading2", "Heading3", "Heading4",
               "SourceCode", "VerbatimChar", "Caption", "TableGrid"):
        f = re.search(r'w:ascii="([^"]+)"', isi)
        s = re.search(r'<w:sz w:val="(\d+)"', isi)
        b = "<w:b/>" in isi or "<w:b " in isi
        i = "<w:i/>" in isi or "<w:i " in isi
        print("  %-14s font=%-18s sz=%-4s bold=%-5s italic=%s" % (
            sid, f.group(1) if f else "-", s.group(1) if s else "-", b, i))

print("\n=== WARNA TEKS (document.xml) ===")
warna = Counter(re.findall(r'<w:color w:val="([0-9A-Fa-f]{6})"', doc))
print("  ", warna.most_common(5) if warna else "tidak ada warna eksplisit (hitam bawaan)")

print("\n=== BLOK KODE (latar) ===")
shd = Counter(re.findall(r'<w:shd[^>]*w:fill="([0-9A-Fa-f]{6})"', doc))
print("  ", shd.most_common(5))

print("\n=== CAPTION GAMBAR ===")
cap = re.findall(r"<w:p\b.*?</w:p>", doc, re.S)
n_cap = sum(1 for p in cap if re.search(r"Gambar 4\.\d+ ", "".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", p))))
print("  paragraf berisi 'Gambar 4.x':", n_cap)

print("\n=== PENOMORAN DAFTAR ===")
print("  numPr dipakai:", len(re.findall(r"<w:numPr>", doc)))
print("  numId unik   :", len(set(re.findall(r'<w:numId w:val="(\d+)"', doc))))

print("\n=== HALAMAN ===")
print("  sectPr ukuran:", re.findall(r'<w:pgSz w:w="(\d+)" w:h="(\d+)"', doc))
print("  margin       :", re.findall(r'<w:pgMar[^>]*/>', doc)[:1])
