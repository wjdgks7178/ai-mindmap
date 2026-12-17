# 컨텍스트 예산 운용

> 모델이 광고하는 최대 컨텍스트 길이를 다 쓰지 않고, **실제로 정확도가 유지되는 범위 안에서 꼭 필요한 정보만 넣도록** 예산을 정해 운용하는 실무 규칙.

## 쉽게 말하면
엘리베이터 정원이 10명이어도 짐이 가득하면 6~7명만 타야 안전하고 빠르다. 컨텍스트도 "들어간다"와 "잘 읽는다"는 다르니 여유를 두고 쓴다.

## 자세히
- **근거**: RULER(2024)는 광고 길이가 32K 이상인 모델 중 32K에서 만족스러운 성능을 유지한 것이 약 절반이라고 보고했고 → [RULER](#ruler-benchmark), NoLiMa(2025)는 13개 모델 중 11개가 32K에서 짧은 입력 기준의 절반 아래로 떨어졌다고 보고했으며 → [NoLiMa](#nolima-benchmark), Chroma Context Rot(2025-07)는 18개 모델 모두에서 길이에 따른 성능 저하를 보고했다 → [유효 컨텍스트 길이](#effective-context-length).
- **Anthropic의 컨텍스트 엔지니어링 관점(2025-09-29, 직접 읽음)**: 컨텍스트는 한정된 자원이다. 선적재보다 **just-in-time 검색**과 **compaction(요약)**, **구조화된 메모**, **서브에이전트**로 필요한 정보만 유지한다 → [점진적 공개](#progressive-disclosure-agent), [대화 이력 요약](#history-summarization), [구조화된 메모](#structured-note-taking).
- **운용 규칙(해석)**
  | 규칙 | 설명 |
  |---|---|
  | 상한 정하기 | 광고 길이의 일부(예: 자기 평가에서 정확도가 유지되는 길이)를 실무 상한으로 |
  | 예산 칸 나누기 | 시스템 프롬프트·도구 정의·검색 결과·대화 기록·출력 여유 → [토큰 예산](#token-budget) |
  | 선별 | 관련 높은 청크만, K를 평가로 결정 → [검색 결과 상위 K 제한](#retrieval-topk-limit) |
  | 방해 제거 | 비슷하지만 틀린 문서 제거 → [방해 문서](#long-context-distractors) |
  | 배치 | 중요한 지시·질문은 앞이나 끝 → [Lost in the Middle](#lost-in-the-middle) |
  | 측정 | 사용량 로깅, 길이별 정확도 평가 → [토큰 사용량 로깅](#token-usage-logging) |
- **자기 상한 찾기**: 내 과제로 길이를 8K·16K·32K·64K로 바꿔 가며 정확도를 재고, 하락이 시작되는 지점 직전을 상한으로 삼는다. 모델을 바꾸면 다시 잰다.
- **주의**: 이 수치들은 특정 시점·모델의 연구 결과라 일반화하지 않는다.

## 그림으로 보기
```mermaid
flowchart LR
    A["광고 길이 200K"] --> B["실무 상한 (평가로 결정)"]
    B --> C["칸별 예산: 지시·도구·검색·기록·출력"]
```
```mermaid
flowchart TD
    M["길이별 정확도 측정"] --> K["하락 시작점 발견"]
    K --> U["그 직전을 상한으로 운용"]
```

## 예시
- 챗봇: 광고 200K지만 자체 평가에서 48K부터 정확도가 떨어지면 48K의 70%(약 32K)를 입력 상한으로 설정하고 초과 시 요약.
- 교육 포인트: "긴 컨텍스트 = 무제한 기억"이라는 오해 바로잡기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 컨텍스트 예산 운용 | 실무 상한과 칸 배분 |
| [토큰 예산](#token-budget) | 호출별 토큰 배분 |
| [컨텍스트 윈도우](#context-window) | 모델의 최대 입력 길이 |
| [유효 컨텍스트 길이](#effective-context-length) | 예산 상한을 정하는 근거 |

## 더 읽을거리
- [Effective context engineering for AI agents (Anthropic)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) — 컨텍스트 관리 전략(직접 읽음).
- [Context Rot (Chroma)](https://www.trychroma.com/research/context-rot) — 길이 저하 실험(직접 읽음).
