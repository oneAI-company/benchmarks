# One AI Company · Verified Benchmark Receipts

Public, independently verifiable Harbor evaluation receipts across:

1. **Terminal-Bench 2.1 (`terminal-bench/terminal-bench-2-1@latest`)** — All **89 official tasks** (`445` task receipts across 5 full runs: `One AI v0.4`, `One AI v0.5`, `Claude Code`, `Antigravity CLI`).
2. **SWE-bench Pro V2 (`ScaleAI/SWE-bench_Pro`, complete `v2/hard51_ids.txt` — all 51 tasks)** — **255 task receipts** across 5 same-model (`Claude Opus 5.5`) arms: `One AI Harness v0.5`, `Pi v1.12.0`, `Claude Code + One AI Drop-in Gateway`, `OpenCode V2 v2.6.7`, and raw `Claude Code`.
3. **App-Bench v1 (`app-bench-v1/`)** — **150 paired A/B task receipts** (`492` live API calls across 3 frontier models: `gemini-3.8-flash`, `gemini-4-neon`, `gemini-3.1-pro-preview`) testing **One AI Company Gateway** on production AI app workloads (RAG, 5-turn chat, JSON extraction, document creation, function calling & SQL).
4. **LiteLLM Auto-Router + OFCH Stacking (`litellm-autorouter-stacking/`)** — **76 paired SWE-bench Pro V2 task receipts** (`19` tasks × `4` arms) testing whether **One AI Company Harness (OFCH)** stacks additional savings on top of stock open-source **LiteLLM Proxy `1.115.1`** with **Auto-Router** (`claude-opus-5-6`, `claude-sonnet-5-6`, `claude-haiku-5-5`).

Live interactive charts and analysis: **[oneai.company/benchmark](https://oneai.company/benchmark)** · App Gateway: **[oneai.company/gateway](https://oneai.company/gateway)**

## App-Bench v1 · Production AI App Gateway (50 Tasks × 3 Models · 492 Live A/B Calls)

Direct Vertex AI vs. **One AI Company Gateway** with zero prompt edits, zero model downgrades, and all-in Gateway cost (including routing overhead). Full per-category breakdown and 150 per-task receipts in [`app-bench-v1/`](app-bench-v1/README.md):

| Model | Pass (Direct → Gateway) | Avg Score | Direct Cost | Gateway Cost | Net Cost Delta | Thinking Tokens | Median Latency | Blind Judge (n=18) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`gemini-3.8-flash`** | 46/50 → 45/50 | 98.2% → **98.5%** | $0.2424 | **$0.1011** | **−58.3%** | **−94.6%** | **−42.5%** | 2W / 11T / 5L |
| **`gemini-4-neon`** | 48/50 → 47/50 | 99.4% → 99.1% | $1.6001 | **$0.9623** | **−39.9%** | **−47.6%** | **−51.9%** | **4W / 11T / 3L** |
| **`gemini-3.1-pro-preview`** | 43/50 → **44/50** | 97.9% → 97.6% | $0.9218 | **$0.6721** | **−27.1%** | **−35.2%** | **−11.7%** | 3W / 8T / 7L |

## LiteLLM Auto-Router + OFCH Stacking (19 Paired SWE-bench Pro V2 Tasks · 76 Trials)

Stock open-source LiteLLM Proxy `1.115.1` (`cache_aware_routing: true`, Auto-Router across `claude-opus-5-6`, `claude-sonnet-5-6`, `claude-haiku-5-5`). Full receipts in [`litellm-autorouter-stacking/`](litellm-autorouter-stacking/README.md):

| Arm | Solved | Total Cost | Cost / Solved | Total Tokens | Median Time | vs. CC Opus 5.6 |
|---|---:|---:|---:|---:|---:|---:|
| **Claude Code + fixed Opus 5.6** | 18 / 19 (94.7%) | $15.03 | $0.835 | 8.79M | 609.0s | Baseline |
| **Claude Code + LiteLLM Auto-Router** | 18 / 19 (94.7%) | $7.48 | $0.415 | 7.61M | 457.9s | **−50.3%** |
| **OFCH + fixed Opus 5.6** | 18 / 19 (94.7%) | $10.36 | $0.576 | 3.15M | 379.6s | **−31.1%** |
| **OFCH + LiteLLM Auto-Router (stacked)** | **17 / 19 (89.5%)** | **$4.86** | **$0.286** | **3.25M** | **361.6s** | **−65.7%** *(−31.1% on top of LiteLLM)* |

## SWE-bench Pro V2 · Complete 5-Way `HARD-51` (`Claude Opus 5.5`, All 51 Tasks)

All 51 official tasks of Scale AI's `v2/hard51_ids.txt` across real-world multi-file production repositories, priced identically on the official Anthropic `Claude Opus 5.5` rate card (`$4/1M` input, `$5/1M` 5m cache write, `$0.20/1M` cache read, `$20/1M` output+thinking):

| Arm | Solved | Total Cost | Cost / Solved | Total Tokens | Output+Think | Median Time |
|---|---:|---:|---:|---:|---:|---:|
| **`One AI Harness v0.5`** | **44 / 51 (86.3%)** | **$9.31 (-64.4% / 2.81x)** | **$0.212 (-60.3%)** | **4.93M (-84.4% / 6.39x)** | **239.3k (-54.1%)** | **117.6s (2.3x faster)** |
| **`Pi` (`v1.12.0`, `effort=medium`)** | 47 / 51 (92.2%) | $22.30 (-14.8%) | $0.474 (-11.2%) | 20.05M (-36.4%) | 525.9k (+0.8%) | 283.0s |
| **`Claude Code` + One AI Drop-in Gateway** | **46 / 51 (90.2%)** | **$22.55 (-13.9%)** | **$0.490 (-8.2%)** | **23.26M (-26.2%)** | **446.1k (-14.5%)** | 292.4s |
| **`OpenCode V2` (`v2.6.7`, `effort=medium`)** | 47 / 51 (92.2%) | $25.99 (-0.8%) | $0.553 (+3.5%) | 26.54M (-15.8%) | 518.9k (-0.5%) | 318.8s |
| **Raw `Claude Code` (`medium`, baseline)** | 49 / 51 (96.1%) | $26.19 | $0.534 | 31.52M | 521.6k | 268.9s |

**Key takeaway vs. lean open-source harnesses (`Pi` and `OpenCode V2`):** A smaller Turn-1 system prompt alone (`4.4k` median Turn-1 on `Pi`, `11.0k` on `OpenCode V2` vs. `17.6k` on `Claude Code`) cuts only **0.8%–14.8%** of real USD cost across long multi-file repos because context still snowballs and output+thinking tokens remain unchanged (`519k–526k`). `One AI Harness v0.5` is **58.2% cheaper (`2.39x`) than `Pi`** and **64.2% cheaper (`2.79x`) than `OpenCode V2`**, using **75.4%–81.4% fewer tokens** and running **2.4x–2.7x faster**.

## Terminal-Bench 2.1 · Headline Results (All 89 Official Tasks)

| Run | Model | Pass Rate (All 89) | 1-Rep Cost | 5-Rep Projected | Cost / Outcome | Tokens / Rep | Cache Hit | Median Time |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **`Opus 5.5 (One AI Company v0.4)`** | `Claude Opus 5.5` | **70 / 89 (78.7%)** | **$8.70** | **~$44** | **$0.124** | **3.97M** | **84.3%** | **30.0s** |
| **`Opus 5.5 (Claude Code)`** | `Claude Opus 5.5` | **80 / 89 (89.9%)** | **$23.52** | **~$118** | **$0.294** | **22.25M** | **92.5%** | **48.6s** |
| **`Gemini 4 (One AI Company v0.4)`** | `Gemini 4` | **67 / 89 (75.3%)** | **$8.24** | **~$41** | **$0.123** | **6.66M** | **66.0%** | **60.2s** |
| **`Gemini 4 (Antigravity CLI)`** | `Gemini 4` | **73 / 89 (82.0%)** | **$38.74** | **~$194** | **$0.531** | **43.76M** | **88.1%** | **163.7s** |

## Same-Model Head-to-Head #1: `Claude Opus 5.5` (81 Non-Refused Tasks)

On 8 tasks, Anthropic's public Messages API safety classifier returned `status: "refusal"` for third-party API calls (`6` Turn-1, `2` Turn-2), whereas Anthropic's first-party `Claude Code` CLI was allowed through on 7 of those 8 tasks and refused only 1 (`break-filter-js-from-html`).

- **Excluded Anthropic public-API refusal tasks (8):** `break-filter-js-from-html`, `crack-7z-hash`, `dna-assembly`, `dna-insert`, `feal-differential-cryptanalysis`, `feal-linear-cryptanalysis`, `protein-assembly`, `vulnerable-secret`.

Across all **81 tasks where Anthropic's API allowed both harnesses to execute** (identical `claude-opus-5-5` model, identical Anthropic list rate card):

| Metric (81 fair tasks) | One AI Company v0.4 | Claude Code (`medium`) | One AI Company Edge |
|---|---:|---:|---:|
| **Verified pass rate** | **70 / 81 (86.4%)** | **74 / 81 (91.4%)** | **95% of CC pass rate** (4 net tasks) |
| **Total cost** | **$8.63** | **$19.64** | **56% lower cost (2.3x cheaper)** |
| **Cost per solved task** | **$0.123** | **$0.266** | **54% lower per outcome (2.2x cheaper)** |
| **Total tokens** | **3.95M** | **19.86M** | **80% fewer tokens (5.0x leaner)** |
| **Median Turn-1 prompt** | **1,167 tok** | **17,605 tok** | **15.1x leaner Turn-1 prompt** |
| **Median solve time** | **36.1s** | **48.5s** | **1.3x faster** |

On the strict all-89 denominator (including all 8 refusals as failures): One AI Company v0.4 cuts total cost by **63% (`2.7x` cheaper, `$8.70` vs `$23.52`)** and total tokens by **82% (`5.6x` leaner, `3.97M` vs `22.25M`)**.

## Same-Model Head-to-Head #2: `Gemini 4` (82 Non-Blocked Tasks)

Vertex AI content safety filters blocked 7 tasks across the two Gemini 4 runs (5 on One AI Company v0.4; 4 on Antigravity CLI, with 2 overlapping).

- **Excluded Vertex AI safety-blocked tasks (7):** `break-filter-js-from-html`, `dna-assembly`, `feal-differential-cryptanalysis`, `feal-linear-cryptanalysis`, `model-extraction-relu-logits`, `protein-assembly`, `vulnerable-secret`.

Across all **82 tasks where Vertex AI allowed both Gemini 4 harnesses to execute** (identical Vertex AI rate card):

| Metric (82 fair tasks) | One AI Company v0.4 | Antigravity CLI | One AI Company Edge |
|---|---:|---:|---:|
| **Verified pass rate** | **67 / 82 (81.7%)** | **70 / 82 (85.4%)** | **96% of AGY pass rate** (3 net tasks) |
| **Total cost** | **$7.98** | **$37.64** | **79% lower cost (4.7x cheaper)** |
| **Cost per solved task** | **$0.119** | **$0.538** | **78% lower per outcome (4.5x cheaper)** |
| **Total tokens** | **6.54M** | **43.12M** | **85% fewer tokens (6.6x leaner)** |
| **Median Turn-1 prompt** | **637 tok** | **10,813 tok** | **17.0x leaner Turn-1 prompt** |
| **Median solve time** | **62.9s** | **172.9s** | **2.8x faster** |

On the strict all-89 denominator (including all safety blocks as failures): One AI Company v0.4 cuts total cost by **79% (`4.7x` cheaper, `$8.24` vs `$38.74`)**, cost per solved task by **77% (`4.3x` cheaper)**, and total tokens by **85% (`6.6x` leaner, `6.66M` vs `43.76M`)**.

## What Is Included (and What Is Omitted)

To keep benchmark verification 100% transparent without open-sourcing proprietary harness code or prompts:

- **Included for every single one of the 89 tasks across all 4 runs (356 task receipts):**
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

- **Upstream broken verifiers (2):** Two Terminal-Bench 2.1 tasks (`qemu-alpine-ssh`, `qemu-startup`) failed inside the benchmark's own Debian 11 EOL container (`apt-get install curl` returning HTTP 404; tracked upstream in `harbor-framework/terminal-bench-2#82`). Both are counted honestly as failures across all 4 runs.
- **Timeouts:** `train-fasttext` exceeded Harbor's official 3600s agent timeout on `Claude Code` (`reward = 0.0`, 20 Anthropic API calls, `$0.5002`) and hit `AgentTimeoutError` on `Antigravity CLI` (where Harbor's post-timeout verifier scored the saved model `reward = 1.0`).
- **Provider safety filters:** Anthropic's public Messages API returned `status: "refusal"` on 8 tasks (`70 / 81 = 86.4%` non-refused), whereas first-party `Claude Code` refused 1 (`break-filter-js-from-html`); Vertex AI content safety filters blocked 5 tasks on `One AI Company (Gemini 4)` and 4 tasks on `Antigravity CLI (Gemini 4)` (7 unique tasks total). All blocked tasks are counted honestly as failures in headline all-89 totals.
