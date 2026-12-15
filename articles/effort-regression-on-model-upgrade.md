# 모델 교체 시 effort 재보정

> 모델을 새 버전으로 바꾸면 **같은 effort 레벨 이름이 같은 양의 생각을 만들지 않는다.** 그래서 이전 모델의 설정을 그대로 가져오지 말고 새 모델에서 effort 스윕을 다시 돌려 재보정해야 한다.

## 쉽게 말하면
에어컨 "중간 바람"이 기종마다 세기가 다르듯, "medium"이라는 이름만 같지 모델마다 실제 노력의 양은 다르다. 새 에어컨으로 바꾸고도 예전 눈금만 믿으면 너무 춥거나 덥다.

## 자세히
Anthropic effort 문서를 직접 열어 확인한 내용이다(2026-12-15).
- **Sonnet 5.5**: "레벨이 다르게 보정되어 있어 Claude Sonnet 5와 같은 양의 생각을 만들지 않는다. 이전 설정을 가져오지 말고 새 스윕을 돌려라."
- **Fable 5.2**: Fable 5.1에서 설정을 가져오지 말고 자기 평가셋으로 스윕하라고 한다. 상한 쪽 `max_tokens`를 크게 잡으라는 권고도 같이.
- **Opus 5.5**: 기본값이 `medium`이다. Opus 5와 이전 Opus는 기본 `high`이므로, `effort`를 생략한 요청이 Opus 5.5에서는 **한 단계 낮게** 실행된다. 또한 적응형 thinking이 항상 켜져 있어 `thinking: {"type": "disabled"}`는 모든 레벨에서 400 오류다.
- **Opus 4.7**: 낮은 레벨에서 effort를 더 엄격히 따른다(요청받은 범위로 일을 한정). 얕은 추론이 보이면 프롬프트로 우회하기 전에 effort를 올리라고 권한다.
- **Opus 5**: effort는 생각의 양을 조절하지만 응답 길이를 안정적으로 줄이지는 않는다 — 길이는 프롬프트로 지시한다.
- **재보정 절차**(이 지도의 제안):
  1. 기존 평가셋을 새 모델로 레벨별로 돌린다([effort 평가 표](#effort-eval-table)).
  2. 기존 모델의 "충분했던 품질"을 기준선으로 삼아 새 모델에서 그 품질을 만족하는 최소 레벨을 찾는다.
  3. `max_tokens`, 도구 호출 수, 지연을 같이 본다.
  4. 기본값 변경(예: Opus 5.5의 medium)은 명시적으로 `effort`를 지정해 의도를 고정한다.
- 한계: 이 내용은 문서 기준이며, 새 모델이 나올 때마다 보정이 또 바뀐다.

## 그림으로 보기
```mermaid
flowchart LR
  O["이전 모델 설정<br/>예: high"] --> M["새 모델로 교체"]
  M --> R{"같은 레벨 = 같은 노력?"}
  R -->|"아님"| S["effort 스윕 재실행"]
  S --> N["새 최소 충분 레벨 결정"]
```
```mermaid
flowchart TD
  D["effort 생략 요청"] --> A["Opus 5: high로 실행"]
  D --> B["Opus 5.5: medium으로 실행"]
  B --> C["의도치 않게 한 단계 낮아짐"]
```

## 예시
- 업그레이드 체크: 코드에서 `output_config.effort`를 명시한 곳과 생략한 곳을 찾는다. 생략한 곳은 새 모델 기본값으로 바뀌므로 회귀 시험을 돌린다.
- 같은 40건 평가셋에서 이전 모델 high의 정확도를 새 모델 medium이 달성하면 비용을 줄일 수 있다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 모델 교체 재보정 | 같은 레벨 이름이 다른 노력임을 반영해 다시 맞춤 |
| 프롬프트 조정 | 문구로 행동을 바꿈. effort가 먼저인 보정 레버 |
| [effort 평가 표](#effort-eval-table) | 재보정의 결과를 담는 표 |
| 기본값 | 모델마다 다름(high 또는 medium) |

## 더 읽을거리
- [Effort (Anthropic 문서)](https://platform.claude.com/docs/en/build-with-claude/effort) — 모델별 권고와 기본값.
- [Prompting Claude Sonnet 5.5 — Calibrate effort](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5#calibrate-effort) — 보정 가이드.
