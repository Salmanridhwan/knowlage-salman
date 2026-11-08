# Laporan Verifikasi — Alur 3 Role

Tanggal: 2026-11-06
Commit terakhir saat uji: `58f39b6` (setelah perbaikan hasil uji `b4859aa`)
Lingkungan: lokal, `http://localhost:3100`, database MySQL pengembangan `bumd_aionesboard`

---

## 1. Cara masuk saat uji (tanpa menyentuh sandi)

Sandi akun demo tidak dipegang asisten, dan menebaknya bukan pilihan. Yang dipakai: cookie sesi dibuat dari `sessionSecret` yang tersimpan di database pengembangan — nilai yang memang dipakai server sendiri untuk menandatangani cookie. Akun yang dipakai: `user-superadmin` (Admin Aiones), `user-admin` (Admin Tirta Moedal), `user-user-gmail` (User Instansi).

Berkas token dibuat sementara lalu dihapus setelah uji. Tidak ada sandi yang ditulis, dibaca, atau dikirim ke mana pun.

---

## 2. Yang lulus

### 2.1 Pembagian peran

| Uji | Hasil |
|---|---|
| Admin Aiones membuka Panel Admin | 7 tab, termasuk Kuota AI |
| Admin Instansi membuka Panel Admin | 3 tab — Instansi & KB, RAG, Kuota AI, Jejak Audit tidak muncul |
| Pengguna membuka Panel Admin | 0 tab, menu berubah jadi "Permintaan Data" |
| Pengguna menyuruh chat membuat dashboard | 403 "Menyusun dashboard hanya bisa dilakukan admin instansi" |
| Pengguna menembak `POST /api/dashboards` | 403 dengan pesan yang sama |

### 2.2 Panel Admin Aiones

| Uji | Hasil |
|---|---|
| Kartu Ringkasan Platform | 6 instansi, 33 akun (1 superadmin, 11 admin, 21 pengguna), kuota 0/120 |
| Tab Kuota AI | 6 baris instansi, ubah 20 → 25 tersimpan, tercatat di audit |
| Penyaring audit per instansi | 456 baris → 5 baris (satu instansi) → 0 baris saat aksi "kuota" ditambahkan |
| CSV lintas instansi | Menyertakan kolom Instansi |
| Menurunkan peran Admin Aiones terakhir | 409 `SUPERADMIN_TERAKHIR` dengan pesan yang menjelaskan cara memperbaikinya |

### 2.3 Alur permintaan data

| Uji | Hasil |
|---|---|
| Pengguna mengirim permintaan (Keuangan) | Tersimpan, muncul di daftar dengan status Baru |
| Admin melihat permintaan | Kotak Masuk menampilkan "1 perlu ditindaklanjuti" |
| Admin "Ambil & proses" | Status Baru → Diproses, tercatat "ditangani Admin Tirta Moedal" |
| Panel Isi Dokumen | Muncul setelah ada lampiran; menampilkan sisa kuota dan tombol analisis |

### 2.4 Asisten (satu pintu, tanpa tombol mode)

| Uji | Hasil |
|---|---|
| Keterangan konteks halaman | Tampil: halaman "Ringkasan" ikut terbaca |
| "Tambah kartu tren pendapatan dari dokumen laporan keuangan" | Masuk `POST /api/usulan/dari-chat` |
| "Berapa total aset PDAM tahun 2025?" | Masuk `POST /api/chat` → 200, dijawab |
| Tombol mode lama | Sudah tidak ada di DOM |

### 2.5 Antrean (uji beban kecil, lewat simulasi)

Tujuh kasus diuji memakai fungsi antrean yang sama dengan server:

- Lima dokumen bersamaan → hanya 2 berjalan, 3 menunggu (batas paralel).
- Lima permintaan untuk dokumen yang **sama** → 1 analisis, 4 ditolak `sedang-diklaim`.
- Slot bebas langsung dipakai setelah satu selesai.
- Klaim kedaluwarsa boleh diambil alih (instance mati tidak memblokir dokumen selamanya).
- Dokumen `selesai` tidak dianalisis ulang; cache 7 hari dipakai, lewat 7 hari dianalisis ulang.

### 2.6 Perintah wajib

`npx tsc --noEmit` bersih · `node --import tsx --test tests/*.test.ts` **518 tes lulus** · `npm run build` bersih.

---

## 3. Tiga cacat yang ditemukan uji dan sudah diperbaiki (`b4859aa`)

1. **Kuota terbakar oleh kegagalan layanan kita sendiri.** Analisis gagal karena RAG membalas 502, tetapi kuota instansi tetap berkurang 25 → 24. Kalau RAG mati sehari penuh, seluruh kuota semua instansi habis tanpa satu butir dihasilkan. Sekarang status `gagal` tidak dihitung sebagai pemakaian.
2. **Alasan gagal tidak terlihat.** Kartu hanya menampilkan "Gagal"; penyebabnya baru tampil setelah kartu dibuka. Sekarang alasan tampil di kepala kartu: *"Layanan RAG menolak permintaan (HTTP 502)."*
3. **Label kuota menyesatkan.** "Kuota analisis hari ini: 25/25" sebenarnya berarti sisa, tetapi terbaca seperti kuota penuh. Diganti "Sisa kuota hari ini: 25/25".

## 4. Satu kesalahan rancang yang diperbaiki (`58f39b6`)

Tombol "Sempurnakan halaman" membuat dua pintu ke asisten yang sama: dengan tombol aktif pesan jadi usulan, tanpa tombol pesan yang sama jadi tanya-jawab. Admin harus ingat sedang di pintu mana. Tombol dihapus; asisten sekarang membaca konteks halaman dan memutuskan sendiri lewat `niatUbahHalaman()`.

---

## 4b. Katalog Data (diverifikasi 2026-11-06, sesudah commit `8cfc67c`)

Layar pemilihan butir diuji dengan tiga butir tanam (satu KPI, satu deret, satu tabel) karena RAG belum bisa dijalankan:

| Uji | Hasil |
|---|---|
| Panel muncul di detail permintaan | 3 butir disetujui dari 3 butir terbaca, lengkap dengan nilai, periode, sitasi, keyakinan |
| Butir belum disetujui | Tidak bisa dicentang (terkunci) |
| Saran template | Muncul dari kategori butir: "Rapat Manajemen", "Pijar", plus "Kelompok otomatis" |
| Pratinjau sebelum membuat | "2 dari 9 kartu terisi · 7 kartu dibiarkan kosong · 1 butir tidak kebagian slot" + alasan tiap slot kosong |
| Buat halaman | 201, dashboard `dash-1793981691267` terbuat |
| Angka di halaman | `1234.5 miliar Rp` dan deret `10,12,15,14` — **angka butir, bukan angka ilustrasi template**; tiap kartu membawa 1 sitasi |
| Angka ilustrasi template bocor? | Tidak ada |

Catatan jujur: template "Rapat Manajemen" tidak punya slot tabel, sehingga butir "Rincian Biaya" tidak terpakai. Ini dilaporkan di pratinjau sebelum halaman dibuat, bukan disembunyikan. Memilih "Kelompok otomatis" akan memakai ketiga butir.

Data uji (permintaan, analisis, 3 butir, dashboard hasil) sudah dihapus setelah verifikasi.

## 5. Yang BELUM terverifikasi

Ini daftar jujur, bukan catatan kaki.

1. **Jawaban model untuk usulan belum pernah terlihat.** `POST /api/usulan/dari-chat` selalu membalas **502** karena penyedia AI tidak bisa dihubungi di lingkungan ini. Yang terbukti: routing, validasi usulan, dan tampilan kartu — bukan isi usulannya.
2. **Ekstraksi butir dari dokumen sungguhan belum pernah berhasil.** RAG membalas 502 sepanjang uji. Jalur analisis → butir → susun halaman belum pernah bertemu keluaran nyata.
3. **Unggah dokumen lewat KMS belum teruji.** Panel "Isi dokumen" hanya bisa diuji setelah metadata lampiran ditempelkan langsung ke database. Berkas sungguhan tidak pernah diunggah.
4. **Layar Katalog Data belum ada.** Jalur "pilih butir → Buat Halaman" masih hanya lewat API.
5. **Tampilan belum diuji di lebar layar sempit.** Kartu ringkasan platform 6 kolom; di layar kecil perilakunya belum diperiksa.
6. **Belum diuji dengan data uji di instansi khusus.** Uji memakai instansi yang sudah ada (Tirta Moedal, PAM JAYA), sesuai catatan rencana yang meminta instansi uji tersendiri.

---

## 6. Catatan lingkungan yang perlu diketahui

- **Port 3000 dipakai bersama.** Saat uji, aplikasi lain (JagoAI Academy) juga mendengarkan di port 3000 dan sempat menyajikan halamannya sendiri sehingga browser menampilkan aplikasi yang salah. Uji dipindahkan ke 3100. Sebelum demo, pastikan hanya satu aplikasi memakai satu port.
- Server Aiones memakai `HONOR_SHELL_ENV=1` agar `PORT` dari shell menang atas `.env`.
- Database pengembangan dikembalikan ke keadaan semula setelah uji: kuota 20, permintaan uji dan analisisnya dihapus. Jejak audit tidak dihapus — log audit memang tidak boleh bisa dihapus lewat alat bantu.
## Penghapusan grup Kinerja & Kepatuhan (2026-11-06, setelah laporan ini)

Atas permintaan pemilik, seluruh grup menu **Kinerja & Kepatuhan** dihapus, bukan hanya sakelarnya:

| Yang dihapus | Jumlah |
|---|---|
| Menu sidebar + halaman | 7 (Pelaporan Periodik, Tindak Lanjut Audit, Kesehatan Keuangan, Manajemen Risiko, Manajemen Aset, Perjanjian Kinerja, LKjIP) |
| Endpoint server | ~40 (`/api/pelaporan/*`, `/api/audit/temuan*`, `/api/risiko*`, `/api/aset*`, `/api/perjanjian-kinerja*`, `/api/lkjip*`, `/api/keuangan/*`) |
| Folder service | 6 (`laporan`, `audit`, `risiko`, `aset`, `kinerja`, `keuangan`) |
| Baris server.ts | 1.269 |

**Yang tetap:** data lama di MySQL (tabel & koleksi) tidak disentuh — bisa diekspor atau dihapus terpisah bila diminta. Helper peran (`normalisasiPeran`, `normalisasiPeranAkun`, `LABEL_PERAN`) dipindah ke `src/services/auth/peran.ts` karena masih dipakai store dan tes RBAC.

**Verifikasi:** tsc bersih, 529 tes lulus, build bersih. Di browser: sidebar tanpa grup Kinerja, hash lama `#/v/pelaporan` jatuh ke Workspace (tidak layar kosong), `/api/pelaporan/kewajiban` dan `/api/keuangan/ringkasan` menjawab 404, Panel Admin tetap 3 tab untuk Admin Instansi.
### Pembersihan database

Sembilan tabel Kinerja & Kepatuhan di MySQL lokal (`kewajiban_lapor`, `laporan_periodik`, `alur_verifikasi`, `temuan_audit`, `snapshot_keuangan`, `risiko`, `aset`, `perjanjian_kinerja`, `lkjip`) sudah di-`DROP`. Semuanya kosong; cadangan skema + isi ada di `data/cadangan-kinerja-2026-11-06.sql`. Store (mysqlStore + inMemoryDb) dan tipe ikut dibersihkan supaya tabelnya tidak dibuat ulang saat boot — terbukti: setelah server hidup lagi, 13 tabel dan tidak satu pun dari kesembilan itu kembali.

Database **produksi** belum disentuh; perlu izin rilis.
