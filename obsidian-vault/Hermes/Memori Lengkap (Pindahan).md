---
project: hermes
tipe: arsip
status: permanen
tanggal: 2026-11-01
disensor: tidak
---

# Memori Lengkap Hermes (Pindahan dari store internal)

Store memory Hermes dikosongkan 2026-11-01 sesuai permintaan pemilik; file ini sumber utamanya. Catatan: `MEMORY.md` dan `USER.md` di folder ini adalah cermin otomatis dan akan tetap tipis mulai sekarang. Fakta baru yang tahan lama ditulis ke catatan bertopik, bukan ke cermin.

## Profil & preferensi pemilik (dulunya store 'user')

- Bahasa Indonesia; balas dalam Bahasa Indonesia. Pesan singkat & imperatif.
- Salman Ridhwan Qomarudin (NIM 607012430004), D3 SI Univ. Telkom. Proyek: AquSmartPonik + ApexPulse (+ JagoAI, lihat [[JagoAI Academy]]). No .docx, raw text.
- UI profesional: pakai ikon Bootstrap (bi-*) daripada emoji, agar bersih dan profesional (halaman login, dashboard, dsb).
- Workflow: plan→.hermes/plans/→eksekusi. Pilihan tersederhana. Bertahap (Fase 0,1...). Over-engineered→sederhanakan. Duplikat/kosong→hapus.
- UI: kartu putih (#fff, border #e2e8f0), AquSmartPonik=emerald. Kartu statistik TANPA hover, klik→drill-down. Backend didahulukan daripada UI.
- QA JagoAI Academy: log tester per baris (ID + deskripsi), perbaikan 1-per-1. Sering commit+push ke main. Bug 'aman' hanya setelah user cek live. **Verifikasi selalu tugas user (2026-10-08): selesai fix → lapor + langkah cek manual; JANGAN cek sendiri (browser/puppeteer/skrip uji baru) kecuali diminta.**
- Gaya naskah (esai/dokumen/modul Indonesia): JANGAN pakai titik koma (;) dan em dash (—). Sitasi ganda naratif ("A (2026) dan B (2021)"), bukan "(A, 2026; B, 2021)". Rewrite kalimat pendek / koma / kata sambung.
- PIC/Koord tim Satgas CariCuan aipinter.in (jualan ebook AI). Detail: ~/notes/jobdesk-satgas-caricuan-aipinter.md

## Catatan kerja (dulunya store 'memory')

- taskkill di bash Windows: `taskkill /F /PID <pid>`. `UID` readonly bash.
- Workflow: kode→build→verify→report. NO auto-commit. Hard refresh wajib.
- Live jamy: jagoai-academy-api (academy.jagoai.dev). Pengetahuan proyek di vault C:\Salman\Vault (0-INDEX.md); AGENTS.md tipis by design.
- Peran: Asprak PABW — 13 pertemuan (Modul 0–12), proyek induk Inventaris Barang, PC lab + Laragon (Laravel 13 butuh PHP 8.3+). Naskah 1 file PRAKTIKAN, diserahkan PDF. Prosa modul tanpa titik koma dan tanpa calque Inggris. Detail: skill pabw-praktikum.
- Proyek aktif: esai 5th IYC 2026 (Agriculture, BESTARI) — C:\Salman\KULIAH\Lomba\5th-IYC-2026, basis 03-referensi\00-basis-pengetahuan-5thIYC.md. Riset dulu.
- Panel Kroombox via MCP 'kroomboxpanel', akun gzzzefan@gmail.com. Deploy: push GitHub → kroombox_run_cicd_pipeline(site_id). Aiones Boards (ex-ApexPulse): C:\Salman\PROJEK\aiones-boards, repo Salmanridhwan/ApexPulse, site s_1790915455396_8x6iu port 5027 → app-boards.aiones.app. Login2: lihat vault.
- Roblox 'Grow a Crabs for War': C:\Salman\PROJEK\RobloxGames\firstgame, place 102115031390106. Sync disk→Studio via HTTP :8765 + sync_manifest.json (bukan Rojo). Script suntikan execute_luau saat Play tak dieksekusi; sisipkan di Edit lalu Play. Balance diuji TANPA Studio: `python tests/offline/run_combat.py`. Print klien tak masuk log Studio — hanya warn.
- 9Router cbai: header X-Conversation-* wajib; reapply-cbai-patch.js tiap update 9router lalu restart. 11128=header absen, 11140=blokir Tencent. hosts pin www.codebuddy.ai→43.174.57.1. Default model ocg/deepseek-v4.1-flash@praktikum.
- vision_analyze sering menolak gambar walau file ada — minta deskripsi teks.
- Design system v2: card=rounded-3xl, btn/badge/input=rounded-xl; 4 warna solid, TANPA gradien. Modal z-[1100], tag rounded-lg.
- buddy-proxy autoclaim Qoder: WSL /root/buddy-proxy systemd + task Win 'buddy-proxy-autoclaim' (berjendela 08:55 + jaring 13:05/19:35, laptop 6GB). QODER_UMID_BIN=runtime-info.exe; login desktop TIDAK wajib (ridhwan04 auto-claim 11-01). 4 akun global: uyat25+ridhwan04 ada item harian; isal24+xialaw01 belum (kemungkinan gating umur akun). Loop 10mnt ≥09:30, 1 akun/tick. Detail: vault [[Autoclaim Qoder]].

## Status pendaftaran program startup (dipindah dari sesi 31 Okt–1 Nov)

Lihat [[Claude Startups]] untuk materi aplikasi, radar cron, dan jalur paralel (AWS Activate, Google, Campus).

Terkait: [[0-INDEX]] · [[JagoAI Academy]]
