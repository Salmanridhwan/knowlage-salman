---
project: infra
tipe: panduan
status: aktif
tanggal: 2026-11-28
---

# mpv Crash RADV Linux

`mpv` di laptop ini (Omarchy, kernel `7.2.15-1-omarchy`, GPU Radeon 610M `1002:1506`) crash di dalam driver Vulkan Mesa (RADV), bukan di kode mpv. Pada 27 Nov 2026 tercatat 11 core `mpv` dalam satu hari, semuanya `SIGSEGV / SEGV_MAPERR` dengan alamat fault `0x6710000066e0` dan `ip` `libvulkan_radeon.so+0x2fb45a` (fungsi mulai `+0x2fb220`); 10 di antaranya tanda tangannya identik walau videonya beda dan ASLR berubah.

## Kenapa ini bukan bug Omarchy

Omarchy hanya mengirim paket. Fault ada di `libvulkan_radeon.so` (paket `vulkan-radeon 1:26.2.5-1`, `mesa 1:26.2.5-1`) pada thread `vo`, saat mpv meng-copy blok data lewat pointer yang menunjuk alamat tak terpetakan. Tidak ada frame kode mpv di stack.

Konfigurasi yang memicu jalur ini: `/etc/mpv/mpv.conf` milik paket `omarchy-settings 4.5.0-3` berisi `hwdec=auto-safe`. Di GPU ini baris itu memilih decode video Vulkan (`Using hardware decoding (vulkan)`, `VO: [gpu-next] 1920x1080 vulkan[nv12]`), jadi RADV ikut dipakai untuk decode, bukan hanya untuk render.

## Membaca core-nya

- `coredumpctl list | grep /usr/bin/mpv` — daftar core; `coredumpctl info <pid>` untuk ringkasannya.
- `journalctl -k | grep 'segfault at'` — alamat fault + offset `libvulkan_radeon.so` (bandingkan antar core: alamat yang sama = pola bug yang sama).
- `coredumpctl dump <pid> -o core` lalu `gdb -q /usr/bin/mpv core -batch -ex 'bt'`.
- `debuginfod.archlinux.org` membalas **404** untuk build-id `libvulkan_radeon` (`417cc62e…`) dan untuk `mpv`, jadi tanpa DWARF. Frame #2 ke atas adalah noise unwinder (RADV dikompilasi tanpa frame pointer): jangan dibaca sebagai bukti korupsi stack. Paket debug Arch (`debuginfod`/`-debug`) diperlukan kalau mau stack bersimbol.

## Yang sudah dieliminasi (27 Nov 2026)

OOM (tidak ada `oom-kill` atau kegagalan alokasi pada jam crash; 2,9 GB RAM bebas, swap 11 GB utuh), file rusak (tiga MP4 lolos `ffprobe`, decode-only selesai), perubahan paket (tidak ada pemasangan setelah 24 Nov), dan fault GPU sisi kernel (tanpa ring timeout atau page fault `amdgpu`). Tidak tereproduksi: pemutaran penuh dengan konfigurasi stok exit 0, mode pseudo-gui exit 0, 40 seek acak dengan `hwdec=vulkan` bersih.

## Kalau berulang

- Lapor ke GitLab `mesa/mesa` (komponen RADV + video): sertakan `coredumpctl dump <pid> -o core`, alamat fault `0x6710000066e0`, offset `+0x2fb45a` / pemanggil `+0x2df849`, `vulkan-radeon 1:26.2.5-1`, GPU `1002:1506`.
- Jalan pintas yang belum diverifikasi: `hwdec=no` di `~/.config/mpv/mpv.conf`, atau `mpv --vo=gpu --gpu-api=opengl` (menghindari RADV).
- Meredam notifikasi desktop untuk mpv saja: `omarchy-crash-mute '/usr/bin/mpv'`, dibatalkan dengan `omarchy-crash-mute '/usr/bin/mpv' off`.

## Batas

Tidak ada data yang hilang saat crash: mpv hanya pembaca file, dan MP4 sumber tetap utuh. Pemicunya belum diketahui — semua crash terjadi saat mpv memutar MP4 Remotion yang baru dirender dengan Chromium/Remotion aktif di dekatnya, tetapi itu petunjuk kondisi, bukan sebab.

## Terkait

[[Perkakas Lokal]] · [[Struktur Proyek Linux]]
