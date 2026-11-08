#!/usr/bin/env python3
"""batasi-gambar.py — batasi TINGGI gambar di naskah .md modul PABW.

Latar: pandoc menyisipkan gambar ke .docx dengan lebar tetap ~14,82 cm, tanpa
melihat tinggi. Tangkapan layar terminal yang tinggi jadi raksasa (pernah
31 cm — lebih tinggi dari area teks satu halaman) sehingga menghabiskan
beberapa halaman dan menyisakan celah putih.

Skrip ini menambahkan atribut lebar pada baris gambar yang terlalu tinggi:

    ![Gambar 2.8 Struktur direktori](.../Gambar_2_8.png)
    -> ![Gambar 2.8 Struktur direktori](.../Gambar_2_8.png){width=4.98cm}

Lebar dipilih agar tinggi hasil = --maks-tinggi (bawaan 10,5 cm, sebanding
dengan Modul 1 yang rata-rata 7,8 cm / maksimum 15,2 cm). Gambar yang sudah
pendek tidak diapa-apakan.

Pemakaian:
  python batasi-gambar.py "<berkas .md>" [--maks-tinggi 10.5] [--lebar 14.82]

Membutuhkan Pillow (dipakai juga oleh render_gambar.py).
"""

import argparse
import os
import re
import sys

BARIS_GAMBAR = re.compile(r"^(!\[[^\]]*\]\()([^)]+)(\))(\{[^}]*\})?\s*$")


def ukuran_px(berkas: str):
    from PIL import Image
    with Image.open(berkas) as im:
        return im.size


def proses(teks: str, akar: str, maks_tinggi: float, lebar: float):
    baris = teks.split("\n")
    diubah, dilewati, hilang = [], [], []
    for l in baris:
        m = BARIS_GAMBAR.match(l.strip())
        if not m or m.group(4):                       # bukan gambar / sudah berukuran
            diubah.append(l)
            continue
        jalur = m.group(2)
        penuh = jalur if os.path.isabs(jalur) else os.path.normpath(os.path.join(akar, jalur))
        if not os.path.exists(penuh):
            hilang.append(jalur)
            diubah.append(l)
            continue
        w_px, h_px = ukuran_px(penuh)
        tinggi_pada_lebar_penuh = lebar * h_px / w_px
        if tinggi_pada_lebar_penuh <= maks_tinggi:
            dilewati.append((jalur, round(tinggi_pada_lebar_penuh, 1)))
            diubah.append(l)
            continue
        lebar_baru = round(maks_tinggi * w_px / h_px, 2)
        diubah.append(f"{m.group(1)}{m.group(2)}{m.group(3)}{{width={lebar_baru}cm}}")
        diubah[-1] = ((" " * (len(l) - len(l.lstrip()))) + diubah[-1].strip()) if l != l.lstrip() else diubah[-1]
        print(f"   {os.path.basename(jalur)}: tinggi {tinggi_pada_lebar_penuh:.1f} cm -> dibatasi "
              f"{maks_tinggi} cm (lebar {lebar_baru} cm)")
    return "\n".join(diubah), dilewati, hilang


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("berkas")
    ap.add_argument("--maks-tinggi", type=float, default=10.5)
    ap.add_argument("--lebar", type=float, default=14.82)
    a = ap.parse_args()

    akar = os.path.dirname(os.path.abspath(a.berkas))
    teks = open(a.berkas, encoding="utf-8").read()
    baru, dilewati, hilang = proses(teks, akar, a.maks_tinggi, a.lebar)

    jml_gambar = len(re.findall(r"^!\[", baru, flags=re.M))
    jml_dibatasi = len(re.findall(r"\{width=", baru))
    open(a.berkas, "w", encoding="utf-8").write(baru)
    print(f"{os.path.basename(a.berkas)}: {jml_gambar} gambar | dibatasi tinggi: {jml_dibatasi} "
          f"| dibiarkan: {len(dilewati)} | tidak ditemukan: {len(hilang)}")
    for h in hilang:
        print(f"   !! berkas gambar tidak ada: {h}", file=sys.stderr)
    return 0 if not hilang else 1


if __name__ == "__main__":
    raise SystemExit(main())
