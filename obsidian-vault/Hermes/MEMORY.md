---
project: hermes
tipe: cermin
status: otomatis
tanggal: 2026-12-10
disensor: tidak
---

<!-- CERMIN OTOMATIS dari memory Hermes. Jangan diedit di sini. -->

# MEMORY

Salman's laptop (Omarchy/Arch, nvme0n1): bootloader = Limine 12 managed by limine-entry-tool + limine-snapper-sync, ESP for Omarchy = nvme0n1p5 mounted at /boot (root-only, umask 0077), LUKS+btrfs nvme0n1p6. Windows 11 on nvme0n1p3 with its own ESP nvme0n1p1 (label SYSTEM_DRV, holds bootmgfw.efi). Secure Boot off.
§
On Salman's machine the agent's terminal has no sudo credentials (password required, no polkit agent running), so root-level changes must be handed off as one idempotent script the user runs with `sudo bash <path>`, logging via `exec > >(tee <home>/<task>.log)` so the agent can read the result afterwards.
§
Windows NTFS partition (nvme0n1p3, label Windows-SSD) is not in fstab, but mounts read-only without sudo via `udisksctl mount -b /dev/nvme0n1p3 --options ro` → /run/media/salman/Windows-SSD (udisks2 + kernel ntfs3; ntfs-3g not installed; no polkit agent needed for this). Mount is temporary, gone after reboot/logout.
§
Obsidian vault: /home/salman/Documents/Obsidian Vault (ex C:\Salman\Vault). Windows project folders -> /home/salman/Projects.
§
Omarchy docker: docker.service active + `salman` sudah anggota grup `docker` (21 Nov 2026). Binary `sg` tidak ada; sesi shell yang dibuka sebelum usermod (termasuk terminal agent) harus membungkus perintah: `newgrp docker -c 'docker ps'`.
§
Spotify = paket native Arch (/opt/spotify) + spotify-adblock via override ~/.local/share/applications/spotify.desktop (LD_PRELOAD=~/.local/lib/spotify-adblock.so). config.toml ~/.config/spotify-adblock/ WAJIB punya allowlist DAN denylist (denylist saja = SIGABRT). Rollback: hapus override desktop.
§
Hermes cron jalan di Linux (~/.hermes/scripts, jobs di .hermes/cron/jobs.json, 6 job sejak 21 Nov 2026). Provider default Hermes = cbai lewat 9router lokal :20128 yang TIDAK auto-start (tak ada unit systemd); kalau mati, cron gagal 'RuntimeError: Connection error' dan Jurnal ikut kosong. Nyalakan: 9router -n --skip-update -l.
§
Laptop ini TIDAK punya cron/crontab; penjadwalan berkala pakai systemd user unit (~/.config/systemd/user/*.service + *.timer, aktif hanya saat sesi login). Contoh: trading-bot-paper.timer (~/Projects/trading-bot), di-disable 30 Nov 2026.
