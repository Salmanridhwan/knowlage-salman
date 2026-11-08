---
project: jagoai-virtual
tipe: panduan
status: draf
tanggal: 2026-11-02
---

# PRD jagoai-virtual

**Nama kerja:** jagoai-virtual (kode repo `jagoai-virtual`)
**Gerbang model:** `https://9router.jagoai.dev/v1`, satu-satunya sumber model
**Versi dokumen:** 0.4, dipersempit ke tim sosial media JagoAI
**Tanggal:** 2 November 2026
**Pemilik:** Salman Ridhwan Qomarudin
**Status:** Menunggu keputusan pada bagian 13

---

## 1. Ringkasan eksekutif

Kantor adalah aplikasi lokal yang menjalankan tim sosial media JagoAI berisi agent AI, lalu menampilkan kerja mereka sebagai kantor pixel-art 2D yang bisa dilihat, diperiksa, dan diputar ulang.

Tim ini bekerja di dua jalur yang berjalan bersamaan. **Jalur konten** terjadwal, yaitu brief, jadwal, naskah, sunting video, tinjau, antre, unggah, ukur. **Jalur percakapan** reaktif, yaitu memantau Threads, menyaring orang yang sedang mencari jasa pembuatan website, menyusun balasan, meminta persetujuan, lalu mengirim dengan batas harian.

Semua model lewat satu gerbang sendiri, `https://9router.jagoai.dev/v1`. Semua keluaran berupa berkas yang bisa dibuka, termasuk berkas video hasil `ffmpeg` yang sudah terpasang di mesin ini versi 8.1.1.

Yang membuat kantor ini bisa dipercaya, setiap balasan bisa dibuka sampai tautan percakapan aslinya, setiap video punya hasil periksa teknis, dan tidak ada satu pun unggahan atau balasan yang terkirim tanpa persetujuan manusia.

## 2. Latar belakang dan masalah

### 2.1 Kondisi sekarang

Tim sosmed JagoAI bekerja sendiri, berpindah antara Threads, editor video, dan folder berkas. Kerja yang paling bernilai justru yang paling sulit dijadwalkan, yaitu menemukan orang yang sedang mencari jasa pembuatan website tepat saat dia menulis, lalu menjawabnya dengan sopan sebelum percakapan itu tenggelam.

Tiga pertanyaan sederhana jadi sulit dijawab:

1. Berapa percakapan hari ini yang sebenarnya cocok dan belum dijawab?
2. Video mana yang sudah siap tayang, dan mana yang masih menunggu perbaikan?
3. Berapa biaya model untuk menghasilkan satu video yang benar-benar terbit?

### 2.2 Masalah yang dirumuskan

**P-1. Ketidakjelasan status.** Monitoring agent sekarang berbentuk tabel atau log berjalan. Untuk melihat "siapa sedang apa" kita harus membaca teks sekuensial, padahal informasi itu sifatnya spasial dan paralel.

**P-2. Ketiadaan rasa kehadiran.** Agent tidak punya wujud. Akibatnya tidak ada rasa "ada tim yang bekerja untuk saya", dan tidak ada kepuasan melihat pekerjaan selesai.

**P-3. Tidak ada akuntabilitas.** Tidak ada cara cepat membandingkan output antar agent. Jumlah token yang terbakar tidak pernah dikaitkan dengan artefak yang dihasilkan.

**P-4. Genre ini penuh teater.** Demo yang beredar di media sosial memperlihatkan avatar berjalan di kantor tanpa AI di belakangnya. Ini menciptakan skeptisisme yang justru bisa dijadikan pembeda kalau kita bisa membuktikan sebaliknya.

### 2.3 Peluang

Sosmed JagoAI adalah kasus pertama yang cocok, karena keluarannya berkas yang bisa dihitung, siklusnya harian, dan kegagalannya terlihat jelas. Divisi lain sengaja belum disentuh.

---

## 3. Gerbang model dan sumber event

Revisi dari versi 0.1. Dokumen lama mengasumsikan kantor hanya mengamati sesi Claude Code, dan menyebut biaya API nol sebagai alasan utama. Keduanya dibuang. Model tidak lagi diambil dari Claude atau penyedia lain secara langsung, melainkan dari satu gerbang milik sendiri.

### 3.1 Hasil pemeriksaan endpoint

| Pemeriksaan | Hasil |
|---|---|
| DNS `9router.jagoai.dev` | Arah ke Cloudflare, 104.21.8.94 dan 172.67.130.107 |
| `GET /` | 307, mengalihkan ke halaman dashboard |
| `GET /v1/models` tanpa kunci | 401 `{"error":"API key required for remote API access"}` |
| Arti 401 itu | Endpoint hidup dan sengaja menolak akses jauh tanpa kunci. Bukan alamat salah |
| Berlaku | Sama seperti 9Router lokal di port 20128, hanya saja instance ini butuh kunci karena terbuka ke internet |

Kesimpulan, gerbangnya siap dipakai, dan satu-satunya syarat adalah kunci API yang dibuat di dashboard 9Router.

### 3.2 Konsekuensi arsitektural

| Hal | Versi 0.1 | Versi 0.2 |
|---|---|---|
| Peran kantor | Pengamat | **Penggerak**. Kantor menugaskan kerja dan memanggil model |
| Sumber model | Claude Code | Gerbang `9router.jagoai.dev` |
| Biaya API | Nol | Ada, jadi wajib bermeteran |
| Sumber event | Log sesi Claude Code | **Log runtime kantor sendiri**, ditambah papan jadwal dan papan percakapan |
| Risiko utama | Kejujuran animasi | Pembengkakan biaya dan gerbang mati |

Yang tidak berubah, prinsip jujur sebelum lucu, pemisahan kerja nyata dan ambient, dan kewajiban satu event satu baris sumber.

### 3.3 Sumber event yang dipakai

| Sumber | Peran | Catatan |
|---|---|---|
| Runtime kantor | **Utama** | Setiap panggilan model, tool, dan tugas dicatat kantor sendiri karena kantor yang memanggil |
| Papan kanban Hermes | Sekunder | `tasks`, `task_runs`, `task_events`, dibaca saja |
| Papan jadwal dan papan percakapan | Sekunder | Tahap kerja, antrean balasan, dan keluaran per slot |
| Sesi Claude Code | **Dibuang** | Tidak dipakai lagi, tidak dibaca, tidak menjadi karyawan |

### 3.4 Aturan gerbang yang mengikat

1. Satu base URL untuk semua karyawan, `https://9router.jagoai.dev/v1`. Tidak ada jalur langsung ke penyedia.
2. Kunci dibaca dari berkas `.env` lokal di mesin ini, tidak pernah masuk vault, tidak pernah dicetak ke log, tidak pernah ditulis ke `office.yaml`.
3. Model ditulis sebagai id lengkap sesuai daftar `/v1/models` instance itu, misalnya berpola `prefix/nama-model`. Prefix berasal dari alias penyedia di dashboard, bukan dari nama penyedia.
4. User agent dikirim eksplisit. Cloudflare di depan gerbang ini menolak user agent bawaan pustaka Python dengan kode `1010`.
5. Kunci salah atau kedaluwarsa harus terlihat di beranda dalam satu menit, bukan diam di log.
6. Setiap shift mencatat `tokens_in`, `tokens_out`, dan `model` yang benar-benar dipakai.

## 4. Tujuan dan non-tujuan

### 4.1 Tujuan versi 1

| # | Tujuan | Ukuran keberhasilan |
|---|---|---|
| G-1 | Menjawab "siapa sedang apa" dalam waktu di bawah 5 detik tanpa membaca log | Uji mata, sepuluh kali berturut-turut benar |
| G-2 | Setiap state karakter bisa dilacak ke satu baris event asal | Tombol bukti pada setiap karakter membuka baris JSONL sumber |
| G-3 | Memisahkan kerja nyata dan perilaku ambient secara visual | Ada penanda jelas, ambient diredupkan dan diberi label |
| G-4 | Bisa memutar ulang satu shift kerja | Timeline bisa digeser, karakter bergerak sesuai rekaman |
| G-5 | Dipakai sendiri minimal 5 hari dalam seminggu pertama | Catatan pemakaian harian |

### 4.2 Non-tujuan versi 1

- Bukan aplikasi multi-pengguna, tidak ada autentikasi, tidak ada server publik.
- Bukan kolaborasi manusia dan AI dalam satu ruangan. Manusia berperan sebagai bos di luar kantor.
- Bukan pengganti penjadwal cron Hermes. Kantor menugaskan kerja harian, tetapi job cron tetap dikelola Hermes.
- Tidak ada karakter yang bisa dikendalikan dengan WASD. Kamera statis dengan geser dan zoom.
- Tidak ada suara pada v1.
- Tidak ada integrasi cloud, tidak ada telemetri, tidak ada akun.

### 4.3 Di luar cakupan secara permanen

- Menyimpan isi percakapan lengkap ke dalam kantor. Hanya metadata dan ringkasan pendek.
- Menampilkan kredensial, token, atau isi environment variable.

---

## 5. Prinsip produk

1. **Jujur sebelum lucu.** Kalau harus memilih antara animasi yang bagus dan state yang benar, pilih state yang benar.
2. **Satu sumber kebenaran.** Semua state berasal dari event bus. Renderer tidak pernah mengarang state.
3. **Ambient boleh simulasi, kerja tidak.** Ngopi dan ngobrol boleh dikarang, mengetik tidak.
4. **Bisa diaudit dalam satu klik.** Setiap karakter punya jalur bukti ke berkas sumber.
5. **Mati itu wajar.** Kalau tidak ada kerja, kantor boleh sepi dan gelap. Jangan bikin kantor palsu sibuk.

---

## 6. Persona dan peran

| Persona | Deskripsi | Kebutuhan utama |
|---|---|---|
| **Pemilik (Salman)** | Pengguna v1, satu-satunya yang memberi tanda setuju pada paket unggah dan balasan | Melihat antrean, memeriksa keluaran, menyetujui satu klik |
| **Karyawan (agent)** | Sepuluh jabatan sosmed, masing-masing dengan model dan batas token | Tugas harian, keluaran berkas, riwayat kerja |
| **Admin (operator teknis)** | Menjaga gerbang, biaya, dan sumber data tetap sehat | Memantau semua, tanpa hak menyetujui kiriman |
| **Peninjau** | Calon pengguna lain yang melihat demo | Percaya bahwa video dan balasan itu nyata |

### 6.1 Identitas karyawan

```
jagoai:<nama>        contoh  jagoai:doni
tamu:<hash-sesi>     pekerjaan yang belum punya jabatan
```

### 6.2 Dua peran pengguna

Sistem punya dua peran, dan pembagiannya bukan soal tingkat kepintaran, tapi soal **pemisahan tugas**. Yang mengawasi mesin tidak boleh menjadi orang yang menyetujui apa yang keluar ke publik.

| Peran | Siapa | Tujuan | Cakupan lihat |
|---|---|---|---|
| **Pengguna** | pemilik produk, satu orang | menjalankan tim sosmed dan menyetujui kiriman | seluruh data kantornya, semua mode |
| **Admin** | operator teknis | menjaga mesin, gerbang, biaya, dan sumber data tetap sehat | seluruh data dan log mentah, termasuk konfigurasi |

**Matriks izin.**

| Tindakan | Pengguna | Admin |
|---|---|---|
| Melihat kantor dan rekaman | ya | ya, hanya baca |
| Melihat mode data terstruktur | ya | ya |
| Menyetujui antrean unggah | **ya** | tidak |
| Menyetujui balasan percakapan | **ya** | tidak |
| Mengubah brief karyawan | ya | tidak |
| Mengubah brief pekan dan prioritas | ya | tidak |
| Mengubah batas token dan model | tidak | **ya**, dengan catatan audit |
| Mengubah kunci gerbang dan konfigurasi | tidak | **ya**, dengan catatan audit |
| Menghentikan atau melanjutkan agent | tidak | **ya** |
| Membaca log mentah dan jejak audit | ya | ya |
| Mengekspor seluruh data | ya | ya, hanya untuk diagnosis |
| Menghapus data historis | ya | tidak |

**Aturan yang mengikat.**

1. Admin tidak bisa menyetujui kiriman ke kanal, walaupun dia bisa mengubah segalanya yang lain. Ini yang mencegah satu orang menjadi mesin sekaligus penyensor.
2. Pengguna tidak bisa mengubah kunci gerbang atau batas global, karena itu menyangkut biaya dan keamanan.
3. Setiap perubahan konfigurasi oleh admin dicatat di jejak audit dengan waktu, nilai lama, dan nilai baru.
4. Tidak ada peran ketiga pada versi 1. Kalau nanti ada pengguna lain, admin tetap tidak mendapat hak menyetujui.

**Tenancy.** Produk ini akan dipakai beberapa organisasi, dengan JagoAI sebagai yang pertama. Setiap pengguna terikat satu organisasi, dan setiap organisasi punya kantor, karyawan, kredensial, merek, kanal, dan anggaran sendiri. Admin bekerja di lapis platform dan mengawasi semua organisasi tanpa hak menyetujui isi. Rinciannya di [[Multi Tenant jagoai-virtual]]. Seluruh jalur, id, dan kredensial sudah disiapkan berlapis tenant sejak versi 1, walaupun onboarding otomatis dibangun belakangan.

### 6.3 Dua mode tampilan untuk pengguna

| Mode | Nama | Untuk apa | Bentuk |
|---|---|---|---|
| 1 | **Kantor** | memahami keadaan sekarang dan menonton alur kerja | kanvas pixel, meja, papan, rekaman |
| 2 | **Data** | membandingkan, mencari, dan memeriksa angka | tabel, saringan, ekspor |

**Mode 1, Kantor.** Melihat siapa di mana, siapa macet, apa yang sedang dikerjakan, dan memutar ulang shift. Klik karakter membuka bukti. Ini mode untuk pertanyaan "apa yang terjadi".

**Mode 2, Data.** Lima layar, semuanya tabel yang bisa disaring dan diekspor.

| Layar | Isi | Saringan |
|---|---|---|
| Ringkasan | keluaran jadi, lulus pertama, ketepatan tayang, biaya | rentang tanggal, kanal |
| Karyawan | per jabatan, shift, keluaran, tingkat gagal, versi brief | karyawan, tanggal |
| Keluaran | satu baris satu slot, status, tautan berkas, tautan bukti | status, format, kanal |
| Percakapan | calon, skor, draf, status kirim, hasil | skor, status, akun |
| Biaya dan insiden | token per karyawan per hari, kegagalan, status gerbang | tanggal, jenis |

Aturan mode data:

1. Satu baris harus bisa diklik menuju berkas asalnya, dan menuju rekaman kantor pada detik kejadian itu.
2. Kolom angka di mode data wajib sama dengan angka yang dilaporkan Vera. Kalau berbeda, itu cacat, bukan selisih tafsir.
3. Ekspor CSV dan JSON, tanpa perlu peran admin.
4. Tidak ada tabel yang menampilkan angka tanpa nama berkas asal.

**Aturan konsistensi dua mode.** Keduanya membaca sumber yang sama, yaitu `events.jsonl` dan folder keluaran. Tidak ada mode yang punya basis data sendiri, karena dua sumber angka akan selalu melenceng dan yang salah tidak akan pernah ketahuan.

### 6.4 Layar kontrol admin

Admin tidak memakai mode kantor sebagai layar utama. Dia punya satu layar kontrol yang isinya kesehatan sistem, bukan pekerjaan.

| Bagian | Isi |
|---|---|
| Gerbang | status, model yang tersedia, kunci terbaca atau tidak, waktu uji terakhir |
| Sumber | CDN, kanal, dan folder yang dibaca, beserta status terakhir |
| Antrean | jumlah item menunggu, item tertahan, dan item gagal |
| Biaya | token terpakai hari ini per karyawan, sisa batas, proyeksi dua hari |
| Insiden | kegagalan berulang, agent berhenti, kredensial kedaluwarsa |
| Audit | perubahan brief, batas, model, dan konfigurasi, dengan nilai lama |
| Kontrol | hentikan atau lanjutkan agent, ubah batas, ubah model per karyawan |

## 7. Ruang lingkup versi 1

### 7.1 Termasuk

- Runtime sembilan jabatan sosmed, model lewat gerbang `9router.jagoai.dev`.
- **Jalur konten**, brief sampai unggah, dengan keluaran video `ffmpeg`, aset feed Canva, dan caption.
- **Jalur percakapan**, pantau Threads, saring, susun balasan, setujui, kirim dengan batas harian.
- Kantor pixel 2D satu lantai, kapasitas 12 meja, ruang brief, ruang sunting, pantri, papan jadwal, dan meja percakapan di dekat jendela.
- Antrean persetujuan di layar Papan Kerja, satu tombol untuk menyetujui satu batch.
- Pemeriksaan video dua lapis, teknis dengan `ffmpeg` dan visual dari enam bingkai bila model vision tersedia.
- Kartu karyawan berisi keluaran, lulus tinjau, dan biaya token.
- Meteran token per karyawan untuk laporan, batas token per shift, batas harian tenant, dan penjaga gelembung panggilan.
- Dua peran, pengguna dan admin, dengan pemisahan tugas.
- Dua mode untuk pengguna, yaitu Kantor untuk memahami keadaan dan Data untuk membandingkan angka.
- Struktur berlapis organisasi sejak versi 1, walaupun versi 1 hanya melayani satu organisasi.
- Layar kontrol admin berisi kesehatan gerbang, sumber, biaya, insiden, dan audit.

### 7.2 Tidak termasuk pada v1

- Multi-lantai dan multi-ruangan dinamis.
- Wallpaper desktop.
- Versi 3D.

---

## 8. Alur pengguna utama

### 8.1 Alur A, jalur konten pagi

1. Pemilik membuka `localhost:4500` pukul 09:00.
2. Pemilik sudah menulis arahan singkat. Mira mengubahnya jadi brief terukur di ruang brief, Rian menempel slot di papan jadwal. Kalau arahan tidak ada, brief berstatus usulan dan tidak memulai pekerjaan.
3. Nadia masuk 09:30 dan mulai menulis tiga varian hook di meja 3.
4. Pukul 11:00 Dewi masuk pojok studio dan menyusun carousel dari naskah yang sama.
5. Pukul 13:00 Doni masuk ruang sunting, memotong klip dan merender `final.mp4`.
6. Pukul 16:00 Omar memeriksa video dan aset feed, durasi, rasio, loudness, margin, kontras, jumlah slide.
7. Pukul 17:00 Kiki menyusun antrean untuk besok.
8. Pemilik membuka Papan Kerja, melihat satu tombol "setujui antrean besok", dan menekannya.

### 8.2 Alur B, jalur percakapan

1. Bayu menemukan unggahan Threads pukul 10:12, "mau bikin website buat tugas akhir, bingung mulai dari mana", skor kecocokan 84.
2. Sinta menulis draf balasan tiga kalimat, membantu dulu, menyebut JagoAI sebagai salah satu pilihan, tanpa tautan.
3. Mira menyaring dan mengurutkan draf, lalu meneruskannya ke antrean persetujuan pemilik. Pemilik yang memberi tanda setuju.
4. Kiki mengirim, minimal 3 menit setelah balasan terakhir, dan mencatat tautannya di `terkirim/`.
5. Pemilik mengklik balasan itu di kantor dan langsung dibawa ke unggahan aslinya.

### 8.3 Alur C, ada yang ditolak

1. Omar menemukan satu video memakai klaim "dijamin langsung bisa".
2. Slot ditandai gagal, Omar berjalan ke meja Doni 6 detik, lalu kembali.
3. Video tidak masuk antrean, dan alasannya tertulis di `review/<slot>.md`.
4. Pemilik memutuskan memperbaiki naskah atau mengganti sudut.

## 9. Kebutuhan fungsional

Setiap kebutuhan punya kriteria penerimaan yang bisa diuji secara manual.

### F-01 Runtime agent dan pencatat event

Kantor menjalankan karyawannya sendiri. Setiap karyawan punya jabatan, instruksi, daftar tool, dan model dari gerbang. Setiap panggilan model dan setiap hasil tool dicatat sebagai event.

Kriteria penerimaan:
- Menjalankan `python office.py run --karyawan bagas --tugas "..."` menghasilkan minimal satu shift tercatat di `state/events.jsonl`.
- Setiap event memuat `agent_id`, `model`, `ts`, `kind`, dan `raw_ref` yang menunjuk berkas log mentah.
- Kegagalan jaringan tidak menghilangkan event, statusnya ditandai `error` dengan pesan aslinya.
- Membunuh proses di tengah shift tidak merusak berkas arsip, karena penulisan bersifat append per baris.

### F-02 Dua papan kerja

Kantor punya dua papan. Papan jadwal untuk jalur konten dengan kolom brief, jadwal, naskah, sunting, tinjau, antre, terbit. Papan percakapan untuk jalur reaktif dengan kolom ditemukan, disaring, draf, disetujui, terkirim.

Kriteria penerimaan:
- Lembar tidak pindah kolom tanpa berkas keluaran atau tanda persetujuan.
- Setiap lembar menunjuk berkas dan baris sumbernya.
- Papan percakapan menampilkan sisa kuota balasan hari itu.
- Papan bisa disaring per jalur dan per tanggal.

### F-03 Normalisasi ke event bus

Semua sumber dipetakan ke satu skema event. Lihat bagian 10.

Kriteria penerimaan:
- `python office.py events --since 1h` mengeluarkan JSONL ternormalisasi.
- Event dari dua sumber berbeda bisa diurutkan berdasarkan `ts` tanpa error.

### F-04 Pabrik state

Event menentukan state karakter lewat tabel pemetaan pada bagian 11, dengan aturan prioritas dan durasi minimum.

Kriteria penerimaan:
- Karakter tidak berkedip antar state lebih cepat dari 1,5 detik.
- State berprioritas tinggi tidak bisa ditimpa state berprioritas rendah sampai durasi minimumnya habis.

### F-05 Ambient scheduler

Ketika sebuah agen tidak punya event selama lebih dari 90 detik, agen boleh masuk state ambient (pantri, ngobrol, membaca, melihat jendela), dengan batas maksimal 3 menit per siklus lalu kembali ke meja.

Kriteria penerimaan:
- Setiap state ambient diberi label kecil "ambient" dan warna desaturasi 30 persen.
- Mematikan ambient lewat `office.yaml` membuat semua karakter hanya menampilkan state nyata.
- Mode jujur (semua ambient dimatikan) tidak pernah menampilkan gerakan yang tidak punya sumber event.

### F-06 Peta kantor

Satu denah tetap berukuran 40 kali 26 tile, berisi 12 meja, satu ruang rapat, satu pantri, satu papan tulis, satu pintu masuk, dan satu ruang arsip.

Kriteria penerimaan:
- Karakter berjalan mengelilingi furnitur, tidak menembus dinding.
- Dua karakter tidak boleh menempati tile yang sama.

### F-07 Papan tugas

Menampilkan empat kolom, yaitu menunggu, dikerjakan, ditinjau, dan selesai, berisi item dari event `task_*`.

Kriteria penerimaan:
- Satu item bisa dilacak ke `raw_ref` sumber.
- Kolom selesai menampilkan artefak terakhir, misalnya nama berkas yang diubah.

### F-08 Panel inspeksi dan bukti

Klik karakter membuka panel kanan berisi identitas, state sekarang, lima event terakhir, dan tombol "Buka sumber" yang membuka berkas JSONL pada baris yang tepat.

Kriteria penerimaan:
- Nomor baris yang ditampilkan sama dengan baris di berkas sumber.
- Kalau berkas sumber sudah terhapus, panel menyatakan itu dengan jelas, bukan menampilkan data karangan.

### F-09 Rekaman shift

Timeline bisa digeser dari 00:00 sampai 23:59 untuk tanggal mana pun yang punya berkas sumber.

Kriteria penerimaan:
- Menggeser timeline memindahkan karakter sesuai posisi dan state pada detik itu.
- Kecepatan putar tersedia 1x, 8x, dan 60x.
- Celah tanpa event lebih dari 5 menit ditandai sebagai pita kelabu.

### F-10 Kartu karyawan

Statistik per `agent_id`, yaitu jumlah sesi, jumlah tugas selesai, jumlah sesi gagal, total durasi kerja, rasio waktu produktif, dan lima tool terbanyak.

Kriteria penerimaan:
- Angka dihitung ulang dari event bus, bukan dari cache yang tidak bisa diverifikasi.
- Kartu menampilkan rentang tanggal yang dipakai untuk perhitungan.

### F-11 Peredupan isi

Kantor hanya menyimpan ringkasan pendek, maksimal 120 karakter, dan menyaring pola rahasia.

Kriteria penerimaan:
- Pola `sk-`, `ghp_`, `AKIA`, `Bearer`, `password=`, dan string panjang menyerupai token diganti `[REDACTED]` sebelum disimpan.
- Isi `tool_result` tidak pernah disimpan utuh, hanya panjang dan status.

### F-12 Konfigurasi

Satu berkas `office.yaml` berisi daftar karyawan, nama, divisi, warna, meja, sumber yang dibaca, dan saklar ambient.

Kriteria penerimaan:
- Menambah karyawan baru tidak memerlukan perubahan kode.
- Berkas yang salah format menampilkan pesan jelas dan kantor tetap jalan dengan konfigurasi default.

### F-13 Mode jujur

Satu tombol di antarmuka yang mematikan semua ambient dan menyembunyikan dekorasi.

Kriteria penerimaan:
- Dalam mode ini, setiap karakter yang bergerak punya event pendukung yang bisa diklik.

### F-14 Tema waktu

Warna cahaya mengikuti jam lokal, pagi, siang, sore, malam, dengan lampu meja menyala setelah pukul 18:00.

Kriteria penerimaan:
- Mengubah jam sistem mengubah suasana dalam waktu satu menit.

### F-15 Status koneksi

Indikator di pojok menunjukkan sumber mana yang sedang terbaca dan kapan event terakhir masuk.

Kriteria penerimaan:
- Kalau berkas sumber tidak ada, indikator menyatakan "tidak ada sumber" dan kantor kosong, bukan menampilkan kantor yang ramai palsu.

---

### F-16 Klien gerbang model

Sistem memanggil `POST https://9router.jagoai.dev/v1/chat/completions` dengan header `Authorization: Bearer <kunci>`.

Kriteria penerimaan:
- Kunci dibaca dari `.env` lokal, tidak pernah ditulis ke vault, `office.yaml`, atau log.
- User agent dikirim eksplisit, karena Cloudflare menolak user agent bawaan pustaka Python dengan kode `1010`.
- Balasan 401 langsung tampil di beranda sebagai kesalahan kunci, bukan diam.
- Balasan 429 dan 5xx dicoba ulang maksimal dua kali dengan jeda bertingkat, lalu ditandai gagal.
- Waktu tunggu 120 detik untuk chat dan 20 detik untuk daftar model.

### F-17 Validasi daftar model

Saat mulai, sistem mengambil `GET /v1/models` dan mencocokkan `model` setiap karyawan dengan daftar itu.

Kriteria penerimaan:
- Model yang tidak ada membuat karyawan itu tidak dipekerjakan, dan alasannya tampil di kartunya.
- Daftar model disimpan di `state/models.json` beserta waktu pengambilan.
- Kalau gerbang tidak bisa dihubungi, kantor tetap terbuka dengan keadaan kosong dan peringatan jelas.

### F-18 Meteran token dan anggaran

Setiap shift mencatat token masuk, token keluar, model, dan perkiraan biaya. Ada batas harian per karyawan dan batas harian kantor.

Kriteria penerimaan:
- Kartu karyawan menampilkan token dan biaya hari ini, bisa dibuka asalnya per shift.
- Batas diubah lewat `office.yaml` tanpa mengubah kode.
- Karyawan yang melewati batas berhenti ditugaskan dan tampil dengan label "anggaran habis", bukan hilang diam-diam.

### F-19 Pemantau percakapan

Karyawan memantau kanal yang diizinkan memakai daftar kata kunci dari brief, lalu menyimpan calon percakapan beserta tautan, kutipan asli, waktu unggah, dan skor kecocokan.

Kriteria penerimaan:
- Setiap calon punya tautan yang bisa dibuka.
- Tidak ada data pribadi yang disimpan di luar tautan publik.
- Kata kunci hanya bisa diubah lewat brief, bukan di tengah jalan.
- Kalau pengambilan data gagal, status ditandai `error` dan sisa kuota tidak terpakai.

### F-20 Balasan dengan persetujuan

Draf balasan dibuat per percakapan, disetujui manusia, baru boleh dikirim.

Kriteria penerimaan:
- Tidak ada jalur kode yang mengirim balasan tanpa tanda persetujuan.
- Batas 20 balasan per hari per akun, jeda minimal 3 menit, dan akun yang sama tidak dibalas dua kali dalam 7 hari.
- Dua draf dengan kemiripan di atas 85 persen ditolak otomatis.
- Setiap balasan yang terkirim menyimpan tautan dan waktunya.

### F-21 Penyuntingan video

Karyawan menyunting video dengan `ffmpeg`, memotong sesuai skrip, menyesuaikan rasio, membakar subtitle, dan menormalkan suara.

Kriteria penerimaan:
- Keluaran `final.mp4` dengan rasio 9:16 dan versi 1:1.
- Durasi 15 sampai 60 detik.
- Loudness sekitar minus 14 LUFS dengan simpangan di bawah 2.
- Bahan kurang membuat status `blocked`, bukan video yang dikarang.

### F-22 Peninjauan video

Pemeriksaan dua lapis, teknis otomatis dan visual dari enam bingkai.

Kriteria penerimaan:
- Laporan teknis memuat durasi, rasio, resolusi, loudness, dan jumlah aliran suara.
- Enam bingkai diambil pada detik 1, 3, tengah, dan akhir.
- Kalau model vision tidak tersedia di gerbang, laporan menyatakan pemeriksaan visual dilakukan manusia, bukan menebak.
- Klaim terlarang yang lolos dihitung sebagai kegagalan mutu.

### F-23 Antrean unggah dan bukti terbit

Antrean disusun per tanggal, lalu diunggah hanya ke kanal yang punya token resmi dan setelah disetujui.

Kriteria penerimaan:
- Tanpa token kanal, status berhenti di "siap unggah manual", bukan mencoba jalur tidak resmi.
- Setiap unggahan menyimpan tautan bukti atau pesan gagal apa adanya.
- Selisih waktu unggah terhadap jadwal tercatat untuk metrik ketepatan.

### F-24 Produksi aset feed

Karyawan desain menyusun aset diam lewat Canva dengan brand kit yang sudah ada di akun, lalu mengekspornya ke PNG sesuai format yang ditetapkan.

Kriteria penerimaan:
- Ukuran keluar sesuai format, carousel dan tunggal 1080 kali 1350, sampul dan cerita 1080 kali 1920.
- Jumlah slide sesuai brief.
- Margin aman 64 piksel, teks minimal 32 piksel setara, kontras minimal 4,5 banding 1.
- Warna, huruf, dan logo berasal dari brand kit, bukan dipilih per slot.
- Aset tanpa teks dari naskah yang lulus tidak boleh masuk antrean.

### F-25 Intake bahan lewat CDN

Bahan yang harus disediakan manusia, misalnya rekaman layar produk, musik berlisensi, atau klip yang dibeli, masuk lewat CDN `cdn.kroombox.com`, bukan ditempel langsung ke folder proyek.

Kriteria penerimaan:
- Setiap bahan punya URL di CDN dan satu entri di `aset-masuk/sumber.json` sebelum dipakai.
- Kredensial CDN dibaca dari `.env` lokal dengan nama `JAGOAI_CDN_API_KEY` dan `JAGOAI_CDN_JWT_TOKEN`. Alamat CDN dan nama proyek ada di `office.toml`, bidang `bahan.cdn_url` dan `bahan.cdn_proyek`. Nilai rahasia tidak pernah ditulis ke vault, `office.yaml`, log, atau laporan.
- Setelah diunduh, hash SHA-256 berkas dicocokkan dengan hash yang dicatat saat unggah. Tidak cocok berarti bahan ditolak.
- Unduhan berjalan di latar dan tidak menahan tampilan kantor. Gagal unduh dicoba dua kali, lalu status `blocked`.
- Berkas yang ada di folder tetapi tidak tercatat di `sumber.json` tetap dianggap tidak ada.

### F-26 Jalur berkas besar

CDN memakai nginx dengan batas 1 MB per unggahan, sementara rekaman video hampir selalu lebih besar.

Kriteria penerimaan:
- Berkas di atas 1 MB tidak dipaksa lewat jalur unggah biasa.
- Ada dua jalur cadangan yang tercatat, yaitu unggah terpotong, atau menaruh berkas di folder unggah panel lalu mencatat tautannya di `sumber.json`.
- Kantor menampilkan beda antara `siap` dan `menunggu_unggah_besar`, supaya tidak terlihat seperti bahan hilang.

### F-27 Brief karyawan per agent

Setiap agent punya brief tetap di `brief-karyawan/<nama>.md` yang berisi tujuan tetap, fokus sekarang, cara kerja, larangan khusus, rujukan, dan eskalasi.

Kriteria penerimaan:
- Kesepuluh bidang wajib terisi. Bidang kosong membuat brief ditolak, dan versi lama tetap dipakai.
- Kantor membaca ulang seluruh brief setiap 30 detik tanpa restart.
- Perubahan tidak berlaku di tengah shift. Shift berjalan menyelesaikan versi lamanya.
- Setiap shift mencatat `brief_versi` yang dipakai, dan nilainya bisa dibuka dari kartu karyawan.
- Agent tidak boleh mengubah brief-nya sendiri. Perubahan hanya oleh pemilik, atau usulan dari Mira di berkas terpisah.

### F-28 Validasi brief dan urutan aturan

Setiap perubahan brief diperiksa sebelum dipakai.

Kriteria penerimaan:
- Tujuh pemeriksaan berjalan, yaitu bidang wajib, versi naik, pengubah terisi, tanpa kredensial, tanpa harga atau janji hasil, tidak melonggarkan larangan global, dan `Riwayat` bertambah.
- Brief yang gagal ditolak dengan pesan yang menyebut bidang dan versi yang tetap dipakai.
- Urutan kekuatan aturan tetap, yaitu aturan global, lalu brief karyawan, lalu brief pekan, lalu instruksi ad hoc.
- Brief yang mencoba memberi izin di atas larangan global dilaporkan ke pemilik, bukan sekadar ditolak diam-diam.

### F-29 Dua peran dan matriks izin

Sistem membedakan pengguna dan admin pada setiap tindakan, bukan hanya pada menu yang terlihat.

Kriteria penerimaan:
- Admin tidak bisa menyetujui antrean unggah atau balasan percakapan. Tombolnya tidak ada, dan permintaan langsung ke API ditolak.
- Pengguna tidak bisa mengubah kunci gerbang, batas token, atau model.
- Setiap tindakan yang ditolak tercatat sebagai percobaan, bukan gagal diam.
- Peran dipilih saat kantor dijalankan di mesin ini, tanpa sistem akun dan tanpa kata sandi pada versi 1.

### F-30 Mode data terstruktur

Mode kedua menampilkan lima layar tabel, semuanya bisa disaring dan diekspor.

Kriteria penerimaan:
- Setiap baris bisa dibuka ke berkas asal dan ke rekaman kantor pada detik kejadian.
- Angka di mode data sama dengan angka laporan Vera untuk rentang yang sama.
- Ekspor CSV dan JSON menghasilkan isi yang sama dengan yang terlihat setelah saringan.
- Tidak ada tabel yang menampilkan angka tanpa nama berkas asal.

### F-31 Layar kontrol admin

Layar terpisah untuk kesehatan sistem, bukan untuk pekerjaan.

Kriteria penerimaan:
- Menampilkan status gerbang, sumber, antrean, biaya hari ini, dan insiden terakhir.
- Aksi hentikan atau lanjutkan agent berjalan tanpa mematikan kantor.
- Perubahan batas dan model menampilkan nilai lama sebelum disimpan.
- Semua aksi tercatat di audit dengan waktu dan pelaku.

### F-32 Jejak audit perubahan

Setiap perubahan brief, batas, model, dan konfigurasi tercatat.

Kriteria penerimaan:
- Satu baris per perubahan, berisi waktu, pelaku, berkas atau bidang, nilai lama, nilai baru, dan alasan.
- Riwayat bisa dibuka per bidang, bukan hanya sebagai daftar panjang.
- Perubahan bisa dikembalikan ke nilai sebelumnya dari layar audit.
- Audit tidak bisa dihapus dari antarmuka.

### F-33 Pemisahan tugas

Kriteria penerimaan:
- Satu mesin tidak bisa menyetujui keluarannya sendiri, pada peran mana pun.
- Admin yang juga memegang peran pengguna harus memilih satu peran per sesi, dan pilihannya tercatat.
- Pemberian izin tambahan kepada admin tidak bisa mengaktifkan tombol persetujuan.

### F-34 Pemisahan data per organisasi

Setiap berkas, event, dan keluaran berada di bawah satu organisasi.

Kriteria penerimaan:
- Semua jalur diawali `tenant/<slug>/`. Jalur tanpa awalan itu ditolak saat kantor mulai.
- Tidak ada satu pun berkas yang dipakai dua organisasi, kecuali kode dan daftar model.
- `agent_id` berlapis slug organisasi, sehingga dua organisasi boleh memakai nama karyawan yang sama.
- Uji isolasi: organisasi baru tidak bisa membaca satu berkas pun milik organisasi lain.

### F-35 Kredensial per organisasi

Setiap organisasi memakai kunci gerbang, token kanal, proyek CDN, dan brand kit miliknya sendiri.

Kriteria penerimaan:
- Konfigurasi hanya menyimpan nama variabel lingkungan, tidak pernah nilainya.
- Satu panggilan uji model wajib berhasil sebelum organisasi dianggap aktif.
- Kunci organisasi pertama tidak pernah dipakai organisasi lain, diperiksa pada setiap panggilan.
- Nilai kredensial tidak muncul di log, laporan, atau layar mana pun.

### F-36 Onboarding organisasi baru

Tujuh langkah dengan bukti selesai, dijalankan admin bersama pengguna organisasi.

Kriteria penerimaan:
- Langkah yang belum selesai menahan aktivasi, bukan hanya memberi peringatan.
- Setiap langkah menghasilkan bukti, misalnya uji model berhasil atau unggahan uji berhasil.
- Salinan sepuluh brief karyawan bawaan dibuat per organisasi, bukan dipakai bersama.
- Uji isolasi wajib lulus sebelum organisasi bisa menjalankan shift pertama.

### F-37 Kuota dan biaya per organisasi

Token, penyimpanan bahan, jumlah karyawan, dan balasan harian dihitung per organisasi.

Kriteria penerimaan:
- Meteran dihitung dari `events.jsonl` organisasi itu sendiri.
- Batas harian organisasi yang tercapai menghentikan penugasan untuk organisasi itu saja, bukan seluruh platform.
- Angka biaya bisa diekspor per organisasi per rentang tanggal.
- Satu organisasi tidak bisa memakai sisa kuota organisasi lain.

### F-38 Admin lintas organisasi

Admin melihat semua organisasi, tanpa hak menyetujui isi.

Kriteria penerimaan:
- Tombol persetujuan unggahan dan balasan tidak tersedia untuk admin di organisasi mana pun.
- Akses admin ke isi percakapan hanya lewat jalur diagnosis, dan setiap akses tercatat di audit.
- Admin bisa menghentikan agent di satu organisasi tanpa menghentikan organisasi lain.
- Perpindahan data antar organisasi tidak tersedia di antarmuka maupun API.

## 10. Model data dan kontrak event

### 10.1 Skema event

```json
{
  "id": "evt_000123",
  "ts": "2026-11-02T09:41:07+07:00",
  "agent_id": "jagoai:nadia",
  "shift_id": "shf_0007",
  "kind": "file_write",
  "model": "prefix/nama-model",
  "brief_versi": 3,
  "tokens_in": 3120,
  "tokens_out": 410,
  "slot": "2026-11-05/ig-01",
  "tool": "write_file",
  "ok": true,
  "summary": "menulis tiga varian hook",
  "raw_ref": { "file": "keluaran/2026/nov/naskah/2026-11-05-ig-01.md", "line": 1 }
}
```

### 10.2 Nilai `kind` yang dipakai v1

`shift_start`, `shift_end`, `llm_call`, `tool_call`, `tool_result`, `tool_error`, `file_write`, `brief_ready`, `schedule_ready`, `script_ready`, `feed_ready`, `video_rendered`, `review_pass`, `review_fail`, `queue_ready`, `published`, `conversation_found`, `reply_draft`, `reply_approved`, `reply_sent`, `report_ready`, `approval_requested`, `budget_stop`, `idle_gap`.

### 10.3 Aturan transformasi

| Asal | Menjadi |
|---|---|
| `POST /v1/chat/completions` berhasil | `llm_call` dengan `model`, `tokens_in`, `tokens_out` |
| Panggilan tool berhasil menulis berkas | `file_write` beserta jalur keluaran |
| Berkas keluaran lengkap sesuai kontrak slot | `draft_ready`, `asset_ready`, `package_ready`, atau `report_ready` |
| Pemeriksaan Omar gagal | `review_fail` dengan daftar perbaikan |
| Batas token terlampaui | `budget_stop`, shift ditutup |
| Jarak antar event lebih dari 300 detik | `idle_gap` disisipkan |

### 10.4 Penyimpanan

- `state/events.jsonl` arsip normalisasi, ditulis append, satu baris per event.
- `state/models.json` daftar model gerbang beserta waktu pengambilan.
- `state/anggaran.json` token terpakai per karyawan per hari.
- `konten/<pekan>/` dan `percakapan/<tanggal>/` semua berkas hasil kerja, inilah yang dinilai.

Tidak ada basis data. Berkas JSONL membuat rekaman shift bisa dibuat hanya dengan menyaring arsip, dan keluaran tetap bisa dibaca tanpa kantor.

---

## 11. Peta state ke animasi

### 11.1 Daftar state

`spawn`, `walk`, `sit`, `type`, `think`, `read`, `blocked`, `error`, `meeting`, `present`, `coffee`, `idle`, `sleep`, `ship`, `gossip`.

### 11.2 Aturan pemetaan

| Event atau tool | State | 
Prioritas lebih tinggi mengalahkan yang lebih rendah. State dengan prioritas sama tidak boleh saling menimpa sebelum durasi minimumnya habis.

### 11.3 Ambient yang diizinkan

Hanya `coffee`, `gossip`, `idle`, dan berpindah tempat. Dilarang mengarang `type`, `ship`, atau `meeting` tanpa event.

---

## 12. Kebutuhan non-fungsional

| Kode | Kebutuhan | Target |
|---|---|---|
| NF-1 | Ukuran aplikasi | Satu berkas server Python tanpa dependensi luar, satu direktori statis |
| NF-2 | Konsumsi CPU saat diam | Di bawah 3 persen |
| NF-3 | Latensi event ke layar | Di bawah 800 milidetik |
| NF-4 | Berkas yang dibaca | Maksimal 500 MB per hari, hanya membaca tambahan |
| NF-5 | Platform | Windows 11, Chrome atau Edge terbaru |
| NF-6 | Offline | Tampilan tetap terbuka tanpa internet, panggilan model gagal dengan pesan jelas |
| NF-7 | Privasi | Satu-satunya koneksi keluar adalah gerbang `9router.jagoai.dev` dan sumber riset |
| NF-8 | Biaya API | Bermeteran, batas harian per karyawan dan per kantor, tolak tugas kalau lewat |
| NF-9 | Ketahanan | Berkas sumber rusak atau tidak ada tidak boleh menghentikan server |
| NF-10 | Aksesibilitas | Setiap state punya label teks, bukan hanya warna atau animasi |
| NF-11 | Beban unduhan | Unduhan bahan dari CDN berjalan di latar, tidak menahan tampilan |
| NF-12 | Integritas bahan | Setiap bahan yang dipakai punya hash yang cocok dan entri di `sumber.json` |
| NF-13 | Perubahan brief | Terbaca dalam 30 detik tanpa restart, tanpa menghentikan shift berjalan |
| NF-14 | Pemeriksaan peran | Setiap tindakan diperiksa di sisi server, bukan hanya disembunyikan di antarmuka |
| NF-15 | Konsistensi angka | Selisih angka antara dua mode harus nol untuk rentang yang sama |
| NF-16 | Isolasi organisasi | Setiap jalur berlapis tenant, dan uji isolasi lulus sebelum organisasi kedua aktif |

---

## 13. Keputusan yang sudah diambil

Keputusan ini diambil karena pertanyaan sebelumnya belum terjawab. Semuanya bisa dibantah, dan kalau dibantah cukup ubah baris pada tabel ini.

| # | Keputusan | Alternatif yang dibuang | Alasan |
|---|---|---|---|
| D-1 | Penggerak, bukan pengamat | Mengamati sesi Claude Code | Model sekarang hanya lewat gerbang sendiri, jadi kantor yang harus memanggilnya |
| D-2 | Pixel-art 2D | 3D isometric | Bisa selesai dalam hari, bukan minggu |
| D-3 | Kerja nyata di inti, ambient di tepi | Simulasi penuh | Menghindari label teater |
| D-4 | Dipakai sendiri dulu | Langsung rilis open-source | Bukti pemakaian nyata sebelum dipoles |
| D-5 | Sumber event runtime kantor sendiri, ditambah papan jadwal dan papan percakapan | Membaca JSONL Claude Code | Claude tidak lagi dipakai sebagai sumber maupun model |
| D-6 | Transport SSE, bukan WebSocket | WebSocket | Bisa dibuat dari `http.server` tanpa dependensi |
| D-7 | Tanpa basis data | SQLite | JSONL bisa di-grep, mudah diputar ulang, mudah dihapus |
| D-8 | 12 meja satu lantai | Kantor bertingkat | Cukup untuk jumlah karyawan sekarang |
| D-9 | Satu gerbang model `9router.jagoai.dev` | Memanggil penyedia langsung | Satu titik kunci, satu titik ukur biaya, satu titik gagal |
| D-10 | Kunci dari `.env` lokal | Kunci di `office.yaml` atau vault | Vault mudah tersinkron dan mudah dibaca orang lain |
| D-11 | Model per karyawan, bukan satu model untuk semua | Satu model untuk seluruh kantor | Karyawan arsip dan operasional tidak butuh model mahal |
| D-12 | Anggaran harian per karyawan | Tanpa batas | Tanpa batas, kantor bisa menghabiskan kuota dalam satu malam |
| D-13 | Cakupan tim sosmed JagoAI | Pemasaran umum atau lintas divisi | Kerja sosmed punya siklus harian dan keluarannya berkas |
| D-14 | Balasan selalu lewat persetujuan manusia | Balas otomatis penuh | Risiko pembatasan akun dan salah bicara atas nama produk |
| D-15 | Unggah hanya lewat API resmi yang punya token | Otomasi peramban | Jalur tidak resmi merusak akun dan tidak bisa dipertanggungjawabkan |
| D-16 | Pemeriksaan video dua lapis, teknis dan sampel bingkai | Menilai video hanya dari teks | Model teks tidak bisa menonton |
| D-17 | Aset feed dibuat di Canva dengan brand kit `kAFZwmwOCR0` | Menyusun tata letak dari nol tiap slot | Merek tetap, dan template tidak diperdebatkan ulang |
| D-18 | Bahan dari manusia masuk lewat CDN `cdn.kroombox.com` | Menyalin berkas manual ke folder proyek | Satu pintu masuk, ada URL dan hash, dan bisa diaudit |
| D-19 | Berkas di atas 1 MB memakai jalur berkas besar | Memaksa semua lewat jalur biasa | Batas nginx 1 MB membuat unggahan video gagal |
| D-20 | Brief karyawan terpisah dari brief pekan | Satu berkas brief untuk keduanya | Yang satu identitas, yang lain sasaran pekan, umurnya berbeda |
| D-21 | Agent tidak boleh mengubah brief sendiri | Agent menyunting instruksinya | Itu jalan memberi izin pada diri sendiri |
| D-22 | Perubahan brief berlaku pada shift berikutnya | Berlaku langsung | Hasil shift jadi tidak bisa dinilai kalau aturannya berubah di tengah |
| D-23 | Dua peran, pengguna dan admin, dengan pemisahan tugas | Satu peran untuk semua | Yang mengawasi mesin tidak boleh menyetujui kiriman |
| D-24 | Dua mode baca dari satu sumber | Mode data punya basis data sendiri | Dua sumber angka selalu melenceng dan yang salah tidak ketahuan |
| D-25 | Admin tidak bisa menyetujui publikasi | Admin punya semua izin | Satu orang menjadi mesin sekaligus penyensor |
| D-26 | Siapkan berlapis tenant sejak versi 1 | Membangun multi-tenant penuh sekarang, atau menambalnya nanti | Membongkar jalur dan kredensial yang sudah tersebar jauh lebih mahal daripada menyiapkannya sejak awal |
| D-27 | Satu organisasi satu set kredensial | Kunci platform dipakai bersama | Tagihan dan isolasi tidak bisa dipertanggungjawabkan |
| D-28 | Onboarding otomatis ditunda, struktur tidak | Menunggu sampai semuanya siap | Organisasi kedua butuh struktur yang benar, bukan formulir yang cantik |
| D-29 | Admin tidak bisa memindahkan data antar organisasi | Admin punya akses penuh | Satu tombol salah bisa membocorkan data satu organisasi ke organisasi lain |
| D-30 | Tiga lapis penjaga biaya, rencana bukan pagar | Batas token harian keras per karyawan | Batas harian per karyawan baru tercapai setelah ribuan panggilan, jadi ia menghentikan pekerjaan di tengah slot tanpa melindungi dari jerat pengulangan |

---

## 14. Metrik keberhasilan

| Metrik | Ambang lulus | Cara ukur |
|---|---|---|
| Slot konten jadi per pekan | minimal 3 | hitung berkas di `video/` yang lolos tinjau |
| Lulus tinjau pertama | di atas 60 persen | bandingkan `review/` dengan jumlah slot |
| Klaim terlarang lolos | 0 | cari kata larangan di `antre/` |
| Aset feed per slot | sesuai brief | hitung berkas PNG di `feed/<slot>/` |
| Pelanggaran margin atau kontras | 0 | hasil periksa otomatis |
| Ketepatan tayang | di bawah 10 menit | selisih waktu unggah dengan jadwal |
| Balasan terkirim per hari | di bawah 20 per akun | hitung `terkirim/` per tanggal |
| Kecocokan percakapan | di atas 30 persen | balasan yang dibalas atau dihubungi balik |
| Kesegaran pantauan | di bawah 2 jam | selisih waktu unggahan orang dengan temuan |
| Angka laporan terlacak | 100 persen | setiap angka punya berkas asal |
| Pembatasan akun | 0 kejadian | catatan kanal |

## 15. Risiko

| # | Risiko | Dampak | Mitigasi |
|---|---|---|---|
| R-1 | Gerbang mengubah perilaku atau id model | Panggilan gagal, karyawan tidak bisa bekerja | Validasi `/v1/models` saat mulai, pesan gagal dibaca apa adanya, model dicatat per shift |
| R-2 | Kantor terasa seperti screensaver | Ditinggalkan hari ketiga | Prioritas pada nilai informasi, bukan pada keindahan, dan ukur lewat metrik pemakaian |
| R-3 | Karakter berkedip karena event rapat | Sulit dibaca | Durasi minimum dan antrean state |
| R-4 | Data sensitif terbaca | Kebocoran | Peredupan isi dan hanya metadata yang disimpan |
| R-5 | Aset pixel terlalu lama dibuat | Proyek berhenti di grafik | Fase 1 memakai kotak berwarna, aset asli menyusul |
| R-6 | Jumlah sesi melebihi 12 meja | Kebingungan | Tamu masuk ke ruang arsip, bukan menggusur karyawan tetap |
| R-7 | Gerbang model mati atau kunci kedaluwarsa | Kantor kosong | Retry singkat, status jelas, kantor tetap terbuka |
| R-8 | Biaya membengkak karena agent berulang | Kuota habis | Batas harian, meteran per shift, hentikan tugas saat lewat |
| R-9 | Model di gerbang berganti id | Karyawan tidak dipekerjakan | Validasi `/v1/models` saat mulai, alasan ditampilkan |
| R-10 | Akun sosmed dibatasi platform karena balasan massal | Kehilangan kanal utama | Batas 20 per hari, jeda 3 menit, kemiripan ditolak, semua lewat persetujuan |
| R-11 | Video yang dirender keluar dari norma kanal | Tayangan tertahan | Periksa teknis otomatis sebelum antre |
| R-12 | Model vision tidak tersedia | Peninjauan visual tidak bisa otomatis | Laporan menyatakan itu, pemeriksaan visual diserahkan ke manusia |
| R-13 | Unggahan bahan kena batas 1 MB CDN | Video gagal masuk, slot tertunda | Jalur berkas besar, status `menunggu_unggah_besar` ditampilkan |
| R-14 | Token CDN tersimpan di manifest | Kebocoran akses | Yang disimpan hanya jalur berkas dan hash, token dibaca ulang dari `.env` |
| R-15 | Admin salah mengubah batas atau model | Biaya melonjak atau agent berhenti | Nilai lama ditampilkan sebelum simpan, jejak audit, bisa dikembalikan |
| R-16 | Angka mode kantor dan mode data berbeda | Kepercayaan hilang | Satu sumber, dan uji konsistensi angka antar mode sebelum rilis |
| R-17 | Berkas antar organisasi tercampur | Kebocoran data, produk tidak layak dijual | Jalur wajib berlapis tenant, uji isolasi di onboarding |
| R-18 | Kunci atau token satu organisasi dipakai organisasi lain | Tagihan salah dan akses tidak sah | Satu set kredensial per organisasi, diperiksa tiap panggilan |
| R-19 | Canva hanya satu akun untuk semua organisasi | Merek organisasi lain muncul di konten | Akun atau brand kit terpisah per organisasi sebelum dijual |
| R-20 | Model mengarang angka meski brief melarang | Konten palsu terbit atas nama JagoAI | Langkah pemeriksa angka wajib sebelum unggah, belum ada di Fase 0 |
| R-21 | Sebagian besar model gerbang membalas 503 | Shift gagal total kalau model cadangan tidak ada | Uji ketersediaan model sebelum shift, dan daftar model cadangan per karyawan |

---

## 16. Rencana fase

| Fase | Isi | Keluaran yang bisa dicek | Perkiraan |
|---|---|---|---|
| 0 | Klien gerbang, validasi model, runtime satu karyawan, `events.jsonl` | Satu perintah menghasilkan shift tercatat lengkap dengan token | 2 hari |
| 1 | Kanvas kantor, 4 karakter, intake bahan lewat CDN | Membuka kantor memperlihatkan kerja nyata, dan bahan dari CDN bisa diambil | 3 hari |
| 2 | Rian dan Nadia, papan jadwal | Kalender dan naskah jadi, lembar berpindah kolom | 2 hari |
| 3 | Dewi, aset feed Canva | Satu carousel lima slide lolos periksa margin dan kontras | 2 hari |
| 3b | Doni, render `ffmpeg` | Satu video 9:16 lolos periksa teknis | 2 hari |
| 4 | Omar, tinjauan dua lapis | Video gagal tertangkap sebelum antre | 1 hari |
| 5 | Bayu dan Sinta, jalur percakapan | Calon percakapan dan draf balasan jadi | 2 hari |
| 6 | Mira dan Kiki, persetujuan dan antrean | Tidak ada kiriman tanpa setuju, batas harian berlaku | 1 hari |
| 7 | Vera, laporan mingguan | Laporan Senin dari berkas nyata | 1 hari |
| 7b | Mode data terstruktur | Lima tabel dengan saringan dan ekspor, angka sama dengan Vera | 2 hari |
| 7c | Peran, layar kontrol admin, dan lapis tenant | Admin memantau semua, jalur berlapis tenant, uji isolasi lulus | 3 hari |
| 8 | Aset pixel, tema waktu, rekaman | Layak ditunjukkan, shift bisa diputar ulang | 2 hari |

Total perkiraan 15 hari kerja tersebar. Fase 0 sampai 4 sudah memberi jalur konten yang utuh.

## 17. Pertanyaan terbuka

1. Kanal mana yang aktif lebih dulu, Threads, Instagram, atau TikTok. Ini menentukan format video dan apakah jalur unggah bisa otomatis.
2. Apakah akun Threads JagoAI sudah punya akses API resmi. Tanpa itu, jalur percakapan berhenti di draf dan manusia menempel manual.
3. Model vision belum dipastikan ada di gerbang. Tanpa itu, peninjauan visual video tetap manual.
4. Model transkripsi untuk subtitle otomatis belum dipastikan.
5. Batas 20 balasan per hari masih usulan.
6. Nama sembilan karyawan masih usulan.
7. Batas token harian masih usulan, bukan hasil ukur.
8. Apakah perlu satu jabatan tambahan khusus bahasa Inggris untuk percakapan.

---

## Terkait

- [[Peta Kantor jagoai-virtual]] denah, state, dan perilaku visual
- [[Brief Karyawan jagoai-virtual]] brief tetap per agent yang bisa diperbarui
- [[Aset Produksi jagoai-virtual]] asal bahan dan lisensi
- [[Alur Kerja jagoai-virtual]] serah terima antar jabatan
- [[Rincian Tugas jagoai-virtual]] tugas per jabatan
- [[Roster Karyawan jagoai-virtual]]
- [[Buku Pegawai jagoai-virtual]]
- [[jagoai-virtual]] catatan jangkar proyek
