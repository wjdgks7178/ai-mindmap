# 인계 필수 필드

> 한 단계(또는 에이전트)가 다음 단계로 결과를 넘길 때 **결과 본문과 함께 반드시 담아야 하는 항목**: 근거·출처·불확실성·내린 결정.

## 쉽게 말하면
교대 근무 인수인계 노트에 "환자 상태"만 적고 "왜 그 약을 썼는지, 아직 확인 안 된 것"을 빼면 다음 근무자가 엉뚱한 판단을 한다. AI 단계 사이도 같다.

## 자세히
- 근거 1: Cognition *Don't Build Multi-Agents*(열람 2026-12)는 두 원칙을 든다 — **맥락을 공유하라**(개별 메시지가 아니라 전체 에이전트 흔적을 전달), **행동에는 암묵적 결정이 담긴다**(병렬 부분이 서로 충돌하는 가정을 하면 결과가 어긋남). 사례: 플래피 버드 과제에서 한 하위 에이전트는 마리오풍 배경을, 다른 하위 에이전트는 어울리지 않는 새를 만들어 최종 단계가 불일치를 수습해야 했다.
- 근거 2: Anthropic *Building effective agents*는 프롬프트 체인의 단계마다 프로그램 검사(게이트)를 둘 수 있다고 한다. 구조화된 인계가 있어야 게이트가 검사할 대상이 생긴다.
- **필수 필드(제안, 위 원칙에서 도출)**:
  1. `result` — 산출물 본문
  2. `evidence`/`sources` — 근거와 출처 위치
  3. `assumptions`/`decisions` — 이 결과를 위해 내린 가정·결정(암묵적 결정을 명시)
  4. `uncertainty` — 확신 정도, 모르는 것, 확인이 필요한 항목
  5. `constraints` — 지켜야 할 제약(형식·범위·금지 사항)
  6. `next_inputs` — 다음 단계가 알아야 할 맥락만(전체 투척 아님)
- 형식: JSON 스키마로 고정하고 누락 시 [게이트](#chain-gate-design)에서 반려.
- 주의: 필드가 많아지면 모델이 채우기 부담. 필수/선택을 나눈다.

## 그림으로 보기
```mermaid
flowchart LR
  A["단계 1"] --> H["인계 패킷<br/>결과·근거·가정·불확실성"]
  H --> G{"게이트: 필드 완비?"}
  G -->|예| B["단계 2"]
  G -->|아니오| R["단계 1로 반려"]
```
```mermaid
flowchart TD
  X["결정 미기록"] --> C["병렬 부분 충돌"]
  Y["결정 명시"] --> OK["일관된 통합"]
```

## 예시
```json
{"result":"요약문","sources":["보고서 p.4"],"assumptions":["2025년 기준"],"uncertainty":"2024 수치는 미확인","constraints":["300자 이내"]}
```
- 교육 활용: 교대 인수인계 노트 양식과 비교하며 설계.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 인계 필수 필드 | 단계 간 전달 항목 |
| [구조화된 인계](#structured-handoff-between-steps) | 인계를 구조화하는 설계 전체 |
| 전체 대화 전달 | 맥락 보존 vs 토큰 비용의 균형 |
| 로그 | 사후 기록 |

## 더 읽을거리
- [Don't Build Multi-Agents (Cognition)](https://cognition.com/blog/dont-build-multi-agents) — 맥락 공유와 암묵적 결정.
- [Building effective agents (Anthropic)](https://www.anthropic.com/engineering/building-effective-agents) — 프롬프트 체이닝과 게이트.
