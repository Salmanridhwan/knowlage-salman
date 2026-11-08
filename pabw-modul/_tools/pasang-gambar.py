#!/usr/bin/env python3
"""
pasang-gambar.py — sisipkan gambar ke naskah .md modul PABW.

Mengganti setiap placeholder

    [GAMBAR x.y — deskripsi ...]        (boleh lebih dari satu baris)

beserta baris caption "Gambar x.y <judul>" sesudahnya menjadi satu baris:

    ![Gambar x.y <judul>](<folder>/Gambar_x_y.png)

Tiga urutan penulisan yang pernah muncul di naskah sumber, semuanya ditangani:

  1.  [GAMBAR x.y — ...]   ->  kode ditutup lebih dulu, caption sesudah pagar
      ```
      Gambar x.y Judul

  2.  [GAMBAR x.y — ...]   ->  placeholder sudah di LUAR pagar, caption langsung di bawah
      Gambar x.y Judul

  3.  [GAMBAR x.y — ...]   ->  placeholder masih DI DALAM pagar, caption juga di dalam
      Gambar x.y Judul
      ```

Untuk urutan 1 dan 3 gambar selalu ditaruh SETELAH pagar penutup, supaya blok kode
tetap utuh dan caption berpindah ke bawah listing (format Word).

Pemakaian:
  python pasang-gambar.py "<berkas .md>" [--folder-gambar ../_gambar]
"""

import argparse
import os
import re
import sys

AWAL = re.compile(r"^\[GAMBAR\s+(\d+\.\d+)([a-z]?)\s*(?:\u2014|\-|$)")
CAPTION = re.compile(r"^Gambar\s+(\d+\.\d+)\s+(\S.*)$")
PAGAR = re.compile(r"^\s*```\s*$")


def daftar_gambar(teks: str) -> dict:
    hasil = {}
    for baris in teks.split("\n"):
        m = re.match(r"^\s*Gambar\s+(\d+\.\d+)\s\s+(\S.*)$", baris)
        if m:
            hasil.setdefault(m.group(1), m.group(2).strip())
    return hasil


def sisipkan(teks: str, folder: str, daftar: dict, berkas_md: str = "",
              eksplisit: set = frozenset()):
    lines = teks.split("\n")
    out, i, dipasang = [], 0, []
    dalam_kode = False

    def lewati_kosong(k):
        while k < len(lines) and lines[k].strip() == "":
            k += 1
        return k

    while i < len(lines):
        if PAGAR.match(lines[i]):
            dalam_kode = not dalam_kode
            out.append(lines[i])
            i += 1
            continue

        m = AWAL.match(lines[i])
        if not m:
            out.append(lines[i])
            i += 1
            continue

        nomor = m.group(1)
        akhiran = m.group(2) or ""

        # 1. buang baris kosong sebelum placeholder
        while out and out[-1].strip() == "":
            out.pop()

        # 2. buang seluruh baris placeholder (sampai baris yang memuat ']')
        j = i
        while j < len(lines) and "]" not in lines[j]:
            if PAGAR.match(lines[j]):           # jaga keseimbangan pagar
                dalam_kode = not dalam_kode
            j += 1
        if j < len(lines) and PAGAR.match(lines[j]):
            dalam_kode = not dalam_kode
        j += 1

        # 3. caption bisa ada sebelum atau sesudah pagar penutup
        caption = None
        k = lewati_kosong(j)
        mc = CAPTION.match(lines[k]) if k < len(lines) else None
        if mc and mc.group(1) == nomor:
            caption = mc.group(2).strip()
            j = lewati_kosong(k + 1)

        # 4. tutup pagar blok kode yang membungkus placeholder
        while dalam_kode and j < len(lines):
            if PAGAR.match(lines[j]):
                out.append(lines[j])
                dalam_kode = False
                j = lewati_kosong(j + 1)
                continue
            if lines[j].strip() == "":
                j += 1
                continue
            break

        # 5. caption bisa juga muncul setelah pagar penutup
        if caption is None:
            mc = CAPTION.match(lines[j]) if j < len(lines) else None
            if mc and mc.group(1) == nomor:
                caption = mc.group(2).strip()
                j = lewati_kosong(j + 1)
        else:
            mc = CAPTION.match(lines[j]) if j < len(lines) else None
            if mc and mc.group(1) == nomor:      # caption ganda -> buang
                j = lewati_kosong(j + 1)

        if caption is None:
            caption = daftar.get(nomor, "")

        if caption:
            berkas = "Gambar_" + nomor.replace(".", "_") + akhiran + ".png"
            label = f"Gambar {nomor} {caption}" + (" (lanjutan)" if akhiran else "")
            if out and out[-1].strip() != "":
                out.append("")
            out.append(f"![{label}]({folder}/{berkas})")
            out.append("")
            # Gambar yang dipecah dua (mis. kode 87 baris yang tidak muat satu
            # halaman) menyimpan bagian keduanya sebagai Gambar_x_yb.png. Bagian
            # kedua ditulis sebagai baris gambar tersendiri dengan caption
            # "(lanjutan)" supaya nomor gambar tidak berubah dan teks "Gambar 4.5"
            # di badan naskah tetap menunjuk ke gambar yang sama. Bila placeholder
            # sendiri sudah berakhiran huruf (6.9c, 6.9d), berkasnya dipilih
            # langsung dan pencarian berkas b dilewati.
            berkas_b = "Gambar_" + nomor.replace(".", "_") + "b.png"
            # Path folder gambar relatif terhadap NASKAH, bukan terhadap cwd
            # (skrip dijalankan dari folder kerja, naskah ada di praktikan/).
            dasar = os.path.dirname(os.path.abspath(berkas_md))
            if (not akhiran and (nomor + "b") not in eksplisit
                    and os.path.exists(os.path.join(dasar, folder, berkas_b))):
                out.append(f"![Gambar {nomor} {caption} (lanjutan)]({folder}/{berkas_b})")
                out.append("")
                print(f"   Gambar {nomor}: {caption} (lanjutan)")
            dipasang.append(nomor + akhiran)
            print(f"   Gambar {nomor}{akhiran}: {caption}")
        else:
            print(f"!! caption Gambar {nomor} tidak ditemukan", file=sys.stderr)
        i = j

    bersih, kosong_sebelumnya = [], False
    for l in out:
        kosong = l.strip() == ""
        if kosong and kosong_sebelumnya:
            continue
        bersih.append(l)
        kosong_sebelumnya = kosong
    return "\n".join(bersih), dipasang, dalam_kode


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("berkas")
    ap.add_argument("--folder-gambar", default="../_gambar")
    a = ap.parse_args()

    teks = open(a.berkas, encoding="utf-8").read()
    eksplisit = set()
    for baris in teks.split("\n"):
        mb = AWAL.match(baris)
        if mb and mb.group(2):
            eksplisit.add(mb.group(1) + mb.group(2))

    baru, dipasang, dalam_kode = sisipkan(teks, a.folder_gambar, daftar_gambar(teks),
                                          a.berkas, eksplisit)

    if not dipasang:
        print("!! tidak ada placeholder [GAMBAR ...] yang cocok", file=sys.stderr)
        return 1

    open(a.berkas, "w", encoding="utf-8").write(baru)
    print(f"{os.path.basename(a.berkas)}: {len(dipasang)} gambar -> {dipasang} "
          f"| pagar seimbang: {not dalam_kode}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())