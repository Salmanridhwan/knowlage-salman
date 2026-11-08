---
project: jagoai-virtual
tipe: panduan
status: draf
tanggal: 2026-11-02
---

# Peta Kantor jagoai-virtual

**Produk:** jagoai-virtual (`jagoai-virtual`)
**Dokumen induk:** [[PRD jagoai-virtual]]
**Roster:** [[Roster Karyawan jagoai-virtual]]
**Buku pegawai:** [[Buku Pegawai jagoai-virtual]]
**Rincian tugas:** [[Rincian Tugas jagoai-virtual]]
**Versi:** 0.1
**Tanggal:** 2 November 2026

---

## 1. Prinsip visual

Kantor ini bukan dekorasi. Setiap benda di layar harus menjawab satu pertanyaan tentang pekerjaan.

| Prinsip | Artinya |
|---|---|
| Keadaan, bukan suasana | yang digambar adalah status karyawan, bukan latar yang bagus |
| Satu pandangan | semua yang penting terlihat tanpa menggulir |
| Bisa diperiksa | klik karakter membuka bukti, bukan hanya kartu nama |
| Jujur | yang tidak nyata diberi label, dan mode jujur bisa mematikan semuanya |

---

## 2. Denah

Grid 40 kali 26 tile. Satu tile 16 kali 16 piksel, diperbesar 3 kali di layar.

```
 x: 0                10                20                30        39
y0  ┌──────────────────────────────────────────────────────────────┐
y1  │  ▓▓ jendela ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓  ▓▓ jendela ▓▓      │
y2  │ ┌────────┐                                    ┌──────────┐  │
y3  │ │ RUANG  │  [Meja 1]        ┌─────────┐       │  RUANG   │  │
y4  │ │ BRIEF  │  [Meja 2]        │  PAPAN  │       │ SUNTING  │  │
y5  │ │ [Mira] │  [Meja 3]        │  JADWAL │       │ [Doni]   │  │
y6  │ └────────┘  [Meja 4]        └─────────┘       └──────────┘  │
y7  │             [Meja 5]                          ┌──────────┐  │
y8  │                                                │  POJOK   │  │
y9  │   [Meja 9]        ┌─────────┐                  │  STUDIO  │  │
y10 │   [Vera]          │  PAPAN  │                  │ [Dewi]   │  │
y11 │                   │PERCAKAPAN│                 └──────────┘  │
y12 │   [Meja 8]        └─────────┘                                │
y13 │   [Kiki]          [Meja 6]      [Meja 7]                     │
y14 │                   [Bayu]        [Sinta]                      │
y15 │                                                              │
y16 │ ┌───────┐                                    ┌───────────┐  │
y17 │ │       │       [Meja 10]                     │   RUANG   │  │
y18 │ │PANTRI │       [Omar]                        │   ARSIP   │  │
y19 │ │       │                                     │           │  │
y20 │ └───────┘                                     └───────────┘  │
y24 │                    ╔══════╗                                  │
y25 │                    ║PINTU ║                                  │
    └──────────────────────────────────────────────────────────────┘
```

**Catatan denah.** Meja 1 sampai 5 di kiri, 6 sampai 10 di kanan. Pantri kiri bawah, ruang arsip kanan bawah, ruang sunting kanan atas. Papan jadwal di tengah, papan percakapan di bawahnya. Kamera awal menampilkan seluruh lantai, tanpa perlu digeser.

---

## 3. Meja per karyawan

| Kode | Nama | Meja | Koordinat | Hadap | Properti khas |
|---|---|---|---|---|---|
| S-01 | Mira | ruang brief | 4, 4 | kanan | lembar brief tercetak |
| S-02 | Rian | meja 1 | 9, 3 | bawah | tumpukan kertas slot |
| S-03 | Nadia | meja 2 | 9, 4 | bawah | cangkir, banyak hapusan |
| S-04 | Bayu | meja 6 | 22, 14 | atas | buku catatan tebal |
| S-05 | Sinta | meja 7 | 27, 14 | atas | monitor tunggal, kursi rapat |
| S-06 | Doni | ruang sunting | 33, 5 | kiri | dua monitor, kabel |
| S-07 | Omar | meja 10 | 22, 18 | atas | printer kecil di samping |
| S-08 | Kiki | meja 8 | 9, 13 | bawah | map di tangan, dekat pintu |
| S-09 | Vera | meja 9 | 9, 10 | kanan | papan angka kecil |
| S-10 | Dewi | pojok studio | 33, 10 | kiri | tiga kartu warna di monitor |

**Aturan meja.** Setiap karyawan punya satu meja tetap, tidak ada meja bersama, karena kesepuluh jabatan bekerja sepanjang hari dan tidak bergiliran. Ini berbeda dari rencana awal yang memakai bangku bergiliran untuk karyawan cron, dan perbedaan itu disengaja karena sekarang semua karyawan dijalankan runtime sendiri.

---

## 4. Peta state

Lima belas state. Setiap state punya prioritas dan durasi minimum.

| State | Arti | Prioritas | Durasi minimum |
|---|---|---|---|
| `blocked` | menunggu persetujuan atau anggaran habis | 6 | sampai dilepas |
| `error` | gagal tulis, gagal render, klaim ditolak | 5 | 6 detik |
| `ship` | paket atau laporan selesai | 4 | 5 detik |
| `present` | menempel di papan atau menunjuk layar | 3 | 3 detik |
| `type` | menulis atau mengubah berkas | 3 | 1,5 detik |
| `render` | menyusun aset, merender video | 3 | 3 detik |
| `read` | membaca berkas, memantau, mencari | 2 | 1,5 detik |
| `think` | memanggil model tanpa tool | 2 | 1,5 detik |
| `walk` | berpindah tempat | 2 | sesuai jarak |
| `sit` | duduk tanpa aktivitas | 1 | bebas |
| `coffee` | istirahat di pantri | 1 | 30 detik |
| `idle` | diam di meja, layar redup | 1 | bebas |
| `sleep` | tidak ada shift hari ini | 0 | sampai masuk |
| `spawn` | masuk kantor | 1 | 1 detik |
| `review` | memeriksa keluaran orang lain | 3 | 4 detik |

**Aturan.** State berprioritas sama tidak saling menimpa sebelum durasi minimumnya habis. `blocked` hanya bisa dilepas oleh event persetujuan, bukan oleh waktu.

---

## 5. Pemicu state

Pemetaan dari kejadian nyata ke state. Semua yang di sini berasal dari berkas dan event, tidak ada yang dikarang.

| Kejadian | State | Catatan |
|---|---|---|
| `file_write`, `edit_file` | `type` | kecepatan ketik mengikuti kepadatan event |
| `read_file`, `web_search`, `web_extract` | `read` | berpindah ke jendela kalau pencarian web |
| `llm_call` tanpa tool | `think` | — |
| Canva `create_design`, `export_design` | `render` | menoleh ke layar sendiri |
| `ffmpeg` render | `render` | bilah kemajuan di layar |
| `review_pass`, `review_fail` | `review` | Omar memeriksa |
| `file_write` review | `type` | menulis laporan |
| `tool_error`, `review_fail` | `error` | ikon merah, mundur satu langkah |
| `approval_requested`, `budget_stop` | `blocked` | berdiri di dekat pintu |
| `package_ready`, `published`, `report_ready` | `ship` | 5 detik |
| posting ke papan | `present` | 3 detik |
| tidak ada event 90 detik | `coffee` atau `idle` | hanya kalau izin ambient |
| shift ditutup | keluar kantor | kursi kosong |

**Kepadatan ketik.** Event yang datang dalam jarak kurang dari 500 milidetik digabung menjadi satu tampilan mengetik, dengan kecepatan 2 sampai 12 ketukan per detik. Seratus event dalam satu menit tidak boleh membuat karakter bergetar.

---

## 6. Perilaku khas

Gerak yang membuat tiap karyawan bisa dikenali tanpa membaca papan nama. Semuanya dipicu event, bukan waktu.

| Karyawan | Gerak khas | Pemicu |
|---|---|---|
| Mira | berdiri di papan jadwal, menempel satu lembar | brief selesai ditulis |
| Rian | memindahkan lembar di papan | jadwal berubah |
| Nadia | menghapus dan menulis ulang cepat lalu melambat | varian hook dibuat |
| Bayu | membaca di jendela, berdiri | siklus pantau |
| Sinta | duduk, mengetik pendek, berhenti membaca konteks | draf balasan |
| Doni | duduk, menoleh ke layar, tidak berpindah | render video |
| Omar | berjalan ke meja Nadia atau Doni, berdiri 6 detik | ada yang ditolak |
| Kiki | berjalan cepat ke pintu, meletakkan map | antrean selesai |
| Vera | berdiri di papan angka, menunjuk satu angka | laporan selesai |
| Dewi | mundur satu langkah dari layar | aset siap diekspor |

**Aturan.** Omar hanya berjalan kalau ada penolakan nyata. Kalau tidak ada, dia duduk membaca. Berjalan tanpa pemicu dihitung cacat perangkat lunak, bukan perilaku.

---

## 7. Ambient

Perilaku pengisi waktu, selalu diredupkan dan diberi label kecil.

| Ambient | Kapan | Batas |
|---|---|---|
| `coffee` | tidak ada event 90 detik, izin ambient menyala | 30 detik, maksimal sekali per 10 menit |
| `idle` | tidak ada event 90 detik, izin ambient mati | diam di meja, layar redup |
| `walk` ke jendela | Bayu, Dewi, Sinta | 20 detik |

**Dilarang.** Ambient tidak boleh memakai `type`, `render`, `present`, atau `ship`. Karyawan yang terlihat mengetik tanpa event adalah kebohongan yang paling mudah diperiksa.

---

## 8. Kamera dan interaksi

| Aksi | Hasil |
|---|---|
| kursor di atas karakter | ringkasan state, durasi, dan satu baris penyebab |
| klik karakter | panel kanan, lima event terakhir, tombol buka berkas |
| klik meja | riwayat meja itu, siapa yang pernah duduk |
| klik papan | daftar lembar dan kolomnya |
| geser dan zoom | 0,75 sampai 2 kali, kamera awal seluruh lantai |
| tombol mode jujur | mematikan ambient dan dekorasi |
| tombol rekaman | memutar ulang shift pada tanggal tertentu |

**Tanpa suara pada versi 1.** Kalau nanti ada suara, default-nya mati, karena kantor ini sering dibuka sambil bekerja.

---

## 9. Tema waktu

| Jam | Suasana | Lampu meja |
|---|---|---|
| 06:00 sampai 10:00 | pagi, cahaya dingin dari jendela | mati |
| 10:00 sampai 16:00 | siang, terang | mati |
| 16:00 sampai 19:00 | sore, hangat | menyala untuk yang lembur |
| 19:00 sampai 23:00 | malam, hanya lampu meja | menyala |
| 23:00 sampai 06:00 | gelap, satu lampu di ruang arsip | menyala |

Tema mengikuti jam lokal mesin, dan perubahan terbaca dalam satu menit.

---

## 10. Anggaran performa

| Hal | Target |
|---|---|
| Bingkai | 12 sampai 15 per detik, cukup untuk pixel art |
| Karakter bergerak | maksimal 10, tidak perlu lebih |
| Ukuran kanvas | 1920 kali 1248, diperkecil otomatis |
| Waktu muat pertama | di bawah 1,5 detik |
| Pemakaian CPU saat diam | di bawah 3 persen |
| Data yang dikirim | kejadian baru saja, bukan seluruh riwayat |

**Sprite.** Dasar 16 kali 16, empat arah, tiga bingkai jalan, dua bingkai mengetik, satu bingkai diam. Palet 32 warna, empat di antaranya warna seragam divisi.

---

## 11. Kriteria penerimaan visual

Kantor dianggap benar kalau enam hal ini bisa diperiksa dengan mata, tanpa membaca dokumen.

1. Siapa pun bisa menunjuk karyawan yang sedang `blocked` dalam lima detik.
2. Setiap gerak mengetik punya berkas yang bisa dibuka.
3. Mode jujur membuat semua ambient hilang, dan kantor boleh terlihat sepi.
4. Klik satu karakter membuka kejadian aslinya, bukan ringkasan karangan.
5. Rekaman bisa digeser dan karakter bergerak sesuai jam yang dipilih.
6. Papan jadwal dan papan percakapan menunjukkan pekerjaan yang sama dengan mode data.

---

## 12. Yang belum diputuskan

1. Aset pixel dibuat sendiri, dibeli, atau memakai paket gratis.
2. Apakah kantor perlu lantai dua kalau satu organisasi punya lebih dari sepuluh karyawan.
3. Apakah perlu sosok manusia di dalam kantor, misalnya pemilik yang bisa diklik.
4. Apakah papan percakapan perlu tampilan percakapan asli, atau cukup ringkasan dan tautan.

---

## Terkait

- [[PRD jagoai-virtual]]
- [[Roster Karyawan jagoai-virtual]]
- [[Buku Pegawai jagoai-virtual]]
- [[Rincian Tugas jagoai-virtual]]
- [[Alur Kerja jagoai-virtual]]
- [[jagoai-virtual]] catatan jangkar proyek
