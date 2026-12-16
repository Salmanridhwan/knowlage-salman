---
tipe: proyek
proyek: Bot Trading
tanggal: 2026-12-14
---

# Serah Terima Bot Trading 2026-12-14

> Arsip keadaan 14 Desember. Untuk instruksi dan status saat ini baca [[Serah Terima Bot Trading]] dan [[Status Bot Trading 2026-12-16]].

## Kondisi yang harus dipertahankan

- Semua trader uji tetap Binance Spot Testnet walaupun web terminal menggunakan server produksi.
- Jangan stop/pause/restart bot atau aplikasi, dan jangan force close posisi. Ini instruksi pengguna terakhir, bukan izin untuk restart setelah build selesai.
- Pengguna kemudian mengizinkan commit/push catatan vault. Patch aplikasi tetap belum di-commit/push atau dipasang pada pekerjaan ini.
- Jangan menyimpan API key, secret, session token, isi Keychain atau file state penuh ke vault.

## Perbaikan siap tetapi belum aktif

Worktree `/Users/irbaaa/.codex/worktrees/lead-rotation-recovery/bot-trading`, branch `codex/lead-rotation-recovery`. Main `/Users/irbaaa/Project/bot-trading` terakhir bersih pada `4088d8d`.

- Native market data diisolasi per exchange/environment/symbol/timeframe; endpoint harga mengikuti environment bot.
- Retensi candle hingga 300, minimum 50 atau kebutuhan lookback indikator. Data pendek/gagal memblokir entry strategi dan dapat dicoba ulang; exit posisi yang sudah ada tetap tersedia.
- Hybrid balanced/strict menolak entry tanpa keputusan AI yang valid dan cukup baru (maksimum usia 15 menit); advisory/exit-only mempertahankan kebijakannya.
- Interval evaluasi AI Hybrid dibatasi maksimum lima menit tanpa mengubah timeframe trading. Frontend memeriksa kecukupan candle.
- Queue AI adil dengan concurrency empat, timeout request, diagnostik kegagalan, dan relay MCP ringkas dengan satu request berjalan.
- Perhitungan posisi tim menggunakan posisi nyata, termasuk bot paused yang masih memegang aset; filter kandidat mengikuti batas entry native.
- Parameter ID tim untuk MCP set entry pairs diperbaiki.

**Deploy frontend readiness candle bersama native repair.** Mengaktifkan frontend baru saja di atas engine lama yang hanya memberi 12 candle dapat membuat semua evaluasi AI dilewati.

## Pengujian

- Release binary macOS dan build frontend produksi berhasil.
- TypeScript check dan `git diff --check` lulus.
- 32 tes pada lima suite queue AI, policy/recovery tim, pemilihan pair, dan MCP lulus.
- Enam skenario native lulus lewat assertion runner terkompilasi terhadap debug core: isolasi market/timeframe, indikator 200 candle, scheduler/host Testnet, warmup serta SL, dan kebijakan AI segar/hilang/kedaluwarsa.
- XCTest normal belum bisa dijalankan karena Command Line Tools di Mac tidak menyediakan modul XCTest. Source tes tersedia di `desktop/Tests/CariCuanCoreTests/MarketDataIsolationTests.swift`; jalankan dengan full Xcode sebelum mengklaim suite XCTest lulus.
- Binary release tersedia di `desktop/.build/arm64-apple-macosx/release/CariCuanMacOS` dalam worktree; belum diinstal/di-launch.

## Urutan lanjutan

1. Baca status terbaru; pastikan jumlah trader dan Testnet tetap sesuai. Perubahan PnL/posisi adalah dinamis.
2. Selesaikan akses desktop/MCP yang menjadi kosong, lalu ganti primary model Hybrid yang masih gagal melalui API/bridge yang didukung. Jangan mengedit state JSON yang sedang dipakai engine.
3. Untuk aktivasi native, minta perubahan eksplisit terhadap batas tidak restart. Jangan menganggap catatan ini memberi izin restart.
4. Setelah aktivasi yang diizinkan, verifikasi candle per bot sesuai timeframe, minimum riwayat indikator, dan harga Testnet. Pastikan TP/SL tetap terlayani saat warmup.
5. Verifikasi model efektif dan keputusan AI baru pada seluruh 120 Hybrid; timestamp historis dan health check model saja tidak cukup.
6. Verifikasi audit rotasi dan entry aktual tanpa menutup posisi untuk memaksanya. Cocokkan fill ke bursa bila mengaudit TP/PnL.
7. Commit/push aplikasi dan vault hanya jika diminta. Untuk membawa catatan baru ke laptop lain, perubahan lokal vault perlu dipush lalu ditarik di laptop tersebut.

## Dokumen sumber

Tiga catatan teknis berikut disalin dari `doc/` worktree pada 2026-12-14. Isinya mempertahankan waktu observasi asli dan tidak menggantikan snapshot terbaru:

- [[Pemulihan Rotasi Lead AI]]
- [[Perluasan Pair dan Hambatan Entry]]
- [[Perbaikan Timeframe Candle dan Hybrid]]

Checkout lama `active-bot-monitor` dan `team-entry-pairs` masih terdaftar. Jangan menghapus atau menggabungkannya tanpa memeriksa cakupan dan instruksi pengguna; eksperimen Live Monitor pernah diminta discard.
