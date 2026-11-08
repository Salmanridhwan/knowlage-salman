---
project: design
tipe: panduan
status: aktif
tanggal: 2026-11-03
---

# Animasi Web dan CSP

Aturan memilih runtime animasi untuk aplikasi JagoAI yang memasang `Content-Security-Policy`. Berasal dari kerja panel login `JagoAISchool` 2-3 November 2026.

## Pilih runtime dulu, baru menulis kode

| Kebutuhan | Pilih | Alasan |
|---|---|---|
| Vektor dari shape: loader, ikon bergerak, ornamen | Lottie, `lottie-react` dengan renderer `svg` | hanya JSON + JavaScript, tidak menyentuh WebAssembly, `script-src` tidak perlu dilonggarkan |
| Karakter raster yang harus gerak organik: maskot, boneka | Rive, `.riv` + `@rive-app/canvas-lite` | satu-satunya jalur yang bisa melengkungkan gambar hasil AI lewat mesh dan tulang; Lottie dan vektorisasi tidak bisa |
| dotLottie (`.lottie`) | jangan | butuh decoder WASM, kena syarat CSP yang sama dengan Rive tanpa keuntungan di produk JagoAI |

## Syarat CSP untuk runtime WASM

- `script-src 'self'` saja menolak `WebAssembly.compile` / `instantiateStreaming`. Gejalanya `EvalError: TextContentRange` (Rive) atau `WASM is not available` (dotLottie).
- Yang dibuka cuma satu kata: `script-src 'self' 'wasm-unsafe-eval' ...`. `unsafe-eval` dan `unsafe-inline` tetap tidak masuk, jadi JavaScript inline dan skrip domain luar tetap terblokir.
- Contoh nyata: `cspHeader.scriptSrc` di `C:/Salman/PROJEK/JagoAISchool/server/index.ts`.
- Sajikan runtime dari repo sendiri, jangan dari CDN. `public/rive/rive.wasm` = 846 KB dengan MIME `application/wasm`. Static server harus mengirim MIME itu (Express lewat `finalhandler`/`send` sudah benar, jangan dirusak).

## Cara memasang

- Komponen contoh: `src/shared/ui/RiveStage.tsx`. `import('@rive-app/canvas-lite')` dipanggil di dalam `useEffect`, render baru setelah state `siap`, jadi runtime hanya dimuat saat animasi benar-benar tampil.
- `fit` Rive bawaan `cover` — untuk maskot biasanya perlu `contain`. `resizeDrawingSurfaceToCanvas` memberi ukuran kanvas CSS yang benar (contoh uji: 397x397 dari kontainer 400x400).
- Hentikan `requestAnimationFrame` saat elemen keluar layar, dan hormati `prefers-reduced-motion` kecuali pemilik produk minta lain.
- Jangan pasang animasi berat di halaman login sebelum ada berkas `.riv` atau JSON nyata. State sementara yang terbukti aman: CSS dan SVG.
- Jangan tinggalkan berkas uji (`public/rive/test.html`) — `public/` ikut terbangun dan bisa ikut ter-commit.

## Cek sebelum commit

- Uji jalan di browser dengan CSP aktif, bukan cuma `npm run build`.
- `npm run lint` dan `npm run build` bersih.
- `curl -D -` untuk memastikan header `Content-Security-Policy` dan `Content-Type` berkas WASM sesuai.

## Terkait

- [[JagoAI Academy]] — bagian "Rive untuk animasi maskot" dan "Animasi Lottie" di catatan proyek itu
- [[Standar UI]] — token dan ukuran komponen yang dipakai ulang animasi
