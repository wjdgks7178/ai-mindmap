# 맨해튼 vs 유클리드 거리

> **유클리드(L2)** 는 두 점을 잇는 직선 길이, **맨해튼(L1)** 은 격자 도로를 따라 가로·세로로만 이동한 길이다. 같은 두 점이라도 L1 ≥ L2.

## 쉽게 말하면
건물 사이를 새처럼 날아가면 직선(L2), 맨해튼 거리처럼 블록을 따라 걸으면 가로+세로(L1)다. (0,0)에서 (3,4)까지 새는 5, 택시는 7을 간다.

## 자세히
(Wikipedia "Taxicab geometry", 2026-12-16 확인.)
- L1: d(p,q) = Σ|pᵢ − qᵢ|. L2: √Σ(pᵢ − qᵢ)². 예(직접 계산): (0,0)–(3,4)에서 L1 = 7, L2 = 5.
- L1은 격자 이동 거리라 직선인 L2보다 **짧아질 수 없다**.
- L1 노름은 압축 센싱 등에서 **희소(sparse) 해**를 유도하는 정규화(ℓ1)에 쓰인다.
- 벡터 검색: pgvector는 L2(`<->`), L1(`<+>`)을 모두 제공하고([연산자 목록](#vector-distance-operators-list)), L1 인덱스(`vector_l1_ops`)는 README상 HNSW다.
- 선택 팁(일반 경험칙, 보장은 아님): 임베딩 모델이 어떤 거리로 학습/권장되는지 모델 문서를 먼저 따른다. 대부분의 텍스트 임베딩은 코사인 또는 내적을 권장한다.
- 이상치: L2는 한 차원의 큰 차이가 제곱으로 커져 영향이 크고, L1은 상대적으로 덜 민감하다(일반 성질).

## 그림으로 보기
```mermaid
flowchart LR
  A["점 A (0,0)"] -->|"L2 직선 5"| B["점 B (3,4)"]
  A -->|"L1 가로3 + 세로4 = 7"| B
```

## 예시
```sql
SELECT id FROM items ORDER BY embedding <+> '[1,2,3]' LIMIT 5; -- L1
SELECT id FROM items ORDER BY embedding <-> '[1,2,3]' LIMIT 5; -- L2
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| L1 맨해튼 | 절댓값 합 |
| L2 유클리드 | 제곱합의 제곱근 |
| 코사인 | 방향만, 길이 무시 |

## 더 읽을거리
- [Taxicab geometry (Wikipedia)](https://en.wikipedia.org/wiki/Taxicab_geometry) — L1 정의와 3-4-5 비교.
- [pgvector README](https://github.com/pgvector/pgvector) — `<+>` 연산자.
