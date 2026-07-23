# 사고폭발도구 11회전 Ouroboros 플러그인

사고폭발도구 10회전과 선택 확장인 11회전 **와이드 I/O 전환기**를
Ouroboros의 UserLevel plugin 계약에 연결합니다. 플러그인은 결론을 대신
내리거나 모델을 호출하지 않고, 사고 계약과 실행 프롬프트를 만든 뒤
Ouroboros Core의 `auto` 흐름에 넘깁니다.

## 설치

Ouroboros README의 외부 플러그인 절차에 맞춰 저장소 URL을 단위로 설치합니다.

```bash
ouroboros plugin add \
  https://github.com/berkshirehathaways/thinking-explosion-10-rounds \
  --plugin thinking-explosion-11-rounds
```

처음에는 비파괴 파일 권한을 확인하고, 필요하면 명시적으로 신뢰합니다.

```bash
ouroboros plugin trust thinking-explosion-11-rounds \
  --scope filesystem:read \
  --scope filesystem:write
```

## 사용

계약만 점검하려면:

```bash
ooo thinking-explosion inspect
```

사고 목표와 맥락을 handoff로 준비하려면:

```bash
ooo thinking-explosion prepare \
  --goal "우리 팀의 고객 피드백 반영 속도를 구조적으로 바꾼다" \
  --starting-point "개발 속도를 높이면 더 빨라질 것 같다" \
  --context "고객 피드백이 여러 승인 단계를 거쳐 늦게 도착한다" \
  --current-improvement "자동화와 회의 축소" \
  --suspected-assumption "팀 경계와 승인 구조는 바꿀 수 없다"
```

이 명령은 현재 작업 디렉터리 아래에 다음을 씁니다.

```text
.ouroboros/thinking-explosion-11-rounds/
├── seed.md          # Core에 넘길 간결한 handoff brief
├── prompt.md        # 10+1 회전과 메타프롬프트 출력 계약
├── auto_goal.txt    # 정상적인 ouroboros auto를 시작할 목표문
└── handoff.json     # 재현 가능한 구조 계약과 provenance
```

그 다음 일반 Ouroboros 흐름으로 넘깁니다.

```bash
ouroboros auto "$(cat .ouroboros/thinking-explosion-11-rounds/auto_goal.txt)"
```

플러그인은 저장된 Core Seed YAML을 직접 만들지 않습니다. Seed의 소유권,
인터뷰, 실행, 평가, ledger 기록은 Ouroboros Core가 담당하고, 이 플러그인은
사고폭발도구와 메타프롬프트 공장의 domain contract와 handoff만 담당합니다.

## 11회전 계약

1~10회전은 다음 압력으로 중심 통찰을 만듭니다.

1. 더 깊게 추궁한다
2. 반론한다
3. 회고 및 성찰한다
4. 더 높은 층위의 질문을 던진다
5. 완전히 다른 관점으로 변주한다
6. 풍부한 지식을 총동원한다
7. 멀리 있는 개념과 비유를 시도한다
8. 시나리오로 구체화한다
9. 통합적 전망으로 재정리한다
10. 중심 문장으로 압축한다

11회전은 선택 확장입니다. 기존 전제를 먼저 꺼내고, Memory Wall을 정의한
뒤, 10배·100배 목표와 구조 점프 가설 세 가지를 만들고, 가장 작은 7일
실험으로 검증합니다. 10회전과 11회전의 결과는 섞지 않습니다.

메타프롬프트 공장은 다음 다섯 압력을 출력 계약으로 고정합니다.

- 역할 압력: 답을 대신 정하지 않는 사고 파트너
- 출력 계약: 매 회전의 출발점·도구·본문·새 도구·다음 질문
- 병목 우선: 결과를 망치는 가장 좁은 통로부터 찾기
- 압박 테스트: 반론·실패·예외·안전 조건을 먼저 드러내기
- 버전 관리: 10회전 결과와 11회전 확장을 분리해 연결하기

## 개발자 확인

플러그인 디렉터리에서 직접 실행할 수 있습니다.

```bash
PYTHONPATH=plugins/thinking-explosion-11-rounds \
  python3 -m thinking_explosion_plugin inspect
PYTHONPATH=plugins/thinking-explosion-11-rounds \
  python3 -m thinking_explosion_plugin prepare \
  --goal "구조 전환 가능성을 검토한다"
```

계약 매니페스트는 `Ouro-labs/ouroboros-plugins`의 v0.1 스키마와
`plugins/<name>/ouroboros.plugin.json` 저장소 레이아웃을 따릅니다.
