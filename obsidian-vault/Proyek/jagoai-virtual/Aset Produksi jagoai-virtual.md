---
project: jagoai-virtual
tipe: panduan
status: draf
tanggal: 2026-11-02
---

# Aset Produksi jagoai-virtual

**Produk:** jagoai-virtual (`jagoai-virtual`)
**Dokumen induk:** [[PRD jagoai-virtual]]
**Alur kerja:** [[Alur Kerja jagoai-virtual]]
**Rincian tugas:** [[Rincian Tugas jagoai-virtual]]
**Versi:** 0.1
**Tanggal:** 2 November 2026

---

## 1. Masalah yang dijawab

Doni bisa memotong, merender, dan menormalkan suara, tetapi dia **tidak bisa mengarang klip**. Kalau asal bahan tidak ditetapkan, dua hal buruk terjadi: dia memakai klip yang tidak berlisensi, atau dia membuat visual karangan yang terlihat seperti produk JagoAI padahal bukan.

Karena itu bahan tidak "datang sendiri". Ada lima pemasok, satu berkas catatan per bahan, dan satu aturan yang tidak bisa dilanggar, yaitu **berkas tanpa catatan sumber tidak boleh dipakai**.

---

## 2. Lima pemasok aset

| # | Pemasok | Jenis aset | Cara memperoleh | Siapa yang mengerjakan |
|---|---|---|---|---|
| P-1 | Produk sendiri | rekaman layar Academy, tangkapan halaman, alur kursus | dibuka di peramban dan direkam | manusia, dibantu skrip perekam |
| P-2 | Aset merek | logo, warna, huruf, templat sampul | sudah ada di brand kit Canva | Dewi |
| P-3 | Pustaka berlisensi | musik, klip latar | diunduh dari pustaka bebas royalti, lisensi dicatat | manusia memilih, kantor mencatat |
| P-4 | Suara sintetis | narasi video kalau tidak ada perekam suara | dibangkitkan dari teks naskah | kantor, lewat alat suara |
| P-5 | Materi milik sendiri | tangkapan ebook, slide, dokumen | dari berkas yang sudah ada di disk | manusia |

Yang **bukan** pemasok, dan ini sengaja ditulis: mesin pencari gambar, akun orang lain, tangkapan layar dari video orang, dan model gambar. Empat itu tidak bisa dipertanggungjawabkan lisensinya.

---

## 3. Kebutuhan aset dinyatakan lebih dulu

Aset tidak dicari setelah Doni mulai bekerja. Kebutuhan dinyatakan di dua tempat.

| Tahap | Siapa | Apa yang ditulis |
|---|---|---|
| Naskah | Nadia | setiap adegan yang butuh rekaman atau klip ditandai `butuh_bahan` beserta deskripsinya |
| Jadwal | Rian | slot yang punya adegan `butuh_bahan` ditandai `menunggu_aset` |

Kalau tanda itu tidak ada, Doni baru tahu bahan kurang saat mulai menyunting, dan slot itu hangus sehari.

**Bentuk tanda di naskah.**

```
| Adegan | Detik | Visual | Narasi | Bahan |
|---|---|---|---|---|
| 2 | 5-15 | halaman kursus terbuka | langkah pertama | butuh_bahan: rekaman halaman daftar kursus Academy |
| 3 | 15-30 | hasil karya | ini hasilnya | butuh_bahan: tangkapan contoh hasil, minta ke pemilik |
```

---

## 4. Jalur masuk bahan lewat CDN

Bahan dari manusia tidak disalin langsung ke folder proyek. Semua lewat CDN `cdn.kroombox.com`, supaya ada satu pintu masuk, satu URL, dan satu hash per berkas.

**Alur masuk.**

| Langkah | Siapa | Yang terjadi |
|---|---|---|
| 1 | Manusia | mengunggah berkas ke CDN, mendapat URL atau jalur |
| 2 | Manusia atau kantor | menambahkan entri di `aset-masuk/sumber.json`, termasuk hash SHA-256 |
| 3 | Kantor | mengunduh dari CDN ke `aset-masuk/` di latar |
| 4 | Kantor | mencocokkan hash. Tidak cocok berarti berkas ditolak dan diunduh ulang sekali |
| 5 | Doni atau Dewi | hanya memakai berkas yang berstatus `siap` |

**Kredensial.** Hanya kunci yang dibaca dari `.env` lokal, dengan nama `JAGOAI_CDN_API_KEY` dan `JAGOAI_CDN_JWT_TOKEN`. Alamat CDN dan nama proyek ada di `office.toml`, bidang `bahan.cdn_url` dan `bahan.cdn_proyek`, karena keduanya bukan rahasia. Nilainya tidak pernah masuk vault, `office.yaml`, laporan, atau log. Di `sumber.json` yang disimpan hanya jalur berkas dan hash, **bukan** URL bertoken, karena manifest ikut terbaca saat pemeriksaan.

**Batas ukuran.** Nginx CDN membatasi 1 MB per unggahan, dan rekaman video hampir selalu lebih besar. Karena itu berkas besar tidak dipaksa lewat jalur biasa.

| Ukuran berkas | Jalur | Status di kantor |
|---|---|---|
| sampai 1 MB | unggah biasa ke CDN | `siap` |
| di atas 1 MB | unggah terpotong, atau taruh di folder unggah panel lalu catat tautannya | `menunggu_unggah_besar` sampai selesai |

**Aturan undahan.** Maksimal dua percobaan, jeda bertingkat. Gagal dua kali berarti status `blocked` dan orang yang mengunggah diberi tahu, bukan dicoba terus.

---

## 5. Struktur folder

```
konten/<pekan>/<slot>/
  aset-masuk/
    sumber.json          catatan semua bahan
    rekaman-01.mp4
    musik-01.mp3
  naskah.md
  potong/
  video/
```

Doni hanya membaca `aset-masuk/` dan hanya berkas yang tercatat di `sumber.json`. Berkas yang ada di folder tetapi tidak tercatat dianggap tidak ada.

---

## 6. Bentuk `sumber.json`

```json
{
  "slot": "2026-11-06-tt-01",
  "bahan": [
    {
      "berkas": "rekaman-01.mp4",
      "jenis": "rekaman_produk",
      "pemasok": "P-1",
      "asal": "academy.jagoai.dev",
      "lisensi": "milik_sendiri",
      "diambil": "2026-11-04T10:20:00+07:00",
      "oleh": "salman",
      "catatan": "halaman daftar kursus, data akun disensor"
    },
    {
      "berkas": "musik-01.mp3",
      "jenis": "musik",
      "pemasok": "P-3",
      "asal": "https://contoh-pustaka.example/lagu-x",
      "lisensi": "bebas_royalti",
      "atribusi": "tidak wajib menurut halaman lisensi",
      "diambil": "2026-11-04T10:25:00+07:00",
      "oleh": "salman"
    }
  ]
}
```

**Aturan bidang.**

| Bidang | Wajib | Aturan |
|---|---|---|
| `berkas` | ya | nama berkas di `aset-masuk/` |
| `jenis` | ya | rekaman_produk, tangkapan, musik, klip, suara, merek |
| `pemasok` | ya | P-1 sampai P-5 |
| `asal` | ya | tautan atau nama berkas sumber |
| `lisensi` | ya | milik_sendiri, bebas_royalti, berbayar, atau tidak_boleh |
| `hash` | ya untuk bahan CDN | SHA-256 berkas, dicocokkan setelah unduh |
| `jalur_cdn` | ya untuk bahan CDN | jalur berkas di CDN, tanpa token |
| `diambil` | ya | waktu pengambilan |
| `oleh` | ya | siapa yang mengambil |
| `atribusi` | ya untuk pustaka | teks atribusi kalau diwajibkan |

---

## 7. Aturan lisensi

| Lisensi | Boleh dipakai | Syarat |
|---|---|---|
| `milik_sendiri` | ya | rekaman atau tangkapan buatan sendiri |
| `bebas_royalti` | ya | tautan lisensi dicatat, atribusi kalau diwajibkan |
| `berbayar` | ya | bukti pembelian dicatat di `catatan` |
| `tidak_boleh` | **tidak** | tidak masuk folder sama sekali |

**Tiga aturan keras.**

1. Berkas tanpa entri di `sumber.json` tidak dipakai, walaupun ada di folder. Bahan dari CDN wajib punya hash yang cocok.
2. Rekaman yang memuat data pribadi orang lain wajib disensor sebelum masuk, dan penyensoran dicatat.
3. Wajah orang tanpa izin tertulis tidak dipakai, termasuk wajah di tangkapan layar.

---

## 8. Rekaman produk, sumber terpenting

Pemasok P-1 adalah yang paling murah dan paling jujur, karena isinya produk sendiri. Ini juga yang paling sering dibutuhkan, sebab hampir setiap slot menjual sesuatu yang bisa dilihat langsung di Academy.

**Cara mengambil, dua jalur.**

| Jalur | Cara | Kapan dipakai |
|---|---|---|
| Manual | membuka `academy.jagoai.dev` di peramban, merekam layar | sekali, untuk rekaman yang butuh cerita utuh |
| Skrip perekam | membuka halaman tertentu dengan peramban otomatis, mengambil tangkapan pada langkah tertentu | berulang, untuk potongan pendek dan konsisten |

**Daftar periksa sebelum rekaman disimpan.**

| Periksa | Aturan |
|---|---|
| Resolusi | minimal 1080 pada sisi pendek |
| Kursor | disembunyikan atau bergerak pelan, tidak bergetar |
| Data pribadi | nama akun dan surel disensor sebelum masuk |
| Halaman | hanya halaman yang bisa diakses publik, atau akun uji |
| Versi antarmuka | dicatat di `catatan`, karena UI berubah dan rekaman lama cepat basi |
| Kecepatan | rekaman tanpa potongan, pemotongan dilakukan Doni, bukan saat merekam |

**Larangan.** Mengarang tangkapan layar produk. Ini pelanggaran berat, karena hasilnya terlihat seperti bukti padahal bukan.

---

## 9. Musik, klip latar, dan suara

| Jenis | Sumber yang diizinkan | Aturan tambahan |
|---|---|---|
| Musik | pustaka bebas royalti, atau berbayar dengan bukti | satu lagu per slot, jangan dua |
| Klip latar | pustaka berlisensi | maksimal 20 persen durasi video, karena klip stok yang mendominasi terlihat generik |
| Suara narasi | perekaman manusia, atau suara sintetis | kalau sintetis, dicatat `suara: sintetis` di `meta.json` |
| Efek suara | pustaka dengan lisensi jelas | tidak wajib, jangan menambah tanpa alasan |

**Aturan suara sintetis.** Boleh, tetapi harus dicatat. Tiga alasan, yaitu supaya bisa diganti kalau terdengar janggal, supaya jelas saat ada yang bertanya, dan supaya tidak ada dua versi video yang sama sekali berbeda tanpa jejak.

---

## 10. Kalau bahan kurang

| Kondisi | Tindakan | Siapa yang bertindak |
|---|---|---|
| Adegan butuh rekaman produk yang belum ada | tanda `butuh_bahan`, slot `blocked` | manusia mengambil rekaman, maksimal 1 hari |
| Adegan butuh tangkapan yang hanya bisa diambil pemilik | tanda `butuh_bahan`, slot ditunda | pemilik |
| Musik belum dipilih | Doni menunda render, tidak memakai musik asal | manusia memilih dari pustaka |
| Klip latar tidak ada | Doni merender tanpa klip latar, bukan mengarang | Doni, dengan catatan di `meta.json` |

**Aturan penting, menunda lebih baik daripada mengarang.** Slot yang tertunda sehari masih bisa terbit. Slot yang terbit dengan visual karangan tidak bisa ditarik kembali.

---

## 11. Pemakaian ulang dan kedaluwarsa

Aset boleh dipakai ulang, tapi dengan dua syarat.

| Syarat | Aturan |
|---|---|
| Kedaluwarsa | rekaman produk lebih dari 60 hari wajib diperiksa ulang, karena antarmuka berubah |
| Pencatatan | pemakaian ulang dicatat di `sumber.json` slot baru dengan menunjuk berkas asal |

Kalau rekaman lama tidak lagi cocok dengan produk sekarang, berkas dipindah ke `arsip/` dan tidak dipakai lagi, jangan dihapus, supaya bisa dibandingkan kalau ada pertanyaan.

---

## 12. Yang ditolak otomatis

| Kejadian | Akibat |
|---|---|
| Berkas di `aset-masuk/` tanpa entri `sumber.json` | tidak dipakai Doni |
| Lisensi `tidak_boleh` | berkas dihapus dari folder slot |
| Rekaman memuat data pribadi tanpa sensor | berkas ditolak |
| Tangkapan layar produk yang dikarang | slot ditarik, pelanggaran berat |
| Musik tanpa tautan lisensi | render ditolak |
| Suara sintetis tanpa catatan | `meta.json` dianggap tidak lengkap |

---

## 13. Pertanyaan terbuka

1. Siapa yang mengambil rekaman produk secara rutin, manusia atau skrip perekam otomatis. Ini menentukan apakah pengadaan bisa jalan tanpa kamu setiap kali.
2. Jalur mana yang dipakai untuk berkas besar, unggah terpotong atau folder unggah panel. Yang pertama lebih rapi, yang kedua sudah jalan sekarang.
3. Apakah CDN `cdn.kroombox.com` memakai proyek yang sama dengan Academy, atau proyek terpisah khusus bahan sosmed.
2. Pustaka musik mana yang dipakai, karena lisensinya berbeda dan sebagian mewajibkan atribusi di caption.
3. Apakah suara sintetis diterima sebagai narasi utama, atau hanya untuk video pendek tanpa narasi manusia.
4. Apakah tangkapan ebook (PDF) boleh dipakai langsung, atau harus ditata ulang oleh Dewi karena hak tampilannya berbeda.
5. Berapa lama rekaman produk dianggap berlaku, 30 atau 60 hari.

---

## Terkait

- [[Peta Kantor jagoai-virtual]] denah, state, dan perilaku visual
- [[Multi Tenant jagoai-virtual]] rencana multi organisasi
- [[Brief Karyawan jagoai-virtual]] brief tetap per agent yang bisa diperbarui
- [[Alur Kerja jagoai-virtual]]
- [[Rincian Tugas jagoai-virtual]]
- [[Buku Pegawai jagoai-virtual]]
- [[PRD jagoai-virtual]]
- [[jagoai-virtual]] catatan jangkar proyek
