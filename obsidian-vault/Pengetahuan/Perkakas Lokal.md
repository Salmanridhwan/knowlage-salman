---
project: infra
tipe: panduan
status: aktif
tanggal: 2026-10-28
---

# Perkakas Lokal

Alat yang berjalan di laptop ini dan memengaruhi cara kerja agent.

## Isi lengkap (dipindah dari AGENTS.md 2026-10-28)

- **Headroom Proxy**: Runs on `http://localhost:8787` (Upstream: Anthropic, v0.32.1). Set via `ANTHROPIC_BASE_URL=http://localhost:8787`. ALL LLM requests must pass through this proxy (check `/health` if slow). Repo: `C:\Users\USER\headroom`. Skill: `.agents/skills/headroom/`.
- **rtk (Rust Token Killer)**: v0.44.2 at `~/.local/bin/rtk.exe`. CLI proxy to compress terminal output before LLM context. Wrap terminal commands with `rtk` (e.g. `rtk ls`, `rtk git status`). Hook `rtk hook claude` pre-existing in `.claude/settings.json` (JANGAN diubah). Skill: `.agents/skills/rtk/`.
- **Database**: Laragon MySQL 8.0.30 (`root`, no password, port 3306).
- **PHP CLI PATH (2026-09-20)**: `php`/`composer`/`laravel` sudah bisa dipanggil dari terminal mana saja. Ditambahkan ke **user PATH**: `C:\Salman\Aplikasi\laragon\bin\php\php-8.3.26-Win32-vs16-x64` (PHP 8.3.26, Composer 2.8.11, Laravel Installer 5.22.0). **Gotcha**: system PATH (HKLM) masih menyimpan entri basi `C:\laragon\bin\{php,nodejs,mysql}` + `C:\xampp\php` (folder sudah tidak ada setelah Laragon dipindah) — perlu admin/UAC kalau mau dibersihkan.
- **Email**: `salmanisal24@gmail.com` via `himalaya` CLI (`~/.local/bin/himalaya`).
- **Skills**: Ponytail & Caveman active in `C:\Users\USER\.agents\skills\` with **ultra** mode for BUFFY only (user request 2026-08-03). rtk & headroom also installed as skills there. **UPDATE 2026-09-23**: skill **`jagoai-course-authoring`** (workflow pengisian modul/course jamy: intake → struktur → copywriting field CourseEditor → video YouTube wajib verifikasi embed → pitfall API) & **`jagoai-school-dev`** (276 entri konvensi dev jamy, format kuis `answerIndex`/`passingScore`/`maxAttempts`, resep tes API) sudah dipasang dari bundle `hermes-knowledge-export/skills-flat/` — load via skill tool saat mengerjakan course/modul jamy.
- **MCP terpasang di Hermes (2026-10-09)**: `roblox` (stdio, mcp.bat), `kroomboxpanel` (https panel.kroombox.com/api/mcp/sse, Bearer `${MCP_KROOMBOXPANEL_API_KEY}`), dan **`canva`** (HTTP `https://mcp.canva.com/mcp`, OAuth 2.1 + Dynamic Client Registration; entry katalog Nous-approved `optional-mcps/canva/manifest.yaml`). Canva menyediakan tool cari/buat/edit/resize/export desain, brand kit, asset, komentar. **Login OAuth SELESAI 2026-10-09** (approve di browser, token di `auth.json`) dan **terverifikasi jalan**: `list_brand_kits` → 1 brand kit (`kAFZwmwOCR0`), `search_designs` → desain terbaru akun terbaca. Batas plan: resize & brand kit butuh Pro+, autofill butuh Enterprise. Catatan: **Canva Dev MCP** itu beda — paket lokal `npx -y @canva/cli@latest mcp` (10 tool dokumentasi Apps SDK, tanpa login), untuk membangun aplikasi Canva.
- **PENTING — Jangan ubah agent lain**: Konfigurasi milik Claude Code (`.claude/`, tracker `.claude/.caveman-active` & `.ponytail-active` — kembali `full`), Hermes (`.hermes/`), dan `CLAUDE.md` global TIDAK BOLEH diubah/dijalankan (`rtk init`, dll). Semua setup skill/mode (rtk, headroom, caveman, ponytail ultra) HANYA untuk Buffy.
- **Pipeline alur**: Setiap prompt/request LLM melewati headroom proxy (port 8787) untuk kompresi, dan setiap perintah terminal dibungkus rtk untuk hemat token.
- **Buffy (Freebuff)**: Semua perintah terminal yang dijalankan Buffy WAJIB dibungkus `rtk` (hemat token konteks). Headroom proxy TIDAK memotong traffic Buffy (inference di server Freebuff, bukan lokal) — hanya berlaku untuk client LLM lokal (Claude Code/Hermes).

## Terkait

[[Konvensi Kerja]] · [[Panel Kroombox]] · [[Kuota cbai]]
