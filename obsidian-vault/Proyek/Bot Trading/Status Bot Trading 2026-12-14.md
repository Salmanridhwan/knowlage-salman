---
tipe: proyek
proyek: Bot Trading
tanggal: 2026-12-14
---

# Status Bot Trading 2026-12-14

> Catatan historis. Perbaikan sudah dilanjutkan, native dipasang dan frontend/API dideploy pada 16 Desember. Status terbaru ada di [[Status Bot Trading 2026-12-16]] dan [[Serah Terima Bot Trading]].

Snapshot state native: **2026-12-14 21:39:18 WIB**. Ini pembacaan lokal, bukan audit fill langsung ke Binance. Nilai akan berubah seiring bot berjalan.

| Informasi | Hasil |
| --- | --- |
| Total bot termasuk peran pendukung | 305 |
| Asset trader | 241 |
| Status trader | {'running': 241} |
| Bursa/environment trader | Binance Spot Testnet untuk seluruh 241 trader |
| Engine | {'ai': 1, 'hybrid': 120, 'script': 120} |
| Trader dengan posisiQty > 0 | 78 |
| Hybrid dengan riwayat timestamp AI | 26 dari 120; timestamp saja tidak membuktikan AI masih segar |
| Panjang recentCloses Hybrid | {12: 120} |

## AI Hybrid belum pulih seluruhnya

Primary model yang tersimpan: {'cmc/deepseek/deepseek-v4-flash': 119, 'ocg/deepseek-v4.1-flash': 1}. Role override tim dapat menentukan model efektif yang berbeda; angka primary ini bukan jumlah pasti kegagalan request.

Model `cmc/deepseek/deepseek-v4-flash` gagal tes otorisasi provider pada pemeriksaan sebelumnya. Model `ocg/deepseek-v4.1-flash` lulus tes koneksi dan evaluasi nyata. Sebanyak 52 role bot tim uji sudah diperbarui sebelumnya; baru satu primary Hybrid diperbarui pada fase terbaru. Belum ada bukti semua 120 Hybrid menghasilkan keputusan baru dan valid.

Akses web desktop berulang kali kosong saat memuat MCP state. Pembaruan massal model melalui UI belum selesai. Engine native tetap memperbarui state; tidak dilakukan stop/restart atau edit langsung state JSON.

## Tim dan pair yang ditetapkan

Kolom pair adalah konfigurasi trader saat snapshot, bukan klaim posisi terbuka di setiap pair.

| Tim | Trader | Rotasi | Jumlah pair diizinkan | Pair saat snapshot |
| --- | --- | --- | --- | --- |
| Uji BTC FULL AI | 1 | aktif | 32 | FETUSDT |
| Uji BTC HYBRID 1D | 10 | aktif | 32 | ADAUSDT, ALGOUSDT, APTUSDT, AVAXUSDT, BTCUSDT, DOTUSDT, ETHUSDT, FETUSDT, LTCUSDT, TIAUSDT |
| Uji BTC HYBRID 4H | 10 | aktif | 32 | ALGOUSDT, ARUSDT, ATOMUSDT, BTCUSDT, DOTUSDT, FETUSDT, LTCUSDT, RENDERUSDT, SUIUSDT, XLMUSDT |
| Uji BTC HYBRID 1H | 10 | aktif | 32 | AAVEUSDT, ARUSDT, BNBUSDT, BTCUSDT, ETCUSDT, ETHUSDT, FETUSDT, INJUSDT, LTCUSDT, SOLUSDT |
| Uji BTC HYBRID 15M | 10 | aktif | 32 | ARUSDT, ATOMUSDT, BTCUSDT, DOTUSDT, FETUSDT, FILUSDT, LTCUSDT, PEPEUSDT, SEIUSDT, UNIUSDT |
| Uji BTC HYBRID 5M | 10 | aktif | 32 | ALGOUSDT, ARUSDT, ATOMUSDT, AVAXUSDT, BTCUSDT, DOGEUSDT, FETUSDT, LTCUSDT, SEIUSDT, SOLUSDT |
| Uji BTC HYBRID 1M | 10 | aktif | 32 | AAVEUSDT, APTUSDT, ARUSDT, ATOMUSDT, BTCUSDT, DOGEUSDT, DOTUSDT, LINKUSDT, LTCUSDT, TIAUSDT |
| Uji BTC SCRIPT 1D | 10 | aktif | 32 | ALGOUSDT, APTUSDT, ARUSDT, BTCUSDT, DOTUSDT, LTCUSDT, PEPEUSDT, SOLUSDT, WIFUSDT, XLMUSDT |
| Uji BTC SCRIPT 4H | 10 | aktif | 32 | ALGOUSDT, ARUSDT, BTCUSDT, DOTUSDT, ETCUSDT, LINKUSDT, LTCUSDT, SOLUSDT, TIAUSDT, UNIUSDT |
| Uji BTC SCRIPT 1H | 10 | aktif | 32 | APTUSDT, ARUSDT, BTCUSDT, DOTUSDT, FETUSDT, HBARUSDT, LTCUSDT, SOLUSDT, TIAUSDT, XLMUSDT |
| Uji BTC SCRIPT 15M | 10 | aktif | 32 | AAVEUSDT, ARUSDT, ATOMUSDT, BTCUSDT, DOTUSDT, FETUSDT, LTCUSDT, SEIUSDT, SOLUSDT, UNIUSDT |
| Uji BTC SCRIPT 5M | 10 | aktif | 32 | ARUSDT, ATOMUSDT, BNBUSDT, BTCUSDT, DOTUSDT, ETCUSDT, FETUSDT, ICPUSDT, LTCUSDT, RENDERUSDT |
| Uji BTC SCRIPT 1M | 10 | aktif | 32 | ARUSDT, ATOMUSDT, BTCUSDT, DOTUSDT, ETHUSDT, FETUSDT, ICPUSDT, LTCUSDT, SOLUSDT, SUIUSDT |

Semua 13 tim uji mengizinkan 32 pair. Batas cluster/risiko tetap berlaku. Tim lama Kolab, High Volatility, dan Jaguar tidak termasuk tabel tim uji ini.

## Kode dan pemasangan

Patch timeframe/candle/Hybrid sudah dibuild dan diuji di `codex/lead-rotation-recovery`, **belum dipasang**. Runtime masih menunjukkan 12 candle. Source dan binary hasil build tidak otomatis mengganti engine aktif.

Tidak ada bot dihentikan untuk pencatatan ini. Tidak ada order, transfer, perubahan saldo, API key, atau kredensial yang dijalankan/disalin selama dokumentasi.
