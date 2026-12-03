# 검색 시점 원본 확인

> 검색 결과 청크를 **언어 모델에 넘기기 직전에, 그 청크가 속한 문서가 원본 시스템에 아직 있는지 확인**하는 방어 장치다. 색인에 유령이 남아 있어도 답변에는 들어가지 않게 막는다.

## 쉽게 말하면
도서관 사서가 서가 목록 카드를 보고 "이 책 있어요"라고 해도, 손님에게 건네기 전에 **실제 서가에 그 책이 꽂혀 있는지** 한 번 더 확인하는 것과 같다. 카드(색인)와 서가(원본)가 어긋나도 손님은 헛걸음하지 않는다.

## 자세히
(tianpan.co 블로그 「Retrieval Cascade Failure」(2026-05-09)를 직접 읽음. 개인 블로그의 실무 제안이다.)
- **방식(글)**: 검색된 각 청크는 문서 ID를 가지고 있고, 상위 k개가 모델에 들어가기 전에 **원본 시스템(진실의 원천)**에 그 문서가 존재하는지 확인한다. 글은 이것을 "existence check against source of truth"라고 부른다.
- **비용(글)**: 청크마다 조회가 한 번 늘어난다. 글은 작은 코퍼스라면 **메모리에 둘 수 있는 "신선도 표(freshness table)"**를 제안한다. 문서 ID별로 존재 여부를 미리 가지고 있다가 조회 비용을 줄이는 아이디어다.
- **확인할 수 있는 것(일반 원칙)**: 존재 여부 외에 **내용 해시**(문서가 바뀌었나), **접근 권한**(이 사용자가 볼 수 있나), **상태**(게시·폐기)도 같이 확인하면 더 안전하다. 이 확장은 글에 명시된 것이 아니라 일반 설계다.
- **실패 시 처리(일반)**: 원본에 없으면 그 청크를 결과에서 빼고 다음 순위 청크로 채운다. 원본 시스템이 응답하지 않을 때는 **실패를 열어 둘지(그냥 통과) 닫을지(제외)** 정책이 필요하다. 보수적 서비스라면 제외가 안전하다.
- **한계**: 이 장치는 **증상**을 막을 뿐 색인의 유령 자체를 지우지는 않는다. 삭제 전파와 [유령 임베딩 감사](#ghost-embedding-audit)를 함께 해야 한다. 검증 시점과 응답 시점 사이의 작은 틈([불일치 창](#inconsistency-window))은 남는다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant U as 사용자 질의
  participant V as 벡터 검색
  participant S as 원본 시스템
  participant L as 언어 모델
  U->>V: 질의
  V-->>U: 상위 k 청크(문서 ID 포함)
  U->>S: 문서 ID 존재 확인
  S-->>U: 있음/없음
  U->>L: 있는 청크만 전달
```
```mermaid
flowchart TD
  C["청크"] --> E{"문서가 원본에 있나?"}
  E -->|"없음"| X["제외하고 다음 청크로 채움"]
  E -->|"있음"| H{"해시·권한도 OK?"}
  H -->|"예"| P["모델에 전달"]
  H -->|"아니오"| X
```

## 예시
```python
def verified(chunks):
    ids = {c.payload["doc_id"] for c in chunks}
    alive = source_db.exists(ids)          # 한 번의 배치 조회
    return [c for c in chunks if c.payload["doc_id"] in alive]
```
- 업무 장면: 폐기된 규정의 청크가 색인에 남아도 응답 직전에 원본 DB에서 걸러져 답변에는 나오지 않는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 검색 시점 원본 확인 | 응답 직전 방어 |
| [유령 임베딩 감사](#ghost-embedding-audit) | 사후 점검 |
| [last_verified_at 필터](#last-verified-at-filter) | 마지막 검증 시각으로 오래된 청크 제외 |
| [사이드카 청크 매핑](#sidecar-chunk-mapping) | 삭제 때 청크를 정확히 지우는 설계 |

## 더 읽을거리
- [Retrieval Cascade Failure (tianpan.co, 2026-05-09)](https://tianpan.co/blog/2026/05/09/retrieval-cascade-failure-document-deletion-rag) — 원본 존재 확인, 신선도 표(직접 읽음, 개인 블로그).
