#!/usr/bin/env python3
"""
konversi-modul-pabw.py
======================
Ubah BERKAS SUMBER modul (teks polos dengan banner '====', penanda
<!--KUNCI--> ... <!--/KUNCI-->, tanpa pagar kode) menjadi:

  Markdown terstruktur + .docx siap serah.

Sejak Modul 2 (keputusan user 2026-09-26) keluaran default HANYA naskah
PRAKTIKAN (tanpa kunci); --asprak "<folder>" dipakai hanya bila masih perlu.
Tata letak mengikuti Modul 1 final: caption gambar rata tengah Calibri Italic
9 pt DI BAWAH gambar, halaman Letter, tanpa nomor halaman, tanpa DAFTAR GAMBAR.

Pemakaian:
  python konversi-modul-pabw.py "<berkas sumber.md>" --judul "Modul 02 - ..."

Butuh: pandoc (untuk docx) dan python-docx (untuk pemolesan gaya).
"""

import argparse
import os
import re
import shutil
import subprocess
import sys

# --------------------------------------------------------------------------- #
# 1. POLA DETEKSI
# --------------------------------------------------------------------------- #
BANNER = re.compile(r"^(=+|-+)\s*$")
HEADNUM = re.compile(r"^(\d+(?:\.\d+)*)\s{1,3}(\S.*)$")
TREE = re.compile(r"[├└│]")
HEAD_TUGAS = re.compile(r"^(Tugas \d+|Soal \d+)\s+\u2014\s+")   # "Tugas 1 — ..."

START = [
    r"^<\?php\b", r"^<\?apache\b", r"^<\?sql\b", r"^<!DOCTYPE", r"^<html", r"^<head", r"^<body",
    r"^<h[1-6]>", r"^<table", r"^<form", r"^<div", r"^<nav", r"^<a href", r"^<ul",
    r"^<li", r"^</", r"^<!-- File:", r"^# File:",
    r"^CREATE (DATABASE|TABLE)", r"^INSERT INTO", r"^USE \w", r"^SELECT ",
    r"^UPDATE \w", r"^DELETE FROM", r"^Options -MultiViews", r"^RewriteEngine On",
    r"^body \{", r"^php -S",
]
START_PAT = re.compile("|".join(START))

KATA_KUNCI = {
    "CREATE", "INSERT", "USE", "SELECT", "UPDATE", "DELETE", "ALTER", "DROP",
    "PRIMARY", "CONSTRAINT", "UNIQUE", "FOREIGN", "CHARACTER", "TABLE", "DATABASE",
    "Options", "RewriteEngine", "RewriteCond", "RewriteRule", "body", "class",
    "abstract", "function", "public", "private", "protected", "namespace", "echo",
    "return", "require", "require_once", "include", "interface", "trait", "const",
    "html", "head",
}
PROSE_END = re.compile(
    r"^\s*(Penjelasan|Penilaian|Catatan|Tips|Perhatian|Peringatan|Kesimpulan|Tabel|"
    r"Praktik|Yang harus|Dua keputusan|Poin penilaian|Antisipasi|Estimasi|"
    r"Soal \d|Tugas \d|Output|Jawaban)"
)
KODE_P = (";", "{", "}", "<", ">", "$", "(", ")", "[", "]", "'", '"', "=", "|", "`")
MARKER = ("<!--KUNCI-->", "<!--/KUNCI-->")
# Pagar kode: boleh berlatar bahasa (```json) sehingga tidak boleh dicocokkan
# secara persis "```" saja -- pencocokan kaku pernah membuat paritas pagar salah.
PAGAR_RE = re.compile(r"^\s*```")
# Baris yang selalu MENGAKHIRI blok kode dan tidak boleh ikut tersedot ke dalamnya:
# placeholder gambar, baris caption gambar, dan pagar kode eksplisit.
STOP_KODE = re.compile(r"^(\[GAMBAR\s|Gambar\s+\d+\.\d+\s)")


def prosa(l: str) -> bool:
    s = l.strip()
    if not s or s.startswith(("//", "#", "*", "/*", "<!--")):
        return False
    if any(c in s for c in KODE_P) or "->" in s or "=>" in s or "::" in s:
        return False
    if "  " in s or len(s.split()) < 8:
        return False
    return len(s) >= 42 and s[-1] in ".:,"


def akhir_kode(l: str) -> bool:
    s = l.strip()
    if not s:
        return False
    if any(m in l for m in MARKER):          # penanda kunci selalu mengakhiri kode
        return True
    if BANNER.match(l) or HEADNUM.match(s) or PROSE_END.match(s):
        return True
    if s.startswith(("- ", "* ", "\u2022 ")) or re.match(r"^\([a-e]\) ", s):
        return True
    if re.match(r"^\d+\. [A-Z]", s):
        return True
    if prosa(l):
        return True
    if (
        l[:1] not in (" ", "\t")
        and s[:1].isupper()
        and " " in s
        and not any(c in s for c in KODE_P)
        and "->" not in s
        and "=>" not in s
        and s.split()[0] not in KATA_KUNCI
    ):
        return True
    return False


def indeks_heading(lines):
    """Indeks baris yang merupakan JUDUL. Baris seperti ini tidak boleh ikut
    masuk ke dalam blok kode (mis. komentar '# ...' pada .htaccess tidak
    dianggap judul karena tidak terdaftar di sini)."""
    hs, i = set(), 0
    while i < len(lines):
        if (
            BANNER.match(lines[i])
            and i + 2 < len(lines)
            and lines[i + 2].strip()
            and BANNER.match(lines[i + 2])
        ):
            hs.update((i, i + 1, i + 2))
            i += 3
            continue
        s = lines[i].strip()
        m = HEADNUM.match(s)
        if re.match(r"^MODUL \d+\s+\u2014", s):
            hs.add(i)
        elif m and len(m.group(1).split(".")) >= 4 and lines[i][:1] != " ":
            hs.add(i)
        elif HEAD_TUGAS.match(s):
            hs.add(i)
        i += 1
    return hs


# --------------------------------------------------------------------------- #
# 2. TRANSFORMASI SUMBER -> MARKDOWN
# --------------------------------------------------------------------------- #
def ke_markdown(teks: str) -> str:
    lines = teks.split("\n")
    HEAD_SET = indeks_heading(lines)
    out, i, pagar_sumber = [], 0, False
    while i < len(lines):
        l = lines[i]

        # --- pagar kode eksplisit dari berkas sumber: diteruskan apa adanya,
        #     di dalamnya tidak ada deteksi judul maupun blok kode lagi
        if PAGAR_RE.match(l):
            pagar_sumber = not pagar_sumber
            out.append(l)
            i += 1
            continue
        if pagar_sumber:
            out.append(l)
            i += 1
            continue

        # --- judul dari banner: === / judul / ===
        if (
            BANNER.match(l)
            and i + 2 < len(lines)
            and lines[i + 2].strip()
            and BANNER.match(lines[i + 2])
        ):
            judul = lines[i + 1].strip()
            if not judul:                      # banner nyasar === / (kosong) / === :
                i += 1                         # buang satu baris saja, biarkan
                continue                       # banner berikutnya jadi judul
            i += 3
            m = HEADNUM.match(judul)
            if re.match(r"^(MODUL|DAFTAR GAMBAR|CATATAN ASISTEN|KUNCI JAWABAN)", judul):
                lvl = 1 if judul.startswith("MODUL") else 2
            elif m:
                lvl = min(m.group(1).count(".") + 1, 4)
            else:
                lvl = 2
            out.append("#" * lvl + " " + judul)
            continue

        if BANNER.match(l):
            i += 1
            continue

        # --- judul bernomor dalam (1.4.1.1) atau "Tugas N —" / "Soal N —"
        if i in HEAD_SET:
            s = l.strip()
            if re.match(r"^MODUL \d+\s+\u2014", s):
                out.append("# " + s)
                i += 1
                continue
            if HEAD_TUGAS.match(s) or len(HEADNUM.match(s).group(1).split(".")) >= 4:
                out.append("#### " + s)
                i += 1
                continue

        # --- blok kode
        if START_PAT.match(l.strip()) or (l.startswith("  ") and TREE.search(l)):
            blok = []
            while i < len(lines):
                if i in HEAD_SET:
                    break
                cur = lines[i]
                if any(mk in cur for mk in MARKER):
                    break
                if STOP_KODE.match(cur.strip()) or PAGAR_RE.match(cur):
                    break
                if cur.strip() == "":
                    nxt = lines[i + 1] if i + 1 < len(lines) else ""
                    if (
                        nxt.strip() == ""
                        or (i + 1) in HEAD_SET
                        or akhir_kode(nxt)
                        or BANNER.match(nxt)
                        or STOP_KODE.match(nxt.strip())
                        or PAGAR_RE.match(nxt)
                    ):
                        break
                    blok.append("")
                    i += 1
                    continue
                if akhir_kode(cur):
                    break
                blok.append(cur)
                i += 1
            while blok and blok[-1].strip() == "":
                blok.pop()
            if not blok:
                # Baris ini cocok dengan pola AWAL blok kode, tetapi juga langsung
                # memenuhi pola AKHIR blok (mis. baris lanjutan placeholder
                # [GAMBAR ...] yang diawali kata kunci "CREATE TABLE"). Keluarkan
                # sebagai teks biasa. Tanpa cabang ini i tidak pernah maju,
                # sehingga konversi berputar tanpa henti dan menggantung.
                out.append(escape_nomor_bagian(l, lines, i))
                i += 1
                continue
            out.extend(["```"] + blok + ["```"])
            continue

        out.append(escape_nomor_bagian(l, lines, i))
        i += 1
    return "\n".join(out)


def lebar_kolom(sel, total):
    """Bagi lebar tabel (twip) ke tiap kolom sesuai kebutuhan isinya.

    Tiap kolom lebih dulu mendapat 2 cm, sisanya dibagi sesuai panjang isi
    terpanjang. Tanpa ini pandoc membagi rata sehingga "GET web" terpotong
    menjadi dua baris, dan pembagian murni menurut panjang isi pernah membuat
    kolom "Jenis Rute" hanya 1,2 cm karena sel terpanjangnya cuma 10 huruf.
    """
    n = len(sel[0])
    bobot = [max((len(r[i]) if i < len(r) else 0) for r in sel) for i in range(n)]
    minimum = 1134                                    # 2 cm
    if minimum * n >= total:                          # kolom banyak: bagi rata
        dasar = total // n
        return [dasar] * (n - 1) + [total - dasar * (n - 1)]
    sisa = total - minimum * n
    total_bobot = sum(bobot) or 1
    lebar = [minimum + int(sisa * b / total_bobot) for b in bobot]
    lebar[-1] += total - sum(lebar)
    return lebar


def rapikan_tabel(teks: str) -> str:
    """Ubah tabel teks 'A | B' yang diikuti baris pemisah '---+---' menjadi
    tabel Markdown. Tidak menyentuh isi blok kode."""
    lines = teks.split("\n")
    out, i, dalam_kode = [], 0, False
    while i < len(lines):
        l = lines[i]
        if PAGAR_RE.match(l):
            dalam_kode = not dalam_kode
            out.append(l)
            i += 1
            continue
        if not dalam_kode:
            pemisah = lines[i + 1] if i + 1 < len(lines) else ""
            if (
                l.count("|") >= 2
                and re.fullmatch(r"[\s\-+|]+", pemisah)
                and "+" in pemisah
            ):
                baris = [l.strip()]
                j = i + 2
                while j < len(lines) and lines[j].strip() and "|" in lines[j]:
                    baris.append(lines[j].strip())
                    j += 1
                sel = [[c.strip() for c in b.strip("|").split("|")] for b in baris]
                lebar = len(sel[0])
                out.append("| " + " | ".join(sel[0]) + " |")
                out.append("|" + "|".join(["---"] * lebar) + "|")
                for r in sel[1:]:
                    r = (r + [""] * lebar)[:lebar]
                    out.append("| " + " | ".join(r) + " |")
                i = j
                continue
        out.append(escape_nomor_bagian(l, lines, i))
        i += 1
    return "\n".join(out)


def buang_blok_kode_kosong(md: str) -> str:
    """Hapus pasangan pagar ```...``` yang isinya tinggal kosong.
    Fence-aware: pagar blok yang berisi kode tidak pernah dipasangkan silang."""
    lines = md.split("\n")
    out, i = [], 0
    while i < len(lines):
        if PAGAR_RE.match(lines[i]):
            j, isi = i + 1, []
            while j < len(lines) and not PAGAR_RE.match(lines[j]):
                isi.append(lines[j])
                j += 1
            if j < len(lines):                       # ketemu pagar penutup
                if any(x.strip() for x in isi):
                    out.append("```")
                    out.extend(isi)
                    out.append("```")
                i = j + 1
                continue
        out.append(lines[i])
        i += 1
    return "\n".join(out)


def escape_nomor_bagian(baris: str, lines=None, i=None) -> str:
    """Judul bagian bernomor ditulis sebagai TEKS BIASA, bukan butir daftar.

    Bila "1. Memahami Konsep MVC" / "1.1 Konsep dasar MVC" dibiarkan, pandoc
    mengubahnya menjadi butir daftar bernomor; Word lalu meneruskan hitungan
    dari daftar sebelumnya (pernah tampil "6. Pengenalan Laravel Tinker (REPL)"
    padahal seharusnya "2.") dan teks isi ikut tertelan ke dalam butir itu.
    Titiknya di-escape supaya nomor tercetak apa adanya dan setiap sub-bab
    mulai dari angka 1 lagi."""
    m = re.match(r"^(\d+(?:\.\d+){1,})\.?(\s+)(\S.*)$", baris)
    if m:                                     # bertingkat: 1.1 / 2.3 / 4.2
        return m.group(1).replace(".", "\\.", 1) + m.group(2) + m.group(3)
    # Nomor tunggal ("2. Pengenalan Laravel Tinker (REPL)") di-escape HANYA bila
    # berdiri sendiri sebagai paragraf (baris kosong di atas dan di bawahnya).
    # Alasannya: tanpa escape, pandoc menyambungnya ke daftar sebelumnya sehingga
    # Word menampilkan "6." padahal naskah menulis "2.". Butir daftar tidak pernah
    # berdiri sendiri, jadi ia tetap menjadi daftar bernomor Word seperti biasa.
    m = re.match(r"^(\d+)\.(\s+)(\S.*)$", baris)
    if m and lines is not None and i is not None:
        sendiri = ((i == 0 or not lines[i - 1].strip())
                   and (i + 1 >= len(lines) or not lines[i + 1].strip()))
        teks = m.group(3)
        if sendiri and "." not in teks and len(teks) <= 90:
            return m.group(1) + "\\." + m.group(2) + teks
    return baris


def judul_bagian(baris: str) -> bool:
    """True bila baris berperan sebagai judul bagian: "1. X", "1.1 X", "(a) X".

    Membandingkan versi tanpa escape (\\. -> .) karena pemisahan ini berjalan
    SETELAH escape_nomor_bagian, sehingga judul sudah berbentuk "1\\. Memahami"."""
    s = baris.strip()
    polos = s.replace("\\.", ".")
    # HANYA pola yang pasti judul: nomor bertingkat (1.1 / 2.3) dan huruf "(a) X".
    # Nomor tunggal ("1. Memahami Konsep MVC") TIDAK ditebak dari panjang/koma teks
    # karena butir daftar yang terpotong baris tampak serupa -- pernah membuat
    # kalimat terbelah. Untuk yang tunggal, berkas sumber wajib sudah memberi
    # baris kosong di atas dan di bawahnya (lihat skill: "penulisan berkas sumber").
    if re.match(r"^\d+\.\d+\s+\S", polos):
        return True
    m = re.match(r"^\([a-z]\)\s+(\S.*)$", s)
    return bool(m) and "." not in m.group(1) and len(m.group(1)) <= 90


def pisah_judul_bagian(md: str) -> str:
    """Beri baris kosong di atas dan di bawah setiap judul bagian.

    Materi Praklabs berupa teks hasil salin PDF yang dipotong per baris keras,
    sehingga judul menempel tanpa baris kosong. Tanpa pemisahan ini pandoc
    menggabungkannya dengan isi menjadi satu paragraf, misalnya
    "1. Memahami Konsep MVC 1.1 Konsep dasar MVC Model-View-Controller (MVC)
    adalah pola arsitektur ..." atau
    "(a) Refleksi Arsitektur MVC pada Modul 1 Pada Modul 1 kita membangun ..."."""
    lines = md.split("\n")
    out, dalam_kode, i = [], False, 0
    while i < len(lines):
        l = lines[i]
        if PAGAR_RE.match(l):
            dalam_kode = not dalam_kode
            out.append(l)
            i += 1
            continue
        if not dalam_kode and judul_bagian(l):
            if out and out[-1].strip():
                out.append("")
            out.append(l)
            if i + 1 < len(lines) and lines[i + 1].strip():
                out.append("")
            i += 1
            continue
        out.append(l)
        i += 1
    return "\n".join(out)


def escape_sudut(md: str) -> str:
    """Escape < dan > di PROSA menjadi \\< dan \\> supaya tidak dimakan pandoc
    sebagai tag HTML mentah. Cacat nyata: format "KAT-<id> | <namaKategori>"
    tercetak "KAT- | " pada modul final praktikan. Blok kode berpagar dan
    rentang kode inline (di antara backtick) tidak disentuh."""
    out, dalam_kode = [], False
    for baris in md.split("\n"):
        if baris.strip().startswith("```"):
            dalam_kode = not dalam_kode
            out.append(baris)
            continue
        if dalam_kode:
            out.append(baris)
            continue
        potong = re.split(r"(`[^`]*`)", baris)
        for k in range(0, len(potong), 2):        # indeks genap = di luar backtick
            potong[k] = potong[k].replace("<", r"\<").replace(">", r"\>")
        out.append("".join(potong))
    return "\n".join(out)


TERLARANG = {
    "DAFTAR GAMBAR": re.compile(r"^\s*#*\s*DAFTAR GAMBAR", re.M),
    "catatan internal _gambar/": re.compile(r"tersedia seluruhnya|sudah tersisip"),
    "front matter": re.compile(
        r"^\s*#*\s*(LEMBAR PERNYATAAN|LEMBAR REVISI|DAFTAR PENYUSUN)", re.M),
}


def ke_asprak(md: str) -> str:
    for mk in MARKER:
        md = md.replace(mk + "\n", "").replace(mk, "")
    return md


def ke_praktikan(md: str) -> str:
    md = re.sub(r"[ \t]*<!--KUNCI-->.*?<!--/KUNCI-->[ \t]*\n?", "", md, flags=re.S)
    md = buang_blok_kode_kosong(md)
    md = re.sub(r"\n{4,}", "\n\n\n", md)
    return md


# --------------------------------------------------------------------------- #
# 3. DOCX: PANDOC + PEMOLESAN GAYA
# --------------------------------------------------------------------------- #
def cari_pandoc() -> str:
    for nama in ("pandoc", "pandoc.exe"):
        p = shutil.which(nama)
        if p:
            return p
    kandidat = os.path.expandvars(r"%LOCALAPPDATA%\Pandoc\pandoc.exe")
    if os.path.exists(kandidat):
        return kandidat
    raise SystemExit("pandoc tidak ditemukan. Pasang pandoc lalu coba lagi.")


# Reader pandoc untuk docx.
#   +implicit_figures : gambar yang berdiri sendiri dalam satu paragraf menjadi
#     Figure + paragraf caption bergaya ImageCaption -> caption tampil DI BAWAH
#     gambar (sesuai Modul 1 final).
#   -tex_math_dollars : tanda $ pada prosa (mis. "extract($data)") jangan
#     diperlakukan sebagai rumus matematika.
READER = "gfm+implicit_figures-tex_math_dollars"   # gfm: jangan tambah ekstensi markdown pandoc


def ke_docx(md_path: str, docx_path: str) -> None:
    """pandoc dijalankan dari folder naskah supaya jalur relatif gambar
    (../_gambar/Gambar_x_y.png) tetap ketemu dari folder kerja mana pun."""
    md_path = os.path.abspath(md_path)
    subprocess.run(
        [cari_pandoc(), os.path.basename(md_path), "-o", os.path.abspath(docx_path),
         "--from=" + READER, "--standalone"],
        cwd=os.path.dirname(md_path), check=True,
    )


def rapikan_penomoran(doc) -> int:
    """Cegah Word mengulang nomor daftar dari 1 di tengah daftar.

    Daftar bernomor buatan pandoc memakai satu definisi (abstractNum) bersama
    untuk semua daftar dan membawa lvlOverride/startOverride. Bila satu daftar
    melewati dua kali pindah halaman, Word memulai kembali dari 1 — pernah
    terjadi pada Tugas Pendahuluan Modul 03: soal 1–15, lalu jawabannya
    bernomor 1–7 lagi di halaman berikutnya, bukan 9–15. Perbaikannya: buang
    lvlOverride, lalu beri setiap daftar abstractNum sendiri dengan nsid unik,
    sehingga tiap daftar tetap mulai dari 1 tetapi menyambung antar halaman.

    Mengembalikan jumlah abstractNum baru yang dibuat.
    """
    import copy
    from docx.oxml.ns import qn

    try:
        root = doc.part.numbering_part.element
    except (NotImplementedError, KeyError, AttributeError):
        return 0                                     # dokumen tanpa daftar
    for num in root.findall(qn("w:num")):
        for lo in num.findall(qn("w:lvlOverride")):
            num.remove(lo)
    abstracts = {a.get(qn("w:abstractNumId")): a
                 for a in root.findall(qn("w:abstractNum"))}
    dipakai, dibuat = {}, 0
    for num in root.findall(qn("w:num")):
        ref = num.find(qn("w:abstractNumId"))
        lama = ref.get(qn("w:val"))
        if lama in dipakai:                          # sudah dipakai daftar lain
            baru = str(90000 + dibuat)
            klon = copy.deepcopy(abstracts[lama])
            klon.set(qn("w:abstractNumId"), baru)
            nsid = klon.find(qn("w:nsid"))           # nsid WAJIB unik, kalau
            if nsid is not None:                     # tidak Word menyatukan
                nsid.set(qn("w:val"), "%08X" % (0x1000000 + dibuat))
            abstracts[lama].addprevious(klon)
            abstracts[baru] = klon
            ref.set(qn("w:val"), baru)
            dibuat += 1
        dipakai.setdefault(lama, num.get(qn("w:numId")))
    return dibuat


def poles_docx(path: str) -> dict:
    """Samakan font, ukuran halaman, gaya kode, dan gaya caption gambar."""
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Cm, Inches, Pt, RGBColor, Twips

    doc = Document(path)
    info = {"gaya_kode": [], "tabel": len(doc.tables), "anak_sub_bab": 0}

    for sec in doc.sections:
        sec.left_margin = sec.right_margin = Cm(2.5)
        sec.top_margin = sec.bottom_margin = Cm(2.5)
        sec.page_width = Inches(8.5)      # Letter, sama dengan Modul 1 final
        sec.page_height = Inches(11)

    # Ukuran gambar: "muatkan ke dalam kotak area teks", bukan mematok tinggi.
    # Pandoc menyisipkan gambar dengan lebar tetap tanpa melihat tinggi, jadi
    # satu tangkapan layar 87 baris bisa jadi 42 cm dan menghabiskan dua halaman.
    # Mematok tinggi 12 cm memang membuatnya muat, tetapi lebar ikut menyusut
    # (pernah tinggal 7,5 cm untuk 100 karakter per baris) sehingga huruf kode
    # hanya ~3,5 pt dan tidak terbaca. Aturan di bawah memakai ruang sebesar
    # mungkin: lebar penuh area teks, lalu tinggi dibatasi 20,5 cm (tinggi area
    # teks 22,9 cm dikurangi ruang caption). Dengan begitu gambar selebar
    # mungkin dan hurufnya tetap besar.
    MAKS_TINGGI = Cm(16.5)
    lebar_teks = (doc.sections[0].page_width - doc.sections[0].left_margin
                  - doc.sections[0].right_margin)
    dikecilkan = []
    for sh in doc.inline_shapes:
        rasio = sh.height / sh.width if sh.width else 0
        lebar = min(lebar_teks, int(MAKS_TINGGI / rasio)) if rasio else lebar_teks
        tinggi = int(lebar * rasio)
        if int(sh.width) != int(lebar) or int(sh.height) != int(tinggi):
            dikecilkan.append(
                f"{round(sh.width / 360000, 1)}x{round(sh.height / 360000, 1)}"
                f"->{round(lebar / 360000, 1)}x{round(tinggi / 360000, 1)}")
            sh.width, sh.height = int(lebar), tinggi
    info["gambar_dikecilkan"] = dikecilkan

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    # Tabel: bagi lebar halaman proporsional terhadap isi (pandoc membagi rata,
    # sehingga "GET web" pernah terpotong jadi dua baris) dan cegah satu baris
    # terbelah ke halaman berikutnya. Baris judul tetap diulang tiap halaman.
    LEBAR_TABEL = 9072                               # 16 cm dalam twip
    for tabel in doc.tables:
        if tabel.rows:
            isi = [[c.text.strip() for c in baris.cells] for baris in tabel.rows]
            lebar = lebar_kolom(isi, LEBAR_TABEL)
            for kolom, w in enumerate(lebar):
                for baris in tabel.rows:
                    if kolom < len(baris.cells):
                        baris.cells[kolom].width = Twips(w)
            # Samakan lebar tabel dan kisi kolomnya, supaya Word tidak menghitung
            # ulang (tanpa ini lebar yang diset di sel bisa diabaikan).
            tblW = tabel._tbl.tblPr.find(qn("w:tblW"))
            if tblW is None:
                tblW = OxmlElement("w:tblW")
                tabel._tbl.tblPr.append(tblW)
            tblW.set(qn("w:type"), "dxa")
            tblW.set(qn("w:w"), str(LEBAR_TABEL))
            grid = tabel._tbl.find(qn("w:tblGrid"))
            if grid is not None:
                for gc, w in zip(grid.findall(qn("w:gridCol")), lebar):
                    gc.set(qn("w:w"), str(w))
            # Garis tabel. Gaya "Table" bawaan pandoc hanya memberi garis bawah
            # pada baris judul, sehingga tabel tampak seperti kolom teks lepas.
            if tabel._tbl.tblPr.find(qn("w:tblBorders")) is None:
                borders = OxmlElement("w:tblBorders")
                for sisi in ("top", "left", "bottom", "right",
                             "insideH", "insideV"):
                    e = OxmlElement("w:" + sisi)
                    e.set(qn("w:val"), "single")
                    e.set(qn("w:sz"), "4")
                    e.set(qn("w:space"), "0")
                    e.set(qn("w:color"), "auto")
                    borders.append(e)
                tabel._tbl.tblPr.append(borders)
        for baris in tabel.rows:
            trPr = baris._tr.get_or_add_trPr()
            if trPr.find(qn("w:cantSplit")) is None:
                trPr.append(OxmlElement("w:cantSplit"))
        for baris in tabel.rows[:1]:                 # judul diulang antar halaman
            trPr = baris._tr.get_or_add_trPr()
            if trPr.find(qn("w:tblHeader")) is None:
                trPr.append(OxmlElement("w:tblHeader"))

        # Seluruh tabel dipaksa utuh dalam satu halaman. cantSplit saja hanya
        # mencegah SATU BARIS terbelah; tabel tetap bisa pecah di antara baris,
        # sehingga baris judul dan sisa datanya berakhir di dua halaman.
        # keepNext pada semua paragraf sel membuat Word memperlakukan tabel
        # sebagai satu blok: bila tidak muat, seluruh tabel pindah ke halaman
        # berikutnya. Baris terakhir tidak diberi keepNext karena tidak ada
        # baris berikutnya yang perlu dipertahankan bersamanya.
        for baris in tabel.rows[:-1]:
            for sel in baris.cells:
                for par in sel.paragraphs:
                    if par._p.find(qn("w:pPr")) is None:
                        par._p.get_or_add_pPr()
                    pPr = par._p.find(qn("w:pPr"))
                    if pPr.find(qn("w:keepNext")) is None:
                        pPr.append(OxmlElement("w:keepNext"))
        tabel.autofit = False
    info["tabel"] = len(doc.tables)

    # Paragraf pengantar tabel ("Tabel pengujian:") harus ikut pindah bersama
    # tabelnya; tanpa keepNext ia pernah tertinggal sendirian di halaman
    # sebelumnya sementara tabelnya mulai di halaman berikutnya.
    badan = list(doc.element.body)
    for i, el in enumerate(badan):
        if el.tag != qn("w:tbl"):
            continue
        for k in range(i - 1, -1, -1):
            if badan[k].tag == qn("w:p"):
                pPr = badan[k].find(qn("w:pPr"))
                if pPr is None:
                    pPr = OxmlElement("w:pPr")
                    badan[k].insert(0, pPr)
                if pPr.find(qn("w:keepNext")) is None:
                    pPr.append(OxmlElement("w:keepNext"))
                break
            if badan[k].tag == qn("w:tbl"):
                break

    for nm in ("Source Code", "Verbatim Char", "Macro Text", "Code"):
        try:
            st = doc.styles[nm]
        except KeyError:
            continue
        info["gaya_kode"].append(nm)
        st.font.name = "Consolas"
        st.font.size = Pt(9)
        try:
            st.element.rPr.rFonts.set(qn("w:eastAsia"), "Consolas")
        except Exception:
            pass
        if nm == "Source Code":
            pf = st.paragraph_format
            pf.space_before = Pt(4)
            pf.space_after = Pt(8)
            pf.left_indent = Cm(0.4)
            pf.alignment = WD_ALIGN_PARAGRAPH.LEFT

    # Caption gambar: rata tengah, miring, 9 pt (mengikuti Modul 1 final).
    # Dicari lewat style_id supaya tidak memicu peringatan deprecation
    # "style lookup by style_id" dari python-docx.
    for nm in ("Figure", "CaptionedFigure", "ImageCaption"):
        st = next((s for s in doc.styles
                   if getattr(s, "style_id", None) == nm), None)
        if st is None:
            continue
        st.font.name = "Calibri"
        st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        st.paragraph_format.space_before = Pt(2)
        st.paragraph_format.space_after = Pt(8)
        if nm == "ImageCaption":
            st.font.size = Pt(9)
            st.font.italic = True

    # Judul mengikuti Modul 1 final: blok x.1-x.6 Arial Bold 16, sub-bab Dasar
    # Teori (x.y.z) Calibri Bold 14, semuanya HITAM (bawaan pandoc biru 0F4761).
    for nm, nama_font, ukuran in (("Heading 1", "Arial", 20),
                                  ("Heading 2", "Arial", 16),
                                  ("Heading 3", "Calibri", 14),
                                  ("Heading 4", "Calibri", 12)):
        try:
            st = doc.styles[nm]
        except KeyError:
            continue
        st.font.name = nama_font
        st.font.size = Pt(ukuran)
        st.font.bold = True
        st.font.italic = False
        st.font.color.rgb = RGBColor(0, 0, 0)

    for p in doc.paragraphs:
        if p.style is not None and p.style.name == "Source Code":
            shd = OxmlElement("w:shd")
            shd.set(qn("w:val"), "clear")
            shd.set(qn("w:fill"), "F6F8FA")
            p._p.get_or_add_pPr().append(shd)

    # Anak sub-bab — "a. Konvensi penamaan dan penyimpangannya" — mengikuti Modul 2
    # final: Calibri Bold 12 pt. Dipakai gaya paragraf tersendiri, BUKAN Heading,
    # supaya tidak ikut masuk daftar navigasi/daftar isi (jumlah Heading 3/4 tetap
    # menunjukkan sub-bab dan Tugas/Soal saja).
    #
    # Hanya baris JUDUL yang digayakan. Butir daftar a./b./c. di dalam uraian
    # Tugas dan Soal -- mis. "a. Risiko memakai $request->all() bersama
    # create()." -- dikecualikan oleh tiga syarat: kalimatnya diakhiri tanda
    # baca, atau di dalamnya masih ada butir sejenis (kalimat panjang yang
    # digabung pandoc), atau awalnya bukan huruf-butir.
    from docx.enum.style import WD_STYLE_TYPE

    gaya_anak = next((s for s in doc.styles
                      if s.name == "Anak Sub-bab"
                      or getattr(s, "style_id", None) == "AnakSubBab"), None)
    if gaya_anak is None:
        gaya_anak = doc.styles.add_style("Anak Sub-bab", WD_STYLE_TYPE.PARAGRAPH)
        gaya_anak.base_style = doc.styles["Normal"]
        gaya_anak.font.name = "Calibri"
        gaya_anak.font.size = Pt(12)
        gaya_anak.font.bold = True
        pf_anak = gaya_anak.paragraph_format
        pf_anak.space_before = Pt(10)
        pf_anak.space_after = Pt(4)
        pf_anak.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf_anak.keep_with_next = True

    awal_anak = re.compile(r"^(?:[a-z]\.|\d+\))\s+\S")
    ada_butir = re.compile(r"\s(?:[a-z]\.|\d+\))\s")
    for p in doc.paragraphs:
        if p.style is not None and p.style.name in ("Source Code", "Anak Sub-bab"):
            continue
        teks = p.text.strip()
        if not awal_anak.match(teks):
            continue
        if ada_butir.search(teks) or teks[-1:] in ".,;:":
            continue
        p.style = gaya_anak
        for run in p.runs:
            run.bold = True
            run.font.size = Pt(12)
        info["anak_sub_bab"] += 1

    info["penomoran_diperbaiki"] = rapikan_penomoran(doc)
    doc.save(path)
    return info


# --------------------------------------------------------------------------- #
# 4. VERIFIKASI
# --------------------------------------------------------------------------- #
def periksa(nama: str, md: str) -> dict:
    pagar = [i for i, l in enumerate(md.split("\n")) if PAGAR_RE.match(l)]
    return {
        "nama": nama,
        "baris": len(md.splitlines()),
        "pagar": len(pagar),
        "pagar_seimbang": len(pagar) % 2 == 0,
        "penanda_sisa": sum(md.count(mk) for mk in MARKER),
        "heading": len(re.findall(r"^#{1,4} ", md, flags=re.M)),
        # Pengaman cacat judul: judul bagian yang GAGAL dikonversi jadi heading
        # akan muncul sebagai heading kosong ("## ") atau nomor bagian yang
        # ter-escape di awal baris ("1\.4.1 ..."). Dua-duanya pernah terjadi
        # akibat banner '====' yang hilang/nyasar di berkas sumber.
        "cacat_judul": [l[:60] for l in md.split("\n")
                        if re.match(r"^#{1,4}\s*$", l)
                        or re.match(r"^\d+\\\.\d+\s{2,}\S", l)],
        "terlarang": [nm for nm, pola in TERLARANG.items() if pola.search(md)],
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("sumber", help="berkas sumber .md (teks polos + penanda KUNCI)")
    ap.add_argument("--judul", required=True, help="nama berkas keluaran tanpa ekstensi")
    ap.add_argument("--asprak", default=None,
                    help="folder naskah asprak (opsional; mulai Modul 2 tidak dibuat)")
    ap.add_argument("--praktikan", default="praktikan", help="folder naskah praktikan")
    ap.add_argument("--tanpa-docx", action="store_true")
    a = ap.parse_args()

    teks = open(a.sumber, encoding="utf-8").read()
    md = escape_sudut(rapikan_tabel(pisah_judul_bagian(ke_markdown(teks))))

    os.makedirs(a.praktikan, exist_ok=True)
    naskah = [(a.praktikan, f"{a.judul} (PRAKTIKAN)", ke_praktikan(md))]
    if a.asprak:
        os.makedirs(a.asprak, exist_ok=True)
        naskah.insert(0, (a.asprak, f"{a.judul} (ASPRAK)", ke_asprak(md)))

    keluaran, galat = [], 0
    for folder, nama, isi in naskah:
        p_md = os.path.join(folder, nama + ".md")
        open(p_md, "w", encoding="utf-8").write(isi)
        hasil = periksa(nama, isi)
        if not hasil["pagar_seimbang"]:
            print(f"!! PERINGATAN: pagar kode tidak seimbang pada {nama} "
                  f"({hasil['pagar']})", file=sys.stderr)
            galat += 1
        if hasil["penanda_sisa"]:
            print(f"!! PERINGATAN: penanda KUNCI tersisa pada {nama}", file=sys.stderr)
            galat += 1
        for artefak in hasil["terlarang"]:
            print(f"!! PERINGATAN: naskah {nama} masih memuat artefak "
                  f"internal '{artefak}'", file=sys.stderr)
            galat += 1
        if not a.tanpa_docx:
            p_docx = os.path.join(folder, nama + ".docx")
            try:
                ke_docx(p_md, p_docx)
            except Exception:
                # Berkas sedang dibuka Word/aplikasi lain -> tulis ke nama cadangan
                cadangan = os.path.join(folder, nama + " (BERISI GAMBAR).docx")
                ke_docx(p_md, cadangan)
                print(f"catatan: {os.path.basename(p_docx)} sedang dibuka aplikasi lain, "
                      f"ditulis sebagai {os.path.basename(cadangan)}", file=sys.stderr)
                p_docx = cadangan
            hasil["docx"] = p_docx
            hasil["docx_byte"] = os.path.getsize(p_docx)
            hasil["poles"] = poles_docx(p_docx)
        keluaran.append(hasil)

    for h in keluaran:
        print(h)
    return 1 if galat else 0


if __name__ == "__main__":
    raise SystemExit(main())
