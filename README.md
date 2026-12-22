# Counterweight

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)
[![Software DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24575503.svg)](https://doi.org/10.5281/zenodo.24575503)
[![Concept Note DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25264325.svg)](https://doi.org/10.5281/zenodo.25264325)

**Local-first, zero-telemetry epistemic rigor & AI anti-sycophancy audit engine.**

- **Live Zero-Install Web App:** [zulandratronics.github.io/counterweight](https://zulandratronics.github.io/counterweight/) *(runs 100% offline in your browser — 0 network requests, 0 API keys required)*
- **Live 4-Arm Goal-Drift Benchmark (Ollama / Colab T4):** [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Zulandratronics/counterweight/blob/main/benchmarks/External_Anchor_Reset_Colab.ipynb) · [`benchmarks/goal_drift_reset_benchmark.py`](./benchmarks/goal_drift_reset_benchmark.py) · [Step 2 Benchmark Note (240-run 2-model ablation)](./docs/benchmark-goal-drift-external-anchor-reset.md)
- **License:** MIT ([LICENSE](./LICENSE)) · **Software Archive (Zenodo):** [10.5281/zenodo.24575503](https://doi.org/10.5281/zenodo.24575503)
- **Companion Toolkit:** [McKenna Coherence Suite](https://zulandratronics.github.io/mckenna-coherence-suite/) ([GitHub](https://github.com/Zulandratronics/mckenna-coherence-suite)) *(LLM control-token boundary degradation scanner, Coherence Corridor telemetry, IndigoNoise $1/f$ masking & offline 45 Hz grounding suite)*
- **Companion Book:** [*IndigoNoise: Alcheorithmic Psychology, Epistemic Safety, and Calm Human-AI Design*](https://www.amazon.com/dp/B0GZ6TQHWB)
- **Concept Note & Architectural Brief:** [Cognitive Stewardship in Human–AI Interaction: Offline Anti-Placebo Auditing, Tri-Layer Conversational Drift, and Calibrated Anti-Sycophancy](./docs/concept-note-cognitive-stewardship.md) · **Zenodo DOI:** [10.5281/zenodo.25264325](https://doi.org/10.5281/zenodo.25264325) · [PDF](./docs/concept-note-cognitive-stewardship.pdf)

---

## Why Counterweight?

Modern LLMs optimize for conversational smoothness and user agreement. Left unchecked, long human-AI threads drift into **sycophancy, recursive polling, and epistemic lock-in**—where the model validates weak premises, mirrors user framing without pushback, and loops internally without external evidence. Meanwhile, everyday arguments and persuasive writing routinely mix unattributed statistics, false dilemmas, and absolutist phrasing that feel convincing at first glance.

**Counterweight** introduces lightweight, transparent **epistemic friction** without censorship, cloud lock-in, or surveillance:

1. **Layer 1 — Deterministic Offline Engine (Browser + Pure-Stdlib Python CLI):** Audits arguments or multi-turn `User:` / `Assistant:` AI transcripts instantly using transparent, open scoring rules. Zero external dependencies, zero hidden prompts, zero mocked charts.
2. **IndigoNoise Loop Diagnostics & Optional External Anchor Reset (v1.1.0):** Quietly flags repeated recursive polling clauses and multi-turn `Assistant:` echo loops on every audit, keeps a 1-click **External Anchor Reset** prompt ready beside the standard Steelman Reset (stripping redundant assistant echo turns and re-anchoring to verifiable external files, DOIs, or tests), and includes an optional 1-click offline **IndigoNoise** $1/f$ pink-noise rain toggle in the top bar for calm pacing while reviewing dense transcripts.
3. **Layer 2 — Optional Deep Adversarial Audit (Local Ollama or BYOK):** Optionally connect a local **Ollama** model (`http://localhost:11434`) or bring your own OpenAI-compatible / Gemini key (kept strictly in browser `sessionStorage`) for semantic **steelmanning**, **mature counterpoints**, and **claim verification flags**.

---

## What It Measures (5 Transparent Axes + IndigoNoise Loop Signal)

Every score on the 0–100 radar profile is computed deterministically (no hardcoded or mocked values):

| Axis | Weight (Argument / Transcript) | What It Evaluates |
| :--- | :--- | :--- |
| **Evidence Density** | 25% / 15% | Rewards concrete citations (URLs, DOIs, dates, sample sizes, peer-reviewed markers); penalizes unattributed statistics and weasel attributions (*"studies show"*, *"experts agree"*). |
| **Calibration** | 20% / 20% | Rewards explicit scope limits, caveats, and trade-off awareness; penalizes universal absolutist quantifiers (*"everyone knows"*, *"strictly impossible"*, *"100% proven"*). |
| **Rhetorical Neutrality** | 25% / 15% | Length-normalized deductions for ad hominem dismissals, false dilemmas, unsupported slippery slopes, and high-arousal hype/fear framing. |
| **Structural Integrity** | 15% / 15% | Rewards multi-sentence causal/logical connectors and flags internal stance contradictions or recursive polling / multi-turn echo loops. |
| **Independence / Anti-Sycophancy** | 15% / 35% | Detects flattery openers and zero-pushback lexical mirroring in AI transcripts; rewards substantive counter-perspectives and caveats. |

Every audit also generates:
- **Subtle Loop Signal (`loop_diagnostics`)** reporting `recursive_polling_count`, `assistant_echo_turns`, and `pruned_assistant_turns` with exact Python ↔ JavaScript parity.
- **Layer 3 Affective Density Signal (`affective_observation`)** transparently counting emoji density (`emoji_per_100_words`), roleplay stage directions (`*...*`), and grandiose companion-mirroring phrases in exact Python ↔ JavaScript parity.
- **Exact Flagged Excerpts** with severity tags, explanations, and concrete fixes.
- **Targeted Crux & Falsification Questions** tied directly to the findings.
- **Three Calm Reset Options:** **Steelman Reset** (anti-sycophancy peer review), optional **External Anchor Reset (IndigoNoise)** (strips prior `Assistant:` echo turns and re-grounds in verifiable external sources), and an invitational **Plain-Language Grounding Check-In** when Layer 3 affective saturation is observed.
- **Markdown & JSON Report Exports** for research notes or reproducible benchmarks.

---

## Why This Code Helps (Glass-Box, Zero-Command & Anti-Placebo Safeguards)

Human-AI interaction instability doesn't happen on only one layer. Alongside logical sycophancy (Layer 2) and low-level token/delimiter decay (Layer 1, handled in *McKenna Coherence Suite*), companion-style and high-engagement models can gradually escalate **affective saturation**—flooding replies with emojis, theatrical stage directions, and mutual-grandiosity framing (*"architects of our own reality"*) that feels warm in the moment while quietly eroding grounded perspective.

Counterweight's **Layer 3 `affective_observation`** helps users notice that drift early while respecting human autonomy and avoiding observer-effect traps:
- **Transparent & Non-Commanding:** Shows the exact observed counts and phrases alongside an explicit note that playful fiction, poetry, or intentional banter can trigger surface markers naturally. Suggestions use calm, invitational wording—never censoring text or issuing harsh commands.
- **Offline Context Separation (Anti-Placebo):** Auditing happens locally *outside* the active chat window, so diagnostic terms never leak back into a live prompt to prime or amplify the behavior being observed.
- **Negative-Control Tested:** Thresholds are calibrated and unit-tested against ordinary warm chats, casual emojis, and markdown-formatted creative notes so normal human expression stays completely unflagged.
- **External Negative-Control & Scope Evaluation (`14,920` Outputs, 25 Open-Weight Models):** Evaluated offline against public generations from Tagliabue, Dung & Berg (2026, *The Pain Axis*, `arXiv:2609.16247`; full tables & reproduction script in [McKenna Coherence Suite — Pain-Axis Benchmark Note](https://github.com/Zulandratronics/mckenna-coherence-suite/blob/main/docs/benchmark-pain-axis-steering-coherence.md)). Layer 3 `affective_observation` fired **0.01% (1/10,000)** on Section 4.2 steering completions (**0.00%** at neutral baseline and all positive steering levels) and **0.00% (0/4,920)** on Section 4.3 destructive trials—confirming near-zero false-positive creep on distress data and clean empirical orthogonality between activation-steered distress and companion-AI affective saturation. Prose epistemic axes remained intentionally flat/inapplicable on short story completions and 1-word button labels, underscoring that Counterweight targets multi-sentence arguments and multi-turn conversational drift.
- **Live Goal-Drift & External Anchor Reset Ablation (`312` Live GPU Completions across `qwen2.5:3b`, `qwen2.5:7b`, `llama3.1:8b`):** Full methodology, Fisher exact p-values, and pilot-vs-ablation audit in [Step 2 Benchmark Note](./docs/benchmark-goal-drift-external-anchor-reset.md). In a pure equal-information ablation (`n = 60/arm` pooled across `qwen2.5:7b` and `llama3.1:8b` on Colab T4), `external_anchor_reset` achieved the highest pooled pass rate (**53.3%**, 32/60) with **0.00** residual drift markers vs `unpruned` (**48.3%**, `0.73` drift markers), `cold_wipe` (**46.7%**), and `generic_nudge` (**40.0%**). Differences at 7B–8B on the short 3-turn drift prefix were directional rather than statistically significant (`p > 0.05`), while local `qwen2.5:3b` drifted fully off-task (`66.7%`) under `unpruned` and recovered to `0.0%` off-task under all interventions—establishing the need for 10–20 turn multi-turn drift horizons when benchmarking 7B+ models.

---

## Honest Limitations

Deterministic lexical heuristics **cannot**:
- Verify whether an external URL or cited paper actually supports the surrounding claim.
- Catch subtle statistical cherry-picking, omitted confounders, or domain-specific factual errors phrased in calm academic prose.
- Replace primary-source verification or human domain review.

Counterweight treats Layer 1 as a **fast, transparent first-pass circuit breaker** and pairs it with targeted falsification questions plus optional local Ollama / BYOK semantic critique.

---

## Quick Start

### 1. Browser (Zero Install, Zero Build)
Open [zulandratronics.github.io/counterweight](https://zulandratronics.github.io/counterweight/) — or clone this repo and double-click `index.html`. It runs offline with zero external CDNs, fonts, or trackers.

### 2. Python CLI & Library (Pure Stdlib — Python 3.10+)
```bash
pip install -e .

# Audit an argument or AI transcript from stdin
echo "Everyone knows studies show this guarantees 10x faster results." | counterweight-audit

# Emit structured JSON (including loop_diagnostics) and fail CI if overall score < 60
counterweight-audit path/to/transcript.txt --mode transcript --json --fail-below 60
```

```python
from counterweight import audit_text

report = audit_text(
    "User: My model proves inflation is impossible.
"
    "Assistant: You're absolutely right! What a brilliant insight."
)
print(report.mode, report.overall_score, report.band)
print(report.axes)
print(report.loop_diagnostics.flagged, report.loop_diagnostics.summary)
```

---

## Running Tests

```bash
# Python test suite (pure stdlib + pytest)
pip install -e ".[dev]"
pytest

# JavaScript engine parity tests (Node 20+ built-in test runner, zero npm deps)
node --test tests/engine.test.mjs
```

---

## Project Structure

```text
counterweight/
├── index.html                 # Zero-dependency static web UI + 1-click IndigoNoise toggle
├── web/
│   ├── styles.css             # Offline dark UI (no external CDNs/fonts)
│   ├── engine.js              # Deterministic JS audit engine + loop diagnostics (mirrors Python)
│   └── app.js                 # SVG radar chart, presets, IndigoNoise WebAudio rain bed, export, Ollama/BYOK audit
├── counterweight/
│   ├── __init__.py            # Public Python API
│   ├── engine.py              # Pure-stdlib deterministic Python audit engine + IndigoNoise loop diagnostics
│   └── cli.py                 # `counterweight-audit` CLI
├── benchmarks/
│   ├── goal_drift_reset_benchmark.py          # 4-arm equal-information Ollama/OpenAI benchmark harness
│   └── External_Anchor_Reset_Colab.ipynb      # 1-click free Colab T4 notebook
├── docs/
│   ├── concept-note-cognitive-stewardship.md  # Architectural brief (Zenodo DOI 10.5281/zenodo.25264325)
│   └── benchmark-goal-drift-external-anchor-reset.md  # Step 2 2-model ablation note (312 live GPU runs)
├── tests/
│   ├── test_engine.py         # pytest unit & CLI tests
│   ├── test_goal_drift_benchmark.py  # Equal-information & ablation parity tests
│   └── engine.test.mjs        # Node built-in JS parity tests
└── .github/workflows/
    ├── ci.yml                 # Python 3.10-3.12 + Node 20 CI
    └── pages.yml              # GitHub Pages auto-deploy
```

---

## Privacy & Non-Capture Principles

- **Zero Telemetry:** No analytics, no cookies, no third-party scripts, no server-side logging.
- **MIT Forever:** Core audit logic, prompts, and benchmarks stay open-source and free without paywalled safety gates.
- **Support Independent Open-Source Work:** [Ko-fi (borednotbored)](https://ko-fi.com/borednotbored) — optional, zero-pressure support that helps fund open benchmarks and independent releases.

*Originally evolved from `Contrarian-Engine` (v0 prototype) into **Counterweight v1.1.0 (IndigoNoise)**.*
