# knowlage-salman

Basis pengetahuan kerja Salman — catatan proyek, skill agen, dan naskah modul praktikum —
dikumpulkan di satu tempat supaya bisa dilanjutkan orang lain tanpa perlu bertanya ke pemiliknya.

Terakhir dirapikan: 2026-12-01.

## Isi

| Folder | Isi | Untuk apa |
|---|---|---|
| `obsidian-vault/` | 112 catatan Obsidian: `Proyek/` (58), `Pengetahuan/` (21), `Jurnal/` (28), `Hermes/` (4), `Referensi/`, `Arsip/`, plus `0-INDEX.md` | sumber tunggal pengetahuan semua proyek (JagoAI Academy, Aiones Boards, jagoai-virtual, AISemut, PemdiLMS, AutoCashier, AquSmartPonik, Ebook Gemini, GrowACrabsForWar, IYC 2026, Kas Payment, MomotBot, Ngolab Get, PABW) |
| `pabw-skill/` | Skill agen `pabw-praktikum` v4.3.0: `SKILL.md`, 8 berkas `references/`, 6 skrip `scripts/` | aturan menulis modul praktikum PABW Modul 0–12, lengkap dengan pitfall nyata |
| `pabw-modul/` | Naskah `.md` Modul 00–06, PDF acuan, `_sumber_v2/` (naskah sumber), `_tools/` (skrip produksi), `referensi/` | contoh hasil + bahan mentah + skrip untuk melanjutkan Modul 07–12 |

Berkas `.docx` dan folder gambar **tidak** disertakan (biner besar, bisa dibangun ulang dari
`.md` + `_tools/`). Naskah `.docx`/`.pdf` yang diserahkan tetap ada di folder kerja asli.

## Mulai dari mana

1. **`obsidian-vault/0-INDEX.md`** — peta seluruh catatan. Tiap proyek punya satu catatan
   jangkar (`Proyek/<Nama>/<Nama>.md`) yang memuat keadaan nyata, path kode, perintah jalan, dan
   jebakan. Baca catatan jangkar sebelum menyentuh proyeknya.
2. **`pabw-skill/SKILL.md`** — kalau yang dikerjakan modul praktikum PABW. Bagian
   `## Serah Terima ke Penyusun Lain` menjelaskan urutan baca, perintah yang terbukti jalan,
   batas kewenangan, dan gerbang kelulusan modul.
3. **`pabw-modul/README-folder-kerja.md`** — penjelasan struktur folder kerja modul. Catatan:
   berkas itu versi lama; acuan yang berlaku adalah `pabw-skill/SKILL.md`.

## Memakai skill di Hermes

Salin `pabw-skill/` ke `%LOCALAPPDATA%\hermes\skills\education\pabw-praktikum\` (Windows) atau
`~/.local/share/hermes/skills/education/pabw-praktikum/` (Linux/macOS), lalu skill otomatis
termuat saat sesi menyebut "modul PABW". Tanpa Hermes, `SKILL.md` tetap terbaca sebagai dokumen
panduan biasa.

## Status PABW

| Modul | Keadaan |
|---|---|
| 00 Running Modul | selesai |
| 01 PHP OOP & MVC | selesai, acuan tipografi |
| 02 Memulai dengan Laravel | selesai, **acuan format final** untuk Modul 03+ |
| 03 Eloquent & Blade | selesai |
| 04 Pengelolaan Data | selesai |
| 05 Login & Dashboard | selesai |
| 06 REST API Laravel | selesai |
| 07–12 | **belum ditulis** — PHPUnit + Telescope, lalu Node.js/Express, JWT, deploy, frontend |

Empat keputusan yang harus diambil pemilik proyek sebelum Modul 07 ditulis: alat AI untuk M7,
pilihan Node.js (ESM/CommonJS + driver MySQL), PaaS + basis data cloud untuk M11, dan stack
frontend M12. Rinciannya di `pabw-skill/SKILL.md` → `### Celah pengetahuan M7–M12`.

## Aturan isi

- **Tidak ada kredensial** di repo ini: nilai `.env`, kunci API, dan token disensor di catatan.
- Angka di catatan berasal dari hitungan nyata di disk, bukan perkiraan.
- Klaim yang belum diverifikasi ditandai sebagai klaim, bukan fakta.

## Catatan

Repo ini **publik**. Catatan `Proyek/` memuat rencana bisnis, harga, dan arsitektur internal
beberapa proyek — kalau itu tidak untuk dibagikan, ubah visibilitas repo menjadi privat.
