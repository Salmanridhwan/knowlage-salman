# Alur 3 Role — Aiones Boards

Dokumen ini menjelaskan siapa boleh apa, dan bagaimana satu permintaan data berjalan dari pengguna sampai menjadi halaman dashboard. Ditulis untuk dibaca manusia, bukan untuk mesin.

Terakhir diperbarui: 2026-11-06 (commit `58f39b6`).

---

## 1. Tiga peran

| Peran | Sebutan di aplikasi | Inti pekerjaannya |
|---|---|---|
| `pengguna` | User Instansi | Mengajukan permintaan data, melampirkan dokumen, melihat hasil. **Tidak bisa** membuat atau mengubah dashboard. |
| `admin` | Admin Instansi | Menindaklanjuti permintaan: analisis dokumen, menyetujui butir, menyusun halaman. Hanya untuk instansinya sendiri. |
| `superadmin` | Admin Aiones | Mengelola platform lintas instansi: instansi, akun, konfigurasi RAG, kuota AI, jejak audit. |

Peran disimpan di akun (`role`), bukan di menu. Menyembunyikan menu saja tidak cukup — setiap endpoint memeriksa peran sendiri, karena URL bisa diketik langsung.

---

## 2. Perjalanan satu permintaan data

```
Pengguna                     Admin Instansi                 Hasil
────────                     ──────────────                 ─────
1. Buka "Permintaan Data"
2. Isi bidang + data
   yang diminta
3. Kirim  ───────────────►  4. Kotak Masuk (badge
                               "perlu ditindaklanjuti")
                            5. Klik permintaan
                            6. "Ambil & proses"
                            7. Lampirkan dokumen
                            8. "Analisis isi dokumen"
                               (AI membaca dokumen)
                            9. Tinjau butir + sitasi
                               Setujui / Tolak
                           10. Susun halaman dari butir
                           11. Rapikan lewat asisten
                           12. Tandai selesai  ─────────►  13. Pengguna melihat
                                                              halaman hasil
```

### 2.1 Yang dikerjakan pengguna

- Menu **Permintaan Data** → **Permintaan Baru**.
- Isi: Bidang (Keuangan/Operasional/Pelayanan/SDM/Kinerja/Umum), Prioritas, Data yang diminta (wajib), Arah dashboard (opsional), tenggat (opsional).
- Setelah tersimpan, dokumen bisa dilampirkan.
- Pengguna melihat status dan tanggapan admin di halaman yang sama.

Kalau pengguna mencoba menyusun dashboard (lewat chat atau API), jawabannya:

> "Menyusun dashboard hanya bisa dilakukan admin instansi. Ajukan permintaan data lewat menu Permintaan Data."

### 2.2 Yang dikerjakan Admin Instansi

- Menu **Kotak Masuk** → daftar permintaan instansinya.
- **Ambil & proses** mengubah status `baru` → `diproses` dan mencatat siapa yang menangani.
- **Lampirkan dokumen** → dokumen ikut terindeks ke knowledge base instansi.
- **Analisis isi dokumen** → AI membaca dokumen, menghasilkan butir data berkategori beserta sitasi (dokumen + halaman + kutipan).
- Setiap butir bisa **disetujui**, diubah, atau **ditolak**. Hanya butir yang disetujui yang boleh dipakai menyusun halaman.
- **Buat halaman dari butir** → halaman tersusun, angka diambil apa adanya dari butir (bukan dikarang model).
- **Sempurnakan lewat asisten** → lihat bagian 3.

### 2.3 Yang dikerjakan Admin Aiones

Panel Admin punya 7 tab, dan **hanya** Admin Aiones yang melihat semuanya:

| Tab | Isi |
|---|---|
| Ringkasan | Kartu lintas instansi: instansi, akun per peran, permintaan perlu tindakan, analisis AI, kuota hari ini |
| Pengguna & RBAC | Semua akun, termasuk mengangkat/menurunkan peran |
| Instansi & KB | Daftar instansi + knowledge base masing-masing |
| Konfigurasi RAG | Provider, base URL, API key (terenkripsi) |
| Kuota AI | Pemakaian per instansi hari ini + batas harian |
| Ambang Batas | Aturan alert |
| Jejak Audit | Log lintas instansi, bisa disaring per instansi/aksi/pengguna/waktu |

Admin Instansi hanya melihat 3 tab: Ringkasan, Pengguna, Ambang Batas — semuanya lingkup instansinya sendiri.

**Catatan (2026-11-06):** tab "Tampilan Menu Instansi" dihapus. Fitur itu mematikan menu Kinerja & Kepatuhan per instansi, dan karena instansi baru masuk dengan semua menu mati, lima dari enam instansi berakhir dengan 0/7 menu — halamannya ada tapi tidak bisa dibuka siapa pun. Sekarang ketujuh menu selalu tampil untuk semua instansi.

**Catatan (2026-11-06, lanjutan):** setelah itu pemilik meminta grup menu itu dihapus sekaligus — bukan hanya sakelarnya. Ketujuh halaman Kinerja & Kepatuhan, endpoint-nya, dan service di baliknya sudah tidak ada lagi. Aplikasi sekarang berdiri di atas empat hal: Workspace (dashboard builder), Permintaan Data, Repositori Dokumen, dan Panel Admin.

---

## 3. Menyempurnakan halaman lewat asisten

Tidak ada tombol khusus. Buka asisten saat sebuah halaman terbuka, lalu tulis seperti biasa.

| Yang ditulis | Yang terjadi |
|---|---|
| "Tambah kartu tren pendapatan dari dokumen laporan keuangan" | Dibuatkan **usulan** + tombol Terapkan. Halaman belum berubah. |
| "Berapa total aset PDAM tahun 2025?" | Dijawab dari dokumen. Halaman tidak disentuh. |

Asisten membedakannya lewat `niatUbahHalaman()` — deterministik, tanpa model, supaya hasilnya tidak berubah-ubah:

- Kata tanya di awal kalimat menang atas kata kerja: *"berapa kartu yang perlu ditambah?"* → pertanyaan.
- Kalimat menyuruh tetap perintah walau memuat kata tanya: *"tolong tambahkan grafik, berapa lama prosesnya?"* → usulan.
- *"buat dashboard baru"* bukan urusan halaman ini.
- *"tambahan data"* bukan perintah menambah.

**Kenapa usulan dulu, bukan langsung berubah:** angka yang masuk halaman harus bisa ditelusuri. Usulan yang tidak menyebut sumber dokumen ditolak server, bukan diterapkan diam-diam. Kalau satu langkah usulan mustahil, seluruh usulan dibatalkan — halaman tidak berubah setengah jalan.

---

## 4. Pagar yang tidak bisa dilewati

| Pagar | Alasan |
|---|---|
| Angka hanya dari butir yang disetujui | Model tidak boleh mengarang angka |
| Usulan wajib menyebut sumber dokumen | Tanpa sitasi, angka tidak bisa diperiksa |
| Batas 9 kartu per halaman | Halaman penuh tidak bisa ditembus lewat chat |
| Kuota harian per instansi | Satu instansi boros tidak menghabiskan jatah instansi lain |
| Analisis gagal tidak memakai kuota | Gangguan layanan kita bukan kesalahan instansi |
| Admin Aiones terakhir tidak bisa diturunkan/dihapus | Kalau hilang, tidak ada yang bisa mengelola platform lewat aplikasi |
| Admin Instansi tidak bisa menarik log instansi lain | Parameter `tenantId` dari mereka dipaksa ke instansinya sendiri |

---

## 5. Batas yang masih ada

1. **Belum pernah diuji dengan AI sungguhan.** Penyedia RAG dan model di lingkungan pengembangan membalas 502, jadi ekstraksi butir, usulan asisten, dan susun-halaman-dari-butir belum pernah bertemu keluaran model nyata.
2. **Unggah dokumen lewat KMS belum teruji** — panel "Isi dokumen" hanya diuji dengan metadata lampiran, bukan berkas sungguhan.

### 5.1 Menyusun halaman dari Katalog Data

Di detail permintaan, admin membuka **Katalog Data**, mencentang butir yang ia percaya (hanya yang sudah disetujui bisa dicentang), memilih bentuk halaman — saran template muncul otomatis dari kategori butir, atau "Kelompok otomatis" bila tidak ingin memakai template — lalu menekan **Buat halaman**.

Sebelum menekan, layar menampilkan pratinjau jujur: berapa kartu yang akan terisi, berapa yang dibiarkan kosong, dan alasan tiap slot kosong (mis. "belum ada butir angka tunggal (KPI) yang disetujui"). Slot kosong tidak dipasang di halaman dan tidak diisi angka contoh.
## Satu akun Admin Instansi = satu instansi

Gerbang "boleh lintas instansi" **hanya** `bolehPindahInstansi(role)` = `superadmin`. Jangan pakai `isAdminRole` untuk itu: `isAdminRole` sengaja mencakup `admin` (untuk membuka panel admin), dan memakainya di sini pernah membuat Admin Instansi PAM JAYA melihat keenam instansi, 33 akun lintas BUMD, dan bisa membaca dashboard instansi lain lewat `?tenantId=`.

Yang dijaga aturan ini: daftar instansi, `effectiveTenantId()`, daftar akun panel admin, sunting/hapus akun, pembuatan akun, persetujuan pendaftaran, dan angka ringkasan panel.
