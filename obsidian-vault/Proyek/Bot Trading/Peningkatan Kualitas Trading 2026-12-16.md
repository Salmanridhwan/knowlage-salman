---
tipe: proyek
proyek: Bot Trading
tanggal: 2026-12-16
---

# Peningkatan Kualitas Trading 2026-12-16

> Dokumen teknis berikut berasal dari tahap implementasi sebelum deployment. Kalimat status lokal/belum dipasang pada bagian sumber adalah riwayat pada saat ditulis. Status akhir 16 Desember: frontend/API telah dideploy pada commit 6156d7e, paket native telah dipasang, pembukaan dan pengujian ulang aplikasi native serta WR sesudah update belum diverifikasi. Rujuk [[Status Bot Trading 2026-12-16]].

Status: source lokal, belum diaktifkan pada bot berjalan. Target WR 60% belum terbukti.

## Implementasi

1. **Jurnal posisi persisten** (`TradingJournal.swift`). Menggabungkan pembelian awal, penambahan, dan partial sell hingga posisi tutup. Cost basis memasukkan fee beli; proceeds mengurangi fee jual. Slippage sudah ada dalam harga fill sehingga tidak dikurangi lagi. Menyimpan alasan entry/exit, jenis exit, mode, strategi, timeframe, kondisi pasar, ID run dan confidence BUY yang masih segar. Menyimpan 250 posisi terakhir per bot serta penghitung kumulatif jurnal. Posisi warisan yang pembelian awalnya tidak teramati diberi tanda incomplete dan dikeluarkan dari WR jurnal. Reset statistik bot juga mereset jurnal. Log terbatas tidak lagi diperbolehkan menimpa statistik bot yang telah memiliki jurnal; koreksi perlu data fill lengkap.
2. **Analisis hasil dan loss**. Panel evaluasi di Bot Trading menampilkan kelompok mode/pair/strategi/timeframe/kondisi dan ekspor JSON: WR beserta interval Wilson, expectancy, profit factor, mean win/loss dan estimasi WR impas. Partial sell tidak menjadi sampel tersendiri. Label loss menunjukkan SL, trailing, exit lain, atau fee melebihi gross gain. Label tersebut bukan diagnosis sebab-akibat. Mata uang dan environment tidak digabung. Penghitung historis lama di dashboard belum menjadi baseline jurnal baru.
3. **Entry berbasis kondisi dan biaya**. Gate entry semua bursa memeriksa target lebih dari dua kali estimasi biaya. Gate Binance memeriksa kembali regime untuk semua jalur pembelian (termasuk Full AI) dan menuntut target lebih dari dua kali estimasi fee+slippage+spread. Momentum menunggu arah naik dengan kekuatan directional proxy >=20. Reversion mempertahankan penolakan penurunan kuat. Pengaturan regimeFilterEnabled=false masih merupakan override eksplisit. Tidak ada pergantian strategi otomatis atau perubahan posisi aktif. Validasi candle dan perluasan regime di jalur AI provider selain Binance belum diaudit setara.
4. **Exit adaptif**. Opsi autoScaleByAtr yang sudah ada menggunakan candle tertutup; SL adaptif dibatasi maksimum SL konfigurasi. Target dan stop dipatok di jurnal saat pembelian awal dan tidak terus berubah saat volatilitas bergerak. Trailing adaptif tetap mengikuti estimasi volatilitas jika opsi aktif. Data native saat ini hanya closes: estimasi volatilitas native adalah rata-rata perubahan absolut close, bukan ATR OHLC/ADX standar. Simulator penelitian memakai true range OHLC. Opsi adaptif tidak otomatis diaktifkan untuk bot lama.
5. **Feedback agent**. Agent pusat mendapat statistik kumulatif jurnal per bot, ringkasan hasil posisi terbaru, dan kalibrasi confidence per mode/bucket. Siklus mengirim maksimal delapan posisi terakhir per bot dan maksimal 24 kelompok hasil dalam prompt agar payload tidak tumbuh tanpa batas. Dashboard lokal memakai sampai 250 posisi per bot. Catatan hasil eksekusi dibagikan melalui memori CC Agent; ID run menghubungkan entry dengan usulan AI, tidak membuktikan AI menyebabkan outcome. Confidence belum menjadi probabilitas; bucket <100 sampel ditandai belum cukup.
6. **Pembanding kebijakan kronologis**. Panel menerima file OHLC JSON dan dua kebijakan yang dipilih sebelum melihat hasil. Membagi data menjadi beberapa periode, menjaga sinyal pada candle sebelumnya dan fill pada open berikutnya. Memasukkan fee dua sisi, spread dan slippage; jika TP/SL tersentuh pada bar yang sama, stop didahulukan. Stop gap memakai harga open yang lebih buruk. Entry-bar ikut diperiksa. ATR memakai high/low/previous close. Drawdown diukur dari nilai likuidasi pada penutupan bar. Posisi ditutup pada akhir setiap periode.

## Batas penelitian

Pembanding adalah simulator momentum/reversion sederhana, bukan replay seluruh strategi native, limit-order book, partial fill atau keluaran LLM historis. Ini evaluasi kebijakan tetap pada periode berurutan, bukan optimizer walk-forward yang memilih parameter. Tidak ada auto-promote, fine-tuning, atau klaim hasil pasar baru. Menggunakan berulang kali data uji yang sama untuk memilih parameter tetap dapat overfit. Gunakan holdout baru kemudian forward-test di paper/testnet.

Tidak dilakukan rekonstruksi fill exchange lama atau backtest terhadap data pasar baru pada tahap ini. Jurnal penuh mulai terbentuk setelah versi baru diaktifkan. Perlu ekspor OHLC yang sah dan pengujian forward untuk menilai perubahan WR secara nyata. Seluruh perbaikan masih memerlukan deployment API/frontend serta binary native yang serasi; batas tidak restart aplikasi/bot aktif tetap dihormati.

## Validasi lokal

- TypeScript frontend/API, build frontend dan API berhasil.
- 50 tes TypeScript pada delapan suite sebelum perbaikan packaging. Setelah perbaikan packaging, total 51 tes pada sembilan suite lulus (termasuk sembilan tes penelitian dan batas payload).
- 15 skenario native lulus melalui assertion runner terhadap debug core: jurnal partial/addition, fee dan persistensi, posisi warisan, batas biaya, exit adaptif terkunci, round-trip ledger, penggunaan stop terkunci pada eksekusi paper, serta sembilan regresi entry/market-data/Hybrid sebelumnya.
- Build native debug dan release berhasil. XCTest standar tetap memerlukan Xcode yang menyediakan modul XCTest; assertion runner bukan klaim seluruh suite XCTest lulus.
- Tidak ada provider AI nyata atau order exchange yang dijalankan dalam validasi ini. Pengujian OHLC memakai fixture sintetis dan menguji mekanisme simulator, bukan membuktikan keuntungan pasar.

Runner regresi yang dapat diulang: jalankan `swift build --package-path desktop`, lalu `python3 desktop/Scripts/run-quality-regressions.py`. Runner membaca tiga suite yang disertakan dan memakai assertion minimal; tidak menggantikan suite XCTest penuh.

## Sumber

Source teknis: `doc/trading-quality-phase2-2026-12-16.md` di repo aplikasi. Implementasi dan pengujian yang disalin adalah fakta tahap tersebut. Untuk status produksi gunakan [[Deployment CariCuan dan MCP Shared 2026-12-16]].
