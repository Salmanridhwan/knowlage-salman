---
project: infra
tipe: panduan
status: aktif
tanggal: 2026-11-21
---

# Spotify Adblock Linux

Spotify di laptop ini paket native Arch (`/opt/spotify/spotify`, versi `1.3.8.620`, paket `spotify 1:1.3.8.620-1`; `/usr/bin/spotify` hanya wrapper bash). Iklan diblokir dengan `abba23/spotify-adblock` lewat `LD_PRELOAD`, bukan Spicetify (Spicetify mem-patch `/opt/spotify` → butuh sudo, dan extension adblockify tetap meloloskan iklan audio antar lagu).

## Berkas

| Berkas | Isi |
| --- | --- |
| `~/.local/lib/spotify-adblock.so` | artifact rilis v1.1.1, 1.662.960 byte, sha256 `4b9b9119…` |
| `~/.config/spotify-adblock/config.toml` | wajib berisi `allowlist` (75 entri) + `denylist` (5 entri: ads, ad-logic, gabo-receiver-service) |
| `~/.local/bin/spotify-adblock` | launcher `exec env LD_PRELOAD="$HOME/.local/lib/spotify-adblock.so${LD_PRELOAD:+:$LD_PRELOAD}" /usr/bin/spotify "$@"` |
| `~/.local/share/applications/spotify.desktop` | override launcher: `Exec=env LD_PRELOAD=/home/salman/.local/lib/spotify-adblock.so /usr/bin/spotify --uri=%u` |

## Aturan yang tidak boleh dilanggar

`.so` v1.1.1 mendeserialisasi config ke struct `Config { allowlist: RegexSet, denylist: RegexSet }` tanpa serde default. Config gaya branch master (hanya `denylist`) memicu:

```
panicked at src/config.rs:27:33: Failed to parse config .../config.toml:
TOML parse error at line 1, column 1 | denylist = [ | ^ missing field `allowlist`
```

Panic itu terjadi di dalam `LazyLock` hook `getaddrinfo`, jadi `abort()` → SIGABRT menimpa setiap proses yang mewarisi `LD_PRELOAD`. Ini bukan crash Spotify saja: `curl` juga mati 0,3 detik setelah DNS lookup pertama (21 Nov 2026, 5 sesi diagnosa coredump).

Jangan menghapus `allowlist`. Kalau perlu menambah blokir, tambahkan entri di `denylist`.

## Verifikasi

- Config terbaca: `tomllib` harus menemukan dua kunci (`allowlist`, `denylist`) tanpa error.
- Proses hidup: `pgrep -af spotify`, `hyprctl clients -j` memuat class `Spotify`.
- Iklan diblokir: log hook memuat `[-] cef_urlrequest_create: https://gew4-spclient.spotify.com/ad-logic/prefetch`.
- Uji LD_PRELOAD tidak merusak proses lain: `LD_PRELOAD=$HOME/.local/lib/spotify-adblock.so curl -sS -o /dev/null -w '%{http_code}' https://api.spotify.com/` → `301`. Kalau abort, config rusak.

## Rollback

`rm ~/.local/share/applications/spotify.desktop` → ikon kembali ke launcher biasa. Bersih total: hapus juga `~/.local/lib/spotify-adblock.so` dan `~/.config/spotify-adblock/`. Config lama yang hanya denylist disimpan sebagai `config.toml.bak.denylist-only`.

## Batas

Iklan audio antar lagu dan request `ad-logic` diblokir; banner/upsell di UI (bagian JS app) kadang masih muncul. Ini tidak membuka fitur Premium: forced shuffle, jumlah skip, dan kualitas audio tetap seperti akun free. Kalau `~/.cache/spotify/pending/*.lock` menumpuk setelah crash beruntun, hapus lock basi sebelum launch.

## Terkait

[[Perkakas Lokal]]
