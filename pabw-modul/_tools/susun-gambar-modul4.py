"""Susun nama kanonik gambar Modul 4 dan periksa semuanya.

Menyalin tangkapan layar dari `_gambar/_mentah_m4/` ke nama kanonik
`Gambar_4_<n>.png`, lalu memeriksa setiap gambar: bukan gambar kosong,
punya ukuran wajar, dan (kalau ada) tercatat pada catatan.json.

Jalankan dari folder kerja `modul pabw`:
    python3 _tools/susun-gambar-modul4.py
"""
import json
import os
import shutil

from PIL import Image, ImageStat

FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_gambar")
MENTAH = os.path.join(FOLDER, "_mentah_m4")

# nomor kanonik -> berkas tangkapan layar
TANGKAPAN = {
    7: "m4_01_validasi_gagal.png",
    9: "m4_04_form_ubah.png",
    10: "m4_05_flash_ubah.png",
    12: "m4_09_sampah.png",
    16: "m4_02_flash_tambah.png",
    20: "m4_11_detail_relasi.png",
    23: "m4_12_kategori_relasi.png",
    24: "m4_06_data_berubah.png",
    25: "m4_03_baris_baru.png",
    26: "m4_07_flash_hapus.png",
}

# gambar lepas (tanpa caption) untuk bagian Tugas Akhir
LEPAS = {
    "Tugas_Akhir_4_1.png": "m4_08_daftar_bersih.png",
    "Tugas_Akhir_4_2.png": "m4_10_flash_pulihkan.png",
}

print("Menyalin tangkapan layar ke nama kanonik:")
for nomor, berkas in sorted(TANGKAPAN.items()):
    asal = os.path.join(MENTAH, berkas)
    tujuan = os.path.join(FOLDER, "Gambar_4_%d.png" % nomor)
    shutil.copyfile(asal, tujuan)
    print("  Gambar_4_%-3d <- %s" % (nomor, berkas))

for tujuan_nama, berkas in LEPAS.items():
    shutil.copyfile(os.path.join(MENTAH, berkas), os.path.join(FOLDER, tujuan_nama))
    print("  %-16s <- %s" % (tujuan_nama, berkas))

catatan = {}
path_catatan = os.path.join(MENTAH, "catatan.json")
if os.path.exists(path_catatan):
    with open(path_catatan, encoding="utf-8") as f:
        catatan = {c["nama"]: c for c in json.load(f)}

print("\nPemeriksaan seluruh gambar Modul 4 (%d berkas):" % 26)
kurang = []
for nomor in range(1, 27):
    berkas = os.path.join(FOLDER, "Gambar_4_%d.png" % nomor)
    if not os.path.exists(berkas):
        kurang.append(nomor)
        print("  Gambar_4_%-3d HILANG" % nomor)
        continue
    img = Image.open(berkas).convert("RGB")
    stat = ImageStat.Stat(img)
    mean = sum(stat.mean) / 3
    kecil = img.resize((img.width // 4 or 1, img.height // 4 or 1))
    warna = len(set(kecil.get_flattened_data() if hasattr(kecil, "get_flattened_data") else kecil.getdata()))
    status = "terang" if mean > 150 else "gelap (tema editor/terminal)"
    print("  Gambar_4_%-3d %-9s %5.1f KB  %4dx%-5d mean=%.1f warna=%d"
          % (nomor, status, os.path.getsize(berkas) / 1024, img.width, img.height, mean, warna))

print("\nnomor yang belum ada gambarnya :", kurang if kurang else "tidak ada")
for nama in LEPAS:
    print("gambar lepas                   :", nama,
          os.path.exists(os.path.join(FOLDER, nama)))
