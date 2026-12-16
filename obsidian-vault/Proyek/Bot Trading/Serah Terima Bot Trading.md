---
tipe: proyek
proyek: Bot Trading
tanggal: 2026-12-16
---

# Serah Terima Bot Trading

## Baca terlebih dahulu

[[Status Bot Trading 2026-12-16]] adalah ringkasan keadaan terbaru. [[Deployment CariCuan dan MCP Shared 2026-12-16]] memuat bukti deployment dan batas akses MCP. [[Serah Terima Bot Trading 2026-12-14]] adalah arsip, bukan instruksi aktivasi terbaru.

## Status akhir

- Source utama `/Users/irbaaa/Project/bot-trading`, branch main, commit terakhir terverifikasi `6156d7e`. Remote kanonik `AISemut-DigitalProd/assetku`.
- Commit fitur 0c618dd sudah memuat filter model, agent pusat, perbaikan candle/Hybrid, entry quality, jurnal dan evaluator penelitian. 6156d7e memperbaiki backend yang dideploy terpisah dari frontend.
- Frontend dan API produksi ACTIVE, release `rel_1797406234306_84r7y`, pipeline sukses dan HTTP probe 200.
- Native dibuild dan dipasang di `/Users/irbaaa/Applications/CariCuan.app`. Data state tidak berubah saat pemasangan. App tidak berjalan saat pemasangan dan belum dibuka ulang untuk verifikasi end-to-end setelah deploy.
- 51 tes TypeScript pada sembilan suite lulus, termasuk build API terisolasi. Sebanyak 15 skenario native lulus melalui assertion runner. Full XCTest belum tersedia di CLT.
- Runtime lama dan angka W/L tidak boleh disamakan dengan kinerja strategi sesudah update. Target WR 60% belum terbukti.

## Kewenangan dan keamanan

- Pertahankan trader pengujian di Binance Spot Testnet. Domain web produksi bukan izin memakai akun bursa riil.
- Pada 16 Desember pengguna meminta build ulang, pemasangan/pengujian app, dan redeploy site CariCuan. Pekerjaan pemasangan native dan deployment server tersebut sudah dilakukan. Batas historis yang menyebut semua patch belum dipasang tidak lagi menggambarkan status akhir.
- Permintaan update/deploy tidak memberi izin baru untuk mengubah saldo, batas risiko, memaksa penutupan posisi, menghentikan atau membuat bot baru. Jangan menyimpulkan instruksi lanjutan dari catatan historis saja.
- Tidak ada edit manual file state bot dalam pekerjaan update ini. Tidak ada order exchange yang dikirim sebagai bagian pengujian terotomasi yang tercatat.
- Jangan menyimpan token, API key, PAT, sesi, isi Keychain, .env atau state penuh ke vault. Source data dan hasil finansial dicatat dengan waktu observasi.
- Perubahan vault dikelola melalui repo knowledge. Jangan commit/push otomatis, ikuti [[Konvensi Kerja]] dan instruksi pengguna saat itu.

## Arsitektur dan batas yang perlu diketahui

- Satu agent trading pusat per pengguna untuk Full AI, Hybrid, pemilihan pair AI, evaluasi manual/MCP, ekstraksi strategi dan rangkuman training. AI umum di luar trading tidak disatukan.
- Satu call model untuk maksimal 16 target per batch dengan konteks seluruh portofolio. Model pusat tanpa fallback diam-diam, memori dan riwayat memakai fasilitas CC Agent. Bukan memanggil ulang loop chat CC Agent untuk setiap bot.
- Native tetap memiliki otoritas eksekusi dan batas risiko. Usulan AI bukan bukti fill. Entry Binance membutuhkan candle tertutup cukup dan segar, sinyal Hybrid valid sesuai kebijakan, cooldown, serta batas eksposur. Exit keselamatan tetap tersedia saat warmup atau AI gagal.
- Jurnal menggabungkan penambahan posisi dan partial sell sampai posisi tutup. Posisi yang riwayat awalnya hilang ditandai incomplete. Statistik jurnal baru dibedakan dari penghitung jual lama. Maksimum 250 posisi terakhir per bot, dengan penghitung kumulatif. Jangan hitung snapshot sebagai transaksi baru.
- Perhitungan native memakai proxy volatilitas dari closes, bukan ATR/ADX OHLC standar. Simulator penelitian memakai OHLC dan kebijakan momentum/reversion sederhana, bukan replay semua strategi native. Opsi exit adaptif tidak otomatis diaktifkan pada bot lama.
- Model confidence belum probabilitas terkalibrasi. Memori adalah observasi/hipotesis, bukan fine-tuning atau aturan terbukti. Lock agent per pengguna masih dalam satu proses API.
- Implementasi bersama sekarang berada di `api/src/services/tradingResearch.ts`, frontend melakukan re-export. Backend tidak boleh mengimpor file runtime dari luar paket API karena cascade hanya menyalin folder api.

## Langkah berikutnya

1. Buka app native terbaru dan pastikan tampilan memuat frontend/API baru. Periksa state, environment Testnet dan posisi tanpa mengubahnya demi tes.
2. Periksa model pusat yang lolos koneksi dan kuota, lalu verifikasi keputusan AI baru beserta usia datanya. Health check saja tidak membuktikan provider bekerja.
3. Verifikasi candle tiap timeframe, minimum lookback, keterkinian data, serta alasan penolakan entry dan jalur SL/TP.
4. Mulai forward-test baru. Ukur posisi selesai setelah biaya, expectancy, drawdown dan profit factor. Jangan mencampur penghitung jual lama dengan jurnal baru untuk mengklaim WR.
5. Rekonsiliasi fill exchange dan biaya aktual. Evaluasi OHLC lengkap untuk ATR native, audit provider selain Binance, lalu uji di luar sampel sebelum memilih parameter atau promosi strategi.
6. Untuk deploy berikutnya gunakan CI/CD MCP dengan ID site shared, baca schema dahulu dan pantau hingga ACTIVE. `get_site_details` dan endpoint Git dapat menolak shared meskipun pipeline/status berhasil.
7. Jangan menghapus/menggabungkan worktree lama active-bot-monitor, team-entry-pairs atau lead-rotation-recovery tanpa meninjau isinya. Eksperimen Live Monitor pernah diminta discard.

## Detail

[[Agent Trading Pusat 2026-12-16]] · [[Perbaikan Entry dan Data Pasar 2026-12-16]] · [[Peningkatan Kualitas Trading 2026-12-16]] · [[Riwayat Pekerjaan Bot Trading]]
