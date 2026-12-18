# 모델 스냅샷 고정

> API로 모델을 쓸 때 **"최신으로 바뀌는 별칭"이 아니라 "내용이 고정된 특정 버전의 모델 ID"를 지정**해, 어느 날 갑자기 답이 달라지는 일을 막는 습관. 평가·운영에서 **재현성**을 지키려면 어떤 모델 버전으로 돌렸는지가 고정·기록되어야 한다.

## 쉽게 말하면
**레시피에 "소금 약간" 대신 "소금 3g"을 적는 것**이다. "그때그때 가장 좋은 소금"이라고 하면 소금이 바뀔 때마다 맛이 달라진다. 정확한 규격(스냅샷)을 적어 두면 같은 요리를 몇 달 뒤에도 재현할 수 있고, 바꿀 때도 "소금을 바꿨더니 맛이 변했다"고 원인을 알 수 있다.

## 자세히
(Anthropic *Models overview*, 직접 읽음 — 2026-12 시점)
- **Claude의 경우**: 문서는 "**모든 Claude 모델 ID는 고정된 스냅샷**이며, 4.6 세대부터 쓰는 **날짜 없는 ID**도 마찬가지"라고 설명한다. 4.6 이전 세대에서는 별칭이 날짜가 붙은 ID로 풀리는 **편의용 포인터**였다. 현재 라인업의 API ID는 `claude-fable-5-2`, `claude-opus-5-5`, `claude-sonnet-5-5`, `claude-haiku-5-5` 형태다.
- **수명 약속**: 표에 **퇴역 시점("~보다 빠르지 않음")**이 모델마다 적혀 있다(예: Claude Opus 5.5는 2027-09-22 이전에는 퇴역하지 않음). 이는 Anthropic이 운영하는 플랫폼에 대한 약속이고, 파트너 플랫폼(Bedrock·Google Cloud·Foundry 등)은 **자체 수명 주기**를 가진다. 고정해도 **퇴역 일정**은 따로 추적해야 한다.
- **플랫폼별 ID 차이**: 같은 모델도 Bedrock은 `anthropic.claude-opus-5-5`처럼 ID가 다르고 일부는 지역/글로벌 엔드포인트가 있다. 평가 보고서에 **플랫폼과 ID를 함께** 적는다.
- **다른 공급자(확인 못 함)**: OpenAI 문서 URL이 이동해 이번에 읽지 못했다. 일반적으로 날짜 붙은 스냅샷 이름과 `system_fingerprint`로 백엔드 변화를 감지하는 방식이 쓰이지만, 현재 정책은 해당 문서로 확인해야 한다.
- **실무 규칙(해석)**: ① 코드·설정에서 모델 ID를 한 곳에 상수로 두고 환경별로 고정 ② 평가 결과·실험 기록에 **모델 ID·날짜·매개변수(온도·effort)**를 함께 저장 ③ 모델 교체는 **새 ID로 같은 평가 세트를 돌려 비교**한 뒤 ④ 퇴역 공지·마이그레이션 가이드를 정기 확인 ⑤ 프롬프트도 모델 버전에 따라 효과가 달라지므로 교체 때 재검증.

## 그림으로 보기
```mermaid
flowchart LR
    A["별칭: 최신으로 이동"] --> X["어느 날 답이 달라짐<br/>원인 불명"]
    P["고정 ID: claude-sonnet-5-5"] --> Y["같은 동작 유지"]
    Y --> M["교체 시 새 ID로 평가 → 비교 → 전환"]
```
```mermaid
flowchart TD
    R["평가 기록 항목"] --> R1["모델 ID"]
    R --> R2["플랫폼"]
    R --> R3["날짜"]
    R --> R4["온도·effort 등 설정"]
```

## 예시
```python
MODEL_ID = "claude-sonnet-5-5"          # 한 곳에 고정
resp = client.messages.create(model=MODEL_ID, max_tokens=1024, messages=[...])
log_eval(model=MODEL_ID, platform="claude-api", date="2026-12-18", params={"effort": "high"})
```
모델을 바꿀 때는 `MODEL_ID`를 새 값으로 바꾸고 같은 질문 세트를 돌려 점수 변화를 비교한 뒤 배포한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [system_fingerprint](#system-fingerprint) | 같은 모델 이름 뒤의 백엔드 구성 변화를 감지하는 식별자 |
| 별칭(alias) | 다른 ID를 가리키는 이름. 4.6 이전 세대에서는 날짜 ID로 풀리는 포인터 |
| [평가 재현성](#eval-reproducibility) | 목표. 스냅샷 고정은 그 수단의 하나 |

## 더 읽을거리
- [Models overview (Anthropic)](https://platform.claude.com/docs/en/about-claude/models/overview) — 모델 ID는 고정 스냅샷, 퇴역 시점·플랫폼별 ID(직접 읽음).
