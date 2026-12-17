---
tipe: proyek
proyek: Bot Trading
tanggal: 2026-12-16
---

# Bot Trading — CariCuan

Aplikasi desktop CariCuan dari repo [AISemut-DigitalProd/assetku](https://github.com/AISemut-DigitalProd/assetku), dipasang di Mac untuk menguji bot individual dan tim dengan Binance Spot Testnet. Web terminal menggunakan server produksi; koneksi bursa para trader tetap Testnet. Kata “live” pada alamat server tidak berarti akun bursa memakai uang riil.

## Mulai membaca

- [[Evaluasi 100 Posisi WR26 dan WR3 2026-12-17]] — 100 posisi pertama di Testnet, rincian biaya, hasil per tim dan jurnal transaksi.
- [[Status Bot Trading 2026-12-16]] — keadaan akhir perbaikan, pemasangan, pengujian dan deployment.
- [[Deployment CariCuan dan MCP Shared 2026-12-16]] — commit aktif, release, remote baru dan prosedur MCP yang terbukti.
- [[Agent Trading Pusat 2026-12-16]] — model/memori bersama untuk seluruh AI trading.
- [[Peningkatan Kualitas Trading 2026-12-16]] — jurnal posisi, filter entry/biaya, exit adaptif dan alat pembanding.
- [[Status Bot Trading 2026-12-14]] — snapshot historis tim, pair, dan kondisi AI.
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
| Checkout perbaikan lama | `/Users/irbaaa/.codex/worktrees/lead-rotation-recovery/bot-trading` |
| Branch utama saat deployment | `main`, commit `6156d7e` |
| Aplikasi terpasang | `/Users/irbaaa/Applications/CariCuan.app` |
| Server web produksi | `https://caricuan.yanto.top` |
| State native lokal | `~/Library/Application Support/CariCuan/bot_state.json` |
| Repo vault | `/Users/irbaaa/Documents/Obsidian/knowlage-salman` |
| Folder yang dibuka sebagai vault | `/Users/irbaaa/Documents/Obsidian/knowlage-salman/obsidian-vault` |

Kode fitur 0c618dd dan perbaikan packaging 6156d7e sudah dipush. Frontend/API berhasil dideploy melalui MCP, release `rel_1797406234306_84r7y` ACTIVE dengan health HTTP 200. Native terbaru sudah dipasang. Pembukaan dan uji end-to-end native terhadap server baru belum diverifikasi. WR 60% belum terbukti.

## Batas operasional terakhir

Tetap Binance Spot Testnet. Pengguna sudah meminta build/pemasangan app dan redeploy pada 16 Desember, dan keduanya selesai sesuai status di atas. Jangan menutup posisi untuk memaksa rotasi atau menganggap pekerjaan update sebagai izin mengubah bot dan batas risiko. Tidak ada API key, secret, token sesi, atau isi Keychain yang disalin ke vault. Lihat [[Serah Terima Bot Trading]] untuk batas dan langkah berikutnya.

Catatan ini adalah ringkasan terkurasi, bukan transkrip mentah. Riwayat lama yang tidak punya bukti hasil diperjelas sebagai permintaan atau pembahasan. Angka operasional diberi waktu snapshot dan bisa berubah setelah dicatat.
