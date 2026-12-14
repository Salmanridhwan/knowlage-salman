---
tipe: proyek
proyek: Bot Trading
tanggal: 2026-12-14
---

# Matriks Pengujian Bot Trading

Inventaris runtime: 241 asset trader, semuanya Binance Spot Testnet.

| Dimensi | Pilihan |
| --- | --- |
| Bentuk | individual, anggota tim |
| Engine | Script, Hybrid |
| Timeframe | 1M, 5M, 15M, 1H, 4H, 1D |
| Strategi | Grid, RSI Signal, Trailing Stop, EMA Crossover, MACD Momentum, Bollinger Reversion, Breakout Volume, VWAP Pullback, TWAP, Multi Factor |

Perhitungan: 2 bentuk × 2 engine × 6 timeframe × 10 strategi = **240 trader**. Tambahan **1 Full AI** di tim khusus, sesuai keputusan Full AI cukup satu kombinasi. DCA tidak ada pada matriks saat ini. Ini tidak berarti DCA dihapus dari kemampuan aplikasi.

- 60 `M-SCRIPT-*`: individual Script.
- 60 `M-HYBRID-*`: individual Hybrid.
- 60 `T-SCRIPT-*`: Script dalam enam tim berdasarkan timeframe.
- 60 `T-HYBRID-*`: Hybrid dalam enam tim berdasarkan timeframe.
- 1 trader Full AI dalam `Uji BTC FULL AI`.
- Masing-masing dari 13 tim uji memiliki Lead, Analyst, Scout, Risk: 52 role bot pendukung.
- Tiga tim lama memiliki total 12 role bot paused; tidak termasuk trader uji dan tidak diubah dalam pemulihan terbaru.

Simbol awal matriks BTCUSDT. Nama tim/bot masih mengandung BTC, tetapi rotasi dapat mengubah pair aktual. Setiap trader menjalankan satu pair pada satu waktu. Daftar pair yang diizinkan bukan berarti satu bot membuka 32 pair sekaligus. Pair yang ditetapkan juga tidak selalu berarti sudah ada posisi terbuka.

Tujuan uji ialah membandingkan performa strategi/engine/timeframe. PnL perlu dilihat bersama lama pengujian, biaya, jumlah trade, drawdown, dan eksposur berkorelasi. Catatan ini belum menentukan strategi pemenang. Testnet tidak membuktikan hasil yang sama pada uang riil.
