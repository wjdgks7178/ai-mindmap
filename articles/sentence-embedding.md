# 문장 임베딩

> 문장(또는 문단) 전체를 하나의 고정 길이 벡터로 바꾼 것. 두 문장의 뜻이 가까우면 벡터도 가까워서 의미 검색·중복 찾기·군집화에 쓴다.

## 쉽게 말하면
도서관의 모든 책에 "내용 좌표"를 매겨 두면, 질문의 좌표와 가까운 책을 바로 찾을 수 있다. 문장 임베딩은 문장에 이런 좌표(수백~수천 개의 숫자)를 매기는 일이다.

## 자세히
- **단어 vs 문장**: [단어 임베딩](#word-embeddings-nlp)은 단어마다 벡터이고, 문장 임베딩은 문장 전체가 벡터 하나다. 같은 단어도 문맥이 다르면 다른 문장 벡터로 이어진다([문맥 임베딩](#contextual-vs-static-embedding)).
- **왜 SBERT인가**(Reimers & Gurevych, arXiv 1908.10084): BERT를 그대로 쓰면 두 문장을 **함께** 입력해야 해서(교차 인코더) 1만 문장에서 가장 비슷한 쌍을 찾으려면 약 5천만 번의 추론, 약 65시간이 걸린다. SBERT는 샴·트리플렛 네트워크 구조로 **문장별 임베딩**을 만들고 코사인 유사도로 비교해 이 검색을 약 **5초**로 줄이면서 BERT의 정확도를 유지한다고 보고한다.
- **사용(sentence-transformers 퀵스타트)**: `SentenceTransformer("모델명")`로 로드해 `encode_query`·`encode_document`로 임베딩을 만들고 `model.similarity(...)`로 점수를 계산한다. 문서의 예에서 모델 `Qwen/Qwen3-Embedding-0.6B`는 1024차원 벡터를 출력하고, "붉은 행성은?" 질의에서 화성 문서가 0.6115, 목성 문서가 0.4360으로 정렬됐다(해당 문서의 예시 수치). 이미지·텍스트를 같은 공간에 넣는 멀티모달 모델 예(768차원)도 소개한다.
- **용도**: 의미 기반 검색, 중복·유사 문서 탐지, 군집화, [RAG](#knowledge-retrieval)의 검색 단계(해석).
- **유의**: 임베딩 모델은 학습 도메인·언어에 따라 품질이 크게 다르므로 내 데이터로 검색 정확도를 시험해 고른다. 모델 이름과 지원 기능은 자주 바뀐다(2026-12-20 열람 기준).

## 그림으로 보기
```mermaid
flowchart LR
    Q["질의 문장"] --> E1["임베딩 모델"] --> V1["벡터"]
    D["문서 문장들"] --> E2["임베딩 모델"] --> V2["벡터들 (미리 계산)"]
    V1 --> S["코사인 유사도로 순위"]
    V2 --> S
```
```mermaid
flowchart TD
    A["교차 인코더: 쌍마다 BERT 실행 (65시간)"] -.->|"대체"| B["SBERT: 문장마다 한 번 임베딩 (5초)"]
```

## 예시
```python
from sentence_transformers import SentenceTransformer
model = SentenceTransformer("모델명")   # 한국어 지원 여부를 확인해 선택
docs = ["환불은 7일 이내", "배송은 2일 소요"]
q = model.encode_query("환불 기간이 얼마나 돼요?")
d = model.encode_document(docs)
print(model.similarity(q, d))
```
FAQ 챗봇에서 사용자의 질문과 가장 가까운 FAQ 항목을 찾는 데 쓴다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 문장 임베딩 | 문장 전체 → 벡터 하나 |
| 단어 임베딩 | 단어 → 벡터 |
| 교차 인코더 | 쌍을 함께 넣어 정밀하지만 느림 |
| [TF-IDF](#tfidf-vectorizer-settings) | 단어 빈도 기반 희소 벡터, 의미 유사어에 약함 |

## 더 읽을거리
- [Sentence-BERT (arXiv 1908.10084)](https://arxiv.org/abs/1908.10084) — 교차 인코더 대비 속도 개선.
- [Sentence Transformers 퀵스타트](https://sbert.net/docs/quickstart.html) — 사용법과 유사도 계산.
