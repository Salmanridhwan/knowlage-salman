#!/usr/bin/env python3
"""
buat-gambar.py — menghasilkan gambar untuk modul PABW.

Bagian 1: render keluaran terminal (nyata, hasil menjalankan skrip) menjadi PNG
          bergaya Windows Terminal.
Bagian 2: diagram alur (MVC, routing) dan panel struktur direktori bergaya VS Code.

Semua keluaran disimpan ke folder _gambar/.
"""

import os
import subprocess
import textwrap

from PIL import Image, ImageDraw, ImageFont

SKALA = 2                     # gambar 2x supaya tajam saat masuk Word
FONT_KODE = "C:/Windows/Fonts/consola.ttf"
FONT_KODE_B = "C:/Windows/Fonts/consolab.ttf"
FONT_UI = "C:/Windows/Fonts/segoeui.ttf"
FONT_UI_B = "C:/Windows/Fonts/segoeuib.ttf"

BG = "#0C0C0C"
FG = "#CCCCCC"
FG_RED = "#E74856"
FG_CYAN = "#3A96DD"
FG_YELLOW = "#C19C00"
TITLEBAR = "#1F1F1F"
TITLEBAR_LINE = "#2B2B2B"
VS_BG = "#1E1E1E"
VS_PANEL = "#252526"
VS_FG = "#CCCCCC"
VS_MUTED = "#858585"
VS_ACCENT = "#4EC9B0"
VS_FOLDER = "#DCB67A"

# Palet tema. Modul 1-3 memakai "gelap" (perilaku lama dipertahankan); Modul 4
# memakai "terang" supaya kutipan kode menyatu dengan blok kode naskah yang
# memang berlatar putih. Kunci tiap tema dipakai oleh render_terminal/render_kode.
TEMA = {
    "gelap": dict(
        bg=BG, fg=FG, merah=FG_RED, judul_bar=TITLEBAR, garis=TITLEBAR_LINE,
        panel=VS_PANEL, no_baris=VS_MUTED, komentar="#6A9955",
        tag="#C586C0", blade="#DCDCAA", sorot="#FFFFFF",
    ),
    "terang": dict(
        bg="#FFFFFF", fg="#1F2328", merah="#CF222E", judul_bar="#F0F3F6",
        garis="#D0D7DE", panel="#F6F8FA", no_baris="#8C959F",
        komentar="#0A7B34", tag="#8250DF", blade="#953800", sorot="#1F2328",
    ),
}


# --------------------------------------------------------------------------- #
# Bagian 1 — terminal
# --------------------------------------------------------------------------- #
def _font(path, size):
    return ImageFont.truetype(path, size * SKALA)


def render_terminal(judul_tab: str, blok: list, tema: str = "gelap") -> Image.Image:
    """blok = [(prompt, perintah, keluaran)] — keluaran sudah berupa teks nyata."""
    t = TEMA[tema]
    f_kode = _font(FONT_KODE, 11)
    f_tab = _font(FONT_UI, 10)
    f_err = _font(FONT_KODE, 11)

    baris = []
    for prompt, perintah, kel in blok:
        baris.append((prompt + ">" + perintah, t["fg"]))
        if kel.strip("\n"):
            for l in kel.rstrip("\n").split("\n"):
                warna = t["merah"] if l.startswith("Fatal error") else t["fg"]
                baris.append((l, warna))
        baris.append(("", t["fg"]))          # baris kosong antar perintah
    if baris and baris[-1][0] == "":
        baris.pop()

    # bungkus baris yang terlalu panjang (path absolut bisa sangat panjang)
    terbungkus = []
    for teks, warna in baris:
        if len(teks) <= 96:
            terbungkus.append((teks, warna))
            continue
        for i, potong in enumerate(textwrap.wrap(teks, 96) or [""]):
            terbungkus.append((potong, warna if i == 0 else FG))

    sk = _font(FONT_KODE, 11)
    lebar_teks = max([sk.getlength(t) for t, _ in terbungkus] + [sk.getlength(judul_tab)])
    pad = 14 * SKALA
    tinggi_baris = int(11 * SKALA * 1.55)
    tinggi_tab = 34 * SKALA

    W = int(lebar_teks + pad * 2)
    H = tinggi_tab + pad + tinggi_baris * len(terbungkus) + pad

    img = Image.new("RGB", (W, H), t["bg"])
    d = ImageDraw.Draw(img)

    # bilah judul (tab Windows Terminal)
    d.rectangle([0, 0, W, tinggi_tab], fill=t["judul_bar"])
    d.line([0, tinggi_tab, W, tinggi_tab], fill=t["garis"], width=SKALA)
    d.text((pad, tinggi_tab // 2), judul_tab, font=f_tab, fill=t["fg"], anchor="lm")
    d.ellipse([W - pad - 12 * SKALA, tinggi_tab // 2 - 6 * SKALA,
               W - pad, tinggi_tab // 2 + 6 * SKALA], fill="#C50F1F")

    y = tinggi_tab + pad
    for teks, warna in terbungkus:
        if teks:
            d.text((pad, y), teks, font=f_err, fill=warna)
        y += tinggi_baris
    return img


def jalankan(perintah: list, cwd: str, timeout: int = 120) -> str:
    """Jalankan perintah dan kembalikan stdout+stderr apa adanya.

    Diberi batas waktu supaya pembuatan gambar tidak pernah menggantung
    (pernah terjadi pada mesin ini setelah rangkaian cmd/php sebelumnya).
    """
    try:
        p = subprocess.run(perintah, cwd=cwd, capture_output=True, text=True,
                           timeout=timeout)
        return (p.stdout + p.stderr)
    except subprocess.TimeoutExpired as e:
        kel = (e.stdout or "") + (e.stderr or "")
        if isinstance(kel, bytes):
            kel = kel.decode("utf-8", "replace")
        return kel + f"\n[perintah dihentikan setelah {timeout} detik]"


# --------------------------------------------------------------------------- #
# Bagian 2 — diagram alur
# --------------------------------------------------------------------------- #
def kotak(d, x, y, w, h, teks, isi_bg, isi_border, warna_teks="#FFFFFF", font=None):
    d.rounded_rectangle([x, y, x + w, y + h], radius=8 * SKALA,
                        fill=isi_bg, outline=isi_border, width=2 * SKALA)
    d.multiline_text((x + w / 2, y + h / 2), teks, font=font, fill=warna_teks,
                     anchor="mm", align="center")


def panah(d, x1, y1, x2, y2, warna="#9CDCFE", label=None, font=None, atas=False):
    d.line([x1, y1, x2, y2], fill=warna, width=2 * SKALA)
    # ujung panah
    if x2 != x1:                                     # horizontal
        arah = 1 if x2 > x1 else -1
        d.polygon([(x2, y2), (x2 - arah * 9 * SKALA, y2 - 5 * SKALA),
                   (x2 - arah * 9 * SKALA, y2 + 5 * SKALA)], fill=warna)
    else:                                            # vertikal
        arah = 1 if y2 > y1 else -1
        d.polygon([(x2, y2), (x2 - 5 * SKALA, y2 - arah * 9 * SKALA),
                   (x2 + 5 * SKALA, y2 - arah * 9 * SKALA)], fill=warna)
    if label:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        kw = dict(font=font, fill="#DCDCAA", anchor="mm",
                  stroke_width=3 * SKALA, stroke_fill="#1E1E1E")
        d.text((mx, my - 9 * SKALA), label, **kw)


def render_mvc() -> Image.Image:
    """Diagram alur MVC: tata letak vertikal bertingkat.

    Setiap panah menempati lajur-x sendiri (turun di lajur 310, naik di lajur 500),
    sehingga tidak ada segmen yang bertumpuk maupun garis yang bersilangan.
    """
    f = _font(FONT_UI, 10)
    f_s = _font(FONT_UI, 9)
    f_t = _font(FONT_UI_B, 14)

    W, H = 810, 600
    img = Image.new("RGB", (W * SKALA, H * SKALA), VS_BG)
    d = ImageDraw.Draw(img)

    def S(v):
        return v * SKALA

    d.text((S(W / 2), S(28)), "Alur Data Arsitektur MVC", font=f_t, fill="#FFFFFF",
           anchor="mm")

    bx, bw, bh = 380, 260, 56                       # kolom utama
    baris = {"pengguna": 70, "controller": 190, "model": 310, "basisdata": 430}
    vx, vw, vh = 680, 190, 56                       # kotak View di kanan

    def bawah(nama):
        return baris[nama] + bh

    def tengah(nama):
        return baris[nama] + bh / 2

    kotak(d, S(bx - bw / 2), S(baris["pengguna"]), S(bw), S(bh),
          "Pengguna (Peramban)", "#0E639C", "#1177BB", font=f)
    kotak(d, S(bx - bw / 2), S(baris["controller"]), S(bw), S(bh),
          "Controller", "#3A3D41", "#4EC9B0", font=f)
    kotak(d, S(bx - bw / 2), S(baris["model"]), S(bw), S(bh),
          "Model", "#3A3D41", "#DCDCAA", font=f)
    kotak(d, S(bx - bw / 2), S(baris["basisdata"]), S(bw), S(bh),
          "Basis Data (MySQL)", "#0E639C", "#1177BB", font=f)
    kotak(d, S(vx - vw / 2), S(baris["controller"]), S(vw), S(vh),
          "View (HTML)", "#3A3D41", "#C586C0", font=f)

    biru, kuning, ungu = "#4FC1FF", "#DCDCAA", "#C586C0"
    tau = dict(font=f_s, stroke_width=3 * SKALA, stroke_fill="#1E1E1E")

    # --- lajur turun (x = 310): request, panggil method, query ---
    x_turun = 310
    for nama_asal, nama_tujuan, label, warna in (
        ("pengguna", "controller", "1. request", biru),
        ("controller", "model", "2. panggil method", biru),
        ("model", "basisdata", "3. query", biru),
    ):
        y1, y2 = bawah(nama_asal), baris[nama_tujuan]
        d.line([S(x_turun), S(y1), S(x_turun), S(y2 - 9)], fill=warna, width=2 * SKALA)
        d.polygon([(S(x_turun), S(y2)), (S(x_turun - 5), S(y2 - 10)),
                   (S(x_turun + 5), S(y2 - 10))], fill=warna)
        d.text((S(x_turun - 10), S((y1 + y2) / 2)), label, fill=warna, anchor="rm", **tau)

    # --- lajur naik (x = 500): hasil query, kirim data ---
    x_naik = 500
    for nama_asal, nama_tujuan, label, warna in (
        ("basisdata", "model", "4. hasil query", kuning),
        ("model", "controller", "5. kirim data", kuning),
    ):
        y1, y2 = baris[nama_asal], bawah(nama_tujuan)
        d.line([S(x_naik), S(y1), S(x_naik), S(y2 + 10)], fill=warna, width=2 * SKALA)
        d.polygon([(S(x_naik), S(y2)), (S(x_naik - 5), S(y2 + 10)),
                   (S(x_naik + 5), S(y2 + 10))], fill=warna)
        d.text((S(x_naik + 10), S((y1 + y2) / 2)), label, fill=warna, anchor="lm", **tau)

    # --- 6. Controller -> View (mendatar, lajur y sendiri) ---
    y6 = tengah("controller")
    d.line([S(bx + bw / 2), S(y6), S(vx - vw / 2 - 9), S(y6)], fill=ungu, width=2 * SKALA)
    d.polygon([(S(vx - vw / 2), S(y6)), (S(vx - vw / 2 - 10), S(y6 - 5)),
               (S(vx - vw / 2 - 10), S(y6 + 5))], fill=ungu)
    d.text((S((bx + bw / 2 + vx - vw / 2) / 2), S(y6 - 22)), "6. render view",
           fill=ungu, anchor="mm", **tau)

    # --- 7. View -> Pengguna: naik dari sisi KANAN View, lalu mendatar masuk
    #        ke sisi KANAN kotak Pengguna pada ketinggian yang sama. ---
    y7 = tengah("pengguna")
    d.line([S(vx + vw / 2), S(baris["controller"]), S(vx + vw / 2), S(y7)],
           fill=biru, width=2 * SKALA)
    d.line([S(vx + vw / 2), S(y7), S(bx + bw / 2 + 10), S(y7)], fill=biru,
           width=2 * SKALA)
    d.polygon([(S(bx + bw / 2), S(y7)), (S(bx + bw / 2 + 10), S(y7 - 5)),
               (S(bx + bw / 2 + 10), S(y7 + 5))], fill=biru)
    d.text((S((vx + vw / 2 + bx + bw / 2) / 2), S(y7 - 16)), "7. response HTML",
           fill=biru, anchor="mm", **tau)

    # --- keterangan ---
    yk = baris["basisdata"] + bh + 40
    d.text((S(60), S(yk)),
           "Controller tidak tahu bagaimana data ditampilkan; View tidak tahu dari",
           font=f_s, fill="#C8C8C8")
    d.text((S(60), S(yk + 18)),
           "mana data berasal. Pemisahan tanggung jawab inilah yang disebut",
           font=f_s, fill="#C8C8C8")
    d.text((S(60), S(yk + 36)), "Separation of Concerns.", font=f_s, fill="#C8C8C8")
    return img


def render_routing() -> Image.Image:
    f = _font(FONT_UI, 10)
    f_s = _font(FONT_UI, 10)
    f_m = _font(FONT_KODE, 9)
    f_t = _font(FONT_UI_B, 14)

    W, H = 1240, 420
    img = Image.new("RGB", (W * SKALA, H * SKALA), VS_BG)
    d = ImageDraw.Draw(img)

    def S(v):
        return v * SKALA

    d.text((S(W / 2), S(30)), "Alur Request pada Routing (Front Controller)", font=f_t,
           fill="#FFFFFF", anchor="mm")

    # --- baris 1: empat kotak seragam ---
    kw, kh, gap, mg = 252, 76, 50, 40
    y1 = 84
    isi = [
        ("Peramban\nGET /barang/detail/5", "#0E639C", "#1177BB"),
        ("public/index.php\n(Front Controller)", "#3A3D41", "#4EC9B0"),
        ("Router\n(pisah segmen URL)", "#3A3D41", "#DCDCAA"),
        ("BarangController->detail('5')", "#3A3D41", "#C586C0"),
    ]
    for i, (teks, bg, br) in enumerate(isi):
        x = mg + i * (kw + gap)
        kotak(d, S(x), S(y1), S(kw), S(kh), teks, bg, br, font=f)
        if i < 3:
            xa = x + kw
            d.line([S(xa), S(y1 + kh / 2), S(xa + gap - 10), S(y1 + kh / 2)],
                   fill="#4FC1FF", width=3 * SKALA)
            d.polygon([(S(xa + gap - 2), S(y1 + kh / 2)),
                       (S(xa + gap - 14), S(y1 + kh / 2 - 6)),
                       (S(xa + gap - 14), S(y1 + kh / 2 + 6))], fill="#4FC1FF")

    # --- baris 2: hasil pemisahan segmen (teks kode rata kiri) ---
    y2 = 236
    d.text((S(mg), S(y2 - 20)), "Hasil pemisahan segmen URL ($_SERVER['REQUEST_URI']):",
           font=f_s, fill="#C8C8C8", anchor="lm")

    kw2, kh2, gap2 = 366, 62, 30
    kode = [
        ("$controller = 'barang'", "'barang'"),
        ("$method     = 'detail'", "'detail'"),
        ("$parameter  = ['5']", "['5']"),
    ]
    for i, (l1, l2) in enumerate(kode):
        x = mg + i * (kw2 + gap2)
        kotak(d, S(x), S(y2), S(kw2), S(kh2), "", "#252526", "#3A96DD")
        d.text((S(x + 14), S(y2 + 20)), l1, font=f_m, fill="#9CDCFE", anchor="lm")
        d.text((S(x + 14), S(y2 + 42)), "-> " + l2, font=f_m, fill="#808080", anchor="lm")

    # --- keterangan ---
    d.text((S(mg), S(H - 46)),
           "Alamat tanpa berkas fisik (login.php, barang.php) — seluruh permintaan lewat",
           font=f_s, fill="#C8C8C8")
    d.text((S(mg), S(H - 26)),
           "satu pintu masuk, sehingga routing, sesi, dan keamanan terpusat.",
           font=f_s, fill="#C8C8C8")
    return img


# --------------------------------------------------------------------------- #
# Bagian 3 — panel struktur direktori (gaya VS Code)
# --------------------------------------------------------------------------- #
def render_tree(daftar: list, judul_panel: str = "EXPLORER",
                lebar: int = 640, judul: str = "") -> Image.Image:
    """daftar = list of (kedalaman, nama, jenis)  jenis: 'folder'|'file'"""
    f = _font(FONT_KODE, 10)
    f_ui = _font(FONT_UI, 9)
    f_b = _font(FONT_UI_B, 11)

    tinggi_baris = int(10 * SKALA * 1.7)
    W = lebar * SKALA
    H = int(60 * SKALA + tinggi_baris * len(daftar) + 30 * SKALA)

    img = Image.new("RGB", (W, H), VS_BG)
    d = ImageDraw.Draw(img)

    # panel explorer
    d.rectangle([0, 0, W, H], fill=VS_BG)
    d.rectangle([0, 0, W, 30 * SKALA], fill=VS_PANEL)
    d.text((12 * SKALA, 15 * SKALA), judul_panel, font=f_ui, fill=VS_MUTED, anchor="lm")
    d.text((12 * SKALA, 48 * SKALA), judul.upper(), font=f_b, fill=VS_FG, anchor="lm")

    y = 76 * SKALA
    for dalam, nama, jenis in daftar:
        x = (20 + dalam * 14) * SKALA
        if jenis == "folder":
            d.polygon([(x, y + 6 * SKALA), (x + 7 * SKALA, y + 6 * SKALA),
                       (x + 10 * SKALA, y + 9 * SKALA), (x + 20 * SKALA, y + 9 * SKALA),
                       (x + 20 * SKALA, y + 20 * SKALA), (x, y + 20 * SKALA)],
                      fill=VS_FOLDER)
            d.text((x + 28 * SKALA, y + 13 * SKALA), nama, font=f, fill=VS_FG, anchor="lm")
        else:
            d.text((x + 6 * SKALA, y + 13 * SKALA), nama, font=f, fill=VS_FG, anchor="lm")
        y += tinggi_baris
    return img


def render_kode(judul: str, kode: str, sub_label: str = "EDITOR",
                tema: str = "gelap", ukuran: int = 10,
                mulai: int = 1, catatan: str = "") -> Image.Image:
    """Panel kode bergaya tab editor: nama berkas, nomor baris, komentar hijau.

    `ukuran`: ukuran font kode dalam pt (dikali SKALA).
    `mulai` : nomor baris pertama; dipakai supaya potongan kedua tetap
              melanjutkan penomoran berkas aslinya (44, 45, ...) dan tidak
              kembali ke 1.
    `catatan`: teks kecil di kaki panel, mis. "… bersambung ke Gambar 4.5b".
    """
    t = TEMA[tema]
    f = _font(FONT_KODE, ukuran)
    f_ui = _font(FONT_UI, 9)
    f_tab = _font(FONT_UI_B, 11)

    baris = kode.rstrip("\n").split("\n")
    n_digit = max(2, len(str(mulai + len(baris) - 1)))
    pad = 16 * SKALA
    tinggi_baris = int(ukuran * SKALA * 1.35)
    lebar_no = int((n_digit + 1) * 7 * SKALA)

    lebar_teks = max(f.getlength(b) for b in baris) if baris else 0
    W = int(lebar_no + lebar_teks + pad * 2)
    H = int(30 * SKALA + 52 * SKALA + tinggi_baris * len(baris) + 20 * SKALA)

    img = Image.new("RGB", (W, H), t["bg"])
    d = ImageDraw.Draw(img)

    # bilah judul editor
    d.rectangle([0, 0, W, 30 * SKALA], fill=t["panel"])
    d.text((12 * SKALA, 15 * SKALA), sub_label, font=f_ui, fill=t["no_baris"], anchor="lm")
    # nama berkas yang sedang dibuka
    d.text((pad, 46 * SKALA), judul, font=f_tab, fill=t["fg"], anchor="lm")
    d.line([0, 62 * SKALA, W, 62 * SKALA], fill=t["garis"], width=SKALA)

    y = 74 * SKALA
    for i, b in enumerate(baris, mulai):
        d.text((lebar_no - 8 * SKALA, y + tinggi_baris / 2), str(i), font=f,
               fill=t["no_baris"], anchor="rm")
        isi = b.strip()
        warna = t["fg"]
        if isi.startswith(("//", "#", "<!--", "/*", "*")):
            warna = t["komentar"]                  # komentar
        elif isi.startswith("<?php") or isi == "?>":
            warna = t["tag"]
        elif isi.startswith("@") or isi.startswith("{{"):
            warna = t["blade"]                     # direktif Blade
        d.text((lebar_no, y + tinggi_baris / 2), b, font=f, fill=warna, anchor="lm")
        y += tinggi_baris

    if catatan:
        d.text((pad, H - 12 * SKALA), catatan, font=f_ui, fill=t["no_baris"], anchor="lm")
    return img


# Perbandingan tinggi:lebar area gambar pada halaman (16,59 x 20,5 cm). Dipakai
# untuk memutuskan berapa baris kode yang muat dalam satu gambar.
RASIO_HALAMAN = 20.5 / 16.59
LEBAR_KARAKTER = 0.55               # lebar satu karakter Consolas per px font


def maks_baris(makschar: int, ukuran: int = 10, n_digit: int = 2) -> int:
    """Berapa baris kode yang masih muat bila gambarnya selebar area teks."""
    tb = int(ukuran * SKALA * 1.35)
    W = ((n_digit + 1) * 7 + makschar * LEBAR_KARAKTER * ukuran + 32) * SKALA
    return max(1, int((RASIO_HALAMAN * W - 102 * SKALA) / tb))


def simpan(img: Image.Image, path: str, target_cm: float = 15.5) -> str:
    """Simpan PNG dengan DPI disetel supaya lebarnya ~target_cm saat masuk Word."""
    dpi = img.width / (target_cm / 2.54)
    img.save(path, dpi=(dpi, dpi))
    return path


if __name__ == "__main__":
    print("Modul ini dipanggil oleh buat-gambar-terminal.py / buat-gambar-diagram.py")