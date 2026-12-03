# RAG 스냅샷 격리

> 하나의 질문에 답하는 동안 **모델이 보는 문서 모음을 같은 시점(리비전)으로 고정**하는 설계다. 청크에 버전을 두고 "어느 리비전을 근거로 답했는지" 인용하게 한다. 데이터베이스의 **스냅샷 격리(MVCC)** 개념에서 빌려 온 발상이다.

## 쉽게 말하면
시험 중에 교과서 페이지가 계속 바뀐다면 학생은 앞쪽은 옛 판, 뒤쪽은 새 판을 읽게 된다. 시험이 시작될 때 교과서를 **그 순간의 판으로 고정**해 나눠 주면 문제 풀이 중에 내용이 달라지지 않는다. 답안에 "몇 판 몇 쪽"을 적으면 나중에 검토도 쉽다.

## 자세히
(PostgreSQL 공식 문서의 MVCC 소개와 트랜잭션 격리 수준 페이지를 직접 읽었다. RAG에의 적용은 글쓴이의 설계이며 읽은 자료가 RAG를 다루지는 않는다.)
- **DB의 원리(PostgreSQL 문서)**: 데이터 일관성은 **다중 버전 모델(MVCC)**로 유지한다. "각 SQL 문은 **얼마 전의 상태(데이터베이스 버전)의 스냅샷**을 본다. 기반 데이터의 현재 상태와 무관하게." 스냅샷은 문이 시작되는 시점에 고정된 일관된 뷰라서 동시 변경이 끼어들지 않으며, **읽기가 쓰기를 막지 않고 쓰기가 읽기를 막지 않는다**는 것이 락 방식 대비 장점이다.
- **Repeatable Read(같은 문서)**: 이 수준의 쿼리는 "트랜잭션에서 **첫 번째 비트랜잭션 제어 문이 시작된 시점**의 스냅샷"을 본다. 같은 트랜잭션 안의 연속된 SELECT는 **같은 데이터**를 본다(그 사이에 다른 트랜잭션이 커밋해도 안 보임). Read Committed는 문마다 새 스냅샷을 받는다. 업데이트가 충돌하면 `could not serialize access due to concurrent update` 오류로 **롤백**되며 응용은 **트랜잭션 전체를 재시도**해야 한다. 읽기 전용 트랜잭션은 직렬화 충돌이 없다.
- **RAG에 옮기면(해석)**: 답변 하나를 만드는 동안 검색(여러 번 호출될 수 있음), 재랭킹, 인용 확인이 서로 다른 시점의 색인을 보면 **일관되지 않은 근거**(한 청크는 옛 버전, 다른 청크는 새 버전)가 섞인다. 그래서 요청 시작 때 **색인 리비전 번호**를 잡고 그 리비전 이하의 청크만 쓰며, 답변에 "문서 X의 리비전 N"을 붙여 인용한다.
- **구현 요소(제안)**: ① 청크마다 `doc_id`, `revision`(또는 `valid_from`/`valid_to`) ② 요청 시작 시 `snapshot_rev` 고정 ③ 검색 필터에 `valid_from ≤ snapshot_rev < valid_to` ④ 새 리비전은 옛 청크를 즉시 지우지 않고 `valid_to`만 표시(논리 삭제) ⑤ 요청이 끝나고 보존 기간이 지나면 컴팩션([벡터 DB 컴팩션](#vector-db-compaction)). 이는 MVCC가 옛 버전을 보관했다 정리하는 방식과 같다.
- **얻는 것과 비용**: 한 답 안의 일관성과 **재현성**(나중에 같은 리비전으로 다시 검색해 답을 재현), 감사 용이성. 대신 옛 버전을 보관하느라 **저장 공간과 색인 크기**가 늘고, 삭제 요청([삭제권](#right-to-erasure-vectors))과 충돌하므로 보존 기간을 짧게 해야 한다.
- **한계**: 스냅샷은 **요청 안의 일관성**이지 **최신성**을 보장하지 않는다(요청 시작 후 바뀐 내용은 안 보임). 최신이 중요하면 [인용 전 재검증](#revalidate-before-cite)을 함께 쓴다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant U as 질문
  participant S as 색인(리비전 관리)
  participant W as 원본 변경
  U->>S: 요청 시작 → snapshot_rev = 41 고정
  W->>S: 문서 X 개정(리비전 42)
  U->>S: 검색·재랭킹(리비전 ≤ 41만)
  S-->>U: 일관된 근거
  U->>U: 답변 + "문서 X 리비전 41" 인용
```
```mermaid
flowchart LR
  C1["청크 A r40 (valid_to=42)"] --> F["필터: valid_from ≤ 41 < valid_to"]
  C2["청크 A r42 (valid_from=42)"] -.->|"제외"| F
  F --> R["요청 내 일관된 청크 집합"]
```

## 예시
```python
snapshot_rev = index.current_revision()          # 요청 시작에 고정
hits = search(query, filter=And(
    Gte("valid_from", 0) <= snapshot_rev,         # 개념 코드
    Lt("valid_to", None) > snapshot_rev))
answer = generate(hits)
cite = [(h.doc_id, h.revision) for h in hits]     # 리비전과 함께 인용
```
- 업무 장면: 약관 개정 중에 상담 챗봇이 한 답변 안에서 개정 전·후 조항을 섞어 말하지 않도록, 답변마다 약관 리비전을 고정하고 인용한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| RAG 스냅샷 격리 | 요청 중 보는 리비전을 고정 |
| Read Committed | 문마다 새 스냅샷(중간 변경이 보임) |
| [인용 전 재검증](#revalidate-before-cite) | 응답 직전 최신 상태 확인 |
| [Read-your-writes](#read-your-writes) | 내 쓰기가 내 읽기에 보이는 보장 |

## 더 읽을거리
- [Introduction to MVCC (PostgreSQL 문서)](https://www.postgresql.org/docs/current/mvcc-intro.html) — 스냅샷·읽기/쓰기 비차단(직접 읽음).
- [Transaction Isolation (PostgreSQL 문서)](https://www.postgresql.org/docs/current/transaction-iso.html) — Repeatable Read와 재시도(직접 읽음).
