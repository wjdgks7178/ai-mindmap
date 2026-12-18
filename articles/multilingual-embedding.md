# 다국어 임베딩

> **여러 언어의 문장을 같은 의미 공간에 놓는 임베딩 모델**. 한국어 질문으로 영어 문서를 찾는 식의 교차 언어 검색이 가능하지만, **언어마다 성능이 다르므로** 한국어 같은 내 언어의 성능은 해당 언어 전용 벤치마크와 내 데이터로 따로 확인해야 한다.

## 쉽게 말하면
**여러 나라 말을 하는 통역사**와 같다. 모든 말을 어느 정도 하지만 한국어 계약서처럼 전문적인 일은 **한국어를 따로 훈련한 통역사**가 더 잘할 수 있다. 통역사를 고를 때는 "몇 개 언어를 하나"보다 "내가 필요한 언어와 분야에서 얼마나 정확한가"를 본다.

## 자세히
(MMTEB arXiv 2502.13595 초록, KURE 저장소 README, 직접 읽음 — KURE 순위표는 읽은 시점의 스냅샷)
- **다국어 평가의 확장**: MMTEB는 **500개 이상의 평가 작업, 250개 이상 언어**를 다루며 지시 따르기·장문 검색·코드 검색 같은 과제를 더했다. 핵심 발견: **수십억 매개변수의 LLM 기반 모델**이 일부 언어·작업에서 최고 성능을 내지만, **공개 모델 중 최고는 5.6억 매개변수의 multilingual-e5-large-instruct**였다. 즉 큰 모델이 항상 더 나은 선택은 아니다.
- **한국어 검색 특화 모델**: 고려대 **KURE** 계열(MIT 라이선스)은 BAAI/bge-m3를 약 200만 개 한국어 질의-문서(어려운 부정 예시 포함)로 미세조정한 **KURE-v1**(밀집, 5.68억), multilingual-e5-large를 한국어 데이터로 조정한 **KoE5**(5.6억), 후속의 late-interaction **KURE-v2**, 밀집 **KURE-v3**, 희소·재순위 모델까지 포함한다.
- **한국어 벤치마크 MTEB(kor, v2) 검색 9개 과제**: Ko-StrategyQA(다단계 QA), AutoRAGRetrieval(금융·공공·의료·법률·상거래 PDF), MIRACL, PublicHealthQA, Belebele, MrTidy, MultiLongDoc(장문), **LawIRKo(법령·판례)**, SQuADKor. 평균 nDCG@10 순위표 예(README 기준): KURE-v2 0.8160, KURE-v3 0.8027, Qwen3-Embedding-8B 0.7826, **KURE-v1 0.7616**, **BAAI/bge-m3 0.7509**, **KoE5 0.7337**. 한국어로 미세조정한 모델이 원조 다국어 모델보다 다소 높다.
- **주의**: 순위표는 계속 바뀌고, 점수 차가 작으면 내 데이터에서 순위가 뒤집힐 수 있다. 벤치마크가 **내 분야**(규정·계약·고객문의)와 닮았는지 확인한다.
- **실무 팁(해석)**: ① 한국어 + 영어 혼용 문서가 많으면 교차 언어 성능을 따로 평가 ② 토큰 효율이 낮은 언어는 같은 길이 문서에 토큰이 더 들어 입력 한도·비용에 불리([토크나이저 fertility](#tokenizer-fertility)) ③ 한국어 직접 평가 세트 50~100문항을 만들어 후보 2~3개를 [recall@k·nDCG](#retrieval-metrics-ndcg)로 비교.

## 그림으로 보기
```mermaid
flowchart LR
    K["한국어 질문"] --> E["다국어 임베딩 모델"]
    D["영어·한국어 문서"] --> E
    E --> S["같은 의미 공간<br/>코사인 유사도"]
    S --> R["교차 언어 검색 결과"]
```
```mermaid
flowchart TD
    B["다국어 원조 모델<br/>bge-m3·e5"] --> F["한국어 데이터로 미세조정<br/>KURE·KoE5"]
    F --> G["한국어 검색 순위표에서 소폭 상승"]
    G --> V["내 데이터로 검증"]
```

## 예시
```python
# 한국어 질문-문서 검색 평가: 후보 모델 비교(개념 코드)
for name in ["BAAI/bge-m3", "nlpai-lab/KURE-v1"]:
    model = SentenceTransformer(name)
    doc_emb = model.encode(docs, normalize_embeddings=True)
    q_emb = model.encode(questions, normalize_embeddings=True)
    print(name, recall_at_k(q_emb, doc_emb, gold, k=5))
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [임베딩 모델 고르기](#embedding-model-selection) | 선택 절차 전반. 다국어는 그중 언어 관점 |
| [MTEB](#mteb) | 영어 중심 벤치마크의 원조. MMTEB·MTEB(kor)는 언어 확장판 |
| 번역 후 검색 | 문서를 번역해 단일 언어로 검색. 다국어 임베딩은 번역 없이 직접 매칭 |

## 더 읽을거리
- [MMTEB (arXiv 2502.13595)](https://arxiv.org/abs/2502.13595) — 250개 이상 언어, multilingual-e5-large-instruct가 공개 최고(초록 직접 읽음).
- [KURE: Korea University Retrieval Embedding (GitHub)](https://github.com/nlpai-lab/KURE) — 한국어 검색 모델·MTEB(kor, v2) 순위표(직접 읽음).
