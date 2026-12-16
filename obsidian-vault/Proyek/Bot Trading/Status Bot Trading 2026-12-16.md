---
tipe: proyek
proyek: Bot Trading
tanggal: 2026-12-16
---

# Status Bot Trading 2026-12-16

## Status terverifikasi

- Frontend dan API produksi berhasil dideploy melalui MCP CI/CD untuk site shared CariCuan.
- Repo aplikasi sekarang [AISemut-DigitalProd/assetku](https://github.com/AISemut-DigitalProd/assetku), branch `main`. URL lama `robbihen/assetku` diarahkan GitHub ke organisasi baru.
- Commit fitur `0c618ddc086f65d75e43295d2a66397fa0341334`, lalu perbaikan packaging backend `6156d7e`.
- Release sukses `rel_1797406234306_84r7y`, dimulai 16 Desember 2026 pukul 14:30:34 WIB, selesai sekitar 14:31:56 WIB, durasi 81 detik.
- Git Source, Dependencies, Build Compilation, Backend Cascade dan Health Check sukses. Service Reload berstatus skipped karena frontend dilayani nginx dan backend diaktifkan melalui perpindahan upstream.
- Log menyatakan backend baru live dan release ACTIVE. Health probe website memberi HTTP 200. Ini bukti deployment dan ketersediaan, bukan bukti seluruh fitur AI telah diuji end-to-end.
- Paket native terbaru berhasil dibangun, ditandatangani ad-hoc, diverifikasi, dan dipasang di `/Users/irbaaa/Applications/CariCuan.app`. Binary terpasang cocok dengan binary build.
- Saat pemasangan, proses aplikasi tidak berjalan. File state sebelum dan sesudah pemasangan identik menurut SHA-256. Tidak ada pemaksaan penutupan posisi atau perubahan manual state.
- Aplikasi native yang baru belum dibuka dan diuji ulang terhadap API produksi baru dalam pekerjaan ini. Aktivasi engine, keputusan provider AI baru, dan hasil fill sesudah update belum diverifikasi.

## Pengujian

- 51 tes TypeScript pada sembilan suite lulus, termasuk build API dalam folder terisolasi yang hanya berisi paket API tanpa source frontend.
- TypeScript frontend/API, build Vite dan build API lulus.
- 15 skenario native lulus melalui assertion runner, meliputi jurnal partial sell, penambahan posisi, fee, persistensi, posisi warisan, biaya entry, exit terkunci, serta regresi candle/Hybrid.
- Native debug/release berhasil dibangun. XCTest penuh belum dijalankan karena instalasi Command Line Tools tidak menyediakan modul XCTest.
- Pengujian mekanisme penelitian memakai fixture sintetis. Tidak ada pembuktian WR 60%, forward-test baru, atau rekonsiliasi lengkap dengan fill exchange.

## Analisis historis 15 Desember

Snapshot `/Users/irbaaa/Documents/analisis-caricuan/ringkasan-2026-12-15.json`, observedAt `2026-12-15T15:59:18Z` atau 22:59:18 WIB:

| Ukuran | Nilai historis |
| --- | --- |
| Trader | 241 |
| Running / paused | 187 / 54 |
| Realized PnL | -218,46047 USDT |
| Unrealized PnL | +1,64773 USDT |
| Fee tercatat | 22,86066 USDT |
| Win / loss | 29 / 241 kejadian jual |
| WR kejadian jual | sekitar 10,7% |
| Gross profit / gross loss | 16,99472 / 235,45518 USDT |

Angka ini bukan kondisi runtime terbaru. W/L lama mencakup kejadian jual, bukan selalu satu posisi dari buka hingga tutup. Rata-rata win sekitar 0,586 dan loss 0,977 USDT memberi estimasi WR impas sekitar 62,5% pada definisi kejadian lama. Jangan mengurangi fee sekali lagi dari PnL yang sudah memperhitungkannya.

Temuan kode meliputi riwayat hanya 12 candle, cache timeframe tercampur, sumber harga tidak selalu mengikuti environment, Hybrid yang dapat lolos tanpa AI segar, penjualan sebagian dihitung sebagai posisi selesai, serta konsentrasi pair/klaster. Perbaikan mencakup isolasi data, retensi candle, gate entry, agent pusat dan jurnal posisi. Angka strategi lama adalah bahan diagnosis, bukan bukti strategi baru unggul.

## Pembacaan lanjutan

- [[Agent Trading Pusat 2026-12-16]]
- [[Perbaikan Entry dan Data Pasar 2026-12-16]]
- [[Peningkatan Kualitas Trading 2026-12-16]]
- [[Deployment CariCuan dan MCP Shared 2026-12-16]]
- [[Serah Terima Bot Trading]]
