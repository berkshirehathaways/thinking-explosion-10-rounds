"""Build the structured handoff consumed by Ouroboros auto."""

from __future__ import annotations

import json
from pathlib import Path

from .contract import FINAL_OUTPUTS, METAPROMPT_FACTORY_RULES, ROUND_PLAN

PLUGIN_ROOT = Path(__file__).resolve().parent.parent
PLUGIN_SOURCE = "https://github.com/berkshirehathaways/thinking-explosion-10-rounds"
METAPROMPT_SOURCE = "https://github.com/berkshirehathaways/metaprompt-design-engine"


def build_contract(
    *,
    goal: str,
    starting_point: str,
    context: str,
    current_improvement: str,
    suspected_assumption: str,
    output_dir: Path,
) -> dict[str, object]:
    """Create a deterministic, runtime-neutral reasoning contract."""
    resolved_output = output_dir.expanduser().resolve()
    return {
        "method": {
            "name": "사고폭발도구 11회전",
            "base_method": "사고폭발도구 10회전",
            "extension": "11회전 와이드 I/O 전환기",
            "source_repository": PLUGIN_SOURCE,
            "source_prompt": "prompts/11-round-wide-io-version.md",
        },
        "inputs": {
            "starting_point": starting_point or "아직 입력되지 않음",
            "goal": goal,
            "context": context or "아직 입력되지 않음",
            "current_improvement": current_improvement or "아직 입력되지 않음",
            "suspected_assumption": suspected_assumption or "아직 모름",
        },
        "rounds": list(ROUND_PLAN),
        "wide_io_gate": {
            "center_sentence": "더 빠른 DDR을 만들 것인가, 조직의 HBM을 만들 것인가?",
            "memory_wall_required": True,
            "structural_jump_hypotheses": 3,
            "experiment_window_days": 7,
            "required_outputs": [
                "discarded_assumptions",
                "memory_wall",
                "ten_x_hundred_x_goal",
                "why_current_mode_is_insufficient",
                "structural_jump_hypotheses",
                "competitive_axis_shift",
                "seven_day_experiment",
                "next_transition_question",
            ],
        },
        "metaprompt_factory": {
            "source_repository": METAPROMPT_SOURCE,
            "design_rules": list(METAPROMPT_FACTORY_RULES),
            "required_final_outputs": list(FINAL_OUTPUTS),
            "failure_guards": [
                "표면적 설명과 일반론으로 라운드를 채우지 않기",
                "AI가 결론을 대신 정하지 않기",
                "100배 목표를 근거 없는 구호로 쓰지 않기",
                "구조 전환을 큰 처방으로 끝내지 않고 7일 실험으로 줄이기",
                "10회전 결과와 11회전 확장 결과를 섞지 않기",
            ],
        },
        "handoff": {
            "output_dir": str(resolved_output),
            "seed_brief": str(resolved_output / "seed.md"),
            "prompt_artifact": str(resolved_output / "prompt.md"),
            "auto_goal": str(resolved_output / "auto_goal.txt"),
            "structured_contract": str(resolved_output / "handoff.json"),
            "saved_seed_path_runtime_owned": True,
            "plugin_does_not_create_seed_yaml": True,
        },
    }


def render_prompt(contract: dict[str, object]) -> str:
    """Render the meta-prompt factory output for an Ouroboros handoff."""
    inputs = contract["inputs"]
    rounds = contract["rounds"]
    rules = contract["metaprompt_factory"]["design_rules"]
    outputs = contract["metaprompt_factory"]["required_final_outputs"]
    assert isinstance(inputs, dict)
    assert isinstance(rounds, list)
    assert isinstance(rules, list)
    assert isinstance(outputs, list)

    lines = [
        "# 사고폭발도구 11회전 실행 프롬프트",
        "",
        "당신은 답을 대신 정하는 조수가 아니라 생각을 더 깊게 밀어붙이는 사고 파트너입니다.",
        "입력이 부족하면 임의로 결론내리지 말고 가정과 확인 필요 사항을 구분합니다.",
        "",
        "## 시작 입력",
        f"- 출발점: {inputs['starting_point']}",
        f"- 목표: {inputs['goal']}",
        f"- 맥락: {inputs['context']}",
        f"- 현재 개선안: {inputs['current_improvement']}",
        f"- 특히 의심할 전제: {inputs['suspected_assumption']}",
        "",
        "## 메타프롬프트 공장 출력 규칙",
    ]
    lines.extend(f"- {rule}" for rule in rules)
    lines.extend(
        [
            "",
            "## 회전 순서",
        ]
    )
    for round_spec in rounds:
        assert isinstance(round_spec, dict)
        lines.extend(
            [
                f"### {round_spec['number']}라운드: {round_spec['name']}",
                str(round_spec["instruction"]),
                f"결과물: {round_spec['deliverable']}",
                "",
            ]
        )
    lines.extend(
        [
            "## 최종 출력",
            "10회전 결과와 11회전 확장 결과를 섞지 말고 연결 문장 하나를 덧붙입니다.",
        ]
    )
    lines.extend(f"- {output}" for output in outputs)
    return "\n".join(lines) + "\n"


def render_seed_brief(contract: dict[str, object]) -> str:
    """Render the concise handoff brief passed to the normal auto pipeline."""
    method = contract["method"]
    handoff = contract["handoff"]
    wide_io = contract["wide_io_gate"]
    assert isinstance(method, dict)
    assert isinstance(handoff, dict)
    assert isinstance(wide_io, dict)
    return "\n".join(
        [
            "# 사고폭발도구 11회전 Ouroboros Seed handoff",
            "",
            f"방법론: {method['name']} ({method['extension']})",
            f"실행 프롬프트: {handoff['prompt_artifact']}",
            f"구조 계약: {handoff['structured_contract']}",
            "",
            "## Core에 넘길 계약",
            "- 1~10회전은 중심 통찰을 만들고, 11회전은 선택 확장으로 구조 전환을 검사합니다.",
            f"- 11회전 중심 문장: {wide_io['center_sentence']}",
            f"- 구조 점프 가설 수: {wide_io['structural_jump_hypotheses']}개",
            f"- 최소 검증 기간: {wide_io['experiment_window_days']}일",
            "- 11회전은 기존 전제를 꺼낸 뒤 Memory Wall을 정의하고 실험으로 줄입니다.",
            "",
            "## 경계",
            "- 플러그인은 모델 호출, 네트워크, 저장소 변경, 비가역 실행을 하지 않습니다.",
            "- 이 파일은 handoff brief이며 저장된 Ouroboros Seed는 Core가 소유합니다.",
            "- 사용자는 handoff를 검토한 뒤 정상적인 `ouroboros auto` 흐름으로 실행합니다.",
            "",
        ]
    )


def render_auto_goal(contract: dict[str, object]) -> str:
    """Render the goal text that starts the normal Ouroboros auto cycle."""
    handoff = contract["handoff"]
    inputs = contract["inputs"]
    assert isinstance(handoff, dict)
    assert isinstance(inputs, dict)
    return "\n".join(
        [
            "사고폭발도구 11회전을 실행해 입력을 중심 통찰과 구조 전환 가설로 발전시켜라.",
            f"목표: {inputs['goal']}",
            f"먼저 구조 계약을 읽어라: {handoff['structured_contract']}",
            f"실행 프롬프트를 기준으로 검토하라: {handoff['prompt_artifact']}",
            "10회전과 11회전 결과를 분리하고, 11회전은 7일짜리 최소 실험으로 마무리하라.",
            "근거 없는 결론, 일반론, 100배 구호, 비가역 실행은 허용하지 않는다.",
            "",
        ]
    )


def write_handoff(contract: dict[str, object]) -> list[Path]:
    """Write the runtime handoff artifacts and return their paths."""
    handoff = contract["handoff"]
    assert isinstance(handoff, dict)
    output_dir = Path(str(handoff["output_dir"]))
    output_dir.mkdir(parents=True, exist_ok=True)
    files = {
        "seed_brief": render_seed_brief(contract),
        "prompt_artifact": render_prompt(contract),
        "auto_goal": render_auto_goal(contract),
        "structured_contract": json.dumps(contract, ensure_ascii=False, indent=2)
        + "\n",
    }
    paths = {
        "seed_brief": output_dir / "seed.md",
        "prompt_artifact": output_dir / "prompt.md",
        "auto_goal": output_dir / "auto_goal.txt",
        "structured_contract": output_dir / "handoff.json",
    }
    for key, content in files.items():
        paths[key].write_text(content, encoding="utf-8")
    return list(paths.values())
