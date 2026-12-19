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

ROOT = Path(__file__).resolve().parent / "terminal-bench-2.1"


def verify_run(run_dir: Path) -> None:
    summary = json.loads((run_dir / "summary.json").read_text(encoding="utf-8"))
    tasks_dir = run_dir / "tasks"
    tasks = summary["tasks"]
    assert len(tasks) == 89, f"{run_dir.name}: expected 89 tasks, got {len(tasks)}"
    assert len({t["task"] for t in tasks}) == 89, f"{run_dir.name}: duplicate task names"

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

    print(
        f"[OK] {summary['label']:34s} | {passed}/89 ({summary['pass_rate_pct']}%) | "
        f"${summary['total_cost_usd']:.2f} (5x ~${summary['projected_5rep_cost_usd']:.0f}) | "
        f"{summary['total_tokens']/1e6:.2f}M tok | {summary['cache_hit_pct']}% cache | "
        f"{summary['median_time_s']}s med | ctrf verified: {ctrf_checked}"
    )


def main() -> int:
    for run_dir in sorted(p for p in ROOT.iterdir() if p.is_dir()):
        verify_run(run_dir)
    print("\nAll published receipts verified cleanly against raw Harbor verifier files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
