---
project: jagoai-virtual
tipe: panduan
status: draf
tanggal: 2026-11-02
---

# Roster Karyawan jagoai-virtual

**Produk:** jagoai-virtual (`jagoai-virtual`)
**Gerbang model:** `https://9router.jagoai.dev/v1`
**Dokumen induk:** [[PRD jagoai-virtual]]
**Dokumen pendamping:** [[Buku Pegawai jagoai-virtual]], [[jagoai-virtual]]
**Versi:** 0.3, tim sosial media JagoAI
**Tanggal:** 2 November 2026

---

## 1. Tujuan

Kantor ini dibuat untuk membantu **tim sosial media JagoAI**. Bukan kantor pemasaran umum, bukan kantor lintas divisi, hanya kerja sosmed yang bisa ditunjuk berkasnya.

Ada dua jalur kerja yang berjalan bersamaan, dan kantor harus menampilkan keduanya tanpa tertukar.

| Jalur | Sifat | Contoh |
|---|---|---|
| **Jalur konten** | Terjadwal, siklus mingguan, keluarannya berkas video dan caption | Video pendek tentang cara membuat website dengan JagoAI |
| **Jalur percakapan** | Real time, reaktif, keluarannya draf balasan dan tautan | Ada yang menulis di Threads "mau bangun website tapi bingung mulai dari mana" |

Jalur konten punya meja dan papan terjadwal. Jalur percakapan punya meja sendiri di dekat jendela, karena sifatnya memantau dan cepat.

---

## 2. Model kepegawaian

Karyawan adalah jabatan, bukan sesi. Satu jabatan punya banyak shift, satu shift punya banyak event. Aturan ini yang membuat kantor tidak dipenuhi karakter asing setiap kali pekerjaan dijalankan.

| Lapis | Arti | Contoh |
|---|---|---|
| Jabatan | Posisi tetap, punya meja dan nama | Editor Video |
| Shift | Satu kali masuk kerja | Mengedit tiga video hari ini |
| Event | Satu tindakan di dalam shift | Memotong klip, menulis caption, memanggil model |

---

## 3. Prinsip kepegawaian

1. Tidak ada NPC. Setiap karyawan punya `agent_id`, keluaran, dan jejak.
2. Satu nama satu jabatan, tidak dipakai ulang.
3. Tidak ada yang mengunggah atau membalas tanpa persetujuan manusia pada versi ini.
4. Ambient bukan pekerjaan. Boleh ngopi, tidak boleh pura-pura mengedit.
5. Setiap karyawan punya model dan batas token harian.
6. Yang dinilai keluaran, bukan jumlah event.
7. Membalas orang di internet adalah pekerjaan berisiko. Aturannya lebih ketat daripada pekerjaan lain di kantor ini.

---

## 4. Struktur tim sosmed

```
Tim Sosmed JagoAI
├── Kepala Sosmed ........... 1 meja, ruang brief
├── Jalur Konten
│   ├── Perencana Konten .... 1 meja, dekat papan jadwal
│   ├── Penulis Naskah ...... 1 meja
│   ├── Desainer Feed ....... 1 meja, pojok studio
│   ├── Editor Video ........ 1 meja, ruang sunting, dua monitor
│   ├── Peninjau Video ...... 1 meja, dekat ruang sunting
│   └── Penjadwal ........... 1 meja, dekat pintu
├── Jalur Percakapan
│   ├── Pencari Percakapan .. 1 meja, dekat jendela
│   └── Penjawab ............ 1 meja, bersebelahan
└── Ukur
    └── Analis Kinerja ...... 1 meja, dekat papan angka
```

Sepuluh meja terpakai dari dua belas. Dua sisanya untuk karyawan lepas, misalnya editor cadangan atau penjawab bahasa Inggris.

---

## 5. Daftar jabatan

| # | Nama | Jabatan | `agent_id` | Meja | Kelas model | Batas token per hari |
|---|---|---|---|---|---|---|
| S-01 | **Mira** | Kepala Sosmed | `jagoai:mira` | Tetap 1 | kuat | 800.000 |
| S-02 | **Rian** | Perencana Konten | `jagoai:rian` | Tetap 2 | standar | 450.000 |
| S-03 | **Nadia** | Penulis Naskah dan Caption | `jagoai:nadia` | Tetap 3 | standar | 500.000 |
| S-04 | **Bayu** | Pencari Percakapan | `jagoai:bayu` | Tetap 4 | standar | 500.000 |
| S-05 | **Sinta** | Penjawab | `jagoai:sinta` | Tetap 5 | standar | 400.000 |
| S-06 | **Doni** | Editor Video | `jagoai:doni` | Tetap 6 | standar | 600.000 |
| S-07 | **Omar** | Peninjau Video dan Mutu | `jagoai:omar` | Tetap 7 | standar | 400.000 |
| S-08 | **Kiki** | Penjadwal dan Pengunggah | `jagoai:kiki` | Tetap 8 | ekonomi | 250.000 |
| S-09 | **Vera** | Analis Kinerja | `jagoai:vera` | Tetap 9 | standar | 350.000 |
| S-10 | **Dewi** | Desainer Feed | `jagoai:dewi` | Tetap 10 | standar | 400.000 |

Nama masih usulan. Mengganti nama hanya mengubah satu bidang di `office.yaml`.

---

## 6. Jalur konten

Siklus mingguan, tujuh tahap, semua keluarannya berkas.

| Tahap | Pemilik | Keluaran | Bukti |
|---|---|---|---|
| 0. Arahan | Pemilik | arahan 1 sampai 3 kalimat, lini dan larangan | arah jelas, ada audiens |
| 1. Brief | Mira | `brief/<pekan>.md`, sasaran dan sudut | lengkap, dan `sumber` jelas |
| 2. Jadwal | Rian | `jadwal/<pekan>.json`, slot, kanal, jam tayang | tidak ada slot bentrok |
| 3. Naskah | Nadia | `naskah/<slot>.md`, hook, skrip, caption | tiga varian hook |
| 3b. Desain feed | Dewi | `feed/<slot>/slide-01.png` sampai slide terakhir | jumlah slide sesuai brief, aman dari potong |
| 4. Sunting | Doni | `video/<slot>/final.mp4` plus berkas caption | video lolos periksa teknis |
| 5. Tinjau | Omar | `review/<slot>.md`, lulus atau daftar perbaikan | alasan tertulis |
| 6. Antre | Kiki | `antre/<tanggal>.json`, urutan unggah dan jam | semua slot punya berkas |
| 7. Unggah | Kiki | `terbit/<tanggal>.json`, bukti tautan | tautan atau tanda gagal |

### 6.1 Format feed yang diproduksi

Dewi tidak mengerjakan video. Wilayahnya semua aset diam yang tampil di feed, dan semua ukurannya sudah ditetapkan supaya tidak ada negosiasi ulang setiap slot.

| Format | Ukuran | Jumlah | Dipakai untuk |
|---|---|---|---|
| Carousel edukasi | 1080 kali 1350 | 5 sampai 8 slide | tips, langkah, perbandingan |
| Posting tunggal | 1080 kali 1350 | 1 | kutipan, pengumuman, hasil karya |
| Infografis | 1080 kali 1350 | 1 | angka dan alur, misalnya alur belajar |
| Sampul video | 1080 kali 1920 | 1 per video | dipakai Doni sebagai bingkai pertama |
| Cerita vertikal | 1080 kali 1920 | 1 sampai 3 | potongan dari carousel |

Aturan desain yang diperiksa otomatis, teks minimal 32 piksel setara di ukuran penuh, margin aman 64 piksel di semua sisi, kontras teks terhadap latar minimal 4,5 banding 1, dan tidak ada teks yang menempel di 120 piksel bawah karena tertutup antarmuka kanal.

Sumber merek, satu brand kit Canva yang sudah ada di akun ini dengan id `kAFZwmwOCR0`. Warna, huruf, dan logo diambil dari situ, bukan dikarang per slot.

Aturan unggah, versi 1 hanya mengunggah ke kanal yang punya API resmi dan token yang sudah dipasang. Kalau belum ada, Kiki berhenti di tahap antre dan memberi tanda "siap unggah manual". Tidak ada unggahan tanpa persetujuan manusia.

---

## 7. Jalur percakapan

Ini bagian yang kamu minta, dan bagian paling berisiko. Karena itu aturannya ditulis paling ketat.

| Tahap | Pemilik | Keluaran | Aturan |
|---|---|---|---|
| 1. Pantau | Bayu | `percakapan/<tanggal>.jsonl`, calon percakapan | hanya kanal dan kata kunci yang diizinkan |
| 2. Saring | Bayu | calon dengan skor kecocokan | wajib punya tautan dan kutipan asli |
| 3. Susun balasan | Sinta | `balasan/<id>.md`, satu draf per calon | nada JagoAI, tanpa tautan promo di balasan pertama |
| 4. Saring | Mira | usulan urutan, layak atau tolak, beserta alasan | antrean tidak menggantung lebih dari 4 jam |
| 5. Setujui | Pemilik | tanda setuju per draf | tidak ada yang terkirim tanpa tanda ini |
| 6. Kirim | Kiki | `terkirim/<id>.json`, waktu dan tautan | maksimal 20 balasan per hari per akun |

Aturan yang tidak bisa dilanggar:

1. Tidak ada balasan otomatis penuh pada versi 1. Semua lewat antrean persetujuan.
2. Maksimal 20 balasan per hari per akun, dan jeda minimal 3 menit antar balasan.
3. Teks balasan tidak boleh identik antar penerima. Kalau sistem mendeteksi dua balasan dengan kemiripan di atas 85 persen, keduanya ditolak.
4. Tidak membalas dua kali ke akun yang sama dalam 7 hari.
5. Tidak membalas akun yang minta tidak dihubungi, dan tidak mengirim pesan pribadi tanpa diminta.
6. Kalau ditanya apakah ini bot, jawab jujur bahwa ini dibantu AI dan ada manusia yang menyetujui.
7. Setiap balasan wajib bisa dibuka sumbernya, yaitu tautan percakapan aslinya.

Alasan aturan ini ditulis tebal, akun sosmed yang membalas massal dengan teks mirip akan dibatasi oleh platform, dan itu kerugian yang jauh lebih besar daripada tambahan balasan hari itu.

---

## 8. Model, gerbang, dan anggaran

| Hal | Ketentuan |
|---|---|
| Gerbang | `https://9router.jagoai.dev/v1`, format OpenAI |
| Kunci | `.env` lokal, tidak di vault, tidak di `office.yaml`, tidak di log |
| Id model | lengkap dengan prefix alias, dicocokkan `/v1/models` saat mulai |
| Kelas kuat | Mira, karena menyetujui balasan dan menetapkan sudut |
| Kelas standar | Rian, Nadia, Bayu, Sinta, Doni, Omar, Vera |
| Kelas ekonomi | Kiki, pekerjaannya menyusun antrean dan mencatat |
| Batas harian kantor | jumlah batas karyawan yang bertugas hari itu |
| Saat batas lewat | karyawan berhenti ditugaskan, label "anggaran habis", tidak hilang diam-diam |

Kebutuhan khusus untuk video. Model teks tidak bisa menonton. Karena itu peninjauan video dibagi dua, periksa teknis otomatis dengan `ffmpeg` yang sudah terpasang versi 8.1.1, dan sampel enam bingkai untuk model vision. Kalau model vision tidak tersedia di gerbang, peninjauan visual tetap di tangan manusia dan Omar hanya melaporkan teknis.

---

## 9. Penilaian

| Kode | Metrik | Rumus | Dipakai |
|---|---|---|---|
| V-1 | Keluaran jadi | slot dengan berkas lengkap | semua |
| V-2 | Lulus tinjau pertama | slot lulus tanpa perbaikan | Nadia, Doni |
| V-3 | Cacat tertangkap | temuan sebelum terbit dibagi total temuan | Omar |
| V-4 | Ketepatan tayang | selisih waktu unggah dengan jadwal | Kiki |
| V-5 | Kecocokan percakapan | balasan yang dibalas manusia dibagi balasan terkirim | Bayu, Sinta |
| V-6 | Kesegaran pantauan | jeda antara unggahan orang dan temuan | Bayu |
| V-7 | Angka terlacak | metrik laporan yang ada berkas asalnya | Vera |
| V-8 | Biaya per keluaran | token dibagi keluaran yang lolos | semua |

Ambang lulus awal, V-2 di atas 60 persen, V-3 di atas 80 persen, V-4 di bawah 10 menit, V-5 di atas 30 persen, V-6 di bawah 2 jam, V-7 di 100 persen.

---

## 10. Yang ditolak pada versi ini

| Calon | Alasan |
|---|---|
| Karyawan yang membalas tanpa persetujuan | Risiko pembatasan akun dan risiko salah bicara atas nama produk |
| Karyawan yang mengirim pesan pribadi massal | Itu spam, dan platform memperlakukannya begitu |
| Karyawan yang mengunggah ke kanal tanpa token resmi | Tidak ada jalur yang sah |
| Karyawan yang menonton video tanpa model vision | Akan mengarang penilaian visual |
| Karyawan yang mengarang angka engagement | Angka karangan merusak seluruh laporan |
| Karyawan yang memakai gambar berlisensi tidak jelas | Risiko hukum dan risiko diturunkan jangkauannya |
| Karyawan yang membuat aset tanpa brand kit | Merek pecah, dan setiap slot jadi perdebatan warna |
| Karyawan divisi lain | Cakupan satu divisi, sosmed saja |

---

## 11. Pertanyaan terbuka

1. Kanal mana yang aktif lebih dulu, Threads, Instagram, atau TikTok. Ini menentukan format video dan batas API.
2. Apakah akun Threads JagoAI sudah punya akses API resmi. Kalau belum, jalur percakapan berhenti di draf dan manusia menempel manual.
3. Bahasa balasan, Indonesia saja atau juga Inggris.
4. Batas 20 balasan per hari masih usulan, angka aman sebenarnya ditentukan reaksi platform.
5. Apakah video perlu subtitle otomatis, dan apakah model transkripsi tersedia di gerbang.
6. Nama sepuluh karyawan masih usulan.
7. Apakah brand kit `kAFZwmwOCR0` sudah memuat huruf dan warna yang benar, atau perlu dirapikan dulu sebelum dipakai otomatis.
8. Apakah template carousel dibuat sekali sebagai cetakan, atau Dewi menyusun tata letak baru per slot.

---

## Terkait

- [[Peta Kantor jagoai-virtual]] denah, state, dan perilaku visual
- [[Multi Tenant jagoai-virtual]] rencana multi organisasi
- [[Brief Karyawan jagoai-virtual]] brief tetap per agent yang bisa diperbarui
- [[Aset Produksi jagoai-virtual]] asal bahan dan lisensi
- [[Alur Kerja jagoai-virtual]] serah terima antar jabatan
- [[Rincian Tugas jagoai-virtual]] tugas per jabatan
- [[PRD jagoai-virtual]]
- [[Buku Pegawai jagoai-virtual]]
- [[jagoai-virtual]] catatan jangkar proyek
