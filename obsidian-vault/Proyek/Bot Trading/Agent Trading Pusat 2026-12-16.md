---
tipe: proyek
proyek: Bot Trading
tanggal: 2026-12-16
---

# Agent Trading Pusat 2026-12-16

> Dokumen teknis berikut berasal dari tahap implementasi sebelum deployment. Kalimat status lokal/belum dipasang pada bagian sumber adalah riwayat pada saat ditulis. Status akhir 16 Desember: frontend/API telah dideploy pada commit 6156d7e, paket native telah dipasang, pembukaan dan pengujian ulang aplikasi native serta WR sesudah update belum diverifikasi. Rujuk [[Status Bot Trading 2026-12-16]].

Status: implementasi lokal, belum di-deploy atau dipasang ke aplikasi aktif. Tidak ada penghentian bot, perubahan posisi, atau restart dalam pekerjaan ini.

## Cakupan

Satu konfigurasi model per pengguna untuk Full AI, Hybrid, pemilihan pair melalui AI, evaluasi manual/MCP, ekstraksi strategi, dan rangkuman training. Fitur AI umum di luar bot trading tetap memakai konfigurasi masing-masing. Konfigurasi model lama per bot/per peran dipertahankan untuk kompatibilitas data, tetapi tidak dipakai endpoint evaluasi trading.

Pengaturan **Agent trading pusat** memilih model yang lolos pemeriksaan koneksi dan kuota. Provider memakai model yang dipilih tanpa fallback diam-diam ke model Gemini lain. Kegagalan model tidak menghasilkan keputusan trading baru.

## Alur

- Scheduler memilih maksimal 16 bot yang sudah waktunya dievaluasi, dengan urutan yang mendahulukan bot paling lama menunggu.
- Satu panggilan model mengevaluasi batch dengan konteks semua posisi portofolio, termasuk posisi bot paused. Analyst, Scout, Risk, dan Lead menjadi tahapan penalaran, bukan panggilan model terpisah.
- Endpoint manual lama dan MCP meneruskan evaluasi ke handler pusat yang sama.
- Memori berawalan `Trading pusat:` dan riwayat sesi `trading-central` memakai penyimpanan CC Agent. Ini integrasi model/memori/tool, bukan menjalankan ulang loop chat CC Agent di dalam setiap bot.
- Snapshot yang dikirim untuk analisis menggunakan whitelist tanpa kredensial exchange atau riwayat grafik yang terus membesar.

## Pemeriksaan keputusan

Snapshot harus berusia maksimal 120 detik saat diterima; respons ditolak bila umur snapshot melewati 180 detik. Bot harus aktif dan identitas/simbol harus cocok. Hasil wajib lengkap untuk seluruh target. Confidence tidak valid, kandidat pair di luar daftar, atau keputusan cacat ditolak. BUY di bawah confidence 0,6 menjadi HOLD; alokasi BUY dibatasi 25%. Rotasi pair memerlukan evaluasi data baru sebelum entry.

Klien memeriksa ulang simbol, mode, jumlah posisi, status, dan usia hasil maksimal 60 detik sebelum meneruskan ke native engine. Native engine tetap menjalankan batas risiko dan entry gate. Respons AI adalah **usulan**, bukan bukti transaksi telah dieksekusi.

## Memori dan peningkatan

Hasil W/L/PnL disimpan sebagai snapshot kumulatif, bukan ditambahkan sebagai transaksi baru pada setiap evaluasi. W/L lama masih merepresentasikan kejadian jual dan belum selalu satu posisi selesai. Rangkuman training menjadi hipotesis berlabel belum teruji di luar sampel. Tidak ada fine-tuning otomatis atau perubahan otomatis terhadap batas risiko.

Target win rate 60% belum terbukti. Perlu forward test dengan biaya, drawdown, expectancy, dan transaksi selesai yang dapat ditelusuri. Memori bersama belum memberikan atribusi sebab-akibat per trade. Persistensi lintas restart bergantung pada database CC Agent yang berfungsi; mode fallback memori tidak tahan restart.

## Validasi dan batas operasional

TypeScript frontend/API, build Vite, dan build API berhasil. Pengujian mencakup validasi hasil agent, privasi snapshot, antrean, ketersediaan model, pemilihan pair, dan pemulihan entry. Tidak dilakukan panggilan provider nyata atau pengujian end-to-end terhadap exchange pada tahap ini.

Lock evaluasi per pengguna berada dalam satu proses API. Deployment multi-replica memerlukan distributed lock sebelum mengandalkan serialisasi lintas instance. Kandidat pair diambil berurutan; bila pengambilan terlalu lama, snapshot ditolak dan siklus berikutnya mencoba kembali. Riwayat run menyimpan keputusan usulan; konfirmasi fill tetap dari native engine/exchange.

Native debug/release sebelumnya berhasil dibangun dan sembilan skenario regresi native lulus lewat assertion runner. XCTest standar tidak tersedia pada instalasi Command Line Tools lokal. Lihat juga `entry-quality-recovery-2026-12-15.md`.

Aktivasi memerlukan deployment API/frontend yang serasi dan pemasangan binary native baru. Pemasangan/restart belum dilakukan karena batas operasional sebelumnya melarang restart bot/aplikasi aktif.

## Sumber

Source teknis: `doc/central-trading-agent-2026-12-16.md` di repo aplikasi. Implementasi dan pengujian yang disalin adalah fakta tahap tersebut. Untuk status produksi gunakan [[Deployment CariCuan dan MCP Shared 2026-12-16]].
