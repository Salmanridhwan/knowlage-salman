"""Rakit hasil pemangkasan 8 bagian + pengaman anti-kehilangan.

Dipakai setelah subagent menulis bagian_X_ringkas.md:
    python3 rakit-ringkas.py

Cek yang dijalankan:
  1. Perakitan tanpa suntingan harus mereproduksi berkas sumber lama persis
     (membuktikan pemotongan 8 bagian tidak menghilangkan apa pun).
  2. Setiap baris kode/perintah penting dari sumber lama masih ada di hasil baru.
  3. Jumlah placeholder gambar (16), caption gambar (16), gambar lepas Tugas Akhir (2),
     baris 'Gambar hasil pengujian:' (1), dan jumlah judul per tingkat tetap sama.
  4. Panjang prosa hasil baru dibandingkan target Modul 1.
"""
import io
import os
import re
import sys

BASIS = r"C:\Salman\KULIAH\ASPRAK\modul pabw\_sumber_v2"
LAMA = os.path.join(BASIS, "Modul 02 - Memulai dengan Laravel (SUMBER).md")
BARU = os.path.join(BASIS, "Modul 02 - Memulai dengan Laravel (SUMBER RINGKAS).md")
D = r"C:\Users\USER\AppData\Local\hermes\cache\scratch\ringkas"
BAGIAN = ["A", "B", "C", "D", "E", "F", "G", "H"]


def baca(p):
    return io.open(p, encoding="utf-8").read()


def rakit(akar, persis=False):
    """Gabungkan bagian_X<akar>.md menjadi satu teks.

    persis=True: gabung tanpa menyunting apa pun (dipakai untuk membuktikan
    pemotongan 8 bagian tidak kehilangan satu baris pun).
    persis=False: bagian hasil suntingan digabung dengan satu baris kosong pemisah,
    sehingga suntingan kecil pada spasi di tepi tidak merusak struktur."""
    potong = []
    for n in BAGIAN:
        p = os.path.join(D, f"bagian_{n}{akar}.md")
        p_v2 = os.path.join(D, f"bagian_{n}_v2.md")      # hasil pass kedua (bila ada)
        if akar == "_ringkas" and os.path.exists(p_v2):
            p = p_v2
        if not os.path.exists(p):
            print(f"!! BERKAS BELUM ADA: {p}")
            sys.exit(1)
        isi = baca(p)
        potong.append(isi.rstrip("\n") if not persis else isi)
    return ("\n".join(potong) if persis else "\n\n".join(potong) + "\n")


def baris_kode(teks):
    """Baris kode/perintah penting (untuk memastikan tidak ada yang hilang)."""
    penanda = ("php ", "php.exe", "composer", "artisan", "mysql", "npm ", "curl",
               "<?php", "use ", "Route::", "class ", "public function", "return ",
               "DB_", "APP_", "namespace", "protected ", "Route,", "require")
    hasil = []
    pagar = False
    for l in teks.split("\n"):
        s = l.strip()
        if not s:
            continue
        if s.startswith("```"):
            pagar = not pagar
            continue
        if any(p in s for p in penanda):
            hasil.append(s)
    return hasil


def blok_pagar(teks):
    """Isi setiap blok kode berpagar (untuk membandingkan kode persis)."""
    out, buf, didalam = [], [], False
    for l in teks.split("\n"):
        if l.strip().startswith("```"):
            if didalam and buf:
                out.append("\n".join(buf).strip())
            buf, didalam = [], not didalam
            continue
        if didalam:
            buf.append(l)
    return out


def hitung(teks, pola):
    return len(re.findall(pola, teks))


def main():
    lama = baca(LAMA)

    # 1. uji perakitan: bagian asli harus mereproduksi berkas lama
    if os.path.exists(os.path.join(D, "bagian_A.md")):
        hasil_uji = rakit("", persis=True)
        if hasil_uji == lama:
            print("1. perakitan tanpa suntingan == sumber lama  : OK")
        else:
            print(f"1. PERAKITAN BERBEDA dari sumber lama "
                  f"(lama {len(lama)} char, rakit {len(hasil_uji)} char) -- periksa batas bagian")
    baru = rakit("_ringkas")
    io.open(BARU, "w", encoding="utf-8").write(baru)
    print(f"2. berkas ringkas ditulis: {BARU}")

    # 2. kode tidak hilang: bandingkan isi blok kode berpagar + jumlah blok PHP
    blok_lama, blok_baru = blok_pagar(lama), blok_pagar(baru)
    hilang = [b for b in blok_lama if b not in blok_baru]
    print(f"3. blok kode berpagar lama {len(blok_lama)} -> baru {len(blok_baru)} "
          f"| hilang: {len(hilang)}")
    for h in hilang[:6]:
        print(f"      HILANG: {h.split(chr(10))[0][:86]}")
    na, nb = lama.count("<?php"), baru.count("<?php")
    print(f"3. blok PHP lama {na} -> baru {nb} {'OK' if nb == na else '!! PERIKSA'}")

    # 3. gambar, caption, judul, tabel
    cek = [("placeholder [GAMBAR", r"\[GAMBAR "), ("caption 'Gambar x.y'", r"Gambar \d+\.\d+ \S"),
           ("gambar lepas Tugas Akhir", r"!\[\]\(\.\./_gambar/Tugas_Akhir"),
           ("baris 'Gambar hasil pengujian:'", r"Gambar hasil pengujian:")]
    for nama, pola in cek:
        a, b = hitung(lama, pola), hitung(baru, pola)
        print(f"4. {nama:32s} lama {a:3d} -> baru {b:3d} {'OK' if b >= a or (nama.startswith('caption') and b >= 16) else '!! PERIKSA'}")

    for tingkat, pola in (("banner blok/sub-bab", r"^1\.\d(?:\.\d)?\s{2,}\S"),
                          ("judul bernomor tunggal", r"^\d+\.\s+\S"),
                          ("judul huruf (a)", r"^\([a-z]\) \S"),
                          ("tabel (baris pemisah)", r"^\+[-+]+\+")):
        a, b = hitung(lama, pola + "$"), hitung(baru, pola + "$")
        # hitung per baris (bukan inline)
        a = len([l for l in lama.split("\n") if re.match(pola, l.strip())])
        b = len([l for l in baru.split("\n") if re.match(pola, l.strip())])
        print(f"4. {tingkat:32s} lama {a:3d} -> baru {b:3d} {'OK' if b == a else '!! PERIKSA'}")

    # 4. panjang
    def kata(t):
        pagar, k, p = False, 0, 0
        for l in t.split("\n"):
            if l.strip().startswith("```"):
                pagar = not pagar
                continue
            if pagar:
                k += len(l.split())
            else:
                p += len(l.split())
        return k, p

    kl, pl = kata(lama)
    kb, pb = kata(baru)
    print(f"5. kata kode {kl} -> {kb} | kata prosa {pl} -> {pb} "
          f"| total lama ~{kl+pl} -> baru ~{kb+pb} (Modul 1 = 3.785 kata, 22 halaman)")


if __name__ == "__main__":
    main()
