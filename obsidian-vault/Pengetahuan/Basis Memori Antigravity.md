---
project: infra
tipe: panduan
status: aktif
tanggal: 2026-12-09
---

# Basis Memori Antigravity

Konfigurasi aturan global Antigravity agar membaca dan menulis memori ke vault Obsidian ini, mengikuti konvensi AI agent yang berlaku di laptop ini.

## Lokasi Aturan Global

- Berkas aturan global Antigravity berada di `~/.gemini/config/GEMINI.md`.
- Berkas ini dibaca otomatis di semua sesi dan workspace Antigravity tanpa menyentuh konfigurasi milik Claude Code (`.claude/`), Hermes (`.hermes/`), atau `CLAUDE.md` global.

## Cara Kerja Basis Memori

- Titik masuk pembacaan di awal sesi: `0-INDEX.md`, `Hermes/Memori Lengkap (Pindahan).md`, `Pengetahuan/Konvensi Kerja.md`, `Pengetahuan/Peta Pengetahuan.md`, dan `Pengetahuan/Struktur Proyek Linux.md`.
- Pengetahuan proyek, keputusan, temuan, dan log kerja ditulis langsung ke folder vault (`Proyek/`, `Pengetahuan/`, `Jurnal/`, `Referensi/`), bukan disimpan di `GEMINI.md` agar berkas aturan tetap ringkas.
- Setiap pekerjaan yang selesai dicatat ke `Jurnal/YYYY-MM-DD.md` di bawah bagian `## Yang dikerjakan` (dan `## Kendala` bila ada hambatan nyata) agar otomatis terbaca oleh `standup-content.py` pada cron standup Hermes pukul 23:59 WIB.
- Cermin `Hermes/MEMORY.md` dan `Hermes/USER.md` bersifat hanya baca karena dikelola oleh skrip cermin satu arah Hermes.

## Terkait

[[Konvensi Kerja]] · [[Peta Pengetahuan]] · [[Bundle Pengetahuan Hermes]] · [[Standup Magang 3 Portal]] · [[0-INDEX]]
