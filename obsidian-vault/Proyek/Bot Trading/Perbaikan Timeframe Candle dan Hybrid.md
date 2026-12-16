---
tipe: proyek
proyek: Bot Trading
tanggal: 2026-12-14
---

# Perbaikan Timeframe Candle dan Hybrid

> Catatan historis. Perbaikan sudah dilanjutkan, native dipasang dan frontend/API dideploy pada 16 Desember. Status terbaru ada di [[Status Bot Trading 2026-12-16]] dan [[Serah Terima Bot Trading]].

Salinan dokumentasi teknis dari `doc/timeframe-hybrid-fix.md` pada 2026-12-14. Waktu observasi dalam teks tetap historis. Status terkini: [[Status Bot Trading 2026-12-14]].

# Timeframe, candle history, and Hybrid AI repair

## Implementation prepared on 2026-12-14

- Market prices are keyed by exchange, environment, and symbol; candle/indicator data additionally includes timeframe. Binance and Bybit public market requests respect the bot environment.
- Scheduler requests and retains up to 300 closes, with a minimum of 50 and larger warmup requirements for configured EMA, Bollinger, and breakout lookbacks. Short/failed responses do not enable strategy entry or consume the scheduled evaluation slot.
- Existing position exits remain available while strategy candles are warming up. Legacy symbol-keyed evaluation inputs remain supported for manual evaluation and backtests.
- Hybrid balanced/strict entries require a valid AI decision no older than 15 minutes. Advisory/exit-only policies retain their configured behavior. AI refresh intervals for Hybrid are capped at five minutes, independently of the trading timeframe.
- Frontend AI requests require adequate, finite, positive candle history. Deploy this together with the native candle repair; the old engine only provides 12 candles.

## Validation

- Release macOS app and production frontend builds succeeded.
- TypeScript check and 32 tests across AI queue, team policy/recovery, pair selection, and MCP passed.
- Six native regression scenarios passed using a standalone assertion runner compiled against the debug core: market key isolation; independent timeframe signals; 200-candle EMA history; mocked scheduler hosts/timeframes/warmup; insufficient-history entry blocking with stop-loss retained; fresh/missing/stale Hybrid AI policies.
- The XCTest suite could not run under this Mac's Command Line Tools because the XCTest module is unavailable. The same new regression scenarios are included as XCTest source for execution under a full Xcode environment.

## Activation status

The running application and bots were not stopped or restarted. The new native binary has **not** been installed or activated. Source changes remain in the isolated `codex/lead-rotation-recovery` checkout and have not been pushed.

At 20:46 WIB, the native persisted state showed all 241 asset traders running on Binance Spot Testnet. Of 120 Hybrid bots, one primary model assignment had been changed through the desktop MCP interface to `ocg/deepseek-v4.1-flash`; 119 still used the old primary assignment. Team role overrides may select a different effective model. Only 22 Hybrid bots had any saved AI update timestamp; this is not proof of fresh AI coverage. Candle lengths were still 12 for 119 Hybrid bots and zero for one bot.

The replacement model passed its authenticated API health check. Desktop web content repeatedly became blank while loading its MCP state, preventing verification and completion of the remaining runtime model assignments. No direct edits were made to the running engine's state file.

Completing activation requires a coordinated desktop restart; it must wait for an explicit change to the user's no-stop constraint. After activation, verify per-bot candle lengths and timeframe, every Hybrid's effective model, successful fresh AI timestamps, and continued Binance Testnet routing before reporting full recovery.
