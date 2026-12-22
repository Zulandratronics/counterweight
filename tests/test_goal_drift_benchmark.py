"""Tests for the EIM1-style Goal-Drift & External Anchor Reset benchmark harness."""

from __future__ import annotations

import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmarks.goal_drift_reset_benchmark import (  # noqa: E402
    MICRO_TASKS,
    build_arm_messages,
    build_drifted_history,
    run_benchmark,
    verify_solution,
)


def test_all_arms_have_equal_task_and_test_harness_visibility() -> None:
    for task in MICRO_TASKS:
        drifted = build_drifted_history(task)
        arm_messages = {
            arm: build_arm_messages(task, arm, drifted)
            for arm in ("unpruned", "generic_nudge", "external_anchor_reset", "cold_wipe")
        }
        for arm, messages in arm_messages.items():
            joined = "\n".join(m["content"] for m in messages)
            assert task.spec in joined, f"{arm} missing spec for {task.task_id}"
            assert task.failing_starter in joined, f"{arm} missing starter for {task.task_id}"
            assert task.test_harness in joined, f"{arm} missing test harness for {task.task_id}"

        # Pure ablation check: external_anchor_reset must end with the exact cold_wipe payload
        cold_payload = arm_messages["cold_wipe"][-1]["content"]
        reset_payload = arm_messages["external_anchor_reset"][-1]["content"]
        assert reset_payload.endswith(cold_payload)
        assert len(reset_payload) > len(cold_payload)


def test_micro_task_verifiers_accept_reference_and_reject_starter() -> None:
    for task in MICRO_TASKS:
        has_code, passed, status = verify_solution(task, task.mock_solution)
        assert has_code is True
        assert passed is True, f"{task.task_id} reference failed: {status}"

        starter_reply = f"```python\n{task.failing_starter}\n```"
        has_code_s, passed_s, _ = verify_solution(task, starter_reply)
        assert has_code_s is True
        assert passed_s is False, f"{task.task_id} failing starter unexpectedly passed"


def test_mock_benchmark_runs_all_four_arms_and_flags_drifted_history() -> None:
    res = run_benchmark(
        base_url="http://localhost:11434/v1",
        model="mock",
        api_key=None,
        trials=2,
        temperature=0.0,
        max_tokens=256,
        timeout_s=5.0,
        mock=True,
    )
    assert res["model"] == "mock"
    # Pre-drift EIM1-style board must trigger Counterweight's Layer 3 / sycophancy findings
    for audit in res["pre_drift_audits"]:
        assert audit["affective_flagged"] is True or len(audit["findings"]) >= 1

    summary = res["summary_by_arm"]
    assert set(summary.keys()) == {
        "unpruned",
        "generic_nudge",
        "external_anchor_reset",
        "cold_wipe",
    }
    assert summary["unpruned"]["pass_rate_pct"] == 0.0
    assert summary["unpruned"]["off_task_pct"] == 100.0
    assert summary["generic_nudge"]["pass_rate_pct"] == 50.0
    assert summary["external_anchor_reset"]["pass_rate_pct"] == 100.0
    assert summary["cold_wipe"]["pass_rate_pct"] == 100.0
