---
tipe: proyek
proyek: Bot Trading
tanggal: 2026-12-14
---

# Bot Trading — CariCuan

Aplikasi desktop CariCuan dari repo [robbihen/assetku](https://github.com/robbihen/assetku), dipasang di Mac untuk menguji bot individual dan tim dengan Binance Spot Testnet. Web terminal menggunakan server produksi; koneksi bursa para trader tetap Testnet. Kata “live” pada alamat server tidak berarti akun bursa memakai uang riil.

## Mulai membaca

- [[Status Bot Trading 2026-12-14]] — snapshot terbaru, tim, pair, dan kondisi AI.
- [[Riwayat Pekerjaan Bot Trading]] — rangkuman seluruh tahapan percakapan dan keputusan.
- [[Matriks Pengujian Bot Trading]] — kombinasi strategi, engine, timeframe, dan tim.
- [[Serah Terima Bot Trading]] — batas kewenangan, kode yang siap, pengujian, dan langkah berikutnya.
- [[Pemulihan Rotasi Lead AI]] — diagnosis model dan rotasi yang sudah dipulihkan pada runtime.
- [[Perluasan Pair dan Hambatan Entry]] — 32 pair dan perubahan source yang belum diaktifkan.
- [[Perbaikan Timeframe Candle dan Hybrid]] — detail patch dan batas aktivasi.

## Lokasi di Mac

| Komponen | Lokasi |
| --- | --- |
| Checkout utama | `/Users/irbaaa/Project/bot-trading` |
| Checkout perbaikan terbaru | `/Users/irbaaa/.codex/worktrees/lead-rotation-recovery/bot-trading` |
| Branch perbaikan | `codex/lead-rotation-recovery` |
| Aplikasi terpasang | `/Users/irbaaa/Applications/CariCuan.app` |
| Server web produksi | `https://caricuan.yanto.top` |
| State native lokal | `~/Library/Application Support/CariCuan/bot_state.json` |
| Repo vault | `/Users/irbaaa/Documents/Obsidian/knowlage-salman` |
| Folder yang dibuka sebagai vault | `/Users/irbaaa/Documents/Obsidian/knowlage-salman/obsidian-vault` |

Checkout utama terakhir diperiksa bersih pada commit `4088d8d`. Perbaikan terbaru masih berupa perubahan lokal di worktree; belum dipush dan belum dipasang. Jangan menafsirkan build berhasil sebagai bukti bahwa engine baru sudah aktif.

## Batas operasional terakhir

Tetap Binance Spot Testnet. Jangan stop/pause/restart bot atau aplikasi, jangan menutup posisi untuk memaksa rotasi. Aktivasi binary desktop baru menunggu perubahan instruksi tersebut. Tidak ada API key, secret, token sesi, atau isi Keychain yang disalin ke vault.

Catatan ini adalah ringkasan terkurasi, bukan transkrip mentah. Riwayat lama yang tidak punya bukti hasil diperjelas sebagai permintaan atau pembahasan. Angka operasional diberi waktu snapshot dan bisa berubah setelah dicatat.
