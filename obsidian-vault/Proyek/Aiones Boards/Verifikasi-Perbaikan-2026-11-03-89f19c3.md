# Verifikasi Ronde 3 — commit `89f19c3`
Tanggal: 2026-11-03 · HEAD teruji `89f19c3` "Perbaiki temuan uji: Gaya Semua lintas halaman, chart dari Template Chart, isi halaman minimal 6" (20 file, +790/−243)
Gerbang: `npm test` **303 lulus / 0 gagal** (292 → +11 uji baru) · `tsc --noEmit` bersih · build UI berubah `index-Cv20Iunz.js` → **`index-BnW6Gq7_.js`** ⇒ **produksi wajib redeploy** (masih `e583358`).
Peran: QA murni — tidak mengubah satu baris kode produksi pun.

## 0. Ringkasan verdict

| Kriteria | Status ronde ini | Angka kunci |
|---|---|---|
| **R-3** Gaya Semua / sebagian di canvas | ✅ **LULUS, dua jalur** | asisten **12/12 widget di 5 halaman** (kemarin 3/12); subset **3 kartu di 3 halaman** tepat; harness **14/14**; replika/template wired |
| **R-2** chart wajib dari Template Chart | ✅ asisten **5/5** · ❌ Template Dashboard **0/4 & 0/7** | `server.ts:3120` `chartTemplate:true`; menu ⋮ "Template Chart" (6 bentuk) terbukti menulis `chartId` |
| **R-1** tiap halaman > 5 widget | ⚠️ **terbuka di kode, belum terbukti di run nyata + regresi latensi** | plafon kartu 4→6, `MIN_WIDGET_HALAMAN=6`; simulasi 1 halaman = **8 widget**; run nyata = 3+3 KPI **0 grafik**, 2 run multi-halaman **tidak selesai** |

## 1. R-3 · Gaya Semua — DIPERBAIKI, dibuktikan 3 lapis

Akar kemarin (`App.tsx:648` memakai `activeDashboard.widgets` = proyeksi halaman aktif) hilang; sekarang didelegasikan ke modul baru:
- `src/services/dashboard/gayaSemua.ts` → `terapkanGayaSemua(d, style, target)` memetakan **`tulisProyeksi(d).map(...)`** = semua halaman, lalu memproyeksikan ulang halaman aktif; `App.tsx:637` memanggilnya; `App.tsx:58` impor.
- Uji UI sungguhan (klik Gaya Semua → **Aurora** → Simpan) pada `dash-1793632442112`: **12/12 widget** di 5 halaman ber-`style.desain='aurora'`, `gaya={"desain":"aurora"}`. Kemarin: 3/12.
- Uji UI "beberapa saja" (mode **Pilih beberapa**, centang 3 kartu di halaman Keuangan/Pelayanan/Wilayah → **Neon** → Simpan): tepat **3 widget neon**, **9 tetap aurora**, `gaya.chart` mencatat id terpilih. Modal baru punya sakelar sasaran **"Semua kartu" / "Pilih beberapa"** + daftar kartu ber-prefix halaman + teks "berlaku untuk semua kartu **di semua halaman**".
- Harness fungsi murni pada 2 dashboard asli (`dash-1793632442112` asisten 5 hal; `dash-1793634190833` template 3 hal): **14/14 lulus** (semua halaman kena, proyeksi aktif ikut, target sebagian tidak menimpa yang lain, kartu/font selalu lintas halaman).
- Jalur **Template Dashboard/replika**: `src/components/widgets/konteksGayaReplika.ts` (`gayaKartuReplika`) + `ReplikaHalaman.tsx` + `WidgetChart.tsx`; `tests/gayaReplika.test.ts` (3 uji)assert desain chart dipakai, panel tetap milik template, warna kartu sampai ke KPI/tabel, tanpa gaya = tidak berubah.
- Uji developer sendiri tepat sasaran: `tests/gayaSemua.test.ts` (4 uji: semua halaman, palet 1 widget di halaman lain, dashboard lama tanpa halaman, "ganti beberapa saja" lintas halaman).

Sisa (P2): seleksi sebagian menulis `gaya.chart[id] = palet || 'default'` walau palet tidak dipilih → bisa menimpa palet per-chart yang sudah ada (`gayaSemua.ts` baris perakit `gaya`).

## 2. R-2 · Template Chart — asisten LULUS, jalur Template masih BELUM

- Default dipindah ke katalog: `server.ts:3120` `chartTemplate: true` (dulu `mintaTemplateChart(prompt)`); `mintaTemplateChart` kini praktis tak terpakai di pipeline. Balasan asisten ikut berubah: *"Semua grafik memakai chart dari menu Template Chart … chart tiap kartu lewat menu ⋮ → **Ganti Template Chart**."*
- Pengukuran ulang widget ASLI run kemarin (replay `susunDashboardBerhalaman`, default baru): **5/5 chart punya `chartId`** (`garis-tren`, `combo-batang-garis`, `bar-mendatar-peringkat`); kemarin 1/5. KPI tetap `kpi-kartu`.
- UI per-kartu TERBUKTI: dropdown ⋮ kartu chart menampilkan bagian **"Template Chart"** dengan 6 bentuk siap ganti (`WidgetCard.tsx:278`, disaring `chartKatalogCocok`), editor punya daftar lengkap + catatan "Hanya chart yang datanya tersedia di kartu ini". Klik nyata pada *Tren jumlah pelanggan per tahun* → tersimpan `type=hbar`, `chartId=bar-mendatar-peringkat`.
- Katalog menawarkan **10–13 bentuk** per kartu chart nyata (`chartKatalogCocok`), dan `pakaiChartKatalog` menulis `chartId` + menyelaraskan `type`.
- ❌ **Jalur Template Dashboard belum ikut**: dibuat baru dengan kode baru → `tpl-ringkasan` **0/4** chart ber-`chartId`, `tpl-analitik` **0/7**. Tidak ada `chartId` di `src/services/templates/*`.
- ⚠️ P2: setelah ganti bentuk dari katalog, field `rancangan` **tidak dihapus** (`pakaiChartKatalog`) — bila `chartTemplate` pernah false, rancangan AI bisa bangkit lagi.
- Catatan istilah: id Varian kini `default/ringkasan/analitik/trafik/kaca/…` (label UI tetap Pijar/Lensa/Nadi). `style.desain` = **gaya**, `chartId` = **bentuk** — sudah konsisten di kode; dokumentasi jangan lagi menuntut user "sebut template chart".

## 3. R-1 · halaman > 5 — plafon dibuka, tapi run nyata belum sampai

- `susunHalaman.ts:25` `MAKS_KARTU_PER_HALAMAN` **4 → 6** (KPI tetap 4 ⇒ maks 10/halaman); baru `halamanDiminta.ts:31 MIN_WIDGET_HALAMAN = 6`; segmen punya `cadangan[]` (PDAM & umum) + `butirCadangan()` untuk top-up satu topik; `server.ts` melaporkan `halamanKurang`.
- **Di tegakkan hanya di penataan otomatis** (`susunHalaman.ts:204-220`); `bagiHalamanDiminta` (penempatan halaman eksplisit) tidak memotong → simulasi saya: 9 indikator keuangan nyata ke 1 halaman ⇒ **8 terpasang (5 KPI + 3 grafik)**, 1 dilewati ⇒ **>5 kini mungkin**.
- ❗ **Regresi throughput (P0).** Top-up menggandakan beban RAG:
  · run 3 halaman (09:14:47–09:41:28): **112 `/extract`, 68 gagal (429+timeout)**, klien putus 26 mnt 41 dtk, **tidak ada dashboard tersimpan**.
  · run 2 halaman (09:49:54–10:04:54): mentok di langkah SSE *"Melengkapi halaman yang isinya kurang dari 6 (9 indikator cadangan)"*, **116 kegagalan**, putus di 15 mnt.
  · pembanding ronde lalu (`46760e9`): run setara selesai **13,4 mnt** (8 timeout).
  · run 1 halaman pakai cache sapuan: selesai **61 dtk** (`latencyMs 60315`) tetapi hanya **6 widget (3+3 KPI), 0 grafik**.
  Preferensi user: rela lama asalkan banyak grafik — yang ditolak di sini adalah **tidak pernah selesai**, bukan lama.
  Saran: batas percobaan cadangan (mis. ≤1/kandidat, total ≤N), backoff + berhenti saat 429 berkelanjutan, render halaman bertahap (halaman siap → kirim), dan pakai hasil sapuan cache untuk query cadangan.
- ❗ Judul halaman yang diminta hilang saat format prompt tidak dikenali: run saya *"Halaman 1 Keuangan: …"* (tanpa penanda `1.`) → hasil **`Ringkasan` + `Ringkasan (2)`**. Ini **artefak prompt tester**, bukan bug: `bacaHalamanDiminta` (`halamanDiminta.ts:141-159`) menuntut penanda `1.`/`1)` + pemisah `–`/`:`, dan mengembalikan `[]` bila halaman terbaca <2. Nama halaman ganda `"Ringkasan (2)"` tetap layak diperbaiki (P3).

## 4. Sisa temuan ronde lalu (status)

| ID | Temuan | Status di `89f19c3` |
|---|---|---|
| N-01 | `KATA_UMUM` membuang `bulan/tahun/tren/...` → "per bulan" vs "per tahun" dianggap kembar | ⚠️ **separuh**: `buangKembar` kini presisi (judul+angka), tapi gerbang penempatan `susunHalaman.ts:257` **masih** `widgetKembar`. Terukur: kedua chart dibuat → **1 terpasang, 1 `dilewati`**; kontrol judul identik benar (1 terpasang) |
| N-02 | `dilewati` tidak sampai ke user | ✅ **diperbaiki secara fungsional** lewat laporan `halamanKurang` di balasan (disebut nama halaman + jumlah). Rincian per grafik tetap tidak dikirim |
| N-03 | elipsis di `description` & `chart.xAxis` | ⚠️ **belum**: `tanpaElipsis` hanya untuk `title`/`periode` (`susunHalaman.ts:373-374`). Run nyata: `description` = "…jumlah…" |
| N-04 | judul terpotong aneh `...(Kualitas Air) Okt` | ✅ pada run baru: 0 judul ganjil |
| N-05 | timeout tidak dilaporkan ke user | ✅ balasan: *"⚠️ 2 bagian dokumen gagal dibaca karena layanan dokumen sedang sibuk, jadi dashboard mungkin belum lengkap. Minta ulang beberapa saat lagi."* + `areaSapuanSibuk:2` |
| baru | `pilihChart` (`susunHalaman.ts:81`) `kategori.reduce` tanpa guard | P3 kekokohan — **dipicu fixture tester** (`xAxis` string; data nyata 23/23 array). Relevan karena kini **semua** widget melewati `pilihChart` (mis. lewat "Impor Data") |

Perbaikan RAG lain yang terdeteksi di diff: cek `content-type` JSON pada health (domain terkunci sandi membalas HTML 200), satuan tidak lagi dipaksa Rp/%/unit/orang (liter/detik, hari, jam, m³, kasus, sambungan, indeks kini sah), `namaSetara()` dikirim ke RAG (beban usaha↔beban operasional dll), `topK:16` di mode ketat.

## 5. Kriteria terima ronde berikutnya (siap dieksekusi QA)

1. Run multi-halaman **selesai** dalam ≤15 mnt meski RAG 429 (ada batas usaha cadangan), dan isi halaman tetap ≥6 bila datanya ada.
2. `chartId` katalog terisi pada **semua** widget chart, **termasuk dashboard dari Template Dashboard** (cek otomatis di `data/db.json`).
3. Gerbang `bagiHalamanDiminta` tidak memakai pencocokan kabur untuk beda periode (per bulan vs per tahun) — uji: 2 chart periode berbeda → **2 terpasang**.
4. `rancangan` dihapus saat bentuk diambil dari katalog; `gaya.chart[id]` tidak ditimpa `'default'` saat palet tidak dipilih.
5. `tanpaElipsis` mencakup `description`, `chart.xAxis`, `subtitle`.
6. Judul halaman yang diminta dipertahankan (dan tidak ada `"Ringkasan (2)"`).

## 6. Cara mereproduksi

- **Gaya Semua lintas halaman:** `npm run build && npx tsx server.ts`; buka kanvas dashboard 5 halaman → **Gaya Semua → Aurora → Simpan** → cek `data/db.json`: 12/12 `style.desain`. Subset: **Pilih beberapa** → centang kartu lintas halaman → Neon → Simpan.
- **Ganti bentuk per kartu:** ⋮ pada kartu chart → bagian **Template Chart** (atau "Ganti Template Chart & Judul") → pilih → Simpan Perubahan → `chartId` + `type` berubah.
- **R-1:** `npx tsx` harness `bagiHalamanDiminta` dengan 9 judul indikator nyata → 8 terpasang (bukti plafon baru). Run nyata: `POST /api/chat` prompt multi-halaman — lihat latency & `/extract` di log server.
- Catatan prompt QA: pakai format `1. Halaman Keuangan – pendapatan usaha, …` (parser `bacaHalamanDiminta` butuh penanda bernomor).

## 7. Kondisi akhir & artefak

- Produksi: **masih `e583358`**; `46760e9` + `89f19c3` belum di-deploy. Dev server `:3000` hidup dengan kode baru.
- Data user tidak disentuh: Pijar `dash-1793601044649`, bank bjb, Tirta Moedal, Dashboard Baru — hanya dibaca.
- Dashboard uji QA yang boleh dihapus dari daftar Anda: `dash-1793634190833` "ZZ UJI TPL GAYA", `dash-1793632442112` "Kinerja Terpadu — PAM JAYA", `dash-1793672545635` (Pijar/template), `dash-1793672549741` (Lensa/template), `dash-1793673977931` (run cache 6 KPI), `dash-1793674464871` (run 6 KPI).
