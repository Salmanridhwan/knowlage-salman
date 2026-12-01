---
project: infra
tipe: panduan
status: aktif
tanggal: 2026-11-30
---

# Layout Monitor Omarchy

Cara mengatur posisi monitor eksternal di Omarchy/Hyprland supaya kursor bisa menyeberang, dan skrip `monitor-layout` yang dipasang 30 Nov 2026.

## Prinsip

- Hyprland tidak punya panel "drag & drop" seperti Windows. Tata letak = pasangan koordinat di `~/.config/hypr/monitors.lua`, yang dimuat setelah default Omarchy (`require("default.hypr.omarchy")` di `hyprland.lua`).
- Kursor hanya bisa menyeberang di sisi dua monitor yang benar-benar bersentuhan, jadi posisi `(x,y)` monitor kedua = arah monitor itu berada secara fisik.
- **Angka posisi memakai piksel logis** (sudah dibagi scale). Laptop `eDP-1` 1920x1080 scale 1.25 → lebar logis **1536**, bukan 1920. Salah hitung = monitor tumpang tindih atau ada celah yang tak bisa dilewati kursor.

## Keadaan di laptop ini

| Monitor | Resolusi | Scale | Logis | Posisi |
| --- | --- | --- | --- | --- |
| `eDP-1` (layar laptop) | 1920x1080 | 1.25 | 1536x864 | `0x0` |
| `HDMI-A-1` (Samsung) | 1920x1080 | 1 | 1920x1080 | `1536x0` (kanan) |

Tinggi logis berbeda (864 vs 1080). Kalau ingin kursor bisa menyeberang di seluruh tinggi layar, sejajarkan tengahnya: laptop `position = "0x108"`, eksternal tetap `0x0`.

## Skrip `monitor-layout`

`~/.local/bin/monitor-layout` (bash + `jq`, 4.953 B) membaca `hyprctl monitors all -j`, menghitung ukuran logis, lalu menulis `~/.config/hypr/monitors.lua` dan `hyprctl reload`.

```bash
monitor-layout                     # tampilkan susunan sekarang
monitor-layout apply kanan|kiri|atas|bawah|auto
monitor-layout current <layout>    # exit 0 kalau susunan itu yang aktif (dipakai tanda centang menu)
monitor-layout --dry-run <layout>  # cetak config hasil generate, tidak menulis
```

- `apply` menyimpan backup `~/.config/hypr/monitors.lua.bak.<epoch>` sebelum menulis, dan menaruh penanda `-- Arrangement is managed by monitor-layout (Setup > Display Layout)` di berkas.
- Hanya mendukung satu monitor internal + satu eksternal; tanpa keduanya keluar dengan `exit 2`.

## Entri menu

`~/.config/omarchy/extensions/omarchy-menu.jsonc` baris 32–37:

```jsonc
"setup.display": {"label":"Display Layout","when":"omarchy-hw-external-monitors"},
"setup.display.kanan": {"label":"External on Right","checked":"monitor-layout current kanan","action":"monitor-layout apply kanan"},
"setup.display.kiri":  {…}, "setup.display.atas": {…}, "setup.display.bawah": {…}, "setup.display.auto": {…}
```

Menu Omarchy memakai JSONC: id bertitik menentukan induk, `checked` = perintah shell yang exit 0 → tanda ✓.

## Verifikasi

```bash
hyprctl monitors -j | jq -r '.[] | "\(.name) \(.width)x\(.height) scale=\(.scale) pos=\(.x),\(.y)"'
hyprctl reload && hyprctl configerrors      # harus kosong
```

Uji 30 Nov: `monitor-layout apply kiri` → `eDP-1 1920x0`, `HDMI-A-1 0x0`, `configerrors` kosong; lalu dikembalikan ke `kanan` (`eDP-1 0x0`, `HDMI-A-1 1536x0`).

Coba tanpa menyimpan (berlaku sampai reload/restart):

```bash
hyprctl keyword monitor "HDMI-A-1,1920x1080@60,0x0,1"
hyprctl keyword monitor "eDP-1,1920x1080@60,1920x0,1.25"
```

## Jebakan

- Mode mirror dan mematikan layar laptop jangan lewat `monitors.lua`: pakai `omarchy hyprland monitor internal mirror toggle` atau `omarchy hyprland monitor internal off`.
- Empat susunan siap pakai (angka logis): kanan `eDP 0x0` + `HDMI 1536x0`; kiri `HDMI 0x0` + `eDP 1920x0`; atas `HDMI 0x0` + `eDP 0x1080`; bawah `eDP 0x0` + `HDMI 0x864`.
- Jangan mengedit `$OMARCHY_PATH` (`/usr/share/omarchy`); override hanya di `~/.config/`.

## Terkait

[[Shortcut Omarchy]] · [[Perkakas Lokal]] · [[Struktur Proyek Linux]]
