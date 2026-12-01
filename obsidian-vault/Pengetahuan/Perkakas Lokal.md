---
project: infra
tipe: panduan
status: aktif
tanggal: 2026-10-28
---

# Perkakas Lokal

Alat yang berjalan di laptop ini dan memengaruhi cara kerja agent.

## Isi lengkap (dipindah dari AGENTS.md 2026-10-28)

- **Headroom Proxy / buddy-proxy (DIHAPUS 2026-11-12)**: dulu berjalan di `http://localhost:8787`, terakhir sebagai `buddy-proxy.service` di WSL Ubuntu (gateway OpenAI-compatible kanal Qoder dengan autoclaim harian), bukan lagi repo `C:\Users\USER\headroom`. Service sudah di-stop, di-disable, unit systemd dan folder `/root/buddy-proxy` dihapus, autostart `buddy-proxy-start.bat` dan baris `ANTHROPIC_BASE_URL` di `~/.hermes/.env` dinonaktifkan. Cadangan: `/root/buddy-proxy-backup-2026-11-12.tar.gz` (22 MB) di WSL Ubuntu. Port 8787 sekarang mati, curl mengembalikan 000.
- **rtk (Rust Token Killer)**: v0.44.2 at `~/.local/bin/rtk.exe`. CLI proxy to compress terminal output before LLM context. Wrap terminal commands with `rtk` (e.g. `rtk ls`, `rtk git status`). Hook `rtk hook claude` pre-existing in `.claude/settings.json` (JANGAN diubah). Skill: `.agents/skills/rtk/`.
- **Database**: Laragon MySQL 8.0.30 (`root`, no password, port 3306), client `C:\Salman\Aplikasi\laragon\bin\mysql\mysql-8.0.30-winx64\bin\mysql.exe`. **Kalau 3306 kosong padahal Laragon tidak dibuka** (2026-11-17): jalankan `mysqld` manual dengan `my.ini` di folder yang sama — `datadir` sudah tertulis `C:/Salman/Aplikasi/laragon/data/mysql-8`, log server `C:/Salman/Aplikasi/laragon/data/mysql-8/LAPTOP-SAJO6NF2.err`. Cek kesiapan dengan `netstat -ano | grep ":3306"` lalu `mysql.exe -u root -h 127.0.0.1 -e "SELECT VERSION();"`. Jangan start dua kali; kalau `ibdata1 must be writable` muncul di log, itu artinya ada instance lain yang masih memegang datadir.
- **PHP CLI PATH (2026-09-20)**: `php`/`composer`/`laravel` sudah bisa dipanggil dari terminal mana saja. Ditambahkan ke **user PATH**: `C:\Salman\Aplikasi\laragon\bin\php\php-8.3.26-Win32-vs16-x64` (PHP 8.3.26, Composer 2.8.11, Laravel Installer 5.22.0). **Gotcha**: system PATH (HKLM) masih menyimpan entri basi `C:\laragon\bin\{php,nodejs,mysql}` + `C:\xampp\php` (folder sudah tidak ada setelah Laragon dipindah) — perlu admin/UAC kalau mau dibersihkan.
- **Email**: `salmanisal24@gmail.com` via `himalaya` CLI (`~/.local/bin/himalaya`).
- **Skills**: Ponytail & Caveman active in `C:\Users\USER\.agents\skills\` with **ultra** mode for BUFFY only (user request 2026-08-03). rtk & headroom also installed as skills there. **UPDATE 2026-09-23**: skill **`jagoai-course-authoring`** (workflow pengisian modul/course jamy: intake → struktur → copywriting field CourseEditor → video YouTube wajib verifikasi embed → pitfall API) & **`jagoai-school-dev`** (276 entri konvensi dev jamy, format kuis `answerIndex`/`passingScore`/`maxAttempts`, resep tes API) sudah dipasang dari bundle `hermes-knowledge-export/skills-flat/` — load via skill tool saat mengerjakan course/modul jamy.
- **MCP terpasang di Hermes (2026-10-09)**: `roblox` (stdio, mcp.bat), `kroomboxpanel` (https panel.kroombox.com/api/mcp/sse, Bearer `${MCP_KROOMBOXPANEL_API_KEY}`), dan **`canva`** (HTTP `https://mcp.canva.com/mcp`, OAuth 2.1 + Dynamic Client Registration; entry katalog Nous-approved `optional-mcps/canva/manifest.yaml`). Canva menyediakan tool cari/buat/edit/resize/export desain, brand kit, asset, komentar. **Login OAuth SELESAI 2026-10-09** (approve di browser, token di `auth.json`) dan **terverifikasi jalan**: `list_brand_kits` → 1 brand kit (`kAFZwmwOCR0`), `search_designs` → desain terbaru akun terbaca. Batas plan: resize & brand kit butuh Pro+, autofill butuh Enterprise. Catatan: **Canva Dev MCP** itu beda — paket lokal `npx -y @canva/cli@latest mcp` (10 tool dokumentasi Apps SDK, tanpa login), untuk membangun aplikasi Canva.
- **PENTING — Jangan ubah agent lain**: Konfigurasi milik Claude Code (`.claude/`, tracker `.claude/.caveman-active` & `.ponytail-active` — kembali `full`), Hermes (`.hermes/`), dan `CLAUDE.md` global TIDAK BOLEH diubah/dijalankan (`rtk init`, dll). Semua setup skill/mode (rtk, headroom, caveman, ponytail ultra) HANYA untuk Buffy.
- **Pipeline alur (UPDATE 2026-11-12)**: Tidak ada lagi proxy LLM lokal. Hermes memakai 9router langsung (`model.base_url` di `config.yaml`, kunci dari env), Claude Code memakai kredensial langganan sendiri di `~/.claude/.credentials.json`. Setiap perintah terminal tetap dibungkus rtk untuk hemat token.
- **Buffy (Freebuff)**: Semua perintah terminal yang dijalankan Buffy WAJIB dibungkus `rtk` (hemat token konteks). Headroom proxy TIDAK memotong traffic Buffy (inference di server Freebuff, bukan lokal) — hanya berlaku untuk client LLM lokal (Claude Code/Hermes).

## Terkait

[[Konvensi Kerja]] · [[Panel Kroombox]] · [[Kuota cbai]]


## Claude Code: akun Pro tidak terpakai karena env router (2026-11-10)

Gejala: sudah login Google (akun `indosantuy363@gmail.com`, organisasi bertipe `claude_pro`)
tetapi Claude Code tidak bisa dipakai.

Sebabnya bukan login, tetapi dua sumber env yang menimpa autentikasi langganan:

- `~/.claude/settings.json` punya blok `env` berisi `ANTHROPIC_BASE_URL` ke router lokal
  `http://127.0.0.1:20128/v1` plus `ANTHROPIC_AUTH_TOKEN` dan nama model kustom
  (`cc/claude-opus-5`). Router itu sedang mati, jadi setiap permintaan gagal.
- Variabel lingkungan Windows `HKCU\Environment\ANTHROPIC_BASE_URL` juga diisi
  `http://localhost:8787` (proxy headroom), yang menimpa lagi.

Perbaikan yang dilakukan: blok `env` di `settings.json` dikurangi sampai hanya menyisakan
`CLAUDE_CODE_DISABLE_ALTERNATE_SCREEN` (cadangan: `settings.json.bak-20261110`), dan
`ANTHROPIC_BASE_URL` dihapus dari env pengguna Windows. Bukti: `claude -p` menjawab normal
tanpa proxy.

Kalau router 9router ingin dipakai lagi, kembalikan cadangan `settings.json.bak-20261110`
lalu pasang ulang `ANTHROPIC_BASE_URL` di env pengguna.


## Claude Code: skill dipasang 2026-11-10

Sebelumnya `~/.claude/skills` hanya berisi 13 skill bawaan tersinkron (docx, pdf, pptx, xlsx,
browser, deep-research, dst); ponytail dan caveman belum ada.

Sekarang 208 SKILL.md: 13 bawaan + **195 hasil salin** dari
`C:\Salman\AI Agent\hermes-knowledge-export\skills-flat\` (176) ditambah caveman dan
ponytail beserta turunannya dari `agents-skills\` (caveman, caveman-commit/compress/help/
review/stats, ponytail, ponytail-audit/debt/gain/help/review).

Dua nama kembar dengan skill bawaan (`pdf`, `computer-use`) dibuang salinan Hermes-nya supaya
yang dipakai versi resmi Anthropic; tidak ada lagi nama skill kembar.

ponytail dan caveman disetel **ultra sebagai default** di berkas terpasang
(`~/.claude/skills/ponytail/SKILL.md` baris 17 dan tabel Intensity, `caveman/SKILL.md` baris 5
dan 17). Bukti: probe `claude -p` menjawab ponytail ultra dan caveman ultra, dan tidak ada lagi
label default `full` yang tertinggal.

Skill baru terbaca pada sesi Claude Code yang dibuka setelah ini.

## codebase-memory-mcp (2026-11-10)

MCP graf pengetahuan kode dari `DeusData/codebase-memory-mcp`, dipasang di Claude Code lewat plugin (keputusan pemilik: MCP saja, tanpa hook dan skill):
`claude plugin marketplace add DeusData/codebase-memory-mcp` lalu `claude plugin install codebase-memory@codebase-memory` (scope user, versi 0.12.1).
Isi plugin hanya `.mcp.json`: server `codebase-memory-mcp` dijalankan `npx -y codebase-memory-mcp@0.12.1`. Tidak ada hook, skill, atau profil subagent.
Indeks disimpan di `~/.cache/codebase-memory-mcp/`. Installer lengkap `install.ps1` sengaja tidak dipakai karena memasang hook di Claude Code. Defender bisa menandai binary-nya sebagai `Wacatac.B!ml`, dan menurut README itu positif palsu.


## codebase-memory-mcp (graf kode untuk agen) 2026-11-10

Sumber: https://github.com/DeusData/codebase-memory-mcp (MIT, backend C, 17 tool MCP).
Graf pengetahuan kode lokal: simbol, pemanggil, dependensi, dokumen, infra. Tidak butuh API key.

Terpasang:

    biner        C:\Users\USER\.local\bin\codebase-memory-mcp.exe (0.12.1)
                 salinan di %LOCALAPPDATA%\Programs\codebase-memory-mcp\
    MCP Hermes   nama server `codebase-memory`, 17 tool, terdaftar di
                 %LOCALAPPDATA%\hermes\config.yaml
    skill        %LOCALAPPDATA%\hermes\skills\codebase-memory\SKILL.md
    indeks uji   C:/Salman/PROJEK/aiones-boards (mode fast): 9.821 simpul, 18.580 sisi

Catatan pemasangan: `install.ps1 --skip-config` dipakai supaya tidak menulis konfigurasi agen
lain. `codebase-memory-mcp install --clients=hermes -y` berhasil memasang SKILL.md tetapi
gagal menulis config.yaml (berkas 46 KB, ditolak), jadi server didaftarkan lewat
`hermes mcp add codebase-memory --command <biner>` yang memverifikasi 17 tool saat itu juga.
Hook `pre_llm_call` tidak terpasang; panduan sudah dibawa skill-nya, jadi tidak diperlukan.

Tool baru terbaca pada sesi Hermes berikutnya, atau `/reload-mcp`.
Perintah berguna: `codebase-memory-mcp cli index_repository --repo-path <dir> --mode fast --persistence true`,
`codebase-memory-mcp cli list_projects`, `... cli search_graph --project <nama> --query <teks>`.
