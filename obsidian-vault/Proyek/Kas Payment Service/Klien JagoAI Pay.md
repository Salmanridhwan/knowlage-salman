---
project: kas
tipe: panduan
status: aktif
tanggal: 2026-11-12
---

# Klien JagoAI Pay

Panduan untuk proyek yang mau menerima pembayaran lewat hub JagoAI Pay. Isinya hanya yang
dibutuhkan app: dua panggilan keluar dan satu handler webhook. Kontrak lengkapnya di
[[Kas Payment Service]] dan [[Webhook Kontrak]].

## Prasyarat

Pemilik hub mendaftarkan app dulu (lihat "Alat operasional app" di [[Kas Payment Service]]):

```
npm run pay:apps -- --daftar-app <kodeApp> "<Nama App>" --webhook-url https://app-anda/hook --channels SP,BR
```

Hasilnya dua nilai yang hanya dicetak sekali: `X-JagoaiPay-Key` (untuk memanggil hub) dan
`webhook secret` (untuk memverifikasi event masuk). Simpan keduanya di env app, jangan di kode.

## Panggilan 1 — buat tagihan

```
POST {HUB}/api/jagoai-pay/v1/charges
X-JagoaiPay-Key: <kunci app>
Content-Type: application/json

{
  "appOrderId": "order-2026-0001",
  "amount": 15000,
  "channel": "SP",
  "description": "Langganan bulan November",
  "metadata": { "userId": "u-123" },
  "expiresInSeconds": 1800,
  "customer": { "name": "Nama Pembeli", "email": "pembeli@contoh.id" }
}
```

- `amount` selalu dihitung di server app, tidak pernah dari browser.
- `channel: "auto"` memilih channel biaya terkecil. `channel: "manual-transfer"` untuk unggah bukti.
- `appOrderId` = id milik app sendiri. Panggil ulang dengan id yang sama saat masih PENDING
  mengembalikan tagihan yang sama (HTTP 200, bukan 201), jadi aman untuk tombol yang diklik dua kali.
- Balasan berisi `payId`, `status`, `payMethod` (`qrisString` / `vaNumber` / `paymentUrl`), dan
  `expiresAt`. App hanya perlu menampilkan `payMethod` sesuai grup channel.

## Panggilan 2 — cek status (opsional, untuk halaman "menunggu pembayaran")

```
GET {HUB}/api/jagoai-pay/v1/charges/{payId}
X-JagoaiPay-Key: <kunci app>
```

Atau `GET .../charges?appOrderId=order-2026-0001` bila app tidak menyimpan `payId`.

## Satu handler webhook

Hub mengirim POST ke `webhookUrl` app dengan header
`X-JagoaiPay-Signature: t=<unix>,v1=<hmac-sha256("<t>.<rawBody>")>` memakai webhook secret.

Kewajiban handler, berurutan:

1. Verifikasi tanda tangan dengan raw body (bukan body yang sudah di-parse ulang).
2. Tolak bila selisih `t` lebih dari 300 detik.
3. Idempoten per `eventId`, bukan per `payId` — satu tagihan melahirkan beberapa event sah.
4. Balas 2xx dalam 8 detik, kerja berat dijalankan async.
5. Fulfillment dikunci `appOrderId` utuh.

```ts
import crypto from 'node:crypto';

app.post('/hook', express.raw({ type: 'application/json' }), (req, res) => {
  const raw = req.body.toString('utf8');
  const [t, v1] = String(req.header('X-JagoaiPay-Signature') || '')
    .split(',')
    .map((x) => x.split('=')[1] || '');
  if (Math.abs(Math.floor(Date.now() / 1000) - Number(t)) > 300) return res.status(401).end();
  const hitung = crypto.createHmac('sha256', process.env.JAGOAIPAY_WEBHOOK_SECRET!)
    .update(`${t}.${raw}`).digest('hex');
  if (hitung !== v1) return res.status(401).end();

  const evt = JSON.parse(raw);
  if (sudahDiproses(evt.eventId)) return res.status(200).json({ ok: true }); // idempoten
  tandaiDiproses(evt.eventId);
  if (evt.event === 'charge.paid') aktifkanLangganan(evt.data.appOrderId);
  return res.status(200).json({ ok: true });
});
```

Event yang tersedia: `charge.created`, `charge.paid`, `charge.review`, `charge.rejected`,
`charge.expired`, `charge.failed`, `charge.due`, `subscription.*`, `ping`. Tidak ada jaminan
urutan, jadi jangan mengandalkan `created` datang sebelum `paid`.

## Yang tidak boleh dilakukan

- Membuat tagihan dari nominal yang dikirim browser.
- Mengandalkan urutan event, atau dedupe per `payId`.
- Memakai satu payload QR untuk banyak pembeli (nominal dan expiry menempel di payload).
- Menjadikan poll status sebagai satu-satunya penentu lunas; webhook tetap jalur utama, poll hanya
  jaring pengaman.

## Kalau webhook hilang

Hub punya jejak per event di `pay_webhook_deliveries`. App bisa meminta kirim ulang:

```
POST {HUB}/api/jagoai-pay/v1/deliveries/{deliveryId}/replay
```

Atau memanggil `GET /charges/{payId}` untuk membaca status terkini, lalu memproses selisihnya.

## Terkait

[[Kas Payment Service]] · [[Webhook Kontrak]] · [[Risiko Pembekuan Duitku]]
