---
project: ebook-gemini
tipe: panduan
status: aktif
tanggal: 2026-10-28
folder: C:\Salman\PROJEK\Ebook-Gemini
diperiksa: 2026-10-28
---

# Ebook Gemini

Seri tiga buku berbahasa Indonesia: Gemini, Google AI Studio, dan Antigravity. Delapan belas bab dibagi tiga bagian: bab 1 sampai 6, bab 7 sampai 11, bab 12 sampai 18.

Naskah total 2.943 baris: bagian 1 sebanyak 930 baris, bagian 2 sebanyak 912 baris, bagian 3 sebanyak 1.101 baris.

Batas halaman yang berlaku di bawah 70 per berkas, maksimal 69. Build beku bagian 1 berjumlah 68 halaman, 8.161 kata, ukuran 148,2 × 209,9 mm, sesuai `03-build/FINAL/MANIFEST.md`.

## Lokasi

`C:\Salman\PROJEK\Ebook-Gemini`

## Aturan yang tidak boleh dilanggar

- Ubah isi hanya di `02-draft/*.md`.
- Ubah tampilan hanya di `03-build/*.css`.
- Jangan mengedit PDF atau DOCX hasil build, karena akan hilang saat build ulang.
- Judul seri masih draft dan belum diputuskan. Jangan mengubahnya sebelum saya memilih.

## Alur build

Perintah lengkap ada di [[Build dan Format Ebook]]. Ringkasnya: `build.py` untuk PDF, `build-docx.py` lalu `finalize-docx.py` untuk format penyelenggara.

## Gambar

Sistem auto-tempel. Placeholder ber-ID di naskah, file `<id>.png` di `assets/screenshots/`. Kalau file belum ada, muncul kotak placeholder. Jangan mengarang gambar.

## Catatan laptop baru

Font Poppins wajib dipasang ke sistem untuk DOCX. PDF aman karena font di-embed. Panduan pindah ada di `MIGRASI-LAPTOP/`.

## Skill terkait

`ai-ebook-authoring`.

## Catatan turunan

- [[Peta Bab Ebook]] daftar 18 berkas naskah per bagian
- [[Build dan Format Ebook]] perintah build, batas isi dan tampilan, pindah laptop

## Langkah berikutnya

- Menunggu keputusan judul seri dari saya
- Catatan turunan yang belum dibuat: ringkasan `PANDUAN-FINAL.md`, daftar gambar yang masih placeholder

## Catatan lengkap dari AGENTS.md (dipindah 2026-10-28)

Bagian ini berasal dari AGENTS.md sebelum dipindahkan, disimpan apa adanya supaya tidak ada detail yang hilang. Rapikan menjadi bagian bertopik saat catatan ini dirawat berikutnya.

`Ebook-Gemini/`: **Ebook seri AI berbahasa Indonesia** (`C:\Salman\PROJEK\Ebook-Gemini`) — seri 3 buku (Gemini → Google AI Studio → Antigravity), tiap buku 3 bagian × ±40 hlm A5. **Judul seri masih DRAFT** (judul lama "Kuasai Gemini" dinilai user kurang sreg; sudah diajukan opsi arah brand/manfaat/pemula — menunggu keputusan user, JANGAN ubah sebelum dipilih). **Alur**: naskah `.md` per bab di `02-draft/bagian-<n>/` → `python 03-build/build.py bagian-<n>` (pandoc → Chrome headless → PDF tema "karirlink" A5, via pymupdf nomor halaman) → untuk format kumpul penyelenggara: `python 03-build/build-docx.py bagian-<n>` lalu `finalize-docx.py` (butuh Word + pywin32). Aturan isi/tampilan: **ubah isi HANYA di `02-draft/*.md`, ubah tampilan HANYA di `03-build/*.css`; jangan edit PDF/DOCX hasil build** (hilang saat build ulang). Judul seri tersimpan di 5 tempat (`build.py` `SERIES`+markup sampul, `build-docx.py` `JUDUL`/`BUKU_PAKET`, `style-guide.md`, `outline-*.md`, judul di `bab-01`). **Gambar**: sistem auto-tempel — placeholder ber-ID, file `<id>.png` di `assets/screenshots/`; ada → tertempel, belum → kotak placeholder (jangan dikarang). **PORTABEL (2026-10-11)**: siap pindah laptop — font CSS sudah path relatif (`../assets/fonts/`), Chrome dicari otomatis (+env `CHROME_PATH`), ada `requirements.txt`, `setup-laptop-baru.py` (pemeriksa lingkungan), dan `MIGRASI-LAPTOP/` (panduan + `buat-paket-pindah.py` + salinan skill `ai-ebook-authoring`). **Catatan laptop baru**: font Poppins wajib dipasang ke SISTEM untuk DOCX (PDF aman, font di-embed). Belum pakai git; `.gitignore` sudah disiapkan.
