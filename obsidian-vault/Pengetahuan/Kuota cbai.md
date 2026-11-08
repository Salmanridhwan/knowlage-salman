---
project: infra
tipe: panduan
status: aktif
tanggal: 2026-10-28
---

# Kuota cbai

Pemantauan kuota akun CodeBuddy lewat plugin Hermes dan status bar.

## Isi lengkap (dipindah dari AGENTS.md 2026-10-28)

- **Kuota cbai di CLI (2026-10-24)**: plugin user `cbai-quota` (di `~/AppData/Local/hermes/plugins/cbai-quota/`, status enabled) memberi slash command **`/cbai`** (tabel) dan **`/cbai short`** (satu baris) yang menampilkan paket kuota akun CodeBuddy, sisa credit, siklus, permintaan 24 jam, dan saran "aman / siapkan akun / GANTI AKUN". Sumber data: DB 9Router (WAL) + endpoint billing CodeBuddy, cache 5 menit, token tidak pernah dicetak. Hook `pre_llm_call` menitipkan peringatan ke konteks giliran HANYA saat pemakaian ≥80% dan maksimal sekali per jam. Perintah muncul di sesi Hermes yang baru dibuka (plugin dimuat saat start). Alternatif di luar Hermes: `python "C:\Users\USER\AppData\Local\hermes\codebuddy-shim\cbai-quota.py"`. **Status bar (2026-10-24 malam)**: segmen `cbai 4 req hari ini · 0%` tampil di footer TUI. Hermes TIDAK punya titik ekstensi segmen status bar, jadi ini patch sumber `hermes-agent/hermes_cli/cli_status_bar_mixin.py` (helper `_cbai_status_bar_label()` + 2 sisipan bertanda `PATCH cbai-statusbar`); **hilang setiap `hermes update` → jalankan `python "C:\Users\USER\AppData\Local\hermes\codebuddy-shim\patch-hermes-statusbar.py" --apply`** (ada `--check`/`--revert`, backup otomatis). Hitungan "hari ini" = baris `usageHistory` provider `codebuddy-intl` sejak tengah malam lokal (cache 60 detik, tanpa jaringan); persen kuota dibaca dari `cbai-quota-statusbar.json` (ditulis `/cbai`, berlaku 12 jam). Sembunyikan dengan menambahkan/menghapus `cbai` di `display.status_bar.fields`.

## Terkait

[[Perkakas Lokal]]
