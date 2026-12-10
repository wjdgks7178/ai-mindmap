# Dremel 논문

> Google의 Dremel(Melnik 등, Communications of the ACM 54권, 2011)은 **중첩 레코드를 열 단위로 저장하는 방식과 다단계 실행 트리**로 조 단위 행을 초 단위에 집계한 시스템이다.

## 쉽게 말하면
큰 책 더미에서 특정 항목만 훑을 때, 책을 한 장씩 펼치지 않고 같은 항목만 모아 둔 색인 카드 상자를 여러 사람이 나눠 훑는 방식이다.

## 자세히
(Google Research 논문 페이지 직접 확인.)
- 저자: Sergey Melnik, Andrey Gubarev, Jing Jing Long, Geoffrey Romer, Shiva Shivakumar, Matt Tolton, Theodore Vassilakis.
- 기여: ① **다단계 실행 트리 + 열 지향 레이아웃**으로 조 행 규모 테이블에 대한 집계 질의를 초 단위로 ② **중첩 레코드의 새 열 저장 표현**(→ 반복·정의 수준) ③ MapReduce를 보완하는 방식.
- 규모: 수천 CPU, 페타바이트, 구글 내 수천 명 사용자.
- 이 저장 표현이 Parquet 등 오픈 포맷의 중첩 인코딩 근거이고 BigQuery의 뿌리로 알려져 있다(페이지에서 직접 확인하지 못한 일반 지식).

## 그림으로 보기
```mermaid
flowchart TD
  Q["질의"] --> R["루트 서버"]
  R --> I["중간 서버들"]
  I --> L["리프: 열 단위 스캔"]
```

## 예시
`SELECT country, COUNT(*) FROM logs GROUP BY 1`을 열 단위 저장으로 필요한 열만 읽어 처리.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Dremel | 중첩 열 저장 + 실행 트리 |
| MapReduce | 배치 처리 모델 |

## 더 읽을거리
- [Dremel (Google Research)](https://research.google/pubs/dremel-interactive-analysis-of-web-scale-datasets/) — 직접 읽음.
