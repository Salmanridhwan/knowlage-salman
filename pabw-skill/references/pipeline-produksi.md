# Pipeline Produksi Modul PABW (skrip, gambar, docx)

## Inventaris `_tools/`

```
konversi-modul-pabw.py   sumber polos -> .md terstruktur + .docx (praktikan; --asprak opsional)
pasang-gambar.py         [GAMBAR x.y — …] + baris caption -> ![Gambar x.y <caption>](../_gambar/Gambar_x_y.png)
regenerasi-docx.py       pandoc ulang .md berisi gambar -> .docx (naskah praktikan)
render_gambar.py         fungsi render: render_terminal, render_tree, render_kode (panel editor), render_mvc, render_routing
buat-gambar-modulN.py    jalankan perintah nyata + render + simpan ke _gambar/
kumpulkan-gambar-modul1.py
```

Semua dijalankan dengan **`python`** (venv Hermes; sudah memuat `python-docx` + Pillow). `python3`
tidak ada di mesin ini — memanggilnya menggagalkan perintah sebelum skrip berjalan.

Salinan yang benar-benar dipakai adalah yang di `_tools/` folder kerja (mis.
`_tools/pasang-gambar.py` mendukung placeholder berakhiran huruf `b`/`c`/`d`). Skrip di
`scripts/` skill ini adalah cadangan dan bisa ketinggalan fitur — bandingkan dulu sebelum
menimpa versi kerja.

Contoh lengkap:

```
python _tools/konversi-modul-pabw.py "_sumber_v2/Modul 02 - ... (SUMBER).md" \
    --judul "Modul 02 - Memulai dengan Laravel" --praktikan praktikan
python _tools/pasang-gambar.py "praktikan/Modul 02 - ... (PRAKTIKAN).md" --folder-gambar ../_gambar
python _tools/regenerasi-docx.py "praktikan/Modul 02 - ... (PRAKTIKAN).md"
```

`regenerasi-docx.py` menerima nama folder (semua `Modul*.md` di dalamnya) ATAU satu berkas
`.md` — pakai bentuk berkas agar modul lain tidak ikut ditulis ulang.

## Berkas sumber (format penulisan)

- Judul modul diapit banner `=====`.
- Blok kode: **pakai pagar eksplisit ```` ``` ````** untuk blok perintah/SQL/diagram, dan biarkan
  blok `<?php … ?>` terdeteksi otomatis. Pagar dari berkas sumber kini diteruskan apa adanya
  (termasuk pagar berlatar bahasa seperti ```` ```json ````).
- PHP yang ditulis tanpa penutup `?>` (mis. cuplikan `routes/web.php`) rawan: pendeteksi blok
  bisa menyedot baris berikutnya. Bila itu terjadi, tambahkan `?>` atau bungkus dengan pagar.
- **Judul bagian WAJIB dikelilingi baris kosong di berkas sumber.** Materi Praklabs berupa
  teks hasil salin PDF yang dipotong per baris keras, jadi judul menempel tanpa baris kosong;
  pandoc lalu menggabungkannya dengan isi jadi satu paragraf
  ("1. Memahami Konsep MVC 1.1 Konsep dasar MVC Model-View-Controller (MVC) adalah ...").
  Konverter HANYA memisahkan otomatis nomor BERTINGKAT (1.1 / 2.3) dan huruf "(a) X"; judul
  bernomor TUNGGAL ("2. Pengenalan Laravel Tinker (REPL)") harus sudah punya baris kosong di
  atas dan di bawahnya di berkas sumber.
- **ATURAN PENOMORAN (dua sisi berlawanan — jangan disederhanakan tanpa uji ulang):**
  1. Nomor BERTINGKAT selalu di-escape (`1.1` → `1\.1`), supaya pandoc tidak membaca "1."
     sebagai penanda butir dan Word tidak menampilkan "2. 1 Konsep dasar MVC".
  2. Nomor TUNGGAL hanya di-escape bila **berdiri sendiri** (baris kosong di atas & di
     bawahnya). Tanpa aturan ini pandoc menyambungnya ke daftar sebelumnya: judul
     "2. Pengenalan Laravel Tinker (REPL)" pernah tampil sebagai **6.** karena menempel
     daftar 5 butir di atasnya.
  3. Butir daftar sungguhan JANGAN PERNAH di-escape (aturan lama "pendek & tanpa titik"
     salah menangkap butir daftar): butir jadi teks lalu butir berikutnya menempel
     ("1. Apa perbedaan utama ... biasa? 2. Jelaskan istilah ...") ATAU kalimat terbelah
     karena baris pertama butir yang terpotong ikut dianggap judul.
  Hasil yang benar: setiap sub-bab mulai dari angka 1 lagi (1., 2., 3. ...), tidak ada nomor
  yang menyambung dari daftar sebelumnya.
- **Verifikasi penomoran yang menentukan:** jangan mengandalkan teks Markdown (pandoc menulis
  ulang nomornya). Baca `word/numbering.xml` + `numPr` tiap paragraf, hitung counter per
  (numId, ilvl), lalu bandingkan dengan nomor di berkas sumber.
- **Berkas docx sedang dibuka Word** (ada `~$<nama>.docx`): penulisan gagal dan pipeline
  otomatis menulis varian `(BERISI GAMBAR).docx`. Minta user menutup Word lebih dahulu;
  jangan menganggap berkas kanonik sudah diperbarui.
- Placeholder gambar: `[GAMBAR x.y — deskripsi apa yang tampak]` diikuti baris caption
  `Gambar x.y <judul>` (judul = judul sub-bab terkait).
- Tabel teks `| A | B |` diikuti baris pemisah `+---+---+`.
- Gambar LEPAS tanpa caption (bagian Tugas Akhir): tulis langsung
  `![](../_gambar/Tugas_Akhir_<n>_<m>.png)` pada berkas sumber — diteruskan sebagai gambar
  tanpa caption.
- Penanda `<!--KUNCI-->` sudah tidak dipakai (naskah asprak tidak dibuat lagi).
- **Banner judul TIDAK BOLEH dipakai bersama dua judul.** Pola `= / JUDUL1 / = / JUDUL2 / =`
  membuat JUDUL2 gagal dikonversi: pipeline membaca `= / JUDUL1 / =` lalu melompat 3 baris,
  sehingga baris `=` di tengah ikut termakan dan JUDUL2 jatuh menjadi teks biasa
  (`1\.4.1  Transisi …` + heading kosong `## `). Setiap grup judul harus punya pasangan `=`
  sendiri dan dipisahkan baris kosong. Perbaikannya: sisipkan `=` baru sebelum JUDUL2.
- **Banner nyasar** (`=` / baris kosong / `=` / JUDUL / `=`) menghasilkan heading kosong `## `
  dan judulnya jadi teks biasa. `konversi-modul-pabw.py` kini membuang satu baris banner
  kosong lalu lanjut; kalau tetap muncul, rapikan sumbernya.

## Aturan gambar

**Penyusun gambar = agen, bukan user.** Jalankan program NYATA, jangan mengarang keluaran.

1. **Keluaran terminal (PHP CLI)** — jalankan skrip lewat `subprocess`, ambil stdout+stderr,
   render PNG bergaya Windows Terminal (`render_terminal`).
2. **Halaman web** — Chrome headless:
   `chrome.exe --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=2
   --window-size=W,H --screenshot=<abs path> "<url>"`. URL berisi spasi → pakai `%20`.
3. **phpMyAdmin** — lebih mudah lewat browser: isi `#input_username` = `root`, submit,
   lalu `.../index.php?route=/sql&db=…&table=…` dan tangkap layar.
4. **Diagram alur & struktur direktori** — Pillow (`render_mvc`, `render_routing`,
   `render_tree`), gaya VS Code gelap.
5. **Palet `render_gambar.py` dua tema**: `tema="gelap"` (default, dipakai Modul 1–3) dan
   `tema="terang"` (dipakai Modul 4 ke atas — kutipan kode menyatu dengan blok kode naskah yang
   berlatar putih `#F6F8FA`). `render_terminal()`/`render_kode()` menerima argumen `tema=`;
   skrip per modul (`_tools/buat-gambar-modulN.py`) yang menentukan. Jangan mencampur tema
   dalam satu modul.

Tata letak diagram: **satu lajur-x per arah** — dua panah yang memakai koridor sama akan
terlihat menyatu. Susun bertingkat (Pengguna → Controller → Model → DB, View di kolom kanan)
dengan lajur turun di kiri dan lajur naik di kanan. Verifikasi tiap diagram dengan
`vision_analyze` SEBELUM dipasang: garis bersilang, ujung panah menggantung, label menempel
line, teks keluar batas.

Simpan di `_gambar\Gambar_<n>_<m>.png` (nama kanonik). Ukuran: `dpi = lebar_px / (15.5 / 2.54)`
supaya lebarnya ~15,5 cm saat masuk Word.

## Pitfalls pipeline gambar

- **Placeholder di dalam blok kode memutus pagar** — `pasang-gambar.py` menaruh gambar SETELAH
  pagar penutup dan melacak status fence; selalu cek `pagar seimbang: True`.
- **Caption ganda** — bisa ada di dalam fence DAN sesudahnya; skrip membuang duplikatnya.
- **`render_terminal` menerima `keluaran` sebagai bagian tuple `blok`**, bukan argumen keempat
  terpisah (pernah TypeError).
- **`dict` kwargs yang memuat `anchor` bentrok** dengan `d.text(..., anchor=...)`; simpan
  `anchor` di luar dict.
- **Jangan render diagram berkali-kali tanpa verifikasi visual** — geometri biasanya perlu
  3–4 iterasi, verifikasi tiap iterasi dengan `vision_analyze`.
- **DOCX terkunci Word** (`~$…docx` ada, WinError 32) saat regenerasi → tulis ke
  `<nama> (BERISI GAMBAR).docx`. JANGAN kill WINWORD sendiri (perubahan user bisa hilang).

## Membelah gambar panjang (keluaran JSON terminal dan panel kode)

Keluaran `curl -i` yang ditata (envelope + dua objek bersarang) mudah melewati h/w 1,15.
Jangan menutupinya dengan memangkas isi — belah pada batas baris dan tulis satu placeholder per
potongan. Dua helper di `buat-gambar-modul<N>.py`:

```python
def panel_json(nomor, judul, perintah, isi, maks=18):
    for i, potong in enumerate(chunks(isi.split("\n"), maks)):
        akhiran = "" if i == 0 else chr(ord("a") + i)   # b, c, d
        # Gambar_6_13.png, Gambar_6_13b.png, ...

def panel_kode(nomor, berkas, isi, penanda, ukuran=9):
    # potong pada baris yang memuat penanda: "public function store", "public function update"
    # panel lanjutan memakai mulai=supaya nomor baris melanjutkan berkas aslinya
```

Angka yang terukur pada mesin ini:

- **18 baris per potongan** untuk `render_terminal` (lebar ±800 px). 24 baris menghasilkan
  h/w 1,26.
- **Panel kode dipotong per method**, bukan per nomor baris. 30–35 baris per panel pada
  `ukuran=9` masih lolos. Header berkas saja (16 baris) tidak perlu dipisah dari method pertama
  bila totalnya di bawah 40 baris.
- **Panel kode yang SEMPIT justru dibesarkan fontnya.** `render_kode` memakai tinggi tetap
  (bilah judul + padding ±204 px) yang tidak ikut menyusut, sehingga berkas pendek dengan baris
  pendek (mis. kelas pembungkus 38 baris) tetap 1,15–1,4 berapa pun belahannya. Menaikkan
  `ukuran` dari 9 ke 12 melebarkan panel lebih cepat daripada tingginya dan menurunkan rasio ke
  ±1,08. Ini kebalikan dari mengecilkan font, yang selalu memperburuk.
- **Hitung ulang setelah menambah gambar**: `audit-gambar.py` mencetak "melewati gerbang: N".
  Target 0 sebelum konversi, dan jumlah baris `![` di `.md` harus sama dengan jumlah PNG.

## Pitfalls pipeline docx

- **`$` di prosa** (mis. `extract($data)`) dibaca pandoc sebagai rumus matematika → WAJIB
  reader `-tex_math_dollars`.
- **Reader pandoc: `gfm+implicit_figures-tex_math_dollars`** (konstanta `READER`). Tanpa
  `+implicit_figures`, gambar jadi paragraf biasa dan **caption tidak tampil**. Jangan pakai
  reader `markdown` (mengubah tanda kutip lurus jadi tipografis).
- **Placeholder bersudut `<...>` dimakan pandoc** sebagai tag HTML mentah: contoh format
  `"KAT-<id> | <namaKategori>"` pernah tercetak `"KAT- | "` di naskah praktikan. Ditangani
  otomatis oleh `escape_sudut()` (escape `<`/`>` di prosa, di luar pagar kode dan backtick).
- **Komentar `# ...` pada `.htaccess`** mudah tertukar dengan heading Markdown — script
  memakai pre-pass indeks judul agar baris itu tetap di dalam blok kode.
- **Baris seperti "Soal 1 (OOP dasar) 25%, ..."** jangan jadi heading; pola heading
  Tugas/Soal wajib memuat pemisah `—` ("Tugas 1 — ...").
- **Tabel WAJIB berpipa pembuka dan penutup** (`| A | B |`), baris pemisah `+---+---+` yang
  berdiri **TEPAT di baris berikutnya** (tanpa baris kosong di antaranya). `rapikan_tabel()`
  mensyaratkan: baris judul memuat ≥2 pipa, baris sesudahnya hanya berisi `-` `+` `|` dan
  memuat `+`, lalu baris data memuat pipa. Baris kosong antara judul dan pemisah membuat tabel
  lolos jadi prosa tanpa peringatan, dan laporan menunjukkan `'tabel': 0` — bandingkan angka itu
  dengan jumlah tabel di sumber, jangan cuma cek `pagar_seimbang`.
- **Tata letak tabel kini dirapikan otomatis oleh `poles_docx()`** (revisi Modul 03, 2026-10-04).
  Tanpa ini pandoc membagi lebar kolom RATA, sehingga pada tabel pengujian
  (`URL | Jenis Rute | Yang Harus Tampil`) "GET web" terpotong jadi dua baris, dan baris judul
  bisa berdiri sendiri di dasar halaman tanpa satu pun data. Tiga hal yang dikerjakan:
  (a) `lebar_kolom()` membagi lebar 16 cm proporsional panjang isi dengan lantai 2 cm/kolom;
  (b) `w:cantSplit` pada tiap baris supaya satu baris tidak terbelah antar halaman;
  (c) `w:keepNext` pada baris judul supaya ia tidak terpisah dari data, plus `w:tblHeader`
  tetap diulang; (d) garis tabel (`w:tblBorders` semua sisi) karena gaya "Table" bawaan
  pandoc hanya memberi garis bawah pada baris judul sehingga tabel tampak seperti kolom teks
  lepas; (e) `w:keepNext` pada paragraf pengantar tabel (mis. "Tabel pengujian:") supaya
  labelnya tidak tertinggal sendirian di halaman sebelumnya. Lebar yang diset di sel saja
  DIABAIKAN Word bila `tblW`/`tblGrid` tidak ikut disamakan — set ketiganya. Verifikasi:
  ekspor PDF (Word COM `ExportAsFixedFormat`) lalu periksa halamannya dengan `vision_analyze`.
- **Jangan menganggap tabel "sudah rapi" dari struktur docx saja.** Keluhan user pada Modul 03
  ("ini di rapihin") datang dari tabel yang: tanpa garis, kolomnya sama lebar, judulnya
  terpisah dari data, dan labelnya tertinggal di halaman sebelumnya. Semua itu hanya terlihat
  setelah diekspor ke PDF dan dilihat gambarnya.
- **Cek laporan script**: `pagar_seimbang: True`, `penanda_sisa: 0`, `terlarang: []`, dan
  `poles.tabel` sesuai jumlah tabel di sumber (script menolak naskah yang masih memuat
  DAFTAR GAMBAR, front matter, atau catatan `_gambar/`).
- **GEJALA gambar tidak tertanam di docx** (mis. 18 baris `![…]` tetapi docx hanya memuat 8
  gambar, dan caption yang hilang SELALU yang terakhir berurutan): penyebabnya baris gambar
  berada DI DALAM blok kode, sehingga pandoc mencetaknya sebagai teks. Penyebab kedua: satu
  pagar kode tidak pernah tertutup, sehingga seluruh sisa naskah ikut jadi kode.
  Cara memastikan: `python` — jalankan penghitung pagar + cek tiap baris `![` apakah sedang
  di dalam pagar. Perbaikan di `konversi-modul-pabw.py`: konstanta `STOP_KODE` membuat baris
  `[GAMBAR …]`, baris caption `Gambar x.y …`, dan baris pagar selalu MENGAKHIRI blok kode.
  Setelah itu jalankan ulang konversi → pasang-gambar → regenerasi.
- **Pagar kode harus dikenali lewat regex `^\s*``` `**, bukan pencocokan persis `"```"`:
  pagar berlatar bahasa (```` ```json ````) pernah membuat paritas pagar salah → tabel tidak
  terbentuk dan muncul peringatan "pagar kode tidak seimbang". Sudah diperbaiki di keempat
  tempat (ke_markdown, rapikan_tabel, buang_blok_kode_kosong, periksa).
- **Perbandingan reader pandoc untuk naskah panjang**: `gfm+implicit_figures` dan
  `markdown+implicit_figures` bisa menghasilkan jumlah gambar tertanam BERBEDA pada naskah
  yang sama. Bila jumlahnya kurang, cek dulu letak baris gambar (pitfall di atas) sebelum
  mengganti reader.
- **`ke_docx()` menjalankan pandoc dari folder naskah** supaya jalur relatif `../_gambar/`
  ketemu dari folder kerja mana pun.
- **Batas gambar adalah TINGGI (16,5 cm), dan menyusutkan tinggi ikut mengecilkan LEBAR.**
  Pandoc hanya menyamakan lebar (~14,82 cm); `poles_docx()` lalu mematok tinggi 16,5 cm
  (dilaporkan di `info["gambar_dikecilkan"]`). Area teks halaman Letter dengan margin 2,5 cm
  hanya **16,59 cm** lebar, sehingga PNG dengan rasio tinggi/lebar di atas ~1,15 dipaksa menyusut
  sampai lebarnya sempit dan teks terminal di dalamnya tidak terbaca.
  **Gerbang wajib sebelum konversi:** `python scripts/audit-gambar.py _gambar/Gambar_N_*.png`
  (skrip di skill ini) — melaporkan h/w tiap PNG dan menandai yang melewati batas. Yang ditandai
  dipotong jadi dua berkas, `Gambar_N_M.png` + `Gambar_N_Mb.png`; `pasang-gambar.py` memasang
  berkas `…b` sebagai lanjutan dengan caption `(lanjutan)`. Placeholder berakhiran huruf
  (`[GAMBAR 6.9c — …]`) juga dikenali, dan pencarian berkas `…b` otomatis dilewati bila
  placeholder `…b` ditulis sendiri — tanpa aturan itu gambar `b` masuk DUA kali (gejala: jumlah
  baris `![` di naskah lebih banyak daripada daftar nomor yang dicetak skrip).
  **Jangan mengakalinya dengan mengecilkan font `render_kode`/`render_terminal`** — rasio
  bergantung pada jumlah baris vs panjang baris terpanjang, bukan ukuran font, jadi font kecil
  justru membuat gambar makin kurus. Yang benar: potong keluarannya (buang blok `INFO …`,
  `[PLUGIN_TIMINGS]`, baris kosong beruntun) atau belah di batas alami (per method, per berkas).
- **Atribut `{width=…}` pada baris gambar TIDAK berfungsi** karena reader `gfm` tidak punya
  ekstensi `link_attributes`; menambahkannya ke `gfm` = pandoc error 23. Atur ukuran gambar di
  `poles_docx()`, jangan di berkas `.md`.
- **`composer create-project` gagal di sesi tanpa TTY** (`stdin is not a tty`, exit 1, tanpa
  keluaran lain — termasuk lewat `terminal(background=true)`). Untuk menyalin keluaran aslinya,
  jalankan di foreground; bila tetap gagal, pakai tangkapan yang sudah ada di naskah
  (mis. Gambar 2.3) daripada mengarang keluaran.
- **Jangan edit `.docx` manual** — selalu regenerasi dari berkas sumber.
- **Ekspor PDF memakai Word COM, bukan LibreOffice** (LibreOffice tidak terpasang). Pola yang
  terbukti: skrip `.ps1` per modul (`_tools/ekspor-pdf-m<N>.ps1`) yang membuka `.docx`,
  `ExportAsFixedFormat($pdf, 17, $true, $true, 0, $true, $true, $false)` ke berkas sementara,
  lalu `Move-Item` menimpa PDF lama. Simpan skrip per modul — jangan membuat satu skrip yang
  mengekspor semua modul sekaligus.
  **Jangan menaruh perintah hapus (`Remove-Item`, `rm`) di dalam skrip/berkas perintah yang
  sama** dengan langkah produksi: gerbang keamanan memblokir seluruh perintah sehingga tidak ada
  yang berjalan. Tulis ke nama sementara lalu `Move-Item`, atau hapus di panggilan terpisah.
  Verifikasi hasilnya dengan `pdftotext -layout <pdf> <berkas.txt>` lalu baca berkas itu: semua judul `1.1`–`1.6`, label
  `Tugas N`/`Soal N`, dan tabel harus muncul sebagai teks; `[GAMBAR` yang tersisa berarti ada placeholder yang tidak terpasang.
  **Jangan memeriksa lewat `pdftotext ... -` (stdout)**: keluaran terminal dipotong sekitar 50 ribu karakter,
  sedangkan modul 50 halaman menghasilkan ±85 ribu. Akibatnya frasa yang ada di halaman belakang dilaporkan
  "tidak ditemukan" (pernah membuat kesimpulan palsu bahwa docx/PDF masih versi lama padahal sudah benar).
  Selalu tulis ke berkas (paket `$TMPDIR`) lalu hitung frasa dari berkas itu.
  placeholder yang tidak terpasang.

## Mengukur panjang & memangkas naskah (agar sepadan Modul 1)

Ukur dengan angka, jangan dikira-kira:

- **halaman + kata docx**: Word COM pada SALINAN berkas (berkas kanan user bisa terkunci):
  `powershell -NoProfile -Command "$w=New-Object -ComObject Word.Application; $w.Visible=$false;`
  `$d=$w.Documents.Open('<salinan>.docx',$false,$true); $d.ComputeStatistics(2)"` → halaman.
- kata: `pdftotext -layout <pdf> - | wc -w`; baris kode: hitung baris di dalam pagar;
  ukuran gambar: `<wp:extent cx cy>` pada `word/document.xml` (+ `doc.inline_shapes`).

Profil **Modul 1 final (acuan)**: 22 halaman, 3.785 kata, 14 gambar (total tinggi 109,6 cm,
rata-rata 7,8 cm, maks 15,2 cm), 33 baris listing kode, 1 tabel, 6 soal TP.
Modul 2 sesudah dipangkas: 28 halaman, 3.960 kata, 18 gambar (172,9 cm), 173 baris kode,
2 tabel — jadi selisih halaman datang dari LISTING KODE (+140 baris) dan gambar, BUKAN prosa.
Kalau user minta "lebih singkat lagi", tawarkan buang gambar/memadatkan listing kode; jangan
memangkas prosa sampai fakta atau langkah hilang.

Resep pemangkasan prosa paralel (terbukti di Modul 2: 7.918 → 4.505 kata, −43%):

1. Potong berkas sumber menjadi 8 bagian pada batas baris banner judul → satu berkas per
   subagent, satu panggilan `delegate_task` (8 tugas paralel).
2. Larangan mutlak tiap tugas: blok kode disalin PERSIS, placeholder + baris caption gambar
   utuh dan tetap berdampingan, semua judul utuh (judul bernomor tunggal/huruf tetap diapit
   baris kosong), tabel utuh, fakta teknis tidak berubah, tidak menambah fakta/contoh baru.
3. Rakit hasilnya dengan skrip perakit yang memeriksa: (a) perakitan potongan TANPA suntingan
   harus identik dengan sumber lama — bukti batas potongan tidak menggeser baris;
   (b) blok kode berpagar sama jumlah dan sama isi; (c) `count("<?php")`, jumlah `[GAMBAR `,
   baris caption, gambar lepas Tugas Akhir, banner blok/sub-bab, judul huruf, baris pemisah tabel.
4. Pass kedua hanya untuk bagian yang masih gemuk, dengan target per bagian. Bagian yang
   banyak blok kode punya lantai keras — jangan dipaksa turun dengan mengorbankan kode.
5. Sesudah merakit: `cacat_judul` pada keluaran konversi harus `[]`, dan di docx harus ada
   jumlah `Heading N` yang benar serta TIDAK ada judul bergaya `First Paragraph`.

## Menyisipkan jawaban ke naskah final milik user

Bila user menyerahkan naskah final yang sudah dirapikannya di Word dan meminta bagian Latihan
Jurnal / Tugas Akhir "langsung dijawab", JANGAN regenerasi dari `.md` (rapikan tangan user akan
hilang) — sunting `.docx` itu langsung:

1. **Cadangkan dulu** ke `_sumber_v2/<nama> (final user, sebelum jawaban).docx` dan cek tidak ada
   `~$<nama>.docx` (Word masih membuka).
2. Sisipkan dengan `python-docx`: `paragraf.insert_paragraph_before(teks, style=...)`. Gaya yang
   tersedia di docx naskah modul: `Body Text` (prosa), `Source Code` (kode/keluaran terminal),
   `Captioned Figure` + `Image Caption` (gambar + caption).
3. Gambar jawaban: paragraf bergaya `Captioned Figure` + `run.add_picture(path, width=Cm(14.82))`,
   lalu satu paragraf `Image Caption` berisi `Gambar N.x <judul>`. Ambil tangkapan layar baru dari
   server yang benar-benar berjalan (1200x780): `chrome --headless=new --force-device-scale-factor=2
   --window-size=600,390 --virtual-time-budget=10000` — tanpa `virtual-time-budget` hasilnya blank.
4. Label jawaban: paragraf `Body Text` dengan run **bold** ("Jawaban Tugas N — …"), cukup disisipkan
   sebelum judul tugas/soal berikutnya, atau sebelum baris "Tabel pengujian:" / "Gambar hasil
   pengujian:". Jangan menambah level heading baru kalau hierarki sudah disusun user.
5. **Periksa `numPr`**: paragraf jawaban tidak boleh mewarisi daftar bernomor dari butir tugas
   (verifikasi: 0 label jawaban yang memuat `w:numPr`).
6. **Isi jawaban wajib dari eksekusi nyata hari itu**: `php -v`, `php -m`, `composer --version`,
   `php artisan --version`, `route:list`, `config:clear`, `migrate`, `install:api`, Tinker
   (`DB::table(...)->count()`), dan `curl` JSON — jangan mengarang keluaran. Tabel `migrations`
   (kolom `migration`,`batch`) adalah bukti kuat untuk urutan users/cache/jobs vs personal_access_tokens.
7. Untuk soal esai, hitung `len(teks.split())` dan pastikan masuk rentang soal (mis. 300-400 kata).
8. Bersihkan heading kosong sisa (`p.style.name.startswith("Heading") and not p.text.strip()`) —
   naskah hasil Word sering menyimpannya dan tampil sebagai entri kosong di panel navigasi.
9. Ukur ulang dengan Word COM dan laporkan: jawaban menambah halaman JAUH lebih banyak daripada
   kata (Modul 2: 29 → 39 halaman, 4.690 → 5.647 kata) karena listing kode dan gambar bukti.
   Tawarkan versi ringkas bila user sebelumnya meminta naskah pendek.

- **Penomoran daftar diulang dari 1 di tengah daftar** (gejala nyata: Tugas Pendahuluan
  Modul 03 — soal 1–15, lalu jawaban 1–7 lagi di halaman berikutnya, bukan 9–15). Penyebab:
  daftar pandoc memakai satu `abstractNum` bersama plus `lvlOverride`/`startOverride`, dan Word
  memulai ulang setelah daftar melewati dua kali pindah halaman. Perbaikan ada di
  `rapikan_penomoran()` (dipanggil `poles_docx()`, dilaporkan pada kunci
  `penomoran_diperbaiki`): buang `lvlOverride`, lalu beri setiap `w:num` salinan `abstractNum`
  sendiri. **`nsid` salinan WAJIB diberi nilai unik** — kalau tidak, Word menganggapnya daftar
  yang sama dan penomoran justru menyambung ke daftar berikutnya (soal 1–3 lalu jawaban 4–6).
  Verifikasi WAJIB lewat PDF: penomoran di docx terlihat benar (satu numId, mulai 1) tetapi
  restart itu hanya muncul saat dirender.
- **Uji perilaku daftar/penomoran butuh dua kasus sekaligus**: satu daftar panjang (harus
  menyambung 1..N antar halaman) DAN dua daftar terpisah (harus sama-sama mulai dari 1).
  Perbaikan yang hanya diuji pada satu kasus mudah merusak kasus lain.

## Hasil akhir yang diharapkan

.docx praktikan: H1 Arial Bold 20 pt, H2 Arial Bold 16 pt, H3 Calibri Bold 14 pt, isi
Calibri 11 pt, kode Consolas 9 pt latar `#F6F8FA`, caption gambar rata tengah Calibri Italic
9 pt, margin 2,5 cm, halaman Letter (612x792 pt), tanpa nomor halaman.

Gaya judul itu SUDAH diterapkan otomatis oleh `poles_docx()` (bawaan pandoc biru `0F4761`
dan font tema). Nama gaya di python-docx: `Captioned Figure` untuk paragraf gambar dan
`Image Caption` untuk caption-nya — tetapi pemolesan tetap dicari lewat `style_id`
(`CaptionedFigure`, `ImageCaption`).

Verifikasi akhir per naskah (jalankan dengan `python`, python-docx):

1. `len(doc.tables)` = jumlah tabel di sumber.
2. jumlah `<w:drawing>` pada `word/document.xml` = jumlah baris `![` di `.md`
   (`regenerasi-docx.py` juga mencetak peringatan otomatis bila tidak sama).
3. setiap paragraf `Captioned Figure` diikuti paragraf `Image Caption` berisi
   `Gambar N.x …` (gambar lepas Tugas Akhir memang tanpa caption).
4. `page_width.pt == 612`, `Normal` Calibri 11, `Source Code` Consolas 9.
5. nol sisa artefak markdown di teks: `![`, pagar ```, `[GAMBAR`, `#{1,4} `, `|`.

Model sesi 2026-09-28 **punya vision** (`vision_analyze` berhasil) — pakai untuk memeriksa tiap
hasil render, misalnya diagram dan panel kode. Pendekatan terprogram tetap dipakai sebagai
pemeriksaan tambahan: `PIL.ImageStat` (rata-RGB) + jumlah warna. Halaman putih/terang rata-RGB
~250, halaman gelap (tema gelap Laravel, penampil JSON Chrome) ~10–25; screenshot hitam
rata-rata <5 tanpa teks berarti tangkapan gagal.

## Konversi menggantung (loop tak berujung `ke_markdown`)

Gejala: `konversi-modul-pabw.py` berjalan tanpa keluaran dan tanpa berkas hasil, walau
`--tanpa-docx`; proses memakan memori terus.

Sebab: di `ke_markdown`, cabang blok kode memanggil loop dalam yang `break` pada
`akhir_kode(cur)` **tanpa menaikkan `i`**. Bila baris saat itu juga cocok `START_PAT`, blok jadi
kosong, pagar ```/``` ditulis, `continue`, lalu baris yang sama diuji ulang → berputar.
Pemicu nyata: baris lanjutan placeholder `[GAMBAR …]` yang diawali kata kunci seperti
`CREATE TABLE` (pola `^CREATE (DATABASE|TABLE)`).

Perbaikan (sudah ada di skrip): bila `blok` kosong setelah loop dalam, baris itu dikeluarkan
sebagai teks biasa dan `i` dinaikkan.

Cara memastikan tahap mana yang menggantung — dua probe di `_tools/`:

- `probe-konversi-m3.py` memanggil `ke_markdown` → `pisah_judul_bagian` → `rapikan_tabel` →
  `escape_sudut` → `ke_praktikan` satu per satu dengan waktu tiap tahap; tahap terakhir yang
  tercetak adalah tahap yang menggantung.
- `probe-baris-m3.py` memindai sumber (di luar pagar kode) dan mencetak baris yang cocok pola
  AWAL blok kode DAN `akhir_kode()` — yaitu pemicunya, lengkap dengan nomor barisnya.

## Keluaran Tinker PsySH pada gambar terminal

`php artisan tinker --execute="dump(...)"` mencetak nilai dan keterangan lokasi pada **baris yang
sama**, misalnya `19 // vendor\psy\psysh\src\ExecutionClosure.php(41) : eval()'d code:1`. Jangan
membuang baris yang memuat `eval()'d code` (nilainya ikut hilang — pernah membuat tiga perintah
bergambar tanpa keluaran). Buang hanya ekornya: `l.split(" // ")[0]`.

## Tangkapan layar Postman (Modul 06, 2026-10-31)

User meminta gambar praktik memakai Postman, bukan hanya terminal curl. Alur yang terbukti:

1. Postman desktop tidak terpasang. Unduh langsung (`https://dl.pstmn.io/download/latest/win64`,
   sekitar 200 MB), lalu jalankan `postman-setup.exe /S`. `winget install Postman.Postman` gagal
   karena batas waktu 420 detik. Hasil ada di `%LOCALAPPDATA%\Postman\Postman.exe`.
2. Postman 12 meminta akun. Klik **Continue without an account**.
3. Impor koleksi tanpa dialog berkas: `Set-Clipboard` isi JSON koleksi, `ctrl+v` di kotak impor,
   lalu `enter`.
4. Pindah request dengan klik baris sidebar (x sekitar 150), kirim dengan tombol Send atau
   `ctrl+enter` setelah fokus di kolom URL.
5. Tangkapan disimpan `computer_use`; salin ke `_gambar/_mentah_mN/` lalu ke `_gambar/Gambar_x_yb.png`.

Pitfall:

- **Caption gambar pecahan wajib memakai nomor tanpa huruf.** `[GAMBAR 6.19b — ...]` harus diikuti
  caption `Gambar 6.19 <judul>`, bukan `Gambar 6.19b <judul>`. Bila memakai huruf, konversi membuang
  placeholder dan gambarnya hilang tanpa peringatan sementara teksnya tetap ada.
- Jendela Postman kadang lolos dari daftar jendela walau prosesnya hidup. Pulihkan dengan
  `ShowWindow(hwnd, 9)` dan `SetForegroundWindow` dari PowerShell sebelum menangkap layar.
- Keyboard pada jendela Electron hanya diterima dengan `delivery_mode='foreground'`. Klik latar
  belakang bisa mengenai elemen lain dan membuka halaman autentikasi di peramban.
- Data uji dari Postman ikut masuk basis data (baris soft delete). Bersihkan dengan
  `Barang::withTrashed()->where('kode_barang','BRG-020')->forceDelete()` dan pastikan hitungan
  kembali 19 baris.

## Tangkapan layar halaman yang butuh interaksi (flash, validasi)

`chrome --headless --screenshot` tidak bisa mengisi form, sehingga pesan berhasil dan pesan
error validasi tidak terjangkau. Pakai **puppeteer-core** milik proyek lain:
`NODE_PATH=C:/Salman/PROJEK/JagoAISchool/node_modules node tangkap.cjs`, dengan
`executablePath='C:/Program Files/Google/Chrome/Application/chrome.exe'`, viewport
`{width:980,height:640,deviceScaleFactor:2}` dan `fullPage:true`. Pola yang terbukti:

- kosongkan dulu nilai bawaan input sebelum `page.type()` (input `value="0"` + type "14" menjadi
  "0140");
- urutkan tangkapan: form kosong → submit valid (menambah satu baris) → baru seluruh halaman
  daftar, supaya semua gambar menunjukkan jumlah baris yang sama;
- reset data contoh lewat SQL sebelum menjalankan ulang skrip tangkapan, kalau tidak kode unik
  ditolak pada submit valid.

## Tangkapan layar aplikasi desktop (Postman) lewat computer_use

Modul pengujian API butuh gambar jendela Postman yang asli, bukan tangkapan terminal. Alur yang
terbukti bekerja di mesin ini:

1. **Pasang Postman** bila belum ada. `winget install --id Postman.Postman -e
   --accept-package-agreements --accept-source-agreements --silent` lebih lambat daripada batas
   waktu `terminal`, jadi jalankan di background atau unduh langsung:
   `curl -L -o postman-setup.exe https://dl.pstmn.io/download/latest/win64 && ./postman-setup.exe /S`.
   Hasil: `%LOCALAPPDATA%\Postman\Postman.exe`. Jalankan lewat `Start-Process`, jangan lewat
   `cmd //c start`.
2. **Layar pertama adalah pendaftaran akun.** Klik tautan `Continue without an account`
   (index elemen dari `computer_use` mode `som`). Jangan pernah mengetik kredensial.
3. **Impor koleksi tanpa dialog berkas**: taruh JSON di clipboard
   (`Set-Clipboard -Value (Get-Content -Raw <berkas>)`), tekan `ctrl+v` pada modal Import, lalu
   `return`. Toast `Import Complete` adalah buktinya.
4. **Cari koordinat dengan OCR, bukan menebak.** Pohon aksesibilitas Electron sering kosong pada
   awal. `_tools/ocr-layar.ps1 <png>` mencetak `x  y  tinggi  teks` per baris (butuh path absolut)
   — pakai untuk menentukan baris mana yang harus diklik. Setelah aksesibilitas aktif,
   `capture mode='som'` mengembalikan TreeItem berlabel + bounds native; klik lewat index elemen
   lebih aman daripada koordinat.
5. **Keyboard butuh `delivery_mode='foreground'`** pada jendela kelas `Chrome_WidgetWin_1`;
   klik koordinat tetap bisa background. Kirim permintaan dengan mengeklik kolom URL lalu
   `ctrl+return` — tombol Send biru tidak terbaca OCR.
6. **Jendela yang hilang dari `list_windows` berarti terminimalkan**, bukan tertutup. Pulihkan
   dengan `ShowWindow(hwnd, 9)` + `SetForegroundWindow`, ambil `MainWindowHandle` dari
   `Get-Process -Id <pid>`, lalu capture lagi dengan `app` biasa.
7. **Verifikasi tiap tangkapan sebelum dipasang.** Setiap capture membawa deskripsi vision sendiri;
   pastikan baris status yang diharapkan (`201 Created`, `422 Unprocessable Entity`) dan satu kunci
   JSON benar-benar terbaca. Simpan ke `_gambar/_mentah_mN/` sebagai bukti, lalu salin ke
   `_gambar/Gambar_N_x.png` untuk naskah. Jendela 1280x800 menghasilkan rasio h/w < 1, jadi lolos
   gerbang tanpa dibelah.

Nama gambar mengikuti aturan placeholder pecahan: `[GAMBAR 6.19b — …]` dengan caption
`Gambar 6.19 <judul>`. Sisipkan blok placeholder + caption + satu paragraf penjelas tepat di
sub-bab yang dibahas; konversi lalu memasang gambarnya otomatis.

## Menulis naskah panjang per potongan (fragmen)

Untuk modul panjang (Modul 04–05: ~1.400 baris) jangan menulis satu berkas raksasa dalam satu
panggilan. Tulis per bagian ke `_sumber_v2/_m<NN>_bagian<N>.md` — satu berkas per sub-bab 1.4.x,
plus satu untuk 1.5 dan satu untuk 1.6 — lalu rakit:

1. Baca berkas dasar (1.1–1.3) di depan, sambung fragmen berurutan, tulis sebagai
   `_sumber_v2/Modul NN - … (SUMBER v2).md`.
2. Sesudah merakit, cetak judul tiap sub-bab (`^1\.[1-6]`, `^1\.4\.[0-9]`) dan jumlah
   placeholder `[GAMBAR`; bandingkan dengan daftar gambar yang direncanakan sebelum konversi.
3. Baru jalankan konversi → pasang-gambar → docx → PDF.

Alasannya bukan gaya: tiap panggilan tetap pendek sehingga hasil tidak hilang saat timeout, dan
satu sub-bab bisa disunting ulang tanpa menyentuh bagian lain.

## Menyunting naskah SESUDAH gambar terpasang

`pasang-gambar.py` menulis ulang `.md` praktikan (placeholder → baris `![…]`). Sesudah itu berkas
sumber dan berkas praktikan berbeda, jadi suntingan berikutnya harus dikenakan ke **dua-duanya**:

1. `patch` pada `_sumber_v2/… (SUMBER v2).md` — agar revisi tidak hilang saat pipeline diulang;
2. `patch` pada `praktikan/… (PRAKTIKAN).md` dengan teks yang sama;
3. regenerasi docx dari berkas praktikan (`regenerasi-docx.py` menerima satu berkas `.md`), lalu
   ekspor PDF.

Menyunting hanya berkas sumber adalah kesalahan yang tidak terlihat: `.docx` dan `.pdf` tetap
berisi versi lama, dan yang diserahkan ke user adalah PDF.

## Skrip pengambil keluaran yang berjalan di background

Penangkap keluaran (`composer require`, `breeze:install`, `npm run build`) bisa selesai SETELAH
panggilan terminal kembali, dan berkas teksnya sudah ditulis ke `_gambar/_teks_m<NN>/`. Sebelum
menjalankannya ulang: `process_manage(action='list')` untuk melihat status + exit code, lalu baca
berkas teks yang sudah ada untuk tahu langkah mana yang belum menghasilkan keluaran. Menjalankan
ulang seluruh skrip berarti menyalin proyek sekali lagi dan menimpa berkas yang sudah benar.
