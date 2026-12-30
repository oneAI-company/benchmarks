# LiteLLM Auto-Router + OFCH Stacking · 19-Task Paired SWE-bench Pro V2 Receipts

Verified 4-arm paired evaluation on **19 official SWE-bench Pro V2 tasks** (`76` clean trials across `NodeBB`, `ansible`, `element-web`, and `flipt`) measuring whether **One AI Company Harness (OFCH)** stacks additional cost savings on top of stock open-source **LiteLLM Proxy `1.115.1`** with **Auto-Router** (`cache_aware_routing: true`, routing across `claude-opus-5-6`, `claude-sonnet-5-6`, and `claude-haiku-5-5`).

Guide: **[oneai.company/guides/litellm](https://oneai.company/guides/litellm)**

## Paired 19-Task Results (76 Verified Trials)

| Arm | Solved | Total Cost | Cost / Solved | Total Tokens | Cache Hit | Median Time | vs. CC Opus 5.6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Claude Code + fixed Opus 5.6** | 18 / 19 (94.7%) | $15.03 | $0.835 | 8.79M | 82.9% | 609.0s | Baseline |
| **Claude Code + LiteLLM Auto-Router** | 18 / 19 (94.7%) | $7.48 | $0.415 | 7.61M | 79.5% | 457.9s | **−50.3%** |
| **OFCH + fixed Opus 5.6** | 18 / 19 (94.7%) | $10.36 | $0.576 | 3.15M | 64.5% | 379.6s | **−31.1%** |
| **OFCH + LiteLLM Auto-Router (stacked)** | **17 / 19 (89.5%)** | **$4.86** | **$0.286** | **3.25M** | **66.8%** | **361.6s** | **−65.7%** *(−31.1% extra on top of LiteLLM)* |

*Note: This is a 19-task paired subset (with a 1-task pass-rate difference between stacked 17/19 and 18/19 on the other three arms). Run `python3 verify.py` from the repository root to verify all 76 per-task receipts.*
