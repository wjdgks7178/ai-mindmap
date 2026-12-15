# 토큰 수 기반 모델 라우팅

> 토큰 수 기반 라우팅은 요청을 보내기 전에 **입력 토큰 수를 센 뒤, 그 길이에 맞는 모델·설정을 고르는** 방식이다. 컨텍스트 한도를 넘는 요청을 걸러 내고 짧은 요청은 싼 모델로 보내 비용을 줄인다.

## 쉽게 말하면
택배 회사가 상자 크기를 재서 작은 상자는 오토바이로, 큰 상자는 트럭으로 보내는 것과 같다. 크기를 먼저 재야(토큰 세기) 알맞은 운송 수단을 고를 수 있다.

## 자세히
Anthropic 토큰 카운팅 문서는 사용 목적으로 "비용·레이트 리밋 사전 관리, 스마트한 모델 라우팅 결정, 목표 길이에 맞춘 프롬프트 최적화"를 명시한다(확인). 구체적 라우팅 규칙은 이 지도의 설계 제안이다.
- **카운트 호출**: `/v1/messages/count_tokens`에 보낼 요청과 같은 구조를 넣어 `input_tokens`를 얻는다. 호출은 무료이고 분당 요청 한도가 있다(Start 5,000 RPM 등). 생성 요청 한도와 독립이다.
- **라우팅 규칙 예**(제안):
  1. `input_tokens` ≤ 4K이고 단순 분류 → 작은·저렴한 모델, 낮은 effort.
  2. 4K~100K → 중간 모델.
  3. 컨텍스트 한도에 근접 → 요약·분할(청크) 후 처리, 또는 더 큰 컨텍스트 모델.
  4. 한도 초과 → 거부·분할 안내.
- **고려할 점**: ① 모델마다 토크나이저가 달라 **라우팅 대상 모델로 센다**([토크나이저 변경](#tokenizer-change-impact)). 새 토크나이저는 이전보다 약 30% 더 많이 센다. ② thinking·출력 토큰은 사전에 알 수 없으므로 `max_tokens` 여유를 둔다. ③ 서버 도구·MCP를 쓰는 요청은 사전 카운트가 불가([제한](#count-tokens-limits)). ④ 길이만으로는 난이도를 알 수 없다 — 길이 + [난이도 추정](#difficulty-estimation)을 함께 쓰는 편이 낫다.
- **캐시와의 관계**: 카운팅은 캐싱 로직을 쓰지 않는다. 캐시된 접두부가 있어도 카운트는 전체 입력을 센다.
- 한계: 카운트는 추정치이며 실제와 약간 다를 수 있으므로 한도 경계에는 안전 여유를 둔다(예: 한도의 90%).

## 그림으로 보기
```mermaid
flowchart LR
  R["요청"] --> C["count_tokens"]
  C --> D{"입력 길이"}
  D -->|"짧음·단순"| S["소형 모델 + low effort"]
  D -->|"중간"| M["중형 모델"]
  D -->|"한도 근접"| L["요약·분할 또는 대형 컨텍스트"]
  D -->|"한도 초과"| X["거부·분할 안내"]
```
```mermaid
flowchart TD
  A["길이만 보는 라우팅"] --> A1["난이도를 모름"]
  B["길이 + 난이도 신호"] --> B1["더 정확한 모델 선택"]
```

## 예시
```python
n = client.messages.count_tokens(model=M_MID, messages=msgs).input_tokens
model = M_SMALL if n < 4_000 and is_simple(msgs) else M_MID if n < 100_000 else None
```
- 계약서 요약 서비스: 입력 길이로 단일 호출 가능 여부를 판단하고, 초과하면 장별로 나눠 요약 후 합친다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 토큰 기반 라우팅 | 입력 길이로 모델·설정 선택 |
| 난이도 라우팅 | 문제 난이도 신호로 선택 |
| [카운팅 제한](#count-tokens-limits) | 사전 카운트가 안 되는 입력 |
| [작업 예산](#task-budgets) | 실행 중 루프 토큰 상한 조언 |

## 더 읽을거리
- [Token counting (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/token-counting) — 사용 목적과 한도.
- [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows) — 컨텍스트 한도 관리.
