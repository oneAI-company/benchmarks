# One AI Company App-Bench v1 · Production AI App Gateway Receipts

Verified alternating A/B evaluation comparing **Direct Vertex AI** vs. **One AI Company Gateway** across **50 open, zero-PII production AI application tasks** (`82` live API calls per arm = `164` calls per model = **`492` live A/B calls across 3 frontier models**).

- **Zero prompt edits:** Both arms receive identical system prompts, user messages, schemas, and multi-turn histories.
- **Zero model downgrades:** `100%` of requests stay on the exact requested model (`gemini-3.8-flash`, `gemini-4-neon`, or `gemini-3.1-pro-preview`).
- **Order-alternated A/B:** Task order alternates `direct -> gateway` and `gateway -> direct` to avoid warm-cache or time-of-day bias.
- **All-in Gateway cost:** Every Gateway USD figure includes upstream model tokens plus gateway routing overhead.

Live interactive overview: **[oneai.company/gateway](https://oneai.company/gateway)**

## 3-Model Summary (50 Tasks · 82 Live API Calls per Arm)

| Model | Pass (Direct → Gateway) | Avg Score | Direct Cost | Gateway Cost | Net Cost Delta | Thinking Tokens | Median Latency | Blind Judge (n=18) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`gemini-3.8-flash`** | 46/50 → 45/50 | 98.2% → **98.5%** | $0.2424 | **$0.1011** | **−58.3%** | **−94.6%** | **−42.5%** (`5.26s → 3.02s`) | 2W / 11T / 5L |
| **`gemini-4-neon`** | 48/50 → 47/50 | 99.4% → 99.1% | $1.6001 | **$0.9623** | **−39.9%** | **−47.6%** | **−51.9%** (`16.22s → 7.81s`) | **4W / 11T / 3L** |
| **`gemini-3.1-pro-preview`** | 43/50 → **44/50** | 97.9% → 97.6% | $0.9218 | **$0.6721** | **−27.1%** | **−35.2%** | **−11.7%** (`7.22s → 6.38s`) | 3W / 8T / 7L |

## Per-Category Breakdown

### `gemini-3.8-flash`

| Category | Tasks | Pass (D → G) | Avg Score | Thinking Delta | Latency Delta | Net Cost Delta |
|---|---:|---:|---:|---:|---:|---:|
| RAG & Grounded Q&A | 10 | 10/10 → 10/10 | 100% → 100% | −89.9% | −39.3% | **−57.2%** |
| 5-Turn Product Chat | 8 (40 calls) | 7/8 → 7/8 | 97.5% → 97.5% | −100.0% | −47.9% | **−57.1%** |
| Structured JSON Extraction | 10 | 9/10 → 9/10 | 98.6% → 98.6% | −100.0% | −50.1% | **−78.6%** |
| Document Creation | 10 | 8/10 → 7/10 | 94.3% → 95.7% | −82.1% | −44.6% | **−51.9%** |
| Function Calling & SQL | 12 | 12/12 → 12/12 | 100% → 100% | −100.0% | −4.4% | **−64.2%** |
| **Overall** | **50** | **46/50 → 45/50** | **98.2% → 98.5%** | **−94.6%** | **−42.5%** | **−58.3%** |

### `gemini-4-neon`

| Category | Tasks | Pass (D → G) | Avg Score | Thinking Delta | Latency Delta | Net Cost Delta |
|---|---:|---:|---:|---:|---:|---:|
| RAG & Grounded Q&A | 10 | 10/10 → 10/10 | 100% → 100% | −37.0% | −28.8% | **−30.1%** |
| 5-Turn Product Chat | 8 (40 calls) | 8/8 → 8/8 | 100% → 100% | −34.0% | −14.6% | **−30.1%** |
| Structured JSON Extraction | 10 | 9/10 → 9/10 | 98.6% → 98.6% | −29.6% | −20.4% | **−23.5%** |
| Document Creation | 10 | 9/10 → 8/10 | 98.6% → 97.1% | −62.3% | −55.0% | **−55.2%** |
| Function Calling & SQL | 12 | 12/12 → 12/12 | 100% → 100% | −45.1% | −24.2% | **−36.3%** |
| **Overall** | **50** | **48/50 → 47/50** | **99.4% → 99.1%** | **−47.6%** | **−51.9%** | **−39.9%** |

### `gemini-3.1-pro-preview`

| Category | Tasks | Pass (D → G) | Avg Score | Thinking Delta | Latency Delta | Net Cost Delta |
|---|---:|---:|---:|---:|---:|---:|
| RAG & Grounded Q&A | 10 | 10/10 → 10/10 | 100% → 100% | −33.2% | +4.0% | **−23.9%** |
| 5-Turn Product Chat | 8 (40 calls) | 7/8 → 7/8 | 97.5% → 97.5% | −38.3% | −18.5% | **−30.2%** |
| Structured JSON Extraction | 10 | 9/10 → 9/10 | 98.6% → 98.6% | −33.8% | −18.4% | **−27.5%** |
| Document Creation | 10 | 5/10 → 6/10 | 93.0% → 91.6% | −24.2% | −8.7% | **−16.7%** |
| Function Calling & SQL | 12 | 12/12 → 12/12 | 100% → 100% | −55.8% | −27.0% | **−41.1%** |
| **Overall** | **50** | **43/50 → 44/50** | **97.9% → 97.6%** | **−35.2%** | **−11.7%** | **−27.1%** |

## Independent Verification

Run `python3 verify.py` from the repository root to check every per-task JSON receipt against each model's `summary.json` totals.
