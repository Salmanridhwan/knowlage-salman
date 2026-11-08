---
project: aquasmartponik
tipe: riset
status: aktif
tanggal: 2026-10-28
---

# Skema Data AquSmartPonik

## Yang benar-benar ada di laptop

Tidak ada folder source code aplikasi. Yang ada adalah dokumen rancangan dan basis data:

- `C:\Salman\KULIAH\AquaSmartPonik_ERD.drawio`
- `C:\Salman\KULIAH\AquaSmartPonik_ERD_Mermaid.mmd`
- `C:\Salman\KULIAH\aqusmartponik_schema.dbml`
- `C:\Salman\KULIAH\AquSmartPonik Week 7 (Final & Logos).pdf` dan `.pptx`
- `C:\Salman\KULIAH\Archive\aqusmartponik.zip`
- Basis data MySQL Laragon bernama `aqusmartponik`, perhatikan ejaannya memakai u

## Isi rancangan DBML

`aqusmartponik_schema.dbml` berisi 15 tabel, tanpa satu pun baris `Ref` sehingga relasi hanya digambar di ERD drawio dan mermaid, bukan di DBML.

| Tabel | Kolom |
|---|---|
| users | 5 |
| parks | 4 |
| devices | 4 |
| sensor_logs | 6 |
| sensor_thresholds | 5 |
| notifications | 5 |
| commodities | 3 |
| planting_cycles | 5 |
| harvests | 5 |
| valve_controls | 6 |
| capital_expenses | 4 |
| business_products | 5 |
| articles | 5 |
| community_posts | 4 |
| community_comments | 5 |

## Isi basis data nyata

Direktori `aqusmartponik` di Laragon berisi 24 berkas `.ibd`, jadi 24 tabel. Lima belas tabel di atas ada di dalamnya, ditambah tabel bawaan Laravel seperti `migrations`, `sessions`, `cache`, `cache_locks`, `jobs`, `job_batches`, `failed_jobs`, `password_reset_tokens`, `personal_access_tokens`, `notifications`.

Ada juga tabel yang tidak ada di DBML: `business_transactions`, `comment_likes`, `community_post_comments`. Nama terakhir berbeda dari `community_comments` di DBML, jadi hati-hati saat menulis query.

Adanya `personal_access_tokens` dan `sessions` menunjukkan aplikasinya Laravel dengan Sanctum.

## Arti susunan tabel

Alurnya: taman (`parks`) punya perangkat (`devices`) yang mengirim catatan sensor (`sensor_logs`) dan dibandingkan dengan ambang (`sensor_thresholds`), memicu notifikasi. Ada siklus tanam (`planting_cycles`) sampai panen (`harvests`), kendali katup (`valve_controls`), serta sisi usaha dengan belanja modal, produk, dan transaksi. Ada juga modul konten dan komunitas.

## Terkait

[[AquSmartPonik]]
