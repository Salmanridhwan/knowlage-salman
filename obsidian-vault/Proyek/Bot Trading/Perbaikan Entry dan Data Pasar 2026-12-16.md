---
tipe: proyek
proyek: Bot Trading
tanggal: 2026-12-16
---

# Perbaikan Entry dan Data Pasar 2026-12-16

> Dokumen teknis berikut berasal dari tahap implementasi sebelum deployment. Kalimat status lokal/belum dipasang pada bagian sumber adalah riwayat pada saat ditulis. Status akhir 16 Desember: frontend/API telah dideploy pada commit 6156d7e, paket native telah dipasang, pembukaan dan pengujian ulang aplikasi native serta WR sesudah update belum diverifikasi. Rujuk [[Status Bot Trading 2026-12-16]].

Status: source dan binary release siap; belum dipasang atau diaktifkan. Tidak ada state bot aktif yang diedit, order dikirim, posisi ditutup, atau bot direstart oleh pekerjaan ini.

## Perubahan

- Menggabungkan patch lokal lead-rotation-recovery ke checkout utama yang sama-sama berbasis 4088d8d; patch penyaring pilihan model tetap dipertahankan.
- Isolasi harga/candle berdasarkan bursa, environment, simbol, dan timeframe; harga serta candle Binance/Bybit mengikuti environment bot.
- Retensi maksimal 300 candle; minimum 50 atau kebutuhan lookback yang lebih panjang. Indikator advanced tidak menambahkan harga berjalan ke seri candle.
- Fetch candle Binance membuang candle dengan close time yang belum selesai dan meminta satu candle tambahan. Ketentuan closed-candle baru ini khusus Binance; provider lainnya belum diaudit setara.
- Filter tren default aktif, gagal menghitung berarti tidak boleh entry. Pengaturan eksplisit regimeFilterEnabled=false tetap dihormati.
- Hybrid balanced/strict hanya membolehkan entry dengan sinyal BUY valid berumur maksimal 15 menit. Advisory/exit_only tetap mengikuti kebijakan eksplisit sebelumnya.
- Entry Binance membutuhkan data candle cukup, valid, dan baru diambil maksimal lima menit lalu. Data diperbarui terpisah dari jadwal evaluasi strategi. Initial entry membutuhkan harga penutupan terakhir lebih tinggi dari sebelumnya; ini konfirmasi minimum, bukan bukti pembalikan tren yang pasti.
- Maksimum satu pembelian per candle per bot. Setelah exit SL, jeda minimal lima menit, disesuaikan timeframe hingga maksimal satu jam. Timestamp tersimpan agar tidak hilang saat restart.
- Maksimum dua posisi per pair dan enam per klaster untuk pembukaan posisi baru, lintas tim dalam bursa/akun/environment yang sama. Posisi paused dan order in-flight ikut dihitung. Ini batas jumlah posisi, belum batas notional agregat; penambahan ke posisi lama tetap dapat terjadi sesuai strategi.
- Full AI BUY wajib cocok expectedSymbol dan lolos penjagaan candle/entry. Exit SL/TP tetap dapat berjalan saat warmup atau AI tidak tersedia.
- Queue AI berkonkurensi terbatas, pembaruan Hybrid maksimum lima menit, payload relay ringkas, dan perbaikan ID tim dari patch sebelumnya.
- Sampling latihan mengikuti timeframe bot, bukan selalu 15 menit. Latihan internal bukan validasi walk-forward independen.

## Validasi

- TypeScript frontend/API lulus; frontend produksi berhasil dibuild.
- 34 tes lulus: queue AI, kebijakan entry tim, pemulihan tim, pemilihan pair, MCP, ketersediaan model.
- Native debug dan release berhasil dibuild.
- Sembilan skenario native lulus melalui assertion runner yang mengompilasi source tes terhadap debug core: batas/freshness entry, persistensi cooldown, eksposur lintas tim, Full AI symbol/warmup, isolasi market/timeframe, retensi indikator, host Testnet dan pembuangan candle berjalan, warmup+SL, Hybrid fresh/missing/stale.
- XCTest standar terhalang modul XCTest tidak tersedia pada Command Line Tools. Jangan menyebut seluruh suite native telah lulus. Jalankan dengan full Xcode sebelum rollout yang lebih luas.
- Binary: desktop/.build/arm64-apple-macosx/release/CariCuanMacOS.

## Aktivasi dan evaluasi

Frontend/API baru dan binary native perlu dipasang secara terkoordinasi: frontend readiness memerlukan native yang memberi cukup candle. Batas tidak restart yang tercatat pada serah terima 14 Desember belum dicabut secara eksplisit. Aktivasi menunggu persetujuan restart terencana dan jalur deployment server yang terverifikasi.

Setelah aktivasi, verifikasi posisi tetap tercatat, environment Testnet, candle >50 sesuai lookback, sinyal AI segar, dan audit alasan entry. Baru mulai periode forward-test baru; jangan gabungkan hasil lama dengan periode baru untuk mengklaim peningkatan.

Belum ada klaim win rate 60% atau profit factor 1,2 tercapai. Rekonsiliasi round-trip dengan fill bursa, pengujian TP/SL/trailing berbasis volatilitas, walk-forward pada periode terpisah, dan 100–200 posisi forward-test tetap pekerjaan evaluasi setelah fondasi aktif. TP/SL lama tidak diubah atas tebakan. Batas posisi dan konfirmasi candle di atas adalah hipotesis konservatif yang harus dievaluasi, bukan konfigurasi yang terbukti paling menguntungkan.

## Sumber

Source teknis: `doc/entry-quality-recovery-2026-12-15.md` di repo aplikasi. Implementasi dan pengujian yang disalin adalah fakta tahap tersebut. Untuk status produksi gunakan [[Deployment CariCuan dan MCP Shared 2026-12-16]].
