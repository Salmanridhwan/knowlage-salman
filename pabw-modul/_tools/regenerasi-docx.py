#!/usr/bin/env python3
"""
regenerasi-docx.py — buat ulang .docx dari naskah .md yang sudah berisi gambar.

Dipakai setelah naskah .md disunting (gambar disisipkan lewat pasang-gambar.py),
sehingga tidak perlu mengulang seluruh rangkaian konversi dari berkas sumber.

Urutan per naskah:
  1. pandoc -> docx sementara (di folder Temp, supaya path relatif ../_gambar/ ketemu)
  2. poles gaya (Calibri 11, kode Consolas 9, margin 2,5 cm)
  3. salin ke nama .docx sebenarnya. Kalau berkas sedang dibuka Word (terkunci),
     hasil disimpan sebagai "<nama> (BERISI GAMBAR).docx" dan peringatan dicetak.

Pemakaian:
  python regenerasi-docx.py            # naskah praktikan saja
  python regenerasi-docx.py asprak     # kalau naskah asprak memang masih dibuat
"""

import argparse
import glob
import importlib.util
import os
import re
import shutil
import subprocess
import sys
import zipfile

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(BASE, "_tools")

spek = importlib.util.spec_from_file_location(
    "konversi", os.path.join(TOOLS, "konversi-modul-pabw.py"))
kv = importlib.util.module_from_spec(spek)
spek.loader.exec_module(kv)


def konversi(md_path: str) -> bool:
    docx = os.path.splitext(md_path)[0] + ".docx"
    tmp = os.path.join(os.environ["LOCALAPPDATA"], "Temp", "_regenerasi.docx")

    # pandoc butuh path relatif ../_gambar/ -> jalan dari folder naskah,
    # tetapi tulisannya ke Temp supaya tidak bentrok dengan berkas yang terbuka.
    subprocess.run(
        [kv.cari_pandoc(), os.path.basename(md_path), "-o", tmp,
         "--from=" + kv.READER, "--standalone"],
        cwd=os.path.dirname(md_path), check=True,
    )
    kv.poles_docx(tmp)

    n_gambar = len([n for n in zipfile.ZipFile(tmp).namelist()
                    if n.startswith("word/media/")])
    # Pengaman: bila ada baris gambar yang tidak tertanam (mis. gambar berada di
    # dalam blok kode sehingga hanya dicetak sebagai teks), langsung dilaporkan.
    n_petik = len(re.findall(r"!\[[^\]]*\]\(", open(md_path, encoding="utf-8").read()))
    if n_gambar != n_petik:
        print(f"!! PERINGATAN: naskah memuat {n_petik} gambar tetapi docx hanya "
              f"menanamkan {n_gambar} — periksa apakah ada gambar di dalam blok kode",
              file=sys.stderr)
    try:
        shutil.copyfile(tmp, docx)
        tujuan = os.path.basename(docx)
        ok = True
    except PermissionError:
        tujuan = os.path.basename(os.path.splitext(md_path)[0] +
                                  " (BERISI GAMBAR).docx")
        shutil.copyfile(tmp, os.path.join(os.path.dirname(md_path), tujuan))
        ok = False

    print(f"  gambar={n_gambar:2d}  {os.path.getsize(tmp):>9,} byte  -> {tujuan}"
          f"{'' if ok else '   [Word masih membuka berkas aslinya]'}")
    return ok


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("folder", nargs="?", default=None,
                    help="praktikan / asprak / satu berkas .md (kosong = praktikan saja)")
    a = ap.parse_args()

    if a.folder and a.folder.endswith(".md"):          # satu naskah saja
        b = a.folder if os.path.isabs(a.folder) else os.path.join(BASE, a.folder)
        berkas = [b]
    else:
        folder = [a.folder] if a.folder else ["praktikan"]
        berkas = []
        for fd in folder:
            berkas += sorted(glob.glob(os.path.join(BASE, fd, "Modul*.md")))

    semua_ok = True
    for b in berkas:
        print(os.path.relpath(b, BASE))
        semua_ok &= konversi(b)
    print("selesai" if semua_ok else "selesai — sebagian tertulis sebagai (BERISI GAMBAR)")