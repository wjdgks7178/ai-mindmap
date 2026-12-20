# LexRank

> 문장들을 그래프의 점, 문장 간 코사인 유사도를 간선으로 보고 **고유벡터 중심성**(eigenvector centrality)으로 문장의 중요도를 계산해 다문서 요약에 쓰는 비지도 방법(Erkan & Radev, 2004).

## 쉽게 말하면
같은 사건을 다룬 기사 여러 개에서, 다른 많은 문장과 내용이 겹치는 문장은 사건의 핵심일 가능성이 높다. 거기에 "중요한 문장과 겹치는 문장은 더 중요하다"는 재귀적 규칙을 더한 것이 LexRank다. 사회관계에서 "영향력 있는 사람과 친한 사람이 영향력 있다"는 "prestige" 개념과 같다.

## 자세히
(LexRank: Graph-based Lexical Centrality as Salience in Text Summarization, JAIR 2004, arXiv 1109.2128 기준)
- **배경**: 기존 방법은 문서 묶음의 **중심(centroid)** — tf-idf가 임계값을 넘는 단어들의 가상 문장 — 에 가까운 문장을 중심 문장으로 본다(MEAD의 centroid 기반 요약).
- **그래프 표현**: 문서 묶음을 그래프로 보고 꼭짓점이 문장, 간선 가중치가 **idf 수정 코사인** 유사도다.
- **세 가지 변형**: ① **차수 중심성**(임계값 이상 간선 수) ② **임계값을 둔 LexRank**(이진 간선 + 고유벡터 중심성) ③ **연속 LexRank**(코사인 값을 가중치로 그대로 사용). PageRank와 유사한 확률적 방식이다.
- **성능**(논문 주장): DUC 2004 평가의 여러 과제에서 LexRank 기반 시스템이 1위. 2003·2004 데이터를 포함한 분석에서 차수 기반 방법(LexRank 포함)이 centroid 기반 방법과 대부분의 다른 DUC 참가 시스템보다 낫고, 그중 **임계값 LexRank가 연속 LexRank를 포함한 다른 차수 기반 기법보다 가장 좋았다**고 한다. 문서 군집이 완벽하지 않아도(잡음이 있어도) 견고했다.
- **TextRank와의 관계**: 아이디어가 가까운 시기에 나왔고 유사하지만 LexRank는 다문서·tf-idf 코사인에 초점을 둔다([TextRank](#textrank)).
- **한계**(해석): 중요도만 계산하므로 중복을 줄이려면 [MMR](#multi-document-redundancy)류의 재순위가 필요하다.

## 그림으로 보기
```mermaid
flowchart LR
    D["여러 문서의 문장"] --> C["idf 수정 코사인 유사도 행렬"]
    C --> T["임계값 이상 간선만 남김"]
    T --> E["고유벡터 중심성 (PageRank식 반복)"]
    E --> S["상위 문장 = 요약"]
```
```mermaid
flowchart TD
    A["Centroid: 중심 단어 가상문장과의 거리"] -.->|"대비"| B["LexRank: 문장끼리의 연결로 중요도"]
```

## 예시
```python
# 개념 코드
import numpy as np
S = cosine_sim_matrix              # 문장×문장
A = (S > 0.1).astype(float)        # 임계값(예시 값은 데이터에 맞게)
A = A / A.sum(axis=1, keepdims=True)
r = np.ones(len(A)) / len(A)
for _ in range(50): r = A.T @ r    # 반복해 중심성 계산
```
같은 사건 기사 8건에서 상위 문장 3개를 뽑되, 이미 뽑은 문장과 유사도가 높은 문장은 건너뛰는 단계를 더한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| LexRank | tf-idf 코사인 그래프, 다문서 |
| [TextRank](#textrank) | 단일 문서 중심, 단어 겹침 유사도 |
| Centroid 요약 | 문서 중심 벡터와의 거리 |
| PageRank | 웹 링크의 중요도, LexRank·TextRank의 원형 |

## 더 읽을거리
- [LexRank (arXiv 1109.2128)](https://arxiv.org/abs/1109.2128) — 세 가지 중심성 변형과 DUC 평가.
