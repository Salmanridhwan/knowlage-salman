---
project: infra
tipe: panduan
status: aktif
tanggal: 2026-10-28
---

# Roblox di Laptop Ini

Catatan pemulihan klien dan setelan grafis untuk laptop ini.

## Isi lengkap (dipindah dari AGENTS.md 2026-10-28)

- **Roblox Player (2026-10-10)**: shortcut `C:/Users/USER/OneDrive/Desktop/Roblox Player.lnk` → `%LOCALAPPDATA%\Roblox\Versions\version-<hash>\RobloxPlayerBeta.exe` (path versi ikut berubah tiap update). Gejala "klik shortcut tidak ada reaksi": kalau `AppSettings.xml` (144 B) hilang dari folder versi itu, exe **langsung keluar dengan kode 1 tanpa menulis log apa pun**; tambalnya cukup copy dari folder versi lain di `Versions/`. Penyebab file hilang = instalasi tidak selesai karena unduhan `https://setup.rbxcdn.com/version-<hash>-RobloxApp.zip` (±138 MB) gagal `HttpError: NetFail` (lewat Cloudflare WARP yang aktif, DNS `127.0.2.2`, throughput cuma ~34–200 KB/s). Log: `%LOCALAPPDATA%\Roblox\logs\` (log hanya dibuat kalau exe benar-benar start) + `Roblox/RobloxPlayerInstaller/InstallerInfo.log`. Jangan biarkan beberapa installer jalan bersamaan (itu yang meninggalkan instalasi separuh). **Spesifikasi laptop (2026-10-10)**: Ryzen 3 7320U + iGPU Radeon 610M, RAM terlihat cuma 5,88 GB (2,1 GB diambil UMA iGPU), Chrome/node/freebuff sering menyisakan < 500 MB → klien Roblox 0.742 pernah 6× `LowMemoryWarning` (Lua app dibunuh = freeze). Diagnosa perf tanpa alat tambahan: log klien memuat event ke `ecsv2.roblox.com/pe?…` berisi `qualityLevel`, `renderGPUMs`, `presentVariance`, `averageFPS`, `memMB` — patokan bottleneck (nilai normal: kualitas ≤3, renderGPUMs < 16 ms). Ping ke `apis.roblox.com` via WARP (keluar colo SIN) ≈ 394 ms, jadi "render lambat" di laptop ini hampir selalu GPU/RAM, bukan sinyal. **Setelan yang dipasang 2026-10-10**: `%LOCALAPPDATA%\Roblox\GlobalBasicSettings_13.xml` dipatok manual → `GraphicsQualityLevel=1`, `SavedQualityLevel=1` (token), `FramerateCap=30`; cadangan di `GlobalBasicSettings_13.xml.bak-20261010`. Catatan: tidak ada key "shadow" terpisah — shadow mati otomatis di level 1. File ini ditimpa ulang oleh klien saat keluar, jadi edit HANYA saat Roblox tertutup.

## Terkait

[[Perkakas Lokal]]
