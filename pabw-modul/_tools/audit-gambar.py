#!/usr/bin/env python3
"""audit-gambar.py — gerbang rasio gambar PABW sebelum konversi ke .docx.

Latar: pandoc memasang gambar selebar ~14,82 cm tanpa melihat tinggi, lalu
poles_docx() mematok tinggi 16,5 cm. Area teks halaman Letter dengan margin
2,5 cm hanya 16,59 cm lebar, sehingga PNG yang lebih tinggi daripada lebarnya
(h/w > ~1,15) disusutkan Word sampai lebarnya sempit dan teks terminal di
dalamnya tidak terbaca.

Skrip ini TIDAK menyunting naskah — atribut {width=...} pada baris gambar tidak
berfungsi karena reader gfm tidak punya ekstensi link_attributes. Ia hanya
melapor, supaya gambar yang terlalu tinggi dipotong jadi dua berkas:
Gambar_N_M.png + Gambar_N_Mb.png (pasang-gambar.py memasang berkas "...b"
sebagai lanjutan tanpa caption tambahan).

Pemakaian:
  python audit-gambar.py _gambar/Gambar_5_*.png
  python audit-gambar.py _gambar/*.png --lebar 16.59 --maks 16.5 --rasio 1.15

Butuh Pillow. Exit 1 bila ada gambar yang melewati gerbang.
"""

import argparse
import glob
import os
import sys


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("pola", nargs="+", help="pola glob, mis. _gambar/Gambar_5_*.png")
    ap.add_argument("--lebar", type=float, default=16.59, help="lebar area teks (cm)")
    ap.add_argument("--maks", type=float, default=16.5, help="batas tinggi di docx (cm)")
    ap.add_argument("--rasio", type=float, default=1.15, help="h/w maksimum yang masih terbaca")
    a = ap.parse_args()

    from PIL import Image

    berkas = sorted({p for pola in a.pola for p in glob.glob(pola)})
    if not berkas:
        print("tidak ada berkas yang cocok dengan pola", file=sys.stderr)
        return 1

    lewat = []
    print(f"{'berkas':34} {'piksel':>11} {'h/w':>5} {'tinggi@16,6':>12} {'lebar':>7}  vonis")
    for b in berkas:
        with Image.open(b) as im:
            w, h = im.size
        rasio = h / w
        tinggi = a.lebar * rasio
        lebar_final = a.lebar if tinggi <= a.maks else round(a.maks / rasio, 2)
        vonis = "ok" if rasio <= a.rasio else "POTONG"
        if rasio > a.rasio:
            lewat.append((b, rasio, lebar_final))
        print(f"{os.path.basename(b):34} {w:5d}x{h:<5d} {rasio:5.2f} {tinggi:10.1f}cm {lebar_final:5.2f}cm  {vonis}")

    print(f"\n{len(berkas)} gambar | melewati gerbang: {len(lewat)}")
    for b, r, lf in lewat:
        akar = b[:-4]
        print(f"  {os.path.basename(b)}: h/w {r:.2f} -> lebar menyusut ke {lf} cm;"
              f" potong jadi {akar}.png + {akar}b.png")
    return 0 if not lewat else 1


if __name__ == "__main__":
    raise SystemExit(main())
