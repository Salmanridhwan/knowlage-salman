---
project: kas
tipe: kontrak
status: aktif
tanggal: 2026-11-02
---

# Webhook Kontrak — JagoAI Pay → app (spesifikasi final v1)

Status: FINAL 2026-11-02. Ini dokumen otoritatif; catatan induk
[[Kas Payment Service]] hanya memuat ringkasan.

Nama (DIPUTUSKAN 2026-11-02): brand **JagoAI Pay** — header `X-JagoaiPay-*`, path
`/api/jagoai-pay/v1/*`, modul `server/jagoai-pay/`, tabel `pay_*`. Sejak app pertama
integrasi, identifier ini dikunci — ganti nama = breaking change.

## Model pengiriman

- **Push + pull:** webhook adalah jalur cepat; `GET /v1/charges` tetap sumber
  kebenaran. App boleh (dan disarankan untuk nilai besar) memverifikasi dengan
  GET sebelum fulfillment — state charge di respons GET adalah kebenaran
  final saat itu juga.
- **At-least-once, TANPA jaminan urutan.** Retry menggeser urutan; dua event
  satu charge bisa datang tertukar. App memproses berdasarkan `status` di
  `data` + `occurredAt`, atau GET ulang bila ragu. Transisi state di app harus
  berupa upsert "ke status lebih final", bukan increment "satu event = satu
  langkah".
- **Tidak ada exactly-once.** Disonasi di dedupe `eventId` sisi app.
- **Tidak ada SLA detik.** Ekspektasi normal < 2 detik; saat retry bisa jam.

## Envelope (final)

```json
{
  "apiVersion": "2026-11-01",
  "eventId": "evt_4h7kq2",
  "event": "charge.paid",
  "occurredAt": "2026-11-02T03:12:05Z",
  "attempt": 3,
  "data": { }
}
```

- `eventId` — TETAP untuk seluruh retry/replay satu event logis. Ini kunci
  dedupe app. Event baru untuk charge yang sama (status berubah lagi) =
  `eventId` baru.
- `deliveryId` (`dlv_...`) TIDAK lagi di body — dia unik per percobaan dan
  hanya hidup di header + tabel deliveries. (Perbaikan bug skeleton 2026-11-02:
  menaruhnya di body mengundang app dedupe dengan kunci yang salah.)
- `data` = **objek charge penuh**, skema identik dengan respons
  `GET /v1/charges/{payId}` — app bisa langsung fulfillment tanpa round-trip:
  `payId, appCode, appOrderId, description, amount (integer Rp), fee,
  channel{code,name,group}, status, paidVia ("duitku"|"manual"), expiresAt,
  paidAt, failureReason?, metadata (echo apa adanya), checkoutUrl, createdAt,
  updatedAt`.
- `apiVersion` — perubahan kontrak v1 hanya aditif; breaking = versi baru.

## Daftar event v1

| Event | Terminal? | Pemicu |
|---|---|---|
| `charge.created` | tidak | charge terbentuk (subscribe opsional — berisik) |
| `charge.paid` | ya | callback Duitku LUNAS **atau** approve bukti manual — SATU rantai, dua pintu; bedakan lewat `data.paidVia` |
| `charge.review` | tidak | pembeli unggah bukti transfer (`POST /v1/charges/{payId}/proof`) |
| `charge.rejected` | ya* | bukti ditolak admin (charge bisa dibuat manual baru lagi) |
| `charge.expired` | ya | cron expiry / expiryPeriod Duitku |
| `charge.failed` | ya | Duitku menyatakan gagal |
| `charge.due` | tidak | H-minus tagihan langganan (buat charge baru) |
| `subscription.past_due` / `.expired` / `.renewed` | — | siklus langganan (fase berikutnya) |
| `ping` | — | uji koneksi (`POST /v1/webhooks/test`) |

`charge.updated` TIDAK ada — semua transisi memakai event spesifik.

## Signature (final)

```
X-JagoaiPay-Signature: t=<unix-seconds>,v1=<hex HMAC-SHA256 atas "<t>.<rawBody>">
X-JagoaiPay-Event-Id: evt_...
X-JagoaiPay-Delivery-Id: dlv_...   (unik per percobaan)
X-JagoaiPay-Attempt: 3
```

- String yang ditandatangani = **`"<t>." + body mentah byte-per-byte`**,
  dihitung SEBELUM app mengurai JSON. App WAJIB membaca raw body dulu (di
  Express: `express.raw()` untuk route ini — parser JSON merusak byte yang
  ditandatangani).
- Kunci = `webhookSecret` app — kredensial TERPISAH dari `X-JagoaiPay-Key` API key
  (rotasi independen; bocor satu tak merambat).
- App menolak bila `|now − t| > 300 detik` (anti-replay) dan membandingkan
  HMAC secara constant-time.
- **Rotasi secret:** 24 jam pertama kedua secret sah (kirim header
  `v1=` dengan secret baru, app masih menerima old) → app tak pernah mati
  saat admin ganti kunci.

## Siklus pengiriman (final)

- Percobaan #1 segera saat event terjadi; retry **1 mnt, 5 mnt, 30 mnt, 2 jam,
  6 jam** (total 6 percobaan).
- Sukses = HTTP 2xx dalam timeout 8 detik. Redirect (3xx) = GAGAL, tidak
  diikuti. Isi body balasan diabaikan (konvensi balas `OK`).
- Habis → delivery `DEAD`; **event tidak pernah hilang** — jejak lengkap di
  `pay_webhook_deliveries`, bisa replay manual (dashboard jamy / API).
  Tidak ada auto-reactivation setelah DEAD (keputusan v1 — DEAD lebih dari
  1× = sinyal app bermasalah, bukan tugas hub memperbaikinya).
- Peristiwa antar-charge tidak mengantri bergiliran: tiap event punya rantai
  retry sendiri.

## Endpoint webhook-related (tambahan untuk daftar di kontrak utama)

- `POST /v1/webhooks/test` — kirim `ping` ke webhookUrl app (scope: app itu
  sendiri). Langkah onboarding wajib sebelum produksi.
- `POST /v1/deliveries/{deliveryId}/replay` — kirim ulang payload asli;
  `eventId` sama, `attempt` lanjut naik. Scope admin/replay.
- `POST /v1/charges/{payId}/resync` — BUKAN replay: menerbitkan event BARU
  (`eventId` baru) yang menggambarkan status terkini charge. Untuk app yang
  sadar ketinggalan. Idempoten: kalau event untuk status ini sudah pernah
  tersukses, tidak diduplikasi — respons berisi event asal.

## Tabel `pay_webhook_deliveries`

`id (dlv_), event_id, app_code, pay_id, event, payload (JSON), attempt,
status (QUEUED|OK|FAILED|DEAD), next_retry_at, last_status_code,
last_response_snippet (1 KB), created_at, sent_at`. Indeks: `(app_code,
status)`, `(event_id)`.

## Kewajiban handler app (5 langkah — teks kontrak)

1. Baca **raw body**; verifikasi `v1` HMAC dengan `webhookSecret`; tolak
   selisih `t` > 300 s.
2. Dedupe `eventId` (simpan id yang sudah diproses ≥ 30 hari).
3. Kalau lewat dari 30 hari / id tak dikenal: fetch `GET /v1/charges` untuk
   status sahih — jangan pernah mengasumsikan.
4. Fulfillment keyed `appOrderId` utuh (jangan memotong id pada garis bawah —
   konvensi jamy) dengan transisi idempoten: event `paid` dua kali = akses
   dibuka sekali.
5. Balas 2xx secepatnya; kerjakan berat (kirim email, buka modul) async di
   luar request.

## Contoh handler (Node/Express, inti)

```js
app.post("/jagoaipay-hook", express.raw({ type: "application/json" }), (req, res) => {
  const raw = req.body;                       // Buffer, BUKAN JSON terurai
  const sig = req.get("X-JagoaiPay-Signature") || "";
  const m = /t=(\d+),v1=([0-9a-f]+)/.exec(sig);
  const expected = crypto
    .createHmac("sha256", WEBHOOK_SECRET).update(`${m[1]}.`).update(raw)
    .digest("hex");
  if (!m || Math.abs(Date.now() / 1000 - m[1]) > 300 ||
      !crypto.timingSafeEqual(Buffer.from(expected), Buffer.from(m[2])))
    return res.status(400).send("BAD_SIGNATURE");
  const evt = JSON.parse(raw);
  if (processed.has(evt.eventId)) return res.send("OK");      // dedupe
  queue.add(evt);                                             // async
  processed.add(evt.eventId);
  res.send("OK");
});
```

## Yang TIDAK dijanjikan

urutan; exactly-once; SLA bawah 2 detik saat retry; pengiriman ke lebih dari
satu URL per app (v1 = satu webhookUrl — mau dua sistem, satu yang fan-out);
auto-replay setelah DEAD.

## Status pertanyaan terbuka yang ditutup catatan ini

Kontrak webhook (payload + HMAC + replay + idempotensi) → **FINAL**, sekaligus ikut
menutup keputusan nama (**JagoAI Pay**, header `X-JagoaiPay-*`), minimum nominal
(**ikut Duitku saja** — floor global 10.000), dan closing bulanan (**terakhir tiap
bulan**, laporan terbit tanggal 1 pukul 06:00 WIB). Sisa terbuka kontrak: halaman
checkout generik v1/v2 dan jadwal dashboard admin (v1 minimalis cukup).
