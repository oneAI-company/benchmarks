# One AI Company · Terminal-Bench 2.1 Verified Receipts

Public, independently verifiable Harbor evaluation receipts for **One AI Company (`v0.4`)** across all **89 official tasks** of `terminal-bench/terminal-bench-2-1@latest`.

Live interactive charts and analysis: **[oneai.company/benchmark](https://oneai.company/benchmark)**

## Headline Results (All 89 Official Tasks)

| Run | Model | Pass Rate | 1-Rep Cost | 5-Rep Projected | Cost / Outcome | Tokens / Rep | Cache Hit | Median Time |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **`Opus 5.5 (One AI Company v0.4)`** | `Claude Opus 5.5` | **70 / 89 (78.7%)** | **$8.70** | **~$44** | **$0.124** | **3.97M** | **84.3%** | **30.0s** |
| **`Gemini 4 (One AI Company v0.4)`** | `Gemini 4` | **67 / 89 (75.3%)** | **$8.24** | **~$41** | **$0.123** | **6.66M** | **66.0%** | **60.2s** |

### Savings vs Official Published `tbench.ai` 2.1 Entries (5-Rep Scale)

- **`Opus 5.5 (One AI Company v0.4)` (`78.7%`, `~$44`, `3.97M` tokens/rep):**
  - **68% lower cost (`3.1x` cheaper)** and **89% fewer tokens (`9.0x` leaner)** than `Grok 4.5 (Cursor CLI)` (`79.3%`, `$134`, `35.7M` tokens).
  - **85% lower cost (`6.6x` cheaper)** and **89% fewer tokens (`9.2x` leaner)** at virtually identical pass rate vs `Opus 4.8 (Claude Code)` (`78.9%`, `$287`, `36.6M` tokens).
  - **92% lower cost (`12.7x` cheaper)** and **90% fewer tokens (`10.3x` leaner)** than `Fable 5 (Claude Code)` (`83.8%`, `$553`, `40.9M` tokens).
- **`Gemini 4 (One AI Company v0.4)` (`75.3%`, `~$41`, `6.66M` tokens/rep):**
  - **69% lower cost (`3.3x` cheaper)** and **81% fewer tokens (`5.4x` leaner)** than `Grok 4.5 (Cursor CLI)`.
  - **93% lower cost (`13.4x` cheaper)** and **84% fewer tokens (`6.1x` leaner)** than `Fable 5 (Claude Code)`.

## What Is Included (and What Is Omitted)

To keep benchmark verification 100% transparent without open-sourcing proprietary harness code or prompts:

- **Included for every single one of the 89 tasks in both runs:**
  - `tasks/<task>/ctrf.json`: Verbatim pytest Common Test Report Format JSON produced by the official Terminal-Bench 2.1 container verifier.
  - `tasks/<task>/reward.txt`: Verbatim binary verifier reward (`1` or `0`).
  - `tasks/<task>/result.json`: Harbor trial receipt containing dataset ID, task SHA-256 checksum, UTC timestamps, token/cost totals, `verifier_result`, and any exception type.
  - `summary.json`: Full 89-task rollup matching [oneai.company/benchmark](https://oneai.company/benchmark).
- **Intentionally omitted:** Proprietary agent runner code, prompts, internal routing metadata, and raw execution transcripts.

## Verify Independently

```bash
python3 verify.py
```

## Notes on Upstream Verifiers & Provider Safety Filters

- Two upstream Terminal-Bench 2.1 tasks (`qemu-alpine-ssh`, `qemu-startup`) failed inside the benchmark's own Debian 11 EOL verifier (`apt-get install curl` returning HTTP 404; tracked upstream in `harbor-framework/terminal-bench-2#82`). Both are counted honestly as failures above.
- Provider Turn-1 safety filters blocked 6 tasks on `Claude Opus 5.5` (`70 / 83 = 84.3%` excluding refusals) and 5 tasks on `Gemini 4` (`67 / 84 = 79.8%` excluding blocks). All blocked tasks are counted honestly as failures in headline pass rates.
