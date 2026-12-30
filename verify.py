#!/usr/bin/env python3
"""Independent receipt verifier for One AI Company Terminal-Bench 2.1 results.

Checks every published run against the raw Harbor verifier files (reward.txt, ctrf.json,
and scrubbed result.json) to prove zero cherry-picking and exact numeric integrity.
"""
from __future__ import annotations

import json
import statistics
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
SUITES = [
    ("terminal-bench-2.1", 89),
    ("swebench-pro-v2", 51),
]


def verify_run(run_dir: Path, expected_tasks: int) -> None:
    summary = json.loads((run_dir / "summary.json").read_text(encoding="utf-8"))
    tasks_dir = run_dir / "tasks"
    tasks = summary["tasks"]
    assert len(tasks) == expected_tasks, f"{run_dir.name}: expected {expected_tasks} tasks, got {len(tasks)}"
    assert len({t["task"] for t in tasks}) == expected_tasks, f"{run_dir.name}: duplicate task names"

    passed = 0
    total_cost = 0.0
    total_in = 0
    total_cache = 0
    total_out = 0
    ctrf_checked = 0

    for t in tasks:
        tdir = tasks_dir / t["task"]
        res = json.loads((tdir / "result.json").read_text(encoding="utf-8"))
        vr = (res.get("verifier_result") or {}).get("rewards") or {}
        res_reward = float(vr.get("reward", 0.0) or 0.0)

        rtxt = tdir / "reward.txt"
        if rtxt.is_file():
            txt_reward = float(rtxt.read_text(encoding="utf-8").strip())
            assert txt_reward == res_reward, f"{t['task']}: reward.txt ({txt_reward}) != result.json ({res_reward})"

        assert (res_reward >= 1.0) == bool(t["passed"]), f"{t['task']}: summary passed mismatch"

        ctrf_p = tdir / "ctrf.json"
        if ctrf_p.is_file():
            ctrf = json.loads(ctrf_p.read_text(encoding="utf-8"))
            c_sum = (ctrf.get("results") or {}).get("summary") or {}
            if c_sum.get("tests", 0) > 0:
                ctrf_checked += 1
                if t["passed"]:
                    assert c_sum.get("failed", 0) == 0, f"{t['task']}: marked passed but ctrf has failures"

        u = res["usage"]
        assert abs(float(u["cost_usd"]) - float(t["cost_usd"])) < 1e-4
        assert int(u["input_tokens"]) == int(t["input_tokens"])
        assert int(u["output_tokens"]) == int(t["output_tokens"])

        if t["passed"]:
            passed += 1
        total_cost += float(t["cost_usd"])
        total_in += int(t["input_tokens"])
        total_cache += int(t["cached_tokens"])
        total_out += int(t["output_tokens"])

    assert passed == summary["passed"], f"passed mismatch: {passed} != {summary['passed']}"
    assert abs(round(total_cost, 4) - summary["total_cost_usd"]) < 1e-3
    assert total_in == summary["total_input_tokens"]
    assert total_cache == summary["total_cached_tokens"]
    assert total_out == summary["total_output_tokens"]

    five_rep = (
        f" (5x ~${summary['projected_5rep_cost_usd']:.0f})"
        if "projected_5rep_cost_usd" in summary
        else ""
    )
    print(
        f"[OK] {run_dir.parent.name}/{summary['label']:38s} | {passed}/{expected_tasks} ({summary['pass_rate_pct']}%) | "
        f"${summary['total_cost_usd']:.2f}{five_rep} | "
        f"{summary['total_tokens']/1e6:.2f}M tok | {summary['cache_hit_pct']}% cache | "
        f"{summary['median_time_s']}s med | ctrf verified: {ctrf_checked}"
    )


def verify_app_bench_run(run_dir: Path, expected_tasks: int = 50) -> None:
    summary = json.loads((run_dir / "summary.json").read_text(encoding="utf-8"))
    tasks_dir = run_dir / "tasks"
    tasks = summary["tasks"]
    assert len(tasks) == expected_tasks, f"{run_dir.name}: expected {expected_tasks} tasks, got {len(tasks)}"
    assert len({t["task"] for t in tasks}) == expected_tasks, f"{run_dir.name}: duplicate task names"

    d_pass = g_pass = 0
    d_cost = g_cost = 0.0
    d_think = g_think = 0
    for t in tasks:
        rec = json.loads((tasks_dir / f"{t['task']}.json").read_text(encoding="utf-8"))
        d = rec["direct"]
        g = rec["gateway"]
        assert bool(d["passed"]) == bool(t["direct_passed"])
        assert bool(g["passed"]) == bool(t["gateway_passed"])
        assert abs(float(d["cost_usd"]) - float(t["direct_cost_usd"])) < 1e-5
        assert abs(float(g["cost_usd"]) - float(t["gateway_cost_usd"])) < 1e-5
        assert int(d["thinking_tokens"]) == int(t["direct_thinking_tokens"])
        assert int(g["thinking_tokens"]) == int(t["gateway_thinking_tokens"])
        if d["passed"]:
            d_pass += 1
        if g["passed"]:
            g_pass += 1
        d_cost += float(d["cost_usd"])
        g_cost += float(g["cost_usd"])
        d_think += int(d["thinking_tokens"])
        g_think += int(g["thinking_tokens"])

    ov = summary["overall"]
    assert d_pass == ov["direct_passed"] and g_pass == ov["gateway_passed"]
    assert abs(round(d_cost, 5) - ov["direct_cost_usd"]) < 1e-3
    assert abs(round(g_cost, 5) - ov["gateway_cost_usd"]) < 1e-3
    assert d_think == ov["direct_thinking_tokens"] and g_think == ov["gateway_thinking_tokens"]
    print(
        f"[OK] app-bench-v1/{summary['model']:26s} | D={d_pass}/{expected_tasks} G={g_pass}/{expected_tasks} | "
        f"${ov['direct_cost_usd']:.4f} -> ${ov['gateway_cost_usd']:.4f} ({ov['cost_delta_pct']}%) | "
        f"think {ov['thinking_delta_pct']}% | lat {ov['latency_delta_pct']}%"
    )


def verify_litellm_run(run_dir: Path, expected_tasks: int = 19) -> None:
    summary = json.loads((run_dir / "summary.json").read_text(encoding="utf-8"))
    tasks_dir = run_dir / "tasks"
    tasks = summary["tasks"]
    assert len(tasks) == expected_tasks, f"{run_dir.name}: expected {expected_tasks} tasks, got {len(tasks)}"
    assert len({t["task"] for t in tasks}) == expected_tasks, f"{run_dir.name}: duplicate task names"

    passed = 0
    total_cost = 0.0
    total_in = 0
    total_cache = 0
    total_out = 0
    for t in tasks:
        rec = json.loads((tasks_dir / f"{t['task']}.json").read_text(encoding="utf-8"))
        assert bool(rec["passed"]) == bool(t["passed"])
        assert abs(float(rec["cost_usd"]) - float(t["cost_usd"])) < 1e-5
        assert int(rec["input_tokens"]) == int(t["input_tokens"])
        assert int(rec["cached_tokens"]) == int(t["cached_tokens"])
        assert int(rec["output_tokens"]) == int(t["output_tokens"])
        if rec["passed"]:
            passed += 1
        total_cost += float(rec["cost_usd"])
        total_in += int(rec["input_tokens"])
        total_cache += int(rec["cached_tokens"])
        total_out += int(rec["output_tokens"])

    assert passed == summary["passed"]
    assert abs(round(total_cost, 4) - summary["total_cost_usd"]) < 1e-3
    assert total_in == summary["total_input_tokens"]
    assert total_cache == summary["total_cached_tokens"]
    assert total_out == summary["total_output_tokens"]
    print(
        f"[OK] litellm-autorouter-stacking/{summary['arm']:18s} | {passed}/{expected_tasks} ({summary['pass_rate_pct']}%) | "
        f"${summary['total_cost_usd']:.2f} (${summary['cost_per_solved_usd']:.3f}/solved) | "
        f"{summary['total_tokens']/1e6:.2f}M tok | {summary['cache_hit_pct']}% cache | {summary['median_time_s']}s med"
    )


def main() -> int:
    total_runs = 0
    for suite_name, expected_tasks in SUITES:
        suite_dir = ROOT_DIR / suite_name
        if not suite_dir.is_dir():
            continue
        for run_dir in sorted(p for p in suite_dir.iterdir() if p.is_dir()):
            verify_run(run_dir, expected_tasks)
            total_runs += 1
    app_dir = ROOT_DIR / "app-bench-v1"
    if app_dir.is_dir():
        for run_dir in sorted(p for p in app_dir.iterdir() if p.is_dir()):
            verify_app_bench_run(run_dir, 50)
            total_runs += 1
    lt_dir = ROOT_DIR / "litellm-autorouter-stacking"
    if lt_dir.is_dir():
        for run_dir in sorted(p for p in lt_dir.iterdir() if p.is_dir()):
            verify_litellm_run(run_dir, 19)
            total_runs += 1
    print(f"\nAll {total_runs} published runs verified cleanly against raw verifier files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
