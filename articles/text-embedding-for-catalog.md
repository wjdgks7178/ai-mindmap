# 카탈로그 텍스트 임베딩

> 상품·영화·기사의 제목과 설명문을 의미를 담은 숫자 벡터로 바꾸어 "비슷한 항목"을 찾거나 추천 모델의 입력으로 쓰는 실무 방법.

## 쉽게 말하면
상품 설명이 "가벼운 방수 등산화"와 "비 오는 날 신는 트레킹 신발"이라면 사람은 같은 물건이라는 걸 안다. TF-IDF는 겹치는 단어가 없어 모른다. 텍스트 임베딩은 의미가 가까운 문장을 가까운 점에 놓아 이 둘을 이웃으로 만든다.

## 자세히
(Sentence Transformers 공식 문서 기준)
- 절차: 모델 로드(예: `sentence-transformers/all-MiniLM-L6-v2`) → `model.encode()`로 문장 목록을 임베딩 → `model.similarity()`로 모든 쌍의 점수 행렬을 얻는다. 문장 3개 두 목록이면 3×3 행렬이며 i행은 첫 목록 i번째 문장과 둘째 목록 전체의 점수다.
- 기본 유사도는 **코사인**이고 내적·음의 유클리드·음의 맨해튼으로 바꿀 수 있다(`model.similarity_fn_name`).
- 카탈로그 실무 순서(해석):
  1. 제목+설명(+핵심 속성)을 한 문자열로 합친다. 너무 길면 모델의 최대 입력 길이에서 잘리니 요약·분할한다.
  2. 전체 항목을 일괄 인코딩해 벡터 색인(ANN)에 저장.
  3. 항목 A의 이웃 k개 = "비슷한 상품", 사용자 이력 임베딩의 평균 = 사용자 벡터로 쓸 수 있다.
  4. 새 항목은 평점이 없어도 설명만으로 벡터가 생겨 **콜드 스타트**를 완화한다([희소성](#data-sparsity-recsys)).
- 주의: 모델을 바꾸면 이전 벡터와 호환되지 않으므로 전체를 다시 계산해야 한다([임베딩 모델 불일치](#embedding-model-mismatch)). 한국어 상품명이면 다국어 모델을 고른다(해석).
- TF-IDF 대비: 동의어·의미를 잡지만 계산·저장 비용이 크고 해석이 어렵다.

## 그림으로 보기
```mermaid
flowchart LR
    T["제목+설명"] --> E["텍스트 임베딩 모델"]
    E --> V["항목 벡터"]
    V --> I["벡터 색인"]
    I --> N["비슷한 항목 추천"]
```
```mermaid
flowchart TD
    H["사용자 본 항목 벡터들"] --> A["평균"]
    A --> U["사용자 벡터"]
    U --> S["코사인으로 후보 검색"]
```

## 예시
```python
from sentence_transformers import SentenceTransformer
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
emb = model.encode(["가벼운 방수 등산화", "비 오는 날 신는 트레킹 신발"])
print(model.similarity(emb, emb))
```
(위 한국어 예는 영어 위주 모델이라 품질이 낮을 수 있어 다국어 모델을 권한다 — 해석.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [TF-IDF](#text-feature-tfidf-recsys) | 단어 겹침 기반, 의미 모름 |
| 텍스트 임베딩 | 의미 기반 밀집 벡터 |
| [멀티모달 임베딩](#multimodal-item-embedding) | 이미지까지 한 공간 |

## 더 읽을거리
- [Sentence Transformers: Semantic Textual Similarity](https://sbert.net/docs/sentence_transformer/usage/semantic_textual_similarity.html) — encode와 similarity 사용법.
