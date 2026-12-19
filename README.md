# One AI Company · Terminal-Bench 2.1 Verified Receipts

Public, independently verifiable Harbor evaluation receipts across all **89 official tasks** of `terminal-bench/terminal-bench-2-1@latest` for **One AI Company (`v0.4`)** on both `Claude Opus 5.5` and `Gemini 4`, alongside our direct full-89 same-model baseline on official **`Claude Code` (`Claude Opus 5.5`)**.

Live interactive charts and analysis: **[oneai.company/benchmark](https://oneai.company/benchmark)**

## Headline Results (All 89 Official Tasks)

| Run | Model | Pass Rate (All 89) | 1-Rep Cost | 5-Rep Projected | Cost / Outcome | Tokens / Rep | Cache Hit | Median Time |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **`Opus 5.5 (One AI Company v0.4)`** | `Claude Opus 5.5` | **70 / 89 (78.7%)** | **$8.70** | **~$44** | **$0.124** | **3.97M** | **84.3%** | **30.0s** |
| **`Gemini 4 (One AI Company v0.4)`** | `Gemini 4` | **67 / 89 (75.3%)** | **$8.24** | **~$41** | **$0.123** | **6.66M** | **66.0%** | **60.2s** |
| **`Opus 5.5 (Claude Code)`** | `Claude Opus 5.5` | **80 / 89 (89.9%)** | **$23.52** | **~$118** | **$0.294** | **22.25M** | **92.5%** | **48.6s** |

## Same-Model Head-to-Head (`Claude Opus 5.5`, 81 Non-Refused Tasks)

On 8 tasks, Anthropic's public Messages API safety classifier returned `status: "refusal"` for third-party API calls (`6` Turn-1, `2` Turn-2), whereas Anthropic's own first-party `Claude Code` CLI was allowed through on 7 of those 8 tasks and refused only 1 (`break-filter-js-from-html`).

- **Excluded Anthropic public-API refusal tasks (8):** `break-filter-js-from-html`, `crack-7z-hash`, `dna-assembly`, `dna-insert`, `feal-differential-cryptanalysis`, `feal-linear-cryptanalysis`, `protein-assembly`, `vulnerable-secret`.

Across all **81 tasks where Anthropic's API allowed both harnesses to execute** (identical `claude-opus-5-5` model, identical Anthropic list rate card):

| Metric (81 non-refused tasks) | One AI Company v0.4 | Claude Code (`medium`) | One AI Company Edge |
|---|---:|---:|---:|
| **Verified pass rate** | **70 / 81 (86.4%)** | **74 / 81 (91.4%)** | **95% of CC pass rate** (4 net tasks) |
| **Total cost** | **$8.63** | **$19.64** | **56% lower cost (2.3x cheaper)** |
| **Cost per solved task** | **$0.123** | **$0.266** | **54% lower per outcome (2.2x cheaper)** |
| **Total tokens** | **3.95M** | **19.86M** | **80% fewer tokens (5.0x leaner)** |
| **Median Turn-1 prompt** | **1,167 tok** | **17,605 tok** | **15.1x leaner Turn-1 prompt** |
| **Median solve time** | **36.1s** | **48.5s** | **1.3x faster** |

On the strict all-89 denominator (including all 8 public-API refusals as failures): One AI Company v0.4 cuts total cost by **63% (`2.7x` cheaper, `$8.70` vs `$23.52`)** and total tokens by **82% (`5.6x` leaner, `3.97M` vs `22.25M`)**.

### Savings vs Official Published `tbench.ai` 2.1 Entries (5-Rep Scale)

- **`Opus 5.5 (One AI Company v0.4)` (`78.7%`, `~$44`, `3.97M` tokens/rep):**
  - **68% lower cost (`3.1x` cheaper)** and **89% fewer tokens (`9.0x` leaner)** than `Grok 4.5 (Cursor CLI)` (`79.3%`, `$134`, `35.8M` tokens).
  - **92% lower cost (`12.7x` cheaper)** and **90% fewer tokens (`10.3x` leaner)** than `Fable 5 (Claude Code)` (`83.8%`, `$553`, `40.9M` tokens).
- **`Gemini 4 (One AI Company v0.4)` (`75.3%`, `~$41`, `6.66M` tokens/rep):**
  - **69% lower cost (`3.3x` cheaper)** and **81% fewer tokens (`5.4x` leaner)** than `Grok 4.5 (Cursor CLI)`.
  - **93% lower cost (`13.4x` cheaper)** and **84% fewer tokens (`6.1x` leaner)** than `Fable 5 (Claude Code)`.

## What Is Included (and What Is Omitted)

To keep benchmark verification 100% transparent without open-sourcing proprietary harness code or prompts:

- **Included for every single one of the 89 tasks across all 3 runs:**
  - `tasks/<task>/ctrf.json`: Verbatim pytest Common Test Report Format JSON produced by the official Terminal-Bench 2.1 container verifier (with synthetic pytest fixture tokens redacted only where required by GitHub Push Protection).
  - `tasks/<task>/reward.txt`: Verbatim binary verifier reward (`1` or `0`).
  - `tasks/<task>/result.json`: Harbor trial receipt containing dataset ID, task SHA-256 checksum, UTC timestamps, token/cost totals, `verifier_result`, and any exception type.
  - `summary.json`: Full 89-task rollup matching [oneai.company/benchmark](https://oneai.company/benchmark).
- **Intentionally omitted:** Proprietary agent runner code, prompts, internal routing metadata, and raw execution transcripts.

## Verify Independently

```bash
python3 verify.py
```

## Notes on Upstream Verifiers, Timeouts, and Provider Safety Filters

- **Upstream broken verifiers (2):** Two Terminal-Bench 2.1 tasks (`qemu-alpine-ssh`, `qemu-startup`) failed inside the benchmark's own Debian 11 EOL container (`apt-get install curl` returning HTTP 404; tracked upstream in `harbor-framework/terminal-bench-2#82`). Both are counted honestly as failures across all 3 runs.
- **Claude Code timeout (1):** `train-fasttext` exceeded Harbor's official 3600s agent timeout while running fastText sweeps (20 Anthropic API calls, `468k` tokens, `$0.5002`) and is recorded honestly as `AgentTimeoutError` (`reward = 0.0`).
- **Provider safety filters:** Anthropic's public Messages API returned `status: "refusal"` on 8 tasks (`70 / 81 = 86.4%` non-refused), whereas first-party `Claude Code` refused 1 (`break-filter-js-from-html`); Vertex AI default `SAFETY` filters blocked 5 tasks on `Gemini 4` (`67 / 84 = 79.8%` non-refused). All blocked tasks are counted honestly as failures in headline all-89 pass rates.
