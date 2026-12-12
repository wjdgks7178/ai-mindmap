# discount_overlaps

> `discount_overlaps`는 Elasticsearch BM25 유사도 옵션으로, **같은 위치에 겹쳐 색인된 토큰(동의어 등)을 문서 길이 계산에서 제외**한다. 기본값은 `true`다.

## 쉽게 말하면
책 쪽수를 셀 때 같은 쪽에 붙인 "포스트잇 주석"까지 별도 쪽으로 세면 책이 불필요하게 두꺼워 보인다. 포스트잇은 쪽수에 넣지 않는 것이 이 옵션이다.

## 자세히
(Elastic 공식 similarity 문서 직접 읽음, 2026-12-12.)
- **정의**: 위치 증가분(position increment)이 0인 토큰 — 같은 위치에 겹쳐 들어간 토큰 — 을 **norm(길이 정규화 값) 계산에서 무시**한다. 기본 `true`.
- **왜 필요(일반 설명)**: 동의어 필터가 "자동차"에 "차량"을 같은 위치에 추가하면 토큰 수가 늘어, 길이 보정 항(`|D|/avgdl`)이 커져 문서가 불리해질 수 있다. 옵션이 켜져 있으면 그런 인위적 증가를 막는다.
- `false`로 두면 겹친 토큰도 길이에 포함된다. 동의어를 많이 쓰는 필드에서는 기본값을 유지하는 편이 안전하다(일반 의견).
- 설정 위치는 [필드별 유사도](#similarity-per-field)의 유사도 정의 안이다. 길이 보정 세기는 [b 파라미터](#bm25-grid-search)가 정한다.

## 그림으로 보기
```mermaid
flowchart LR
  T["자동차 + 차량(겹침)"] --> O{"discount_overlaps"}
  O -->|true| L1["길이 1로 계산"]
  O -->|false| L2["길이 2로 계산"]
```
```mermaid
flowchart TD
  A["동의어 필터"] --> B["position increment 0 토큰"]
  B --> C["norm 계산에서 제외(true)"]
  C --> D["공정한 길이 보정"]
```

## 예시
동의어 사전이 풍부한 제품명 필드에서, 옵션이 꺼져 있으면 동의어가 많은 문서가 길게 계산돼 점수가 낮아진다. 기본값 true면 이런 편향이 없다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| discount_overlaps | 겹친 토큰을 길이 계산에서 제외 |
| b | 길이 보정을 얼마나 강하게 적용할지 |
| 동의어 필터 | 겹친 토큰을 만들어 내는 쪽 |

## 더 읽을거리
- [Elasticsearch similarity 설정](https://www.elastic.co/guide/en/elasticsearch/reference/current/index-modules-similarity.html) — 옵션 정의와 기본값, 직접 읽음.
