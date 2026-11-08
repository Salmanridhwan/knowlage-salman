---
project: infra
tipe: panduan
status: aktif
tanggal: 2026-10-28
---

# Bundle Pengetahuan Hermes

Sinkronisasi skill dan memory Hermes ke semua agent CLI. Detail lengkap ada di `HANDOFF.md` di folder bundle.

## Isi lengkap (dipindah dari AGENTS.md 2026-10-28)

- `track_claude.py`: Script rekap on-demand pekerjaan Claude Code untuk JagoAISchool (baca session log `~/.claude/projects/` + git history + plans, read-only). Run: `python "C:/Salman/AI Agent/track_claude.py"` (opsi: `--days N`, `--json`, `--session N`)
- `hermes-knowledge-export/`: **Bundle pengetahuan Hermes ↔ semua agent CLI (2026-09-22, auto-sync aktif)**. Isi: `skills/` + `skills-flat/` (134 skill, versi ber-kategori & satu-level), `agents-skills/` (19 skill Buffy), `claude-skills/`, `context-snapshots/` (konteks global tiap CLI), `memories/`, `AGENTS.md`, `SKILL-INVENTORY.md` (18 skill custom + jumlah pemakaian), `agent-freebuff/` (client MCP + memory Buffy). **Dua arah** — skill/memory baru dari Claude Code/Buffy/agy ikut masuk, bukan cuma Hermes→luar. **Auto-sync**: cron `3a257db9c06d` tiap 15 menit, mode `no_agent` (tanpa LLM, biaya token nol), `~/AppData/Local/hermes/scripts/sync-hermes-knowledge.py` → `rebuild-bundle.py --if-changed`; **diam kalau tidak ada perubahan**. Cek/paksa manual: `python "C:/Salman/AI Agent/hermes-knowledge-export/rebuild-bundle.py" [--status|--if-changed]`. Peta path per CLI: baca `HANDOFF.md`. Pasang ke CLI target: `install-skills.sh` (aditif `cp -n`, belum dijalankan otomatis).

## Terkait

[[Konvensi Kerja]] · [[Perkakas Lokal]]
