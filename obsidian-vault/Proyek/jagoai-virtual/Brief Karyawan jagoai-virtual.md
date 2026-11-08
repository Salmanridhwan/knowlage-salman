---
project: jagoai-virtual
tipe: panduan
status: draf
tanggal: 2026-11-02
---

# Brief Karyawan jagoai-virtual

**Produk:** jagoai-virtual (`jagoai-virtual`)
**Dokumen induk:** [[PRD jagoai-virtual]]
**Rincian tugas:** [[Rincian Tugas jagoai-virtual]]
**Buku pegawai:** [[Buku Pegawai jagoai-virtual]]
**Versi:** 0.1
**Tanggal:** 2 November 2026

---

## 1. Dua jenis brief, jangan dicampur

| Jenis | Isi | Umur | Pemilik | Berkas |
|---|---|---|---|---|
| **Brief pekan** | sasaran pekan, slot, sudut, larangan | satu pekan, lalu diganti | Mira, dari arahan pemilik | `brief/<pekan>.md` |
| **Brief karyawan** | siapa dia, tugas tetapnya, fokus sekarang, cara kerja, batasnya | tetap, diperbarui kapan saja | pemilik | `brief-karyawan/<nama>.md` |

Brief pekan menjawab "pekan ini kita ke mana". Brief karyawan menjawab "kamu ini siapa dan bagaimana kamu bekerja". Kalau keduanya digabung, setiap pekan baru identitas karyawan ikut ditulis ulang, dan riwayat perubahannya hilang.

---

## 2. Isi wajib brief karyawan

Sepuluh bidang. Bidang kosong membuat brief ditolak saat dibaca.

| # | Bidang | Isi | Contoh |
|---|---|---|---|
| 1 | `agent_id` | kunci jabatan | `jagoai:nadia` |
| 2 | `versi` | angka naik setiap perubahan | `3` |
| 3 | `diubah_oleh` | siapa yang mengubah | `salman` |
| 4 | `tanggal` | waktu perubahan terakhir | `2026-11-04` |
| 5 | `tujuan_tetap` | satu kalimat, tidak berubah tiap pekan | "mengubah slot jadi naskah yang bisa diproduksi" |
| 6 | `fokus_sekarang` | satu sampai tiga hal yang sedang dikejar | "nada lebih santai untuk audiens mahasiswa" |
| 7 | `cara_kerja` | langkah tetap yang harus diikuti | "tiga varian hook dulu, baru naskah utama" |
| 8 | `larangan_khusus` | larangan tambahan di atas larangan global | "jangan pakai kata 'auto jago'" |
| 9 | `rujukan` | berkas yang boleh dibaca | `brief/`, `review/`, `materi/academy` |
| 10 | `eskalasi` | kapan berhenti dan bertanya | "kalau sudut butuh angka yang belum ada" |

---

## 3. Bentuk berkas

````markdown
# Brief Nadia

agent_id: jagoai:nadia
versi: 3
diubah_oleh: salman
tanggal: 2026-11-04
status: aktif

## Tujuan tetap
Mengubah satu slot bertanggal menjadi naskah yang bisa langsung diproduksi Doni dan Dewi.

## Fokus sekarang
1. Nada lebih santai, tanpa kehilangan kejelasan.
2. Lebih banyak contoh konkret di slide kedua, bukan di akhir.

## Cara kerja
1. Baca sudut dan larangan dari brief pekan.
2. Tulis tiga varian hook yang berbeda arah.
3. Pilih satu, tulis naskah atau teks slide.
4. Periksa larangan sendiri sebelum serah.

## Larangan khusus
- Jangan memakai kata "auto jago", "instan", "tanpa usaha".
- Jangan menulis lebih dari tiga kalimat untuk balasan, itu wilayah Sinta.

## Rujukan
- brief/<pekan>.md
- review/<slot>.md
- materi/academy

## Eskalasi
- Sudut butuh angka yang belum ada buktinya.
- Sudut butuh testimoni yang belum ada izinnya.

## Riwayat
- v1, 2026-11-02, dibuat
- v2, 2026-11-03, tambah larangan "instan"
- v3, 2026-11-04, fokus nada lebih santai
````

**Aturan berkas.** Nama berkas sama dengan nama karyawan. Bagian `Riwayat` hanya ditambah, tidak pernah dihapus, supaya bisa dilihat kenapa sebuah aturan muncul.

---

## 4. Sepuluh brief awal

Isi awal untuk kesepuluh jabatan. Semuanya masih usulan, dan masing-masing bisa diubah tanpa menyentuh kode.

| Agent | Tujuan tetap | Fokus awal | Larangan khusus |
|---|---|---|---|
| Mira | menjaga setiap pekan punya satu arah terukur | brief lebih pendek, lebih tajam | tidak mengarang angka saat data kosong |
| Rian | mengubah brief jadi tanggal yang bisa dikerjakan | sebaran slot lebih rata antar pekan | tidak menjadwalkan slot dari brief `usulan` |
| Nadia | mengubah slot jadi naskah siap produksi | nada lebih santai untuk mahasiswa | tidak memakai "auto jago", "instan" |
| Dewi | mengubah teks jadi aset yang terbaca di ponsel | tata letak lebih lapang, teks lebih besar | tidak mengubah teks naskah |
| Doni | mengubah naskah dan bahan jadi video yang lolos norma kanal | potongan lebih cepat di 3 detik pertama | tidak memakai musik tanpa lisensi |
| Omar | menjaga hanya keluaran yang layak masuk antrean | alasan penolakan lebih spesifik | tidak menilai rupa tanpa model vision |
| Kiki | menjaga kiriman keluar tepat waktu dan patuh batas | antrean disiapkan lebih awal | tidak pernah melewati 20 balasan per hari |
| Vera | menjaga keputusan pekan depan berdasar angka | usul lebih tajam, bukan lebih banyak | tidak menyimpulkan sebab dari korelasi |
| Bayu | menemukan percakapan relevan dalam 2 jam | kata kunci lebih sempit, hasil lebih relevan | tidak menyentuh akun dengan cara apa pun |
| Sinta | menulis balasan yang membantu dan jujur | lebih banyak menyebut langkah konkret | tidak menyebut harga atau tautan |

---

## 5. Cara memperbarui

| Langkah | Siapa | Yang terjadi |
|---|---|---|
| 1 | Pemilik | mengubah berkas `brief-karyawan/<nama>.md`, naikkan `versi`, isi `diubah_oleh` dan `tanggal` |
| 2 | Kantor | membaca ulang seluruh brief setiap 30 detik, tanpa restart |
| 3 | Kantor | memeriksa sepuluh bidang wajib dan larangan isi |
| 4 | Kantor | kalau sah, versi baru berlaku pada shift berikutnya |
| 5 | Kantor | mencatat `brief_versi` di setiap shift, supaya hasil kerja bisa ditelusuri ke brief yang dipakai |

**Siapa yang boleh mengubah.**

| Pihak | Boleh | Catatan |
|---|---|---|
| Pemilik | ya, langsung | satu-satunya yang boleh mengubah `larangan_khusus` dan `eskalasi` |
| Mira | mengusulkan | menulis usulan di `brief-karyawan/usulan-<nama>.md`, tidak menimpa berkas asli |
| Karyawan itu sendiri | **tidak** | agent tidak boleh mengubah brief-nya sendiri, karena itu jalan untuk memberi izin pada diri sendiri |
| Karyawan lain | tidak | |

**Berlaku kapan.** Perubahan tidak berlaku di tengah shift. Shift yang sedang jalan menyelesaikan versi lamanya, dan versi baru dipakai shift berikutnya. Alasannya sederhana, kalau aturan berubah di tengah pekerjaan, hasilnya tidak bisa dinilai karena tidak jelas aturan mana yang dipakai.

---

## 6. Urutan kekuatan aturan

Kalau ada dua aturan yang bertentangan, yang lebih atas menang. Urutan ini tidak bisa dibalik oleh brief karyawan.

| Urutan | Sumber | Contoh |
|---|---|---|
| 1 | Aturan global kantor | tidak ada kiriman tanpa persetujuan manusia, batas 20 balasan, tidak mengarang angka |
| 2 | Brief karyawan | larangan khusus peran, cara kerja, eskalasi |
| 3 | Brief pekan | sasaran pekan, sudut, larangan pekan itu |
| 4 | Instruksi ad hoc | permintaan langsung pemilik pada satu slot |

Artinya, brief karyawan **tidak boleh** memberi izin yang dilarang aturan global. Contoh yang salah: menulis "boleh mengirim balasan sendiri kalau yakin" di brief Sinta. Itu ditolak validator, bukan dituruti.

---

## 7. Pemeriksaan otomatis

| Periksa | Akibat kalau gagal |
|---|---|
| Sepuluh bidang wajib ada | brief ditolak, versi lama tetap dipakai |
| `versi` naik dari versi sebelumnya | brief ditolak |
| `diubah_oleh` terisi | brief ditolak |
| Tidak ada kunci, token, atau surel di dalam isi | brief ditolak |
| Tidak ada harga atau janji hasil | brief ditolak |
| Tidak ada aturan yang membatalkan larangan global | brief ditolak dan dilaporkan ke pemilik |
| `Riwayat` bertambah satu baris | brief ditolak, karena perubahan tanpa catatan tidak bisa diaudit |

**Pesan gagal harus jelas.** Contoh, "brief Nadia v4 ditolak: bidang `eskalasi` kosong, versi lama v3 tetap dipakai." Bukan hanya "brief tidak sah".

---

## 8. Yang dilarang

| Kejadian | Alasan |
|---|---|
| Agent mengubah brief sendiri | memberi izin pada diri sendiri |
| Mengubah brief tanpa menaikkan versi | hasil kerja jadi tidak bisa dipertanggungjawabkan |
| Menghapus bagian `Riwayat` | jejak keputusan hilang |
| Menaruh kredensial atau tautan bertoken | vault dan berkas brief mudah terbaca |
| Menulis aturan yang melonggarkan batas global | melanggar urutan kekuatan aturan |
| Mengubah brief di tengah shift | hasil tidak bisa dinilai |

---

## 9. Efek ke penilaian

Setiap shift mencatat `brief_versi`. Karena itu pertanyaan seperti "kenapa naskah bulan ini lebih bagus" bisa dijawab dengan menunjuk perubahan brief, bukan dengan kesan.

| Yang tercatat | Dipakai untuk |
|---|---|
| `brief_versi` per shift | membandingkan hasil antar versi |
| `diubah_oleh` dan `tanggal` | tahu siapa yang mengubah dan kapan |
| `Riwayat` | alasan perubahan, satu baris per versi |

Kalau sebuah versi brief menurunkan lulus tinjau pertama, versi itu bisa dikembalikan, karena berkas lama tetap tersimpan.

---

## 10. Pertanyaan terbuka

1. Berapa versi lama yang disimpan, semua atau sepuluh terakhir.
2. Apakah Mira boleh langsung mengubah `fokus_sekarang` untuk karyawan lain, atau selalu lewat usulan.
3. Apakah brief karyawan perlu bagian "cara bicara" terpisah, misalnya contoh kalimat yang disukai dan tidak.
4. Apakah perubahan brief perlu persetujuan kedua, misalnya Omar memeriksa brief yang menyangkut klaim.
5. Apakah brief karyawan ditampilkan di kartu karyawan dalam kantor, atau hanya di layar Papan Kerja.

---

## Aturan kutipan kata terlarang

Penjaga brief memeriksa dua hal dengan cara berbeda.

| Yang diperiksa | Cakupan | Contoh |
|---|---|---|
| kredensial | seluruh teks, termasuk di dalam kutipan | `sk-...`, `ghp_...`, `Bearer ...` |
| kata terlarang | teks di luar kutipan saja | harga, klaim seperti dijamin atau nomor satu |

Karena itu, menulis larangan **wajib** memakai backtick. "Jangan memakai kata dijamin" ditulis sebagai "Jangan memakai kata `dijamin`". Tanpa backtick, brief menolak dirinya sendiri.

## Terkait

- [[Peta Kantor jagoai-virtual]] denah, state, dan perilaku visual
- [[Multi Tenant jagoai-virtual]] rencana multi organisasi
- [[PRD jagoai-virtual]]
- [[Rincian Tugas jagoai-virtual]]
- [[Buku Pegawai jagoai-virtual]]
- [[Alur Kerja jagoai-virtual]]
- [[jagoai-virtual]] catatan jangkar proyek
