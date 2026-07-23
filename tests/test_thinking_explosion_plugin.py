"""Tests for the dependency-free Ouroboros plugin adapter."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from thinking_explosion_plugin.contract import ROUND_PLAN
from thinking_explosion_plugin.handoff import build_contract, write_handoff


class ThinkingExplosionPluginTest(unittest.TestCase):
    """Protect the method boundary and generated handoff artifacts."""

    def test_round_plan_matches_the_ten_plus_one_method(self) -> None:
        self.assertEqual(len(ROUND_PLAN), 11)
        self.assertEqual(ROUND_PLAN[9]["name"], "중심 문장으로 압축한다")
        self.assertEqual(ROUND_PLAN[10]["name"], "와이드 I/O 전환기")

    def test_prepare_writes_structured_handoff(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            output_dir = Path(temporary_directory) / "handoff"
            contract = build_contract(
                goal="구조 전환 가능성을 검토한다",
                starting_point="속도 개선을 먼저 생각했다",
                context="승인 대기가 반복된다",
                current_improvement="자동화한다",
                suspected_assumption="승인 구조는 고정이다",
                output_dir=output_dir,
            )

            paths = write_handoff(contract)

            self.assertEqual(len(paths), 4)
            payload = json.loads((output_dir / "handoff.json").read_text())
            self.assertEqual(len(payload["rounds"]), 11)
            self.assertEqual(payload["wide_io_gate"]["structural_jump_hypotheses"], 3)
            self.assertEqual(payload["wide_io_gate"]["experiment_window_days"], 7)
            self.assertIn("병목 우선", (output_dir / "prompt.md").read_text())
            self.assertIn("handoff.json", (output_dir / "auto_goal.txt").read_text())


if __name__ == "__main__":
    unittest.main()
