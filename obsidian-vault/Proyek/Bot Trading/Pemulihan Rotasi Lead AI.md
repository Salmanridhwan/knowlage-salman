---
tipe: proyek
proyek: Bot Trading
tanggal: 2026-12-14
---

# Pemulihan Rotasi Lead AI

Salinan dokumentasi teknis dari `doc/lead-pair-rotation-recovery.md` pada 2026-12-14. Waktu observasi dalam teks tetap historis. Status terkini: [[Status Bot Trading 2026-12-14]].

# Lead AI pair rotation recovery

Status: runtime recovery applied through existing desktop MCP UI; source improvements prepared in `codex/lead-rotation-recovery` remain undeployed.

Observed on 2026-12-14, 11:18 WIB: all 241 executors are running on Binance Spot Testnet. All 121 traders in the 13 test teams still have BTCUSDT assigned. Rotation settings are enabled. No bot was paused or stopped during this investigation. Only the web terminal was reloaded.

Confirmed: the native candidate API returns the 12 allowed Testnet pairs in under one second. The full desktop snapshot is about 5.4 MB, above the 1 MB default body-parser limit in source. The compact relay projection is about 639 KB for the current state. MCP set_entry_pairs also passed teamId where the native router requires id.

The existing AI runner serializes every bot behind a global busy flag. Its HTTP request has no client timeout, and request failures are swallowed. These defects can delay every other team and hide failed Lead evaluations; the specific authenticated API failure has not yet been established.

Changes: bounded four-job concurrency, oldest attempts served first, per-request abort, one-minute retry after failures, error diagnostics, single-flight compact MCP relay, and corrected team ID parameter. Pair selection still goes through native position/venue/account/allowed-pair checks. No positions are closed to force rotation.

Validation: frontend TypeScript check passed, frontend production build passed, 24 tests passed across botAiQueue, teamPairSelection, and caricuanMcpServer.

Authenticated diagnosis on 2026-12-14: model 12 (`cmc/deepseek/deepseek-v4-flash`) fails its admin connection test with a provider authorization rejection; bot-agent-step returns HTTP 502. Model 15 (`ocg/deepseek-v4.1-flash`) passes its connection test and a full bot-agent-step evaluation (HTTP 200, real tokens).

Runtime repair: all 52 role bots (Lead, Analyst, Scout, Risk across the 13 test teams) were updated to `ocg/deepseek-v4.1-flash` through the existing MCP Hub Update Bot tool. The role models override executor primary models in buildTeamRoleContext, so trader strategies and primary model fields were not rewritten. The frontend was reloaded to start a fresh evaluation round; the native trading engine was not restarted or paused. No global AI catalog or provider credentials were changed.

Verified at 11:37 WIB: 20 of 121 team traders have switched from BTCUSDT across 5 teams, including Full AI and Hybrid 5M/15M/1M/1D. Native PAIR_ROTATION audit entries record actual Lead decisions, e.g. Hybrid 1D moved to DOTUSDT at 11:37:28 WIB. Other team traders are awaiting serial evaluation or retaining existing positions. All 241 executors are still running, all on Binance Spot Testnet. All 13 rotation settings and all 52 working role-model assignments are verified.

Remaining source work is optional performance/diagnostics hardening: the patch is tested but has not been deployed or pushed. Runtime Lead pair rotation has recovered without replacing the desktop build.
