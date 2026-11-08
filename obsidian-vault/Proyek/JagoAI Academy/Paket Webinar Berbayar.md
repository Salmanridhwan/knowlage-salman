---
project: jagoai
tipe: panduan
status: aktif
tanggal: 2026-10-28
---

# Paket Webinar Berbayar

Fitur berbayar pada learning path. Status 2026-10-30: sudah commit, sudah live di
academy.jagoai.dev, dan data lokal disamakan dengan live.

## Model data

- Harga ada di `learning_paths.price` dan `learning_paths.priceType`
- Course anggota tetap gratis, jadi harga hanya masuk akal di level paket
- Status bayar ada di `learning_path_enrollments.paymentStatus` dengan nilai PENDING, REVIEW, PAID, REJECTED

## Gerbang tunggal

`server/lib/pathPaymentGate.ts` dipakai di empat pintu:

1. Katalog jalur
2. Detail jalur
3. Enroll course, membalas 402 bila belum lunas
4. Enroll path, membalas `paymentRequired`

Kalau menambah pintu baru, lewat gerbang ini juga. Jangan menulis logika bayar sendiri di handler.

## Antarmuka

- Panel unggah bukti bayar inline di halaman detail jalur
- Chip harga di kartu katalog
- Field Tipe Paket dan Harga di editor admin
- Tab Verifikasi Pembayaran di halaman Learning Paths admin

## Gerbang terpisah untuk rekaman

Akses rekaman memakai aturan sendiri: `RECORDING_ACCESS` bernilai PAID atau COMPLETED. Aturannya ada di `src/utils/eventFlow.ts` (`canViewRecording`, `canViewMaterials`, `canViewStream`) dan dikunci oleh uji `server/lib/eventFlow.recording.test.ts`. Jangan campur dengan gerbang paket.

## Bukti di repo (terverifikasi 2026-10-28)

- Halaman admin `LearningPathPayments.tsx` memang ada, sejajar dengan `LearningPaths.tsx`
- Skrip uji `scripts/e2e-learning-path.ts` ada dan terpasang sebagai `npm run test:e2e:path`
- Gerbang `server/lib/pathPaymentGate.ts` ada di folder lib server

## Bentuk paket: satu jalur, dua tingkat (2026-10-30)

Semula dua learning path terpisah untuk dua harga. Bentuk itu dibuang pada 30 Oktober 2026.
Alasannya, harga hanya punya satu kolom di `learning_paths`, sedangkan dua path memaksa course
yang sama didaftarkan dua kali, membelah progres learner, dan membuat orang memilih paket
sebelum tahu isinya.

Sekarang satu paket dengan dua pilihan bayar:

| Tingkat | Kolom | Harga | Isi |
|---|---|---|---|
| Bootcamp Saja | `learning_paths.price` | 15.000 | seluruh course, rekaman, sertifikat |
| Bootcamp + Voucher Hosting | `learning_paths.voucherPrice` | 30.000 | sama, ditambah voucher hosting panel |

- Tingkat yang dibeli dicatat di `learning_path_enrollments.tier` dan `transactions.tier`
  (`dasar` atau `voucher`)
- Voucher terbit hanya bila tingkatnya `voucher`, bukan karena flag `includesVoucher`. Flag itu
  tinggal sebagai penanda tampilan
- Naik tingkat membayar selisihnya. Nominal dihitung `amountDueFor` dengan potongan sebesar yang
  lebih besar antara yang sudah dibayar untuk paket ini dan nilai paket lain yang isinya termuat,
  supaya satu pembayaran tidak terpotong dua kali
- `settlePathPayment` tetap satu-satunya rantai pelunasan, dipakai persetujuan admin, callback
  Duitku, dan penerbitan ulang voucher

Nama paket sempat berganti tiga kali pada 30 Oktober 2026: "Paket Webinar Kroombox", lalu
"Kelas Kilat Kroombox: Desain, Database, Deploy", lalu "Bootcamp Web: Rancang, Rakit, Rilis".
Nama terakhir tidak memuat kata Kroombox atas permintaan pemilik proyek. Judul adalah kunci
idempoten seeder, jadi mengubahnya wajib diikuti perubahan judul di `buat-paket-kroombox.ts` dan
`seed-live.ts`, kalau tidak menjalankan ulang seeder akan membuat paket kedua.

Keadaan isi, semua masih DRAFT:

- Course pertemuan 1 sudah ada (24 modul). Course pertemuan 2 dan 3 belum karena materinya belum ada
- Paket baru memuat course pertemuan 1, sisanya menyusul saat course 2 dan 3 dibuat
- Tiga event DRAFT, Sabtu 7, 14, dan 21 November 2026, jam belum diisi, semuanya menunjuk paket itu

## Tampilan checkout paket

- Kartu pembayaran putih dengan kotak ikon dan label status: Belum Dibayar, Menunggu Verifikasi,
  Lunas, Ditolak
- Dua kartu tingkat sejajar, harga besar, lingkaran centang, kartu terpilih bergaris biru, kartu
  30.000 diberi tag kuning Paling Lengkap. Label tingkat tidak mengulang nama paket
- Metode pembayaran berupa akordeon per jenis. Hanya QRIS yang terbuka di awal, akordeon lain
  tertutup dan menyebut jumlah pilihan. Grup yang sudah dipakai menampilkan nama channel terpilih
- ShopeePay QRIS dipilih otomatis saat daftar channel termuat, cadangannya QRIS lain lalu channel
  pertama. Tombol bayar menunggu pilihan, dan nominal mengikuti tingkat yang dipilih
- Nama channel dirapikan untuk tampilan (MAYBANK VA menjadi Maybank VA), kode channel tetap
  dipakai saat membuat transaksi
- Channel dengan biaya nol diberi tanda Tanpa biaya

## Pengelompokan channel Duitku

- `GET /api/payments/duitku/channels` mengirim `{ code, name, fee, group }`, grupnya qris, bank,
  ewallet, atau gerai
- Pengelompokan dibaca dari nama channel karena akun bisa menambah channel kapan saja. Akun
  produksi menamai bank dengan singkatan ekor, misalnya BRI VA atau MANDIRI VA H2H, jadi pola
  VA dan H2H wajib dikenali. Tanpa pola itu semua bank salah masuk ke dompet digital
- Daftar untuk learner adalah irisan centang admin (`app_settings` kunci `duitkuChannel`) dengan
  channel milik akun. Channel yang tidak dicentang tidak muncul walau aktif di Duitku
- 30 Oktober 2026, akun punya 17 channel tetapi admin hanya mencentang 12 VA, sehingga QRIS dan
  dompet tidak pernah tampil. Setelah semua dicentang, checkout memuat QRIS 2, bank 12, dompet 3
- Di mesin pengembang tanpa kredensial Duitku, endpoint mengirim delapan channel contoh dengan
  penanda `contoh: true` dan UI menampilkannya sebagai catatan. Membuat transaksi tetap gagal lokal.
  Kredensial produksi tidak disalin ke laptop

## Selisih lokal dan live (30 Okt 2026)

Yang sama: kode di commit terakhir, judul paket, harga 15.000 dan 30.000, jumlah modul 24, lima bab,
tiga event dengan tanggal sama, akun admin alex@jagoai.com. Yang berbeda hanya daftar channel,
karena lokal memakai contoh delapan channel sedangkan live memakai 17 channel asli.
## Voucher hosting otomatis

- API panel: `POST /api/external/vouchers`, `GET /api/external/vouchers`, `DELETE /api/external/vouchers/<kode>`
- Kode disimpan di `hosting_vouchers` per learner per paket, unik lewat index `(userId, pathId)`
- Terbit saat pembayaran paket disetujui admin, bukan saat checkout
- Learner membaca kodenya di `GET /api/learning-paths/:id/voucher`
- Kunci API tidak ditulis di vault, ada di `.env` jamy (`KROOMBOX_VOUCHER_KEY`)
- Detail kontrak dan pagar: skill `jagoai-development` → `references/paid-webinar-package.md`

## Alur bayar Duitku untuk paket (2026-10-30)

- `POST /api/payments/duitku/create-path`, id transaksi `trx_lp_<userId>_<pathId>`, kategori `PATH`
- Nominal dihitung server: harga paket dikurangi paket lain yang sudah lunas dan isinya termuat
- Upgrade 15.000 ke 30.000 terverifikasi: `credit 15000, due 15000`
- Callback sukses memakai `settlePathPayment` yang sama dengan tombol Setujui milik admin
- `GET /api/payments/duitku/status?orderId=trx_lp_...` bisa dipakai halaman return

## Tampilan voucher

- Learner: kartu voucher di halaman detail paket, kode dengan tombol salin, plan, potongan, masa berlaku
- Admin: bagian Voucher Hosting di halaman Verifikasi Pembayaran, kode tampil apa adanya,
  baris yang belum terbit punya tombol Terbitkan
- Endpoint admin: `GET /api/admin/hosting-vouchers`, `POST /api/admin/hosting-vouchers/:userId/:pathId/retry`

## Data di server live (30 Okt 2026)

- Sudah ditanam lewat `scripts/seed-live.ts`, semuanya masih DRAFT
- Course: `1793369230185003` (24 modul, FREE, publik mati)
- Satu paket: `1793369230623006` "Bootcamp Web: Rancang, Rakit, Rilis", PAID 15000, `voucherprice` 30000
  Pilihan 15.000 (materi, rekaman, sertifikat) atau 30.000 (tambah voucher hosting) muncul saat membayar
  Label tingkat di halaman paket: "Bootcamp Saja" dan "Bootcamp + Voucher Hosting", tidak mengulang nama paket
  Nama paket sengaja tanpa kata Kroombox
- Event: `ev_1793369472592` (7 Nov), `ev_1793369473109` (14 Nov), `ev_1793369473678` (21 Nov), tiga-tiganya menunjuk paket itu
- Paket kedua (`1793369230861009`) sudah dihapus, karena pilihan 30.000 sekarang jadi tingkat di dalam paket
- Akun admin live: alex@jagoai.com, kata sandi admin123
- Kunci voucher panel sudah masuk `.env` live, dan proses panel disegarkan setelahnya
- Deploy: pipeline site `s_1786357051300_jagoai` lewat kunci akun 1 (`KB_KEY`), bukan konektor MCP yang terpasang
- Bukti 30 Okt: detail paket mengembalikan dua tingkat, harga 15000 dan 30000, nominal harus dibayar 15000 dan 30000
- Metode bayar di checkout dikelompokkan: QRIS (SP, SQ), Transfer Bank (12 VA), Dompet Digital (OV, SA, DA).
  Sebelumnya hanya 12 VA yang dicentang admin, QRIS dan dompet belum aktif walau akun Duitku memilikinya



## Draf course webinar frontend (2026-10-30)

Materi pertama paket sudah jadi draf di lokal, diturunkan dari deck
`C:\Users\USER\Downloads\Modul Frontend Webinar Kroombox.pdf` (Design & Build Interfaces with Stitch &
AI Studio, pemateri Alya Permata Nur Fajri) lalu diperluas supaya cukup untuk belajar mandiri.

- Course `1793356534060001`, judul `Desain dan Bangun Antarmuka Web dengan Stitch dan AI Studio`
- Status DRAFT (`publicStatus = false`), `priceType = FREE`, `price = 0`, `enrollmentPolicy = PUBLIC`
- Kategori `Web Development`, durasi `8 Jam`, 24 modul, `enforceSequential` aktif
- Lima bab (section): Fondasi 5 modul, Desain 5 modul, React dari Nol 8 modul, AI Studio dan Merakit 5 modul, Asesmen 1 modul
- 23 modul reading dan 1 quiz, total 384 blok materi, 97 ribu karakter teks
- Lima modul reading punya satu soal gerbang (step-quiz): m01, m11, m14, m17, m21
- Asesmen akhir 12 soal, 120 poin, `passingScore 80`, `maxAttempts 3`, jeda 1 menit
- Isi materi disimpan sebagai JSON blok yang dirender `LessonContent.tsx` (`heading`, `text`, `code`)

Sumber isi dan pembuatnya:

- `scripts/data/webinar-frontend-course.ts` titik masuk, memanggil bab1 sampai bab4 dan quiz
- `scripts/data/webinar-frontend/bab1.ts` sampai `bab4.ts`, `quiz.ts`, pembantu `_blok.ts`
- `scripts/buat-draf-webinar-frontend.ts` pembuat draf lewat API, idempoten (judul sama = diperbarui, bukan duplikat)

Durasi 8 jam menyimpang dari skema yang menulis 2 jam untuk course 1. Skema perlu disesuaikan atau
materi dipangkas. Belum ada modul bertipe video karena rekaman webinar belum diterima.


## Uji

`node scripts/tmp-qa-paket-webinar.cjs`, 15 pemeriksaan, butuh server hidup dan PostgreSQL di port 5434.

## Terkait

[[JagoAI Academy]] · [[Konvensi Dev JagoAI]] · [[Kas Payment Service]] (arah C0: hub Duitku lintas produk tetap di jamy)
