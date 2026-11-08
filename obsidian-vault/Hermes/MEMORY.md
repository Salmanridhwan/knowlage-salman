---
project: hermes
tipe: cermin
status: otomatis
tanggal: 2026-11-02
disensor: tidak
---

<!-- CERMIN OTOMATIS dari memory Hermes. Jangan diedit di sini. -->

# MEMORY

Memori penuh pindah ke vault: C:\Salman\Vault\Hermes\Memori Lengkap (Pindahan).md (bagian MEMORY). Fakta baru → tulis ke catatan vault bertopik (0-INDEX), bukan ke store ini. Radar Claude Startups: cron 32fce33ba074 harian 09:00.
§
Roblox 'Grow a Crabs for War': C:\Salman\PROJEK\RobloxGames\firstgame, place 102115031390106, belum di-Save. Sync disk→Studio via HTTP bridge :8765 (bukan Rojo; listener lama dari sesi sebelumnya bisa tetap memegang port). Studio penulis tunggal + Ctrl+S oleh profil default. Agen paralel: board kanban `grow-a-crabs`, profil balance/server/ui/qa/docs kerja di .worktrees/<task> branch wt/*. Balance offline: `python tests/offline/run_combat.py`. Log Studio hanya menampung warn, bukan print klien.
§
Roblox Studio hazard: `require` modul server (Data→ProfileStore) di datamodel EDIT melempar `BindToClose can only be called on the server` SECARA ASINKRON (dari task.spawn, ~detik setelah tes tercetak) → dialog "Exception Hit" → skrip & handler MCP Edit mati ("Target is not reachable"). Tes modul server tanpa Play: buat ModuleScript sementara di SIBLING yang sama (bukan Clone — Clone merusak script.Parent.Data; require instance asli mengembalikan kode lama dari cache sandbox tanpa error), dan stub baris `require(script.Parent.Data)` via string.gsub kalau fungsi yang diuji tidak menyentuh Data.
§
Roblox Studio hazard: exception tak tertangkap saat Play memunculkan dialog "Exception Hit" yang MENGHENTIKAN semua skrip — sesi terlihat Play aktif padahal Players=0, tanpa log boot, dan start_stop_play(false) dibalas "Start play hasn't finished yet". Bisa ditutup otomatis: computer_use capture mode=ax → cari element "ExceptionPopupView" → klik button "Stop" di dalamnya. Jangan pakai `:GetFullName()` pada hasil require() (itu table, bukan Instance) — penyebab macet 2026-11-01. Semua harness pakai warn() (print tidak selalu masuk log disk).
§
Cron b6e6549dd78a "Standup harian absen.kolab.top (23:59)": weekdays 23:59 WIB, deliver telegram:5305322467, context_from e993fdc0da02 (distilasi Jurnal 21:00). Prosedur + kontrak API portal ada di skill work-report-filing (references/portals.md).
