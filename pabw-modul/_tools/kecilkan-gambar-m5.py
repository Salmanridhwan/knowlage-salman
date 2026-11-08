#!/usr/bin/env python3
"""Kecilkan gambar tertentu pada .docx Modul 5 agar muat di halaman yang sama.

Aturan ukuran pada `konversi-modul-pabw.py` memakai lebar penuh area teks
(16,59 cm) dan hanya membatasi tinggi 16,5 cm. Untuk gambar yang jatuh tepat di
bawah sisa halaman yang sempit, lebar penuh membuatnya terdorong ke halaman
berikutnya dan meninggalkan ruang kosong. Skrip ini menimpa ukuran gambar
tertentu sesudah .docx dibuat, tanpa mengubah aturan global.

Pemakaian:
    python _tools/kecilkan-gambar-m5.py            # pakai UKURAN di bawah
    python _tools/kecilkan-gambar-m5.py --cek      # hanya laporkan ukuran
"""
import argparse
import os
import sys

from docx import Document
from docx.shared import Cm

DOCX = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                    "praktikan",
                    "Modul 05 - Laravel Login & Authentication dan Dashboard (PRAKTIKAN).docx")

# nomor gambar -> (lebar cm, tinggi cm). Indeks 1-based mengikuti urutan gambar
# di naskah, sama dengan urutan inline_shape pada dokumen.
UKURAN = {
    7: (13.3, 14.0),      # Gambar 5.7 (breeze:install) — muat di halaman 13
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cek", action="store_true")
    a = ap.parse_args()

    d = Document(DOCX)
    shapes = d.inline_shapes          # InlineShapeCollection: akses lewat indeks
    print("jumlah inline_shape:", len(shapes))
    for nomor, (lebar, tinggi) in sorted(UKURAN.items()):
        sh = shapes[nomor - 1]
        lama = (sh.width / 360000, sh.height / 360000)
        print("Gambar 5.%d: sekarang %.2f x %.2f cm -> target %.2f x %.2f cm"
              % (nomor, lama[0], lama[1], lebar, tinggi))
        if a.cek:
            continue
        sh.width = Cm(lebar)
        sh.height = Cm(tinggi)
    if a.cek:
        return 0
    d.save(DOCX)
    print("disimpan:", os.path.basename(DOCX))
    return 0


if __name__ == "__main__":
    sys.exit(main())
