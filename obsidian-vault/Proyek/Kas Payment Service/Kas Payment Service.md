---
project: kas
tipe: rancangan
status: draf
tanggal: 2026-11-02
---

# Kas Payment Service

> **NAMA FINAL (2026-11-02): JagoAI Pay.** Modul `server/jagoai-pay/`, path
> `/api/jagoai-pay/v1/*`, header `X-JagoaiPay-*`, tabel `pay_apps` /
> `pay_charges` / `pay_webhook_deliveries`. Nama file catatan "Kas" dan kata
> "payhub" di badan catatan dicabut — baca sebagai alias; file tidak diganti
> nama demi menjaga tautan vault.


Nama final: **JagoAI Pay** (blok NAMA FINAL di atas).

Payment gateway terpusat untuk semua jualan satu entitas bisnis (JagoAI dan proyek
berikutnya). Diturunkan dari modul Duitku milik jamy ([[Paket Webinar Berbayar]]).
Kunci Duitku produksi hanya hidup di sini; proyek lain memanggil API, tidak pernah
menyentuh Duitku langsung. Ambisi pemilik: platform pembayaran semua jualan.

## Keputusan inti yang sudah disepakati (brainstorm 2026-11-02)

1. **Model C0: hub di jamy** (diputuskan 2026-11-02), dengan seam ekstraksi ke
   Model C penuh (service berdiri sendiri) kalau kopling uptime mulai mengganggu.
   Bukan salinan modul, bukan paket internal.
2. **Satu merchant account Duitku** untuk semua proyek (satu entitas bisnis), jadi
   ledger internal layanan ini — bukan dashboard Duitku — yang memisahkan pendapatan
   per proyek. Kolom `merchantCode` di tabel `apps` disiapkan sejak awal supaya akun
   Duitku kedua bisa masuk tanpa redesign.
   **REVISI 2 (2026-11-02, membatalkan REVISI 1 dari docs):** SATU project Duitku
   saja dipakai semua app — project pertama milik jamy (project kedua portal
   adalah aset startup uni, bukan bagian rencana ini). Kolom merchantCode per app
   menjadi OPSIONAL (cadangan bila suatu hari ada akun kedua); default semua app =
   config bersama dari `duitkuConfig.ts` persis seperti hari ini. Karena semua
   transaksi lahir di satu project, ledger payhub adalah SATU-SATUNYA pemisah
   pendapatan per produk — dashboard Duitku tidak akan pernah bisa.
   Konsekuensi yang tersisa: ToS mirror mewajibkan pemberitahuan tertulis bila
   merchant menambah jenis barang/jasa di project yang sama — lihat
   [[Risiko Pembekuan Duitku]].
3. **Layanan ini bodoh secara domain.** Tidak tahu apa itu learning path, voucher,
   ebook. Hanya: "app X tagih Rp Y via channel Z, kabari kalau lunas". Perhitungan
   nominal yang rumit (`amountDueFor`, selisih upgrade) TETAP di aplikasi pemiliknya.
4. **`payId` pendek milik layanan** (`pym_x9k2m`), id internal aplikasi disimpan di
   kolom `appOrderId` terpisah. Aturan lama "jangan pecah `trx_lp_` di garis bawah
   pertama" dimakamkan bareng skema id lamanya.
5. Project kedua jualannya **campuran sekali beli + langganan** → objek subscription
   masuk kontrak sejak awal (lihat batas jujurnya di bawah).
6. Pengembangan dimulai dari kontrak API ini, baru kode.

## Kosep dan objek

- **App** — satu proyek terdaftar. Punya `code` pendek, API key, webhook secret,
  allowlist channel, (opsional) merchantCode sendiri.
- **Charge** — satu tagihan. Status: `PENDING`, `REVIEW` (bukti manual menunggu
  persetujuan), `PAID`, `EXPIRED`, `FAILED`, `REJECTED`.
- **Channel** — daftar dari Duitku, pengelompokan dibaca dari NAMA channel
  (`qris`/`bank`/`ewallet`/`gerai`), persis logika `duitkuChannels.ts` jamy yang
  sudah terbukti. Disaring per allowlist app. REVISI 2 (2026-11-02): semua app
  memakai ulang project pertama — tidak ada pembuatan project Duitku baru, maka
  batas project-kedua (aturan satu-project OV/DA, masa pengajuan ulang channel
  7–14 hari kerja) tidak pernah berlaku di sini; set kanal yang tersedia ya 17
  channel jamy hari ini. Detail + sumber: [[Risiko Pembekuan Duitku]].
- **Subscription** — jadwal perpanjangan yang dikelola layanan. BUKAN auto-debit.
- **WebhookDelivery** — jejak setiap pengiriman event ke app, lengkap retry.

## Autentikasi

- App → layanan: header `X-JagoaiPay-Key: <api key app>`. Hanya lewat HTTPS.
- Layanan → app (webhook): body ditandatangani
  `X-JagoaiPay-Signature: t=<unix>,v1=<HMAC-SHA256 atas "<t>.<rawBody>">` memakai
  `webhookSecret` app — kredensial TERPISAH dari API key, rotasi 24 jam
  double-run. App menolak HMAC tak cocok & selisih waktu > 300 s. Spec:
  [[Webhook Kontrak]].
- Callback Duitku → layanan: verifikasi signature memakai algoritma yang
  **disalin apa adanya dari `server/routes/payments.routes.ts` jamy** (sudah terbukti
  di produksi; jangan menulis ulang dari ingatan).

## Permukaan API v1

### `POST /v1/charges` — buat tagihan

```json
{
  "appOrderId": "trx_lp_1793369230185003_1793369230623006",
  "amount": 15000,
  "channel": "SP",
  "description": "Bootcamp Web: Rancang, Rakit, Rilis",
  "metadata": { "userId": "...", "pathId": "..." },
  "expiresInSeconds": 1800
}
```

Balasan 201:

```json
{
  "payId": "pym_x9k2m",
  "status": "PENDING",
  "amount": 15000,
  "fee": 0,
  "net": 15000,
  "channel": { "code": "SP", "name": "ShopeePay QRIS", "group": "qris" },
  "payMethod": { "type": "qris", "qrisString": "00020104..." },
  "checkoutUrl": "https://pay.jagoai.dev/c/pym_x9k2m",
  "expiresAt": "2026-11-02T10:30:00Z"
}
```

Aturan:
- `amount` integer rupiah, diverifikasi server: **10.000**–25.000.000 (floor 10rb =
  minimum transaksi resmi Duitku, lihat [[Risiko Pembekuan Duitku]] fakta 10), batas
  per app bisa dipersempit. Nominal dari browser TIDAK PERNAH dipercaya.
- `channel` kode dari `/v1/channels`, atau `"auto"` → default channel fee nol
  (pola ShopeePay QRIS jamy).
- `payMethod` berbeda per grup: `qris` → `qrisString`; `bank` → `vaNumber` +
  atmGuide; `ewallet` → `paymentUrl`; `gerai` → instructions.
- **Idempoten**: pasangan (`app`,`appOrderId`) unik. Panggil ulang selagi PENDING →
  balasan isi yang lama (200, bukan 201). Panggil ulang dengan appOrderId yang sudah
  PAID → 409 `already_paid`. appOrderId yang EXPIRED/FAILED/REJECTED boleh dipakai
  ulang → charge baru, `payId` baru. Ini menjawab kasus "learner coba bayar lagi
  setelah gagal" yang masih menggantung di desain lama.

### `GET /v1/charges/{payId}` dan `GET /v1/charges?appOrderId=...`

Status + objek lengkap. Jika status PENDING lebih tua dari 60 detik, layanan
mempoll status ke Duitku dulu (pola `GET /api/payments/duitku/status` jamy), lalu
menyimpan hasil — ini jalur penyelamat saat callback hilang.

### `GET /v1/channels`

Daftar channel akun yang terpotong allowlist app: `{ code, name, fee, group }`.

### `POST /v1/charges/{payId}/proof` — bukti transfer manual

Body `{ proof: <dataURI jpg/png, maks 1 MB> }` → status `REVIEW` + event
`charge.review`. Meniru jalur unggah bukti jamy (plafon 1 MB ikut dipertahankan).
Boleh diset `channel: "manual-transfer"` saat membuat charge agar tidak ada QR/VA.

### `POST /v1/charges/{payId}/decision` — approve/reject bukti

Body `{ "decision": "approve" }` atau `reject`. Hanya untuk app dengan scope
`decisions: true`. Approve = transisi ke PAID dan memicu webhook `charge.paid`
yang sama dengan callback — satu rantai, dua pintu, mengikuti prinsip
`settlePathPayment` jamy. Idempoten.

### `POST /v1/duitku/callback` — internal, bukan untuk app

Satu-satunya paymentActionUrl global. Verifikasi signature → transisi idempoten →
antre webhook. Balasan sesuai tuntutan Duitku.

Perilaku retry Duitku TERVERIFIKASI docs 2026-11-02: kalau balasan kita bukan
HTTP 200, Duitku mengirim ulang callback sampai **5 percobaan**, lalu mengirim
email "failed callback" dan menyediakan tombol **resend manual di menu Report
dashboard**. Artinya deploy jamy yang memotong 1–2 percobaan tidak menghilangkan
pembayaran — masih ada 3 percobaan + jalan manual dashboard. Kontrak balasan:
siapkan dua bentuk (body "SUCCESS" untuk VA lama, HTTP 200 untuk API baru) dan
kirim keduanya: status 200 dengan body SUCCESS.

## Machine status

```
PENDING ──callback lunas──────→ PAID        (terminal)
PENDING ──cron expiredAt──────→ EXPIRED     (boleh di-charge ulang)
PENDING ──callback gagal──────→ FAILED      (boleh di-charge ulang)
PENDING ──unggah bukti────────→ REVIEW ─approve→ PAID
                              └──reject→ REJECTED (boleh di-charge ulang)
```

Cron `expires` menandai EXPIRED tepat waktu; cron `reconcile` mempoll transaksi
PENDING yang mendekati expiry ke Duitku. Semua cron satu tempat, semua aplikasi ikut
terurus tanpa menulis kode. (Catatan: cek dukungan parameter `expireDate` per channel
saat implementasi. HASIL CEK DOCS 2026-11-02 (docs.duitku.com/api): parameter
resminya `expiryPeriod` (int, MENIT, opsional). Default per channel: QRIS dan
OVO/ShopeePay Apps 10 menit dengan MAKS 60 menit; VA/retail/DANA/Tokopedia 1440
menit (maks lebih besar bisa); Jenius Pay mati di 10. Konsekuensi kontrak:
`expiresInSeconds` untuk grup qris dibatasi 3600 — mau expiry panjang harus VA.

## Kontrak webhook (layanan → app) — FINAL, spec lengkap di [[Webhook Kontrak]]

```json
{
  "apiVersion": "2026-11-01",
  "eventId": "evt_4h7kq2",
  "event": "charge.paid",
  "occurredAt": "2026-11-02T03:12:05Z",
  "attempt": 3,
  "data": { /* objek charge penuh — skema sama dengan GET /v1/charges */ }
}
```

- Event v1: `charge.created|paid|review|rejected|expired|failed|due`,
  `subscription.past_due|expired|renewed`, `ping`. Tidak ada `charge.updated`
  generik — semua transisi spesifik.
- Pengiriman at-least-once, TANPA jaminan urutan. Percobaan segera + retry
  1m/5m/30m/2h/6h → delivery `DEAD` (jejak di `pay_webhook_deliveries`,
  bisa `POST /v1/deliveries/{id}/replay`). Balasan app 2xx dalam 8 detik;
  kerja berat async. `POST /v1/charges/{payId}/resync` menerbitkan event baru
  sesuai status terkini untuk app yang sadar tertinggal.
- App WAJIB idempoten per `eventId` (BUKAN per payId — satu payId melahirkan
  banyak event sah; dedupe per payId membuang event legit). Fulfillment keyed
  `appOrderId` utuh: konvensi lama tetap, jangan potong id di garis bawah.
- REVISI 2026-11-02 (bug skeleton lama diperbaiki): `deliveryId` keluar dari
  body (unik per percobaan = kunci dedupe yang salah); idempotensi dipindah ke
  `eventId`; envelope + signature + retry final sesuai catatan khusus.

## Langganan — dan batas jujurnya

Duitku TIDAK punya auto-debit / saved card. Subscription di sini artinya
**penjadwal + pengingat**, bukan penarikan otomatis:

- `POST /v1/subscriptions` `{ appSubId, amount, interval: "monthly", firstChannel }`
  → membuat subscription + charge periode pertama (webhook `charge.paid`
  mengaktifkan: status `ACTIVE`, `currentPeriodEnd` = +1 bulan).
- H-7 (konfigurasi `reminderLeadDays`) layanan membuat charge perpanjangan dan
  mengirim `charge.due` → app menagih usernya (tampilkan `checkoutUrl`).
- Periode lewat tanpa bayar → `PAST_DUE`; grace 3 hari → `subscription.expired`.
- `POST /v1/subscriptions/{appSubId}/cancel` → berhenti setelah periode berjalan.
- **Penegakan hak akses (entitlement) selalu di app.** Layanan hanya mencatat
  siapa sudah membayar periode mana.
- Kalau di kemudian hari langganan auto-debit jadi kebutuhan inti produk, itu
  berarti gateway kedua (Midtrans/Xendit punya recurring); kontrak charges di atas
  sengaja tidak mengikat ke Duitku supaya itu bisa ditambahkan sebagai channel,
  bukan perombakan.

## Error model

Balasan gagal seragam: `{ "error": { "code": "...", "message": "..." } }` dengan
HTTP 4xx/5xx yang sesuai. Kode: `validation`, `unauthorized`, `channel_unavailable`,
`already_paid`, `open_charge_exists`, `charge_not_reviewable`, `duitku_down`,
`rate_limited`.

## Peta migrasi dari jamy

| Di jamy sekarang | Jadi apa di layanan |
|---|---|
| `server/lib/duitkuChannels.ts` | pindah utuh, + saringan allowlist per app |
| `server/routes/payments.routes.ts` (create, status, callback) | JALAN SEBAGAI ADANYA (alur internal) — payhub menulis rute barunya sendiri dengan pola yang sama; hanya dipinjam sebagai referensi, bukan dibongkar |
| `server/lib/transactionCascade.ts` | TIDAK dimigrasi, TIDAK disentuh — transisi status + antrean webhook punya payhub sendiri di `server/jagoai-pay/service.ts` (tabel & endpoint terpisah) |
| `server/lib/pathPurchase.ts` (`amountDueFor`) | TETAP di jamy — domain |
| `settlePathPayment()` | TETAP di jamy apa adanya — pembayaran internal masih dipicu callback flow lama; penyatuan pemicu lewat webhook payhub = opsi fase penyatuan nanti, bukan fase 1 |
| centang `duitkuChannel` di `app_settings` | jadi kolom allowlist di tabel `pay_apps` |
| UI akordeon + kartu status checkout | jadi halaman checkout generik `/c/<payId>` (opsional dipakai) |

Fase (arah C0, diputuskan 2026-11-02): (1) angkat kode Duitku jamy ke modul
`server/jagoai-pay/` dengan kontrak v1 catatan ini — tabel
`pay_apps`/`pay_charges`/`pay_webhook_deliveries`, callback + cron + webhook-out
sendiri (cascade TIDAK disentuh); (2) onboarding
proyek baru: daftar app + API key, integrasi = 2 panggilan + 1 handler webhook.
Alur internal JagoAI (PATH/course) TIDAK dipaksa lewat payhub di fase ini — sistem
yang sudah live jangan dibongkar demi kemurnian arsitektur; penyatuan belakangan
saja, setelah `test:e2e:duitku` diperluas menutup jalur payhub; (3) ekstraksi modul
ke service berdiri sendiri (Model C penuh) hanya bila kopling uptime terbukti
mengganggu. Catatan lama tiga fase versi C penuh dibuang, diganti urutan ini.

## Bukan cakupan v1

Refund (belum ada API-nya di jamy, perlu cek docs Duitku), multi-merchant nyata,
koupon di sisi layanan, invoice, payout. Satu kolom (`merchantCode`) sudah disiapkan
supaya none of these butuh migrasi skema di kemudian hari.

## Sisi proses: celah yang tidak bisa ditutup kode (2026-11-02)

Aman proses yang sudah bawaan desain: satu rantai pelunasan (callback = tombol
approve), tiga lapis kepastian (webhook, poll, reconcile), audit trail per delivery.
Yang berikut masih bergantung pada SOP manusia:

1. **Bukti palsu.** Jangan jual channel "transfer manual + bukti" kalau VA Duitku
   tersedia — VA terkonfirmasi otomatis. Kalau manual terpaksa: approve hanya setelah
   uang terlihat di rekening sendiri, bukan setelah melihat gambar bukti.
2. **Refund di luar sistem.** Tidak ada refund API di v1; permintaan refund nyata
   terjadi. SOP: tandai charge `REVERSED` + nominal + catatan, lalu pastikan mutasi
   bank cocok saat closing. Tanpa ini laporan pendapatan selisih terus.
3. **Satu rekening settlement untuk semua produk.** Pemisahan pendapatan hanya hidup
   di ledger internal. Closing bulanan FIXED (putusan 2026-11-02): **hari terakhir
   tiap bulan**, rekonsiliasi ledger vs payout Duitku terbit otomatis tiap tanggal 1
   pukul 06:00 WIB; cocokkan dengan rekening bank dikerjakan manual pemilik rekening —
   cron reconcile tidak bisa menyentuh bank, itu di luar sistem.
4. **Cutover jamy.** Pindah ke layanan hanya di hari kosong: tanpa kampanye berjalan,
   tanpa PENDING tersisa dari flow lama, endpoint lama tetap hidup seminggu setelah
   pindah sebagai jaring pengaman.
5. **Nama merchant di struk pembayaran** adalah satu entitas untuk semua produk.
   Pembeli produk baru melihat nama yang tidak dikenal → komplain CS. Mitigasi di
   branding (satu nama dagang untuk semua), bukan di kode.

## Pola tampilan QR lintas project (brainstorm 2026-11-02)

**DIJADIKAN (2026-11-02):** aturan berlaku untuk SEMUA project ke depan — transaksi
di luar jamy SELALU memakai payload QR yang dibuat Duitku lewat project pertama
jamy (via payhub), lalu di-render ulang oleh app pemilik transaksi. QR project
lain BUKAN "menunjuk ke" QR jamy — isinya payload yang sama persis, renderernya
berbeda; saat di-scan, app bank pembeli bicara langsung ke Duitku, tidak mampir
ke web jamy. Satu-satunya QR yang benar-benar "men-link" adalah QR cetak berisi
URL checkout (mode 2).

Prinsip mekanik: "QR Duitku" = renderan dari string payload QRIS (EMVCo) yang
Duitku generate PER TRANSAKSI; di dalamnya tercetak merchantCode, nominal, dan
referensi tagihan. Siapa pun yang me-render payload, pembayaran tetap masuk
project Duitku jamy. QR tidak bisa menunjuk QR — yang bisa di-encode hanya
payload transaksi atau URL. (fakta terverifikasi dari kode jamy + docs Duitku)

Tiga mode SAH:
1. **Render payload per transaksi (pola utama).** App lain → payhub → payload
   → render di UI app. Tiap bayar = charge baru = payload baru. Sudah terkunci
   di kontrak v1 — tidak ada aturan baru.
2. **URL QR statis → halaman dinamis (barang cetak).** QR di flyer/poster/buku
   meng-encode URL checkout payhub (halaman katalog, atau `/c/<payId>`); scan
   membuka browser, charge dibuat saat itu, QR bayar muncul dinamis. Yang statis
   adalah PINTUNYA, pembayarannya tetap per-transaksi. Ini-satunya bentuk QR
   statis yang boleh.
3. **paidBillUrl hosted Duitku.** Sah tapi dihindari untuk alur produk: countdown
   expiry (kewajiban QRIS 60 mnt) jadi bukan kendali UI kita. Darurat/quick-win
   saja.

Tetap DILARANG: payload satu transaksi di-render ke banyak pembeli/produk
(nominal baked-in, expiry jalan, double-pay). Aturan "QR dinamis per transaksi"
berlaku lintas project, sama seperti di jamy.

Konsekuensi terlihat: nama merchant di struk/notifikasi bank = nama project
Duitku jamy (JagoAI). Selama semua produk bermerek JagoAI, ini konsisten; produk
bermerek lain harus diumumkan di halaman bayar — terkait pertanyaan CS #3.

## Risiko pembekuan/ban akun Duitku (2026-11-02, sumber FAQ duitku.com + ToS)

Ya, mungkin terjadi. Pemicu terdokumentasi dan tingkat kesesuaian rencana ini:

1. Kategori terlarang (XXX, judi, senjata, narkoba, ilegal, telemarketing berisiko,
   replika) — cek per produk SEBELUM go live, bukan sesudah viral.
2. Transaksi tidak cocok produk terdaftar — pemicu paling relevan; dijawab dengan
   project-per-app di portal merchant (lihat revisi keputusan 2).
3. Website lolos syarat verifikasi: live, bukan link marketplace/medsos/subdomain
   builder, ada info kontak lengkap, produk sesuai izin usaha, rupiah. Berlaku juga
   saat audit berkala.
4. Komplain/chargeback/lonjakan anomali — kampanye besar: kabari CS sebelum mulai;
   jaga telepon terdaftar selalu aktif (sebab gagal verifikasi no. 1 di FAQ).
5. Daftar hitam AKKI/BI/principal (hak menolak layanan di ToS).
6. ToS mengizinkan penghentian sementara sistem dengan pemberitahuan ≥ 1 hari kerja
   — downtime terjadwal adalah skenario resmi, cron poll dan delivery retry wajib ada.

Jaring pengaman yang sudah built-in di desain ini: flow manual-transfer + bukti +
approve tetap bisa jualan tanpa Duitku sama sekali; kontrak charges tidak mengikat
ke Duitku sehingga gateway kedua = menambah channel, bukan merombak. SOP produk baru: (a) cek daftar terlarang, (b) situs live + kontak, (c) bila jenis
produk berbeda dari yang didaftarkan project pertama, beri tahu CS Duitku secara
tertulis (klausul ≥14 hari kerja di ToS mirror — konfirmasi bunyi resminya saat
meminta salinan), (d) merchantCode di apps cukup default config bersama, (e) telepon
terdaftar aktif.

Riset lengkap dengan tingkat kepercayaan per fakta, konsekuensi kontrak, dan daftar
pertanyaan untuk CS: [[Risiko Pembekuan Duitku]]. Putusan ringkas untuk profil
hub multi-product ini: profil mainstream yang diterima resmi; risiko tinggal dua,
dua-duanya pilihan — product baru tidak didaftarkan sebagaimana adanya, dan tidak
responsif saat Duitku menghubungi.

## Model C0: hub di jamy — DIPUTUSKAN 2026-11-02 sebagai arah awal

Varian murah dari Model C karena kedua produk sama-sama bermerek JagoAI: **jamy
sendiri yang jadi hub** — project lain memanggil API pembayaran jamy, QR per
transaksi dibuat lewat koneksi Duitku jamy, callback Duitku tetap ke jamy.

LARANGAN EKSPLISIT (bagian dari keputusan, 2026-11-02): yang sah adalah QR **dinamis
per transaksi** via API. Menyalin satu gambar QR statis dan memakainya lintas produk
TIDAK boleh — tanpa order id tidak ada rekonsiliasi per pembelian dan auto-confirm
mati total.

Konsekuensi yang diterima: nama merchant di struk konsisten JagoAI (kekhawatiran
CS no. 5 hilang), kunci Duitku tidak pindah, nol infrastruktur baru.

Syarat implementasi di jamy (DISESUAIKAN dengan inspeksi kode 2026-11-02):

1. Namespace id `trx_ext_<appCode>_<appOrderId>` disimpan di tabel hub sendiri
   (tabel `pay_charges`, bukan `transactions` — `transactions.date` ternyata
   VARCHAR tanpa createdAt, quirk tidak mau diwarisi; parse id tetap pencocokan
   appOrderId utuh, jangan pecah garis bawah).
2. Auth service-to-service API key per app via header, middleware sendiri
   (`server/jagoai-pay/apiKeyAuth.ts`); daftarkan route di `authorize.ts` dan biarkan
   `authzCoverage.test.ts` / `routeGuardSweep.test.ts` ikut menuntut (sudah ada
   preseden: callback Duitku sengaja unlisted, verifikasi signature).
3. TIDAK menyentuh `transactionCascade.ts` dan `paymentCron.ts` sama sekali —
   payhub punya callback endpoint + cron sendiri; titik temunya hanya
   `server/lib/duitku.ts` yang memang sudah modul murni (config per argumen,
   signature terverifikasi sandbox 2026-09-21, timeout + circuit breaker).
   Kredensial per app memakai pola `duitkuConfig.ts` (app_settings, fallback .env).
4. Allowlist channel per appCode; `duitkuChannels.ts` direfactor agar menerima
   config sebagai argumen (pekerjaan terkecil dari semuanya).
5. Tabel baru lewat `db/init/schema.ts` + naikkan `SCHEMA_VERSION` + pola
   `ALTER ... IF NOT EXISTS` saat boot (gaya `postSchema.ts`); kolom lowercase
   saja untuk `pay_*`.
6. KOREKSI FAKTA lama: cascade internal mengenali LIMA kategori, bukan dua —
   `trx_crs_` (course), `trx_ev_` (event), `trx_cons_` (konsultasi), `trx_cert_`
   (B2B), `trx_lp_` (path). Semua tidak tersentuh payhub.

Risiko yang dibeli: uptime pembayaran semua produk = uptime LMS (deploy jamy bisa
memotong callback), maka cron poll status untuk PENDING external jadi SYARAT
(backstop kalau callback tidak datang), dan rekap pendapatan wajib lewat appCode.

Rekomendasi: **C0 dengan seam ekstraksi** — kontrak ditulis persis bagian
"Permukaan API v1" di atas tetapi di-mount dalam modul terpisah `server/jagoai-pay/`
di jamy. Ekstraksi ke service berdiri sendiri nanti = pindah modul, klien tidak
berubah.

## Pertanyaan terbuka (diperbarui 2026-11-02 — tiga poin ditutup, FINAL)

1. ~~Nama final modul~~ **DIPUTUSKAN: JagoAI Pay** — modul `server/jagoai-pay/`,
   path `/api/jagoai-pay/v1/*`, header `X-JagoaiPay-*`, tabel `pay_apps` /
   `pay_charges` / `pay_webhook_deliveries`. Pertanyaan domain tetap tidak berlaku
   di C0 (callback tetap `academy.jagoai.dev`); hidupkan lagi bila ekstraksi ke
   Model C penuh.
2. Halaman checkout generik ikut v1 atau v2? (Kode UI-nya sudah jadi di jamy, tinggal
   generalisasi — murah, tapi menambah permukaan yang harus diuji.) ← TERBUKA
3. Siapa yang menyetujui bukti manual: kontrak memilih admin app via scope
   `decisions` (dashboard admin v1 nanti cukup jadi fallback satu baris). ← SUDAH TERKONFIRMASI
4. Dashboard admin layanan dibangun kapan — v1 minimalis (daftar charge + kirim ulang
   webhook + terbitkan app key) cukup? ← TERBUKA
5. ~~Batas nominal bawah per channel~~ **DIPUTUSKAN: ikut Duitku saja.** Hub hanya
   memvalidasi floor global Rp 10.000 (resmi Duitku); minimum/maksimum per channel
   TIDAK ditiru di dalam hub — apa yang ditolak Duitku diteruskan apa adanya sebagai
   error (`channel_unavailable`), tanpa tabel angka fee yang cepat basi.
6. ~~Closing bulanan~~ **DIPUTUSKAN: hari terakhir tiap bulan**, laporan rekonsiliasi
   ledger-vs-payout terbit tiap tanggal 1, 06:00 WIB (zona waktu kontrak: tetap WIB).

## Terkait

[[JagoAI Academy]] · [[Paket Webinar Berbayar]] · [[Panel Kroombox]] · [[Standar UI]] · [[Risiko Pembekuan Duitku]]
