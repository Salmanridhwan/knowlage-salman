---
project: momotbot
tipe: rencana
status: aktif
tanggal: 2026-11-13
---

# BSPD 2026 — Rencana MomotBot

Keputusan Salman 13 November 2026: pengajuan BSPD 2026 memakai MomotBot, bukan JagoAI
Academy. Target: perangkat siap dipentaskan pada 15 Desember 2026 di Auditorium SBM ITB.

## Yang harus dikunci sebelum submit (tenggat 15 November)

Empat hal ini tidak bisa ditebak dan menentukan isi deck.

1. **Pemilik dan wakil.** Repo MomotBot atas nama Muhammad Hafizh Raharja. Isian
   "Name of the representative" harus orang yang benar-benar mengembangkan produk, atau
   ada pernyataan tertulis kemitraan Salman dan Hafizh. Satu halaman cukup: siapa pemilik
   IP, siapa wakil di panggung, dan pembagian peran.
2. **Pembeli.** Momot dijual ke rumah tangga (pendamping anak atau lansia) atau ke
   institusi (sekolah, laboratorium bahasa, panti, korporasi)? Dua arah ini menghasilkan
   deck, harga, dan ukuran pasar yang berbeda total.
3. **Modal perangkat.** Biaya komponen per unit dan harga jual yang dibayangkan.
4. **Unit fisik.** Berapa unit yang ada hari ini, dan kapan komponen sisanya tiba.

## Status awal (per 2026-11-13)

Firmware kompilasi lolos, aplikasi build dan uji Playwright lolos, cloud lolos
`node --check`. Belum: cloud produksi, uji fisik XIAO, laporan emosi, eksekusi jadwal.
Celah keamanan yang harus ditutup sebelum demo publik: `setInsecure()` di firmware,
pasangan BLE tanpa kode verifikasi, belum ada lupa sandi dan verifikasi email.

## Peta jalan 32 hari

| Tanggal | Gerbang | Bukti yang harus ada |
|---|---|---|
| 14 Nov | Kunci empat hal di atas | catatan kepemilikan satu halaman, arah pembeli, biaya komponen |
| 15 Nov | Kirim formulir dan deck | Google Form terkirim, deck PDF terunggah |
| 16 sampai 22 Nov | Perakitan dan bring-up | layar, mic, speaker, baterai, MPU-6050 masing-masing lolos sketch tes |
| 23 sampai 29 Nov | Cloud produksi | `momot-cloud` jalan di server, health OK, satu perangkat terdaftar lewat BLE |
| 30 Nov sampai 6 Des | Uji ujung ke ujung | 10 giliran bicara berturut tanpa crash, OTA berhasil sekali |
| 7 sampai 10 Des | Tutup tiga celah keamanan | verifikasi TLS aktif, kode pasangan BLE, lupa sandi |
| 11 sampai 12 Des | Pilot nyata | 5 pengguna luar mencoba, catat 3 masalah teratas dan perbaikannya |
| 13 Des | Rekam demo | video 40 detik sebagai cadangan panggung |
| 14 Des | Latihan pitch | 5 menit terukur tiga kali, plus 4 menit tanya jawab |
| 15 Des | Hari H | unit, baterai cadangan, kabel, video cadangan, deck cetak |

## Definisi "siap panggung"

Bukan "firmware lolos kompilasi". Yang dihitung siap:

- Sepuluh giliran bicara berturut-turut tanpa restart, dengan WiFi ruangan orang lain.
- Satu pendaftaran perangkat lewat BLE dari HP yang belum pernah dipakai.
- Satu pembaruan OTA berhasil di panggung atau di rekaman.
- Baterai bertahan minimal tiga jam pemakaian pameran.
- Tiga pengguna luar bisa memakai tanpa dibantu lebih dari satu kali.

## Isian formulir versi MomotBot

| Field | Isian | Status |
|---|---|---|
| Your Startup Name | Momot | pasti |
| Name of the representative | menunggu keputusan Salman atau Hafizh | belum |
| ITB student representative | No, kecuali Hafizh mahasiswa ITB | perlu konfirmasi |
| Company / representative email | menunggu | belum |
| Phone Number | menunggu | belum |
| Startup headquarter | Bandung, West Java, Indonesia | pasti |
| Institution partner | menunggu, kosongkan bila tidak ada | belum |
| Business Sector | Consumer robotics and applied AI | perlu kunci arah pembeli |
| Stage of your startup | MVP | pasti |
| Size of Fund | < USD 50,000 | pasti, selama belum ada pendanaan |
| Fund usage plan | 45 peratus perangkat keras dan sertifikasi, 25 peratus cloud dan AI, 20 peratus go to market, 10 peratus operasional | sementara |
| Link media sosial dan website | dua repo GitHub publik, tambah situs bila ada | perlu detail |
| Brief description | lihat draf di bawah | perlu kunci arah |
| Ranking 8 program | 1 akses VC, 2 mentoring, 3 dukungan seed, 4 jaringan, 5 hard skill, 6 tools bisnis, 7 monitoring, 8 fasilitas | sementara |
| Domicile | Bandung | pasti |
| Hadir offline | Yes | pasti |
| Pitch deck | harus dibuat ulang untuk Momot | belum |

## Draf deskripsi (jujur per 15 November)

> Momot is an AI companion robot that sits on a desk: a round animated face, a microphone,
> a speaker, and WiFi. Users speak, the device records, our cloud transcribes with Whisper,
> asks a language model, and answers in a natural voice. The device holds only its own
> token, provider credentials never leave the cloud, and updates ship over the air per board
> model. Firmware, cloud, and mobile app are already built and verified to compile and pass
> their test suites. Integration testing on physical units and a five-user pilot are
> scheduled for early December, ahead of the December 15 pitch.

Kalimat terakhir sengaja menyebut jadwal, bukan mengklaim sudah selesai. Jangan diubah
menjadi "ready" sebelum uji fisik benar-benar lolos.

## Risiko yang harus disadari

| Risiko | Mitigasi |
|---|---|
| Produk belum pernah diuji fisik, gagal di panggung | video demo cadangan, unit kedua, latihan di WiFi asing |
| Kepemilikan tidak jelas karena repo milik Hafizh | pernyataan tertulis sebelum submit, wakil diisi pengembang |
| Juri hardware skeptis soal margin dan sertifikasi | sebut rencana sertifikasi SDPPI dan TKDN, tunjukkan biaya komponen |
| Waktu terbagi dengan JagoAI, magang, dan kuliah | kunci jam kerja per pekan, JagoAI masuk mode rawat |
| Klaim berlebihan di formulir | deskripsi memakai status nyata plus jadwal |

## Pertanyaan terbuka

- Siapa wakil di panggung dan siapa pemilik IP yang ditulis di formulir.
- Momot dijual ke rumah tangga atau institusi.
- Biaya komponen per unit dan harga jual yang dibayangkan.
- Berapa unit fisik yang ada sekarang dan kapan sisanya tiba.
- Apakah ada nama produk final selain Momot, karena BLE dan variabel lingkungan sudah memakai nama itu.

Terkait: [[MomotBot]] · [[BSPD 2026 — Draft Jawaban]]
