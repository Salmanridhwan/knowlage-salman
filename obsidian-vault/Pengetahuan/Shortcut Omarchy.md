---
project: infra
tipe: panduan
status: aktif
tanggal: 2026-11-29
---

# Shortcut Omarchy

Peta pintasan keyboard desktop Omarchy di laptop ini: bawaan paket plus override pribadi.

## Di mana letaknya

- `~/.config/hypr/bindings.lua` — satu-satunya file override pribadi. Dimuat setelah default Omarchy (`require("default.hypr.omarchy")` di `hyprland.lua`), dan jangan pernah mengedit `$OMARCHY_PATH` (`/usr/share/omarchy`) karena milik paket.
- Cara membaca keadaan sekarang: `omarchy menu keybindings --print` (deskripsi yang dipakai menu) dan `hyprctl binds -j`. `modmask`: SUPER=64, SHIFT=1 → SUPER+SHIFT=65, CTRL=4 → 68, ALT=8 → 72.

## Override pribadi (per 2026-11-29)

| Chord | Aksi | Cara dipasang |
| --- | --- | --- |
| `SUPER + SHIFT + A` | Hermes di terminal (`~/Work`, app-id `org.omarchy.agent`) | `o.rebind` |
| `SUPER + SHIFT + W` | WhatsApp web app (`omarchy-launch-webapp https://web.whatsapp.com/`) | `o.rebind`, menggantikan Omawrite |
| `SUPER + N` | Netflix web app (`omarchy-launch-webapp https://www.netflix.com`) | `o.bind`, chord memang kosong |

Bawaan Omarchy yang berdekatan: `SUPER+W` dan `SUPER+Q` = Close window, `SUPER+SHIFT+N` = Editor, `SUPER+CTRL+N` = Network, `SUPER+SHIFT+ALT+G` = WhatsApp, `SUPER+CTRL+W` = Background switcher, `SUPER+CTRL+ALT+W` = Toggle weather.

## Aturan menambah shortcut

- Chord yang sudah dipakai → `o.rebind(chord, "Nama", "perintah")`; `rebind` melepas bind lama dulu. Chord kosong → `o.bind(...)`. Memakai `o.bind` pada chord terpakai membuat dua aksi menempel di satu tombol.
- Backup dulu: `cp ~/.config/hypr/bindings.lua ~/.config/hypr/bindings.lua.bak.$(date +%s)`, lalu `hyprctl reload`.
- Web app sebagai target: `omarchy-launch-webapp <url>` (butuh browser Chromium; default di sini `chromium.desktop`).

## Verifikasi

- `hyprctl configerrors` harus kosong, entri baru muncul di `hyprctl binds -j` (cek `key` + `modmask`, field `shift`/`ctrl`/`alt` selalu null) dan di `omarchy menu keybindings --print`.
- Buktikan perintahnya benar-benar jalan tanpa menekan tombol: `hyprctl dispatch 'hl.dsp.exec_cmd([[omarchy-launch-webapp https://...]])'` lalu `hyprctl clients -j`; tutup window uji setelahnya.
- `wtype` TIDAK memicu keybinding Hyprland (dicoba 29 Nov dengan `-M logo -M shift -k w`, juga pada chord bawaan `Super+Shift+Alt+G`) — jangan dipakai sebagai bukti bind gagal.

## Jebakan

- Semua web app Chromium berbagi satu proses induk (WhatsApp dan Netflix bisa `pid` sama). `hl.dsp.window.close({class="chrome-web.whatsapp.com__-Default"})` menutup satu window; untuk window tertentu pakai alamatnya: `hl.dsp.window.close({window="address:0x..."})` dari `hyprctl clients -j`.
- `omarchy menu keybindings --print | grep W` ikut mencocokkan `Toggle weather`, `Background switcher`, `Omawrite`; pakai pola persis (`^SUPER \+ N `) supaya tidak salah menyimpulkan chord kosong.

## Terkait

[[Perkakas Lokal]] · [[Struktur Proyek Linux]] · [[Konvensi Kerja]]
