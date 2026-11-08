---
project: jagoai-virtual
tipe: panduan
status: draf
tanggal: 2026-11-02
---

# Alur Kerja jagoai-virtual

**Produk:** jagoai-virtual (`jagoai-virtual`)
**Dokumen induk:** [[PRD jagoai-virtual]]
**Roster:** [[Roster Karyawan jagoai-virtual]]
**Buku pegawai:** [[Buku Pegawai jagoai-virtual]]
**Rincian tugas:** [[Rincian Tugas jagoai-virtual]]
**Versi:** 0.1
**Tanggal:** 2 November 2026

---
 
## 1. Jawaban singkat

Ya, ada. Sepuluh jabatan itu tidak bekerja sendiri-sendiri, tetapi hubungannya tidak semuanya sama. Ada empat jenis, dan mencampurnya adalah cara tercepat membuat kantor berantakan.

| Jenis hubungan | Artinya | Contoh |
|---|---|---|
| **Serah terima** | keluaran satu jabatan menjadi masukan jabatan berikutnya | brief Mira menjadi jadwal Rian |
| **Gerbang** | satu jabatan boleh menghentikan pekerjaan jabatan lain | Omar menolak video Doni |
| **Perbaikan** | penolakan dikembalikan ke pemilik sebelumnya, bukan dilanjutkan | aset gagal kembali ke Dewi, bukan ke Kiki |
| **Umpan balik data** | angka pekan lalu mengubah keputusan pekan depan | laporan Vera menjadi masukan brief Mira |

Dua jalur di kantor ini **tidak saling memberi masukan langsung**. Jalur konten dan jalur percakapan bertemu hanya di dua tempat, yaitu laporan Vera dan persetujuan pemilik.

---

## 2. Peta jalur konten

```
  PEMILIK
     │  arahan 1-3 kalimat (mode A)
     ▼
  ┌──────┐  brief sah   ┌──────┐  jadwal   ┌──────┐  naskah   ┌──────┐
  │ MIRA │─────────────▶│ RIAN │──────────▶│ NADIA│──────────▶│ DEWI │
  └──────┘              └──────┘           └──────┘  ┌────────▶└──────┘
      ▲                       │                     │   teks      │ aset
      │ laporan pekan         │ slot tunda          │   slide     ▼
      │                       ▼                     ▼        ┌──────┐
  ┌──────┐               kapasitas             ┌──────┐     │ OMAR │
  │ VERA │◀───────────────────────────────────│ DONI │────▶└──────┘
  └──────┘     angka       aset+video         └──────┘   video    │
      ▲                                     skrip ▲         gerbang
      │                                           │             │ lulus
      │                                           │             ▼
      │                                     ┌──────┐        ┌──────┐
      └─────────────────────────────────────│ KIKI │◀───────│ lulus│
                       bukti terbit         └──────┘        └──────┘
                                                │
                                                ▼  tautan bukti
                                             KANAL LUAR
```

Urutan serah terimanya satu arah, kecuali dua panah balik: penolakan Omar dan laporan Vera.

---

## 3. Peta jalur percakapan

```
  KANAL (unggahan orang lain)
        │  unggahan publik
        ▼
   ┌──────┐  calon + skor   ┌──────┐  draf    ┌────────┐  setuju  ┌──────┐
   │ BAYU │────────────────▶│ SINTA│─────────▶│ PEMILIK│─────────▶│ KIKI │
   └──────┘                 └──────┘          └────────┘          └──────┘
        ▲                        ▲                                   │
        │ daftar akun 7 hari     │ alasan tolak kirim                │ terkirim
        └────────────────────────┴───────────────────────────────────┘
```

Jalur ini berdetak lebih cepat daripada jalur konten, yaitu setiap 2 jam untuk mencari dan dua jendela untuk menulis, tetapi jumlahnya dibatasi keras 20 kiriman per hari.

---

## 4. Tabel serah terima

Setiap baris adalah satu kontrak. Kalau kontraknya tidak terpenuhi, pekerjaan berikutnya tidak boleh mulai.

| # | Dari | Ke | Yang berpindah | Syarat mulai di penerima | Kalau gagal |
|---|---|---|---|---|---|
| H-1 | Pemilik | Mira | arahan, lini, larangan | arahan memuat lini dan sasaran | Mira bertanya maksimal tiga pertanyaan |
| H-2 | Mira | Rian | `brief/<pekan>.md` | `status: sah` | Rian tidak menjadwalkan apa pun |
| H-3 | Rian | Nadia | slot bertanggal di `jadwal/` | slot berstatus `terjadwal` | Nadia tidak menulis |
| H-4 | Rian | Dewi | format dan tanggal slot | aset diam punya tanggal | Dewi tidak menyusun |
| H-5 | Rian | Doni | format video dan tanggal | slot video punya tanggal | Doni tidak menyunting |
| H-6 | Nadia | Dewi | teks per slide | `lolos_larangan: true` | Dewi menunggu |
| H-7 | Nadia | Doni | tabel adegan | total durasi di bawah 60 detik | Doni menandai `bahan_kurang` |
| H-8 | Dewi | Doni | sampul video | sampul 1080 kali 1920 | Doni menunda render |
| H-9 | Dewi | Omar | aset PNG plus `meta.json` | `meta.json` lengkap | aset tidak masuk antrean |
| H-10 | Doni | Omar | video plus `meta.json` | `meta.json` lengkap | video tidak masuk antrean |
| H-11 | Omar | Kiki | tanda `lulus` | laporan menyebut ambang | Kiki tidak mengantrekan |
| H-12 | Mira | Pemilik | antrean balasan untuk disetujui | draf patuh dan kemiripan di bawah 85 persen | manusia menolak, kembali ke Sinta |
| H-13 | Pemilik | Kiki | tanda setuju antrean | status antrean `disetujui` | Kiki tidak mengunggah |
| H-14 | Kiki | Vera | `terbit/`, `terkirim/` | tautan atau pesan gagal tercatat | Vera menandai data belum tersedia |
| H-15 | Omar | Vera | `review/` dan `review/pola-*` | laporan punya ambang | Vera menandai metrik belum dapat dihitung |
| H-16 | Vera | Mira | `laporan/<pekan>.md` | angka punya sumber | brief berbunyi "menunggu data" |
| H-17 | Bayu | Sinta | calon plus skor | tautan dan kutipan ada | Sinta tidak menulis |
| H-18 | Sinta | Pemilik | draf dengan konteks dan kemiripan | keenam pemeriksaan lolos | pemilik menolak |
| H-19 | Kiki | Bayu | daftar akun yang sudah dibalas | `terkirim/` terisi | Bayu memantau akun terlarang |
| H-20 | Pengadaan aset lewat CDN | Doni | bahan dari `cdn.kroombox.com` plus `sumber.json` | hash cocok dan lisensi bukan `tidak_boleh` | Doni menandai `bahan_kurang` atau `menunggu_unggah_besar` |

Dua puluh kontrak. Kalau salah satu longgar, rantainya putus di situ, bukan di tempat lain.

---

## 5. Titik gerbang

Ada tiga gerbang di seluruh kantor, dan hanya tiga. Gerbang adalah satu-satunya tempat pekerjaan boleh berhenti karena keputusan orang lain.

| Gerbang | Pemegang | Yang ditahan | Aturan keputusan |
|---|---|---|---|
| G-1, mutu | Omar | video dan aset | hanya `lulus` yang boleh masuk antrean, dan setiap penolakan wajib menyebut ambang |
| G-2, persetujuan | Pemilik | antrean konten dan balasan | tanpa tanda setuju, Kiki tidak bergerak |
| G-3, batas keras | Kiki | kiriman ke kanal | 20 balasan per hari, jeda 3 menit, kemiripan 85 persen |

Yang penting, **Mira bukan gerbang**. Dia menyaring dan mengurutkan, tetapi tidak berwenang meloloskan apa pun ke publik.

---

## 6. Panah balik dan cara memperbaikinya

Tanpa panah balik, kesalahan menumpuk sampai antrean penuh. Ada empat panah balik di kantor ini.

```
Omar ──tolak──▶ Mira ──keputusan──▶ Nadia / Dewi / Doni
  │                                     │
  └───────────────review ulang◀─────────┘

Kiki ──kemiripan tinggi──▶ Sinta
Kiki ──token gagal───────▶ Pemilik
Vera ──anomali───────────▶ Mira
```

**Aturan K-1, kembali ke pemilik, bukan ke koordinator.** Video yang gagal karena kalimat dikembalikan ke Nadia. Aset yang gagal karena warna dikembalikan ke Dewi. Kalau semuanya dikembalikan ke Mira, dia jadi birokrasi, bukan kepala.

**Aturan K-2, dua kali gagal berarti ganti bahan.** Slot yang gagal dua kali tidak dicoba ketiga kalinya dengan bahan yang sama. Mira memutuskan memperbaiki sudut atau menunda slot.

**Aturan K-3, setiap pengembalian mencatat alasan yang bisa dieksekusi.** Elemen, ukuran, ambang, perbaikan. Tanpa empat itu, pengembalian dianggap tidak sah.

---

## 7. Ritme satu hari

Tabel ini yang membuat serah terima terlihat wajar, karena jamnya memang bertingkat. Kalau semua jabatan masuk bersamaan, sebagian akan duduk menunggu.

| Jam | Jabatan | Kegiatan | Menunggu apa |
|---|---|---|---|
| Senin 07:00 | Vera | laporan pekan lalu | berkas pekan lalu lengkap |
| Senin 08:30 | Mira | brief pekan | arahan pemilik atau data Vera |
| Senin 09:00 | Rian | jadwal pekan | brief berstatus sah |
| 09:30 sampai 12:00 | Nadia | naskah slot hari itu | slot bertanggal |
| 11:00 sampai 13:00 | Dewi | aset diam | teks per slide |
| 13:00 sampai 16:00 | Doni | video | adegan dan sampul |
| 16:00 sampai 17:00 | Omar | periksa semua keluaran | aset dan video plus `meta.json` |
| 17:00 sampai 18:00 | Kiki | antrean besok | tanda lulus dari Omar |
| 09:00 sampai 21:00, tiap 2 jam | Bayu | pantau percakapan | kata kunci dari brief |
| 10:00 sampai 12:00, 14:00 sampai 16:00 | Sinta | draf balasan | calon dari Bayu |
| 12:30 dan 16:00 | Mira | saring draf | draf dari Sinta |

**Yang tidak boleh terjadi.** Nadia menulis untuk slot yang belum bertanggal, Dewi mendesain dari naskah yang belum lolos larangan, Doni merender tanpa sampul, atau Kiki mengantrekan tanpa tanda lulus. Empat hal ini adalah penyebab paling umum rantai putus.

---

## 8. Bottleneck dan kapasitas

Tiga titik yang menentukan kecepatan seluruh kantor.

| Titik | Kapasitas | Akibat kalau jebol |
|---|---|---|
| Doni | 1 video per hari | slot video tertunda, dan slot tertunda menumpuk di pekan berikutnya |
| Omar | 4 keluaran per hari, satu jam | kalau lebih, ada yang lolos tanpa diperiksa |
| Persetujuan pemilik | 2 jendela sehari | kalau terlewat, unggahan bergeser sehari penuh |

Karena itu Rian membatasi kalender dengan angka, bukan dengan harapan: satu video per hari, dua aset diam per hari, maksimal tiga slot per pekan sebagai bawaan.

---

## 9. Kalau satu jabatan berhenti

Tabel ini menjawab pertanyaan yang paling sering muncul saat kantor dipakai: siapa yang kena kalau satu orang mati.

| Jabatan berhenti | Efek langsung | Efek sehari kemudian | Efek sepekan |
|---|---|---|---|
| Mira | tidak ada brief | produksi berhenti di semua jalur konten | kantor kosong, hanya jalur percakapan jalan |
| Rian | brief tanpa tanggal | Nadia menebak prioritas | slot bertumpuk di satu hari |
| Nadia | tidak ada naskah | Dewi dan Doni menunggu | slot hangus |
| Dewi | tidak ada aset diam | format carousel hilang | feed hanya video |
| Doni | tidak ada video | slot video tertunda | antrean menumpuk dua pekan |
| Omar | tidak ada gerbang mutu | keluaran menumpuk di antrean | ada yang lolos tanpa saringan |
| Kiki | tidak ada kiriman | antrean menumpuk | tidak ada yang terbit, dan Vera tanpa data |
| Vera | tidak ada angka | Mira memilih dari kesan | keputusan kehilangan dasar |
| Bayu | tidak ada calon | Sinta kosong | jalur percakapan mati |
| Sinta | calon menumpuk | jendela waktu habis | kerja Bayu sia-sia |

Perhatikan dua yang paling mahal, yaitu Kiki dan Doni. Keduanya bukan jabatan paling pintar, tetapi keduanya satu-satunya jalur keluar bagi seluruh kerja kantor.

---

## 10. Yang tidak saling terhubung

Bagian ini sama pentingnya dengan yang terhubung, supaya tidak ada yang mengarang hubungan.

| Pasangan | Kenapa tidak terhubung |
|---|---|
| Bayu dan Doni | dua jalur berbeda, tidak ada bahan yang berpindah |
| Sinta dan Nadia | nada balasan dan naskah konten ditulis terpisah, hanya berbagi larangan dari Mira |
| Vera dan Kiki | Vera membaca keluaran Kiki, tetapi tidak memberi perintah |
| Omar dan Bayu | Omar tidak menilai percakapan, hanya konten |
| Pemilik dan Dewi | tidak ada jalur langsung, semua lewat Mira atau Rian |

Kalau ada yang menyambung dua pasangan di atas, itu tanda alur mulai menyimpang dari rancangan.

---

## 11. Kriteria alur ini benar

1. Setiap jabatan punya minimal satu masukan dan satu keluaran yang bisa ditunjuk berkasnya.
2. Tidak ada jabatan yang mulai bekerja tanpa syarat mulai terpenuhi.
3. Semua pengembalian berhenti di pemilik pekerjaan, bukan di koordinator.
4. Hanya tiga gerbang, dan tidak bertambah tanpa keputusan tertulis.
5. Lingkaran tertutup, yaitu Vera memberi angka ke Mira, dan angka itu mengubah brief pekan berikutnya.
6. Dua jalur bertemu hanya di laporan dan persetujuan.

---

## Terkait

- [[Peta Kantor jagoai-virtual]] denah, state, dan perilaku visual
- [[Multi Tenant jagoai-virtual]] rencana multi organisasi
- [[Brief Karyawan jagoai-virtual]] brief tetap per agent yang bisa diperbarui
- [[PRD jagoai-virtual]]
- [[Roster Karyawan jagoai-virtual]]
- [[Buku Pegawai jagoai-virtual]]
- [[Aset Produksi jagoai-virtual]] asal bahan video dan aturan lisensi
- [[Rincian Tugas jagoai-virtual]]
- [[jagoai-virtual]] catatan jangkar proyek
