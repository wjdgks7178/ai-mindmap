# 캐시 수명 초과 미스

> 프롬프트 캐시에는 수명(TTL)이 있다. 휴식 등으로 수명보다 오래 쉬고 첫 메시지를 보내면 캐시가 만료되어 전체 컨텍스트를 다시 처리하게 되고, 그만큼 비용·지연이 커진다.

## 쉽게 말하면
식당에서 미리 준비해 둔 육수는 몇 시간 안에 써야 한다. 오래 방치하면 버리고 처음부터 다시 끓여야 한다. 긴 대화를 점심 먹고 돌아와 이어 가면 "육수를 다시 끓이는" 비용이 첫 메시지에 몰린다.

## 자세히
(출처: Claude Code 비용 관리 문서, Agent SDK 비용 추적 문서를 열어 확인, 2026-12-04. TTL 값은 인증·플랫폼·플랜에 따라 달라 이 글의 수치는 문서 예시다.)
- **미스의 정의**: 캐시가 이미 갖고 있던 내용을 다시 처리한 요청. 휴식 후 첫 메시지가 캐시 수명보다 길면 미스가 나 전체 컨텍스트를 다시 처리한다(비용 문서, "긴 세션에서 사용량이 늘어나는 이유").
- **수명(TTL)**: `/usage`의 캐시 줄에 `warm (1h TTL, last activity 40s ago)`처럼 현재 TTL이 표시된다. 차가우면(cold) 세션이 얼마나 유휴였는지 표시한다.
- **기본 TTL 차이(SDK 문서)**: API 키로 인증하거나 Bedrock·Google Cloud·Microsoft Foundry·Claude Platform on AWS를 쓰면 본 대화 캐시 기본 TTL이 5분이다. 같은 시스템 프롬프트로 5분 넘는 간격의 짧은 세션이 많으면 세션마다 전체 입력 가격을 낸다. 1시간 TTL은 `ENABLE_PROMPT_CACHING_1H`로 요청할 수 있고 캐시 쓰기 단가가 더 높다. 구독제 플랜의 포함 사용량 안에서는 본 대화에 1시간 TTL이 기본이며, 사용 크레딧을 쓰는 구간부터 5분으로 내려간다고 문서가 설명한다. 환경 변수 `CLAUDE_CODE_PROMPT_CACHE_TTL`(`5m`/`1h`)과 설정 `promptCacheTtl`로 직접 고를 수 있다.
- **줄이는 법(제안)**: 자리를 비우기 전에 압축해 두면 작은 컨텍스트로 재시작하고([요약의 손실 위험] 유의), 다시 이어 갈 필요가 없으면 `/clear`. 반복 실행 작업은 간격을 TTL 안으로 맞추거나 TTL을 늘린다.
- **구분**: 압축·도구 결과 정리로 생기는 미스는 "예상된 재구성"([압축 후 캐시 재구성](#expected-cache-rebuild)), 만료로 생기는 미스는 이 노드의 대상.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant U as 사용자
  participant C as 캐시
  U->>C: 메시지 (캐시 적중, 싸다)
  Note over U,C: 휴식 > TTL
  U->>C: 첫 메시지 (만료 미스)
  C-->>U: 전체 컨텍스트 재처리, 비용↑
```
```mermaid
flowchart LR
  T["TTL 5분 (API 키 기본)"] --> M1["5분 넘게 쉬면 미스"]
  T2["TTL 1시간 (옵션)"] --> M2["미스 감소, 쓰기 단가↑"]
```

## 예시
오전에 시작한 큰 세션을 점심 뒤 이어 가면 첫 한 줄 질문도 전체 대화 재처리 비용이 든다. 점심 전에 진행 기록을 저장하고 `/clear`로 새로 시작하면 재처리할 컨텍스트가 작다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 캐시 수명 초과 미스 | 쉬는 동안 만료되어 생김 |
| [압축 후 캐시 재구성](#expected-cache-rebuild) | 압축·정리로 생기는 의도된 미스 |
| [한 세션 한 목표](#one-session-one-goal) | 맥락을 작게 유지하는 원칙 |
| [긴 세션 사용량 증가 원인](#long-session-usage-drivers) | 미스는 여러 원인 중 하나 |

## 더 읽을거리
- [Manage costs effectively](https://code.claude.com/docs/en/costs) — Cache misses, 캐시 통계(열어서 확인).
- [Track cost and usage (Agent SDK)](https://code.claude.com/docs/en/agent-sdk/cost-tracking) — 5분/1시간 TTL(열어서 확인).
