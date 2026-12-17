---
tipe: evaluasi
proyek: Bot Trading
tanggal: 2026-12-17
tags: [caricuan, testnet, evaluasi]
---

# Evaluasi pertama · 100 posisi WR26 dan WR3

[[Bot Trading]] · Binance Spot Testnet · 17 Desember 2026 · WIB

**24 menang, 76 rugi, bersih −7,7742 USDT.** Hasil sebelum biaya sudah negatif sebesar 2,5014 USDT. Biaya 5,2728 USDT memperbesar rugi. Ada 15 posisi dengan laba kotor positif yang akhirnya rugi. Rata-rata bersih −0,0777 USDT per posisi, profit factor 0.525, penurunan maksimum PnL terealisasi dari puncak 8.7168 USDT.

## Apa yang perlu diperiksa dahulu

1. **Eksekusi stop loss dan konsentrasi di FRAXUSDT.** Sebanyak 25 stop loss menghasilkan −11,6333 USDT. Tujuh posisi FRAX mencatat enam kekalahan dan total −3,9688 USDT, sekitar 51% dari rugi bersih keseluruhan. Angka FRAX dan stop loss saling tumpang tindih. Periksa jarak harga pemicu terhadap harga jual aktual dan penerapan jeda lintas tim.
2. **Biaya pada posisi tanpa kelanjutan momentum.** Sebanyak 40 exit karena batas waktu menghasilkan −0,0959 USDT sebelum biaya dan −2,0893 USDT sesudahnya. Periksa kecukupan pergerakan harga terhadap biaya sebelum masuk. Satu TP di PORTALUSDT berakhir −0,0181 USDT. Gunakan PnL bersih untuk menilai kemenangan.
3. **Ketergantungan pada satu transaksi.** MACD menghasilkan +3,5488 USDT dari 30 posisi. Tanpa satu TP INITUSDT sebesar +5,5608 USDT, 29 sisanya menghasilkan −2,0120 USDT. VWAP menang 7 dari 14 tetapi rugi 0,7633 USDT. Semua tim WR3 masih negatif. Belum ada bukti yang cukup untuk menaikkan bobot strategi.
4. **WR naik saat kerugian membesar.** Pada 50 posisi terakhir WR naik dari 22% menjadi 26%, sementara rugi bersih meningkat dari 1,1553 ke 6,6189 USDT. Perubahan ukuran order, aset dan aturan selama sesi membatasi kesimpulan tentang penyebabnya.

## Batas evaluasi dan pengujian berikutnya

Posisi pertama dibuka pukul 07.11.02. Urutan mengikuti waktu penutupan dari 07.26.01 hingga 21.01.34. Ada 25 dari 28 trader dengan posisi selesai. Setiap baris mewakili satu posisi lengkap. Posisi terbuka dikecualikan. Posisi ke-101 BTCUSDT ditutup pukul 21.03.02 dengan hasil −2,0676 USDT dan disimpan terpisah.

Proteksi baru mulai pukul 20.41.27, disusul pembaruan cadangan bid pukul 20.45.09 (versi akhir `6f81fb3`). Dari 11 posisi yang ditutup setelah proteksi mulai, sembilan sudah dibuka sebelumnya. Hanya posisi 99 DOT dan 100 ETH dibuka sesudahnya. Keduanya rugi dengan total −0,2887 USDT. **Dua posisi belum cukup untuk menilai perubahan.**

Untuk uji berikutnya, hitung 100 posisi yang **dibuka** sejak 20.41.27, termasuk DOT dan ETH. Pertahankan target alokasi 100% dengan ambang estimasi 90% serta interval 1m dan 5m selama pengamatan. Pisahkan posisi lama termasuk interval 15m. Bandingkan PnL bersih per posisi dan per nilai beli, profit factor, drawdown, biaya exit waktu dan selisih eksekusi stop. Catat perubahan versi. Ini usulan evaluasi, tanpa perubahan konfigurasi.

## Sumber dan metode

- [[Posisi-100.csv|100 posisi dalam CSV]] dan [[Jurnal-100.json|jurnal lengkap dengan riwayat perubahan SL dan TP adaptif]]. Data berasal dari jurnal desktop CariCuan. Nomor urut menggantikan ID internal dan nomor order. Waktu berakhiran Z memakai UTC.
- [[Setelah-100.json|Penutupan tambahan]] sampai 2026-12-17 21:06:35 WIB. Tidak masuk tabel.
- [[Uji-filter-83.csv|Uji retrospektif pada 83 posisi awal]]. Filter candle dan memori menyisakan 31 posisi, 6 menang, bersih −0,9967 USDT dibanding −6,3115 USDT semula. Uji ini memakai exit historis tanpa simulasi order book atau exit baru. Sampel bertumpang tindih dengan evaluasi pertama.
- PnL bersih = hasil jual dikurangi biaya masuk. PnL kotor = bersih ditambah biaya tercatat. Kolom hasil relatif membagi PnL bersih dengan jumlah nilai pembelian, sehingga modal yang dipakai berulang ikut dihitung berulang. Semua nominal dalam USDT. Drawdown dihitung dari akumulasi posisi tertutup. Kelompok pada tabel berbeda dapat memuat posisi yang sama.

## Periode

| Kelompok | N | Menang | Rugi | WR | Kotor | Biaya | Bersih | Hasil relatif |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Semua | 100 | 24 | 76 | 24.0% | -2.5014 | 5.2728 | -7.7742 | -0.294% |
| 50 awal | 50 | 11 | 39 | 22.0% | +1.3026 | 2.4579 | -1.1553 | -0.094% |
| 50 akhir | 50 | 13 | 37 | 26.0% | -3.8040 | 2.8149 | -6.6189 | -0.469% |
| Entry lama | 98 | 24 | 74 | 24.5% | -2.3660 | 5.1195 | -7.4855 | -0.292% |
| Entry baru | 2 | 0 | 2 | 0.0% | -0.1354 | 0.1532 | -0.2887 | -0.376% |

## Jenis exit

| Kelompok | N | Menang | Rugi | WR | Kotor | Biaya | Bersih | Hasil relatif |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SELL | 70 | 20 | 50 | 28.6% | +0.3842 | 3.4488 | -3.0647 | -0.178% |
| SL | 25 | 0 | 25 | 0.0% | -10.1080 | 1.5254 | -11.6333 | -1.514% |
| TP | 5 | 4 | 1 | 80.0% | +7.2224 | 0.2986 | +6.9238 | +4.748% |

## Mode

| Kelompok | N | Menang | Rugi | WR | Kotor | Biaya | Bersih | Hasil relatif |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ai | 11 | 2 | 9 | 18.2% | -0.7182 | 0.6064 | -1.3246 | -0.436% |
| hybrid | 89 | 22 | 67 | 24.7% | -1.7832 | 4.6664 | -6.4496 | -0.276% |

## Strategi

| Kelompok | N | Menang | Rugi | WR | Kotor | Biaya | Bersih | Hasil relatif |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| bb_reversion | 2 | 0 | 2 | 0.0% | +0.0697 | 0.1100 | -0.0403 | -0.073% |
| breakout_volume | 17 | 3 | 14 | 17.6% | -2.7281 | 1.0287 | -3.7568 | -0.728% |
| ema_cross | 14 | 2 | 12 | 14.3% | -2.5863 | 0.7859 | -3.3722 | -0.855% |
| macd_momentum | 30 | 8 | 22 | 26.7% | +5.0193 | 1.4705 | +3.5488 | +0.484% |
| multi_factor | 18 | 3 | 15 | 16.7% | -2.1973 | 0.9454 | -3.1427 | -0.663% |
| rsi_signal | 5 | 1 | 4 | 20.0% | +0.0284 | 0.2761 | -0.2477 | -0.179% |
| vwap_pullback | 14 | 7 | 7 | 50.0% | -0.1072 | 0.6562 | -0.7633 | -0.232% |

## Interval

| Kelompok | N | Menang | Rugi | WR | Kotor | Biaya | Bersih | Hasil relatif |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 15m | 2 | 1 | 1 | 50.0% | +0.0902 | 0.0443 | +0.0459 | +0.208% |
| 1m | 60 | 11 | 49 | 18.3% | -0.8634 | 3.4571 | -4.3205 | -0.250% |
| 5m | 38 | 12 | 26 | 31.6% | -1.7282 | 1.7714 | -3.4996 | -0.394% |

## Profil WR3 dan pembanding WR26

| Kelompok | N | Menang | Rugi | WR | Kotor | Biaya | Bersih | Hasil relatif |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Balanced | 38 | 12 | 26 | 31.6% | -0.6132 | 1.8872 | -2.5005 | -0.265% |
| Conservative | 14 | 2 | 12 | 14.3% | -1.3094 | 0.6428 | -1.9523 | -0.606% |
| Exploration | 26 | 4 | 22 | 15.4% | -1.5704 | 1.0881 | -2.6586 | -0.487% |
| WR26 | 22 | 6 | 16 | 27.3% | +0.9917 | 1.6546 | -0.6629 | -0.080% |

## Tim

| Kelompok | N | Menang | Rugi | WR | Kotor | Biaya | Bersih | Hasil relatif |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| WR26-B | 1 | 0 | 1 | 0.0% | -0.0373 | 0.0192 | -0.0565 | -0.587% |
| WR26-D | 2 | 1 | 1 | 50.0% | +0.1327 | 0.1249 | +0.0078 | +0.012% |
| WR26-E | 6 | 2 | 4 | 33.3% | +5.2639 | 0.3786 | +4.8853 | +2.615% |
| WR26-F | 5 | 1 | 4 | 20.0% | -1.2509 | 0.4182 | -1.6690 | -0.795% |
| WR26-H | 5 | 1 | 4 | 20.0% | -1.8703 | 0.4918 | -2.3621 | -0.956% |
| WR26-I | 1 | 1 | 0 | 100.0% | +0.1633 | 0.0250 | +0.1383 | +1.113% |
| WR26-J | 2 | 0 | 2 | 0.0% | -1.4098 | 0.1969 | -1.6067 | -1.619% |
| WR3 Defensive | 14 | 2 | 12 | 14.3% | -1.3094 | 0.6428 | -1.9523 | -0.606% |
| WR3 Flash | 14 | 2 | 12 | 14.3% | -0.6001 | 0.5542 | -1.1543 | -0.416% |
| WR3 Full AI | 11 | 2 | 9 | 18.2% | -0.7182 | 0.6064 | -1.3246 | -0.436% |
| WR3 Micro Cap | 12 | 2 | 10 | 16.7% | -0.9703 | 0.5340 | -1.5043 | -0.562% |
| WR3 Reversal | 10 | 2 | 8 | 20.0% | +0.1344 | 0.5518 | -0.4174 | -0.151% |
| WR3 Trend | 17 | 8 | 9 | 47.1% | -0.0294 | 0.7291 | -0.7585 | -0.208% |

## Pair

| Kelompok | N | Menang | Rugi | WR | Kotor | Biaya | Bersih | Hasil relatif |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ACTUSDT | 1 | 0 | 1 | 0.0% | -0.0000 | 0.0083 | -0.0083 | -0.200% |
| ADAUSDT | 1 | 1 | 0 | 100.0% | +0.1275 | 0.0251 | +0.1024 | +0.819% |
| ALGOUSDT | 1 | 0 | 1 | 0.0% | -0.1100 | 0.0547 | -0.1647 | -0.600% |
| APTUSDT | 3 | 1 | 2 | 33.3% | +0.0087 | 0.1653 | -0.1566 | -0.189% |
| ARBUSDT | 2 | 0 | 2 | 0.0% | +0.0429 | 0.0665 | -0.0236 | -0.071% |
| ARKUSDT | 2 | 0 | 2 | 0.0% | -0.1936 | 0.1097 | -0.3033 | -0.551% |
| ATOMUSDT | 1 | 0 | 1 | 0.0% | -0.0000 | 0.0552 | -0.0552 | -0.200% |
| AVAXUSDT | 2 | 0 | 2 | 0.0% | -0.1182 | 0.0650 | -0.1831 | -0.562% |
| BARDUSDT | 2 | 0 | 2 | 0.0% | -0.3568 | 0.0678 | -0.4246 | -1.244% |
| BNBUSDT | 1 | 0 | 1 | 0.0% | -0.0182 | 0.0550 | -0.0732 | -0.266% |
| BTCUSDT | 1 | 0 | 1 | 0.0% | -0.0373 | 0.0192 | -0.0565 | -0.587% |
| CFXUSDT | 1 | 1 | 0 | 100.0% | +0.1620 | 0.0141 | +0.1479 | +2.128% |
| CHIPUSDT | 1 | 0 | 1 | 0.0% | -0.3739 | 0.0538 | -0.4277 | -1.579% |
| DOTUSDT | 2 | 0 | 2 | 0.0% | -0.0914 | 0.1090 | -0.2004 | -0.367% |
| EDENUSDT | 4 | 0 | 4 | 0.0% | -0.9001 | 0.1792 | -1.0793 | -1.197% |
| EGLDUSDT | 1 | 0 | 1 | 0.0% | -0.5443 | 0.0548 | -0.5991 | -2.164% |
| ETHUSDT | 4 | 2 | 2 | 50.0% | +0.2772 | 0.2650 | +0.0122 | +0.009% |
| FFUSDT | 2 | 0 | 2 | 0.0% | -0.3792 | 0.1100 | -0.4891 | -0.886% |
| FLOKIUSDT | 1 | 0 | 1 | 0.0% | -0.2937 | 0.0552 | -0.3489 | -1.257% |
| FRAXUSDT | 7 | 1 | 6 | 14.3% | -3.2800 | 0.6888 | -3.9688 | -1.146% |
| GLMRUSDT | 1 | 0 | 1 | 0.0% | -0.0697 | 0.0553 | -0.1250 | -0.451% |
| HYPEUSDT | 1 | 1 | 0 | 100.0% | +0.0711 | 0.0555 | +0.0155 | +0.056% |
| ICPUSDT | 1 | 1 | 0 | 100.0% | +0.2831 | 0.0552 | +0.2279 | +0.829% |
| IMXUSDT | 1 | 1 | 0 | 100.0% | +0.1633 | 0.0250 | +0.1383 | +1.113% |
| INITUSDT | 11 | 3 | 8 | 27.3% | +4.0130 | 0.7967 | +3.2162 | +0.811% |
| LINKUSDT | 2 | 0 | 2 | 0.0% | -0.0567 | 0.0664 | -0.1231 | -0.370% |
| LTCUSDT | 4 | 1 | 3 | 25.0% | +0.0138 | 0.1795 | -0.1657 | -0.184% |
| NEARUSDT | 2 | 2 | 0 | 100.0% | +0.2160 | 0.1108 | +0.1052 | +0.190% |
| NOTUSDT | 4 | 2 | 2 | 50.0% | -0.7090 | 0.2207 | -0.9297 | -0.839% |
| NVDABUSDT | 1 | 0 | 1 | 0.0% | -0.1235 | 0.0552 | -0.1787 | -0.646% |
| PORTALUSDT | 2 | 1 | 1 | 50.0% | +0.2089 | 0.0671 | +0.1418 | +0.424% |
| PROMUSDT | 2 | 0 | 2 | 0.0% | -0.0733 | 0.0661 | -0.1394 | -0.421% |
| REDUSDT | 1 | 1 | 0 | 100.0% | +0.1077 | 0.0556 | +0.0521 | +0.188% |
| SAPIENUSDT | 1 | 0 | 1 | 0.0% | -0.1025 | 0.0554 | -0.1579 | -0.568% |
| SNDKBUSDT | 1 | 0 | 1 | 0.0% | -0.0259 | 0.0135 | -0.0394 | -0.581% |
| SNXXBUSDT | 3 | 1 | 2 | 33.3% | -0.5724 | 0.1640 | -0.7364 | -0.894% |
| SOLUSDT | 1 | 0 | 1 | 0.0% | -0.0344 | 0.0555 | -0.0900 | -0.324% |
| SOXLBUSDT | 3 | 0 | 3 | 0.0% | -0.3730 | 0.1239 | -0.4969 | -0.799% |
| SOXSBUSDT | 1 | 0 | 1 | 0.0% | +0.0490 | 0.0551 | -0.0061 | -0.022% |
| STRKUSDT | 5 | 3 | 2 | 60.0% | +0.8602 | 0.2366 | +0.6236 | +0.529% |
| SUIUSDT | 3 | 0 | 3 | 0.0% | +0.0012 | 0.1241 | -0.1229 | -0.198% |
| UNIUSDT | 2 | 1 | 1 | 50.0% | +0.1327 | 0.1110 | +0.0216 | +0.039% |
| WLDUSDT | 2 | 0 | 2 | 0.0% | -0.1444 | 0.0693 | -0.2137 | -0.615% |
| XLMUSDT | 1 | 0 | 1 | 0.0% | -0.0290 | 0.0138 | -0.0428 | -0.618% |
| XRPUSDT | 1 | 0 | 1 | 0.0% | -0.1008 | 0.0550 | -0.1558 | -0.565% |
| ZECUSDT | 2 | 0 | 2 | 0.0% | -0.0451 | 0.1095 | -0.1546 | -0.282% |
| ZROUSDT | 1 | 0 | 1 | 0.0% | -0.0832 | 0.0554 | -0.1385 | -0.499% |

## Kondisi pasar

| Kelompok | N | Menang | Rugi | WR | Kotor | Biaya | Bersih | Hasil relatif |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| down | 9 | 3 | 6 | 33.3% | +0.4146 | 0.4211 | -0.0065 | -0.003% |
| sideways | 27 | 6 | 21 | 22.2% | -2.1297 | 1.4503 | -3.5800 | -0.492% |
| up | 64 | 15 | 49 | 23.4% | -0.7863 | 3.4014 | -4.1877 | -0.246% |

## Trader

| Kelompok | N | Menang | Rugi | WR | Kotor | Biaya | Bersih | Hasil relatif |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| WR26-A BTC EMA | 0 | 0 | 0 | — | +0.0000 | 0.0000 | +0.0000 | — |
| WR26-B BTC MACD | 1 | 0 | 1 | 0.0% | -0.0373 | 0.0192 | -0.0565 | -0.587% |
| WR26-C BTC AI | 0 | 0 | 0 | — | +0.0000 | 0.0000 | +0.0000 | — |
| WR26-D Scout MACD | 2 | 1 | 1 | 50.0% | +0.1327 | 0.1249 | +0.0078 | +0.012% |
| WR26-E INIT Scalper | 6 | 2 | 4 | 33.3% | +5.2639 | 0.3786 | +4.8853 | +2.615% |
| WR26-F INIT EMA | 5 | 1 | 4 | 20.0% | -1.2509 | 0.4182 | -1.6690 | -0.795% |
| WR26-G IMX Bollinger | 0 | 0 | 0 | — | +0.0000 | 0.0000 | +0.0000 | — |
| WR26-H FRAX Breakout | 5 | 1 | 4 | 20.0% | -1.8703 | 0.4918 | -2.3621 | -0.956% |
| WR26-I IMX VWAP | 1 | 1 | 0 | 100.0% | +0.1633 | 0.0250 | +0.1383 | +1.113% |
| WR26-J FRAX Multi-Factor | 2 | 0 | 2 | 0.0% | -1.4098 | 0.1969 | -1.6067 | -1.619% |
| WR3 Defensive 1 EMA | 4 | 1 | 3 | 25.0% | -0.2526 | 0.1792 | -0.4319 | -0.481% |
| WR3 Defensive 2 MultiFactor | 5 | 0 | 5 | 0.0% | -0.1575 | 0.2343 | -0.3919 | -0.334% |
| WR3 Defensive 3 VWAP | 5 | 1 | 4 | 20.0% | -0.8993 | 0.2293 | -1.1285 | -0.980% |
| WR3 Flash 1 Momentum | 5 | 0 | 5 | 0.0% | -0.3050 | 0.1904 | -0.4954 | -0.519% |
| WR3 Flash 2 Breakout | 3 | 0 | 3 | 0.0% | -0.2231 | 0.1243 | -0.3474 | -0.557% |
| WR3 Flash 3 Scalping | 6 | 2 | 4 | 33.3% | -0.0721 | 0.2395 | -0.3116 | -0.260% |
| WR3 Full AI 1 AI-Momentum | 5 | 1 | 4 | 20.0% | -0.2013 | 0.2762 | -0.4775 | -0.345% |
| WR3 Full AI 2 AI-Reversal | 1 | 0 | 1 | 0.0% | +0.0410 | 0.0555 | -0.0145 | -0.052% |
| WR3 Full AI 3 AI-Adaptive | 5 | 1 | 4 | 20.0% | -0.5579 | 0.2747 | -0.8326 | -0.604% |
| WR3 Micro Cap 1 VolumeSpike | 4 | 2 | 2 | 50.0% | -0.0122 | 0.1802 | -0.1924 | -0.213% |
| WR3 Micro Cap 2 Momentum | 3 | 0 | 3 | 0.0% | -0.3356 | 0.1214 | -0.4570 | -0.750% |
| WR3 Micro Cap 3 Breakout | 5 | 0 | 5 | 0.0% | -0.6225 | 0.2324 | -0.8549 | -0.733% |
| WR3 Reversal 1 RSI | 5 | 1 | 4 | 20.0% | +0.0284 | 0.2761 | -0.2477 | -0.179% |
| WR3 Reversal 2 Bollinger | 1 | 0 | 1 | 0.0% | +0.0287 | 0.0544 | -0.0257 | -0.095% |
| WR3 Reversal 3 MeanReversion | 4 | 1 | 3 | 25.0% | +0.0773 | 0.2212 | -0.1440 | -0.130% |
| WR3 Trend 1 EMA | 5 | 0 | 5 | 0.0% | -1.0828 | 0.1885 | -1.2714 | -1.340% |
| WR3 Trend 2 MACD | 8 | 4 | 4 | 50.0% | +0.5019 | 0.3600 | +0.1420 | +0.079% |
| WR3 Trend 3 VWAP | 4 | 4 | 0 | 100.0% | +0.5515 | 0.1807 | +0.3709 | +0.411% |

## Urutan transaksi

| No | Buka WIB | Tutup WIB | Trader | Pair | Interval | Exit | Bersih | Kumulatif |
|---:|---|---|---|---|---|---|---:|---:|
| 1 | 07:11:02 | 07:26:01 | WR26-E INIT Scalper | INITUSDT | 1m | SELL | -0.0402 | -0.0402 |
| 2 | 07:27:02 | 07:28:04 | WR26-E INIT Scalper | INITUSDT | 1m | SELL | -0.0483 | -0.0885 |
| 3 | 07:38:03 | 07:54:00 | WR26-E INIT Scalper | INITUSDT | 1m | SELL | +0.0156 | -0.0729 |
| 4 | 07:52:01 | 08:02:35 | WR26-F INIT EMA | INITUSDT | 1m | SL | -0.1557 | -0.2286 |
| 5 | 08:11:05 | 08:22:04 | WR26-E INIT Scalper | INITUSDT | 1m | SELL | -0.0453 | -0.2739 |
| 6 | 07:53:43 | 08:38:29 | WR26-I IMX VWAP | IMXUSDT | 5m | TP | +0.1383 | -0.1356 |
| 7 | 08:11:05 | 08:47:05 | WR26-F INIT EMA | INITUSDT | 1m | SELL | -0.1404 | -0.2759 |
| 8 | 08:42:03 | 08:51:07 | WR26-H FRAX Breakout | FRAXUSDT | 1m | SL | -0.6521 | -0.9280 |
| 9 | 08:59:01 | 09:08:39 | WR26-H FRAX Breakout | FRAXUSDT | 1m | TP | +0.6737 | -0.2542 |
| 10 | 09:09:16 | 09:10:12 | WR26-H FRAX Breakout | FRAXUSDT | 1m | SL | -0.7640 | -1.0182 |
| 11 | 09:02:03 | 09:15:18 | WR26-F INIT EMA | INITUSDT | 1m | SL | -0.5551 | -1.5733 |
| 12 | 09:02:04 | 09:15:19 | WR26-E INIT Scalper | INITUSDT | 1m | SL | -0.5574 | -2.1307 |
| 13 | 10:07:21 | 10:14:12 | WR26-F INIT EMA | INITUSDT | 1m | SL | -0.9273 | -3.0580 |
| 14 | 10:47:03 | 10:57:41 | WR26-F INIT EMA | INITUSDT | 1m | SELL | +0.1094 | -2.9486 |
| 15 | 12:29:03 | 12:42:49 | WR26-H FRAX Breakout | FRAXUSDT | 1m | SL | -1.3383 | -4.2869 |
| 16 | 13:18:07 | 13:22:35 | WR26-H FRAX Breakout | FRAXUSDT | 1m | SELL | -0.2815 | -4.5684 |
| 17 | 15:45:06 | 15:48:05 | WR3 Flash 1 Momentum | SOLUSDT | 1m | SELL | -0.0900 | -4.6584 |
| 18 | 15:10:24 | 15:58:56 | WR3 Trend 3 VWAP | UNIUSDT | 5m | SELL | +0.0286 | -4.6298 |
| 19 | 15:18:03 | 16:00:12 | WR3 Trend 1 EMA | LINKUSDT | 5m | SELL | -0.0051 | -4.6349 |
| 20 | 10:07:21 | 16:13:58 | WR26-E INIT Scalper | INITUSDT | 1m | TP | +5.5608 | +0.9259 |
| 21 | 15:10:25 | 16:25:00 | WR3 Trend 2 MACD | NEARUSDT | 5m | SELL | +0.0167 | +0.9426 |
| 22 | 16:41:10 | 16:55:46 | WR3 Trend 2 MACD | SNXXBUSDT | 5m | SL | -0.2668 | +0.6759 |
| 23 | 17:18:51 | 17:24:13 | WR3 Flash 1 Momentum | WLDUSDT | 1m | SL | -0.0643 | +0.6116 |
| 24 | 17:08:18 | 17:41:26 | WR3 Full AI 3 AI-Adaptive | NEARUSDT | 5m | SELL | +0.0885 | +0.7001 |
| 25 | 17:37:29 | 17:42:11 | WR3 Flash 1 Momentum | XRPUSDT | 1m | SELL | -0.1558 | +0.5443 |
| 26 | 17:49:44 | 17:54:26 | WR3 Flash 1 Momentum | LTCUSDT | 1m | SELL | -0.1634 | +0.3809 |
| 27 | 18:02:57 | 18:02:58 | WR3 Trend 2 MACD | PORTALUSDT | 5m | TP | -0.0181 | +0.3628 |
| 28 | 17:52:52 | 18:04:43 | WR3 Defensive 1 EMA | STRKUSDT | 5m | SL | -0.0588 | +0.3040 |
| 29 | 18:01:39 | 18:10:53 | WR3 Full AI 1 AI-Momentum | HYPEUSDT | 1m | SELL | +0.0155 | +0.3195 |
| 30 | 17:58:57 | 18:11:04 | WR3 Micro Cap 2 Momentum | PROMUSDT | 1m | SELL | -0.0021 | +0.3174 |
| 31 | 18:03:59 | 18:11:04 | WR3 Flash 3 Scalping | ACTUSDT | 1m | SELL | -0.0083 | +0.3091 |
| 32 | 18:02:27 | 18:14:35 | WR3 Micro Cap 3 Breakout | BARDUSDT | 1m | SELL | -0.1248 | +0.1842 |
| 33 | 18:09:08 | 18:17:04 | WR3 Flash 1 Momentum | ARBUSDT | 1m | SELL | -0.0219 | +0.1623 |
| 34 | 18:07:21 | 18:19:27 | WR3 Flash 2 Breakout | LTCUSDT | 1m | SELL | -0.0138 | +0.1484 |
| 35 | 18:13:44 | 18:22:56 | WR3 Full AI 1 AI-Momentum | BNBUSDT | 1m | SELL | -0.0732 | +0.0752 |
| 36 | 18:03:51 | 18:25:06 | WR3 Trend 1 EMA | SUIUSDT | 5m | SELL | -0.0470 | +0.0282 |
| 37 | 18:02:16 | 18:27:03 | WR3 Defensive 3 VWAP | SOXLBUSDT | 5m | SL | -0.0677 | -0.0395 |
| 38 | 18:16:46 | 18:28:59 | WR3 Flash 3 Scalping | AVAXUSDT | 1m | SELL | -0.0157 | -0.0552 |
| 39 | 17:59:59 | 18:30:09 | WR3 Defensive 2 MultiFactor | SNDKBUSDT | 5m | SELL | -0.0394 | -0.0946 |
| 40 | 18:27:30 | 18:37:21 | WR3 Micro Cap 1 VolumeSpike | EDENUSDT | 1m | SL | -0.1300 | -0.2246 |
| 41 | 17:59:11 | 18:44:25 | WR3 Full AI 3 AI-Adaptive | NVDABUSDT | 5m | SELL | -0.1787 | -0.4033 |
| 42 | 18:08:42 | 18:45:08 | WR3 Trend 2 MACD | XLMUSDT | 5m | SELL | -0.0428 | -0.4461 |
| 43 | 18:35:49 | 18:47:55 | WR3 Micro Cap 3 Breakout | PROMUSDT | 1m | SELL | -0.1373 | -0.5834 |
| 44 | 18:36:40 | 18:48:53 | WR3 Micro Cap 2 Momentum | SAPIENUSDT | 1m | SELL | -0.1579 | -0.7413 |
| 45 | 18:01:11 | 18:54:14 | WR3 Trend 3 VWAP | CFXUSDT | 5m | SELL | +0.1479 | -0.5933 |
| 46 | 18:36:58 | 18:54:25 | WR3 Full AI 1 AI-Momentum | STRKUSDT | 1m | SELL | -0.0077 | -0.6010 |
| 47 | 18:42:54 | 18:55:00 | WR3 Flash 3 Scalping | DOTUSDT | 1m | SELL | -0.0063 | -0.6073 |
| 48 | 18:43:56 | 18:56:05 | WR3 Flash 2 Breakout | ZROUSDT | 1m | SELL | -0.1385 | -0.7459 |
| 49 | 18:47:01 | 19:00:38 | WR3 Defensive 3 VWAP | EGLDUSDT | 5m | SL | -0.5991 | -1.3449 |
| 50 | 18:48:44 | 19:01:04 | WR3 Micro Cap 1 VolumeSpike | NOTUSDT | 1m | SELL | +0.1897 | -1.1553 |
| 51 | 18:34:14 | 19:04:37 | WR3 Reversal 3 MeanReversion | LTCUSDT | 1m | SELL | +0.0127 | -1.1426 |
| 52 | 18:37:23 | 19:07:33 | WR3 Defensive 2 MultiFactor | UNIUSDT | 5m | SELL | -0.0070 | -1.1496 |
| 53 | 19:02:42 | 19:14:55 | WR3 Micro Cap 1 VolumeSpike | NOTUSDT | 1m | SELL | +0.0256 | -1.1240 |
| 54 | 19:14:06 | 19:16:33 | WR26-J FRAX Multi-Factor | FRAXUSDT | 1m | SL | -0.6814 | -1.8054 |
| 55 | 19:05:52 | 19:18:18 | WR3 Flash 3 Scalping | FLOKIUSDT | 1m | SL | -0.3489 | -2.1543 |
| 56 | 18:34:25 | 19:19:34 | WR3 Trend 1 EMA | ARBUSDT | 5m | SELL | -0.0017 | -2.1560 |
| 57 | 19:10:56 | 19:20:12 | WR3 Reversal 3 MeanReversion | WLDUSDT | 1m | SELL | -0.1494 | -2.3054 |
| 58 | 19:09:39 | 19:22:00 | WR3 Micro Cap 2 Momentum | EDENUSDT | 1m | SELL | -0.2970 | -2.6024 |
| 59 | 19:21:52 | 19:23:39 | WR3 Trend 1 EMA | NOTUSDT | 5m | SL | -0.6057 | -3.2080 |
| 60 | 19:21:52 | 19:24:05 | WR3 Full AI 1 AI-Momentum | LINKUSDT | 1m | SELL | -0.1180 | -3.3260 |
| 61 | 19:08:32 | 19:27:30 | WR3 Defensive 3 VWAP | CHIPUSDT | 5m | SL | -0.4277 | -3.7537 |
| 62 | 18:47:55 | 19:30:09 | WR3 Full AI 3 AI-Adaptive | SUIUSDT | 5m | SELL | -0.0356 | -3.7893 |
| 63 | 19:17:53 | 19:30:09 | WR3 Micro Cap 3 Breakout | SOXLBUSDT | 1m | SELL | -0.1034 | -3.8927 |
| 64 | 19:27:53 | 19:32:14 | WR3 Reversal 1 RSI | STRKUSDT | 1m | SELL | +0.0903 | -3.8024 |
| 65 | 18:47:16 | 19:32:28 | WR3 Trend 2 MACD | ICPUSDT | 5m | SELL | +0.2279 | -3.5745 |
| 66 | 19:29:44 | 19:39:00 | WR3 Full AI 1 AI-Momentum | FFUSDT | 1m | SELL | -0.2941 | -3.8687 |
| 67 | 19:10:36 | 19:40:44 | WR3 Defensive 2 MultiFactor | GLMRUSDT | 5m | SELL | -0.1250 | -3.9937 |
| 68 | 19:32:26 | 19:41:22 | WR3 Full AI 3 AI-Adaptive | NOTUSDT | 5m | SL | -0.5392 | -4.5330 |
| 69 | 18:57:27 | 19:42:32 | WR3 Trend 3 VWAP | SNXXBUSDT | 5m | SELL | +0.1422 | -4.3907 |
| 70 | 18:41:29 | 19:45:15 | WR3 Defensive 1 EMA | ETHUSDT | 5m | SELL | +0.1175 | -4.2732 |
| 71 | 19:46:07 | 19:47:17 | WR26-J FRAX Multi-Factor | FRAXUSDT | 1m | SL | -0.9253 | -5.1985 |
| 72 | 19:51:34 | 19:55:09 | WR3 Reversal 1 RSI | ZECUSDT | 1m | SELL | -0.1288 | -5.3273 |
| 73 | 19:37:22 | 19:58:18 | WR3 Trend 2 MACD | STRKUSDT | 5m | TP | +0.5691 | -4.7583 |
| 74 | 19:46:55 | 19:59:07 | WR3 Micro Cap 3 Breakout | ARKUSDT | 1m | SELL | -0.1896 | -4.9479 |
| 75 | 20:00:49 | 20:00:52 | WR3 Reversal 1 RSI | ARKUSDT | 1m | SELL | -0.1137 | -5.0616 |
| 76 | 19:54:59 | 20:07:09 | WR3 Flash 3 Scalping | APTUSDT | 1m | SELL | +0.0425 | -5.0191 |
| 77 | 20:00:38 | 20:15:42 | WR3 Trend 2 MACD | EDENUSDT | 5m | SL | -0.3747 | -5.3938 |
| 78 | 20:06:39 | 20:15:53 | WR3 Reversal 3 MeanReversion | SOXSBUSDT | 1m | SELL | -0.0061 | -5.3999 |
| 79 | 19:50:35 | 20:20:09 | WR3 Defensive 2 MultiFactor | ETHUSDT | 5m | SELL | -0.0358 | -5.4357 |
| 80 | 20:07:52 | 20:20:09 | WR3 Flash 2 Breakout | FFUSDT | 1m | SELL | -0.1950 | -5.6307 |
| 81 | 20:16:41 | 20:25:56 | WR3 Reversal 1 RSI | ATOMUSDT | 1m | SELL | -0.0552 | -5.6859 |
| 82 | 20:14:54 | 20:26:59 | WR3 Micro Cap 3 Breakout | BARDUSDT | 1m | SELL | -0.2998 | -5.9857 |
| 83 | 20:06:49 | 20:27:09 | WR3 Defensive 1 EMA | SOXLBUSDT | 5m | SL | -0.3258 | -6.3115 |
| 84 | 17:59:33 | 20:30:14 | WR26-D Scout MACD | ADAUSDT | 15m | SELL | +0.1024 | -6.2091 |
| 85 | 18:26:41 | 20:30:14 | WR26-B BTC MACD | BTCUSDT | 15m | SELL | -0.0565 | -6.2655 |
| 86 | 19:46:31 | 20:31:37 | WR3 Full AI 3 AI-Adaptive | AVAXUSDT | 5m | SELL | -0.1675 | -6.4330 |
| 87 | 19:48:16 | 20:33:28 | WR3 Trend 3 VWAP | REDUSDT | 5m | SELL | +0.0521 | -6.3809 |
| 88 | 19:54:10 | 20:33:47 | WR3 Trend 1 EMA | SNXXBUSDT | 5m | SL | -0.6119 | -6.9928 |
| 89 | 20:21:52 | 20:39:03 | WR3 Defensive 2 MultiFactor | APTUSDT | 5m | SL | -0.1846 | -7.1774 |
| 90 | 20:22:56 | 20:43:07 | WR3 Trend 2 MACD | STRKUSDT | 5m | SELL | +0.0307 | -7.1467 |
| 91 | 20:34:47 | 20:43:13 | WR3 Micro Cap 1 VolumeSpike | EDENUSDT | 1m | SL | -0.2776 | -7.4243 |
| 92 | 19:33:55 | 20:46:03 | WR3 Defensive 3 VWAP | PORTALUSDT | 5m | SELL | +0.1600 | -7.2643 |
| 93 | 20:36:16 | 20:46:22 | WR3 Defensive 1 EMA | ALGOUSDT | 5m | SELL | -0.1647 | -7.4291 |
| 94 | 20:37:29 | 20:46:30 | WR3 Reversal 3 MeanReversion | LTCUSDT | 1m | SELL | -0.0011 | -7.4302 |
| 95 | 20:35:04 | 20:47:06 | WR3 Flash 3 Scalping | ETHUSDT | 1m | SELL | +0.0252 | -7.4050 |
| 96 | 20:38:16 | 20:47:18 | WR3 Reversal 1 RSI | SUIUSDT | 1m | SELL | -0.0403 | -7.4453 |
| 97 | 20:38:32 | 20:47:34 | WR3 Reversal 2 Bollinger | ZECUSDT | 1m | SELL | -0.0257 | -7.4710 |
| 98 | 20:40:50 | 20:49:51 | WR3 Full AI 2 AI-Reversal | APTUSDT | 1m | SELL | -0.0145 | -7.4855 |
| 99 | 20:51:44 | 20:56:25 | WR3 Defensive 3 VWAP | DOTUSDT | 5m | SL | -0.1940 | -7.6796 |
| 100 | 21:01:31 | 21:01:34 | WR26-D Scout MACD | ETHUSDT | 5m | SELL | -0.0946 | -7.7742 |
