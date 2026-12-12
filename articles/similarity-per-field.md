# 필드별 유사도 설정

> Elasticsearch에서는 **BM25 유사도를 index 설정에 이름을 붙여 정의하고, 필드(제목·본문 등)마다 다른 유사도를 지정**할 수 있다. 제목과 본문의 길이 특성이 다르기 때문에 쓴다.

## 쉽게 말하면
국어·수학 시험을 같은 채점 기준으로 매기면 불공평하다. 짧은 제목에는 "길이 감점이 약한 기준", 긴 본문에는 "길이 감점이 센 기준"처럼 **과목(필드)별로 채점표를 따로** 두는 것이다.

## 자세히
(Elastic 공식 "similarity" 문서 직접 읽음, 2026-12-12.)
- **정의**: `settings.index.similarity.<이름>` 에 `type: BM25`, `k1`, `b`, `discount_overlaps`를 지정한다. 기본값은 **k1=1.2, b=0.75, discount_overlaps=true**이고, BM25가 기본 유사도다.
- **적용**: 매핑에서 필드에 `"similarity": "<이름>"`을 붙인다. 유사도는 `text`·`keyword` 필드에만 적용되며, 커스텀 유사도는 문서가 "전문가용 기능"으로 분류한다.
- **기본 유사도 변경**: 색인을 닫고(`_close`) 설정을 바꾼 뒤 다시 연다(`_open`). 문서는 필드별 변경 후 재색인이 필요한지 말하지 않으므로 운영 전 확인한다.
- **실무 감각(일반)**: 제목은 짧아 b를 낮추거나 k1을 낮춰 반복 단어의 영향을 줄이고, 본문은 기본값에서 시작해 [격자 탐색](#bm25-grid-search)으로 조정한다. 필드를 섞어 검색하는 방식은 `multi_match`의 필드 가중치(boost)가 별도로 있다.

## 그림으로 보기
```mermaid
flowchart TD
  S["index 설정: 유사도 이름 정의<br/>k1, b, discount_overlaps"] --> M["매핑: 필드에 이름 지정"]
  M --> T["title 필드"]
  M --> B["body 필드"]
  T --> Q["질의 시 필드별 BM25 점수"]
  B --> Q
```
```mermaid
flowchart LR
  A["짧은 제목: b 낮게"] --> C["길이 보정 약화"]
  D["긴 본문: b 기본 0.75"] --> E["길이 보정 보통"]
```

## 예시
```json
PUT /docs
{"settings":{"index":{"similarity":{"title_sim":{"type":"BM25","k1":0.9,"b":0.3}}}},
 "mappings":{"properties":{"title":{"type":"text","similarity":"title_sim"},"body":{"type":"text"}}}}
```
body는 기본 BM25, title만 별도 설정.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 필드별 유사도 | 필드마다 BM25 파라미터 다르게 |
| boost(가중치) | 점수에 곱하는 배수, 파라미터 자체는 안 바뀜 |
| [discount_overlaps](#discount-overlaps) | 유사도 정의 안의 옵션 하나 |

## 더 읽을거리
- [Elasticsearch similarity 설정](https://www.elastic.co/guide/en/elasticsearch/reference/current/index-modules-similarity.html) — 정의·적용 예와 기본값, 직접 읽음.
