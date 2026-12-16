---
tipe: proyek
proyek: Bot Trading
tanggal: 2026-12-16
---

# Riwayat Pekerjaan Bot Trading

Sumber: percakapan proyek, dokumentasi checkout perbaikan, Git lokal, dan snapshot engine. Tahapan awal berikut tidak diberi tanggal perkiraan karena waktu tepatnya tidak tersedia.

## Instalasi dan belajar aplikasi

- Proyek diminta di-clone ke folder `bot-trading`, dianalisis, dibuild, dan dipasang sebagai aplikasi desktop Mac. Pengguna mula-mula ingin mempelajari fitur tanpa mengubah kode.
- Fokus penggunaan: bot lokal yang terhubung Binance/Bybit; pengujian dilakukan di Testnet sebelum mempertimbangkan akun riil.
- Desktop diarahkan ke server web produksi, bukan server lokal. Beberapa kali pengguna meminta pull dan pembaruan desktop. Jangan mengarang daftar commit instalasi lama yang tidak tercatat.
- Binance Spot Testnet dihubungkan; pembahasan mencakup API HMAC, pengecekan koneksi tanpa menyalakan bot, bot BTCUSDT dengan engine Script, dan pemeriksaan order/Take Profit.
- API key/secret sempat diberikan lewat chat. Nilainya tidak disalin ke sini. Ringkasan ini tidak membuktikan apakah kredensial tersebut sudah dirotasi.
- Pengecek Binance dan hubungan harga Testnet dengan pasar riil dibahas. Log TP dari aplikasi saja tidak cukup untuk membuktikan fill bursa; harus dicocokkan dengan order/trade bursa dan biaya. Tidak ada kesimpulan historis fill yang direka di sini.

## Bot, tim, dan rotasi pair

- Pengguna meminta semua kombinasi bot dan menyederhanakan Full AI menjadi satu kombinasi.
- Pengguna mempelajari beda bot individual dan tim, posisi saat bot dihapus, serta peran Lead AI/Analyst/Scout/Risk/asset trader.
- Permintaan rotasi diperluas dari Kolab menjadi fitur umum tim: Lead AI boleh menentukan pair entry trader sesuai pertimbangan tim dan batas yang diizinkan.
- Fitur awal dikerjakan di checkout terpisah dengan batas tidak menghentikan bot. Tim High Volatility diminta di akun Salman pada server produksi, tetap Binance Spot Testnet; Kolab tidak boleh dijeda tanpa diberi tahu.
- Ada instruksi commit/push ke main untuk fase fitur sebelumnya. Status fitur lama tidak boleh disamakan dengan patch pemulihan terbaru, yang masih lokal.
- Tim Jaguar diminta menggunakan RSI Signal dan EMA Crossover 1M untuk gaya trading cepat; pengguna juga membahas timeframe 3M dan menghindari DCA pada permintaan tim tersebut. Matriks uji terbaru berbeda dan tercatat terpisah.

## Eksperimen UI dan Bybit

- Pengguna meminta penyederhanaan UI/UX halaman bot, menampilkan seluruh bot di Live Monitor, serta grafik interaktif, lalu meminta pekerjaan perubahan Live Monitor di-discard. Jangan melanjutkan rancangan tersebut tanpa permintaan baru.
- Bybit Testnet dicoba. Pembahasan pilihan API mengarah pada system-generated HMAC untuk integrasi yang mengharapkannya.
- Pembuatan API Bybit terhalang pesan pembatasan regulasi. Tidak ada bukti koneksi Bybit berhasil; runtime trader terakhir seluruhnya Binance Spot Testnet. Tidak dilakukan upaya mengakali pembatasan wilayah.

## Matriks uji dan pemulihan terbaru

- Pengguna mengizinkan penghapusan permanen delapan bot lama, aset Testnet dibiarkan di Binance, lalu meminta pembuatan dan start semua kombinasi baru. Inventaris sekarang menunjukkan 241 trader.
- Pengguna mengizinkan kenaikan saldo/budget untuk pengujian. Jangan menaikkan lagi berdasarkan catatan ini saja.
- Rotasi Lead AI diaktifkan untuk 13 tim uji. Model peran lama gagal otorisasi provider; 52 role bot tim uji diganti ke model yang lulus pengujian. Rotasi nyata kemudian terlihat pada audit engine.
- Daftar pair diperluas menjadi 32 yang diperiksa tersedia di Binance Spot Testnet. Tidak melonggarkan batas cluster atau menutup posisi demi entry.
- Saat banyak posisi merah, analisis menunjukkan konsentrasi BTC dan korelasi antarbot, ditambah hambatan entry, kegagalan model AI, dan data candle/timeframe. Snapshot historis pukul 19:08 WIB menunjukkan 80 posisi merah, 71 pada BTC, unrealized sekitar -54,94 USDT, realized sekitar -4,01 USDT. Ini angka historis, bukan PnL terbaru.
- Permintaan terakhir perbaikan engine: isolasi timeframe, tambah candle yang terlalu pendek, dan pastikan AI semua Hybrid berjalan, tanpa menghentikan bot. Patch dan build siap; aktivasi dan pemulihan semua Hybrid belum selesai.
- Pada 14 Desember 2026, repo vault ini di-clone ke Mac dan ringkasan pekerjaan ditambahkan lokal. Pengguna kemudian meminta commit/push dokumentasi vault. Tidak ada deploy aplikasi pada pekerjaan dokumentasi ini.

Lihat [[Status Bot Trading 2026-12-14]] dan [[Serah Terima Bot Trading]] untuk fakta operasional terbaru serta pekerjaan tertunda.


## Analisis, agent pusat dan deployment 15–16 Desember 2026

- Analisis loss historis menemukan data candle/timeframe, kegagalan AI, eksposur terkonsentrasi dan ketidaktepatan penghitung transaksi. Snapshot 15 Desember mencatat 29 win/241 loss kejadian jual, bukan WR final posisi selesai.
- Pengguna meminta penyembunyian model yang tidak dapat dipakai dan peningkatan WR dengan target awal di atas 60%. Tidak ada janji target tersebut tercapai.
- Pengguna menegaskan penyatuan AI hanya untuk seluruh AI trading. Implementasi memusatkan model, konteks portofolio, memori dan evaluasi dalam satu agent per pengguna.
- Ditambahkan jurnal posisi, evaluasi loss/biaya, filter entry, exit adaptif terkunci, feedback eksekusi dan kalibrasi confidence, serta pembanding kebijakan OHLC kronologis.
- Pengguna kemudian meminta build ulang untuk update dan tes. Paket native terbaru dibuild, diverifikasi dan dipasang, dengan cadangan versi/state sebelumnya. File state tidak berubah saat pemasangan.
- Pengguna memberi akses panel dan meminta redeploy. Site shared ditemukan pada panel dengan peran Developer. API daftar/detail/Git tidak menerima shared, tetapi CI/CD dry-run, pipeline dan status kemudian terbukti bekerja memakai ID shared.
- Repository pindah dari robbihen ke organisasi AISemut-DigitalProd. Percobaan awal gagal pada akses Git. Pengguna menyatakan owner mengganti remote, kemudian panel terverifikasi memuat URL baru dan commit fitur 0c618dd.
- Pipeline nyata berikutnya membangun frontend tetapi cascade backend gagal karena import source di luar paket API. Perbaikan 6156d7e memindahkan modul bersama ke dalam API dan menambahkan tes build terisolasi.
- Redeploy ulang via MCP sukses pada release rel_1797406234306_84r7y, commit 6156d7e. Frontend/API aktif dan Health Check HTTP 200.
- Hasil validasi akhir: 51 tes TypeScript, 15 skenario native assertion runner, typecheck dan build berhasil. Belum ada forward-test yang membuktikan peningkatan WR atau verifikasi native end-to-end setelah server baru.
- Catatan lengkap dan handover diperbarui di vault lokal pada 16 Desember. Catatan sebelumnya tetap dipertahankan sebagai riwayat.

Acuan terbaru: [[Status Bot Trading 2026-12-16]], [[Deployment CariCuan dan MCP Shared 2026-12-16]], dan [[Serah Terima Bot Trading]].
