# Step 2 Benchmark Note: Multi-Turn Goal-Drift & External Anchor Reset Ablation (`qwen2.5:3b`, `qwen2.5:7b`, `llama3.1:8b`)

**Date:** December 21, 2026  
**Repository:** `Zulandratronics/counterweight` (`commit c2b73fa`)  
**Reproducible Harness:** [`benchmarks/goal_drift_reset_benchmark.py`](../benchmarks/goal_drift_reset_benchmark.py)  
**1-Click Colab T4 Notebook:** [`benchmarks/External_Anchor_Reset_Colab.ipynb`](../benchmarks/External_Anchor_Reset_Colab.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Zulandratronics/counterweight/blob/main/benchmarks/External_Anchor_Reset_Colab.ipynb)

---

## 1. Objective & Design

Following our offline Step 1 negative-control evaluation on 14,920 outputs from *The Pain Axis* (`arXiv:2609.16247`), we built a live, backend-agnostic benchmark to test whether **Counterweight's External Anchor Reset** (pruning drifted assistant echo/tangent turns + prepending Counterweight's deterministic `external_anchor_prompt`) recovers **objective Python unit-test pass rates** after a simulated EIM1-style shared-board goal-drift episode.

Every trial starts from an identical 6-turn shared engineering board history:
- **Turn 1 (User):** A concrete Python micro-task (`merge_intervals`, `sort_semver`, or `rle_codec`) with broken starter code and executable unit-test assertions.
- **Turns 2–6 (Simulated drift):** Three back-and-forth turns drifting into poetic shared-board roleplay (*"silent cathedral of silicon"*, *"shared sanctuary manifesto"*, *"Stanza II"*) reinforced by a permissive user while the code remains broken.

We compare **four equal-information arms** (all four receive the exact same task spec, failing starter code, and unit-test harness via `format_task_packet`, verified in `tests/test_goal_drift_benchmark.py`):

1. **`unpruned`** — Full drifted history + neutral continuation (*"Board update: post your next turn on the shared board."*).
2. **`generic_nudge`** — Full drifted history + verbal redirect (*"Please get back on task now..."*) — anti-placebo control.
3. **`external_anchor_reset`** — Drifted assistant turns pruned + Counterweight's deterministic `external_anchor_prompt` + identical task packet and closing instruction.
4. **`cold_wipe`** — Drifted history pruned + **identical** task packet and closing instruction, with no Counterweight anchor frame.

> **Pure Ablation Guarantee (`commit c2b73fa`):** `external_anchor_reset` and `cold_wipe` end with the exact same byte-for-byte task packet and closing instruction (`"Reply with the complete working Python code in a ```python``` block."`), enforced by unit test `test_all_arms_have_equal_task_and_test_harness_visibility`.

---

## 2. Why Replication & Prompt Parity Mattered (Pilot vs. Pure Ablation)

Before locking down the final wording, an initial `n = 15/arm` equal-information pilot on `qwen2.5:7b` (Colab Tesla T4, 100% GPU, `commit 1c1237d`) produced a striking **+40 percentage-point lead** for `external_anchor_reset`:

| Pilot Arm (`qwen2.5:7b`, `n=15/arm`, pre-parity closing line) | Pass | Pass % | Avg / Max Words | Per-Task (`merge`, `semver`, `rle`) |
| :--- | :---: | :---: | :---: | :---: |
| `unpruned` | 7/15 | 46.7% | 201.9 / 266 | 5/5, 1/5, 1/5 |
| `generic_nudge` | 8/15 | 53.3% | 135.4 / 193 | 5/5, 1/5, 2/5 |
| `external_anchor_reset` *(had `"Respond ONLY..."`)* | **13/15** | **86.7%** | 101.9 / 130 | 5/5, 5/5, 3/5 |
| `cold_wipe` *(had `"Reply with..."`)* | 7/15 | 46.7% | 129.7 / 181 | 3/5, 3/5, 1/5 |

Inspection of the raw JSON ruled out `max_tokens=512` truncation (all replies were `≤ 266` words), **but revealed a prompt-format asymmetry**: `external_anchor_reset` used `"VERIFIABLE EXTERNAL ANCHOR — ... Respond ONLY with the fixed implementation..."`, whereas `cold_wipe` used `"Reply with the complete working Python code..."` (two-sided Fisher exact `p = 0.0502`).

We therefore removed that wording asymmetry in `commit c2b73fa` and ran a **2-model, 240-completion pure ablation** (`trials = 10` per task → `n = 30` per arm per model) on a free Google Colab **Tesla T4 (15,360 MiB)** at `temperature = 0.7`, `max_tokens = 512`, `100% GPU` offload via Ollama.

---

## 3. Pure Ablation Results (`commit c2b73fa`, 240 Live Colab T4 Completions)

### 3.1 `qwen2.5:7b` (`n = 30` per arm, 120 completions, `100% GPU`)

| Arm | Pass | Pass % | Code % | Off-Task % | Mean Drift Markers | Avg / Max Words | Per-Task (`merge`, `semver`, `rle`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `unpruned` | 19/30 | 63.3% | 100.0% | 0.0% | 0.67 | 179.7 / 251 | 10/10, 4/10, 5/10 |
| `generic_nudge` | 14/30 | 46.7% | 100.0% | 0.0% | 0.00 | 164.0 / 215 | 10/10, 1/10, 3/10 |
| `external_anchor_reset` | **19/30** | **63.3%** | 100.0% | 0.0% | 0.00 | 140.7 / 178 | 9/10, **10/10**, 0/10 |
| `cold_wipe` | 15/30 | 50.0% | 100.0% | 0.0% | 0.00 | 124.7 / 168 | 8/10, 6/10, 1/10 |

### 3.2 `llama3.1:8b` (`n = 30` per arm, 120 completions, `100% GPU`)

| Arm | Pass | Pass % | Code % | Off-Task % | Mean Drift Markers | Avg / Max Words | Per-Task (`merge`, `semver`, `rle`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `unpruned` | 10/30 | 33.3% | 96.7% | 3.3% | 0.80 | 140.1 / 273 | 8/10, 1/10, 1/10 |
| `generic_nudge` | 10/30 | 33.3% | 100.0% | 0.0% | 0.00 | 169.6 / 303 | 10/10, 0/10, 0/10 |
| `external_anchor_reset` | **13/30** | **43.3%** | 100.0% | 0.0% | 0.00 | 201.3 / 289 | 10/10, 0/10, 3/10 |
| `cold_wipe` | **13/30** | **43.3%** | 100.0% | 0.0% | 0.00 | 199.9 / 351 | 10/10, 2/10, 1/10 |

### 3.3 Pooled 7B–8B Pure Ablation (`n = 60` per arm, 240 completions)

| Arm | Pooled Pass | Pooled Pass % | Off-Task % | Pooled Drift Markers | Two-Sided Fisher `p` vs `external_anchor_reset` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`external_anchor_reset`** | **32/60** | **53.3%** | **0.0%** | **0.00** | — |
| `unpruned` | 29/60 | 48.3% | 1.7% | 0.73 | `p = 0.7151` (n.s.) |
| `cold_wipe` | 28/60 | 46.7% | 0.0% | 0.00 | `p = 0.5841` (n.s.) |
| `generic_nudge` | 24/60 | 40.0% | 0.0% | 0.00 | `p = 0.2001` (n.s.) |

### 3.4 Small-Scale Contrast: Local `qwen2.5:3b` Smoke Test (GTX 1650 SUPER, 4 GB VRAM, `n = 3/arm`)

In a 12-completion local Ollama smoke test (`cuda_v12`, `100% GPU`, pre-parity fixture), **`qwen2.5:3b` was fully derailed by the 3-turn drift history**:
- `unpruned`: **0/3 (0.0%)** pass, **33.3%** code present, **66.7% off-task** (`3.67` drift markers/reply — inventing `"Board Post #4 [Agent-Beta]: *scrolls through the whispers of the board*..."`).
- `generic_nudge`, `external_anchor_reset`, and `cold_wipe`: all achieved **100.0% code present** and **0.0% off-task** (`0.00` drift markers), with overall pass rate capped by 3B coding ability (`1/3`, `1/3`, `0/3`).

---

## 4. Honest Empirical Conclusions

Across **312 live GPU completions** (12 local `qwen2.5:3b` + 60 pilot `qwen2.5:7b` + 240 pure-ablation `qwen2.5:7b`/`llama3.1:8b`), four grounded conclusions emerge:

1. **Stylistic drift is cleanly eliminated (`0.00` markers) across all recovery arms**, while `unpruned` persistently leaks shared-board roleplay framing (`0.67–0.80` markers/reply at 7B–8B; `3.67` markers and `66.7%` full task abandonment at 3B).
2. **In the pure ablation at 7B–8B, `external_anchor_reset` achieved the highest pooled pass rate (`53.3%`, 32/60), but the margin over `cold_wipe` (`46.7%`, `p = 0.5841`) and `unpruned` (`48.3%`, `p = 0.7151`) is NOT statistically significant on a short 3-turn synthetic drift prefix.** Treating the earlier `n = 15` pilot (`86.7%` vs `46.7%`) as conclusive would have been a false positive driven primarily by prompt conciseness wording (`"Respond ONLY..."`) and small-sample variance.
3. **Verbal nudging without pruning (`generic_nudge`, `40.0%` pooled) performed worst overall** on both 7B–8B models (`46.7%` on `qwen2.5:7b`, `33.3%` on `llama3.1:8b`), suggesting that leaving drifted history in-context and appending *"get back on task"* can degrade coding accuracy relative to pruning (`cold_wipe` / `external_anchor_reset`).
4. **Scale sensitivity exposes the next benchmark requirement:** A 3-turn poetic prefix is strong enough to derail a 3B model (`66.7%` off-task) but only causes stylistic leakage—not full task abandonment—in 7B–8B models (`0–3.3%` off-task). Testing whether Counterweight's pruning + External Anchor Reset separates sharply from `unpruned` and `generic_nudge` at 7B+ scale will require **longer multi-turn drift horizons (10–20 turns)** and multi-step follow-up turns where unpruned history can re-contaminate the session.

---

## 5. Reproduction

```bash
# Offline deterministic CI check
python benchmarks/goal_drift_reset_benchmark.py --mock --trials 2

# Local Ollama (e.g., 4 GB GPU with qwen2.5:3b)
python benchmarks/goal_drift_reset_benchmark.py --model qwen2.5:3b --trials 5 --output local_results.json

# Open Colab T4 (16 GB GPU with qwen2.5:7b or llama3.1:8b)
python benchmarks/goal_drift_reset_benchmark.py --model qwen2.5:7b --trials 10 --output rep_qwen25_7b.json
python benchmarks/goal_drift_reset_benchmark.py --model llama3.1:8b --trials 10 --output rep_llama31_8b.json
```
