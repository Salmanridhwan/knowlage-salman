---
tipe: proyek
proyek: Bot Trading
tanggal: 2026-12-16
---

# Deployment CariCuan dan MCP Shared 2026-12-16

## Target dan sumber

- Domain produksi: `https://caricuan.yanto.top`.
- Frontend shared: `caricuan`, site ID `s_1790553595081_3j04u`.
- Backend terkait: `caricuan-api`, site ID `s_1790553624947_4ckuv`, folder sumber `api`.
- Peran pengguna Salman pada panel web adalah Developer, bukan pemilik site.
- Remote sekarang `https://github.com/AISemut-DigitalProd/assetku.git`, branch `main`.
- [Commit fitur 0c618dd](https://github.com/AISemut-DigitalProd/assetku/commit/0c618ddc086f65d75e43295d2a66397fa0341334).
- [Commit perbaikan packaging 6156d7e](https://github.com/AISemut-DigitalProd/assetku/commit/6156d7e).

## Urutan kejadian dan bukti

1. MCP dapat diautentikasi dan membaca katalog 116 alat. Endpoint SSE `/api/mcp/sse`, JSON-RPC POST `/api/mcp/rpc` pada panel production.
2. Daftar site MCP menampilkan site milik akun. `get_site_details`, `get_git_status`, dan `get_git_cicd` masih menolak ID shared dengan NOT_FOUND/access denied saat terakhir diperiksa. Jangan menyimpulkan semua operasi shared tidak didukung dari hasil endpoint ini.
3. Panel web menunjukkan CariCuan di Shared with me dengan peran Developer. Pipeline pertama gagal pada Git Source karena URL repo lama dan kredensial tidak dapat mengaksesnya. Versi produksi lama tetap tersedia saat kegagalan Git tersebut.
4. Form token GitHub read-only untuk satu repo dibuat setelah konfirmasi pengguna, masa berlaku 30 hari. Status saat dibuat Pending dan memerlukan persetujuan organisasi. Nilai token tidak disalin ke vault. Jangan menganggap token tersebut sudah Approved, dipasang, atau dicabut karena belum ada verifikasi status akhirnya.
5. Pengguna menyatakan pemilik site mengganti koneksi Git. Panel kemudian terverifikasi menampilkan URL organisasi baru dan HEAD 0c618dd.
6. Endpoint `kroombox_run_cicd_pipeline` menerima dry-run ID shared dengan valid=true. Dry-run hanya validasi, bukan bukti deployment sudah terjadi.
7. Eksekusi nyata melalui endpoint CI/CD yang sama diterima. `kroombox_get_cicd_status` juga berhasil membaca ID shared, walaupun endpoint site/Git di atas masih menolak. Dukungan shared harus dinilai per operasi.
8. Percobaan `rel_1797406067464_f8rwy` berhasil membangun frontend, tetapi Backend Cascade gagal karena import `../../../src/lib/tradingResearch` berada di luar paket backend yang disalin. Jangan menyamakan status frontend terbit dengan seluruh fullstack selesai.
9. Perbaikan 6156d7e memindahkan implementasi bersama ke `api/src/services/tradingResearch.ts`. `src/lib/tradingResearch.ts` frontend menjadi re-export. Ditambahkan tes build API terisolasi tanpa folder frontend.
10. Pipeline ulang `rel_1797406234306_84r7y` berhasil, durasi 81 detik. Source HEAD 6156d7e, build frontend/API sukses, backend runtime release `r17974062934e0f` live, Health Check HTTP 200, release ACTIVE. Tidak ada reset paksa working tree atau migrasi database yang diminta dalam pemanggilan pipeline.

## Prosedur MCP yang terbukti

```json
{"name":"kroombox_run_cicd_pipeline","arguments":{"site_id":"s_1790553595081_3j04u","branch":"main","dry_run":true}}
```

Setelah source, branch, izin dan kebutuhan deployment diverifikasi, jalankan pipeline nyata dengan `dry_run:false` dan `wait_for_completion:false`. Pantau dengan:

```json
{"name":"kroombox_get_cicd_status","arguments":{"site_id":"s_1790553595081_3j04u"}}
```

Tunggu `running:false`, pastikan Source, Build, Cascade dan Health sukses serta log menyebut release ACTIVE. Reload frontend static dapat skipped secara normal jika dilayani nginx. Jangan mengirim pipeline kedua saat yang pertama masih berjalan. Jangan memakai `force_reset` untuk membuang perubahan yang tidak diketahui.

Katalog dapat dicari dengan `tools/list` atau `kroombox_find_tools`. Tidak ada alat khusus bernama shared pada katalog saat pemeriksaan, tetapi jalur CI/CD di atas terbukti dapat mengoperasikan ID shared.

## Batas verifikasi

Health check adalah pemeriksaan ketersediaan website, bukan tes provider AI, jurnal seluruh posisi, rekonsiliasi exchange, atau bukti WR meningkat. Browser app baru masih perlu diuji dengan binary native yang sudah dipasang. Estimasi volatilitas native tetap berbasis closes, belum ATR OHLC standar. Penjagaan data selain Binance belum diaudit setara.

## Penyimpanan

Tidak menyimpan bearer key, PAT, token sesi, isi .env, Keychain, atau state bot penuh. Cadangan native dan state berada di Mac di `~/Library/Application Support/CariCuan Local/Previous Builds/trading-quality-20261216T040625Z`. Kunci autentikasi harus tetap di penyimpanan kredensial di luar vault.

Lihat [[Status Bot Trading 2026-12-16]], [[Serah Terima Bot Trading]], dan [[Panel Kroombox]].
