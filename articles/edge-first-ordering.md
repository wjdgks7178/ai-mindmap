# 양 끝부터 채우기

> 검색된 문서를 점수순으로 줄 세운 뒤, **가장 관련 높은 것을 프롬프트의 앞과 끝**에, 덜 중요한 것을 가운데에 놓는 재배치 방식.

## 쉽게 말하면
발표 순서에서 청중이 가장 잘 기억하는 건 처음과 마지막이다. 중요한 안건을 그 두 자리에 배치하고 덜 중요한 안건은 가운데에 묻는다. 모델도 긴 입력의 가운데는 약하게 쓴다는 연구(Lost in the Middle)에 맞춘 처방이다.

## 자세히
- 배경: Liu 외(arXiv 2307.03172)는 관련 정보가 입력 **처음이나 끝**에 있을 때 성능이 높고 **중간**에서 크게 떨어진다고 보고했다.
- 구현 예: LlamaIndex의 `LongContextReorder` 후처리기는 검색된 노드를 "중요한 노드가 중간에 안 놓이도록" 재배치하며, 큰 top-k를 쓸 때 유용하다고 문서에 적혀 있다(문서 확인. 정확한 알고리즘은 문서에 없음).
- 단순 구현(제안): 점수순 [1,2,3,4,5,6] → 앞에서부터 번갈아 양 끝에 채워 [1,3,5,6,4,2] — 1·2위가 양 끝, 최하위가 중앙.
- 한계: 모델·길이에 따라 위치 효과 크기가 다르다. 긴 입력 자체가 성능을 낮추므로 재배치보다 [상위 k 축소](#top-k-reduction)가 더 확실할 수 있다. 내 데이터로 [위치 실험](#context-position-experiment)에서 확인한 뒤 적용.

## 그림으로 보기
```mermaid
flowchart LR
  S["점수순 1~6"] --> R["재배치"]
  R --> O["1 3 5 6 4 2<br/>양 끝에 상위 문서"]
```
```mermaid
flowchart TD
  F["앞: 1위"] --> M["가운데: 하위 문서"] --> L["끝: 2위"]
```

## 예시
- 사내 RAG: 검색 결과 10개를 위 규칙으로 재배치해 프롬프트에 삽입, 재배치 전후 정답률 비교.
- 코드 예: `LongContextReorder().postprocess_nodes(nodes)`.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 양 끝부터 채우기 | 같은 문서 수, 순서만 바꿈 |
| [상위 k 축소](#top-k-reduction) | 문서 수를 줄임 |
| [질의는 끝에](#queries-at-end) | 질문 위치 |
| 리랭킹 | 관련도 점수를 다시 매김. 재배치는 점수를 배치로 바꿈 |

## 더 읽을거리
- [Lost in the Middle](https://arxiv.org/abs/2307.03172) — 위치 효과 논문.
- [LlamaIndex node postprocessors](https://developers.llamaindex.ai/python/framework/module_guides/querying/node_postprocessors/node_postprocessors/) — LongContextReorder 설명.
