---
project: jagoai-virtual
tipe: panduan
status: draf
tanggal: 2026-11-02
---

# jagoai-virtual

Kantor virtual pixel-art 2D yang menjalankan **tim sosial media JagoAI** berisi agent AI, lalu menampilkan kerja mereka sebagai kantor yang bisa dilihat dan diputar ulang. Semua model lewat satu gerbang sendiri, `https://9router.jagoai.dev/v1`.

Kode berjalan sejak 3 November 2026 (Fase 0, 1, dan papan Fase 2). Catatan ini tetap memuat perancangan sampai tingkat yang bisa dieksekusi.

## Keadaan sekarang

| Hal | Isi |
|---|---|
| Kode | berjalan, HEAD `d7abcca` 4 November 2026 plus perubahan fork Studio yang belum di-commit (`admin/`, `app/server.py`, `deploy/`), 299 uji lulus |
| Cakupan | **tim sosmed, JagoAI sebagai organisasi pertama**, disiapkan berlapis tenant |
| Jabatan | 10 karyawan, 10 meja tetap dari 12 |
| Dokumen | sembilan catatan di folder ini, `PRD jagoai-virtual.md` jadi induk |
| Berkas sumber rencana | `C:\Salman\AI Agent\.hermes\plans\2026-11-02_*` (arsip versi 0.1) |
| Langkah berikutnya | rekaman shift, penilaian mutu oleh Omar, desain dan video (Fase 2 baru selesai 3 November 2026) |
| Repo | `C:/Salman/PROYEK/jagoai-virtual`, publik di GitHub Salmanridhwan/jagoai-virtual |
| Fase 0 | **selesai 2 November 2026**, 40 uji lulus, gateway tiruan tanpa kunci |
| Selisih dari naskah | konfigurasi `office.toml` bukan `office.yaml`, karena `tomllib` ada di stdlib |
| Kunci gerbang | `tenant/jagoai/.env` terisi (3 November 2026), `python -m app.cli models` sudah dijalankan |
| Biaya | keras di gerbang: `batas_harian_tenant = 4200000`, `batas_shift = 20000` per karyawan; lunak: `rencana_token_harian` 300.000-500.000 per jabatan. Pemakaian 3 November di `tenant/jagoai/events.jsonl`: 69 event, 5.806 token masuk + 13.690 keluar |

## Hasil uji gerbang, 3 November 2026

| Hal | Hasil |
|---|---|
| Model terdaftar | 124 |
| Model yang benar-benar membalas teks | **7** |
| 503 | 72 |
| 400 | 30 |
| 410 | 6 |
| 429 | 1, batas waktu 1 |

**Yang melayani:** `cbai/glm-5v-turbo`, `cbai/glm-5.2`, `cbai/kimi-k2.6`, `cbai/kimi-k2.5`, `cbai/glm-5.1`, `cbai/minimax-m3`, `kc/nvidia/nemotron-3-ultra-550b-a55b:free`.

**Bentuk balasan.** Gerbang selalu membalas `text/event-stream` walaupun diminta `stream: false`. Klien wajib merakit potongan `data:` sendiri.

**Model yang dipakai.** Nadia dan Rian memakai `cbai/kimi-k2.6`, `maks_token = 1400`. Di bawah 900 jawaban terpotong di tengah kalimat.

**Cacat yang ditemukan saat uji.** Model mengarang angka di luar brief, contohnya "12.000+ pemula", padahal brief melarang mengarang angka. Brief di prompt tidak menegakkan apa pun, jadi angka karangan lolos. Pemeriksa wajib belum dibangun.

## Fase 1, kanvas pertama

| Bagian | Keadaan |
|---|---|
| Peta event ke state | selesai, `app/state.py`, 9 uji |
| Server kantor | selesai, `app/server.py`, `/`, `/api/state`, `/api/health` |
| Kanvas | selesai versi kasar, kotak warna, bukan sprite |
| Sepuluh karyawan | semua ada di `office.toml`, masing-masing punya brief sendiri |
| Penjaga keluaran | selesai, `app/penjaga.py`, identitas, tahun, angka, larangan brief, topik |
| Penjadwal | selesai, `app/jadwal.py` dan `app/penjadwal.py`, delapan slot harian |
| Batas ambient | maksimal tiga karyawan `coffee`, sisanya `idle` |

**Penjadwal.** Slot di `tenant/jagoai/jadwal.toml`, catatan di `state/jadwal.json`. Slot lewat 180 menit ditandai terlewat dan tidak dikejar. Uji nyata 4 November 2026 pukul 07:05 menjalankan Vera, 44 token masuk dan 190 keluar, tercatat `selesai`. Catatan uji itu sudah dibuang supaya jadwal sebenarnya tidak terhalang.
| Perbaikan otomatis | satu kali, hanya untuk pelanggaran yang bisa dipastikan |

**Pembagian tegas.** `identitas`, `tahun`, `angka`, dan `larangan_brief` menghentikan dan memicu satu perbaikan, karena bisa dipastikan dari pola. `topik` hanya peringatan, karena ia menebak dari kata kunci tugas dan bisa salah; balasan yang melanggar topik dicatat dan perlu ditinjau, tidak dibuang.
| Papan kerja | selesai, `app/papan.py` dan `app/tugas.py`, tiga kolom |
| Rian | menghasilkan `keluaran/jadwal/<pekan>.json`, empat slot |
| Nadia | menghasilkan `keluaran/naskah/<pekan>/<tanggal>-<slug>.md` |
| Desain feed | selesai, `app/desain.py`, 7 slide carousel 1080x1350 |
| Periksa desain | margin 64, zona bawah 120, kontras minimal 4,5:1, diukur dari piksel |
| Canva | aset PDF terunggah, file id `oAHZ3jbIyMo`, tercatat di `keluaran/desain/<tanggal>/canva.json` |
| Video | selesai, `app/video.py`, 1080x1920 dan 1080x1080, 28 detik |
| Periksa video | resolusi, durasi 15 sampai 60 detik, h264, faststart, audio, lewat ffprobe |
| Tinjauan mutu | selesai, `app/omar.py`, dua lapis, status lulus, tolak, atau manual |
| Jalur percakapan | selesai, `app/percakapan.py`, saring Bayu dan draf Sinta |
| Persetujuan | selesai di tingkat draf, mengubah status dan mencatat `disetujui_oleh` |
| Paket persetujuan | selesai, `app/mira.py`, siap, tertahan, dan menunggu keputusan |
| Antrean unggah | selesai, `app/antrean.py`, hanya dari yang disetujui |
| Laporan pekan | selesai, `app/vera.py`, markdown dari berkas dengan tabel sumber |
| Mode data | selesai, `app/data.py`, lima tabel, ekspor CSV dan JSON, `/data` |
| Peran dan kontrol | selesai, `app/peran.py`, admin tidak boleh menyetujui isi, `/kontrol` |
| Pixel dan tema waktu | selesai, sprite matriks di `web/index.html`, empat tema jam |
| Rekaman shift | selesai, `app/rekam.py`, dua mode, `/api/rekam` |
| Gerbang kirim | selesai, `app/kirim.py`, tiga pagar, catatan tiap percobaan |
| Belum ada | token kanal, pengirim API sungguhan, data jangkauan, model vision |

**Aturan dari pemilik, 3 November 2026.** Konten yang akan dikirim sungguhan ke kanal harus disetujui pemilik lebih dulu. Untuk saat ini hanya yang sudah disetujui yang boleh masuk kanal sungguhan.

**Bukti nyata.** `kirim --tanggal 2026-11-03 --id sampel-1 --oleh salman` ditolak dengan alasan `token threads belum ada` dan kode 12, dicatat sebagai `tertahan`. Percobaan yang sama dengan `--peran admin` ditolak kode 11. Tidak ada event `published` yang ditulis karena tidak ada kiriman yang berhasil.

**Keputusan.** Penolakan dicatat sebagai percobaan, bukan dibuang, supaya terlihat bahwa gerbang bekerja dan bukan hanya tombol yang tidak ada.

**Hasil nyata 3 November 2026.** Rekaman 3 November berisi 86 event dan 86 bingkai mode peristiwa. Urutan nyata terbaca: 17:33:43 Nadia `walk` saat `shift_start`, 17:33:47 `think` saat `llm_call`, 17:33:47 `sit` saat `shift_end`.

**Keputusan.** Mode `peristiwa` dijadikan bawaan rekaman karena data nyata berjarak jam, bukan menit. Dengan mode `jam` langkah lima menit, sebagian besar bingkai hanya menampilkan kopi, yang benar tetapi tidak berguna untuk melihat pekerjaan.

**Cacat yang ditemukan saat mengerjakan rekaman.** `DURASI_MIN` untuk `type` hanya 1,5 detik, jadi pekerjaan menulis menghilang hampir seketika dan kantor tampak diam padahal ada yang menulis. Ditahan menjadi 30 detik, dan alasannya dicatat di docstring `app/state.py`.

**Hasil nyata 3 November 2026.** `data --cocokkan` untuk pekan 2 November dan 9 November menghasilkan selisih nol. Angka `kontrol` untuk JagoAI: 15.998 token, galat 0. Peran pengguna ditolak saat mencoba `kontrol` dengan kode keluar 11, dan admin ditolak saat mencoba menyetujui konten.

**Keputusan.** Angka mode data tidak dihitung ulang dengan rumus sendiri, tetapi diambil dari fungsi yang sama dengan Vera, lalu dibandingkan lewat `cocokkan`. Dua rumus berbeda untuk angka yang sama cepat atau lambat akan berbeda, dan perbedaan itu akan tampak seperti kebohongan.

**Hasil nyata 3 November 2026.** Laporan pekan 2 November mencatat 15.998 token, antrean masuk 1 dan ditolak 1, percakapan calon 2 draf 2 disetujui 1. Laporan pekan 9 November mencatat naskah 1, desain lulus 1, video 2, tinjauan tolak 1. Jangkauan ditulis belum ada data di kedua laporan karena `data/jangkauan.csv` tidak ada.

**Keputusan.** Token dihitung hanya dari event `llm_call`, bukan `shift_end`, karena `shift_end` memuat ulang total yang sama dan akan menghitung ganda. Ada uji khusus untuk itu.

**Hasil nyata 3 November 2026.** Konten 9 November tertahan di paket Mira karena Omar menolak, dan antreannya kosong dengan alasan `status tinjauan tolak`. Untuk jalur percakapan, satu draf yang sudah disetujui masuk antrean dengan status `siap_unggah_manual` karena token Instagram belum ada, dan satu draf yang belum disetujui ditolak dengan alasan `status menunggu_persetujuan, bukan disetujui`.

**Bukti aturan inti.** Tidak ada jalur masuk antrean selain persetujuan manusia. Konten yang ditolak Omar tetap ditolak walau berkas persetujuan dibuat manual, karena antrean memeriksa ulang status tinjauan, bukan hanya keberadaan tanda setuju.

**Hasil nyata 3 November 2026.** Dari enam baris sampel, Bayu meloloskan dua dan menarik empat dengan alasan yang berbeda: di luar bidang, terlalu pendek, tanpa tautan asal, kanal tidak aktif. Sinta menulis dua draf, keduanya berhenti di `menunggu_persetujuan`. Satu draf disetujui atas nama salman, dan percobaan menyetujui ulang ditolak dengan pesan jelas.

**Temuan.** Draf untuk penanya pemula menyarankan HTML/CSS murni, padahal JagoAI menjual no-code untuk pemula. Isinya tidak melanggar penjaga, tetapi meleset dari posisi produk. Inilah alasan persetujuan manusia tetap dipertahankan, bukan diganti pemeriksa otomatis.

**Hasil tinjauan nyata 3 November 2026.** Omar menolak naskah 9 November karena tiga klaim tanpa dasar: `Free plan sudah cukup untuk portfolio pribadi`, `Gratis hingga tiga site`, dan `AI bisa bantu generate site dari jawaban singkat`. Penjaga angka juga menangkap `tiga site` dan `Satu halaman` yang tidak ada di brief. Status akhir `tolak`, event `review_fail` tercatat.

**Temuan tentang alat sendiri.** Percobaan pertama Omar memilih berkas `video-1x1.mp4` lalu melaporkan resolusinya salah, padahal berkas 9:16 juga ada. Pemilihan berkas diperbaiki agar mengikuti rasio yang diminta, dan ujinya ditambahkan.

**Temuan 3 November 2026, video pertama.** Video 9:16 berdurasi 28 detik, h264 dan aac, `moov` di awal berkas, 382 KB, lulus semua periksa. Audio kosong karena belum ada rekaman maupun suara sintetis, jadi kenyaringan tidak dilaporkan sebagai angka. Video 1:1 juga lulus, 291 KB.

**Temuan 3 November 2026, desain pertama.** Pemeriksa menemukan dua pelanggaran pada gambar buatan sendiri: margin kiri 61 piksel dan teks masuk zona bawah sehingga sisanya 34 piksel. Keduanya diperbaiki di penggambar, bukan di laporan: teks digeser 8 piksel ke dalam dan kaki slide dipindah ke atas zona bawah. Sesudah perbaikan, tujuh slide lulus dengan margin 64 dan zona bawah 126.

**Batas yang perlu diakui.** Warna brand kit Canva tidak bisa dibaca lewat MCP, jadi palet masih sementara. Unggahan ke Canva menjadi aset PDF di pustaka, bukan desain yang bisa disunting per elemen, karena jalur itu butuh templat merek atau unggahan per gambar.

**Temuan 3 November 2026, jadwal pertama.** Percobaan pertama Rian menghasilkan jadwal yang sah bentuknya tetapi di luar bidang: lipat baju, laundry, label perawatan. Penyebabnya bukan model, tetapi brief Rian tidak pernah menyebut bidang JagoAI. Brief dinaikkan ke versi 2 dengan bidang produk, `[merek]` ditambahkan ke `office.toml`, dan penjaga bidang di `tugas.rian` menolak jadwal yang lebih dari separuh topiknya keluar bidang. Percobaan kedua menghasilkan topik yang benar.

**Temuan 3 November 2026.** Dari sepuluh shift uji, tiga karyawan keluar peran: Omar menyebut diri asisten AI, Vera menyebut asisten coding, Dewi menyebut CodeBuddy. Penjaga keluaran menangkap Omar dan Dewi pada percobaan pertama dan perbaikan berhasil. Mira tidak melanggar identitas, tetapi sasarannya melenceng dari brief sosmed, jadi masalah kepatuhan brief belum tertangkap.

Menjalankan: `python -m app.server --port 4500`, lalu buka `http://127.0.0.1:4500`.

Aturan yang sudah ditegakkan: state berasal dari event nyata, `blocked` tidak lepas karena waktu, dan karyawan tanpa event digambar tidur alih-alih berpura-pura bekerja.
## Penjaga biaya

| Lapis | Sifat | Angka |
|---|---|---|
| `batas_tenant` | keras, sebelum panggilan | 4.200.000 token per hari per organisasi |
| gelembung panggilan | keras, sebelum panggilan | 12 panggilan per 10 menit per karyawan |
| `batas_shift` | keras, sesudah panggilan | 20.000 token per shift |
| `rencana_token_harian` | lunak, untuk laporan | 500.000 Nadia, 450.000 Rian |

Alasan: dari 23 panggilan uji, rata-rata 248 token per panggilan. Batas harian 500.000 baru tersentuh setelah sekitar 2.013 panggilan, sehingga ia bukan penghemat biaya melainkan penghambat kerja. Yang benar-benar berbahaya adalah jerat pengulangan, dan itu ditangkap penjaga panggilan.

Kalau shift ditunda, ada event `shift_tertunda` dengan alasan `batas_tenant`, `gelembung_panggilan`, atau `batas_shift`. Slot tidak ditinggal setengah jadi, ia dikembalikan ke antrean.
## Peran dan mode

| Hal | Isi |
|---|---|
| Peran | pengguna dan admin, dipisah tugas |
| Admin | memantau semua, mengubah batas dan model, tanpa hak menyetujui kiriman |
| Pengguna mode 1 | Kantor, kanvas visual dan rekaman |
| Pengguna mode 2 | Data, lima tabel dengan saringan dan ekspor |

## Dua jalur kerja

| Jalur | Sifat | Keluaran |
|---|---|---|
| Konten | terjadwal, siklus mingguan | video `ffmpeg`, aset feed Canva, caption, antrean unggah |
| Percakapan | real time, reaktif | calon percakapan Threads, draf balasan, bukti kirim |

Sepuluh karyawan pembagiannya, Mira kepala, Rian jadwal, Nadia naskah, Dewi desain feed, Doni sunting video, Omar tinjau mutu, Bayu cari percakapan, Sinta susun balasan, Kiki jadwalkan dan unggah, Vera ukur.

## Batas yang disengaja

1. Tidak ada unggahan atau balasan tanpa persetujuan manusia. Mira hanya menyaring dan mengurutkan.
2. Unggah hanya ke kanal yang punya token API resmi. Kalau belum ada, berhenti di antrean.
3. Maksimal 20 balasan per hari per akun, jeda minimal 3 menit, dua balasan dengan kemiripan di atas 85 persen ditolak.
4. Video dinilai dua lapis, teknis dengan `ffmpeg` 8.1.1 dan visual dari enam bingkai kalau ada model vision. Aset feed dinilai dengan margin, kontras, dan jumlah slide, tanpa butuh model vision.
5. Angka engagement dibaca dari berkas manual. Kalau kosong, laporan berbunyi "data belum tersedia".
6. Brief berasal dari arahan pemilik. Usulan mandiri berstatus `usulan` dan tidak menggerakkan produksi sampai disetujui.
7. Bahan dari manusia masuk lewat CDN `cdn.kroombox.com` dengan hash, bukan salin manual. Berkas di atas 1 MB memakai jalur berkas besar.
8. Setiap agent punya brief tetap yang bisa diperbarui kapan saja, tetapi tidak boleh melonggarkan aturan global dan tidak boleh diubah oleh agent itu sendiri.
9. Admin tidak bisa menyetujui publikasi. Pengguna tidak bisa mengubah kunci gerbang dan batas biaya.

## Keputusan yang mengikat

| # | Keputusan | Alasan |
|---|---|---|
| D-1 | Penggerak, bukan pengamat | Model hanya lewat gerbang sendiri |
| D-2 | Pixel-art 2D | Selesai dalam hari, bukan minggu |
| D-3 | Kerja nyata di inti, ambient di tepi | Menghindari label teater |
| D-4 | Dipakai sendiri dulu | Bukti pemakaian sebelum dipoles |
| D-5 | Sumber event runtime sendiri dan dua papan kerja | Claude tidak dipakai lagi |
| D-6 | Transport SSE | Cukup dengan server Python standar |
| D-7 | Tanpa basis data, JSONL dan berkas keluaran | Bisa diperiksa tanpa kantor |
| D-8 | 12 meja satu lantai | 9 terpakai |
| D-9 | Satu gerbang `9router.jagoai.dev` | Satu titik kunci dan ukur biaya |
| D-10 | Kunci dari `.env` lokal | Vault mudah tersinkron |
| D-11 | Model per karyawan, tiga kelas | Ekonomi sampai kuat |
| D-12 | Anggaran token harian | Kuota bisa habis dalam semalam |
| D-13 | Cakupan tim sosmed | Kerjanya punya siklus harian dan keluarannya berkas |
| D-14 | Balasan selalu lewat persetujuan | Risiko pembatasan akun dan salah bicara atas nama produk |
| D-15 | Unggah hanya lewat API resmi bertoken | Jalur peramban merusak akun |
| D-16 | Video dinilai teknis plus sampel bingkai | Model teks tidak bisa menonton |
| D-17 | Aset feed di Canva dengan brand kit `kAFZwmwOCR0` | Merek tetap dan tata letak tidak diperdebatkan per slot |

## Gerbang model

| Uji | Hasil |
|---|---|
| `GET /` | 307 ke dashboard, hidup |
| `GET /v1/models` tanpa kunci | 401 `API key required for remote API access` |
| Catatan | Cloudflare menolak UA bawaan Python dengan kode `1010`, UA wajib eksplisit |

## Yang belum diputuskan

1. Kanal pertama, Threads, Instagram, atau TikTok.
2. Apakah akun Threads JagoAI sudah punya akses API resmi. Tanpa itu, jalur percakapan berhenti di draf.
3. Model vision dan model transkripsi belum dipastikan ada di gerbang.
4. Batas 20 balasan per hari masih usulan.
5. Nama sembilan karyawan masih usulan.
6. Batas token harian masih usulan.

## Fork Studio, 4 November 2026

| Hal | Isi |
|---|---|
| Halaman Tenants | rute SvelteKit `admin/apps/web/src/routes/tenants/+page.svelte`, menu sidebar `Tenants` dengan `nav_tenants` di 12 bahasa |
| Halaman lama | `web/tenants.html` dihapus. Kantor sekarang 302 dari `/tenants` ke `studio_url + /tenants`, dan `/api/kontrol` tetap di kantor |
| Uji | 299 uji `unittest` lulus, termasuk uji pengalihan `/tenants` |
| Citra | `jagoai-studio/openpost:lokal` **terbentuk 4 November 2026**, 466 MB biner, dan wadah `jagoai-studio-openpost` sudah memakai citra itu (`healthy`) |
| Hasil periksa | `/tenants` di host `studio.localhost:8088` menjawab 200 `text/html` 7.460 bita, `/api/v1/ready` menjawab `ready` dengan `database: ok`, `/api/kontrol` menjawab JSON dengan kunci `studio` (state nyata: `siap: false`, alasan `belum diisi: JAGOAI_OPENPOST_TOKEN, openpost.ruang_kerja di office.toml`) |
| Rencana | `C:\Salman\AI Agent\.hermes\plans\2026-11-04_1411-fork-studio-tenants-jagoai-virtual.md` |
| Berkas baru | `admin/deploy/docker/Dockerfile.studio`, `deploy/build-studio.sh`, `deploy/build-web-lokal.sh`, halaman tenants |

**Halaman hitam kosong, 4 November 2026, dan penyebabnya.** Studio sempat tampil hitam total tanpa satu baris galat di server. Galat sebenarnya hanya terlihat di konsol peramban: `TypeError: (void 0) is not a function` di `nodes/0.*.js` pada `get label()` sidebar. Sebabnya langkah `paraglide-js compile --output-structure message-modules` menghasilkan `messages/_index.js` 0 bita dan 2.194 dari 10.379 modul pesan 0 bita kalau ditulis dari Windows. Akibatnya `import * as m` kosong, semua label `m.nav_*()` menjadi `undefined`, dan komponen sidebar mati sebelum halaman pertama tergambar. Perintah yang sama di dalam wadah Linux (menulis ke folder repo yang di-mount) menghasilkan `_index.js` 518.416 bita dan nol berkas kosong. Sekarang langkah i18n dijalankan lewat `docker run oven/bun:1.3.11` di `deploy/build-web-lokal.sh`, dengan pemeriksa yang menggagalkan build kalau hasilnya masih kosong. Sesudah build ulang, halaman memuat normal dan menampilkan layar `Sign In` Studio.

**Temuan build citra, 4 November 2026.** Empat hal menghabiskan waktu dan sudah ditulis sebagai komentar di `deploy/build-studio.sh`:

1. `sh -lc` di citra `golang:alpine` mengembalikan `go: not found` karena shell login membuang PATH. Pakai `sh -c` dengan `export PATH=/usr/local/go/bin:$PATH`.
2. Pemeriksa kebaruan hasil frontend memakai `find -newer` ke seluruh `admin/packages`, dan pohon `node_modules` di Windows membuat langkah itu berjalan belasan menit. Sekarang `node_modules`, `.svelte-kit`, `build`, dan `.turbo` dipangkas, dan ada `LEWATI_FRONTEND=1` untuk melewatinya.
3. `go build` dengan delapan inti gagal di langkah `//go:embed` (`read internal/memes/catalog/templates/box/default.gif: cannot allocate memory`) karena RAM fisik mesin hanya 6 GB dan wadah mendapat 2,9 GB. Dengan `GOFLAGS=-p=1`, `GOMAXPROCS=2`, dan `GOGC=40` build selesai dalam sekitar 20 menit dengan puncak 690 MB. Cache modul dan build disimpan di volume `jagoai-studio-gomod` dan `jagoai-studio-gocache`.
4. `docker build` di mesin ini tidak menerima jalur gaya MSYS (`/c/...`) untuk konteks maupun `-f`, sedangkan `docker run -v` masih menerimanya. Konteks harus `C:/...` dari `cygpath -m`. Konteks sementara tinggal di `.citra-kerja/` (masuk `.gitignore`), bukan `/tmp` yang tidak terlihat Docker Desktop.

**Keputusan.** Halaman Tenants hanya punya satu implementasi, di dalam Studio. Alasannya, halaman HTML tiruan sebelumnya memakai sidebar palsu yang tautannya mati, dan itu melanggar aturan "tidak ada tautan yang tidak melakukan apa pun". Konsekuensinya setiap perubahan halaman harus membangun ulang citra, karena tidak ada hot reload di dalam wadah.

**Pembagian jalur di Caddy.** `/api/kontrol` ke kantor, `/tenants` ke Studio, sisanya ke kantor kecuali host `studio.localhost` yang seluruhnya ke Studio. Kantor mengalihkan `/tenants` supaya tidak ada dua kebenaran.

## Studio pindah ke localhost:8080 dan pendaftaran app Meta, 5 November 2026

Alamat kanonis Studio sekarang `http://localhost:8080`, bukan `studio.localhost:8088`. Alasannya OAuth Meta menolak redirect ke subdomain lokal, sedangkan `http://localhost` diterima untuk app mode pengembangan. Caddy memegang port 8080 (`/api/kontrol` ke kantor, sisanya ke OpenPost), dan port 8080 di layanan `openpost` tidak dipublikasikan langsung. Konsekuensinya sesi login lama di `studio.localhost` tidak berlaku dan `/api/kontrol` sempat 404 sebelum Caddy dipasang di depan port itu.

App Meta yang dibuat: `JagoAI Studio`, app ID `1395075909077222`, Threads App ID `1807632900281990`. `THREADS_CLIENT_ID` dan `THREADS_CLIENT_SECRET` sudah masuk `.env.openpost`, dan log boot OpenPost mencatat `Registered provider adapter: threads`. Use case Instagram (`Kelola pesan & konten di Instagram`) sudah ditambahkan, dan app ini memakai jalur Unified login karena Instagram login tidak tersedia untuk app baru.

Sisa untuk Instagram: App Secret dari Pengaturan aplikasi, Dasar, lalu didaftarkan sebagai provider app di OpenPost (`OPENPOST_PROVIDER_APPS`) bersama redirect `http://localhost:8080/api/v1/accounts/instagram/callback`, dan akun Instagram Business harus tertaut ke halaman Facebook. Publikasi media ke Instagram dan Threads juga menuntut `OPENPOST_MEDIA_URL` yang bisa diakses publik, bukan localhost.

Kedua provider sekarang terdaftar. `.env.openpost` memuat `OPENPOST_PROVIDER_APPS` berisi satu entri provider `instagram` (client_id `1395075909077222`, redirect `http://localhost:8080/api/v1/accounts/instagram/callback`) di samping pasangan `THREADS_CLIENT_ID` dan `THREADS_CLIENT_SECRET`. Setelah wadah dijalankan ulang, log boot mencatat adapter `threads` dan `instagram`, dan `printenv` di dalam wadah mengonfirmasi ketiga variabel terbaca. Provider app dari env tidak masuk tabel `provider_apps`, jadi membuktikan status siap lewat basis data tidak bisa, dan tombol Connect di halaman Accounts adalah uji akhirnya.

Dua jebakan saat mengambil kredensial Meta. Halaman `Pengaturan aplikasi, Dasar` hanya terbuka lewat URL `/apps/<id>/settings/basic/?business_id=<id bisnis>`, tanpa `business_id` konsol mengalihkan ke halaman kasus penggunaan. Menekan `Tampilkan` pada Kunci Rahasia memicu modal "Masukkan Kembali Kata Sandi Anda", dan itu harus diketik pemilik akun, bukan agent. Nilai rahasia diambil lewat papan klip lalu ditulis langsung ke `.env.openpost` dengan skrip PowerShell, tanpa pernah dicetak ke chat.

## Dinding izin Instagram, 5 November 2026

Klik Connect Instagram berhenti di layar Meta dengan `Invalid Scopes: business_management, instagram_basic, instagram_content_publish, instagram_manage_comments, instagram_manage_messages, instagram_manage_insights, pages_show_list, pages_read_engagement, pages_read_user_content, pages_manage_metadata`. Artinya app belum memegang satu pun izin Facebook Login, bukan salah isian di OpenPost. App baru dipaksa memakai Unified login, dan izinnya harus ditambahkan dulu di halaman `Kasus penggunaan, Instagram API, Izin dan fitur` lewat tombol `+ Tambahkan` per izin.

Wizard `Facebook Login for Business, Konfigurasi, Buat konfigurasi` sudah dicoba sampai langkah Izin (nama `JagoAI Instagram`, variasi Umum, token pengguna sistem, aset Halaman dan Akun Instagram wajib). Daftar izinnya kosong, pencarian `instagram` menjawab "Tidak ada hasil yang cocok", untuk token pengguna maupun token pengguna sistem. Konfigurasi itu tidak disimpan, jadi belum ada `config_id`.

Catatan alat yang penting untuk sesi berikutnya. Tabel izin Meta adalah DataGrid virtual yang membuat pohon aksesibilitas basi, dan tangkapan layar `capture` bisa mengembalikan "screen unchanged" padahal isinya berubah. Jangan menyimpulkan posisi baris dari pohon akses pada halaman ini. Kolom `Tindakan` berada di x 1507 sampai 1766 koordinat native, dan tombolnya selebar 159 piksel di x 1527, jadi klik tombol memakai x sekitar 1217 pada tangkapan 1455 piksel.

Hasilnya 5 November 2026: lihat bagian berikut.

### Hasil: izin ditambahkan satu per satu, 5 November 2026

Delapan izin berhasil ditambahkan lewat `+ Tambahkan`: `business_management`, `instagram_basic`, `instagram_content_publish`, `instagram_manage_comments`, `instagram_manage_messages`, `instagram_manage_insights`, `pages_show_list`, `pages_read_engagement`. Galat `Invalid Scopes` menyusut bertahap setiap kali dialog OAuth dimuat ulang: sepuluh, lalu enam, lalu empat, dan berhenti di dua.

`pages_read_user_content` dan `pages_manage_metadata` **tidak ada** di daftar use case Instagram API, jadi keduanya dicabut dari `instagramScopes()` di `platform/instagram.go`. Keduanya tidak dipakai kode mana pun, hanya ikut diminta. Perubahan itu menuntut build ulang biner, bukan sekadar restart.

Tiga hal yang mempercepat pekerjaan ini dan perlu diingat:

- Tabel `Izin dan fitur` **tidak berubah tampilan** sesudah `+ Tambahkan` ditekan. Baris baru berstatus `Siap untuk pengujian` hanya muncul setelah halaman dimuat ulang. Jangan menyimpulkan klik gagal dari tampilan yang sama.
- `Ctrl+F` tidak bisa menemukan baris yang belum dirender, karena tabelnya virtual. Hasilnya diam-diam "0/0", bukan petunjuk bahwa izinnya tidak ada.
- Tombol `+ Tambahkan` bisa dicari tanpa mata model: potong kolom kanan tangkapan layar (x 1090 sampai 1360), cari piksel teks biru (`b > 120 and b - r > 40 and b - g > 20`), kelompokkan per baris, lalu klik titik tengahnya. Dengan begitu peta baris ke tombol selalu tepat.




## Terkait

- [[PRD jagoai-virtual]]
- [[Roster Karyawan jagoai-virtual]]
- [[Buku Pegawai jagoai-virtual]]

## Threads menolak http, bukan salah isian, 5 November 2026

Galat yang dikirim user, `{"error_message":"Login Tidak Aman Diblokir: Anda tidak bisa mendapatkan token akses atau login ke aplikasi ini dari halaman yang tidak aman.","error_code":1349187}`, berasal dari `threads.com/oauth/authorize`, bukan dari OpenPost. Artinya Threads API menolak permintaan OAuth yang dimulai dari halaman `http://localhost`. Threads tidak punya pengecualian localhost seperti Facebook Login.

Perbaikan yang dipasang: Studio kini juga disajikan lewat HTTPS.

- `deploy/Caddyfile` mendapat blok `https://localhost:8443` dengan `tls internal`; isi layanannya sama persis dengan blok `:8080` (`/api/kontrol` ke `office:4500`, sisanya ke `openpost:8080`).
- `compose.jagoai.yml` memetakan `8443:8443` pada layanan `pintu`.
- `.env.openpost` diarahkan ke `https://localhost:8443` untuk `OPENPOST_APP_URL`, `OPENPOST_PUBLIC_URL`, dan `OPENPOST_MEDIA_URL`. Kunci terakhir itu sekaligus menghapus batas lama media lokal.
- Redirect Threads di app Meta diganti menjadi `https://localhost:8443/api/v1/accounts/threads/callback` lewat kolom URL Callback Alihkan, dan sudah tersimpan (terlihat sebagai chip yang bertahan setelah halaman dimuat ulang).

Bukti: `https://localhost:8443/api/v1/health` menjawab 200, `/accounts` 200, log boot mencatat adapter `threads` dan `instagram`, dan galat 1349187 hilang dari dialog OAuth.

Galatnya berganti menjadi `{"error_message":"Invalid Request: The user has not accepted the invite to test the app.","error_code":1349245}`. Itu berarti lapisan HTTPS sudah lolos dan sekarang akun Threads yang dipakai, `jagoai_`, belum terdaftar sebagai penguji app. Notifikasi Threads akun itu hanya berisi "profil Threads baru", bukan undangan penguji, dan daftar `Peran aplikasi → Peran → Lainnya → Penguji Threads` masih kosong.

Yang belum selesai dan siapa yang bisa menyelesaikannya: penambahan penguji Threads. Modal **Tambahkan Orang** di halaman peran hanya berisi pilihan peran tanpa kolom nama pengguna, jadi penambahan tidak bisa diselesaikan dari modal itu. Jalur yang benar adalah tombol **Tambah atau Hapus Penguji Threads** di halaman Pengaturan use case Akses Threads API, atau lewat Meta Business Suite karena app ini dikelola akun bisnis `Jagoai-virtual`.

Keadaan 5 November 2026 pukul 15:07, dibaca langsung dari halaman Peran aplikasi: penguji yang ditambahkan user tercatat sebagai **Penguji Instagram**, bukan Penguji Threads — `Johanes Darren — Administrator` dan `jagoai_... — Penguji Instagram — Menunggu persetujuan`, sedangkan filter `Penguji 0 of 50` (Threads) masih nol. Status "Menunggu persetujuan" berarti undangan belum diterima akun itu (`Instagram → Settings → Apps and websites → Tester invites`), bukan macet. Tabel `social_accounts` di OpenPost juga masih kosong, jadi belum ada akun apa pun yang benar-benar tersambung.

Catatan samping: selama Studio disajikan dari https, redirect Instagram yang terdaftar di app Meta masih `http://localhost:8080/api/v1/accounts/instagram/callback`. Connect Instagram perlu dijalankan dari `http://localhost:8080` atau daftar URI Instagram disesuaikan lebih dulu.
