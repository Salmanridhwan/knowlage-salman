---
project: ebook-gemini
tipe: panduan
status: aktif
tanggal: 2026-10-28
---

# Build dan Format Ebook

## Perintah

```
python 03-build/build.py bagian-<n>
python 03-build/build-docx.py bagian-<n>
python 03-build/finalize-docx.py
python 03-build/_satu.py 3.3
```

`build.py` menerima nama bagian sebagai argumen posisi dengan default `bagian-1`, plus beberapa opsi: `--all` untuk membangun ketiga bagian, `--theme` untuk memilih tema dari daftar `THEMES`, `--only-chapters N` untuk pratinjau N bab pertama, `--max-pages N` untuk memotong PDF, `--suffix` untuk akhiran nama berkas, dan `--sample` untuk mode sampel dengan front matter ringkas.

`build-docx.py` membaca argumen pertama sebagai nama bagian, dengan default `bagian-1`. `_satu.py` merender satu sub-bab saja menjadi PDF satu halaman, contohnya `3.3`. Ini cara beriterasi tanpa build penuh.

Nama berkas bagian bisa berbeda dari tebakan. Periksa isi `02-draft/` sebelum menjalankan, karena nama folder adalah `bagian-1`, `bagian-2`, `bagian-3`.

Build PDF memakai pandoc lalu Chrome headless, tema karirlink, ukuran A5, nomor halaman dari pymupdf.

Build DOCX untuk format penyelenggara, dan finalisasi butuh Word serta pywin32.

Build final memakai `_build.py` lalu `_final.py`. Arsip beku ada di `03-build/FINAL/`.

## Batas yang tegas

- Isi hanya diubah di `02-draft/*.md`
- Tampilan hanya diubah di `03-build/*.css`
- PDF dan DOCX hasil build tidak boleh diedit manual, karena hilang saat build ulang

## Gambar

Placeholder ber-ID di naskah, berkas `<id>.png` di `assets/screenshots/`. Ada berkas, gambar tertempel. Belum ada, kotak placeholder muncul. Jangan mengarang gambar.

## Aturan final

Ada di `PANDUAN-FINAL.md` di akar proyek. Baca itu sebelum mengubah apa pun yang menyangkut tata letak.

## Pindah laptop

`MIGRASI-LAPTOP/` berisi panduan, skrip `buat-paket-pindah.py`, dan salinan skill `ai-ebook-authoring`. Font Poppins wajib dipasang ke sistem untuk DOCX, sedangkan PDF aman karena font di-embed.

## Berkas tema

- `03-build/style-karirlink.css` adalah tema yang dipakai build saat ini
- `03-build/style-jagoai.css`, `style-gemini-dark.css`, dan `style-modul.css` adalah tema alternatif, jangan tertukar

## Peringatan soal isi folder build

Folder `03-build/` berisi sekitar 100 skrip Python, sebagian besar bernama `_cek-*`, `_coba*`, `_patch_*`, `_ukur*`. Itu skrip sekali pakai dari proses penyusunan, bukan alur build resmi. Alur resmi hanya `build.py`, `build-docx.py`, `finalize-docx.py`, `_build.py`, `_final.py`, dan `_satu.py`.

## Alur draf buku A5 "Kuasai-Gemini" (build-draf1.py, per 2026-11-01)

Jalur terpisah dari `build.py`/FINAL: `python 03-build/build-draf1.py <bagian>` menghasilkan `03-build/draf-<n>/draf-1.html` → PDF `Kuasai-Gemini-Draf-<n>-Bagian-<n>.pdf` (A5 148,2 × 209,9 mm, plafon isi 69 halaman/bagian, Poppins + Consolas ter-embed). Riwayat lengkap tiap percobaan build dicatat di `draf-<n>/MANIFEST.md`.

Pengisi halaman (merapatkan sisa bawah) punya tiga tuas tanpa mengubah ukuran huruf:

- `--k` — jarak baris + antar-segmen, per halaman di `draf-<n>/_skala.json`
- `--km` — jarak antar-paragraf, `draf-<n>/_jeda.json`; aturannya digembok `[style*="--km"]` sehingga bagian yang tidak memakainya tidak berubah
- skala ilustrasi per gambar — `draf-<n>/_art-skala.json`

Nilai dicari per halaman lewat optimizer DOM di browser (kecocokan divalidasi ±1 mm vs PDF), lalu `python 03-build/_rapat.py <bagian>` memasang, membangun ulang, dan menurunkan tuas berjenjang bila meluber: cabut `--km` → potong selisih `--k` jadi 40% → cabut `--k`.

Penjaga tipografi Bagian 3: kelas `.rapat` (dipancarkan hanya untuk `PART_NO == 3` di `build-draf1.py`) meredam leading maks 1,86 (kunci `--k` ≤ 1,35) dan menjaga ritme daftar. Halaman yang tidak bisa dirapat tanpa merusak tipografi dibiarkan longgar — sisanya (>20 mm) hanya bisa ditutup naskah ±40 kata/halaman atau ilustrasi baru, bukan jarak.

Verifikasi bagian beku setiap kali kode CSS bersama disunting: `python 03-build/_cek-bekuan.py` (bangun ulang lalu pulihkan PDF/HTML/json dari `_bak-cek-bekuan/`), diteruskan `_cek-css.py`, `_cek-teks-gambar.py`, `_cek-geser.py` untuk memisahkan sebab. Jebakan: glob `_cek-bekuan.py` pernah salah mengambil PDF varian — saring nama berkas berakhiran `Bagian-<n>.pdf`. Fakta stabil: builder hari ini TIDAK bisa mereproduksi persis PDF Bagian 1 beku — build itu mendahului penyesuaian ukuran huruf era draf-2 (angka pembuka bab 30 pt vs 32 pt, `.cl-tt` 12 vs 13 pt); bila buku digabung, pilih: pakai berkas beku apa adanya atau render ulang Bagian 1 secara sadar.

Keadaan per 1 Nov: Bagian 1 beku 62 hlm sha `8ebc7821fa369aed`; Bagian 2 final 57 hlm `66b0d10de90db897`; Bagian 3 66 hlm `53ddea3e3ce4df40` (median sisa 16,0 mm, 5 halaman >20 mm). Cadangan versi agresif Bagian 3 ada di `_usulan-v1-*.json`.

## Terkait

[[Ebook Gemini]] · [[Peta Bab Ebook]]
