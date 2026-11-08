---
project: jagoai-virtual
tipe: panduan
status: draf
tanggal: 2026-11-02
---

# Multi Tenant jagoai-virtual

**Produk:** jagoai-virtual (`jagoai-virtual`)
**Dokumen induk:** [[PRD jagoai-virtual]]
**Rincian tugas:** [[Rincian Tugas jagoai-virtual]]
**Brief karyawan:** [[Brief Karyawan jagoai-virtual]]
**Versi:** 0.1
**Tanggal:** 2 November 2026

---

## 1. Apa yang berubah

Rencana awal, kantor ini satu untuk JagoAI. Sekarang rencananya kantor ini akan dipakai beberapa organisasi, dengan JagoAI sebagai pengguna pertama, lalu dijual ke organisasi lain.

Itu bukan penambahan menu. Itu mengubah tiga hal mendasar.

| Hal | Sebelum | Sesudah |
|---|---|---|
| Kepemilikan data | satu folder proyek | satu ruang per organisasi, tidak boleh tercampur |
| Kredensial | satu kunci gerbang, satu CDN, satu kanal | satu set per organisasi |
| Biaya | satu anggaran | satu anggaran per organisasi, ditagih terpisah |
| Merek | satu brand kit | satu brand kit per organisasi |
| Admin | mengawasi satu kantor | mengawasi banyak kantor tanpa bisa menyetujui isi |

---

## 2. Model tenancy

| Lapis | Isi | Siapa |
|---|---|---|
| **Platform** | mesin kantor, kode, gerbang model, pemantauan | admin |
| **Tenant** | satu organisasi, punya kantor sendiri, karyawan sendiri, angka sendiri | pengguna organisasi |
| **Ruang tenant** | semua berkas, konfigurasi, kredensial, dan riwayat milik satu organisasi | tidak terlihat tenant lain |

**Tenant pertama** adalah JagoAI, dengan slug `jagoai`. Semua contoh di dokumen lain memakai slug ini.

**Aturan inti.** Tidak ada berkas, kunci, merek, kanal, atau angka yang dipakai bersama antar tenant. Yang dipakai bersama hanya kode dan gerbang model, dan gerbang pun dipanggil dengan kunci milik tenant masing-masing.

---

## 3. Batas isolasi

Tabel ini yang harus dipenuhi sebelum organisasi kedua masuk. Kalau satu baris bocor, seluruh janji produk batal.

| Aset | Isolasi | Cara memastikan |
|---|---|---|
| Berkas kerja | folder per tenant | semua jalur diawali `tenant/<slug>/` |
| Event dan riwayat | berkas sendiri | tidak ada satu `events.jsonl` gabungan |
| Brief karyawan | salinan sendiri | brief JagoAI tidak dipakai tenant lain |
| Brand kit | per tenant | id brand kit disimpan di konfigurasi tenant |
| Kunci gerbang | per tenant | kunci `jagoai` tidak pernah dipakai tenant lain |
| Token kanal | per tenant | akun sosmed tiap organisasi terpisah |
| Proyek CDN | per tenant | berkas bahan tidak boleh satu proyek |
| Anggaran token | per tenant | meteran dan batas dihitung per tenant |
| Log dan audit | per tenant, bisa dibaca admin | admin melihat, tidak mengubah isi tenant |

---

## 4. Struktur folder dan id

```
kantor/
  tenant/
    jagoai/
      office.yaml
      brief-karyawan/*.md
      konten/<pekan>/<slot>/
      percakapan/  balasan/  terkirim/  terbit/
      events.jsonl
      laporan/
    <slug-organisasi-lain>/
      ... struktur yang sama
  platform/
    model.json          daftar model gerbang, tanpa kunci
    audit.jsonl         perubahan konfigurasi lintas tenant
    kesehatan.json      status gerbang, CDN, kanal
```

**Perubahan id.** `agent_id` sekarang berlapis tenant, supaya dua organisasi boleh punya karyawan bernama sama tanpa bertabrakan.

| Sebelum | Sesudah |
|---|---|
| `jagoai:nadia` | `jagoai:nadia` tetap, karena slug tenant pertama memang `jagoai` |
| `nadia` di organisasi lain | `<slug>:nadia` |

Aturan penamaan ini kebetulan membuat tenant pertama tidak berubah sama sekali. Itu disengaja, supaya dokumen yang sudah ada tidak perlu ditulis ulang.

---

## 5. Konfigurasi per tenant

Satu berkas `office.yaml` per tenant. Bentuknya sama seperti sekarang, ditambah blok identitas dan kredensial.

```yaml
tenant:
  slug: jagoai
  nama: "JagoAI"
  paket: dasar
  mulai: 2026-11-02
  pemilik: salman@jagoai.dev

gerbang:
  base_url: "https://9router.jagoai.dev/v1"
  kunci_env: "JAGOAI_ROUTER_KEY"
  batas_harian_tenant: 4200000

desain:
  brand_kit_canva: "kAFZwmwOCR0"

bahan:
  cdn_proyek: "jagoai-sosmed"
  cdn_kunci_env: "JAGOAI_CDN_KEY"

kanal:
  threads: { token_env: "JAGOAI_THREADS_TOKEN" }
  instagram: { token_env: "JAGOAI_IG_TOKEN" }

batas_percakapan:
  balasan_per_hari: 20
```

**Aturan kredensial.** Yang ditulis di konfigurasi hanya **nama variabel lingkungan**, tidak pernah nilainya. Nilai disimpan di `.env` mesin, dan tidak pernah masuk vault, log, atau layar mana pun.

---

## 6. Onboarding tenant baru

Tujuh langkah, dan tidak ada yang boleh dilewati.

| # | Langkah | Siapa | Bukti selesai |
|---|---|---|---|
| 1 | Buat slug dan folder tenant | admin | folder `tenant/<slug>/` ada dan kosong |
| 2 | Isi identitas dan paket | admin | `office.yaml` lolos validasi |
| 3 | Pasang kunci gerbang milik tenant | admin, dari `.env` | satu panggilan uji model berhasil |
| 4 | Tentukan brand kit dan templat | pengguna tenant | id brand kit tercatat, templat tersedia |
| 5 | Pasang token kanal | pengguna tenant | satu unggahan uji berhasil, atau status `siap_unggah_manual` |
| 6 | Salin sepuluh brief karyawan bawaan, lalu sesuaikan | pengguna tenant | sepuluh brief versi 1 ada |
| 7 | Tetapkan batas token dan batas balasan | admin, disetujui pengguna | angka tercatat di audit |

**Syarat masuk organisasi kedua.** Langkah 1 sampai 7 selesai, dan uji isolasi lolos, yaitu tenant baru tidak bisa membaca satu berkas pun milik `jagoai`.

---

## 7. Kuota dan biaya

| Hal | Satuan | Kenapa per tenant |
|---|---|---|
| Token model | per tenant, per hari | biaya harus bisa ditagih ke organisasi yang memakai |
| Penyimpanan bahan | per tenant | video cepat besar, satu tenant bisa menghabiskan ruang |
| Jumlah karyawan | per paket | pembeda paket yang paling mudah dijual |
| Balasan percakapan | per tenant, per hari | batas platform berlaku per akun, dan akun milik tenant |

**Aturan tagihan.** Biaya dihitung dari `events.jsonl` tenant itu sendiri, bukan dari hitungan platform, supaya organisasi bisa memeriksa asalnya.

---

## 7a. Rahasia dan alamat dipisah

Satu aturan saja, dan tidak ada pengecualian.

| Berkas | Isi | Masuk git |
|---|---|---|
| `tenant/<slug>/.env` | rahasia saja | tidak |
| `tenant/<slug>/office.toml` | alamat, nama, batas, daftar karyawan | ya |

**Rahasia, enam yang ada sekarang.**

| Variabel | Isi | Dipakai |
|---|---|---|
| `JAGOAI_ROUTER_KEY` | kunci gerbang model | runtime, wajib sejak Fase 0 |
| `JAGOAI_CDN_API_KEY` | kunci proyek CDN | unggah bahan |
| `JAGOAI_CDN_JWT_TOKEN` | token unduh CDN | bahan berotorisasi |
| `JAGOAI_THREADS_TOKEN` | token API Threads | balasan dan unggah |
| `JAGOAI_INSTAGRAM_TOKEN` | token API Instagram | unggah |
| `JAGOAI_TIKTOK_TOKEN` | token API TikTok | unggah |

**Alamat dan nama, tinggal di konfigurasi.** `gerbang.base_url`, `bahan.cdn_url`, `bahan.cdn_proyek`, dan nama variabel untuk tiap rahasia, yaitu `gerbang.kunci_env`, `bahan.cdn_kunci_env`, `bahan.cdn_jwt_env`, `kanal.threads_env`, `kanal.instagram_env`, `kanal.tiktok_env`.

**Kenapa dipisah begitu.** Alamat bukan rahasia, dan tiap organisasi boleh menunjuk gerbang atau CDN yang berbeda. Menaruhnya di `.env` membuat berkas rahasia berubah setiap kali alamat berubah, dan membuat konfigurasi tidak bisa dibaca orang lain yang membuka repo. Yang tetap di `.env` hanya sesuatu yang berbahaya kalau terbaca.

**Aturan penamaan.** Awalan adalah slug tenant dalam huruf besar. Satu tenant tidak boleh membaca variabel tenant lain, dan konfigurasi hanya menyimpan nama variabel, bukan nilainya.

**Template dan pemeriksa.** Template di repo, berkas `.env.example`, berkomentar per bagian. Diperiksa dengan `python -m app.cli env-check`, yang menampilkan nama, status, dan panjang nilai, tidak pernah nilainya. Ada uji yang gagal kalau ada nama variabel berakhiran `_URL`, `_NAME`, atau `_PROYEK` masuk daftar rahasia.

## 8. Admin lintas tenant

| Admin boleh | Admin tidak boleh |
|---|---|
| melihat status semua tenant | menyetujui unggahan atau balasan tenant mana pun |
| melihat biaya dan kuota per tenant | membaca isi percakapan pribadi di luar kebutuhan diagnosis |
| menghentikan agent yang bermasalah | mengubah brief karyawan tenant |
| mengubah batas dan model | menghapus data historis tenant |
| melihat audit perubahan | memindahkan data antar tenant |

**Prinsip.** Admin adalah pemelihara mesin, bukan pemilik isi. Ini pemisahan yang sama seperti sebelumnya, hanya sekarang berlaku di banyak kantor sekaligus.

**Satu pengecualian yang perlu ditulis.** Kalau admin perlu membaca isi percakapan untuk diagnosis, itu dilakukan dengan persetujuan tertulis tenant, dan aksesnya tercatat di audit. Tanpa catatan, akses itu dianggap pelanggaran.

---

## 9. Risiko kebocoran

| # | Risiko | Dampak | Mitigasi |
|---|---|---|---|
| T-1 | Berkas tenant tercampur karena jalur tidak berlapis | kebocoran data antar organisasi | semua jalur wajib diawali `tenant/<slug>/`, diperiksa saat mulai |
| T-2 | Satu brand kit dipakai semua tenant | merek organisasi lain muncul di konten | brand kit disimpan per tenant dan divalidasi per aset |
| T-3 | Kunci gerbang dipakai bersama | tagihan tidak bisa dipisahkan | satu kunci per tenant, uji di onboarding |
| T-4 | Proyek CDN dipakai bersama | bahan satu tenant terbaca tenant lain | proyek CDN per tenant |
| T-5 | Admin menyetujui isi karena punya semua izin | satu orang jadi mesin dan penyensor | tombol persetujuan tidak pernah tersedia untuk admin |
| T-6 | Satu organisasi memakai nama karyawan yang sama | data bertabrakan | `agent_id` berlapis slug tenant |
| T-7 | Biaya satu tenant menagih tenant lain | sengketa tagihan | meteran per tenant dari `events.jsonl` sendiri |

---

## 10. Keputusan: kapan multi-tenant benar-benar dibangun

Ini keputusan paling penting di dokumen ini, karena menyangkut urutan kerja.

| Opsi | Isi | Kapan cocok |
|---|---|---|
| A. Sekarang | membangun multi-tenant penuh sebelum kantor pertama jalan | kalau organisasi kedua sudah ada pembelinya |
| B. Tenant-ready | v1 satu tenant, tetapi **semua** jalur, id, konfigurasi, dan kredensial sudah berlapis tenant sejak hari pertama. Onboarding otomatis dibangun belakangan | kalau penjualan masih rencana |

**Rekomendasi, opsi B.** Alasannya, biaya termahal dari multi-tenant bukan fiturnya, tapi membongkar jalur berkas dan kredensial yang sudah tersebar di seluruh kode. Kalau sejak awal semua ditulis di bawah `tenant/<slug>/` dan semua kredensial lewat nama variabel, penambahan tenant kedua nanti hanya perlu membuat folder dan formulir, bukan menulis ulang.

**Yang ditunda pada opsi B.** Halaman pendaftaran, penagihan otomatis, pembatasan paket, dan pemisahan akun Canva per tenant. Yang tetap dikerjakan sekarang: struktur folder, id berlapis, konfigurasi per tenant, dan aturan bahwa admin tidak bisa menyetujui.

---

## 11. Model operasi: satu instance per tenant

Ini penjelasan satu pilihan arsitektur, karena namanya sering disalahpahami sebagai "satu kantor satu aplikasi". Bukan itu. Kodenya tetap satu, yang dipisah adalah **proses yang berjalan dan ruang kerjanya**.

### 11.1 Apa yang disebut satu instance

Satu instance berarti satu proses kantor yang berjalan sendiri, dengan:

| Komponen | Milik sendiri |
|---|---|
| proses | satu proses server, satu nomor PID, bisa dihentikan tanpa mengganggu yang lain |
| port | satu port atau satu alamat, misalnya `kantor-jagoai.jagoai.dev` |
| folder | satu folder kerja berisi konfigurasi, brief, keluaran, event, laporan |
| `.env` | satu berkas kredensial, hanya dibaca proses itu |
| kunci gerbang | satu kunci model, ditagihkan ke organisasi itu |
| proyek CDN | satu proyek bahan |
| basis data atau berkas state | tidak ada yang dipakai bersama |

Kode yang dijalankan identik. Kalau ada perbaikan, satu versi kode dipasang ke semua instance.

### 11.2 Bentuknya di mesin ini

```
C:/Salman/kantor/
  app/                     kode kantor, satu salinan, dipasang sekali
  tenant/
    jagoai/
      office.yaml
      .env                 kunci gerbang, token CDN, token kanal
      events.jsonl
      konten/  percakapan/  laporan/
    <slug-lain>/
      ... struktur yang sama
  platform/
    kontrol.py             pemantau lintas instance, hanya baca
    audit.jsonl
```

Proses berjalan:

```
python app/office.py --tenant jagoai      --port 4501
python app/office.py --tenant <slug>      --port 4502
python platform/kontrol.py                --port 4400
```

Tiga proses, tiga port. Mematikan proses tenant kedua tidak menyentuh tenant pertama.

### 11.3 Pilihan tempat menjalankan

| Tempat | Cara | Catatan |
|---|---|---|
| Mesin ini | beberapa proses Python dengan port berbeda | paling murah, cocok untuk 2 sampai 5 tenant |
| VPS kecil | satu proses per tenant, diatur systemd atau PM2 | lebih tahan mati lampu, perlu biaya bulanan |
| Panel Kroombox | satu site per tenant, satu proses per site | **belum dipastikan** panel mendukung proses Python berjalan lama, karena yang terbukti di sana Node dan PHP. Ini harus diuji sebelum dipakai |
| Docker | satu kontainer per tenant, satu volume per tenant | isolasi paling rapi, tapi menambah lapisan yang harus dirawat |

### 11.4 Yang didapat

| Keuntungan | Kenapa penting |
|---|---|
| Isolasi terbukti, bukan dijanjikan | tenant lain tidak bisa membaca berkas karena beda proses dan beda folder, bukan karena kode memeriksa |
| Satu tenant mati tidak menjatuhkan yang lain | proses terpisah, jadi kegagalan terkurung |
| Tidak perlu kode multi-tenant | tidak ada `if tenant == ...` di dalam logika kerja, jadi lebih sedikit celah |
| Tagihan gampang dibuktikan | satu folder satu `events.jsonl` satu meteran |
| Kustomisasi per tenant bebas | satu tenant boleh punya format atau templat berbeda tanpa mengganggu yang lain |
| Rollback per tenant | satu tenant bisa dikembalikan ke versi lama tanpa menyentuh yang lain |

### 11.5 Yang dibayar

| Biaya | Besarnya |
|---|---|
| Pemakaian memori | satu proses Python untuk kantor seperti ini kira-kira 40 sampai 90 MB. Sepuluh tenant berarti di bawah 1 GB |
| Perawatan update | satu perintah dipasang ke N folder. Perlu skrip, bukan kerja manual |
| Pemantauan | N alamat kesehatan, bukan satu. Perlu satu pemantau yang membaca semuanya |
| Pencadangan | N folder, N jadwal |
| Versi bisa melenceng | tenant A di versi 3, tenant B di versi 2, dan itu harus terlihat, bukan diam-diam |
| Biaya hosting | naik seiring jumlah tenant, karena proses dan ruang tidak dipakai bersama |

### 11.6 Cara isolasi dibuktikan

Isolasi bukan perasaan aman, tapi uji yang bisa dijalankan.

| Uji | Cara | Lulus bila |
|---|---|---|
| berkas | dari proses tenant A, coba baca folder tenant B | ditolak oleh sistem berkas atau tidak ada jalur |
| kredensial | coba pakai kunci tenant B di proses tenant A | panggilan model gagal 401 |
| port | akses port tenant B dari alamat tenant A | tidak bisa, karena alamat berbeda |
| biaya | bandingkan meteran dua tenant | tidak ada token tenant B di meteran tenant A |
| proses | hentikan tenant A | tenant B tetap melayani, dan pemantau mencatat A mati |

### 11.7 Pemantau lintas tenant

Admin tetap butuh satu layar untuk semua tenant. Karena instance terpisah, pemantau membaca dari luar, bukan menyentuh data di dalam.

| Yang dibaca | Cara | Isi |
|---|---|---|
| kesehatan | `GET /health` per tenant | hidup atau mati, versi kode, waktu mulai |
| angka ringkas | `GET /metrics` per tenant, hanya hitung | jumlah shift, biaya hari ini, antrean, insiden |
| audit | berkas audit per tenant | perubahan konfigurasi |

**Aturan pemantau.** Hanya baca. Tidak ada jalur untuk menulis, menyetujui, atau memindahkan data tenant dari layar pemantau. Kalau pemantau butuh menghentikan satu agent, itu perintah operasi yang tercatat, bukan perubahan isi.

### 11.8 Kapan memilih yang mana

| Kondisi | Pilihan |
|---|---|
| 2 sampai 10 organisasi, dan kamu serius menjual | **satu instance per tenant** |
| Satu organisasi saja untuk waktu lama, penjualan belum pasti | satu instance, struktur tetap berlapis tenant |
| Puluhan organisasi kecil dengan paket murah | satu instance bersama, dengan uji isolasi ketat |
| Ada kebutuhan kepatuhan atau data tidak boleh sebangun | satu instance per tenant, tanpa pilihan lain |

**Rekomendasi untuk gelombang pertama.** Satu instance per tenant, dijalankan di satu mesin atau satu VPS kecil, dengan pemantau terpisah yang hanya membaca. Alasannya, pada tahap ini kamu menjual kepercayaan, dan isolasi yang bisa dibuktikan dengan uji lebih mudah dijual daripada janji bahwa kodenya sudah memeriksa tenant dengan benar.

**Yang tetap harus berlapis tenant walaupun instance terpisah.** Jalur `tenant/<slug>/`, id berlapis slug, dan konfigurasi per tenant. Kalau nanti ternyata harus pindah ke satu instance bersama, perpindahannya hanya soal proses, bukan soal membongkar kode.

---

## 12. Yang belum diputuskan

1. Tempat menjalankan instance per tenant: mesin ini, VPS kecil, atau panel Kroombox kalau proses Python berjalan lama terbukti didukung di sana.
2. Canva hanya punya satu akun sekarang. Untuk organisasi lain, mereka perlu akun sendiri, atau kantor memakai satu akun tim dengan brand kit berbeda per tenant. Yang kedua rawan tercampur.
3. Gerbang model dipakai bersama atau per tenant. Kalau bersama, kuota satu tenant bisa dipakai tenant lain.
4. Apakah tenant boleh membawa kunci model sendiri, atau wajib lewat gerbang platform.
5. Berapa paket yang dijual, dan apa pembedanya selain jumlah karyawan dan batas token.
6. Siapa yang bertanggung jawab kalau satu tenant membalas orang di internet dan menimbulkan masalah, platform atau tenant.

---

## Terkait

- [[Peta Kantor jagoai-virtual]] denah, state, dan perilaku visual
- [[PRD jagoai-virtual]]
- [[Brief Karyawan jagoai-virtual]]
- [[Rincian Tugas jagoai-virtual]]
- [[Alur Kerja jagoai-virtual]]
- [[jagoai-virtual]] catatan jangkar proyek
