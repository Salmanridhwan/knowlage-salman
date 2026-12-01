---
tipe: panduan
status: aktif
tanggal: 2026-10-28
---

# Peta Pengetahuan

Cara vault ini disusun, dan bagaimana Hermes membacanya.

## Struktur

```
Vault/
  Proyek/        satu folder per proyek, satu catatan jangkar nama proyek
  Pengetahuan/   aturan dan konsep lintas proyek
  Referensi/     potongan dokumen sumber, aset gambar di Referensi/aset
  Jurnal/        catatan harian dan log sesi kerja
  Arsip/         proyek selesai, dipindah bukan dihapus
  Hermes/        cermin MEMORY.md dan USER.md, hanya baca
```

## Cara Hermes memakai vault

- Hermes membaca file `.md` yang sama lewat pencarian dan pembacaan file biasa
- Titik masuknya `0-INDEX.md`, lalu catatan jangkar tiap proyek
- Nama file harus sama dengan judul catatan, supaya `[[wikilink]]` tidak ambigu
- Pencarian dibatasi ke folder catatan. `.obsidian/` dan `Referensi/aset/` bukan bahan pengetahuan

## Yang tidak boleh dilakukan

- Menyimpan pengetahuan penting di dalam query Dataview, karena Hermes hanya membaca teks literal
- Menaruh vault di dalam folder yang disinkron dua cara sekaligus
- Menyimpan kredensial, token, atau password

## Cara menulis catatan agar mudah dibaca agent

- Nama berkas sama dengan judul H1, unik di seluruh vault
- Frontmatter minimal: `project`, `tipe` (panduan, riset, log, indeks), `status`, `tanggal`
- Satu topik satu catatan. Kalau satu topik jadi panjang, pecah dan tautkan, jangan menumpuk
- Setiap catatan diakhiri bagian `Terkait` yang menaut ke catatan proyek
- Angka dan nama berkas ditulis apa adanya, jangan dibulatkan atau disamarkan
- Kalau ada temuan yang bertentangan dengan catatan lama, tulis koreksinya dan tanggalnya

## Keadaan 2026-10-28

Vault berisi 28 catatan dan 74 wikilink, tanpa tautan menggantung dan tanpa catatan yatim. Semua catatan berfrontmatter.

## Permukaan kerja di disk yang belum masuk vault (audit 3 November 2026)

Dipakai buat ngecek apakah bot (dan Salman) punya rujukan catatan waktu nulis standup. Semua di bawah sudah disisir dari `C:\Salman\PROJEK\` dan `C:\Salman\`; tidak satu pun muncul di catatan manapun.

| Folder | Terakhir ditulis | Status usulan |
|---|---|---|
| `PROJEK/demo-pamjaya` | 23 Okt 2026 | aktif-last-30-hari -> bikin catatan jangkar kalau masih dipakai |
| `PROJEK/csr-tpcc-laporan` | 12 Okt 2026 | dorman -> pindah `Arsip/` atau bikin stub |
| `PROJEK/Unismiles` | 29 Sep 2026 | dorman -> `Arsip/` |
| `PROJEK/JagoCV---Salman` + `jagocv-export` | 24 Sep 2026 | dorman -> `Arsip/` |
| `PROJEK/signage` + `JagoAISignage` | 21-24 Sep 2026 | dorman, tapi `Panel Kroombox` pernah menyebutnya |
| `modul jamyy` | 23 Sep 2026 | bahan mentah jamy -> cukup ditaut dari [[JagoAI Academy]] |
| `seminar ai agentic` | 15 Sep 2026 | 1 berkas -> `Arsip/` |
| `PROJEK/sorgumcore` | 17 Sep 2026 (118rb berkas) | dorman -> jangan diarsipkan sebelum dipastikan |

Yang aktif dan sudah terhubung: `aiones-boards` (bumd), `JagoAISchool` (jamy), `Ebook-Gemini` (e-book), PABW, IYC, Kas/Duitku, jagoai-virtual, AquSmartPonik, GrowACrabsForWar, Kroombox, cbai/Qoder, Hermes. Dua nama yang dipakai bot tapi belum ada catatannya: `aiones-app` dan `autocashier` (lihat tabel di [[Standup Magang 3 Portal]]).

## Cermin publik di GitHub (2026-11-08)

Vault, skill PABW, dan naskah modul 00–06 dipublikasikan ke `https://github.com/Salmanridhwan/knowlage-salman` (repo **publik**).

- Commit pertama `6418e2e`, 177 berkas, 14,6 MB, 48.320 baris; isi: `README.md` (indeks), `.gitignore`, `obsidian-vault/` (71 catatan), `pabw-skill/`, `pabw-modul/`
- Repo lokal: `C:\Salman\knowlage-salman` — **bukan** folder vault dan bukan folder kerja. Setelah menambah catatan, salin ulang lalu commit + push; tidak ada sinkronisasi otomatis
- Dikecualikan: `.docx` (24 MB, bisa dibangun ulang), `_gambar/` (157 PNG), `proyek/inventaris-laravel` (berisi `.env` + `vendor/`), `.obsidian/workspace.json`
- Karena publik, isi `Proyek/` ikut terbaca siapa pun (rencana bisnis dan harga JagoAI, arsitektur Kas Payment, dokumen internal Aiones). Kredensial tetap tidak boleh masuk vault maupun repo

## Terkait

[[Konvensi Kerja]] · [[0-INDEX]]
