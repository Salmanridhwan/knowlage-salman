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

## Status pekerjaan (2026-11-12)

Fase 1 dimulai, bukan lagi sekadar kontrak. Worktree
`C:\Salman\PROJEK\JagoAISchool-payhub`, branch `feat/jagoai-pay` dari `main`
commit `feb3346`. Alasan branch terpisah: jamy live dipakai kolaborasi DigiUP dan
`main` adalah jalur rilis CI/CD panel Kroombox (site `s_1786357051300_jagoai`),
jadi `main` tidak disentuh dan pipeline tidak dijalankan selama fase ini.

Dua batasan ditetapkan pada tanggal ini:

- Tabel `pay_*` dibuat lewat skrip migrasi manual, `SCHEMA_VERSION` TIDAK
  dinaikkan. `server/db/init.ts` baris 206-217 melempar error saat boot dengan
  `NODE_ENV=production` bila versi skema naik tanpa `ALLOW_SCHEMA_MIGRATION=true`,
  artinya push ke `main` bisa mematikan academy.jagoai.dev.
- `duitkuChannels.ts` (dipakai checkout webinar live) hanya disentuh bila
  `npm run test:e2e:duitku` hijau sebelum dan sesudah.

Dokumentasi dua lapis yang perlu dibaca bersamaan: kontrak hub di catatan ini
(belum dikoding) dan rencana integrasi Duitku di repo
`docs/PLAN_DUITKU_PAYMENT_GATEWAY.md` (525 baris, sudah dieksekusi sebagai
`SCHEMA_VERSION` 45, berisi §9 ekstensi dan §12 daftar file rujukan).
Rencana kerja fase 1: `.hermes/plans/2026-11-12_0929-jagoai-pay-fase1.md`.

### Hasil fase 1 (2026-11-12, terverifikasi di mesin lokal)

Modul `server/jagoai-pay/` sudah ada dan berjalan, dimount di `server/index.ts` sebagai
`/api/jagoai-pay/v1/*`, cron 60 detik aktif. Tabel `pay_apps` / `pay_charges` /
`pay_webhook_deliveries` dibuat lewat `runOnce('060_jagoai_pay')` di `applyAlways`
(`server/db/init/postSchema.ts`), bukan lewat bump `SCHEMA_VERSION` — jadi tidak ada risiko
penolakan boot di produksi. Skrip manual: `scripts/migrate-jagoai-pay.ts`.

Yang terbukti dengan uji nyata di lokal (server hidup, DB `localhost:5434`):

- `POST /v1/charges` 201 PENDING, panggilan ulang 200 dengan payId sama (idempoten).
- Nominal di bawah floor ditolak 400 `validation`.
- Bukti transfer 1x1 PNG: PENDING ke REVIEW, `decision approve` ke PAID dengan `paidAt` terisi.
- Callback Duitku: signature salah 401, signature benar 200 `SUCCESS` dan charge jadi PAID,
  callback ganda 200 tanpa event kedua.
- Cron kedaluwarsa: charge PENDING dengan `expiresAt` lampau jadi EXPIRED plus event
  `charge.expired`.
- Webhook keluar: 5 event terkirim ke penerima tiruan, semua `DELIVERED`, dan HMAC
  `t=,v1=` diverifikasi ulang terpisah di Python (cocok semua). Replay delivery 200.
- `npx tsc --noEmit` bersih, `npx vitest run` 592/592 lulus (6 di antaranya uji tanda tangan baru).

Uji itu sekarang bisa diulang satu perintah: `npm run test:e2e:jagoai-pay`
(`scripts/e2e-jagoai-pay.ts`). Skripnya mendaftarkan app sementara, menyalakan penerima webhook di
port acak, memeriksa 10 hal (401 tanpa kunci, create 201, idempoten, floor nominal, proof ke REVIEW,
approve ke PAID, callback salah 401 / benar SUCCESS / ganda 200, 5 webhook dengan HMAC cocok, cron
kedaluwarsa, replay delivery), lalu menghapus data ujinya sendiri. Dijalankan dua kali, lulus
10/10 keduanya, sisa baris di `pay_charges`/`pay_webhook_deliveries` nol sesudahnya.

Yang BELUM teruji dan alasannya: panggilan nyata ke Duitku (inquiry/create) tidak bisa diuji
karena mesin lokal tidak punya `DUITKU_MERCHANT_CODE`/`DUITKU_API_KEY` (tidak ada di `.env`,
tidak ada di `app_settings`), sehingga `npm run test:e2e:duitku` juga tidak bisa dijalankan.
Akibatnya `GET /v1/channels` di lokal hanya berisi `manual-transfer`. Uji sandbox harus
dikerjakan di mesin yang punya kredensial.

Catatan lingkungan: DB jamy adalah container Docker `jagoai_postgres` (Docker Desktop harus
hidup). `.env` tidak ikut worktree baru, jadi harus disalin dari worktree utama sebelum
menjalankan server.

### Jalur gateway diuji dengan tiruan sandbox Duitku (2026-11-12)

Karena mesin lokal tidak punya kredensial Duitku, jalur inquiry/channel/poll diuji terhadap
tiruan API Duitku yang ikut di repo: `scripts/mock-duitku.ts` (port 4998, memeriksa tanda
tangan inquiry, transactionStatus, dan getpaymentmethod persis rumus resmi). Hasil nyata:

- `GET /v1/channels` membaca dari "akun" tiruan (SP/BR/OV), bukan katalog cadangan, dan
  pengelompokan benar (SP=qris, BR=bank).
- Create QRIS mengembalikan `payMethod.qrisString` (payload EMVCo), create VA mengembalikan
  `payMethod.vaNumber`.
- `expiresInSeconds: 7200` untuk QRIS dijepit jadi `expiryPeriod: 60` menit saat dikirim ke
  Duitku (batas QRIS 3600 detik menurut kontrak).
- Callback bertanda tangan melunasi tagihan, dan poll status menyelamatkan tagihan yang
  callback-nya hilang (tandai lunas di tiruan, lalu GET setelah ambang 60 detik).

Satu perintah: `npm run test:e2e:jagoai-pay-sandbox` (butuh tiruan hidup + server diarahkan
ke tiruan). Skripnya juga bisa dipakai untuk sandbox Duitku ASLI: kalau tiruan tidak hidup,
pemeriksaan yang bergantung pada tiruan dilewati dan yang diverifikasi adalah channel akun asli
plus create charge (paymentUrl/reference sungguhan), yang sekaligus membuktikan merchant code
dan API key sandbox benar.

Cara menguji sandbox asli (kredensial diisi sendiri oleh pemilik, jangan lewat chat):
isi `DUITKU_BASE_URL=https://sandbox.duitku.com`, `DUITKU_MERCHANT_CODE`, `DUITKU_API_KEY` di
`.env`, jalankan `npm run server`, lalu `npm run test:e2e:jagoai-pay-sandbox`. Kalau channel
sandbox habis masa berlaku, hub akan menolak dengan `channel_unavailable` dan itu memang
perilaku yang benar.

### Alat operasional app (2026-11-12)

Pendaftaran dan perawatan app tidak perlu SQL manual lagi:

```
npm run pay:apps -- --daftar
npm run pay:apps -- --daftar-app <code> "<Nama>" [--webhook-url <url>] [--channels SP,BR]
npm run pay:apps -- --putar-kunci <code>
npm run pay:apps -- --set-webhook <code> <url>
npm run pay:apps -- --set-channel <code> "SP,BR"      (kosong = semua channel akun)
npm run pay:apps -- --nonaktifkan <code> / --aktifkan <code>
```

Kunci API dan webhook secret hanya dicetak sekali, database menyimpan hash-nya saja. Kehilangan
kunci berarti `--putar-kunci` (kunci lama langsung mati). Terbukti diuji: app berstatus DISABLED
ditolak 401 oleh `apiKeyAuth`, setelah `--aktifkan` kembali 200.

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
7. ~~Email 5 pertanyaan ke CS Duitku~~ **DIPUTUSKAN 2026-11-18: tidak dikirim.** Pemilik
   memilih jalan tanpa konfirmasi CS. Risiko yang diterima: klausul pemberitahuan jenis
   produk baru di ToS tidak dipenuhi secara tertulis (lihat [[Risiko Pembekuan Duitku]]).
   Mitigasi tersisa: produk proyek lain tetap bermerek JagoAI dan sejenis dengan yang
   terdaftar (jasa edukasi/digital).

### Callback tunggal (2026-11-18)

Semua app memakai SATU URL callback Duitku: `https://academy.jagoai.dev/api/payments/duitku/callback`.
`service.ts` mengirim URL itu sebagai `callbackUrl` tiap tagihan, dan handler lama di
`payments.routes.ts` memilah berdasarkan awalan `merchantOrderId`: `pym_` diserahkan ke
`tanganiCallback()` JagoAI Pay (pemilik transaksi dibaca dari `pay_charges.appCode`, lalu webhook
dikirim ke app itu), `trx_*` lanjut ke alur jamy lama tanpa perubahan. Endpoint
`/api/jagoai-pay/v1/duitku/callback` tetap hidup sebagai jaring pengaman. Ini mengubah keputusan
lama "payments.routes.ts jalan sebagai adanya": yang ditambah hanya satu cabang di awal handler.
Rencana: `.hermes/plans/2026-11-18_callback-tunggal-jagoai-pay.md`.

Hasil uji 2026-11-18 (lokal, tiruan Duitku, server di port 3006 karena 3000 terpakai):
`tsc --noEmit` bersih, vitest 592/592, `e2e:jagoai-pay` 10/10, `e2e:jagoai-pay-sandbox` 6/6,
`e2e:duitku` (alur lama `trx_crs_`) lulus A-D, dan salinan sementara dua skrip e2e JagoAI Pay
yang mengirim callback ke URL tunggal juga lulus 10/10 dan 6/6. Belum diuji: Duitku sandbox asli.

### Rilis produksi (2026-11-19)

JagoAI Pay sudah live di `https://academy.jagoai.dev/api/jagoai-pay/v1/*`. Seluruh kerja fase 1
dan callback tunggal digabung jadi satu commit `596fbd6`, di-rebase ke `main` (34 commit di depan,
tanpa konflik), lalu di-push `4805789..596fbd6`. `columnCase.generated.ts` diregenerasi setelah
rebase, isinya hanya penambahan.

Gerbang sebelum push (lokal, server port 3006 + tiruan Duitku): `tsc --noEmit` bersih, vitest
600/600, `e2e:jagoai-pay` 10/10, `e2e:jagoai-pay-sandbox` 6/6, `e2e:duitku` A-D lulus.

Pipeline `rel_1795089341003_ntpzk`: source 7,8 dtk, install/build/cascade dilewati, reload 119 dtk,
health sukses. Sesudahnya `/health` = `{"status":"ok","db":true}`, beranda 200, dan
`GET /v1/channels` tanpa kunci membalas 401 `unauthorized`.

Belum dikerjakan: mendaftarkan app di DB produksi. Jalankan sendiri di terminal panel site
jagoai (kunci hanya dicetak sekali), contohnya untuk AutoCashier:
`npx tsx scripts/jagoai-pay-apps.ts --daftar-app autocashier "AutoCashier" --webhook-url <url> --channels SP`.

Catatan sampingan: log uji menampilkan `[PG CASE] 1 kolom tidak ada di peta case: notificationid`.
Kolom itu berasal dari `main`, bukan dari JagoAI Pay.

### Uji produksi 2026-11-21 (smoke test pada server hidup)

Dijalankan di terminal panel site jagoai (rilis ACTIVE `rel_1795089341003_ntpzk`, commit `596fbd6`),
bukan dari laptop:

```
env API_BASE=http://localhost:5011 npx tsx scripts/e2e-jagoai-pay.ts
```

Hasil nyata: **LULUS 10 pemeriksaan** — 401 tanpa kunci, create 201 (`pym_24l2piws1v`), create ulang
200 payId sama, nominal di bawah floor 400 validation, proof REVIEW → approve PAID, callback salah 401 /
benar SUCCESS→PAID / ganda 200, webhook diterima (`charge.created`:2, `charge.review`:1, `charge.paid`:2)
dengan HMAC 5 event cocok, cron kedaluwarsa → EXPIRED, replay delivery 200.

Keadaan sesudahnya diperiksa: `pay_apps` / `pay_charges` / `pay_webhook_deliveries` = 0 baris (skrip
membersihkan sendiri), `/health` = `{"status":"ok","db":true}`, dan `GET /v1/channels` tanpa kunci tetap
401. Produksi tidak ditinggalkan dalam keadaan setengah jadi.

Jebakan sandbox terminal panel: bentuk `VAR=nilai perintah` ditolak ("not in the allowed execution
whitelist"); awalan `env VAR=nilai perintah` diterima. Micro-cooldown ±12–20 dtk per situs.

Belum diuji di produksi: pembayaran QRIS/VA uang nyata (butuh app terdaftar permanen; kredensial Duitku
produksi akan dipakai sungguhan). `pay_apps` produksi masih kosong per 2026-11-21.

### Klarifikasi niat pemilik (2026-11-18)

Proyek lain menampilkan QRIS sendiri yang uangnya masuk ke project Duitku jamy. Ini sama
dengan mode 1 di "Pola tampilan QR lintas project": proyek lain memegang kunci
`X-JagoaiPay-Key`, BUKAN kunci API Duitku jamy, lalu me-render `payMethod.qrisString` dari
hub. Gambar QR berbeda di tiap transaksi karena payload dibuat baru per tagihan.

## Jembatan pay → jamy (2026-11-21)

Arah final: JagoAI Pay **tidak** memegang kredensial Duitku dan tidak memanggil Duitku. Setiap transaksi pay dibungkus menjadi transaksi jamy (`trx_pay_<payId>`) lewat jembatan; callback Duitku tetap mendarat di jamy yang sudah terdaftar.

- Sisi jamy (worktree `JagoAISchool-pay-bridge`, branch `feat/pay-bridge`, commit `764f508a`): `server/lib/payBridge.ts`, `server/routes/payBridge.routes.ts` → `GET /api/pay-bridge/health`, `GET /api/pay-bridge/channels`, `POST /api/pay-bridge/charges`, `GET /api/pay-bridge/charges/:payId`; kunci bersama header `X-Jagoai-Bridge-Key`. `payments.routes.ts` meneruskan status setelah `applyTransactionStatus`, dan jamy tetap balas 200 ke Duitku walau forward gagal. `duitku.ts` sekarang meneruskan `qrString`/`vaNumber` (dulu dibuang) supaya QRIS bisa dirender sendiri. Baris `JAGOAI_PAY` tidak masuk ledger akademi.
- Sisi pay (commit `03fb77a`, docs `9d6ae92`): `lib/bridge.ts`, `service.ts` bercabang pada `GATEWAY_MODE=bridge|duitku|off`, `POST /api/jagoai-pay/v1/bridge/callback` dengan token timing-safe. Kode error baru: `gateway_off`, `gateway_down`, `amount_mismatch`. Kontrak lengkap di `docs/JEMBATAN-PEMBAYARAN.md`.
- Bukti uji nyata: charge QRIS `pym_165xvvwqg4` PENDING → callback Duitku `00` → jamy COMPLETED → pay PAID → webhook `charge.paid` DELIVERED pada percobaan pertama. Tanpa callback, cron 60 detik pay menandai PAID lewat `GET /charges/:payId`. Negatif: token salah 401, kunci jembatan salah 401, nominal beda ditolak.
- Biaya: fee dipotong di akun merchant jamy. QRIS ShopeePay (SP) dan Nusapay (SQ) fee 0; VA Rp 1.500–4.000; e-wallet Rp 167–400 per transaksi.
- Status repo: `origin/main` jamy `596fbd65` (hub pembayaran di dalam jamy). Commit pemindahan hub ke layanan sendiri `18666502` baru ada di branch `chore/hapus-pay-hub` (worktree `JagoAISchool-hapus-pay`), belum masuk `main`.

### Pemisahan selesai (2026-11-23)

JagoAI Pay kini layanan mandiri: repo `SalmanRidhwan/jagoai-pay`, Postgres `salma_jagoai_pay`, sesi/rahasia/console sendiri, live `https://pay.jagoai.dev` (satu origin: API + console + halaman bayar). Hub pay di jamy dihapus (commit `854ad7e5`) dan tabel `pay_*` di `jago_ai_school` di-drop. Jamy tetap merchant Duitku; transaksi dibungkus `trx_pay_<payId>` lewat jembatan `X-Jagoai-Bridge-Key` (commit produksi `0a0079e6`). Uji QRIS Rp10.000 tuntas sampai jamy mencatat `JAGOAI_PAY` PENDING. Catatan "Status repo" di bagian jembatan (hub masih di `main` jamy) sudah tidak berlaku.

## Terkait

[[JagoAI Academy]] · [[Paket Webinar Berbayar]] · [[Klien JagoAI Pay]] · [[Panel Kroombox]] · [[Standar UI]] · [[Risiko Pembekuan Duitku]]
