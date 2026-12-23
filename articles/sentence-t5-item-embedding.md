# Sentence-T5 항목 임베딩

> 항목의 텍스트(제목·브랜드·카테고리 등)를 사전학습된 **Sentence-T5**로 의미 벡터(768차원)로 바꾸는 단계. TIGER는 이 임베딩을 RQ-VAE에 넣어 시맨틱 ID를 만든다.

## 쉽게 말하면
상품 설명 카드를 읽고 "이 상품은 어느 의미 좌표에 놓이는가"를 숫자 768개로 적는다. 비슷한 상품은 비슷한 좌표를 얻는다.

## 자세히
- **Sentence-T5(Ni 외, arXiv 2108.08877, 초록 확인)**: T5 텍스트-투-텍스트 모델에서 문장 임베딩을 뽑는 방법 연구. 세 가지 추출법 — 인코더만 쓰는 두 가지와 인코더-디코더 전체를 쓰는 한 가지. SentEval을 GLUE 아홉 과제로 확장한 SentGLUE도 도입. 인코더 전용 모델은 SentEval·SentGLUE 전이 과제(STS 포함)에서 Sentence-BERT·SimCSE보다 우수, 모델 크기를 수백만→수십억 파라미터로 키우면 이득이 꾸준하다고 보고. 인코더-디코더 방식은 문장 임베딩 기반 STS에서 새로운 최고 성능을 보고.
- **TIGER에서의 쓰임(arXiv 2305.05065 본문)**: 항목의 제목·가격·브랜드·카테고리를 문장으로 만들어 사전학습 Sentence-T5로 **768차원 임베딩**을 얻고, RQ-VAE가 32차원 잠재로 줄여 3단계 양자화([RQ-VAE](#rq-vae)).
- **의미**: 항목 내용만 있으면 새 항목도 임베딩·시맨틱 ID를 얻어 콜드스타트에 대응([TIGER 콜드스타트](#tiger-cold-start)).
- **한계(추론)**: 임베딩 품질은 항목 텍스트의 질에 좌우된다. 텍스트가 빈약하거나 영어 이외 언어일 때 효과는 이 노드에서 확인하지 못했다.
- 이 모델은 2021년 연구이며 더 최신 임베딩 모델이 많다. 선택은 시험으로 정한다.

## 그림으로 보기
```mermaid
flowchart LR
    T["제목·가격·브랜드·카테고리 문장"] --> S["Sentence-T5"]
    S --> V["768차원 임베딩"]
    V --> R["RQ-VAE"]
    R --> ID["시맨틱 ID"]
```
```mermaid
flowchart TD
    A["T5 인코더만"] --> A1["문장 임베딩 2방식"]
    B["인코더-디코더"] --> B1["문장 임베딩 1방식"]
```

## 예시
```python
# 개념 코드(sentence-transformers 사용 예)
from sentence_transformers import SentenceTransformer
m = SentenceTransformer("sentence-transformers/sentence-t5-base")
vec = m.encode("Title: ... Brand: ... Category: ... Price: ...")  # 768차원
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Sentence-T5 | T5 기반 문장 임베딩 |
| Sentence-BERT | BERT 기반(논문이 비교 대상으로 우위 보고) |
| [RQ-VAE](#rq-vae) | 임베딩을 코드열로 압축 |

## 더 읽을거리
- [Sentence-T5 (arXiv 2108.08877)](https://arxiv.org/abs/2108.08877) — 초록 확인.
- [TIGER (arXiv 2305.05065)](https://arxiv.org/abs/2305.05065) — 항목 텍스트 임베딩 사용.
