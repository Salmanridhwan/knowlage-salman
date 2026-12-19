---
project: JagoAI Academy
tipe: serah-terima
status: aktif
tanggal: 2026-11-30
---

# Panel Admin — redesign Claude Code 24–27 Nov 2026

Catatan ini mencatat pekerjaan redesign panel admin `/admin` yang dikerjakan **Claude Code** pada
24–27 Nov 2026 (sebelumnya tidak tercatat di vault), status yang saya verifikasi ulang 30 Nov, dan
pekerjaan lanjutan yang sudah dikerjakan Hermes di hari yang sama.

## Dari mana buktinya

- Log sesi: `~/.claude/projects/-home-salman/f0efd328-1fbc-4790-a718-5f5654b31614.jsonl`
  (24 Nov 10:11 → 27 Nov 17:22, 663 Bash · 298 Read · 27 Write · 22 Edit).
- Memori proyek milik Claude: `~/.claude/projects/-home-salman/memory/jamy-project.md`.
- Repo: `~/Projects/Aplikasi/jagoai-academy`, branch `redesign/learner-ikut-landing`,
  commit terakhir `4805789a` (18 Nov 09:17) — **semua pekerjaan redesign belum di-commit**.

## Urutan pekerjaan (dari prompt manusia di log)

1. 24 Nov 10:13 — menilai submission yang belum dinilai, approve saja.
2. 24 Nov 10:16 — mulai redesign role admin, tone warna mengikuti landing/login; **kerjakan dari lokal
   dulu** (tanpa commit/push/deploy).
3. 24 Nov 10:41 → 11:21 — Dashboard dirombak total (bukan cuma warna): ringkasan untuk pimpinan,
   data dari `GET /api/admin/ringkasan-pimpinan` (`server/routes/adminLaporan.routes.ts`); lalu
   sidebar + navbar.
4. 24 Nov 14:26–14:34 — font disamakan dengan sidebar (Plus Jakarta Sans), role pengguna disamakan,
   lanjut halaman Notifikasi.
5. 24 Nov 14:44–15:03 — Analitik & Feedback, lalu Laporan Kelas.
6. 24 Nov 19:21–20:29 — Dashboard Kelas dipisah dari Laporan Kelas; Manajemen Pengguna (daftar,
   detail, tambah/ubah); filter peserta mitra; halaman tetap di tab yang sama saat refresh.
7. 25 Nov 06:24–07:45 — Mentoring (+ detail sesi/tentor), Manajemen Kursus, Jalur Belajar, Gradebook.
8. 25 Nov 11:06–13:25 — uji lokal, Manajemen Sekolah (pengelompokan nama sekolah + tautkan peserta).
9. 25 Nov 13:25 → 27 Nov — halaman mitra: Mitra (Tenants), Dashboard Mitra, Peserta Mitra,
   Kursus Mitra, Nilai & Progres; perbaikan error; berhenti 27 Nov 13:31.
10. 27 Nov 13:22–17:22 — Dashboard Mitra dibuat lebih detail dengan 5 grafik (status peserta, peserta
    aktif per minggu, progres per kursus, sebaran skor kuis, pendaftar baru per bulan). Claude
    melaporkan typecheck bersih, 596 tes lulus, tampilan desktop + HP rapi.

## Status yang saya verifikasi sendiri (30 Nov 2026)

- `npx tsc -p tsconfig.json --noEmit` → **exit 0**.
- `npm run build` → sukses (15,85 dtk, bundel `AdminApp-0AUuuBLv.js`).
- Tema `.admin-editorial` sekarang dipasang untuk **admin dan mitra**
  (`src/admin/AdminApp.tsx` → `temaLanding = peran === 'admin' || peran === 'mitra'`), jadi catatan lama
  "mitra sengaja tampil lama" sudah **usang**.
- 29 menu sidebar diukur satu per satu di browser (build lokal :3006): semuanya memakai kepala
  `admin-page-head` yang transparan (`backgroundColor rgba(0,0,0,0)`, `border 0px`, `radius 0px`)
  kecuali **Dashboard** yang memang memakai hero navy sendiri.
- Empat halaman mitra sudah ikut gaya baru (`admin-page-head` + `admin-card` + tombol pil).
- Situs produksi academy.jagoai.dev 200, tetapi **belum memuat pekerjaan ini** (belum commit/push/deploy).

## Yang saya kerjakan 30 Nov (lanjutan)

Judul halaman masih campur bahasa: kepala halaman berbahasa Inggris sementara menu, breadcrumb, dan
deskripsi berbahasa Indonesia (mis. header "Keuangan" vs judul "Finance & Transactions"). Diperbaiki:

- `src/locales/id/admin.json`: `finance.page.heading` → "Keuangan & Transaksi",
  `overview` → "Ringkasan", `generalLedger` → "Jurnal Umum", `liveEngine` → "Mesin keuangan langsung",
  `support.heading` → "Tiket Dukungan", `helpdeskSystem` → "Sistem bantuan", `filters.open` → "Terbuka",
  `kpi.activeTickets` → "Tiket aktif", `settings.page.heading` → "Pengaturan",
  `challenges.heading` → "Tantangan".
- `Content.tsx` → "Manajemen Artikel & Berita"; `Broadcast.tsx` → "Manajemen Broadcast & Pengumuman";
  `Gamification.tsx` → "Gamifikasi & Sertifikat" (+ tab: Lencana, Sertifikat, Merchandise, Penukaran
  Poin); `Marketing.tsx` → "Marketing & Afiliasi". Semuanya memakai `language === "id" ? … : …`
  sehingga tampilan EN tetap Inggris.
- Bukti: tsc exit 0, build sukses, dan pemeriksaan browser — ID: "Keuangan & Transaksi" /
  "Gamifikasi & Sertifikat" / tab "Lencana, Merchandise"; EN: "Finance & Transactions" /
  "Gamification & Certs" / tab "Badges, Merch". Tangkapan layar diperiksa, bukan hanya teks DOM.

## Lanjutan 30 Nov (sesi kedua): halaman yang belum di-redesign per halaman

Diukur di browser: 14 halaman sudah memakai `.admin-card` (hasil redesign per halaman) dan **12
halaman** hanya ikut lapisan pemetaan CSS — kartu lamanya (`bg-white border-2 border-slate-200
rounded-3xl`) masih ada di DOM. Itu sisa pekerjaan setelah mitra.

- Diganti ke `admin-card` + label kapital mono jadi kalimat biasa + tombol pil di: Konten, Keuangan
  (OversightView/LedgerView/BankRequestsView), Marketing, Broadcast, Events, Tiket Dukungan,
  Audit Log, Challenges, Gamifikasi, Panduan MCP, Pengaturan, plus subkomponennya (content/*,
  events/*, gamification/*, settings/*).
- Label Inggris jadi Indonesia: "Total artikel", "Artikel publik", "Artikel draf", "Kode Promo",
  "Ekspor CSV" (dua tempat di locale + tombol Gamifikasi).
- Verifikasi: `tsc` exit 0, `npx vitest run` 58 berkas / 596 tes lulus, `npm run build` sukses; di
  browser keempat halaman uji menunjukkan 0 kartu pola lama dan `admin-card` terpasang.
- **Progres per kursus** (Dashboard Mitra): batang bertumpuk 100% diganti **donat per kursus** +
  daftar 4 rentang bernilai (jumlah dan %), angka tengah = % tuntas, total peserta di kanan, baris
  "Semua kursus" dipisah garis putus-putus. Empat hue berbeda (bukan gradasi biru): tuntas `#00689d`,
  50–99% `#0f8f5f`, 1–49% `#d1611b`, belum mulai `#94a3b8`; dicek simulasi deuteranopia/protanopia
  (jarak warna terdekat ≥ 70). Tabel kecil (tombol di kanan kartu) ditambah kolom "% tuntas".
- Catatan proses: sapuan pertama sempat menyentuh 62 berkas `learner/`, `tentor/`, `discussion/`
  yang di luar lingkup. Sudah dikembalikan (195 baris persis dari diff git, 10 baris memakai varian
  border sebagai perkiraan terbaik); tidak ada `admin-card` tersisa di luar `src/admin`.

## 30 Nov (sesi ketiga): Peserta Mitra

- Endpoint baru `GET /api/mitra-saya/ringkas-peserta` (server/routes/mitra.routes.ts) →
  `{peserta, aktif, tuntas, belumMulai, sedang, rataProgres}` untuk seluruh peserta mitra; memakai
  `petaProgresPeserta()` yang sama dengan daftar, jadi kartu dan tabel tidak bisa berbeda.
  Data lokal Telkom DigiUP: 52 peserta, 20 tuntas, 11 belum mulai, 21 sedang, rata-rata progres 52%.
- Halaman `src/admin/pages/MitraPeserta.tsx` ditulis ulang: 4 kartu angka, pencarian pindah ke
  toolbar kartu (dengan tombol hapus), tabel dengan bar progres berwarna per rentang (hijau 100%,
  biru ≥50%, oranye 1–49%, abu 0%), pil status berpenanda, baris bisa diakses keyboard, dan panel
  detail baru (3 angka ringkasan, kartu per kursus dengan kuis/tugas, daftar materi diringkas 6 baris
  + tombol "Tampilkan N materi lainnya").
- Verifikasi: `tsc` 0, build sukses, 596 tes lulus; di browser 1440/1024/768 tidak meluber (tabel
  menggulir sendiri), paginasi "26–50 dari 52" dan pencarian "Jeli" → 1 hasil bekerja, warna bar
  terukur `rgb(15,143,95)` untuk 100%, `rgb(209,97,27)` untuk <50%, `rgb(148,163,184)` untuk 0%.

## 30 Nov (sesi keempat): Kursus Mitra

- Tabel tiga baris diganti kisi kartu: sampul 16:9 (gambar asli; fallback gradien navy + aksen per kartu
  karena `/uploads/course-media/*` tidak ikut di dump lokal), badge Terbit/Draf, kategori, judul utuh,
  durasi, dua kotak angka (Materi, Peserta), tombol "Lihat progres peserta" sejajar di bawah.
- Empat kartu angka: Jumlah kursus 3, Total materi 63, Pendaftaran peserta 59 (sengaja "pendaftaran",
  satu orang bisa ikut beberapa kursus), Kursus terbit 3.
- Tombol kartu menautkan `/admin/mitra-rekap?kursus=<id>`; `MitraRekap` membaca parameter itu sebagai
  state awal sehingga baris kursus langsung terbuka (diuji: baris "Peserta kursus (28 orang)" tampil).
- Helper bersama baru `src/admin/components/Indikator.tsx` (`warnaProgres`, `BarProgres`,
  `KartuAngka`); `MitraPeserta` sekarang mengimpor dari situ, jadi palet progres satu sumber.
- Verifikasi: `tsc` 0, build 18,88 dtk, 58 berkas / 596 tes lulus; 1440 tiga kartu 357×406 dengan
  tombol sebaris (top 727), 1024/768 dua kolom, 390 satu kolom, `scrollWidth == innerWidth` di semua
  lebar (tanpa geser horizontal).

## 30 Nov (sesi kelima): Nilai & Progres — seluruh bagian halaman

- Kartu angka: Kursus mitra 3, Pendaftaran 59 (34 sudah tuntas · 58%), Rata-rata progres 59% (dengan
  bar), Tingkat tuntas 58% (bar; berubah oranye + ikon Target bila ada tugas belum dinilai).
- Tabel "Rekap per kursus": header kecil rata kiri, angka terdaftar/tuntas/aktif rata kanan tabular,
  tuntas diberi pil persen berwarna (hijau 100%, oranye <50%), bar progres + angka + median, kuis
  "150× · rata 90 / 145 lulus · 5 belum", tugas dengan pil kuning "belum dinilai", chevron bulat.
- Baris bisa diakses keyboard (Tab, Enter/Spasi) dan `aria-expanded`; pengurutan di klien lewat
  pilihan "Pendaftar terbanyak / Progres terendah / Tingkat tuntas terendah / Judul A–Z".
- Panel peserta: strip ringkas (jumlah orang, tuntas, rata-rata, median), pencarian dengan tombol
  hapus, tabel peserta dengan pil status kursus, kuis "3× · rata 80 / terbaik 90 · lulus 3×", dan
  footer "Menampilkan 1 dari 7 peserta yang cocok dengan …".
- Di bawah 1280 px tabel 9 kolom diganti kartu per kursus (judul, 29 materi · 39% tuntas · median,
  bar progres, tiga kotak Terdaftar/Tuntas/Aktif, kuis & tugas, aktivitas), karena tabel selebar itu
  di 1024–390 hanya menyisakan kolom terpotong. Di 1440 tabel utuh tanpa geser (1102 px).
- Komponen `WadahGeser` (Indikator.tsx) menambahkan penanda "Geser tabel →" selama masih ada kolom
  tersembunyi; dipakai tabel rekap, tabel peserta di panel, dan tabel Peserta Mitra.
- Verifikasi: `tsc` 0, build 14,55 dtk, 58 berkas / 596 tes lulus; 1440/1024/768/390 tanpa geser
  halaman; CSV tetap 200 text/csv;
  urutan berubah 43 → 49 → 85 saat memilih "Progres terendah"; pencarian "LENTERA" → 1 dari 7.

## 30 Nov (sesi keenam): Konten & Artikel

- Kepala halaman: judul "Konten & Artikel" (bukan "Manajemen Artikel & Berita"), tombol `Draf 6`
  (membuka laci draf) dan `+ Tulis Artikel` (workspace menulis). Empat kartu angka: Total 17
  (11 publik · 6 draf), Publik 11 (bar hijau), Draf 6 (bar oranye), Kategori 8 (terbanyak
  Artificial Intelligence).
- Gangguan terbesar halaman lama sudah hilang: **timestamp ISO mentah** `2026-11-24T05:23:54.174Z` di
  setiap baris (71 elemen `.font-mono`) kini `24 Nov 2026, 05.23` — sisa `.font-mono` tinggal 2.
- Saringan kategori dibaca dari data (8 kategori) dengan jumlah di tiap pil; hanya 5 pil pertama +
  tombol `+3 kategori` yang tampil supaya baris tidak penuh. Saringan tetap lama
  (#TIPSANDTRIK/#BERITAAI) sering kosong karena kategori diisi bebas penulis.
- Tabel 5 kolom (Artikel + sampul 56×40 + judul + tanggal, Kategori, Penulis, Status, Tindakan);
  pil status sekaligus tombol ubah visibilitas (`aria-pressed`, judul jelas). Tiga aksi ikon bulat
  (lihat/sunting/hapus) dengan `aria-label` per judul artikel.
- Mode kisi (kartu 16:9, sampul cadangan ikon dokumen) untuk pemindaian visual; **footer paginasi
  ditambahkan ke mode kisi** — sebelumnya halaman 2 tak terjangkau di mode itu.
- Di bawah 1024 px tabel diganti baris ringkas (judul 2 baris, penulis · tanggal, pil kategori +
  status, tiga aksi vertikal). 820 px di layar 390 dulu hanya menyisakan dua kolom.
- Perbaikan angka: badge draf memakai `publicStatus`, bukan kolom `status` (banyak artikel terbit
  masih berstatus DRAFT di data lama → badge sempat 11 padahal 6). Toolbar kini menulis "17 artikel"
  agar tidak kembar dengan footer "Menampilkan 1–10 dari 17 artikel".
- Verifikasi: `tsc` 0, build 14,1 dtk, 58 berkas / 596 tes lulus; 1440 tabel 1096 px tanpa geser,
  1024 tabel utuh, 768 & 390 baris ringkas (`scrollWidth == innerWidth` di semua lebar); kisi 3 kolom
  + footer; pencarian "Motion" → 1 dari 17; halaman 2 → 7 baris "11–17 dari 17".
- Belum diputuskan: artikel dummy "asdasda s" (Alex Sterling, #RISET) masih ada di data; thumbnail
  sebagian kosong di lokal karena `/uploads/*` tidak ikut dump (fallback ikon sudah rapi).

## Sisa pekerjaan (belum dikerjakan)

- **Dashboard admin**: hero terlalu tinggi (ruang kosong di bawah subjudul), "53 hal menunggu
  keputusan" tampil seperti teks sekunder padahal info paling penting untuk pimpinan, baru 2 kartu KPI
  di layar pertama, dan judul di header terpotong ("Dashbo…").
- Label Inggris sisa: tombol "Promo Codes" (Marketing), tab "Submissions" (Challenges),
  "Export CSV" (Audit Log, dua tempat).
- Halaman Keuangan: grafik "Tren Pendapatan Bulanan" datar di 0 sementara garis proyeksi 4M dan area
  krem besar; donut "Kategori Pendapatan" hanya satu irisan (PATH 100%) — perlu dicek apakah masalah
  skala grafik atau data lokal.
- Status menu aktif di sidebar kurang terlihat saat halaman dibuka langsung lewat URL.
- Semua masih lokal: 795 berkas berubah + 15 berkas baru belum di-commit, belum di-push, belum deploy.
- `Penilaian`/`gradebook.page.heading` masih "Gradebook & Penilaian Kuis" (campur) — perlu keputusan
  istilah.

## Cara menjalankan dan memeriksa (terbukti 30 Nov)

```bash
cd ~/Projects/Aplikasi/jagoai-academy
newgrp docker -c 'docker start jagoai_postgres'      # Postgres 16 di :5434
npm run build                                          # ~15 dtk
PORT=3006 npx tsx server/index.ts                      # API + dist di :3006
```

Admin uji: skrip tsx sementara di `scripts/` yang memanggil `initDb()` **lalu** `pool`, menyisipkan
user `role='admin'` dengan `hashPassword`, lalu `POST /api/auth/login` dan mencetak cookie
`jagoai_session`. Catatan penting: pembungkus `pool.query` mengembalikan `[rows, fields]`, jadi cek
`hasil[0].length` (bukan `hasil.length`) saat memeriksa keberadaan baris.

Di browser: set cookie `jagoai_session` + `localStorage.jagoai_user_id`/`jagoai_user_role`, baru buka
`/admin/<tab>`. Kalau tab sudah terbuka saat API restart, `AdminApp` menghapus `jagoai_user_id` dan
melempar ke `/login` — suntik ulang localStorage, cookie-nya masih sah.

## 30 Nov (sesi ketujuh): Acara & Webinar

Halaman `/admin/events` disamakan dengan pola Konten & Artikel: kepala transparan, empat kartu angka,
toolbar pil, tabel + kisi + baris ringkas.

- **KPI diganti dari angka pajangan.** "Peserta Terdaftar 0" dan "Pendapatan Rp 0" dibuang; sekarang
  Total acara (0 terbit · 6 draf), Kapasitas terisi (17 dari 2.200 kursi · 1%), Acara mendatang
  (1 · terdekat 9 Des 2026 · dari 6 acara), dan Usulan acara (2 · tidak ada yang menunggu · di luar
  daftar acara). Kartu KPI disembunyikan saat tab Proposal aktif supaya "6 acara" tidak terbaca
  sebagai bagian dari 2 proposal.
- **Formatter terpusat** `src/admin/pages/events/formatAcara.ts` — `tanggalAcara` (regex `YYYY-MM-DD`,
  tanpa `new Date()`), `jamAcara` (kosong/`-`/`0` → "Waktu menyusul"), `hargaAcara` (0/"GRATIS" →
  "Gratis"), `kapasitasAcara`, `acaraMendatang`, `inisialAcara`. Sebelumnya tabel menampilkan
  "2026-11-07 ( )" dan "Harga: 0" di sebelah "GRATIS".
- **Sampul bersama** `src/admin/components/Sampul.tsx` dipakai Konten dan Acara; diberi prop
  `inisial` + `aksen` sehingga acara tanpa thumbnail menampilkan dua huruf judul di kotak bergradasi
  (bukan ikon gambar rusak). Warna diputar dari `AKSEN = ['#00689d','#0f8f5f','#b8520f','#3f5f8a']`.
- **Tabel hanya ≥1280 px** (`hidden xl:block`) dengan baris ringkas di bawahnya; di 1024 px tabel
  900 px masih perlu digeser. Tab Proposal ikut aturan sama (tabel proposal juga 900 px).
- **Hitungan di kiri bawah toolbar mengikuti tab**: tab acara menulis "6 acara" / "3 acara cocok dari
  6", tab Proposal menulis "2 proposal" — sebelumnya selalu "0 acara cocok dari 6" walau tabelnya
  berisi proposal.
- **Label proposal jadi Indonesia**: chip "Semua / Menunggu / Disetujui / Ditolak" dan badge status
  ikut diterjemahkan; sebelumnya "PENDING/APPROVED/REJECTED" bercampur dengan kartu "Menunggu".
- **`BarProgres`** (dipakai semua halaman) dinaikkan 6/8 px → 7/10 px, track `slate-100` →
  `slate-200`, dan isi diberi `minWidth: 4` kalau persen > 0; kapasitas 0% menampilkan teks
  "belum ada pendaftar".
- **Kolom status** diganti judul "Status & audiens" karena sel itu memuat dua badge (terbit + audiens).

Verifikasi: `tsc` 0, `npm run build` 15,04 s, `npx vitest run` 58 berkas / 596 tes. Di browser 1440
tabel 1.096 px tanpa geser, 1024 & 768 & 390 memakai baris ringkas, `scrollWidth == innerWidth` di
semua lebar; cari "kroombox" → 3 dari 6; kisi 3 kolom 6 kartu + footer "Menampilkan 1–6 dari 6 acara";
tab Proposal 2 baris (tabel di ≥1280, kartu di bawahnya). Skor vision: 1440 8/10, 390 9/10, kisi 8/10,
Proposal 1024 9/10.

Sisa: thumbnail tiga acara Kroombox kosong (kotak inisial "KS"), acara "Kroombox Sesi 1–3" belum punya
jam, dan tidak ada acara terbit sehingga "Terbit 0" membuat tab itu selalu kosong.

## 30 Nov (sesi kedelapan): Broadcast

Halaman `/admin/broadcast` kini memakai pola yang sama dengan Konten dan Acara. Tiga berkas baru di
`src/admin/pages/broadcast/`: `formatSiaran.ts`, `SiaranKpi.tsx`, `SiaranToolbar.tsx`,
`SiaranDaftar.tsx`; `Broadcast.tsx` tinggal merangkai. Hook `useAdminBroadcast` hanya ditambah satu
kembalian (`broadcasts`, daftar tanpa saringan) supaya kartu angka tidak dihitung dari baris yang
sedang tersaring.

- **Header** kehilangan `admin-card` (sebelumnya `admin-page-head admin-card p-6 md:p-8`), judul
  `text-3xl text-[#0a2540]`, CTA `h-11 rounded-full bg-[#0a2540]` "Tulis broadcast" — dulu tombolnya
  uppercase mono `rounded-xl` dan berlabel Inggris "New Broadcast".
- **KPI lama tidak saling menjelaskan**: "Pesan terkirim 1" tanpa jumlah pesan, "open rate 0.0%"
  tanpa pembilang. Sekarang Total broadcast (1 terkirim · 0 draf), Penerima terjangkau (akumulasi),
  Tingkat dibaca (bar + "belum ada penerima yang membuka"), dan Draf menunggu kirim
  ("tidak ada yang menunggu dikirim" saat nol).
- **`formatSiaran.ts`** menerjemahkan nilai basis data: `Specific Users` → "Pengguna tertentu",
  `Keduanya` → "Email + aplikasi", `High` → "Prioritas tinggi", `SENT` → "Terkirim", dan `sentAt`
  `"Nov 3, 2026"` → `"3 Nov 2026"` (regex bulan Inggris, tanpa `new Date()`).
- **Tabel lima kolom hanya ≥1280 px** (min-w 860), baris ringkas di bawahnya. Kolom: Judul & pesan,
  Target & kanal, Penerima & dibuka, Status & tanggal, Tindakan.
- **Draf tidak menampilkan "0 penerima · 0%"** — sel itu jadi "— / dihitung saat dikirim"; sebelumnya
  terbaca seperti pengiriman yang gagal.
- **Sunting draf akhirnya bisa dari daftar.** Sebelumnya `setEditingBroadcast` hanya dipakai form
  baru, jadi satu-satunya cara mengubah draf adalah menghapusnya. Aksi per baris sekarang: mata
  (lihat yang terkirim), pensil (sunting draf), kirim (draf), hapus.
- **Paginasi di mode kisi** ikut tampil (sebelumnya kisi tidak punya footer sehingga halaman 2 tidak
  terjangkau); footer dipakai bersama kedua mode.
- **`PemilihBaris` dirapikan** untuk semua tabel admin: `/ hal` + `font-mono uppercase` diganti label
  `Baris`/`Rows` dan pil `h-8 rounded-full`; `KartuAngka` ikonnya 14 → 16 px.
- **Judul kolom "Penerima & dibuka"** dan teks "0 dibuka" diseragamkan (sebelumnya "dibaca" vs
  "dibuka"), ikon audiens diganti `Target` (ikon `Users` 14 px terbaca seperti panah).

Verifikasi: `tsc` 0, build 14,42 s, vitest 58 berkas / 596 tes. Di browser: 1440 tabel 1.102 px tanpa
geser, 1024/768/390 baris ringkas, `scrollWidth == innerWidth` di semua lebar; kisi 1 kartu + footer;
cari "zzz-tidak-ada" → keadaan kosong "Tidak ada broadcast yang cocok" + tombol Bersihkan saringan,
ditekan → daftar pulih. Alur draf diuji sungguhan: buat draf lewat form → baris "Draf · Belum
dikirim" dengan aksi Sunting/Kirim/Hapus → Sunting membuka "Edit Pesan Broadcast" berisi data →
Hapus (konfirmasi) mengembalikan data ke 1 broadcast. Data uji dihapus lagi.

Sisa: hanya ada satu broadcast di dump lokal (1 penerima, 0 dibuka), jadi angka "tingkat dibaca"
selalu 0% dan belum ada contoh beberapa halaman. `priorityFilter` di hook ada tetapi belum punya
kontrol di UI.

## Terkait

[[JagoAI Academy]] · [[Konvensi Dev JagoAI]] · [[Deploy JagoAI]] · [[Standar UI]]

## 30 Nov (sesi kesembilan): Marketing & Afiliasi

**Masalah.** Halaman ini satu-satunya daftar yang tidak punya tabel: hanya kisi kartu, KPI tanpa konteks
("Kode promo aktif 1", "Estimasi komisi Rp 0"), tab bagian menempel di hero bersama tombol buat, status
tampil mentah (`ACTIVE`, `EXPIRED`), dan kartu afiliator mencetak `userId` UUID (di data lokal malah
`null`). Tidak ada paginasi, tidak ada keadaan kosong.

**Perubahan.**
- `Marketing.tsx` (398 → ~200 baris) kini hanya merangkai: kepala `admin-page-head` transparan + judul
  "Marketing & Afiliasi" 3xl navy + CTA pil `h-11 rounded-full bg-[#0a2540]` (teks ikut tab: "Kode promo
  baru" / "Afiliator baru").
- `marketing/formatPromosi.ts`: `tanggalPromo` (ISO → "30 Nov 2026"), `sisaHariBerlaku`, `keteranganBerlaku`
  ("berakhir hari ini" / "sisa 12 hari lagi" / "sudah berakhir 5 hari lalu"), `statusPromo`/`statusAfiliasi`
  (Aktif/Kedaluwarsa/Ditangguhkan), `persenPemakaian`.
- `marketing/PromosiKpi.tsx`: empat `KartuAngka` — Kode promo (1 aktif · 0 kedaluwarsa), Mitra afiliasi
  (1 aktif · 0 ditangguhkan), Estimasi komisi ("belum ada komisi tercatat"), Penukaran kupon (bar +
  "0 dari 10 kuota terpakai").
- `marketing/PromosiToolbar.tsx`: tab bagian jadi pil `h-8 rounded-full` berisi jumlah, saringan status
  (opsi ikut tab), pencarian, pemilih tabel/kisi, dan hitungan "N kode promo / N mitra afiliasi"
  (berubah jadi "N cocok dari M" saat tersaring).
- `marketing/PromosiDaftar.tsx`: tabel 5–6 kolom di ≥1280 px (1.102 px di 1440) + baris ringkas di
  1024/768/390 + kisi kartu + footer paginasi `PemilihBaris`; kolom diberi lebar tetap supaya tidak
  renggang saat data cuma satu baris.
- Keadaan kosong: "Belum ada kode promo yang cocok" + tombol "Bersihkan saringan" (mengosongkan kata
  kunci dan status sekaligus).
- `locales/id/admin.json`: placeholder kode promo `e.g. SUMMER50` → `Contoh: SUMMER50`.

**Verifikasi.** `tsc` 0; build 14,84 s lalu 14,90 s; vitest 58 berkas / 596 tes lulus. 1440: tabel 1.102 px
(446/192/224/128/112), `scrollW == innerWidth == 1440`, `.font-mono` 8 → 2 (kode promo + kode referral).
1024/768/390: tabel tersembunyi, baris ringkas tampil, tidak ada geser horizontal. Uji nyata: modal
"Buat Kode Promo" dan "Afiliator Baru" terbuka/tertutup, cari "zzz-tidak-ada" → keadaan kosong → "Bersihkan
saringan" memulihkan 1 baris, saringan Kedaluwarsa → "0 kode promo cocok dari 1", kisi promo & afiliasi
tampil. Skor vision: 1440 9/10, 390 9/10, tabel afiliator 8/10 (kolom renggang → diperbaiki lebar tetap),
modal 9/10.

**Catatan.** `filteredPromos`/`filteredAffiliates` di hook dipakai untuk paginasi; `copyToClipboard` dan
`copiedCode` sudah ada sejak awal. Data lokal hanya 1 kode promo (JOSGANDOS, 50%, 0/10, berlaku 30 Nov
2026 — berakhir hari ini) dan 1 afiliator (Dior Majorie, DI0R, 10%, Rp 0), jadi paginasi >1 halaman dan
komisi >0 belum teruji.

## 30 Nov (sesi kesepuluh): Gamifikasi & Sertifikat

**Masalah.** Empat tab (Lencana/Sertifikat/Merch/Penukaran) berupa tombol besar di dalam hero bersama
tiga tombol aksi — di 1024 baris itu pecah tiga baris. KPI dipakai bersama dua tab: "Sertifikat terbit"
dan "Siswa lulus" sama-sama `certificates.length`, dan "Poin syarat reputasi" menampilkan rata-rata
`pointsRequired` yang di data nyata semuanya 0 (lencana memakai kriteria otomatis). Status dan kelangkaan
tampil mentah (`ACTIVE`, `EPIC`), tabel memakai header 14 px dan padding 24 px, lencana tidak punya tabel
sama sekali, dan tidak ada paginasi yang bisa diatur.

**Perubahan.**
- `Gamification.tsx` (678 → ~430 baris) hanya merangkai: kepala `admin-page-head` transparan + judul 3xl
  navy + tombol pil (`Tambah lencana` + `Beri badge` + `Atur poin` / `Terbitkan sertifikat` + `Verifikasi`
  + `Kelola template` / `Tambah merch`).
- `gamifikasi/formatGamifikasi.ts`: `labelKriteria` (COURSE_COMPLETED → "Menyelesaikan kursus"),
  `labelKelangkaan` + `nadaKelangkaan`, `syaratLencana` (criterion+target → "25 kursus", "level 100",
  "100 hari berturut"), `tanggalGamifikasi` ("Nov 17, 2026" → "17 Nov 2026"), `keteranganMasaBerlaku`
  (expiresAt → "berlaku ± 2 tahun lagi"), `statusSertifikat`.
- `gamifikasi/GamifikasiKpi.tsx`: tiga set kartu — Lencana (total, jenis kriteria, epik+legendaris,
  ambang poin), Sertifikat (terbit, penerima unik, kursus tercakup, terbitan terakhir), Merch (item,
  stok, harga terendah, stok habis).
- `gamifikasi/GamifikasiToolbar.tsx`: tab bagian jadi pil berisi jumlah, pencarian per tab, pemilih
  tabel/kisi (lencana), ekspor CSV (lencana & sertifikat), hitungan "N lencana".
- `gamifikasi/LencanaDaftar.tsx`: tabel 5 kolom ≥1280 (1.096 px di 1440) + baris ringkas + kisi kartu.
- `gamifikasi/SertifikatDaftar.tsx`: tabel Pratinjau | Penerima & kursus | Terbit & berlaku | Status |
  Tindakan; iframe pratinjau 200×141 (`scale-[0.2]`, `loading="lazy"`) di desktop, 168×119 di ponsel.
- `gamifikasi/MerchDaftar.tsx`: tabel Item | Harga (XP) | Stok | Katalog | Tindakan; tombol status
  berubah dari "Aktif/Nonaktif" menjadi "Tampil/Disembunyikan" dengan tooltip aksi.
- `gamifikasi/KakiDaftar.tsx`: footer paginasi bersama (tiga daftar), nomor halaman diringkas dengan `…`.
- `_shared.tsx`: `Certificate` ditambah `expiresAt`, `certKind`, `isPublic`, `serialNo` (dikirim API,
  tidak ada di interface lama).

**Verifikasi.** `tsc` 0; build 14,41 / 14,57 / 14,49 / 14,05 s; vitest 58 berkas / 596 tes lulus
(19:57:50). Data lokal: 16 lencana (semua aktif, 7 kriteria, 10 epik+legendaris, ambang poin 0),
137 sertifikat (137 aktif, 0 dicabut, 129 penerima unik, 9 kursus, terakhir 17 Nov 2026), 9 merch
(0 aktif, 360 stok, termurah 150 XP, 1 habis), 0 penukaran.
1440: tabel lencana 1.096 px, sertifikat 1.096 px (10 iframe ter-render — isi iframe diperiksa lewat
`contentDocument`, bukan cuma kotak kosong), merch 1.102 px, `scrollW == innerWidth`. 1024/768/390:
tabel tersembunyi, baris ringkas tampil, tanpa geser horizontal.
Uji nyata: cari "streak" → 4 baris; cari "zzz-tidak-ada" → keadaan kosong + "Bersihkan pencarian"
memulihkan 10 baris; halaman 2 → "Menampilkan 11–16 dari 16 lencana"; modal "Verifikasi sertifikat"
buka/tutup; cari "Siti" di tab sertifikat → 5 baris. Vision: lencana 1440 8/10 (istilah Inggris hanya
di deskripsi data), 1024 hero+toolbar 10/10, sertifikat 7/10 (thumbnail kecil → diperbesar 140×98 →
200×141), kisi 9/10, merch 8/10 (status "Nonaktif" ambigu → "Disembunyikan").

**Catatan.** Semua 9 merch berstatus nonaktif di data produksi, jadi tombol "Tampil" tidak terlihat
contohnya. Iframe pratinjau ~600 KB per sertifikat; 10 per halaman masih wajar dengan `loading="lazy"`,
tapi jangan dinaikkan ke 100 baris.

## 30 Nov (sesi kesebelas): Tantangan

**Masalah.** Halaman ini sudah memakai `admin-page-head`, tetapi isinya belum: dua tab + tombol buat
berdesakan di kepala, judul kolom campur bahasa ("Challenge", "Level", "JagoPoints", "Aksi"), seluruh
angka memakai `font-mono` (16 elemen), status `OPEN`/`CLOSED` dan `SUBMITTED`/`PASSED`/`JOINED` tidak
pernah diterjemahkan, dan tidak ada kartu angka sama sekali. Masalah paling nyata: endpoint kiriman
diminta dengan `?status=SUBMITTED` (default), sehingga tab kiriman tampil kosong padahal ada tiga
peserta yang sudah bergabung — admin tidak punya cara melihatnya.

**Perubahan.**
- `Challenges.tsx` (409 → ~330 baris) merangkai kepala transparan + judul 3xl + satu CTA
  ("Tantangan baru") + `ModuleVisibilityToggle varian="pil"` di kepala (dulu satu kartu penuh di
  bawah hero).
- `challenges/formatTantangan.ts`: `labelTingkat` (PEMULA/BEGINNER → Pemula), `nadaTingkat` (hijau /
  kuning / merah), `labelStatusTantangan`, `labelStatusKiriman` (JOINED → "Bergabung, belum kirim"),
  `tanggalKiriman` (Intl `Asia/Jakarta` → "9 Sep 2026, 08.29"; bukan `toLocaleString` mesin),
  `poin`, `ringkasPeserta`, `persen`.
- `challenges/TantanganKpi.tsx`: `KatalogKpi` (tantangan + terbuka/ditutup, peserta + rata-rata,
  hadiah poin + rentang, tingkat tersulit + sebaran) dan `KirimanKpi` (menunggu / disetujui + rata-rata
  skor / minta revisi / sudah bergabung), plus `TantanganKosong` & `KirimanKosong` dengan jalan keluar.
- `challenges/TantanganToolbar.tsx`: tab jadi pil berisi jumlah, pencarian, saringan tingkat (opsi
  berisi hitungan), pemilih tabel/kisi, ekspor CSV, dan hitungan "N tantangan" / "N cocok dari M".
- `challenges/TantanganDaftar.tsx`: tabel 6 kolom ≥1280 (1.102 px di 1440), baris ringkas di bawahnya,
  kisi kartu sebagai pilihan; footer paginasi memakai `KakiDaftar` milik Gamifikasi.
- `challenges/KirimanDaftar.tsx`: saringan status sebagai pil berisi angka (Semua/Menunggu/Disetujui/
  Revisi/Belum kirim), kartu kiriman dengan tautan repo & demo, catatan peserta, catatan penilai, dan
  form penilaian langsung di tempat (skor 0–100 dengan slider + input, pratinjau "Poin didapat X dari
  Y XP", catatan, Setujui / Minta revisi / Batal).
- **Satu query kiriman tanpa `?status=`**, disaring di klien: itulah yang akhirnya memperlihatkan tiga
  peserta berstatus JOINED. Setelah menilai, cache react-query ditambal langsung (`setQueryData`)
  sehingga kartu angka berubah seketika, tidak menunggu refetch.
- `Sidebar.tsx` label Indonesia `challenges` → "Tantangan" (breadcrumb & h1 ikut berubah).

**Verifikasi.** `tsc` 0; build 19,11 / 15,34 / 16,00 / 16,01 s; vitest 58 berkas / 596 tes lulus
(21:13:53). Data lokal: 8 tantangan (semua CLOSED), 501 peserta, hadiah 2.150 XP (rentang 100–500),
3 Pemula/3 Menengah/2 Mahir; 3 kiriman semuanya JOINED.
1440: KPI `["Tantangan 8 · 0 terbuka · 8 ditutup", "Peserta tergabung 501 · rata-rata 63",
"Hadiah poin 2.150 XP · 100–500 XP", "Tingkat tersulit 2 Mahir · 3 Pemula · 3 Menengah"]`, tabel
1.102 px, header Indonesia, `.font-mono` 16 → 0, footer "Menampilkan 1–8 dari 8 tantangan".
1024/768/390: tabel hilang, 8 baris ringkas, `scrollW == innerWidth`. Versi EN ikut berganti penuh
("Challenges", "Total participants", "Showing 1–8 of 8 challenges").
Uji alur nyata: sisipkan satu kiriman uji berstatus SUBMITTED → saringan "Menunggu" 1 baris → form
tampil "Poin didapat 240 dari 300 XP" saat skor 80 → Setujui → KPI berubah seketika
("Disetujui 1 · rata-rata skor 90 dari 100"), baris jadi "Disetujui · 90 / 100" dengan catatan penilai.
Baris uji, event gamifikasi, dan notifikasi hasil uji dihapus lagi; poin `zz_probe` tetap 150.
Vision: katalog 8/10 (hanya karena satu baris data sampah "DVDZV/XVXDVDX"), kiriman 9/10
(label "Dikirim" pada baris JOINED dikoreksi jadi "Bergabung"), form penilaian 9/10, 390 8/10.

**Catatan data.** Kedelapan tantangan berstatus CLOSED di dump produksi, jadi katalog learner kosong;
jika memang disengaja, KPI "0 terbuka · 8 ditutup" sekarang mengatakannya. Satu entri `DVDZV` /
`XVXDVDX` jelas data uji dan layak dihapus di produksi.

## 30 Nov (sesi keduabelas): Keuangan

**Masalah.** `Finance.tsx` hanya 207 baris, tetapi isinya menumpang 1.203 baris di
`src/components/finance/` (`OversightView` 548, `LedgerView` 253, `BankRequestsView` 202, `_shared` 41,
`useFinanceOversight` 159). Yang paling merusak keterbacaan:

- Grafik garis "Proyeksi" memakai deret karangan sampai Rp 4.000.000, sehingga pendapatan nyata
  Rp 90.000 menempel di garis nol dan sumbu Y jadi 0–4M.
- Donat "Distribusi sumber" hanya punya satu irisan "PATH 100%" — tidak memberi informasi apa pun.
- Halaman menjumlahkan **semua** baris transaksi sebagai pendapatan, padahal 9 dari 14 baris berstatus
  `FAILED` (Rp 788.000). Total di kartu (Rp 878.000) tidak pernah cocok dengan uang yang benar-benar masuk.
- Saringan memakai string literal `'All Categories'` / `'All Status'` dan pil kategori ditulis tangan
  ("Course / Event Pass / Konsultasi") sementara isi tabel `PATH` / `EVENT TICKET` / `COURSE` — kategori
  terbanyak justru tidak bisa disaring.
- Filter tanggal mengirim `start_date` + `end_date = new Date()`, jadi "sampai" tidak pernah menutup periode.
- 79 elemen `font-mono` untuk angka uang, badge notifikasi "92+" mencolok, dan sub-label kartu KPI
  berganti-ganti hijau/oranye/biru tanpa alasan.

**Perubahan.** Halaman ditulis ulang jadi `pages/Finance.tsx` (13,3 KB) + sembilan berkas baru di
`pages/keuangan/` (≈88 KB): `formatKeuangan.ts`, `useKeuangan.ts`, `KeuanganKpi.tsx`,
`GrafikKeuangan.tsx`, `TransaksiToolbar.tsx`, `TabelTransaksi.tsx`, `TabelJurnal.tsx`,
`PengajuanRekening.tsx`, `BuktiBayar.tsx`. Seluruh `src/components/finance/` (1.203 baris) dihapus —
tidak ada importer lain dan `tsc` tetap 0.

- Tiga tab berisi angka: **Ringkasan 14 / Jurnal umum 5 / Pengajuan rekening 0**, plus pemilih periode
  (semua waktu / hari ini / minggu ini / bulan ini / tahun ini) menggantikan dua input tanggal.
- Empat kartu angka: "Pendapatan diterima Rp 90.000 · dari 5 transaksi berhasil", "Belum masuk
  Rp 788.000 · 9 gagal · 0 menunggu pembayaran", "Rata-rata per transaksi Rp 18.000 · dihitung dari 5
  transaksi berhasil saja", "Tingkat berhasil 35,7% · 5 dari 14 transaksi".
- Grafik batang berdampingan **berhasil (biru)** vs **gagal (oranye)** per bulan, dengan petak angka
  per bulan di bawahnya ("Sep · 7 transaksi · tanpa pemasukan · gagal Rp 768.000"). Label di atas
  batang dibuang setelah terbukti tidak bisa diatur: recharts mengabaikan `style` warna pada
  `LabelList` (jatuh ke abu `#808080`) dan spasi pada hasil `formatter` hilang ("90rb" vs "15 rb").
- Donat "Sumber pendapatan" per kategori + legenda berangka ("Jalur belajar · 5 transaksi · Rp 90.000 ·
  100%"); `PATH` dipindah dari ungu `#7c3aed` ke biru palet, `COURSE` ke hijau, ikon KPI ungu jadi navy.
- Tabel 8 kolom (1.130 px di 1440) `Tanggal · Referensi · Pembayar · Kategori · Metode · Jumlah · Status ·
  Tindakan`, baris ringkas di bawah 1280 px, toolbar dengan pil kategori **dibangkitkan dari data**
  ("Semua kategori 14 / Jalur belajar 6 / Tiket acara 5 / Kursus 3"), select status berisi hitungan,
  kotak cari, dan ekspor CSV.
- Tab Jurnal umum memisahkan bruto → biaya layanan → bagian mentor → sisa platform dengan baris total;
  tab Pengajuan rekening menyiapkan setujui/tolak + alasan penolakan (API masih kosong di lokal).
- Baris non-`COMPLETED` tidak lagi menampilkan "platform Rp …" (terbaca seolah uangnya masuk) melainkan
  "tidak masuk kas". Sesudah aksi, cache react-query ditambal (`setQueryData`) seperti pola Tantangan.

**Verifikasi.** `tsc` 0; build 15,78 s (beberapa kali 15,2–17,3 s); vitest 58 berkas / 596 tes lulus.
1440: `.font-mono` 79 → **0**, `scrollW` 1.440, tabel 1.130 px, 9 `.admin-card`, dua grafik.
1024/768/390: tabel hilang, 10 baris ringkas dengan nominal ("Rp 5.000 · tidak masuk kas"), `scrollW ==
innerWidth`; di 390 ketiga pil tab satu baris (y = 336 untuk ketiganya) setelah label ponsel dipendekkan
("Rekening 0") dan padding diperkecil.
Versi EN berganti penuh: "Finance", "Overview 14 / General ledger 5 / Bank requests 0",
"Not collected Rp 788,000", "Success rate 35.7%", kolom "Date … Action".
Ekspor CSV diperiksa isinya: 11 kolom, 14 baris data, 9 Gagal + 5 Berhasil, jumlah bruto 878.000.
Uji alur bukti bayar dengan baris `PENDING` sisipan (COURSE Rp 125.000, Mandiri VA): tombol "Periksa"
membuka modal, "Setujui pembayaran" mengubah status → kartu jadi 6 berhasil / rata-rata Rp 35.833;
baris uji dihapus lagi dan tidak ada `gamification_events`/`notifications`/`course_enrollments` yang
tertinggal, transaksi kembali 14.
Vision: 390 **8/10** (tidak ada teks terpotong), tabel **7/10**; tangkapan layar halaman penuh berulang
kali timeout sehingga skor satu halaman tidak lengkap. Satu percobaan awal memberi 3/10 dengan banyak
salah baca (tab "Ringkasan 1–4", cincin "ungu", pil bertumpuk) — dua temuannya tetap benar dan
diperbaiki: judul grafik "Pemasukan per bulan" padahal batang terbesar oranye (gagal) → "Berhasil vs
gagal per bulan", dan label sumbu Y abu muda `#94a3b8` → `#475569`.

**Catatan data.** 14 transaksi lokal: 5 `COMPLETED` Rp 90.000, 9 `FAILED` Rp 788.000 (semuanya kanal
Duitku, tidak ada bukti bayar). `referenceId` tidak unik — `#LP-1793369230623006` dipakai 6 baris,
jadi kunci baris tetap `id`. Kode kanal `SQ` tidak ada di `DUITKU_CHANNEL_CATALOG` sehingga tampil
sebagai "Kanal SQ": bukan bug tampilan, katalognya yang perlu dilengkapi. `paymentProof` hanya terisi
pada transaksi manual, dan gambarnya tidak ikut dump (`/uploads/*` kosong di lokal).


## 30 Nov (sesi ketigabelas): Log Audit

**Masalah.** `/api/audit-logs` hanya `SELECT * … LIMIT 500` tanpa parameter apa pun, sementara tabel
berisi 10.500+ baris. Akibatnya tiga hal: (1) kartu angka berbohong — "Total logs 500", "Aksi create
53 / update 240 / delete 3" padahal isi basis data 6.180 / 2.167 / 155; (2) tidak ada cara menyaring
menurut aksi, modul, pengguna, atau periode — pencarian versi lama memakai `JSON.stringify(baris)`
atas 500 baris di peramban; (3) kolom IP menampilkan `127.0.0.1` sebagai nilai cadangan ketika
`ipAddress` kosong, jadi alamat palsu terlihat seperti data. Ditambah 77 `font-mono`, ikon Material
Symbols yang tampil sebagai teks ligatur (`receipt_long`, `add_circle`), dan `details` JSON kosong
yang dicetak `{}`.

**Perubahan server.** `GET /api/audit-logs` sekarang menerima `action`, `entity`, `periode`
(7/30/90), `q`, `limit` (maks 200), `offset`. Respons berbentuk objek: `rows`, `total` (hasil
saringan), dan `ringkas` (count seluruh tabel + `perAksi`, `perEntitas`, rentang tanggal, jumlah
pelaku). Pencarian `q` mencocokkan nama pelaku, entitas, ID entitas, isi `details`, dan IP.
Catatan penting: `createdAt` tersimpan **VARCHAR** berisi ISO 8601, bukan timestamptz — saringan
periode harus `createdAt::timestamptz >= now() - interval 'N days'`, kalau tidak Postgres menolak.

**Perubahan UI.** `src/admin/pages/AuditLog.tsx` (119 baris) + `pages/logAudit/` (6 berkas, 1.087
baris): `formatLog.ts` (terjemahan aksi/entitas ID+EN, ringkasan `details` jadi kalimat, waktu
Asia/Jakarta, IP `::1` → "lokal"), `useLogAudit.ts` (saringan, paginasi server, ekspor bertahap
200 baris), `LogKpi.tsx`, `LogToolbar.tsx`, `TabelLog.tsx`, `DetailLog.tsx`.
Kartu: Kejadian tercatat 10.521 (12 Agu–30 Nov 2026 · 774 pelaku · 33 modul) / Perubahan data 8.355
(Buat 6.182 · Ubah 2.173 · Hapus 155) / Gagal masuk 413 (dari 2.010 percobaan, 21%) / Modul
tersentuh 33 (terbanyak Kursus 5.601). Pil aksi memakai angka seluruh tabel, bukan satu halaman.
Tabel 6 kolom (Waktu, Pelaku, Aksi, Modul, Rincian, Alamat IP), klik baris → dialog berisi JSON
rincian utuh + tombol salin. Di bawah 1280 tabel diganti kartu bertumpuk (bukan geser samping).

**Verifikasi.** `tsc` 0; build 15–20 s; vitest 58 berkas / 596 tes lulus. Angka konsisten:
6.182 + 2.173 + 155 + 1.597 + 413 + 1 = 10.521; 1.597 + 413 = 2.010 percobaan masuk.
1440: 6 kolom, `scrollW` 1.440, kolom Rincian 392 px; 1280: tabel masih tampil (Rincian 232 px);
1024/768/390: tabel 0 px → kartu penuh, `scrollW == innerWidth`, tidak ada teks terpotong
(vision 9/10 pada 390). EN penuh: "Events recorded / Data changes / Failed sign-ins / Modules
touched", "Created 6,182 · Updated 2,173", modul "Courses / Authentication", tanggal "12 Aug 2026".
Saringan diuji nyata: pil "Gagal masuk" → 413 baris, cari "affan" → 38 baris, modul Artikel → 522
baris, halaman 2 → "Menampilkan 51–100 dari 522". Ekspor CSV dengan saringan Dihapus menghasilkan
155 baris / 9 kolom (BOM UTF-8, label Indonesia, kolom ID log).

**Catatan data.** 154 dari 155 baris `DELETE` tidak punya `details` — penghapusan tercatat tanpa
nama objek. `entityid` untuk modul `auth` berisi ID pengguna, bukan ID sesi. Entitas `ecol` (144)
berasal dari tabel `ecol_submissions`; `admin` (45) dari aksi di panel admin tanpa entitas jelas.
`ipAddress` hampir semuanya `::1` karena pengujian lokal; pada data produksi ada IPv4/IPv6 asli.
## 30 Nov (sesi keempatbelas): Tiket Dukungan

**Masalah halaman lama.** `Support.tsx` 362 baris: tiga kartu (Total tiket masuk / Perlu respons /
Tiket selesai) yang dua di antaranya berisi angka OPEN yang sama, tabel 5 kolom dengan tiga tombol
identik per baris (Balas / Diproses / Selesai), filter kategori+status sebagai `<select>` terpisah di
atas tabel, dan `confirm()` bawaan peramban untuk hapus. Vision menilai **5/10**: tanggal abu-abu
kontras rendah, subjek panjang (payload uji `' OR 1=1 --`) mepet kolom sebelah, tiga tombol berjejer
rawan salah klik, baris jadi tinggi tanpa tempat membaca pesan.

**Keputusan bentuk.** Halaman diperlakukan sebagai **kotak masuk**: satu antrean, semua tindakan
pindah ke dialog rincian. Tiga tombol per baris dihapus; baris hanya memuat nomor+subjek, pengirim,
status, umur, dan tautan "Tanggapi". Urutan default **kerja** (URGENT dulu, lalu paling lama
menunggu) karena halaman ini antrean, bukan arsip; admin masih bisa memilih "Paling baru masuk".

**Empat KPI yang berbeda** (dihitung dari SELURUH tiket, bukan hasil saringan — kalau dari daftar
tersaring, "Menunggu balasan" jadi 0 saat admin memilih "Selesai"):
`Tiket masuk` 5 (rincian 5 terbuka · 0 diproses · 0 selesai), `Menunggu balasan` 5
("100% dari semua tiket"), `Perlu didahulukan` 2 (sebut tiket urgent terlama: Rizky Pratama ·
110 hari), `Tiket tertua menunggu` 110 hari. Bar progres hijau di kartu "Menunggu balasan" dibuang:
100% menunggu ditampilkan hijau = salah warna.

**Berkas baru** di `src/admin/pages/dukungan/`: `formatTiket.ts` (peta status OPEN/IN_PROGRESS/
RESOLVED + warna, kategori GENERAL/TECHNICAL/PAYMENT/COURSE/ACCOUNT, label prioritas, umur tiket,
nomor `JGS-xxxxxx` dari 6 digit terakhir id, pengurutan kerja/baru, pencarian), `useTiket.ts`
(saringan status/kategori/prioritas/urutan/cari + mutasi balas-status-hapus + `ringkas` + `dimuatPada`),
`TiketKpi.tsx`, `TiketToolbar.tsx` (pil status berangka, tiga dropdown, kotak cari, Atur ulang),
`DaftarTiket.tsx` (tabel ≥1280 px, kartu di bawahnya), `DetailTiket.tsx` (dialog rincian + balasan).
`Support.tsx` ditulis ulang jadi 144 baris.

**Bukti uji (30 Nov, lokal).**
- Balas tiket uji Dewi Lestari: status OPEN → IN_PROGRESS, `updatedat` terisi, blok "Balasan
  tersimpan" muncul, `notifications` baris 5914 terbuat untuk userid 4. Setelah bukti diambil,
  tiket dikembalikan (`reply=null, status=OPEN`) dan notifikasi dihapus.
- Tiket uji `Uji hapus tiket (hapus otomatis)` dibuat lewat API, diselesaikan lewat dialog
  (tombol berubah jadi Buka kembali / Hapus / Kirim balasan), lalu dihapus lewat konfirmasi
  "Hapus tiket ini? Hanya tiket berstatus Selesai…" → baris hilang, KPI kembali 5/5/0/0.
- Saringan "script" → 2 tiket (dua payload XSS memang memuat kata itu), footer
  "2 tiket cocok dengan saringan · 6 tiket di antrean" (6 = 5 + tiket uji).
- Lebar: 1440 tabel 6 kolom tanpa gulir mendatar; 1280 kolom subjek 274 px (elipsis hanya pada
  subjek uji panjang); 1024/768/390 pindah ke kartu; `scrollWidth == innerWidth` di semua lebar.
- Ponsel 390: deskripsi kepala halaman disembunyikan (`hidden sm:block`) supaya KPI mulai di
  y=257 dan terlihat tanpa menggulir; pil status dinaikkan ke 34 px (`min-h-[34px]` hanya di
  layar kecil).
- `tsc` (src) 0 error, `npm run build` 19–23 s, `vitest` **58 berkas / 596 tes lulus**.
- Data `support_tickets` kembali bersih: **5 tiket OPEN, 0 balasan**, 0 notifikasi uji.

**Catatan data.** `reply` hanya satu kolom — pengguna melihat balasan TERAKHIR, bukan riwayat;
batasan ini ditulis di dialog. Hapus tetap mengikuti aturan server (hanya `RESOLVED`). Kategori di
data lama bisa NULL dan diperlakukan GENERAL. `createdat`/`updatedat` bertipe VARCHAR(50) ISO 8601,
jadi pengurutan/umur memakai `new Date()` di klien, bukan SQL.

**Sisa.** Tiga tiket pembawa payload uji (`' OR 1=1 --`, `<script>alert(1)</script>`, teks acak)
masih ada di DB dump dan tampil di daftar; belum dihapus karena bukan bagian perubahan UI. Panel
tiket di sisi peserta (`src/learner/pages/support/`) belum diperiksa ulang setelah perubahan admin.



---

## Sesi kelima belas — Panduan MCP + kunci API (1 Des 2026)

**Permintaan.** "Lanjut redesign ke halaman mcp, dan saya juga ingin mcp-nya itu menggunakan
apikey baru bisa diakses."

**Keputusan.** Akses MCP tidak lagi memakai email+sandi admin, tetapi **kunci API per integrasi**.
Alasan yang dipegang: sandi admin tidak bisa dicabut per integrasi, tidak punya jejak pemakaian
(`lastUsedAt`), dan terbaca siapa pun yang membuka `.env` atau menyalin konfigurasi editor.

### Sisi server (baru)

- `server/lib/mcpKeys.ts` — format `jamy_mcp_` + 24 byte hex (192 bit), disimpan sebagai SHA-256,
  `tampilan` bermasker (`jamy_mcp_55db9f…fc7f`) supaya admin bisa mengenali kunci tanpa bisa
  memakainya, cache 15 detik, menghormati `revokedat`/`expiresat`, menolak pengguna `isBanned`.
- `server/routes/mcpKeys.routes.ts` — `GET /api/mcp-keys` (daftar + `ringkas`), `POST` (rahasia
  dikirim **sekali**), `DELETE /:id` (mengisi `revokedat`, idempoten), `GET /whoami`. Dijaga dua
  lapis: policy `authorize` + `hanyaAdmin()`; setiap aksi masuk audit (`entity='mcp_key'`, hanya id).
- `attachUser` membaca `Authorization: Bearer` **setelah** cookie — cookie menang, supaya permintaan
  dari peramban tidak bisa "turun peran" karena header nyelip; CSRF hanya aktif saat ada cookie.
- `mcp/client.ts` ditulis ulang: hanya `JAMY_MCP_API_KEY`, seluruh jalur login dihapus.
- Tabel `mcp_api_keys` + indeks `idx_mcp_api_keys_hash`; `SCHEMA_VERSION` 55 → 56.

### Dua jebakan yang mahal

1. **`npm run gen:column-case` wajib setelah menambah kolom.** Fasad `pg` hanya memulihkan camelCase
   untuk kolom yang ada di `columnCase.generated.ts`; tanpa regenerasi, `SELECT *` mengembalikan
   `userid`/`revokedat` huruf kecil sehingga kunci sah tetap 401 meski barisnya terbaca.
2. **`SCHEMA_VERSION` harus dinaikkan** setiap menambah tabel — gerbang `schemaUpToDate` melewati DDL
   lain dan gejalanya `Did not find any relation named mcp_api_keys` setelah boot.

### Sisi tampilan

`src/admin/pages/McpGuide.tsx` (kepala `admin-page-head`, 4 `KartuAngka`, panel Kunci API hidup,
langkah mulai cepat, konfigurasi klien, katalog, alur kerja, aturan, troubleshooting) + modul
`src/admin/pages/mcp/` : `dataTool.ts` (katalog 38 tool, 6 kelompok), `KatalogTool.tsx` (pencarian
menembus kelompok), `formatKunci.ts`, `useKunciApi.ts`, `DialogKunci.tsx` (buat + rahasia
sekali-tampil), `KunciApi.tsx` (tabel ≥1280, kartu di bawahnya).

Detail yang diputuskan setelah pengukuran:

- Tabel kunci 7 kolom hanya mulai `xl`; di 1024 tabel menyisakan kolom tanggal 0 px.
- Dialog rahasia menutup dengan tombol "Saya sudah menyimpannya", bukan "Tutup"; potongan `.env`
  mengambil alamat dari `src/admin/pages/mcp/alamat.ts` (`ALAMAT_API` = `VITE_PUBLIC_BASE_URL` atau
  `https://academy.jagoai.dev`) — **bukan** `window.location.origin`, karena origin saat pengembangan
  mengembalikan `localhost` ke layar dan salinan itu ikut tersalin ke komputer lain.
- Pencarian katalog ikut mencocokkan judul kelompok (mencari "sertifikasi" tidak lagi kosong hanya
  karena nama tool memakai "cert").
- Ukuran teks isi tabel/kartu dinaikkan 11 → 12 px setelah pemeriksaan visual.

### Bukti

- `tsc` (src) 0 error, `tsc` (server+mcp) 0 error, `npm run build` 16–20 s, `vitest` **58 berkas /
  596 tes lulus**.
- `npm run test:mcp` **13 lulus, 0 gagal, 38 tool** — klien Bearer bekerja tanpa sandi.
- Alur UI diuji nyata: buat kunci "Uji UI — laptop Salman" (30 hari) → dialog rahasia tampil sekali →
  baris muncul "Aktif · belum pernah · 30 hari lagi" → cabut lewat dialog konfirmasi → baris jadi
  "Dicabut", `revokedat` terisi di DB, dan kunci tidak bisa dipakai lagi.
- Anonim `GET /api/mcp-keys` → 401; kunci ngawur → 401; `GET /api/support/all` dengan kunci sah → 200.
- 1440: `scrollWidth == innerWidth`; 390: tanpa geser mendatar, kartu 170 px tanpa teks terpotong;
  audit kontras DOM: hanya dua temuan 10–11 px di kotak berwarna (bukan masalah).
- Log server tidak memuat satu pun string `jamy_mcp_` — rahasia tidak pernah ditulis ke log.

**Catatan alat uji.** `Page.captureScreenshot` selalu menggambar dari puncak dokumen, jadi menggulir
kontainer tidak mengubah hasil tangkapan; untuk memotret bagian bawah dipakai viewport tinggi
(1440×3400) lalu dipotong. `vision_analyze` sering timeout pada PNG penuh — perkecil ke JPEG ~800 px.

**Sisa.** Belum di-commit (semua perubahan di working tree, `dist/` gitignored). Kunci uji
"Uji klien MCP (qa)" tanpa kedaluwarsa masih aktif dan nilainya ada di `.env` lokal (gitignored);
kunci "Uji UI — laptop Salman" dan "Uji MCP lokal" sudah dicabut sebagai bukti uji. Working tree
punya akhir baris CRLF pada ±740 berkas (churn lama, bukan dari sesi ini) — jangan ikut di-commit
tanpa normalisasi.

### Koreksi 1 Des — "kenapa masih ada localhost"

Sumbernya dua: salinan konfigurasi di `McpGuide.tsx` memakai `http://localhost:3005` tetap, dan
potongan `.env` di `DialogKunci.tsx` diturunkan dari `window.location.origin`, sehingga membuka panel
di :3006 mencetak `http://localhost:3006`. Komentar/teks pendamping juga menyebut port 5434 dan
`http://localhost:$PORT`.

Perbaikan:
- Modul baru `src/admin/pages/mcp/alamat.ts` → `ALAMAT_API` (`VITE_PUBLIC_BASE_URL`, cadangan
  `https://academy.jagoai.dev`). Dipakai semua blok kode: `curl ${ALAMAT_API}/health`,
  `JAMY_API_BASE=${ALAMAT_API}`, dan `CONFIG_SNIPPET` (cwd jadi `<folder project jamy>`, tidak lagi
  path Windows tetap).
- `mcp/client.ts`: `JAMY_API_BASE` **wajib**; cadangan `http://localhost:${PORT||3000}` dibuang dan
  diganti `throw` berpesan jelas — alamat salah tidak lagi diam-diam menembak aplikasi lain.
- `.env.example` menjelaskan kewajiban itu.
- Bukti: `document.body.innerText` tidak lagi memuat "localhost" sama sekali, 7 blok kode semuanya
  berisi domain panel; `tsc` 0 error, build 17,5 dtk, `vitest` 596 lulus, `test:mcp` 13 lulus.
