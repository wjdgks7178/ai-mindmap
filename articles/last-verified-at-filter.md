# last_verified_at 필터

> 각 청크에 **마지막으로 원본과 대조해 확인한 시각(`last_verified_at`)**을 저장해 두고, 검색할 때 그 시각이 설정한 기간보다 오래된 청크를 **결과에서 제외**하는 방식이다. 수집 파이프라인이 고장 나도 낡은 내용이 서비스되지 않게 한다.

## 쉽게 말하면
편의점 도시락에는 유통기한이 적혀 있고, 점원은 기한이 지난 도시락을 진열대에서 뺀다. 도시락이 상했는지 일일이 열어 볼 필요 없이 **"마지막으로 확인한 날짜"만 보고** 걸러낸다. 청크에도 같은 날짜표를 붙인다.

## 자세히
(tianpan.co 블로그 「Retrieval Cascade Failure」(2026-05-09)를 직접 읽음. 개인 블로그의 실무 제안이며 수치는 예시다.)
- **저장 필드(글)**: 각 청크에 `ingested_at`(색인한 시각)과 `last_verified_at`(원본과 마지막으로 대조한 시각)을 둔다.
- **검색 시 필터(글)**: `last_verified_at`이 **설정 가능한 임계보다 오래된** 청크는 결과에서 뺀다. 수집 파이프라인이 망가져도 낡은 콘텐츠를 계속 내보내는 대신 **서서히 성능이 낮아지는(graceful degradation)** 방식이 된다.
- **재검증 작업(글)**: 백그라운드 작업이 **가장 자주 검색되는 청크**를 다시 검증해 `last_verified_at`을 갱신한다. 인기 청크가 임계 때문에 갑자기 사라지는 일을 막는다.
- **임계는 문서 유형별로(글)**: "전역이 아니라 **문서 유형별**"로 정하라고 한다. 오래도록 유효한 콘텐츠(예: 법령 원문)에 전역 임계를 걸면 어느 날 갑자기 한꺼번에 빠지는 **절벽**이 생기기 때문이다. 반대로 가격표·재고 같은 빨리 변하는 문서는 짧게.
- **신선도 가중 점수의 주의(글)**: 코사인 유사도에 신선도 계수를 곱하는 감쇠 가중은 잘못하면 "영구적인 최신 편향"을 만들어 **처음부터 정확한 오래된 문서**보다 최근 편집된 문서가 항상 위에 오른다. 고정 질의 세트로 오프라인 평가를 한 뒤에만 도입하라고 권한다.
- **필터와 확인의 차이(해석)**: 필터는 **조회 없이** 메타데이터만 보므로 싸다. 대신 원본에서 방금 지워진 문서는 `last_verified_at`이 최근이면 못 걸러내므로 [검색 시점 원본 확인](#retrieval-time-source-verification)과 병행한다.
- **구현 팁(일반 원칙)**: 벡터 DB의 **페이로드 필터**(날짜 범위 조건)를 쓰고, 임계를 설정으로 빼서 문서 유형별로 다르게 적용한다.

## 그림으로 보기
```mermaid
flowchart LR
  Q["질의"] --> S["벡터 검색 + 필터<br/>last_verified_at ≥ 임계"]
  S --> R["신선한 청크만 반환"]
  B["백그라운드 재검증<br/>자주 검색되는 청크"] --> U["last_verified_at 갱신"]
  U --> S
```
```mermaid
flowchart TD
  T["임계 설정"] --> G["전역 하나"]
  T --> P["문서 유형별"]
  G --> C["절벽: 장수 콘텐츠가 한꺼번에 사라짐"]
  P --> OK["유형에 맞는 만료"]
```

## 예시
```python
from datetime import datetime, timedelta, timezone
cutoff = datetime.now(timezone.utc) - timedelta(days=30)   # 가격표는 짧게, 법령은 길게
hits = client.query_points("docs", query=vec, limit=10,
    query_filter=Filter(must=[FieldCondition(key="last_verified_at", range=DatetimeRange(gte=cutoff))]))
```
- 업무 장면: 동기화 작업이 3일째 실패 중일 때도, 임계가 지난 가격표 청크만 검색에서 빠져 잘못된 가격 안내를 막는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| last_verified_at 필터 | 확인 시각이 오래된 청크를 제외(조회 불필요) |
| [검색 시점 원본 확인](#retrieval-time-source-verification) | 응답 직전 원본에 실제 조회 |
| 신선도 가중 점수 | 점수에 신선도를 곱함(최신 편향 위험) |
| [유령 임베딩 감사](#ghost-embedding-audit) | 사후 표본 점검 |

## 더 읽을거리
- [Retrieval Cascade Failure (tianpan.co, 2026-05-09)](https://tianpan.co/blog/2026/05/09/retrieval-cascade-failure-document-deletion-rag) — `last_verified_at`, 유형별 임계, 최신 편향 주의(직접 읽음, 개인 블로그).
