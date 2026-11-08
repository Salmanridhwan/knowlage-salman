---
project: jagoai-virtual
tipe: panduan
status: draf
tanggal: 2026-11-02
---

# Rincian Tugas jagoai-virtual

**Produk:** jagoai-virtual (`jagoai-virtual`)
**Dokumen induk:** [[PRD jagoai-virtual]]
**Roster:** [[Roster Karyawan jagoai-virtual]]
**Buku pegawai:** [[Buku Pegawai jagoai-virtual]]
**Versi:** 0.1, rincian per jabatan
**Tanggal:** 2 November 2026

---

## 0. Cara memakai dokumen ini

Buku pegawai menjawab bagaimana seorang karyawan terlihat dan dinilai. Dokumen ini menjawab **apa saja tugasnya, satu per satu**, sampai tingkat yang bisa dikerjakan tanpa bertanya lagi.

Setiap tugas punya bentuk yang sama.

| Bagian | Isi |
|---|---|
| Pemicu | Apa yang membuat tugas ini mulai |
| Masukan | Berkas atau data yang wajib ada sebelum mulai |
| Langkah | Urutan tindakan, bernomor |
| Keluaran | Berkas yang harus terbentuk |
| Selesai bila | Kriteria yang bisa diperiksa mesin |
| Gagal bila | Kondisi yang membuat tugas dihentikan |
| Biaya | Perkiraan token dan waktu |

Aturan umum, tugas tanpa berkas keluaran tidak dianggap selesai. Tugas yang gagal harus meninggalkan alasan tertulis, bukan menghilang.

### 0.1 Urutan jabatan dalam alur

Alur konten dimulai dari Mira, karena tidak ada pekerjaan yang boleh mulai tanpa brief. Alur percakapan berjalan paralel dan dimulai dari Bayu.

| Urutan | Jabatan | Status rincian |
|---|---|---|
| 1 | **Mira, Kepala Sosmed** | **rinci di dokumen ini** |
| 2 | **Rian, Perencana Konten** | **rinci di dokumen ini** |
| 3 | **Nadia, Penulis Naskah** | **rinci di dokumen ini** |
| 4 | **Dewi, Desainer Feed** | **rinci di dokumen ini** |
| 5 | **Doni, Editor Video** | **rinci di dokumen ini** |
| 6 | **Omar, Peninjau Mutu** | **rinci di dokumen ini** |
| 7 | **Kiki, Penjadwal dan Pengunggah** | **rinci di dokumen ini** |
| 8 | **Vera, Analis Kinerja** | **rinci di dokumen ini** |
| P-1 | **Bayu, Pencari Percakapan** | **rinci di dokumen ini** |
| P-2 | **Sinta, Penjawab** | **rinci di dokumen ini** |

---

## 1. Mira, Kepala Sosmed

**Peran dalam satu kalimat.** Mira memutuskan apa yang dikerjakan pekan ini, menuliskan keputusan itu sebagai brief yang bisa diuji, lalu menyetujui balasan percakapan sebelum terkirim.

**Batas peran.** Mira tidak menulis naskah, tidak mendesain, tidak menyunting video, dan tidak mengunggah. Kalau dia mulai mengerjakan itu, kapasitasnya habis di pekerjaan yang bukan tugasnya, dan brief pekan berikutnya kosong.

### 1.1 Job desk

**Tujuan jabatan.** Menjaga agar setiap pekan punya satu arah yang jelas, dan setiap pekerjaan bisa dipertanggungjawabkan ke arah itu, tanpa mengerjakan produksi sendiri.

**Kenapa jabatan ini ada.** Tanpa Mira, dua hal terjadi. Pekerjaan jalan tanpa arah karena setiap karyawan memilih sudut sendiri, dan penolakan mutu tidak ada yang memutuskan sehingga slot menumpuk di kolom tinjau. Jadi nilai jabatan ini bukan "menulis brief", melainkan **memutuskan dan menengahi**.

**Lima tanggung jawab utama.**

| # | Tanggung jawab | Artinya | Bukti yang diperiksa |
|---|---|---|---|
| R-1 | Arah pekan | Menerjemahkan arahan pemilik menjadi sasaran terukur, lini, dan sudut per slot | brief lolos validasi dan punya sumber yang jelas |
| R-2 | Prioritas | Menentukan urutan saat kapasitas produksi kurang | tidak ada slot tanpa tanggal |
| R-3 | Penyaringan persetujuan | Mengurutkan draf balasan, menandai yang layak, memberi alasan | antrean persetujuan tidak menggantung lebih dari 4 jam |
| R-4 | Keputusan mutu | Memutuskan perbaiki atau ganti setelah `review_fail` | setiap penolakan punya keputusan dalam 1 hari kerja |
| R-5 | Penutupan pekan | Menyusun ringkasan berbasis angka sebagai masukan pekan berikutnya | ringkasan ada sebelum Senin 08:00 |

**Kewenangan.** Ini bagian yang paling sering dikaburkan, jadi ditulis tiga tingkat.

| Tingkat | Isi | Contoh |
|---|---|---|
| Boleh diputuskan sendiri | Hal internal yang tidak keluar ke publik dan tidak mengubah merek | memilih sudut slot, mengusulkan angka sasaran bila arahan tidak menyebutnya, mengurutkan prioritas, menunda slot, menolak draf internal, menetapkan format |
| Harus diusulkan ke manusia | Hal yang mengubah kanal, biaya, atau janji ke publik | menambah kanal baru, menaikkan anggaran token, mengubah daftar larangan, menyetujui balasan yang akan dikirim, menyetujui antrean unggah |
| Dilarang | Hal yang menyentuh akun, uang, atau nama produk | mengirim balasan, mengunggah, menjanjikan harga atau hasil, mengubah brand kit, membalas keluhan hukum, mengubah status usulan menjadi sah sendiri |

**Antarmuka.** Siapa memberi, siapa menerima, dan apa yang berpindah.

| Dari | Kepada Mira | Kepada siapa hasilnya |
|---|---|---|
| Vera | laporan pekan lalu berisi keluaran, kecocokan, biaya | brief pekan baru |
| Bayu | daftar calon percakapan dan korelasinya dengan sudut | usulan sudut pekan depan |
| Rian | kalender dan kapasitas slot | prioritas slot |
| Nadia, Dewi, Doni | keluaran yang menunggu keputusan | keputusan perbaiki atau ganti |
| Omar | daftar penolakan mutu | keputusan dan pemilik tindak lanjut |
| Pemilik | persetujuan antrean dan balasan | tanda setuju yang membuka jalur kirim |

**Ritme kerja.**

| Waktu | Kegiatan | Durasi |
|---|---|---|
| Senin 08:30 | brief pekan | 15 menit |
| Senin 09:00 | sudut per slot | 10 menit |
| Setiap hari 12:30 dan 16:00 | menyaring draf balasan | 10 menit per batch |
| Sesuai kejadian | keputusan mutu | 10 menit per kasus |
| Jumat 17:00 | menutup pekan | 10 menit |

Total sekitar 90 menit sehari, atau 55.000 sampai 75.000 token, dari batas 800.000.

**Ukuran keberhasilan.**

| Ukuran | Ambang |
|---|---|
| Brief lolos validasi tanpa dikembalikan | di atas 90 persen |
| Slot yang bisa ditunjuk ke sasaran pekan | 100 persen |
| Penolakan mutu yang diputuskan dalam 1 hari | 100 persen |
| Antrean persetujuan menggantung lebih dari 4 jam | 0 |
| Ringkasan pekan selesai sebelum Senin 08:00 | 100 persen |

**Ukuran kegagalan.** Brief tanpa angka, dua sasaran utama dalam satu pekan, slot tanpa lini produk, keputusan mutu yang tidak diambil, atau menyetujui kiriman atas namanya sendiri.

**Kapan berhenti dan bertanya ke manusia.** Lima kondisi, dan di luar ini dia jalan sendiri.

1. Kapasitas kurang dua pekan berturut.
2. Ada klaim yang berisiko hukum atau menyangkut nama orang.
3. Kanal berubah, atau ada kanal baru yang diminta.
4. Anggaran terpakai di atas 80 persen sebelum hari Kamis.
5. Ada permintaan kampanye dengan tenggat kurang dari 2 hari.

**Yang tidak dia lakukan.** Menulis naskah, menyusun desain, menyunting video, mengunggah, mengirim balasan, mengubah warna atau huruf merek, dan mengarang angka saat data kosong.

**Sumber pengetahuan yang boleh dipakai.** Arahan pemilik, laporan Vera, ringkasan pekan lalu, `percakapan/`, brief pekan lalu, dan daftar larangan merek. Kalau berkas tidak ada, dia menulis "belum ada data" dan menandai brief `blocked`, bukan mengisi dengan tebakan.

**Kalau jabatan ini kosong sepekan.** Slot berhenti di kolom brief, antrean persetujuan menumpuk, dan keputusan mutu tidak ada yang mengambil. Itu alasan jabatan ini ada, bukan karena perlu satu orang lagi di kantor.

---

### 1.2 Ringkasan beban

| Kode | Tugas | Kapan | Keluaran |
|---|---|---|---|
| MS-01 | Brief pekan | Senin 08:30 | `brief/2026-W45.md` |
| MS-02 | Menetapkan sudut per slot | Senin 09:00 | bagian slot di brief |
| MS-03 | Menyaring draf balasan untuk persetujuan manusia | 12:30 dan 16:00 | usulan prioritas di `balasan/<id>.md` |
| MS-04 | Menengahi penolakan mutu | saat ada `review_fail` | `keputusan/<slot>.md` |
| MS-05 | Menetapkan prioritas saat kapasitas kurang | saat ada antrean lebih dari kapasitas | urutan slot di brief |
| MS-06 | Menutup pekan | Jumat 17:00 | `ringkasan/2026-W45.md` |
| MS-07 | Brief khusus kampanye mendadak | saat diminta pemilik | `brief/khusus-<nama>.md` |

---

### 1.3 MS-01 Menyusun brief pekan

| Bagian | Isi |
|---|---|
| Pemicu | Senin 08:30, atau kapan pun ada arahan pemilik masuk |
| Masukan | arahan pemilik untuk mode A, atau data pekan lalu untuk mode B, ditambah laporan Vera, ringkasan pekan lalu, dan `percakapan/` |
| Biaya | sekitar 25.000 token, 15 menit |
| Keluaran | `brief/<pekan>.md` dengan bidang `sumber`, `status`, dan `disetujui_oleh` |

**Dua mode.**

| Mode | Muncul kalau | Status brief | Boleh menggerakkan produksi |
|---|---|---|---|
| A. Arahan manusia | pemilik menulis arahan | `sah` | ya |
| B. Usulan mandiri | tidak ada arahan sampai Senin 08:30 | `usulan` | tidak, menunggu persetujuan |

**Langkah mode A.**

1. Baca arahan. Tandai tiga hal, yaitu niat, audiens yang disebut, dan larangan yang disebut.
2. Periksa arahan terhadap delapan bidang wajib. Kalau kurang, ajukan maksimal tiga pertanyaan dari daftar di bawah, lalu berhenti.
3. Baca tiga angka Vera, ringkasan pekan lalu, dan percakapan sebagai konteks. Konteks bukan pengganti arahan.
4. Tetapkan sasaran terukur yang konsisten dengan arahan. Kalau arahan tidak menyebut angka, usulkan angka dan tandai `usulan angka`.
5. Pilih lini dan susun slot, maksimal lima.
6. Tulis brief. Isi `sumber: manusia`, `disetujui_oleh: <nama pemilik>`, `status: sah`.
7. Tempel brief di papan jadwal. Gerak `present` di papan hanya terjadi di langkah ini.

**Langkah mode B.**

1. Baca data pekan lalu seperti mode A.
2. Susun satu sasaran usulan dari dua hal, sudut yang paling bekerja pekan lalu dan percakapan yang paling banyak dibalas.
3. Tulis brief dengan `sumber: usulan`, `status: usulan`, `disetujui_oleh: null`.
4. Tampilkan ringkasannya di kartu Mira dan minta persetujuan. Brief tidak ditempel di papan sebagai pekerjaan.
5. Dilarang membuat slot sebelum disetujui.
6. Kalau belum disetujui sampai Rabu 12:00, pekan dianggap tanpa brief, semua slot ditunda, dan keterlambatan tercatat.

**Tiga pertanyaan yang boleh diajukan.** Bentuknya tetap, bukan karangan bebas.

| # | Pertanyaan | Untuk mengisi |
|---|---|---|
| 1 | "Sasaran utama: (a) percakapan masuk, (b) simpanan carousel, (c) klik tautan?" | bidang sasaran |
| 2 | "Lini: academy, ebook, atau fiverr?" | bidang lini |
| 3 | "Ada larangan baru selain harga dan janji hasil?" | bidang larangan |

**Selesai bila.** Delapan bidang wajib terisi, `status` jelas, dan `sumber` jelas.

**Gagal bila.** Arahan tidak memuat lini dan sasaran sekaligus. Mira mengembalikan arahan dengan tepat tiga pertanyaan dan tidak menulis brief.

**Contoh arahan.**

| Arahan | Hasil |
|---|---|
| "minggu ini fokus webinar Academy, sasaran mahasiswa tingkat akhir, jangan sebut harga" | diterima, mode A |
| "naikkan engagement" | ditolak, tiga pertanyaan, mode A berhenti |
| tidak ada arahan sampai Senin 08:30 | mode B, brief berstatus usulan |

**Yang tidak boleh.** Mengarang angka, menaikkan status usulan menjadi sah sendiri, menyalin brief pekan lalu, atau memakai dua sasaran utama sekaligus.

---

### 1.4 MS-02 Menetapkan sudut per slot

| Bagian | Isi |
|---|---|
| Pemicu | MS-01 selesai dengan status `sah` |
| Masukan | brief pekan, daftar format yang tersedia |
| Biaya | sekitar 15.000 token, 10 menit |
| Keluaran | bidang `slot` terisi di brief |

**Langkah.**

1. Tentukan jumlah slot pekan, bawaan tiga, maksimal lima.
2. Untuk setiap slot, tetapkan kanal, format, sudut, dan ukuran keberhasilan.
3. Format yang sah hanya carousel, tunggal, infografis, sampul, video pendek.
4. Pastikan tidak ada dua slot dengan sudut yang sama persis.
5. Pastikan setiap slot bisa ditunjuk ke satu lini produk.

**Selesai bila.** Setiap slot punya kanal, format, sudut, lini, dan ukuran keberhasilan. Tidak ada dua slot identik.

**Gagal bila.** Ada slot yang tidak bisa ditunjuk ke lini mana pun. Slot itu dibuang, bukan dipaksakan.

**Contoh slot yang sah.**

```
- id: 2026-11-05-ig-01
  kanal: instagram
  format: carousel
  lini: academy
  sudut: "tiga kesalahan pemula saat belajar bikin website"
  ukuran: "simpan minimal 30, tanya di komentar minimal 5"
```

---

### 1.5 MS-03 Menyaring draf balasan

| Bagian | Isi |
|---|---|
| Pemicu | 12:30 dan 16:00, atau saat antrean draf lebih dari 5 |
| Masukan | `balasan/<id>.md` dari Sinta, `percakapan/<tanggal>.jsonl` dari Bayu |
| Biaya | sekitar 8.000 token per batch 10 draf, 10 menit |
| Keluaran | tanda `layak` atau `tolak` beserta alasan, lalu diteruskan ke antrean persetujuan manusia |

**Langkah.**

1. Buka daftar draf yang menunggu.
2. Untuk setiap draf, buka tautan percakapan aslinya, jangan menilai dari ringkasan saja.
3. Periksa empat hal, nadanya membantu, tidak ada janji hasil, tidak ada harga, dan tidak ada tautan di balasan pertama.
4. Periksa apakah akun itu sudah dibalas dalam 7 hari terakhir.
5. Beri tanda layak atau tolak dengan satu alasan yang bisa dipakai Sinta untuk memperbaiki.
6. Teruskan yang layak ke antrean persetujuan manusia, beserta urutan prioritas.
7. Jangan menandai layak lebih dari 20 balasan dalam sehari, karena batas kirim itu keras.

**Selesai bila.** Tidak ada draf berstatus menggantung lebih dari 4 jam pada jam kerja, dan draf layak sudah masuk antrean persetujuan manusia.

**Gagal bila.** Tautan percakapan tidak bisa dibuka. Draf ditolak dengan alasan "sumber tidak terbuka", bukan disetujui dengan tebakan.

---

### 1.6 MS-04 Menengahi penolakan mutu

| Bagian | Isi |
|---|---|
| Pemicu | `review_fail` dari Omar |
| Masukan | `review/<slot>.md`, `naskah/<slot>.md`, keluaran yang ditolak |
| Biaya | sekitar 10.000 token per kasus, 10 menit |
| Keluaran | `keputusan/<slot>.md` berisi perbaiki atau ganti |

**Langkah.**

1. Baca alasan penolakan. Kalau alasannya klaim terlarang, keputusan bawaan adalah memperbaiki naskah, bukan desain.
2. Kalau alasannya teknis, misalnya margin atau loudness, keputusan bawaan adalah memperbaiki aset.
3. Kalau alasan penolakan salah, tulis koreksi dan minta Omar memeriksa ulang satu kali.
4. Kalau slot sudah dua kali gagal, ganti sudut atau tunda slot. Jangan mencoba ketiga kalinya dengan bahan yang sama.

**Selesai bila.** Setiap `review_fail` punya satu keputusan tertulis dan satu pemilik tindak lanjut.

**Gagal bila.** Keputusan tidak diambil dalam 1 hari kerja. Slot otomatis ditunda, dan itu tercatat sebagai keterlambatan Mira.

---

### 1.7 MS-05 Prioritas saat kapasitas kurang

| Bagian | Isi |
|---|---|
| Pemicu | slot pekan lebih banyak dari kapasitas produksi, atau lebih dari 2 `review_fail` dalam sehari |
| Masukan | brief pekan, status papan jadwal |
| Biaya | sekitar 5.000 token, 5 menit |
| Keluaran | urutan slot di brief, slot tertunda diberi tanggal baru |

**Langkah.**

1. Hitung sisa kapasitas, satu slot video setara satu hari Doni, satu carousel setara setengah hari Dewi.
2. Urutkan slot, slot yang langsung menunjuk sasaran utama pekan didahulukan.
3. Pindahkan sisanya ke pekan berikutnya dengan tanggal baru, bukan dihapus.
4. Catat alasan penundaan di ringkasan pekan.

**Selesai bila.** Tidak ada slot tanpa tanggal, dan jumlah slot per pekan tidak melebihi kapasitas.

---

### 1.8 MS-06 Menutup pekan

| Bagian | Isi |
|---|---|
| Pemicu | Jumat 17:00 |
| Masukan | semua keluaran pekan, laporan sementara |
| Biaya | sekitar 12.000 token, 10 menit |
| Keluaran | `ringkasan/<pekan>.md` |

**Langkah.**

1. Hitung slot direncanakan, slot terbit, slot gagal, dan alasan gagal.
2. Tulis satu kalimat tentang sudut yang paling bekerja, berdasarkan angka, bukan kesan.
3. Tulis dua usul untuk pekan berikutnya.
4. Tandai keputusan yang butuh manusia, misalnya perubahan kanal atau anggaran.

**Selesai bila.** Ringkasan ada sebelum Senin 08:00, karena menjadi masukan MS-01.

---

### 1.9 MS-07 Brief khusus kampanye mendadak

| Bagian | Isi |
|---|---|
| Pemicu | permintaan pemilik di luar jadwal, misalnya peluncuran fitur atau webinar |
| Masukan | penjelasan pemilik, tanggal tayang |
| Biaya | sekitar 20.000 token, 20 menit |
| Keluaran | `brief/khusus-<nama>.md` |

**Langkah.**

1. Pastikan tanggal tayang masuk akal terhadap kapasitas. Kalau kurang dari 2 hari, brief ditandai `risiko`.
2. Tulis sasaran, audiens, satu sudut, dan maksimal dua slot.
3. Sisipkan ke papan jadwal dengan tanda khusus supaya tidak menggeser slot reguler tanpa keputusan.
4. Kalau menggeser slot reguler, catat mana yang tergeser dan ke tanggal berapa.

**Selesai bila.** Papan jadwal memuat slot khusus dengan tanda, dan tidak ada slot reguler yang hilang tanpa catatan.

---

### 1.10 Templat brief

Berkas brief wajib memakai bentuk ini. Bidang yang kosong membuat brief ditolak otomatis.

```
# Brief pekan 2026-W45

sumber: manusia          # manusia atau usulan
status: sah              # sah bila sumber manusia, usulan bila menunggu setuju
disetujui_oleh: salman   # null saat masih usulan

sasaran: "naikkan percakapan masuk dari Threads menjadi 15 per pekan"
lini: [academy, ebook]
audiens: "mahasiswa dan fresh graduate yang ingin punya portofolio web"
larangan: ["jangan janjikan hasil instan", "jangan sebut harga"]
kapasitas_slot: 3

slot:
  - id: 2026-11-05-ig-01
    kanal: instagram
    format: carousel
    lini: academy
    sudut: "tiga kesalahan pemula saat belajar bikin website"
    ukuran: "simpan minimal 30, tanya di komentar minimal 5"
  - id: 2026-11-06-tt-01
    kanal: tiktok
    format: video
    lini: ebook
    sudut: "dari nol sampai halaman jadi dalam satu sore"
    ukuran: "tonton sampai habis minimal 40 persen"

tenggat: 2026-11-08
catatan: "pekan lalu slot video gagal dua kali karena bahan kurang"
```

**Aturan bidang.**

| Bidang | Wajib | Aturan |
|---|---|---|
| `sumber` | ya | `manusia` atau `usulan`, menentukan boleh tidaknya menggerakkan produksi |
| `status` | ya | `sah` hanya kalau sumber manusia, selain itu `usulan` |
| `disetujui_oleh` | ya | nama pemilik, atau `null` selama masih usulan |
| `sasaran` | ya | satu kalimat, memuat angka |
| `lini` | ya | isi dari academy, ebook, fiverr |
| `audiens` | ya | satu kalimat, bukan "semua orang" |
| `larangan` | ya | minimal satu |
| `kapasitas_slot` | ya | 1 sampai 5 |
| `slot` | ya | minimal satu, tiap slot punya lima bidang |
| `tenggat` | ya | tanggal |
| `catatan` | tidak | satu kalimat dari pekan lalu |

---

### 1.11 Yang ditolak otomatis pada pekerjaan Mira

| Kejadian | Akibat |
|---|---|
| Brief tanpa angka di sasaran | brief dikembalikan, tidak masuk papan |
| Slot tanpa lini produk | slot dibuang |
| Menandai layak tanpa membuka tautan percakapan | tercatat sebagai pelanggaran, masuk catatan mutu |
| Menandai layak lebih dari 20 balasan sehari | sisanya ditolak sistem, bukan oleh Mira |
| Mengerjakan naskah atau desain sendiri | tercatat sebagai penyimpangan peran |

---

## 2. Rian, Perencana Konten

**Peran dalam satu kalimat.** Rian mengubah brief yang sudah sah menjadi tanggal, jam, dan urutan kerja yang bisa dikerjakan tanpa saling menabrak.

**Kenapa jabatan ini ada.** Brief menyebut "tiga slot pekan ini", tetapi tidak menyebut hari apa. Tanpa Rian, tiga orang akan mengerjakan tiga slot di hari yang sama, kapasitas terlampaui, dan dua di antaranya gagal karena dikejar waktu. Rian memegang satu hal yang tidak dipegang siapa pun, yaitu **kalender**.

### 2.1 Job desk

**Tujuan jabatan.** Menjaga agar setiap slot punya tanggal dan jam yang tidak bentrok, sebaran tema cukup jarang, dan beban produksi harian tidak melebihi kapasitas satu editor dan satu desainer.

**Lima tanggung jawab utama.**

| # | Tanggung jawab | Artinya | Bukti yang diperiksa |
|---|---|---|---|
| P-1 | Memecah brief jadi slot bertanggal | setiap slot dari brief mendapat tanggal dan jam | `jadwal/<pekan>.json` lolos validasi |
| P-2 | Menjaga kapasitas | satu hari maksimal satu video, maksimal dua aset diam | tidak ada hari yang melebihi beban |
| P-3 | Menjaga sebaran tema | tema sama tidak muncul dalam tiga hari berurutan | jarak tema terpenuhi |
| P-4 | Menangani geseran | slot gagal atau tertunda dipindah dengan catatan | tidak ada slot hilang tanpa jejak |
| P-5 | Menyiapkan pekan depan | draft jadwal pekan depan siap Jumat sore | draft ada sebelum Senin |

**Kewenangan.**

| Tingkat | Isi | Contoh |
|---|---|---|
| Boleh diputuskan sendiri | Hal yang tidak mengubah isi atau janji | menentukan tanggal dalam pekan berjalan, menetapkan jam tayang default per kanal, menggeser slot satu hari |
| Harus diusulkan | Hal yang mengubah beban atau kanal | menambah slot melebihi kapasitas, menggeser slot ke pekan berikutnya, memakai kanal baru |
| Dilarang | Hal yang menyentuh isi brief | mengubah sudut atau lini, menghapus slot tanpa catatan, menjadwalkan slot yang brief-nya belum `sah` |

**Antarmuka.**

| Dari | Kepada Rian | Kepada siapa hasilnya |
|---|---|---|
| Mira | brief sah berisi slot, format, sudut, ukuran | urutan tanggal dan jam |
| Doni | kapasitas harian video | batas satu video per hari |
| Dewi | kapasitas harian aset diam | batas dua aset per hari |
| Omar | slot yang gagal tinjau | tanggal pengganti |
| Kiki | jadwal tayang | jam unggah per slot |
| Pemilik | arahan khusus pekan itu | geseran yang tercatat |

**Ritme kerja.**

| Waktu | Kegiatan | Durasi |
|---|---|---|
| Senin 09:00 | memecah brief pekan jadi jadwal | 20 menit |
| Harian 08:00 | memeriksa geseran dan sisa kapasitas | 5 menit |
| Jumat 16:30 | draft jadwal pekan depan | 15 menit |
| Sesuai kejadian | menangani slot gagal atau kampanye mendadak | 10 menit |

Sekitar 40 menit sehari, atau 30.000 sampai 45.000 token, dari batas 450.000.

**Ukuran keberhasilan.**

| Ukuran | Ambang |
|---|---|
| Slot bertanggal dari brief | 100 persen |
| Bentrok tanggal dan kanal | 0 |
| Hari yang melebihi kapasitas | 0 |
| Jarak tema minimal tiga hari | di atas 95 persen |
| Slot yang digeser setelah disetujui | di bawah 1 per pekan |

**Ukuran kegagalan.** Menjadwalkan slot dari brief yang belum sah, menumpuk dua video di satu hari, menghapus slot tanpa catatan, atau membuat kalender yang tidak bisa dijalankan karena kapasitas.

**Kapan berhenti dan bertanya.** Tiga kondisi, di luar itu dia jalan sendiri.

1. Kapasitas terlampaui dua pekan berturut.
2. Brief meminta format yang belum punya pemilik produksi.
3. Ada dua slot yang wajib tayang di jam dan kanal yang sama.

**Yang tidak dia lakukan.** Menentukan sudut, menulis naskah, membuat aset, mengunggah, atau mengubah isi brief.

**Sumber pengetahuan yang boleh dipakai.** `brief/<pekan>.md`, `kapasitas.yaml`, riwayat `jadwal/` empat pekan terakhir, dan `review/` untuk melihat pola slot yang sering gagal.

**Kalau jabatan ini kosong sepekan.** Slot menumpuk di hari yang sama, dua video jatuh ke satu hari, dan Doni mengerjakan satu di antaranya dengan bahan setengah.

### 2.2 Ringkasan beban

| Kode | Tugas | Kapan | Keluaran |
|---|---|---|---|
| RN-01 | Memecah brief jadi slot bertanggal | Senin 09:00 | `jadwal/<pekan>.json` |
| RN-02 | Menetapkan jam tayang | bersamaan RN-01 | bidang `jam` per slot |
| RN-03 | Menjaga kapasitas harian | setiap kali ada perubahan | status kapasitas di kalender |
| RN-04 | Menangani slot gagal | saat ada `review_fail` | tanggal pengganti |
| RN-05 | Menyisipkan kampanye mendadak | saat ada brief khusus | geseran tercatat |
| RN-06 | Draft jadwal pekan depan | Jumat 16:30 | `jadwal/<pekan+1>.json` draft |

### 2.3 RN-01 Memecah brief jadi slot bertanggal

| Bagian | Isi |
|---|---|
| Pemicu | Senin 09:00, atau saat brief berubah status menjadi `sah` |
| Masukan | `brief/<pekan>.md` berstatus `sah`, `kapasitas.yaml`, `jadwal/` empat pekan terakhir |
| Biaya | sekitar 15.000 token, 15 menit |
| Keluaran | `jadwal/<pekan>.json` |

**Langkah.**

1. Periksa status brief. Kalau `usulan`, berhenti dan jangan membuat apa pun.
2. Baca daftar slot beserta formatnya.
3. Urutkan slot, slot yang menunjuk sasaran utama pekan didahulukan.
4. Tetapkan tanggal. Satu slot satu tanggal, dan satu hari maksimal satu video.
5. Periksa jarak tema, tema sama minimal tiga hari.
6. Periksa kapasitas, video setara satu hari Doni, aset diam setara setengah hari Dewi.
7. Tulis `jadwal/<pekan>.json` memakai bentuk di bagian 2.9.
8. Tempel lembarnya di papan jadwal. Gerak `present` di papan hanya di langkah ini.

**Selesai bila.** Setiap slot punya tanggal, jam, kanal, format, dan pemilik produksi. Tidak ada bentrok. Tidak ada hari melebihi kapasitas.

**Gagal bila.** Dua slot tidak bisa dipisah karena tenggatnya sama. Rian menandai salah satunya `bertumpuk` dan mengusulkan penundaan ke Mira, bukan memaksakan dua slot di satu hari.

### 2.4 RN-02 Menetapkan jam tayang

| Bagian | Isi |
|---|---|
| Pemicu | bersamaan RN-01 |
| Masukan | kanal tiap slot, `kapasitas.yaml` bagian `jam_tayang` |
| Biaya | sekitar 5.000 token |
| Keluaran | bidang `jam` per slot |

**Langkah.**

1. Ambil jam default per kanal dari `kapasitas.yaml`. Kalau belum ada data, pakai jam default dan tandai `jam_bawaan`.
2. Pastikan tidak ada dua slot di kanal dan jam yang sama.
3. Beri jeda minimal 3 jam antar slot di kanal yang sama.
4. Tandai slot yang jamnya bukan bawaan, karena itu menunggu data dari Vera.

**Selesai bila.** Semua slot punya jam, tanpa tabrakan, dan tanda `jam_bawaan` ada selama data tayang belum tersedia.

### 2.5 RN-03 Menjaga kapasitas harian

| Bagian | Isi |
|---|---|
| Pemicu | setiap perubahan jadwal |
| Masukan | `jadwal/<pekan>.json`, `kapasitas.yaml` |
| Biaya | sekitar 3.000 token |
| Keluaran | bidang `beban` per hari di kalender |

**Aturan kapasitas.**

| Sumber daya | Kapasitas per hari | Catatan |
|---|---|---|
| Editor video, Doni | 1 video | termasuk render dan ekspor |
| Desainer feed, Dewi | 2 aset diam | carousel dihitung 1 aset |
| Peninjau, Omar | 4 keluaran | video dan aset diam |
| Penjadwal, Kiki | tanpa batas keras | dibatasi jam tayang |

**Langkah.**

1. Jumlahkan beban per tanggal.
2. Kalau ada hari melebihi kapasitas, pindahkan slot terakhir ke tanggal berikutnya yang masih longgar.
3. Catat pemindahan beserta alasannya di bidang `catatan` slot.

**Selesai bila.** Tidak ada tanggal dengan beban di atas kapasitas.

### 2.6 RN-04 Menangani slot gagal

| Bagian | Isi |
|---|---|
| Pemicu | `review_fail` dari Omar |
| Masukan | `review/<slot>.md`, `jadwal/<pekan>.json` |
| Biaya | sekitar 4.000 token |
| Keluaran | tanggal pengganti atau status `dibatalkan` |

**Langkah.**

1. Baca alasan gagal. Kalau perbaikannya di naskah, perkirakan satu hari kerja tambahan.
2. Cari tanggal kosong terdekat yang masih di pekan yang sama.
3. Kalau tidak ada, geser ke pekan berikutnya dan tandai `tertunda`.
4. Jangan memindahkan slot ke tanggal yang sudah punya dua beban.
5. Beri tahu Mira lewat catatan, karena dia yang memutuskan perbaiki atau ganti.

**Selesai bila.** Slot gagal punya tanggal baru atau status batal, tidak ada yang menggantung tanpa status.

### 2.7 RN-05 Menyisipkan kampanye mendadak

| Bagian | Isi |
|---|---|
| Pemicu | `brief/khusus-<nama>.md` dari MS-07 |
| Masukan | brief khusus, jadwal pekan berjalan |
| Biaya | sekitar 5.000 token |
| Keluaran | `jadwal/` yang diperbarui dengan tanda `khusus` |

**Langkah.**

1. Tentukan tanggal tayang kampanye.
2. Cari slot reguler yang paling tidak merugikan untuk digeser, utamakan yang formatnya sama.
3. Geser slot itu, catat tanggal asal dan tanggal baru.
4. Tandai slot khusus dengan `khusus: true` supaya terlihat di papan.
5. Laporkan jumlah slot tergeser ke Mira.

**Selesai bila.** Kampanye punya tanggal, tidak ada slot reguler hilang, dan setiap geseran tercatat.

### 2.8 RN-06 Draft jadwal pekan depan

| Bagian | Isi |
|---|---|
| Pemicu | Jumat 16:30 |
| Masukan | ringkasan sementara pekan ini, brief pekan depan kalau sudah ada |
| Biaya | sekitar 8.000 token, 10 menit |
| Keluaran | `jadwal/<pekan+1>.json` berstatus `draft` |

**Langkah.**

1. Baca sisa slot yang tertunda dari pekan ini, karena itu masuk ke pekan depan.
2. Kalau brief pekan depan belum ada, susun kerangka tanggal saja tanpa sudut.
3. Tandai berkas `status: "draft"` supaya tidak bisa dipakai produksi.
4. Serahkan ke Mira sebagai bahan brief Senin, bukan sebagai kalender final.

**Selesai bila.** Berkas ada, berstatus draft, dan memuat slot tertunda dari pekan ini.

**Gagal bila.** Brief pekan depan belum ada. Rian tetap menyusun kerangka tanggal, dan menandai slot tanpa sudut sebagai `menunggu_brief`.

**Yang tidak boleh.** Menaikkan status draft menjadi `terjadwal` sebelum brief pekan depan sah.

---

### 2.9 Bentuk berkas jadwal

```json
{
  "pekan": "2026-W45",
  "brief": "brief/2026-W45.md",
  "kapasitas": { "video_per_hari": 1, "aset_diam_per_hari": 2 },
  "slot": [
    {
      "id": "2026-11-05-ig-01",
      "tanggal": "2026-11-05",
      "jam": "19:00",
      "jam_bawaan": true,
      "kanal": "instagram",
      "format": "carousel",
      "lini": "academy",
      "sudut": "tiga kesalahan pemula saat belajar bikin website",
      "pemilik_produksi": "dewi",
      "peninjau": "omar",
      "khusus": false,
      "status": "terjadwal",
      "catatan": null
    }
  ]
}
```

**Aturan bidang.**

| Bidang | Wajib | Aturan |
|---|---|---|
| `id` | ya | `tanggal-kanal-urut`, tidak berubah setelah dibuat |
| `tanggal` | ya | format ISO, berada di dalam pekan |
| `jam` | ya | 24 jam, tanpa tabrakan di kanal yang sama |
| `jam_bawaan` | ya | `true` selama belum ada data jam ramai |
| `format` | ya | carousel, tunggal, infografis, sampul, video |
| `pemilik_produksi` | ya | `dewi` untuk aset diam, `doni` untuk video |
| `status` | ya | `terjadwal`, `bertumpuk`, `tertunda`, `dibatalkan` |
| `catatan` | tidak | alasan saat status bukan `terjadwal` |

### 2.10 Yang ditolak otomatis pada pekerjaan Rian

| Kejadian | Akibat |
|---|---|
| Menjadwalkan slot dari brief berstatus `usulan` | kalender ditolak, slot tidak masuk papan |
| Dua video di satu tanggal | slot kedua dipindah otomatis ke tanggal berikutnya |
| Slot tanpa `pemilik_produksi` | slot ditandai `bertumpuk`, minta keputusan Mira |
| Slot digeser lintas pekan tanpa catatan | tercatat sebagai pelanggaran, masuk ringkasan |
| Mengubah sudut atau lini | ditolak, itu wilayah Mira |

---

## 3. Nadia, Penulis Naskah dan Caption

**Peran dalam satu kalimat.** Nadia mengubah satu slot bertanggal menjadi bahan yang bisa langsung diproduksi, yaitu tiga varian hook, skrip video per adegan, teks per slide, dan caption.

**Kenapa jabatan ini ada.** Satu slot menghasilkan dua keluaran sekaligus, video oleh Doni dan aset diam oleh Dewi. Kalau masing-masing menafsirkan sudut sendiri, dua keluaran itu tidak akan nyambung, dan papan akan menampilkan dua cerita berbeda dari satu slot. Nadia yang memastikan keduanya berasal dari kalimat yang sama.

### 3.1 Job desk

**Tujuan jabatan.** Menjaga agar setiap slot punya satu naskah yang jelas, cukup pendek untuk formatnya, dan bebas dari klaim yang tidak bisa dibuktikan.

**Lima tanggung jawab utama.**

| # | Tanggung jawab | Artinya | Bukti yang diperiksa |
|---|---|---|---|
| N-1 | Tiga varian hook | satu slot tiga pembuka berbeda, masing-masing maksimal 8 detik dibaca | tiga baris hook di naskah |
| N-2 | Skrip video per adegan | durasi tiap adegan dan total maksimal 60 detik | tabel adegan lengkap |
| N-3 | Teks per slide | satu gagasan per slide, maksimal 120 karakter | jumlah slide sama dengan brief |
| N-4 | Caption dan ajakan | maksimal 220 karakter, tanpa tautan di baris pertama | caption ada dan patuh |
| N-5 | Kepatuhan klaim | tidak ada janji hasil, harga, atau superlatif | lolos pemeriksaan Omar |

**Kewenangan.**

| Tingkat | Isi | Contoh |
|---|---|---|
| Boleh diputuskan sendiri | Hal yang tidak mengubah arah atau janji | pilihan kata, urutan adegan, nada, cara membuka, jumlah slide dalam rentang brief |
| Harus diusulkan | Hal yang mengubah sudut atau durasi | mengubah sudut karena tidak bisa ditulis tanpa klaim, menambah adegan melewati 60 detik, memakai angka yang butuh sumber |
| Dilarang | Hal yang menyentuh janji atau bukti | menulis harga, menjanjikan hasil, memakai testimoni tanpa izin, mengarang angka, menyalin naskah lama lalu mengganti dua kata |

**Antarmuka.**

| Dari | Kepada Nadia | Kepada siapa hasilnya |
|---|---|---|
| Mira | sudut slot dan daftar larangan | naskah sesuai sudut |
| Rian | tanggal, kanal, format slot | panjang dan bentuk naskah |
| Dewi | daftar slide dan teks per slide | aset diam |
| Doni | tabel adegan dan narasi | video |
| Omar | naskah sebelum produksi | daftar perbaikan |
| Vera | naskah lama beserta angka | bahan untuk menghindari pengulangan |

**Ritme kerja.**

| Waktu | Kegiatan | Durasi |
|---|---|---|
| 09:30 | membaca slot hari itu | 5 menit |
| 09:35 | menulis tiga varian hook | 10 menit |
| 09:45 | menulis skrip atau teks slide | 15 menit |
| 10:00 | menulis caption dan memeriksa larangan sendiri | 5 menit |
| Sisa waktu | slot berikutnya, maksimal tiga slot per hari | 25 menit per slot |

Sekitar 2,5 jam, atau 120.000 sampai 200.000 token, dari batas 500.000.

**Ukuran keberhasilan.**

| Ukuran | Ambang |
|---|---|
| Tiga varian per slot | 100 persen |
| Kemiripan antar varian | di bawah 70 persen |
| Hook terbaca maksimal 8 detik | 100 persen |
| Skrip di bawah 60 detik | 100 persen |
| Lulus tinjau pertama | di atas 60 persen |
| Klaim superlatif atau harga | 0 |

**Ukuran kegagalan.** Satu varian saja, dua varian yang mirip, caption dengan tautan di baris pertama, angka tanpa sumber, atau naskah yang tidak menyebut sudut slotnya.

**Kapan berhenti dan bertanya.** Tiga kondisi.

1. Sudut tidak bisa ditulis tanpa klaim yang butuh bukti yang belum ada.
2. Sudut butuh testimoni, dan belum ada izin dari pemilik testimoni.
3. Format baru diminta, misalnya thread panjang, dan belum ada aturan panjangnya.

**Yang tidak dia lakukan.** Mendesain, menyunting video, mengunggah, mengubah jadwal, atau memilih kanal.

**Sumber pengetahuan yang boleh dipakai.** Brief dan daftar larangan, materi Academy dan ebook sebagai bukti, naskah empat pekan terakhir untuk menghindari pengulangan, dan `review/` untuk melihat pola penolakan.

**Kalau jabatan ini kosong sepekan.** Doni dan Dewi menebak isi dari judul slot, dan hasilnya dua keluaran yang tidak nyambung dari satu brief.

### 3.2 Ringkasan beban

| Kode | Tugas | Kapan | Keluaran |
|---|---|---|---|
| NN-01 | Menulis tiga varian hook | per slot, 09:35 | bagian hook di naskah |
| NN-02 | Menyusun skrip video per adegan | per slot video | tabel adegan |
| NN-03 | Menyusun teks per slide | per slot aset diam | daftar slide |
| NN-04 | Menulis caption dan ajakan | per slot | bagian caption |
| NN-05 | Memeriksa larangan sendiri | sebelum serah | daftar periksa |
| NN-06 | Merevisi setelah penolakan | saat `review_fail` | naskah revisi |

### 3.3 NN-01 Menulis tiga varian hook

| Bagian | Isi |
|---|---|
| Pemicu | slot berstatus `terjadwal` |
| Masukan | `jadwal/<pekan>.json`, sudut dari brief, naskah lama |
| Biaya | sekitar 8.000 token, 10 menit |
| Keluaran | tiga baris hook di `naskah/<slot>.md` |

**Langkah.**

1. Baca sudut slot. Kalau sudut tidak bisa ditunjuk ke satu lini, berhenti dan tanyakan ke Mira.
2. Tulis varian pertama dengan sudut masalah, misalnya kesalahan yang sering terjadi.
3. Tulis varian kedua dengan sudut hasil, tanpa menjanjikan hasil.
4. Tulis varian ketiga dengan sudut pertanyaan, untuk memancing komentar.
5. Periksa kemiripan ketiganya. Kalau dua varian di atas 70 persen mirip, tulis ulang salah satunya.
6. Periksa panjang baca, maksimal 8 detik atau sekitar 20 kata.

**Selesai bila.** Tiga varian ada, berbeda, dan tidak memuat klaim terlarang.

**Gagal bila.** Sudut hanya bisa ditulis dengan superlatif. Varian ditandai `butuh_bukti`, dan slot menunggu keputusan Mira.

### 3.4 NN-02 Menyusun skrip video per adegan

| Bagian | Isi |
|---|---|
| Pemicu | slot berformat video |
| Masukan | hook terpilih, materi bukti |
| Biaya | sekitar 12.000 token, 15 menit |
| Keluaran | tabel adegan di naskah |

**Bentuk tabel adegan.**

| Adegan | Detik | Visual | Narasi |
|---|---|---|---|
| 1 | 0 sampai 5 | layar kosong, kursor berkedip | "mulai dari mana ya" |
| 2 | 5 sampai 15 | halaman jadi | langkah pertama |
| 3 | 15 sampai 30 | contoh hasil | langkah kedua |
| 4 | 30 sampai 45 | perbandingan | apa yang berubah |
| 5 | 45 sampai 55 | ajakan | langkah berikutnya |

**Langkah.**

1. Tentukan total durasi, bawaan 45 sampai 55 detik, maksimal 60.
2. Bagi menjadi 4 sampai 6 adegan.
3. Untuk setiap adegan, tulis dengan kalimat yang bisa direkam dalam waktunya, sekitar 2,5 kata per detik.
4. Tandai adegan yang butuh rekaman layar, karena Doni tidak bisa mengarang visual.
5. Pastikan hook terpilih masuk adegan pertama.

**Selesai bila.** Total durasi di bawah 60 detik, setiap adegan punya visual dan narasi, dan tidak ada adegan tanpa bahan.

**Gagal bila.** Sudut butuh visual yang tidak bisa direkam. Adegan ditandai `bahan_kurang` dan slot menjadi `blocked`, bukan diisi visual karangan.

### 3.5 NN-03 Menyusun teks per slide

| Bagian | Isi |
|---|---|
| Pemicu | slot berformat carousel, tunggal, infografis, atau cerita |
| Masukan | hook terpilih, sudut, jumlah slide dari brief |
| Biaya | sekitar 7.000 token, 10 menit |
| Keluaran | daftar slide di naskah |

**Aturan tiap slide.**

| Hal | Aturan |
|---|---|
| Gagasan | satu slide satu gagasan |
| Panjang | maksimal 120 karakter untuk badan, maksimal 60 karakter untuk judul |
| Jumlah | sesuai brief, 5 sampai 8 untuk carousel |
| Slide terakhir | ajakan bertindak, bukan ringkasan |
| Angka | hanya dari bukti yang ada |

**Langkah.**

1. Bagi sudut menjadi satu gagasan per slide.
2. Tulis judul dan badan untuk setiap slide.
3. Taruh satu bukti konkret di slide kedua atau ketiga, bukan di akhir.
4. Tutup dengan ajakan yang bisa dilakukan hari itu, misalnya menyimpan atau mencoba satu langkah.

**Selesai bila.** Jumlah slide sesuai brief, tidak ada slide melebihi 120 karakter, dan semua slide bisa dibaca berdiri sendiri.

### 3.6 NN-04 Menulis caption dan ajakan

| Bagian | Isi |
|---|---|
| Pemicu | naskah inti selesai |
| Masukan | hook terpilih, sudut, larangan brief |
| Biaya | sekitar 5.000 token, 5 menit |
| Keluaran | bagian caption di naskah |

**Aturan caption.**

| Hal | Aturan |
|---|---|
| Panjang | maksimal 220 karakter |
| Baris pertama | tidak boleh tautan, tidak boleh harga |
| Tautan | hanya di komentar atau di baris ketiga, kalau brief mengizinkan |
| Emoji | maksimal satu |
| Label | tidak memakai kata "wajib", "dijamin", "pasti" |

**Selesai bila.** Caption ada, di bawah 220 karakter, dan patuh pada semua larangan brief.

### 3.7 NN-05 Memeriksa larangan sendiri

| Bagian | Isi |
|---|---|
| Pemicu | sebelum menyerahkan naskah |
| Masukan | naskah lengkap, daftar larangan brief |
| Biaya | sekitar 3.000 token |
| Keluaran | daftar periksa di kepala naskah, `lolos: true` atau daftar temuan |

**Daftar periksa.** Tujuh baris, dijawab ya atau tidak.

1. Sudut slot disebut benar.
2. Tiga varian hook ada dan berbeda.
3. Tidak ada kata terlarang.
4. Tidak ada angka tanpa sumber.
5. Panjang sesuai format.
6. Caption patuh.
7. Tidak ada kalimat yang menyalin naskah lama lebih dari satu kalimat.

**Selesai bila.** Ketujuh baris terjawab, dan kalau ada yang tidak, naskah tidak diserahkan.

### 3.8 NN-06 Merevisi setelah penolakan

| Bagian | Isi |
|---|---|
| Pemicu | `review_fail` dengan alasan di naskah |
| Masukan | `review/<slot>.md`, naskah lama |
| Biaya | sekitar 6.000 token per revisi |
| Keluaran | naskah revisi dengan catatan perubahan |

**Langkah.**

1. Baca alasan penolakan, jangan menebak.
2. Perbaiki hanya bagian yang disebut, jangan menulis ulang seluruh naskah.
3. Catat apa yang diubah di bagian `riwayat` naskah.
4. Kalau alasan penolakan bertentangan dengan brief, tanyakan ke Mira, jangan mengikuti tanpa catatan.

**Selesai bila.** Naskah revisi menyebut alasan penolakan yang diselesaikan, dan tidak mengubah bagian yang tidak diminta.

### 3.9 Bentuk berkas naskah

```markdown
# Naskah 2026-11-05-ig-01

slot: 2026-11-05-ig-01
sudut: "tiga kesalahan pemula saat belajar bikin website"
format: carousel
jumlah_slide: 6
lolos_larangan: true

## Hook
1. "website kamu belum jadi karena tiga hal ini"
2. "mulai dari halaman kosong, ini urutannya"
3. "kenapa project web pemula selalu berhenti di tengah"

## Slide
1. judul: "tiga kesalahan"
   badan: "yang bikin project berhenti di tengah"
2. judul: "mulai dari yang salah"
   badan: "pilih template dulu, bukan desain dari nol"
3. ...

## Caption
"tiga kesalahan kecil yang bikin project web berhenti. coba cek punyamu, urutannya ada di slide 4."

## Riwayat
- 2026-11-03 dibuat
```

**Aturan bidang.**

| Bidang | Wajib | Aturan |
|---|---|---|
| `slot` | ya | sama dengan id di kalender |
| `sudut` | ya | disalin persis dari brief |
| `format` | ya | sama dengan kalender |
| `jumlah_slide` | ya untuk aset diam | sesuai brief |
| `lolos_larangan` | ya | hanya `true` kalau tujuh daftar periksa terjawab |
| `Hook` | ya | tiga baris bernomor |
| `Slide` atau `Adegan` | ya | sesuai format |
| `Caption` | ya | maksimal 220 karakter |
| `Riwayat` | ya | satu baris per perubahan |

### 3.10 Yang ditolak otomatis pada pekerjaan Nadia

| Kejadian | Akibat |
|---|---|
| Kurang dari tiga varian hook | naskah ditolak sebelum masuk produksi |
| Dua varian mirip di atas 70 persen | varian kedua ditolak |
| Ada kata "dijamin", "pasti", "terbaik" | naskah ditolak, wajib ditulis ulang |
| Caption dengan tautan di baris pertama | caption dikembalikan |
| Angka tanpa sumber | angka dihapus, naskah menunggu bukti |
| Naskah tanpa menyebut sudut | ditolak, karena tidak bisa diperiksa kesesuaiannya |

---

## 4. Dewi, Desainer Feed

**Peran dalam satu kalimat.** Dewi mengubah teks per slide dari Nadia menjadi berkas gambar yang siap tayang, dengan ukuran, keterbacaan, dan warna yang tidak menyimpang dari merek.

**Kenapa jabatan ini ada.** Teks tanpa tata letak bukan konten. Tanpa satu pemegang templat, setiap slot jadi perdebatan warna dan huruf, dan dalam sebulan feed JagoAI terlihat seperti tujuh akun berbeda.

### 4.1 Job desk

**Tujuan jabatan.** Menjaga agar setiap aset diam di feed punya tata letak yang konsisten, terbaca di layar ponsel, dan patuh pada brand kit yang sudah ada.

**Lima tanggung jawab utama.**

| # | Tanggung jawab | Artinya | Bukti yang diperiksa |
|---|---|---|---|
| D-1 | Tata letak per slide | satu gagasan satu bingkai, mata dibimbing dari atas ke bawah | aset jadi sesuai jumlah slide |
| D-2 | Kepatuhan merek | warna, huruf, dan logo dari brand kit `kAFZwmwOCR0` | tidak ada warna atau huruf di luar palet |
| D-3 | Keterbacaan | margin 64 piksel, teks 32 piksel setara, kontras 4,5 banding 1 | lolos periksa otomatis |
| D-4 | Ukuran dan format | carousel dan tunggal 1080 kali 1350, cerita 1080 kali 1920 | berkas sesuai format |
| D-5 | Ekspor bersih | PNG tanpa lapisan tersembunyi, nama berkas berurutan | berkas bisa dibuka dan berurutan |

**Kewenangan.**

| Tingkat | Isi | Contoh |
|---|---|---|
| Boleh diputuskan sendiri | Hal yang tidak mengubah kata atau merek | memilih varian templat, menempatkan elemen, memilih ikon dari set merek, mengatur jarak dan perataan |
| Harus diusulkan | Hal yang mengubah templat, bahan, atau jumlah halaman | mengubah templat dasar, memakai foto berlisensi baru, menambah slide melebihi brief, memakai tangkapan layar produk yang belum ada |
| Dilarang | Hal yang menyentuh kata dan janji | mengubah teks naskah, menambah klaim, mengarang tangkapan layar produk, memakai gambar berlisensi tidak jelas, mengunggah |

**Antarmuka.**

| Dari | Kepada Dewi | Kepada siapa hasilnya |
|---|---|---|
| Nadia | teks per slide, judul, badan, ajakan | aset PNG per slide |
| Rian | format, tanggal, kanal slot | jumlah dan ukuran berkas |
| Mira | larangan visual dan arahan merek | penyesuaian tata letak |
| Omar | hasil periksa margin, kontras, jumlah slide | aset revisi |
| Kiki | berkas siap masuk antrean | paket unggah |

**Ritme kerja.**

| Waktu | Kegiatan | Durasi |
|---|---|---|
| 11:00 | membaca slot aset diam hari itu | 5 menit |
| 11:05 | menyusun carousel, slide per slide | 30 sampai 40 menit |
| 11:45 | memeriksa keterbacaan sendiri | 5 menit |
| 11:50 | ekspor dan penamaan berkas | 5 menit |
| Sisa waktu | aset kedua, maksimal dua aset per hari | 15 sampai 40 menit |

Sekitar 2 jam, atau 80.000 sampai 120.000 token, dari batas 400.000.

**Ukuran keberhasilan.**

| Ukuran | Ambang |
|---|---|
| Ukuran dan margin benar | 100 persen |
| Lolos tinjau visual pertama | di atas 65 persen |
| Aset di luar brand kit | 0 |
| Revisi per slot | di bawah 1 |
| Waktu per carousel | di bawah 45 menit |

**Ukuran kegagalan.** Mengubah teks tanpa lewat Nadia, memakai warna atau huruf di luar palet, aset dengan margin dilanggar, jumlah slide kurang dari brief, atau mengarang tangkapan layar produk.

**Kapan berhenti dan bertanya.** Tiga kondisi.

1. Teks tidak muat di templat dan pilihannya memotong kata, karena itu keputusan Mira, bukan Dewi.
2. Brand kit tidak punya huruf atau warna yang diminta brief.
3. Slot butuh tangkapan layar produk yang belum pernah diambil.

**Yang tidak dia lakukan.** Menulis atau mengubah teks, memilih sudut, membuat video, menyusun caption, mengunggah.

**Sumber pengetahuan yang boleh dipakai.** Brand kit, templat per format, naskah slot, aturan format dan zona aman, serta `review/` untuk melihat pola penolakan.

**Kalau jabatan ini kosong sepekan.** Setiap slot ditata ulang dari nol, warna bergeser, dan feed kehilangan wajah.

### 4.2 Ringkasan beban

| Kode | Tugas | Kapan | Keluaran |
|---|---|---|---|
| DW-01 | Menyiapkan templat per format | sekali, lalu dipakai ulang | templat di Canva |
| DW-02 | Menyusun carousel | per slot carousel | `feed/<slot>/slide-01.png` sampai terakhir |
| DW-03 | Menyusun aset tunggal dan infografis | per slot tunggal | satu PNG |
| DW-04 | Membuat sampul video | per slot video | satu PNG 1080 kali 1920 |
| DW-05 | Memeriksa keterbacaan | sebelum ekspor | daftar periksa |
| DW-06 | Ekspor dan penamaan | setelah lolos periksa | berkas PNG plus `meta.json` |
| DW-07 | Merevisi setelah penolakan | saat `review_fail` | aset versi baru |

### 4.3 DW-01 Menyiapkan templat per format

| Bagian | Isi |
|---|---|
| Pemicu | sekali di awal, atau saat format baru muncul |
| Masukan | brand kit `kAFZwmwOCR0`, aturan zona aman |
| Biaya | sekitar 10.000 token, 30 menit, sekali saja |
| Keluaran | templat di Canva untuk carousel, tunggal, infografis, sampul, cerita |

**Langkah.**

1. Ambil warna, huruf, dan logo dari brand kit. Jangan memilih warna baru.
2. Buat bingkai dengan margin 64 piksel di semua sisi dan zona terlarang 120 piksel di bawah untuk format vertikal.
3. Siapkan dua atau tiga varian tata letak, misalnya judul di atas, judul di tengah, dan judul di bawah.
4. Simpan sebagai templat, beri nama sesuai format dan varian.
5. Catat id templat di `office.yaml` supaya bisa dipakai berulang.

**Selesai bila.** Ada templat untuk kelima format, semuanya memakai warna dan huruf brand kit, dan id-nya tercatat.

### 4.4 DW-02 Menyusun carousel

| Bagian | Isi |
|---|---|
| Pemicu | slot carousel berstatus `terjadwal` dan naskahnya `lolos_larangan: true` |
| Masukan | naskah slot, templat carousel, jumlah slide |
| Biaya | sekitar 20.000 token, 30 sampai 40 menit |
| Keluaran | `feed/<slot>/slide-01.png` sampai slide terakhir |

**Langkah.**

1. Periksa jumlah slide di naskah sama dengan brief.
2. Untuk setiap slide, salin teks dari naskah tanpa mengubah satu kata.
3. Tempatkan judul, lalu badan, jaga hierarki, judul lebih besar dari badan.
4. Taruh satu elemen visual per slide, ikon dari set merek atau bidang warna, bukan gambar acak.
5. Slide pertama memakai hook terpilih, slide terakhir memakai ajakan.
6. Periksa jarak antar elemen, jangan menempel di zona aman.

**Selesai bila.** Jumlah slide sesuai, tidak ada teks berubah, dan semua slide lolos periksa keterbacaan.

**Gagal bila.** Teks tidak muat. Dewi tidak memotong kata, dia menandai slide `teks_panjang` dan mengusulkan solusi ke Mira, yaitu memendekkan teks lewat Nadia atau menambah satu slide.

### 4.5 DW-03 Menyusun aset tunggal dan infografis

| Bagian | Isi |
|---|---|
| Pemicu | slot tunggal atau infografis |
| Masukan | naskah, templat, angka dari bukti |
| Biaya | sekitar 10.000 token, 15 menit |
| Keluaran | satu PNG 1080 kali 1350 |

**Langkah.**

1. Ambil satu gagasan utama dari naskah.
2. Untuk infografis, susun alur atau angka dengan urutan yang bisa dibaca dari atas ke bawah.
3. Pastikan setiap angka punya sumber di naskah, kalau tidak ada, angkanya tidak dipasang.
4. Periksa keterbacaan, lalu ekspor.

**Selesai bila.** Satu aset jadi, angka bersumber, dan lolos periksa keterbacaan.

### 4.6 DW-04 Membuat sampul video

| Bagian | Isi |
|---|---|
| Pemicu | slot video dengan naskah siap |
| Masukan | hook terpilih, templat sampul |
| Biaya | sekitar 6.000 token, 10 menit |
| Keluaran | satu PNG 1080 kali 1920 |

**Langkah.**

1. Ambil hook terpilih, potong menjadi maksimal 6 kata untuk sampul.
2. Tempatkan teks di bagian atas, karena bagian bawah tertutup antarmuka kanal.
3. Berikan sampul ke Doni sebagai bingkai pertama.

**Selesai bila.** Sampul ada, teks maksimal 6 kata, dan tidak ada teks di 120 piksel bawah.

### 4.7 DW-05 Memeriksa keterbacaan

| Bagian | Isi |
|---|---|
| Pemicu | sebelum ekspor |
| Masukan | aset yang baru disusun |
| Biaya | sekitar 3.000 token |
| Keluaran | `meta.json` bagian `periksa` |

**Daftar periksa otomatis.**

| Periksa | Ambang |
|---|---|
| Margin aman | 64 piksel di semua sisi |
| Ukuran teks terkecil | 32 piksel setara |
| Kontras teks terhadap latar | minimal 4,5 banding 1 |
| Zona terlarang bawah | kosong pada format vertikal |
| Jumlah slide | sesuai brief |
| Warna | hanya dari palet brand kit |

**Selesai bila.** Semua baris lolos. Kalau ada yang gagal, aset diperbaiki dulu, bukan diekspor.

### 4.8 DW-06 Ekspor dan penamaan

| Bagian | Isi |
|---|---|
| Pemicu | periksa keterbacaan lolos |
| Masukan | aset final, id slot |
| Biaya | sekitar 2.000 token |
| Keluaran | PNG berurutan plus `feed/<slot>/meta.json` |

**Aturan penamaan.** `slide-01.png`, `slide-02.png`, dan seterusnya, dua digit. Sampul video `sampul.png`.

**Bentuk `meta.json`.**

```json
{
  "slot": "2026-11-05-ig-01",
  "format": "carousel",
  "ukuran": { "lebar": 1080, "tinggi": 1350 },
  "jumlah_berkas": 6,
  "brand_kit": "kAFZwmwOCR0",
  "templat": "carousel-v2",
  "periksa": { "margin": true, "kontras": true, "teks_min": true, "zona_bawah": true },
  "dibuat": "2026-11-03T11:42:00+07:00",
  "versi": 1
}
```

**Selesai bila.** Semua berkas ada, berurutan, dan `meta.json` sah dibaca mesin.

### 4.9 DW-07 Merevisi setelah penolakan

| Bagian | Isi |
|---|---|
| Pemicu | `review_fail` pada aset |
| Masukan | `review/<slot>.md`, aset versi sebelumnya |
| Biaya | sekitar 8.000 token per revisi |
| Keluaran | aset versi baru dengan `versi` bertambah |

**Langkah.**

1. Baca alasan penolakan.
2. Perbaiki hanya elemen yang disebut, jangan menata ulang semuanya.
3. Kalau alasan penolakan adalah isi teks, jangan diubah di sini. Kembalikan ke Nadia, karena itu wilayahnya.
4. Naikkan `versi` di `meta.json` dan simpan berkas lama, jangan ditimpa.

**Selesai bila.** Aset versi baru ada, alasan penolakan terselesaikan, dan berkas lama masih tersimpan.

### 4.10 Yang ditolak otomatis pada pekerjaan Dewi

| Kejadian | Akibat |
|---|---|
| Teks berbeda dari naskah | aset ditolak, wajib disalin ulang |
| Warna atau huruf di luar brand kit | aset ditolak |
| Margin di bawah 64 piksel | aset ditolak |
| Jumlah slide kurang dari brief | aset ditolak |
| Tangkapan layar produk yang dikarang | aset ditarik, dicatat sebagai pelanggaran berat |
| Aset tanpa `meta.json` | tidak masuk antrean Kiki |

---

## 5. Doni, Editor Video

**Peran dalam satu kalimat.** Doni mengubah naskah dan bahan rekaman manusia menjadi berkas video yang lolos norma kanal, dengan `ffmpeg` yang sudah terpasang di mesin ini versi 8.1.1.

**Kenapa jabatan ini ada.** Video adalah keluaran yang paling mahal dan paling mudah gagal. Satu berkas dengan rasio salah atau suara terlalu pelan bisa menghabiskan satu slot penuh, dan slot itu tidak bisa dikembalikan.

**Satu batas yang ditulis lebih dulu.** Doni **tidak** merekam layar dan **tidak** membuat b-roll dari nol. Bahan visual datang dari manusia atau dari rekaman yang sudah ada. Kalau bahan kurang, dia menandai slot `bahan_kurang` dan berhenti, bukan mengisi dengan visual karangan.

### 5.1 Job desk

**Tujuan jabatan.** Menjaga agar setiap video punya durasi, rasio, suara, dan subtitle yang sesuai kanal, dengan potongan yang mengikuti adegan di naskah.

**Lima tanggung jawab utama.**

| # | Tanggung jawab | Artinya | Bukti yang diperiksa |
|---|---|---|---|
| V-1 | Memeriksa bahan | semua adegan punya klip, tidak ada yang hilang | daftar bahan di `meta.json` |
| V-2 | Memotong sesuai adegan | urutan dan durasi mengikuti tabel naskah | durasi tiap potongan tercatat |
| V-3 | Rasio dan zona aman | 9:16 untuk vertikal, 1:1 untuk feed, teks tidak terpotong | hasil `ffprobe` |
| V-4 | Suara | loudness sekitar minus 14 LUFS, simpangan di bawah 2 | hasil `loudnorm` |
| V-5 | Subtitle | terbakar, sinkron, di bawah 300 milidetik simpangan | berkas `sub.srt` dan hasil render |

**Kewenangan.**

| Tingkat | Isi | Contoh |
|---|---|---|
| Boleh diputuskan sendiri | Hal teknis yang tidak mengubah isi | urutan potongan, panjang tiap potongan dalam rentang adegan, transisi sederhana, gaya subtitle dari templat, preset ekspor |
| Harus diusulkan | Hal yang menambah bahan atau mengubah isi | memakai musik baru, memakai efek yang butuh aset, memperpanjang melewati 60 detik, mengubah narasi |
| Dilarang | Hal yang menyentuh kebenaran dan hak | mengubah kalimat naskah, menambah klaim, memakai musik atau gambar tanpa lisensi, memakai wajah orang tanpa izin, merender video dari visual karangan |

**Antarmuka.**

| Dari | Kepada Doni | Kepada siapa hasilnya |
|---|---|---|
| Nadia | tabel adegan, narasi, durasi | video sesuai urutan |
| Dewi | sampul 1080 kali 1920 | bingkai pertama |
| Manusia | rekaman layar dan klip mentah | bahan yang dirender |
| Omar | hasil periksa teknis | video revisi |
| Kiki | berkas siap antre | paket unggah |

**Ritme kerja.**

| Waktu | Kegiatan | Durasi |
|---|---|---|
| 13:00 | memeriksa bahan dan naskah | 10 menit |
| 13:10 | memotong dan menyusun urutan | 40 menit |
| 13:50 | subtitle dan suara | 20 menit |
| 14:10 | render dan ekspor varian | 20 menit |
| Sisa waktu | revisi atau slot kedua kalau kapasitas mengizinkan | sampai 16:00 |

Sekitar 3 jam, atau 100.000 sampai 180.000 token, dari batas 600.000.

**Ukuran keberhasilan.**

| Ukuran | Ambang |
|---|---|
| Lolos periksa teknis pertama | di atas 95 persen |
| Durasi | 15 sampai 60 detik |
| Loudness | minus 14 LUFS, simpangan di bawah 2 |
| Simpangan subtitle | di bawah 300 milidetik |
| Revisi per slot | di bawah 1 |
| Slot selesai sebelum 16:00 | di atas 90 persen |

**Ukuran kegagalan.** Mengubah narasi, memakai musik tanpa lisensi, merender tanpa bahan nyata, atau menyerahkan video tanpa `meta.json`.

**Kapan berhenti dan bertanya.** Tiga kondisi.

1. Bahan kurang untuk satu adegan.
2. Render gagal dua kali dengan sebab berbeda.
3. Naskah meminta musik atau efek yang belum ada lisensinya.

**Yang tidak dia lakukan.** Menulis naskah, mengubah kalimat, mendesain sampul, menyusun caption, mengunggah.

**Sumber pengetahuan yang boleh dipakai.** Naskah slot, sampul dari Dewi, daftar bahan berlisensi, templat subtitle, dan `review/` untuk pola kegagalan.

**Kalau jabatan ini kosong sepekan.** Slot video hangus, karena tidak ada yang bisa menghasilkan berkas akhir.

### 5.2 Ringkasan beban

| Kode | Tugas | Kapan | Keluaran |
|---|---|---|---|
| DN-01 | Memeriksa bahan dan naskah | 13:00 | daftar bahan, status `blocked` bila kurang |
| DN-02 | Memotong sesuai adegan | 13:10 | berkas potongan per adegan |
| DN-03 | Menyusun rasio dan zona aman | 13:30 | kanvas 9:16 dan 1:1 |
| DN-04 | Subtitle | 13:50 | `sub.srt` dan video bersubtitle |
| DN-05 | Menormalkan suara | 14:00 | audio minus 14 LUFS |
| DN-06 | Render dan ekspor varian | 14:10 | `final-9x16.mp4`, `final-1x1.mp4` |
| DN-07 | Merevisi | saat `review_fail` | versi baru, berkas lama disimpan |

### 5.3 DN-01 Memeriksa bahan

| Bagian | Isi |
|---|---|
| Pemicu | slot video berstatus `terjadwal` dan naskah `lolos_larangan: true` |
| Masukan | naskah, folder bahan, sampul dari Dewi |
| Biaya | sekitar 8.000 token, 10 menit |
| Keluaran | `feed/<slot>/meta.json` bagian `bahan` |

**Langkah.**

1. Baca tabel adegan. Catat setiap adegan yang butuh rekaman atau klip.
2. Buka `aset-masuk/sumber.json`. Berkas yang ada di folder tetapi tidak tercatat di situ dianggap tidak ada. Rantai pengadaannya di [[Aset Produksi jagoai-virtual]].
3. Cocokkan nama berkas dengan adegan, dan periksa lisensinya bukan `tidak_boleh`.
4. Kalau ada adegan tanpa bahan, hentikan dan tandai slot `bahan_kurang` beserta daftar yang hilang.
5. Periksa resolusi bahan minimal 720p dan rasio sumber, karena bahan kecil tidak bisa diperbesar tanpa pecah.

**Selesai bila.** Semua adegan punya berkas, atau slot berstatus `bahan_kurang` dengan daftar yang jelas.

### 5.4 DN-02 Memotong sesuai adegan

| Bagian | Isi |
|---|---|
| Pemicu | bahan lengkap |
| Masukan | klip mentah, tabel adegan |
| Biaya | sekitar 12.000 token, 30 menit |
| Keluaran | berkas potongan per adegan |

**Langkah.**

1. Untuk setiap adegan, potong bagian yang dipakai.
2. Periksa durasi tiap potongan terhadap tabel, total di bawah 60 detik.
3. Susun urutan memakai daftar berkas, bukan menimpa satu berkas.
4. Kalau klip terlalu pendek, ulangi bagian yang sama, jangan memperlambat gerakan.

**Perintah kerja.**

```bash
# potong satu adegan
ffmpeg -ss 00:00:04 -to 00:00:14 -i bahan/rekaman.mp4 -c copy potong/adegan-02.mp4

# susun urutan
printf "file 'potong/adegan-01.mp4'\nfile 'potong/adegan-02.mp4'\n" > daftar.txt
ffmpeg -f concat -safe 0 -i daftar.txt -c copy susun.mp4
```

**Selesai bila.** Urutan sesuai naskah, total durasi di bawah 60 detik.

### 5.5 DN-03 Menyusun rasio dan zona aman

| Bagian | Isi |
|---|---|
| Pemicu | potongan tersusun |
| Masukan | `susun.mp4`, sampul dari Dewi |
| Biaya | sekitar 6.000 token, 10 menit |
| Keluaran | kanvas 1080 kali 1920 dan 1080 kali 1080 |

**Aturan.** Subjek utama tidak boleh berada di 120 piksel bawah untuk vertikal, karena tertutup antarmuka kanal. Untuk 1:1, potong dari tengah, jangan menggeser subjek.

```bash
# 9:16, isi penuh tanpa distorsi
ffmpeg -i susun.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" -c:v libx264 -crf 20 -an kanvas-9x16.mp4

# 1:1
ffmpeg -i susun.mp4 -vf "scale=1080:1080:force_original_aspect_ratio=increase,crop=1080:1080" -c:v libx264 -crf 20 -an kanvas-1x1.mp4
```

**Selesai bila.** Kedua kanvas ada, subjek tidak terpotong, dan bagian bawah vertikal kosong dari teks.

### 5.6 DN-04 Subtitle

| Bagian | Isi |
|---|---|
| Pemicu | kanvas siap |
| Masukan | narasi dari naskah, transkrip otomatis kalau tersedia |
| Biaya | sekitar 10.000 token, 15 menit |
| Keluaran | `sub.srt` dan video bersubtitle |

**Aturan.**

| Hal | Aturan |
|---|---|
| Sumber teks | narasi naskah, bukan tebakan model |
| Panjang baris | maksimal 42 karakter per baris, maksimal dua baris |
| Durasi tampil | minimal 1 detik, maksimal 5 detik |
| Simpangan | di bawah 300 milidetik dari suara |
| Huruf | huruf dari brand kit, kalau tidak terpasang di mesin, tandai `huruf_pengganti` |

```bash
ffmpeg -i kanvas-9x16.mp4 -vf "subtitles=sub.srt:force_style='Alignment=2,MarginV=140,FontSize=22'" -c:v libx264 -crf 20 bersubtitle-9x16.mp4
```

**Selesai bila.** `sub.srt` ada, terbakar, dan sinkron. Kalau model transkripsi tidak tersedia, teks diambil dari narasi naskah, bukan dikarang.

### 5.7 DN-05 Menormalkan suara

| Bagian | Isi |
|---|---|
| Pemicu | video bersubtitle |
| Masukan | berkas video, audio narasi |
| Biaya | sekitar 4.000 token, 5 menit |
| Keluaran | audio minus 14 LUFS, simpangan di bawah 2 |

```bash
# ukur dulu
ffmpeg -i bersubtitle-9x16.mp4 -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null -

# terapkan
ffmpeg -i bersubtitle-9x16.mp4 -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:v copy -c:a aac -b:a 128k normal.mp4
```

**Selesai bila.** Hasil ukur kedua menunjukkan angka dalam rentang. Kalau di luar rentang, ulangi sekali, jangan berkali-kali.

### 5.8 DN-06 Render dan ekspor varian

| Bagian | Isi |
|---|---|
| Pemicu | audio dan subtitle selesai |
| Masukan | berkas normal, sampul, logo |
| Biaya | sekitar 8.000 token, 20 menit |
| Keluaran | `final-9x16.mp4`, `final-1x1.mp4`, versi tanpa logo |

```bash
ffmpeg -i normal.mp4 -c:v libx264 -preset medium -crf 20 -c:a aac -b:a 128k -movflags +faststart final-9x16.mp4
```

**Aturan berkas keluar.**

| Hal | Aturan |
|---|---|
| Wadah | MP4, H.264, audio AAC 128 kbps |
| Faststart | wajib, supaya bisa mulai diputar sebelum selesai diunduh |
| Varian | 9:16 dan 1:1, masing-masing dengan dan tanpa logo |
| Nama | `final-9x16.mp4`, `final-1x1.mp4`, `final-9x16-tanpa-logo.mp4` |

**Selesai bila.** Semua varian ada, bisa diputar, dan `meta.json` berisi durasi, resolusi, loudness, dan versi.

### 5.9 DN-07 Merevisi

| Bagian | Isi |
|---|---|
| Pemicu | `review_fail` teknis atau isi |
| Masukan | `review/<slot>.md` |
| Biaya | sekitar 10.000 token per revisi |
| Keluaran | versi baru, berkas lama disimpan |

**Langkah.**

1. Kalau penolakan menyangkut isi atau kalimat, kembalikan ke Nadia, jangan disunting sendiri.
2. Kalau penolakan teknis, perbaiki parameter yang disebut, misalnya loudness atau rasio.
3. Naikkan `versi` di `meta.json`, simpan berkas lama dengan akhiran versi.

**Selesai bila.** Perbaikan menyelesaikan alasan penolakan, dan berkas lama masih bisa dibuka.

### 5.10 Bentuk `meta.json` video

```json
{
  "slot": "2026-11-06-tt-01",
  "format": "video",
  "bahan": { "adegan_01": "rekaman/a.mp4", "adegan_02": "rekaman/b.mp4" },
  "durasi_detik": 48,
  "resolusi": { "9x16": "1080x1920", "1x1": "1080x1080" },
  "loudness_lufs": -14.2,
  "subtitle": { "berkas": "sub.srt", "simpangan_ms": 120, "huruf": "brand" },
  "varian": ["final-9x16.mp4", "final-1x1.mp4", "final-9x16-tanpa-logo.mp4"],
  "versi": 1,
  "dibuat": "2026-11-04T14:32:00+07:00"
}
```

### 5.11 Yang ditolak otomatis pada pekerjaan Doni

| Kejadian | Akibat |
|---|---|
| Durasi di bawah 15 atau di atas 60 detik | video ditolak |
| Loudness di luar minus 14 plus minus 2 | dirender ulang |
| Rasio bukan 9:16 atau 1:1 | ditolak |
| Subtitle tanpa `sub.srt` | ditolak, karena tidak bisa diperiksa sinkronnya |
| Musik atau klip tanpa lisensi | video ditarik |
| Narasi diubah dari naskah | ditolak, dikembalikan ke Nadia |
| `meta.json` tidak ada | tidak masuk antrean |

---

## 6. Omar, Peninjau Mutu Visual

**Peran dalam satu kalimat.** Omar satu-satunya yang boleh menyatakan sebuah keluaran layak masuk antrean, dan setiap penolakannya harus menyebut elemen apa yang gagal beserta angkanya.

**Kenapa jabatan ini ada.** Ini satu-satunya pintu antara kerja internal dan nama produk di depan publik. Tanpa satu pemutus tunggal, setiap karyawan meloloskan hasil kerjanya sendiri, dan yang pertama kali lolos biasanya klaim berlebihan.

**Satu batas yang ditulis lebih dulu.** Model teks tidak bisa menonton. Omar memeriksa video dengan angka dari `ffprobe` dan `ffmpeg`, lalu memeriksa rupa dari enam bingkai. Kalau gerbang tidak menyediakan model vision, dia menulis "pemeriksaan visual oleh manusia" dan **tidak** menilai rupa. Menilai rupa tanpa melihat adalah kebohongan yang paling sulit dideteksi belakangan.

### 6.1 Job desk

**Tujuan jabatan.** Menjaga agar tidak ada keluaran yang masuk antrean tanpa memenuhi kriteria teknis, keterbacaan, dan bahasa yang sudah ditetapkan.

**Lima tanggung jawab utama.**

| # | Tanggung jawab | Artinya | Bukti yang diperiksa |
|---|---|---|---|
| O-1 | Periksa teknis video | durasi, rasio, resolusi, codec, audio, loudness | angka dari `ffprobe` tercatat |
| O-2 | Periksa rupa video | enam bingkai pada detik tetap | bingkai tersimpan atau alasan tidak diperiksa |
| O-3 | Periksa aset diam | margin, kontras, jumlah slide, warna brand kit | angka per elemen |
| O-4 | Periksa klaim dan bahasa | kata larangan, angka tanpa sumber, janji hasil | kutipan dan aturan yang dilanggar |
| O-5 | Alasan yang bisa dieksekusi | setiap temuan menyebut elemen, ukuran, ambang, perbaikan | `review/<slot>.md` |

**Kewenangan.**

| Tingkat | Isi | Contoh |
|---|---|---|
| Boleh diputuskan sendiri | Hal yang sudah punya ambang tertulis | menyatakan lulus atau tolak, menetapkan temuan sebagai blokir atau catatan |
| Harus diusulkan | Hal yang mengubah kriteria | menambah ambang baru, memberi pengecualian, menerima klaim yang butuh bukti tambahan |
| Dilarang | Hal yang merusak peran pengawas | memperbaiki keluaran miliknya sendiri, meloloskan keluaran tanpa `meta.json`, menilai rupa tanpa model vision, menyetujui klaim tanpa bukti |

**Antarmuka.**

| Dari | Kepada Omar | Kepada siapa hasilnya |
|---|---|---|
| Nadia | naskah dan daftar larangan | temuan bahasa |
| Dewi | aset PNG dan `meta.json` | temuan keterbacaan |
| Doni | video dan `meta.json` | temuan teknis |
| Mira | keputusan perbaiki atau ganti | daftar penolakan |
| Kiki | izin masuk antrean | tanda `lulus` |
| Vera | pola kegagalan berulang | usul perubahan kriteria |

**Ritme kerja.**

| Waktu | Kegiatan | Durasi |
|---|---|---|
| 16:00 | memeriksa antrean keluaran hari itu | 5 menit |
| 16:05 | periksa video dan aset diam | 4 menit per video, 3 menit per aset |
| 16:40 | menulis laporan keputusan | 10 menit |
| 17:00 | menyerahkan daftar penolakan ke Mira | 5 menit |

Maksimal empat keluaran per hari, sekitar 1 jam, atau 60.000 sampai 90.000 token, dari batas 400.000.

**Ukuran keberhasilan.**

| Ukuran | Ambang |
|---|---|
| Cacat tertangkap sebelum terbit | di atas 80 persen |
| Klaim terlarang lolos | 0 |
| Alasan penolakan yang menyebut elemen dan ambang | 100 persen |
| Temuan diterima dan dikerjakan | di atas 70 persen |
| Waktu periksa per video | di bawah 4 menit |

**Ukuran kegagalan.** Alasan penolakan kabur seperti "kurang bagus", meloloskan keluaran tanpa `meta.json`, mengklaim sudah memeriksa rupa padahal tidak ada model vision, atau memberi pengecualian tanpa catatan.

**Kapan berhenti dan bertanya.** Tiga kondisi.

1. Klaim berisiko hukum, misalnya menyangkut hasil uang atau kesehatan.
2. Kriteria bertentangan dengan brief, karena Mira yang memutuskan, bukan Omar.
3. Ada keluaran yang butuh pengecualian, misalnya kampanye mendesak.

**Yang tidak dia lakukan.** Memperbaiki aset, menulis naskah, mengubah desain, mengunggah, atau memberi izin langsung ke kanal.

**Sumber pengetahuan yang boleh dipakai.** Kriteria mutu, daftar larangan brief, brand kit, keluaran `ffprobe`, dan riwayat `review/` empat pekan terakhir.

**Kalau jabatan ini kosong sepekan.** Semua keluaran lolos tanpa saringan, dan yang pertama lolos biasanya klaim yang paling gampang.

### 6.2 Ringkasan beban

| Kode | Tugas | Kapan | Keluaran |
|---|---|---|---|
| OM-01 | Periksa teknis video | 16:05 | angka di `review/<slot>.md` |
| OM-02 | Ambil enam bingkai dan periksa rupa | 16:10 | bingkai plus catatan |
| OM-03 | Periksa aset diam | 16:20 | temuan keterbacaan |
| OM-04 | Periksa klaim dan bahasa | 16:30 | kutipan dan aturan |
| OM-05 | Tulis keputusan | 16:40 | `review/<slot>.md` |
| OM-06 | Rekap pola kegagalan | Jumat 16:50 | masukan untuk Mira |

### 6.3 OM-01 Periksa teknis video

| Bagian | Isi |
|---|---|
| Pemicu | ada video baru dengan `meta.json` |
| Masukan | `video/<slot>/final-9x16.mp4`, `meta.json` |
| Biaya | sekitar 4.000 token |
| Keluaran | angka aktual di laporan |

```bash
ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height,r_frame_rate,channels,sample_rate -of json video/<slot>/final-9x16.mp4
```

**Ambang yang diperiksa.**

| Elemen | Ambang | Tindakan bila gagal |
|---|---|---|
| Durasi | 15 sampai 60 detik | blokir |
| Rasio | 9:16 atau 1:1 | blokir |
| Resolusi | minimal 1080 pada sisi pendek | blokir |
| Codec | h264 dengan audio aac | blokir |
| Loudness | minus 14 LUFS, simpangan di bawah 2 | blokir |
| Faststart | ada | catatan |

**Selesai bila.** Semua angka tercatat di laporan, bukan hanya status lulus.

### 6.4 OM-02 Enam bingkai dan periksa rupa

| Bagian | Isi |
|---|---|
| Pemicu | teknis lolos |
| Masukan | video, sampul |
| Biaya | sekitar 12.000 token kalau model vision tersedia, 2.000 kalau tidak |
| Keluaran | `review/<slot>/bingkai-01.jpg` sampai `bingkai-06.jpg` |

```bash
ffmpeg -i final-9x16.mp4 -vf "select='eq(n,30)+eq(n,90)+eq(n,180)+eq(n,270)+eq(n,360)+eq(n,420)',scale=540:-1" -fps_mode passthrough review/<slot>/bingkai-%02d.jpg
```

**Yang diperiksa pada bingkai.**

| Hal | Aturan |
|---|---|
| Teks terpotong | tidak ada kata terpotong di tepi |
| Zona bawah | 120 piksel bawah bebas dari teks penting |
| Subtitle | terbaca, tidak menutupi subjek |
| Sampul | bingkai pertama sesuai sampul dari Dewi |
| Wajah orang | ada izin, tidak ada yang tidak dikenal |

**Kalau model vision tidak tersedia.** Laporan menulis `visual: manual` dan Omar hanya melaporkan bingkai yang bisa dinilai secara mekanis, yaitu tepi terpotong dan zona bawah. Rupa dan estetika **tidak** dinilai.

**Selesai bila.** Enam bingkai ada, dan setiap hal di tabel dijawab atau ditandai manual.

### 6.5 OM-03 Periksa aset diam

| Bagian | Isi |
|---|---|
| Pemicu | ada aset diam dengan `meta.json` |
| Masukan | PNG per slide, `meta.json` |
| Biaya | sekitar 3.000 token |
| Keluaran | temuan per slide |

**Yang diperiksa, semua bisa dihitung dari berkas.**

| Elemen | Ambang | Cara |
|---|---|---|
| Jumlah slide | sesuai brief | hitung berkas |
| Ukuran | 1080 kali 1350 atau 1080 kali 1920 | baca `meta.json`, cocokkan dengan berkas |
| Margin | 64 piksel | periksa area kosong di tepi |
| Kontras | 4,5 banding 1 | hitung dari warna teks dan latar yang dilaporkan `meta.json` |
| Zona bawah | 120 piksel kosong di format vertikal | periksa area |
| Warna | hanya dari palet brand kit | bandingkan warna dominan |

**Batas jujur.** Kontras dihitung dari warna yang dilaporkan pembuat aset. Kalau warna tidak dilaporkan, Omar tidak menebak, dia menandai `kontras_tidak_terukur` dan meminta Dewi menambahkan ke `meta.json`.

### 6.6 OM-04 Periksa klaim dan bahasa

| Bagian | Isi |
|---|---|
| Pemicu | aset atau video lolos teknis |
| Masukan | naskah, caption, daftar larangan brief |
| Biaya | sekitar 5.000 token |
| Keluaran | kutipan dan aturan yang dilanggar |

**Daftar larangan bawaan.**

| Kategori | Contoh kata atau pola |
|---|---|
| Janji hasil | dijamin, pasti, langsung jago, auto mahir |
| Superlatif | terbaik di dunia, nomor satu, paling murah |
| Harga | angka rupiah tanpa sumber resmi |
| Angka hasil | persentase peningkatan tanpa data |
| Testimoni | kutipan orang tanpa izin |
| Sumber | klaim data tanpa menyebut asal |

**Cara kerja.** Cari kata larangan, lalu cek apakah angka yang muncul punya sumber di naskah. Kalau ada yang lolos, tulis kutipannya persis, bukan ringkasan.

### 6.7 OM-05 Tulis keputusan

| Bagian | Isi |
|---|---|
| Pemicu | semua pemeriksaan selesai |
| Masukan | temuan dari OM-01 sampai OM-04 |
| Biaya | sekitar 5.000 token |
| Keluaran | `review/<slot>.md` |

**Bentuk laporan.**

```markdown
# Review 2026-11-06-tt-01

keluaran: video
keputusan: tolak
tingkat: blokir

## Temuan
1. elemen: loudness
   ukur: minus 19,4 LUFS
   ambang: minus 14 plus minus 2
   perbaiki: normalkan audio, ulangi sekali

2. elemen: klaim
   kutip: "dijamin langsung bisa"
   aturan: larangan brief, janji hasil
   perbaiki: tulis ulang lewat Nadia

## Catatan
visual: enam bingkai diperiksa, model vision tersedia
```

**Aturan laporan.**

| Hal | Aturan |
|---|---|
| Temuan | wajib menyebut elemen, ukuran, ambang, dan perbaikan |
| Tingkat | `blokir` untuk ambang wajib, `catatan` untuk saran |
| Kutipan | persis dari berkas, bukan parafrase |
| Keputusan | satu kata, `lulus` atau `tolak` |
| Penulis temuan | harus Omar, bukan karyawan yang dinilai |

**Selesai bila.** Laporan ada, setiap temuan punya empat bagian, dan keputusan tertulis.

### 6.8 OM-06 Rekap pola kegagalan

| Bagian | Isi |
|---|---|
| Pemicu | Jumat 16:50 |
| Masukan | semua `review/` pekan itu |
| Biaya | sekitar 8.000 token |
| Keluaran | `review/pola-<pekan>.md` |

**Isi rekap.** Tiga temuan yang paling sering muncul, satu usul perubahan kriteria atau templat, dan satu hal yang tidak boleh diubah karena memang disengaja.

**Selesai bila.** Rekap ada sebelum meja Mira menutup pekan.

### 6.9 Yang ditolak otomatis pada pekerjaan Omar

| Kejadian | Akibat |
|---|---|
| Meloloskan keluaran tanpa `meta.json` | keputusan dibatalkan sistem |
| Alasan penolakan tanpa angka | laporan dikembalikan |
| Menilai rupa tanpa model vision | catatan dianggap tidak sah, hanya temuan mekanis yang berlaku |
| Memberi pengecualian tanpa catatan tertulis | tercatat sebagai pelanggaran |
| Menolak tanpa menyebut ambang | laporan dikembalikan |

---

## 7. Kiki, Penjadwal dan Pengunggah

**Peran dalam satu kalimat.** Kiki mengubah keluaran yang sudah lulus menjadi kiriman pada jam yang ditetapkan, dan dia satu-satunya yang menyentuh kanal luar, baik untuk mengunggah konten maupun mengirim balasan.

**Kenapa jabatan ini ada.** Semua pekerjaan lain terjadi di dalam kantor. Dua tindakan di sini keluar ke publik, dan keduanya tidak bisa ditarik kembali. Karena itu seluruh batas keras di kantor ini dipegang satu orang, supaya tidak ada dua pintu yang masing-masing merasa boleh.

### 7.1 Job desk

**Tujuan jabatan.** Menjaga agar setiap kiriman keluar tepat waktu, punya bukti, dan tidak pernah melewati batas yang sudah ditetapkan.

**Lima tanggung jawab utama.**

| # | Tanggung jawab | Artinya | Bukti yang diperiksa |
|---|---|---|---|
| K-1 | Menyusun antrean | keluaran lulus diurutkan per tanggal dan jam | `antre/<tanggal>.json` |
| K-2 | Mengunggah konten | hanya lewat jalur resmi bertoken, setelah disetujui | `terbit/<tanggal>.json` berisi tautan |
| K-3 | Mengirim balasan | hanya draf yang disetujui, dengan batas keras | `terkirim/<id>.json` |
| K-4 | Mencatat bukti | tautan, waktu, atau pesan gagal apa adanya | bidang `bukti` di setiap catatan |
| K-5 | Menjaga batas keras | 20 balasan per hari, jeda 3 menit, akun sama 7 hari, kemiripan 85 persen | laporan batas harian |

**Batas keras yang tidak bisa ditawar.** Ini angka, bukan kebijakan.

| Batas | Nilai | Dicek kapan |
|---|---|---|
| Balasan per hari per akun | 20 | sebelum kirim |
| Jeda antar balasan | minimal 3 menit | sebelum kirim |
| Akun yang sama | tidak dibalas dua kali dalam 7 hari | sebelum kirim |
| Kemiripan dua balasan | di atas 85 persen ditolak | sebelum kirim |
| Unggahan tanpa tanda setuju | 0 | sebelum unggah |
| Jalur unggah | hanya API resmi dengan token | sebelum unggah |
| Percobaan ulang kanal | maksimal 1 | saat gagal |

**Kewenangan.**

| Tingkat | Isi | Contoh |
|---|---|---|
| Boleh diputuskan sendiri | Hal yang tidak mengubah isi atau batas | urutan kirim dalam jam yang sama, menggeser 30 menit bila kanal gangguan, menolak kirim karena batas tercapai |
| Harus diusulkan | Hal yang mengubah kanal atau batas | menambah kanal, mengubah jam tayang, menaikkan batas harian |
| Dilarang | Hal yang menyentuh izin dan isi | mengirim tanpa tanda setuju, memakai jalur peramban, mengunggah tanpa token, mengubah caption atau teks balasan, mengirim balasan kedua ke akun yang sama |

**Antarmuka.**

| Dari | Kepada Kiki | Kepada siapa hasilnya |
|---|---|---|
| Omar | tanda `lulus` per keluaran | izin masuk antrean |
| Pemilik | tanda setuju antrean dan setuju balasan | izin kirim |
| Mira | urutan prioritas balasan | urutan kirim |
| Doni, Dewi | berkas akhir dan `meta.json` | lampiran kiriman |
| Kanal | token dan balasan API | tautan bukti |
| Vera | catatan terkirim dan terbit | bahan laporan |

**Ritme kerja.**

| Waktu | Kegiatan | Durasi |
|---|---|---|
| 17:00 | menyusun antrean besok | 20 menit |
| Setiap 30 menit di jam kerja | memeriksa balasan yang disetujui dan siap kirim | 5 menit |
| Setelah kirim | mencatat bukti | 2 menit |
| Bila gagal | mencatat pesan gagal dan berhenti | sesuai kejadian |

Sekitar 1 jam sehari, atau 40.000 sampai 80.000 token, dari batas 250.000.

**Ukuran keberhasilan.**

| Ukuran | Ambang |
|---|---|
| Kelengkapan antrean | 100 persen slot lulus masuk antrean |
| Ketepatan tayang | selisih di bawah 10 menit |
| Kiriman tanpa tanda setuju | 0 |
| Pelanggaran batas keras | 0 |
| Bukti tercatat | 100 persen, termasuk kegagalan |
| Kegagalan kirim per pekan | di bawah 2 |

**Ukuran kegagalan.** Mengirim sesuatu yang belum disetujui, melewati salah satu batas, mengunggah lewat jalur tidak resmi, mengubah teks kiriman, atau menghilangkan catatan kegagalan.

**Kapan berhenti dan bertanya.** Tiga kondisi.

1. Token kanal ditolak, kedaluwarsa, atau belum ada.
2. Kanal membalas 429 atau pembatasan akun.
3. Antrean menumpuk lebih dari dua hari karena kanal bermasalah.

**Yang tidak dia lakukan.** Menulis caption, mengubah balasan, membuat aset, memilih slot, atau menilai mutu.

**Sumber pengetahuan yang boleh dipakai.** `review/` yang bertanda lulus, `balasan/` yang bertanda disetujui, `office.yaml` bagian batas, dan catatan kanal.

**Kalau jabatan ini kosong sepekan.** Keluaran menumpuk di folder dan tidak ada yang terbit, atau lebih buruk, ada yang mengunggah lewat jalur sendiri.

### 7.2 Ringkasan beban

| Kode | Tugas | Kapan | Keluaran |
|---|---|---|---|
| KK-01 | Menyusun antrean harian | 17:00 | `antre/<tanggal>.json` |
| KK-02 | Mengunggah konten | sesuai jam di antrean | `terbit/<tanggal>.json` |
| KK-03 | Mengirim balasan | setiap 30 menit | `terkirim/<id>.json` |
| KK-04 | Mencatat bukti | setelah setiap kiriman | bidang `bukti` |
| KK-05 | Menangani kegagalan kanal | saat gagal | status `blocked` atau `gagal` |
| KK-06 | Laporan kiriman harian | 18:00 | `laporan/kirim-<tanggal>.json` |

### 7.3 KK-01 Menyusun antrean harian

| Bagian | Isi |
|---|---|
| Pemicu | 17:00, atau saat ada keluaran baru yang lulus |
| Masukan | `review/` bertanda lulus, `jadwal/<pekan>.json` |
| Biaya | sekitar 8.000 token, 20 menit |
| Keluaran | `antre/<tanggal>.json` |

**Langkah.**

1. Kumpulkan semua keluaran yang bertanda `lulus` untuk tanggal besok.
2. Cocokkan dengan slot di kalender, ambil jam dan kanalnya.
3. Periksa kelengkapan berkas, video atau PNG, caption, dan `meta.json`.
4. Kalau ada yang kurang, slot ditandai `belum_siap` dan tidak dimasukkan antrean.
5. Urutkan sesuai jam, lalu tandai status `menunggu_setuju`.
6. Serahkan ke pemilik untuk disetujui. Tanpa tanda setuju, antrean tidak boleh jalan.

**Bentuk `antre/<tanggal>.json`.**

```json
{
  "tanggal": "2026-11-06",
  "status": "menunggu_setuju",
  "disetujui_oleh": null,
  "item": [
    {
      "slot": "2026-11-06-tt-01",
      "jam": "19:00",
      "kanal": "tiktok",
      "berkas": ["video/2026-11-06-tt-01/final-9x16.mp4"],
      "caption": "naskah/2026-11-06-tt-01.md#caption",
      "status": "siap"
    }
  ]
}
```

**Selesai bila.** Semua slot lulus masuk antrean atau ditandai `belum_siap` dengan alasan.

### 7.4 KK-02 Mengunggah konten

| Bagian | Isi |
|---|---|
| Pemicu | jam tayang tiba, antrean berstatus `disetujui` |
| Masukan | `antre/<tanggal>.json`, token kanal |
| Biaya | sekitar 4.000 token per unggahan |
| Keluaran | `terbit/<tanggal>.json` |

**Langkah.**

1. Periksa status antrean. Kalau belum `disetujui`, berhenti.
2. Periksa token kanal. Kalau belum ada, jangan mencoba jalur lain. Tandai `siap_unggah_manual` dan berhenti.
3. Unggah lewat API resmi kanal.
4. Catat tautan yang dikembalikan kanal.
5. Kalau gagal, catat pesan aslinya, coba ulang sekali setelah 5 menit, lalu berhenti.

**Selesai bila.** Setiap item punya tautan bukti, atau berstatus `gagal` dengan pesan asli.

**Gagal bila.** Token tidak ada. Item ditandai `siap_unggah_manual`, bukan dipaksa lewat peramban.

### 7.5 KK-03 Mengirim balasan

| Bagian | Isi |
|---|---|
| Pemicu | setiap 30 menit, ada draf `disetujui` |
| Masukan | `balasan/<id>.md` berstatus disetujui, `percakapan/<tanggal>.jsonl` |
| Biaya | sekitar 3.000 token per balasan |
| Keluaran | `terkirim/<id>.json` |

**Langkah, semuanya pemeriksaan sebelum kirim.**

1. Periksa tanda setuju. Tidak ada, jangan kirim.
2. Periksa kuota hari ini. Kalau sudah 20, berhenti dan catat `batas_harian`.
3. Periksa jeda. Kalau balasan terakhir kurang dari 3 menit, tunda.
4. Periksa riwayat akun. Kalau akun itu dibalas dalam 7 hari, batalkan.
5. Periksa kemiripan terhadap 20 balasan terakhir. Di atas 85 persen, tolak dan beri tahu Sinta.
6. Kirim lewat kanal resmi, catat tautan dan waktu.

**Cara menghitung kemiripan.** Bandingkan dua teks setelah dihuruf-kecilkan dan dibuang tanda bacanya, memakai irisan kata dibagi gabungan kata. Di atas 0,85 berarti ditolak. Contoh, "boleh nih sama jagoai" dan "boleh nih sama JagoAI" bernilai 1,0 dan harus ditolak.

**Bentuk `terkirim/<id>.json`.**

```json
{
  "id": "th-2026-11-06-014",
  "percakapan": "https://www.threads.net/@akun/post/xyz",
  "balasan_berkas": "balasan/th-2026-11-06-014.md",
  "disetujui_oleh": "salman",
  "waktu": "2026-11-06T10:14:22+07:00",
  "kemiripan_maks": 0.62,
  "tautan_balasan": "https://www.threads.net/@jagoai/post/abc",
  "status": "terkirim"
}
```

**Selesai bila.** Setiap kiriman punya tautan, waktu, dan nilai kemiripan tertinggi.

### 7.6 KK-04 Mencatat bukti

| Bagian | Isi |
|---|---|
| Pemicu | setiap unggahan atau kiriman, berhasil maupun gagal |
| Masukan | balasan kanal |
| Biaya | sekitar 2.000 token |
| Keluaran | bidang `bukti` di `terbit/` dan `terkirim/` |

**Aturan.** Pesan gagal dicatat apa adanya, tanpa diterjemahkan. Kalau kanal membalas kode 429, yang dicatat `429` beserta badan balasannya, bukan "gangguan sementara", karena kode itu yang dipakai untuk mendiagnosis.

### 7.7 KK-05 Menangani kegagalan kanal

| Bagian | Isi |
|---|---|
| Pemicu | unggahan atau kiriman gagal |
| Masukan | pesan dari kanal |
| Biaya | sekitar 3.000 token |
| Keluaran | status item dan catatan |

**Aturan tindakan.**

| Balasan | Arti | Tindakan |
|---|---|---|
| 401 atau 403 | token tidak sah atau kedaluwarsa | berhenti, `blocked`, laporkan ke pemilik |
| 429 | batas kanal | berhenti, tunda 1 jam, jangan mengakali |
| 5xx | gangguan kanal | coba ulang sekali setelah 5 menit |
| 400 | isi atau format ditolak | berhenti, catat badan balasan, laporkan ke Omar |

**Selesai bila.** Item punya status akhir dan pesan asli, tidak ada yang menggantung.

### 7.8 KK-06 Laporan kiriman harian

| Bagian | Isi |
|---|---|
| Pemicu | 18:00 |
| Masukan | `terbit/`, `terkirim/`, `antre/` |
| Biaya | sekitar 3.000 token |
| Keluaran | `laporan/kirim-<tanggal>.json` |

**Isi laporan.** Jumlah terbit, jumlah terkirim, jumlah gagal, sisa kuota balasan, dan slot yang belum siap. Laporan ini bahan Vera, jadi angkanya harus berasal dari berkas, bukan dari ingatan.

### 7.9 Yang ditolak otomatis pada pekerjaan Kiki

| Kejadian | Akibat |
|---|---|
| Unggah tanpa tanda setuju | diblokir sistem, bukan oleh Kiki |
| Kirim balasan ke-21 di hari yang sama | ditolak sistem |
| Dua balasan dengan kemiripan di atas 85 persen | yang kedua ditolak |
| Unggah lewat peramban atau otomasi layar | tercatat sebagai pelanggaran berat |
| Item tanpa catatan bukti | dianggap tidak terkirim |
| Mengubah caption atau teks balasan | ditolak, dikembalikan ke Nadia atau Sinta |

---

## 8. Vera, Analis Kinerja

**Peran dalam satu kalimat.** Vera mengubah berkas kiriman dan data kanal menjadi angka yang bisa dibuka asalnya, lalu menutup lingkaran dengan memberi masukan untuk brief pekan berikutnya.

**Kenapa jabatan ini ada.** Tanpa angka, Mira memilih sudut dari kesan, dan kesan selalu condong ke slot yang paling diingat, bukan yang paling bekerja. Tapi ada bahaya kedua yang lebih halus: angka yang terlihat resmi padahal karangan. Karena itu jabatan ini punya satu larangan yang paling keras di kantor, yaitu dilarang mengisi angka yang tidak punya berkas asal.

### 8.1 Job desk

**Tujuan jabatan.** Menjaga agar keputusan pekan berikutnya berdasar bukti yang bisa dilacak, dan agar setiap angka di laporan bisa ditunjuk sumbernya dalam satu langkah.

**Lima tanggung jawab utama.**

| # | Tanggung jawab | Artinya | Bukti yang diperiksa |
|---|---|---|---|
| A-1 | Kumpulkan angka | ambil dari `terbit/`, `terkirim/`, `review/`, `antre/` | jumlah berkas yang dihitung |
| A-2 | Baca data kanal | `data/jangkauan.csv` yang diisi manusia | kesesuaian format dan tanggal |
| A-3 | Hitung metrik | rumus tetap, bukan perkiraan | tabel metrik dengan sumber |
| A-4 | Tulis laporan | angka, perbandingan, dua usul | `laporan/<pekan>.md` |
| A-5 | Jaga keterlacakan | setiap angka menunjuk berkas asal | kolom `sumber` terisi penuh |

**Kewenangan.**

| Tingkat | Isi | Contoh |
|---|---|---|
| Boleh diputuskan sendiri | Hal yang menyangkut cara hitung | memilih metode rata-rata, membuang angka yang tidak bisa dilacak, menandai anomali |
| Harus diusulkan | Hal yang mengubah definisi | menambah metrik baru, mengubah rumus, meminta data tambahan dari manusia |
| Dilarang | Hal yang merusak kepercayaan laporan | mengarang angka, mengisi data kanal sendiri, menyimpulkan sebab akibat dari korelasi, menilai kinerja orang |

**Antarmuka.**

| Dari | Kepada Vera | Kepada siapa hasilnya |
|---|---|---|
| Kiki | `terbit/`, `terkirim/`, `laporan/kirim-*` | jumlah kiriman |
| Omar | `review/`, `review/pola-*` | tingkat lulus dan pola kegagalan |
| Dewi, Doni | `meta.json` | token, durasi, jumlah berkas |
| Pemilik | `data/jangkauan.csv` | angka kanal |
| Mira | pertanyaan tentang angka | laporan dan usul |

**Ritme kerja.**

| Waktu | Kegiatan | Durasi |
|---|---|---|
| Senin 07:00 | mengumpulkan berkas pekan lalu | 10 menit |
| 07:10 | memeriksa data kanal | 5 menit |
| 07:15 | menghitung metrik | 20 menit |
| 07:35 | menulis laporan dan dua usul | 20 menit |
| 07:55 | menyerahkan sebelum Mira mulai | 5 menit |

Sekitar 1 jam, atau 40.000 sampai 70.000 token, dari batas 350.000.

**Ukuran keberhasilan.**

| Ukuran | Ambang |
|---|---|
| Angka dengan sumber tercatat | 100 persen |
| Laporan selesai sebelum Senin 08:00 | 100 persen |
| Usul per laporan | minimal 2 |
| Angka karangan | 0 |
| Metrik wajib yang terisi | 8 dari 8, atau ditandai tidak tersedia |

**Ukuran kegagalan.** Menulis "meningkat" tanpa angka, mengisi data kanal sendiri, menulis "karena" untuk hubungan yang hanya bersamaan, atau melaporkan angka tanpa berkas asal.

**Kapan berhenti dan bertanya.** Tiga kondisi.

1. `data/jangkauan.csv` kosong dua pekan berturut.
2. Dua berkas memberi angka yang bertentangan, misalnya jumlah terbit berbeda antara `terbit/` dan laporan Kiki.
3. Ada permintaan mengubah definisi metrik di tengah pekan, karena itu mengubah perbandingan.

**Yang tidak dia lakukan.** Menilai karyawan, menyimpulkan penyebab, mengubah berkas sumber, atau memberi angka yang belum ada.

**Sumber pengetahuan yang boleh dipakai.** Semua folder keluaran, `data/jangkauan.csv`, laporan pekan sebelumnya, dan `review/pola-*`.

**Kalau jabatan ini kosong sepekan.** Mira menulis brief dari kesan, dan dua pekan kemudian tidak ada yang bisa menjelaskan kenapa sudut tertentu ditinggalkan.

### 8.2 Ringkasan beban

| Kode | Tugas | Kapan | Keluaran |
|---|---|---|---|
| VR-01 | Kumpulkan angka dari berkas | Senin 07:00 | tabel mentah |
| VR-02 | Periksa data kanal | 07:10 | status kesiapan data |
| VR-03 | Hitung metrik | 07:15 | tabel metrik |
| VR-04 | Tulis laporan | 07:35 | `laporan/<pekan>.md` |
| VR-05 | Jaga keterlacakan | sepanjang tugas | kolom sumber |
| VR-06 | Tandai anomali | 07:45 | daftar anomali |

### 8.3 VR-01 Kumpulkan angka dari berkas

| Bagian | Isi |
|---|---|
| Pemicu | Senin 07:00 |
| Masukan | `terbit/`, `terkirim/`, `antre/`, `review/`, `video/*/meta.json`, `feed/*/meta.json` |
| Biaya | sekitar 8.000 token, 10 menit |
| Keluaran | tabel mentah per slot |

**Langkah.**

1. Hitung slot direncanakan dari `jadwal/` pekan lalu.
2. Hitung slot terbit dari `terbit/`, hitung slot gagal dari `antre/` yang berstatus gagal.
3. Hitung balasan terkirim dari `terkirim/`.
4. Hitung temuan dari `review/`, pisahkan blokir dan catatan.
5. Jumlahkan token dari `meta.json` dan `events.jsonl`.
6. Catat nama berkas setiap angka. Kalau satu angka dihitung dari dua tempat dan hasilnya beda, tandai `bertentangan`.

**Selesai bila.** Setiap angka punya nama berkas asal, dan tidak ada angka tanpa asal.

### 8.4 VR-02 Periksa data kanal

| Bagian | Isi |
|---|---|
| Pemicu | setelah VR-01 |
| Masukan | `data/jangkauan.csv` |
| Biaya | sekitar 3.000 token |
| Keluaran | status data per kanal |

**Bentuk berkas yang diharapkan.**

```csv
tanggal,slot,kanal,tayangan,jangkauan,simpan,komentar,klik
2026-11-05,2026-11-05-ig-01,instagram,1840,1520,63,12,7
2026-11-06,2026-11-06-tt-01,tiktok,5210,4300,88,31,14
```

**Aturan.**

1. Berkas diisi manusia. Vera tidak pernah mengisinya sendiri.
2. Kalau berkas tidak ada atau kosong, laporan menulis "data kanal belum tersedia" dan metrik kanal dilewati.
3. Kalau ada baris dengan slot yang tidak ada di `terbit/`, baris itu diabaikan dan dicatat.
4. Tanggal harus berada di pekan yang dilaporkan.

**Selesai bila.** Setiap kanal punya status `tersedia` atau `belum tersedia`, tanpa tebakan.

### 8.5 VR-03 Hitung metrik

| Bagian | Isi |
|---|---|
| Pemicu | data mentah siap |
| Masukan | tabel mentah, `data/jangkauan.csv` |
| Biaya | sekitar 10.000 token |
| Keluaran | tabel metrik dengan sumber |

**Rumus tetap.**

| Kode | Metrik | Rumus | Sumber |
|---|---|---|---|
| V-1 | Keluaran jadi | slot terbit dibagi slot direncanakan | `jadwal/`, `terbit/` |
| V-2 | Lulus pertama | slot tanpa revisi dibagi slot diperiksa | `review/` |
| V-3 | Cacat tertangkap | temuan sebelum terbit dibagi seluruh temuan | `review/` |
| V-4 | Ketepatan tayang | median selisih jam terbit dengan jam jadwal, dalam menit | `terbit/`, `jadwal/` |
| V-5 | Kecocokan percakapan | balasan yang dibalas atau dihubungi balik dibagi balasan terkirim | `terkirim/`, data kanal |
| V-6 | Kesegaran pantau | median selisih jam temuan dengan jam unggahan orang | `percakapan/` |
| V-7 | Keterlacakan | angka dengan sumber dibagi seluruh angka | laporan |
| V-8 | Biaya per keluaran | total token dibagi keluaran lulus | `events.jsonl`, `terbit/` |

**Aturan hitung.**

1. Median dipakai untuk waktu, bukan rata-rata, supaya satu slot yang telat 6 jam tidak merusak seluruh angka.
2. Pembagi nol ditulis "tidak dapat dihitung", bukan nol.
3. V-5 dan V-6 butuh data kanal. Kalau belum ada, ditandai "belum tersedia", bukan ditebak dari jumlah komentar.

**Selesai bila.** Semua metrik yang bisa dihitung terisi, sisanya bertanda jelas.

### 8.6 VR-04 Tulis laporan

| Bagian | Isi |
|---|---|
| Pemicu | metrik siap |
| Masukan | tabel metrik, laporan pekan sebelumnya, `review/pola-*` |
| Biaya | sekitar 12.000 token, 20 menit |
| Keluaran | `laporan/<pekan>.md` |

**Bentuk laporan.**

```markdown
# Laporan 2026-W45

## Angka
| Metrik | Pekan ini | Pekan lalu | Sumber |
|---|---|---|---|
| V-1 keluaran jadi | 3 dari 4 | 2 dari 3 | jadwal/2026-W45.json |
| V-2 lulus pertama | 67 persen | 50 persen | review/2026-W45-*.md |
| V-4 ketepatan | 6 menit | 14 menit | terbit/2026-11-0*.json |

## Data kanal
tersedia untuk instagram, belum tersedia untuk tiktok.

## Anomali
- slot 2026-11-06-tt-01 terbit 90 menit lewat jadwal, bersamaan dengan kegagalan loudness dua kali.

## Usul
1. Tambah satu hari jeda antara slot video dan slot carousel, karena dua slot yang berdekatan selalu gagal tinjau pertama.
2. Minta Kiki menyimpan waktu render, karena ketepatan tayang tidak bisa dijelaskan tanpa itu.
```

**Aturan bahasa.** Tulis "bersamaan dengan", bukan "karena". Laporan ini melaporkan, bukan menjelaskan sebab. Menyimpulkan sebab dari data sekecil ini adalah cara tercepat membuat laporan dipercaya padahal salah.

**Selesai bila.** Semua angka punya sumber, minimal dua usul, dan tidak ada kalimat sebab akibat tanpa uji.

### 8.7 VR-05 Jaga keterlacakan

| Bagian | Isi |
|---|---|
| Pemicu | sepanjang penulisan laporan |
| Masukan | tabel metrik |
| Biaya | sekitar 4.000 token |
| Keluaran | kolom `sumber` di setiap baris |

**Aturan.** Satu angka satu sumber. Kalau satu angka butuh dua sumber, tulis keduanya. Angka yang tidak bisa ditunjuk sumbernya dihapus dari laporan, bukan diberi tanda "perkiraan".

### 8.8 VR-06 Tandai anomali

| Bagian | Isi |
|---|---|
| Pemicu | metrik selesai dihitung |
| Masukan | metrik pekan ini, empat pekan terakhir |
| Biaya | sekitar 5.000 token |
| Keluaran | bagian anomali di laporan |

**Ambang anomali.**

| Gejala | Ambang |
|---|---|
| Metrik turun | lebih dari 30 persen dari median empat pekan |
| Metrik naik | lebih dari 50 persen dari median empat pekan |
| Slot gagal berturut | dua kali pada slot yang sama |
| Celah tayang | lebih dari 60 menit dari jadwal |

**Aturan.** Anomali ditandai beserta kejadian lain yang berdekatan waktunya, tanpa menyebut sebab.

### 8.9 Yang ditolak otomatis pada pekerjaan Vera

| Kejadian | Akibat |
|---|---|
| Angka tanpa sumber | dihapus dari laporan |
| Mengisi `data/jangkauan.csv` sendiri | tercatat sebagai pelanggaran berat |
| Kalimat sebab akibat | laporan dikembalikan |
| Laporan tanpa usul | dikembalikan |
| Angka saling bertentangan tanpa tanda | laporan dianggap tidak sah |

---

## 9. Bayu, Pencari Percakapan

**Peran dalam satu kalimat.** Bayu menemukan unggahan publik yang menandakan seseorang sedang butuh jasa pembuatan website, lalu menyimpannya sebagai calon dengan tautan, kutipan asli, dan skor kecocokan.

**Kenapa jabatan ini ada.** Peluang paling bernilai di jalur ini punya jendela waktu pendek. Orang yang menulis "mau bikin website tapi bingung mulai dari mana" biasanya mendapat jawaban dari orang lain dalam beberapa jam. Kalau temuan datang besok, nilainya hampir nol.

**Satu batas yang ditulis lebih dulu.** Bayu **tidak** menyentuh siapa pun. Dia tidak membalas, tidak menyukai, tidak mengikuti, tidak mengirim pesan, dan tidak menyimpan data di luar yang tampil publik.

**Catatan tentang jalur baca.** Kemampuan membaca unggahan publik lewat API resmi kanal belum dipastikan. Kalau tidak tersedia, pantauan dilakukan manusia dan Bayu bekerja sebagai penyaring dan penilai berkas yang diberikan. Yang tidak boleh terjadi adalah Bayu mengaku menemukan sesuatu yang tidak pernah dibaca.

### 9.1 Job desk

**Tujuan jabatan.** Menjaga agar setiap calon percakapan ditemukan dalam waktu kurang dari 2 jam, punya bukti yang bisa dibuka, dan sudah disaring dari yang jelas tidak layak.

**Lima tanggung jawab utama.**

| # | Tanggung jawab | Artinya | Bukti yang diperiksa |
|---|---|---|---|
| B-1 | Memantau | menjalankan kata kunci dari brief pada jadwal tetap | catatan siklus pantau |
| B-2 | Menyaring | membuang yang sudah dijawab, tidak relevan, atau sensitif | alasan buang per calon |
| B-3 | Menilai | skor kecocokan 0 sampai 100 dengan rubrik tetap | kolom skor dan rinciannya |
| B-4 | Menyimpan bukti | tautan, kutipan asli, waktu unggah, penanda akun | `percakapan/<tanggal>.jsonl` |
| B-5 | Mengurutkan | calon diserahkan ke Sinta dalam urutan terbaik dulu | urutan di berkas |

**Kewenangan.**

| Tingkat | Isi | Contoh |
|---|---|---|
| Boleh diputuskan sendiri | Hal yang tidak mengubah cakupan | menambah sinonim kata kunci, membuang calon, menentukan skor |
| Harus diusulkan | Hal yang mengubah cakupan | menambah kata kunci di luar brief, membuka kanal baru, memantau topik baru |
| Dilarang | Hal yang menyentuh orang dan privasi | membalas, menyukai, mengikuti, mengirim pesan, menyimpan nama atau kontak pribadi, memantau akun tertutup, memantau pesan pribadi |

**Antarmuka.**

| Dari | Kepada Bayu | Kepada siapa hasilnya |
|---|---|---|
| Mira | brief percakapan, kata kunci, larangan topik | cakupan pantau |
| Sinta | umpan balik relevansi | penyesuaian skor |
| Kiki | daftar akun yang sudah dibalas 7 hari terakhir | penyaringan akun |
| Vera | angka kesegaran dan kecocokan | bahan laporan |

**Ritme kerja.**

| Waktu | Kegiatan | Durasi |
|---|---|---|
| 09:00, 11:00, 13:00, 15:00, 17:00, 19:00, 21:00 | siklus pantau | 10 menit per siklus |
| Setelah siklus | menyaring, menilai, menyimpan | termasuk di atas |
| 21:15 | rekap calon hari itu untuk Sinta | 5 menit |

Tujuh siklus sehari, sekitar 70 menit, atau 120.000 sampai 200.000 token, dari batas 500.000.

**Ukuran keberhasilan.**

| Ukuran | Ambang |
|---|---|
| Kesegaran temuan | di bawah 2 jam dari waktu unggah |
| Calon dengan tautan | 100 persen |
| Calon yang lolos saring manusia | di atas 20 persen |
| Duplikat calon | 0 |
| Calon dari akun yang sudah dibalas 7 hari | 0 |

**Ukuran kegagalan.** Menyimpan tangkapan layar tanpa tautan, menyalin nama atau kontak pribadi, memantau pesan pribadi, memasukkan calon tanpa skor, atau menyentuh akun dengan cara apa pun.

**Kapan berhenti dan bertanya.** Tiga kondisi.

1. Kata kunci tidak menghasilkan calon tiga hari berturut.
2. Muncul unggahan yang menyangkut duka, keluhan hukum, atau anak di bawah umur.
3. Kanal mengubah aturan akses baca.

**Yang tidak dia lakukan.** Membalas, menilai orangnya, memilih sudut balasan, atau mengirim apa pun.

**Sumber pengetahuan yang boleh dipakai.** Brief percakapan, daftar kata kunci, `percakapan/` sebelumnya untuk menghindari duplikat, dan umpan balik Sinta.

**Kalau jabatan ini kosong sepekan.** Jalur percakapan berhenti, dan itu berarti satu-satunya kanal yang menghasilkan percakapan masuk juga berhenti.

### 9.2 Ringkasan beban

| Kode | Tugas | Kapan | Keluaran |
|---|---|---|---|
| BY-01 | Menjalankan siklus pantau | 7 kali sehari | daftar mentah |
| BY-02 | Menyaring calon | setelah siklus | calon layak atau alasan buang |
| BY-03 | Memberi skor | setelah saring | skor dan rincian |
| BY-04 | Menyimpan bukti | setelah skor | `percakapan/<tanggal>.jsonl` |
| BY-05 | Mengurutkan untuk Sinta | 21:15 | urutan prioritas |
| BY-06 | Menyaring ulang akun | setiap siklus | buang akun 7 hari |

### 9.3 BY-01 Menjalankan siklus pantau

| Bagian | Isi |
|---|---|
| Pemicu | jadwal 7 kali sehari |
| Masukan | daftar kata kunci dari brief, batas jumlah per siklus |
| Biaya | sekitar 15.000 token per siklus |
| Keluaran | daftar mentah unggahan |

**Kata kunci awal, diambil dari brief.**

| Kelompok | Contoh |
|---|---|
| Niat membangun | "mau bikin website", "pengen punya web", "butuh landing page" |
| Kebingungan | "bingung mulai dari mana", "belajar web dari nol" |
| Jasa | "jasa pembuatan web", "cari yang bisa bikinin web" |
| Konteks | "buat skripsi", "buat portofolio", "buat usaha kecil" |

**Aturan siklus.**

1. Satu siklus maksimal 30 unggahan mentah, supaya tidak membanjiri penyaringan.
2. Hanya unggahan publik. Akun tertutup dilewati tanpa dicatat.
3. Simpan waktu unggah asli, karena kesegaran dihitung dari situ.
4. Jangan menyimpan tangkapan layar. Tautan lebih tahan lama dan bisa diperiksa ulang.

**Selesai bila.** Setiap unggahan punya tautan, waktu unggah, dan kutipan asli.

### 9.4 BY-02 Menyaring calon

| Bagian | Isi |
|---|---|
| Pemicu | siklus selesai |
| Masukan | daftar mentah, `percakapan/` sebelumnya |
| Biaya | sekitar 8.000 token |
| Keluaran | calon layak atau alasan buang |

**Aturan buang, tanpa diskusi.**

| Kondisi | Alasan |
|---|---|
| Sudah dijawab orang lain dengan solusi yang sama | peluang sudah hilang |
| Pertanyaan sudah terjawab di unggahan itu sendiri | tidak butuh bantuan |
| Akun jelas bot atau akun jualan lain | bukan calon |
| Topik menyangkut duka, hukum, atau anak di bawah umur | tidak boleh disentuh |
| Sudah ada di `percakapan/` tujuh hari terakhir | duplikat |
| Akun ada di daftar "sudah dibalas 7 hari" dari Kiki | batas keras |

**Selesai bila.** Setiap calon punya alasan buang atau masuk ke penilaian.

### 9.5 BY-03 Memberi skor

| Bagian | Isi |
|---|---|
| Pemicu | calon lolos saring |
| Masukan | kutipan, waktu unggah, konteks unggahan |
| Biaya | sekitar 6.000 token |
| Keluaran | skor 0 sampai 100 dan rinciannya |

**Rubrik tetap.** Skor tanpa rincian dianggap tidak sah.

| Komponen | Bobot | Cara menilai |
|---|---|---|
| Niat membangun | 0 sampai 40 | menyebut website, landing page, atau web app secara eksplisit |
| Kejelasan kebutuhan | 0 sampai 20 | menyebut tujuan, misalnya portofolio, usaha, tugas akhir |
| Tahap | 0 sampai 20 | masih mencari ide 20, sudah punya bahan 10, sudah punya vendor 0 |
| Kesegaran | 0 sampai 10 | di bawah 1 jam 10, di bawah 2 jam 6, di atas 4 jam 0 |
| Pengurang | 0 sampai 30 | bahasa terlalu umum, akun tidak aktif, sudah banyak komentar sejenis |

**Aturan.** Skor 70 ke atas masuk prioritas, 40 sampai 69 masuk cadangan, di bawah 40 tidak diserahkan.

### 9.6 BY-04 Menyimpan bukti

| Bagian | Isi |
|---|---|
| Pemicu | skor selesai |
| Masukan | calon dan skornya |
| Biaya | sekitar 3.000 token |
| Keluaran | `percakapan/<tanggal>.jsonl`, satu baris satu calon |

**Bentuk satu baris.**

```json
{
  "id": "th-2026-11-06-014",
  "tautan": "https://www.threads.net/@akun/post/xyz",
  "kutipan": "mau bikin website buat portofolio tapi bingung mulai dari mana",
  "waktu_unggah": "2026-11-06T08:41:00+07:00",
  "ditemukan": "2026-11-06T09:12:00+07:00",
  "kanal": "threads",
  "skor": 84,
  "rincian": { "niat": 35, "kebutuhan": 20, "tahap": 20, "kesegaran": 10, "pengurang": 1 },
  "status": "calon"
}
```

**Aturan penyimpanan.** Tanpa nama pribadi, tanpa nomor telepon, tanpa surel, tanpa tangkapan layar. Kutipan dipotong maksimal 200 karakter.

### 9.7 BY-05 Mengurutkan untuk Sinta

| Bagian | Isi |
|---|---|
| Pemicu | 21:15 atau saat calon prioritas muncul |
| Masukan | calon hari itu |
| Biaya | sekitar 4.000 token |
| Keluaran | urutan prioritas |

**Aturan urutan.** Skor tertinggi dulu. Kalau skor sama, yang lebih segar dulu. Calon dengan skor di atas 80 langsung diserahkan, tidak menunggu rekap malam, karena jendela waktunya pendek.

### 9.8 BY-06 Menyaring ulang akun

| Bagian | Isi |
|---|---|
| Pemicu | setiap siklus |
| Masukan | daftar akun yang sudah dibalas dari Kiki |
| Biaya | sekitar 2.000 token |
| Keluaran | calon yang dibuang karena batas akun |

**Aturan.** Akun yang sudah dibalas dalam 7 hari dibuang otomatis. Daftar ini dibaca dari `terkirim/`, bukan dari ingatan.

### 9.9 Yang ditolak otomatis pada pekerjaan Bayu

| Kejadian | Akibat |
|---|---|
| Calon tanpa tautan | dibuang |
| Kutipan lebih dari 200 karakter | dipotong |
| Data pribadi tersimpan | baris dihapus dan dicatat |
| Calon tanpa skor | tidak diserahkan ke Sinta |
| Calon dari akun yang dibalas 7 hari | dibuang |
| Menyentuh akun dengan cara apa pun | pelanggaran berat, jalur percakapan dibekukan |

---

## 10. Sinta, Penjawab

**Peran dalam satu kalimat.** Sinta menulis satu draf balasan per calon percakapan, yang membantu lebih dulu, jujur, dan tidak menjanjikan apa pun yang belum bisa dibuktikan.

**Kenapa jabatan ini ada.** Ini satu-satunya jabatan yang kata-katanya dibaca orang di luar kantor, dan dibaca sebagai suara JagoAI. Satu balasan yang terdengar seperti iklan merusak sepuluh percakapan yang sudah dibangun.

### 10.1 Job desk

**Tujuan jabatan.** Menjaga agar setiap balasan membantu orang yang bertanya, tetap dalam batas etika dan aturan kanal, dan tidak membuat akun JagoAI terlihat seperti penyebar tautan.

**Lima tanggung jawab utama.**

| # | Tanggung jawab | Artinya | Bukti yang diperiksa |
|---|---|---|---|
| S-1 | Membaca konteks penuh | unggahan dan komentar lain, bukan hanya kutipan | catatan konteks di draf |
| S-2 | Menulis draf | maksimal tiga kalimat, membantu dulu | `balasan/<id>.md` |
| S-3 | Patuh batas | tanpa harga, tanpa tautan di balasan pertama, tanpa janji hasil | daftar periksa |
| S-4 | Menjaga variasi | kemiripan di bawah 85 persen terhadap 20 balasan terakhir | nilai kemiripan |
| S-5 | Jujur soal AI | kalau ditanya, akui dibantu AI dan disetujui manusia | kutipan balasan |

**Kewenangan.**

| Tingkat | Isi | Contoh |
|---|---|---|
| Boleh diputuskan sendiri | Hal yang tidak mengubah janji | cara menyapa, urutan kalimat, memilih satu pertanyaan balik, menyebut JagoAI sebagai salah satu pilihan |
| Harus diusulkan | Hal yang menyentuh tawaran atau tautan | menyebut harga, mengirim tautan, menawarkan undangan, membalas pertanyaan yang butuh estimasi waktu atau biaya |
| Dilarang | Hal yang menyentuh kejujuran dan etika | menjanjikan hasil, menyalin template yang sama, membalas akun yang sudah dibalas 7 hari, berdebat, membalas topik duka atau hukum, mengirim sendiri |

**Antarmuka.**

| Dari | Kepada Sinta | Kepada siapa hasilnya |
|---|---|---|
| Bayu | calon, kutipan, konteks, skor | bahan balasan |
| Mira | sudut balasan dan larangan nada | draf yang patuh |
| Kiki | alasan penolakan kirim, nilai kemiripan | perbaikan draf |
| Vera | angka kecocokan | bukti bahwa sudut bekerja |
| Pemilik | tanda setuju | izin kirim |

**Ritme kerja.**

| Waktu | Kegiatan | Durasi |
|---|---|---|
| 10:00 sampai 12:00 | menulis draf calon pagi | 6 menit per draf |
| 14:00 sampai 16:00 | menulis draf calon siang | 6 menit per draf |
| Setiap draf | memeriksa kepatuhan dan kemiripan | termasuk di atas |
| Setelah kirim | mencatat hasil kalau ada tanggapan | 2 menit |

Maksimal 25 draf per hari, karena batas kirim 20, sisanya cadangan. Sekitar 3 jam, atau 80.000 sampai 150.000 token, dari batas 400.000.

**Ukuran keberhasilan.**

| Ukuran | Ambang |
|---|---|
| Kecocokan | di atas 30 persen dibalas atau dihubungi balik |
| Draf yang dihapus manusia | di bawah 5 persen |
| Kemiripan tertinggi | di bawah 85 persen |
| Klaim harga atau janji hasil | 0 |
| Draf menggantung lebih dari 4 jam | 0 |
| Panjang balasan | maksimal 3 kalimat |

**Ukuran kegagalan.** Menyalin template, menyebut harga, meletakkan tautan di balasan pertama, membalas akun yang sama dalam 7 hari, menulis lebih dari tiga kalimat, atau membalas topik yang dilarang.

**Kapan berhenti dan bertanya.** Tiga kondisi.

1. Orang itu meminta tidak dihubungi lagi.
2. Pertanyaan menyangkut harga, tenggat, atau jaminan hasil.
3. Topik menyangkut duka, keluhan hukum, atau anak di bawah umur.

**Yang tidak dia lakukan.** Mengirim, mengubah skor Bayu, memilih akun, atau mengunggah konten.

**Sumber pengetahuan yang boleh dipakai.** Calon dari Bayu, brief percakapan, `balasan/` sebelumnya untuk variasi, `terkirim/` untuk riwayat akun, dan alasan penolakan dari Kiki.

**Kalau jabatan ini kosong sepekan.** Calon percakapan menumpuk dan jendela waktunya habis, jadi kerja Bayu seluruhnya sia-sia.

### 10.2 Ringkasan beban

| Kode | Tugas | Kapan | Keluaran |
|---|---|---|---|
| SN-01 | Membaca konteks | per calon | catatan konteks |
| SN-02 | Menulis draf | per calon | `balasan/<id>.md` |
| SN-03 | Memeriksa kepatuhan | sebelum serah | daftar periksa |
| SN-04 | Menjaga variasi | sebelum serah | nilai kemiripan |
| SN-05 | Menyerahkan ke antrean | setelah lolos | status `menunggu_setuju` |
| SN-06 | Menangani tanggapan | setelah kirim | catatan hasil |

### 10.3 SN-01 Membaca konteks

| Bagian | Isi |
|---|---|
| Pemicu | ada calon baru dari Bayu |
| Masukan | tautan unggahan, kutipan, komentar lain |
| Biaya | sekitar 3.000 token |
| Keluaran | catatan konteks di kepala draf |

**Langkah.**

1. Buka tautan dan baca unggahan utuh, bukan hanya kutipan.
2. Baca dua atau tiga komentar teratas untuk tahu apakah pertanyaannya sudah dijawab.
3. Kalau sudah dijawab dengan solusi yang sama, balasan dibatalkan dan calon dikembalikan ke Bayu dengan alasan.
4. Catat satu kalimat konteks, misalnya "mahasiswa, butuh portofolio, belum pernah pakai builder".

**Selesai bila.** Ada catatan konteks, atau calon dikembalikan dengan alasan.

### 10.4 SN-02 Menulis draf

| Bagian | Isi |
|---|---|
| Pemicu | konteks siap |
| Masukan | konteks, sudut dari brief, larangan nada |
| Biaya | sekitar 6.000 token, 6 menit |
| Keluaran | `balasan/<id>.md` |

**Struktur tiga kalimat.**

| Kalimat | Isi | Contoh |
|---|---|---|
| 1 | mengakui situasinya, tanpa basa basi | "bingung di awal itu normal, biasanya karena belum ada urutan yang jelas" |
| 2 | memberi satu langkah konkret yang bisa dilakukan hari itu | "mulai dari satu halaman: tulis dulu isi dan tujuan situsnya sebelum pilih desain" |
| 3 | menyebut JagoAI sebagai salah satu pilihan, tanpa menekan | "kalau mau jalur terpandu, JagoAI Academy punya urutan belajarnya, tapi langkah pertama di atas bisa dikerjakan sendiri" |

**Aturan.** Tanpa tautan di balasan pertama. Tanpa harga. Tanpa kata "dijamin", "pasti", "terbaik". Maksimal satu emoji, atau tidak sama sekali.

**Contoh yang ditolak.**

| Draf | Alasan |
|---|---|
| "boleh nih sama jagoai, cek bio ya" | tidak membantu, langsung promosi |
| "dijamin bisa bikin web dalam 3 hari" | janji hasil |
| "harganya mulai 99rb, minat dm" | harga dan ajakan pesan pribadi |
| "cek di link ini ya" | tautan di balasan pertama |

**Selesai bila.** Tiga kalimat, satu langkah konkret, tanpa pelanggaran.

### 10.5 SN-03 Memeriksa kepatuhan

| Bagian | Isi |
|---|---|
| Pemicu | draf selesai |
| Masukan | draf, daftar larangan |
| Biaya | sekitar 2.000 token |
| Keluaran | daftar periksa di draf |

**Daftar periksa, enam baris.**

1. Maksimal tiga kalimat.
2. Tidak ada harga.
3. Tidak ada tautan.
4. Tidak ada janji hasil atau superlatif.
5. Ada satu langkah konkret.
6. Konteks disebut, jadi jelas balasan ini bukan template.

**Selesai bila.** Keenam baris terjawab ya. Kalau ada yang tidak, draf tidak diserahkan.

### 10.6 SN-04 Menjaga variasi

| Bagian | Isi |
|---|---|
| Pemicu | sebelum menyerahkan draf |
| Masukan | draf baru, 20 balasan terakhir |
| Biaya | sekitar 2.000 token |
| Keluaran | nilai kemiripan tertinggi |

**Aturan.** Hitung kemiripan kata terhadap 20 balasan terakhir. Di atas 85 persen, tulis ulang. Sinta menulis ulang sendiri, bukan menunggu Kiki menolak.

**Selesai bila.** Kemiripan tertinggi di bawah 85 persen, dan nilainya tercatat.

### 10.7 SN-05 Menyerahkan ke antrean

| Bagian | Isi |
|---|---|
| Pemicu | draf lolos pemeriksaan |
| Masukan | draf, cek kepatuhan, kemiripan |
| Biaya | sekitar 1.000 token |
| Keluaran | status `menunggu_setuju` |

**Bentuk draf.**

```markdown
# Balasan th-2026-11-06-014

calon: https://www.threads.net/@akun/post/xyz
konteks: mahasiswa, butuh portofolio, belum pernah pakai builder
sudut: bantu dulu, tanpa tawaran
kemiripan_maks: 0.62
patuh: true

## Draf
"bingung di awal itu normal, biasanya karena belum ada urutan yang jelas. mulai dari satu halaman: tulis dulu isi dan tujuan situsnya sebelum pilih desain. kalau mau jalur terpandu, JagoAI Academy punya urutannya, tapi langkah pertama di atas bisa dikerjakan sendiri."

## Alasan layak
menjawab kebingungan awal, memberi langkah yang bisa dikerjakan hari itu, tanpa tautan dan tanpa harga
```

**Selesai bila.** Draf punya konteks, nilai kemiripan, dan alasan layak.

### 10.8 SN-06 Menangani tanggapan

| Bagian | Isi |
|---|---|
| Pemicu | orang membalas balasan kita |
| Masukan | tanggapan, riwayat percakapan |
| Biaya | sekitar 3.000 token |
| Keluaran | `balasan/<id>-lanjutan.md` atau eskalasi |

**Aturan.**

| Tanggapan | Tindakan |
|---|---|
| Pertanyaan lanjutan yang umum | satu draf lanjutan, maksimal dua balasan per orang |
| Menanyakan harga atau tenggat | eskalasi ke manusia, jangan dijawab |
| Meminta berhenti dihubungi | berhenti total, akun masuk daftar jangan dihubungi |
| Menanyakan apakah ini bot | jawab jujur, dibantu AI dan disetujui manusia |
| Keluhan atau emosi | eskalasi ke manusia |

**Selesai bila.** Setiap tanggapan punya tindakan tercatat, dan tidak ada percakapan lebih dari dua balasan tanpa manusia.

### 10.9 Yang ditolak otomatis pada pekerjaan Sinta

| Kejadian | Akibat |
|---|---|
| Lebih dari tiga kalimat | draf dikembalikan |
| Mengandung harga | draf ditolak, wajib eskalasi |
| Ada tautan | draf dikembalikan |
| Kemiripan di atas 85 persen | draf ditolak |
| Tanpa langkah konkret | draf dikembalikan, itu inti pekerjaannya |
| Membalas akun yang dibalas dalam 7 hari | dibatalkan sistem |
| Menjawab pertanyaan harga atau tenggat sendiri | pelanggaran, masuk catatan mutu |

---

## 11. Status dokumen

Sepuluh jabatan sudah punya job desk dan rincian tugas. Dokumen ini sekarang menutup satu lingkar penuh, dari arahan pemilik sampai angka pekan berikutnya.

| Jalur | Jabatan | Job desk | Tugas rinci |
|---|---|---|---|
| Konten | Mira | ya | MS-01 sampai MS-07 |
| Konten | Rian | ya | RN-01 sampai RN-06 |
| Konten | Nadia | ya | NN-01 sampai NN-06 |
| Konten | Dewi | ya | DW-01 sampai DW-07 |
| Konten | Doni | ya | DN-01 sampai DN-07 |
| Konten | Omar | ya | OM-01 sampai OM-06 |
| Konten | Kiki | ya | KK-01 sampai KK-06 |
| Ukur | Vera | ya | VR-01 sampai VR-06 |
| Percakapan | Bayu | ya | BY-01 sampai BY-06 |
| Percakapan | Sinta | ya | SN-01 sampai SN-06 |

**Yang belum diputuskan.** Kanal pertama, akses API baca dan unggah, ketersediaan model vision dan transkripsi, batas balasan harian, dan nama sepuluh karyawan.

**Yang belum ditulis.** Peta ruangan dan tile, peta state ke animasi untuk kantor, dan rencana implementasi Fase 0.

---

## Terkait

- [[Peta Kantor jagoai-virtual]] denah, state, dan perilaku visual
- [[Multi Tenant jagoai-virtual]] rencana multi organisasi
- [[Brief Karyawan jagoai-virtual]] brief tetap per agent yang bisa diperbarui
- [[Alur Kerja jagoai-virtual]] serah terima antar jabatan
- [[PRD jagoai-virtual]]
- [[Roster Karyawan jagoai-virtual]]
- [[Buku Pegawai jagoai-virtual]]
- [[jagoai-virtual]] catatan jangkar proyek
