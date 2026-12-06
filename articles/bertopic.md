# BERTopic

> 문서를 문장 임베딩으로 바꾸고, 차원을 줄이고, 밀도 기반으로 군집화한 뒤, 군집마다 구별되는 단어를 c-TF-IDF로 뽑아 주제를 만드는 파이썬 주제 모델링 라이브러리(Maarten Grootendorst, 2022).

## 쉽게 말하면
도서관 책을 내용이 비슷한 것끼리 쌓아 묶고, 각 더미에 "이 더미에만 유독 자주 나오는 단어"를 이름표로 붙이는 방식이다. 이전 방식(LDA)이 단어 빈도만 봤다면 BERTopic은 문장 의미(임베딩)로 묶는다.

## 자세히
(BERTopic 공식 알고리즘 문서와 arXiv 2203.05794 초록 직접 확인)
- **논문**: BERTopic은 사전학습 트랜스포머로 문서를 벡터로 만들고 군집화한 뒤 TF-IDF의 클래스 기반 변형으로 주제 설명을 만든다. 저자는 이 방식이 고전 모델과 최근 군집 방식 주제 모델과의 비교에서 일관된 주제를 만들고 여러 벤치마크에서 경쟁력이 있다고 보고한다(구체적 수치는 초록에 없다).
- **단계(공식 문서)**:
  1. **임베딩**: sentence-transformers. 영어 기본 모델은 `all-MiniLM-L6-v2`, 영어가 아닐 때는 다국어 모델.
  2. **차원 축소**: UMAP이 국소·전역 구조를 보존하며 벡터를 줄인다.
  3. **군집화**: HDBSCAN이 모양이 다른 밀도 군집을 찾고 어느 군집에도 속하지 않는 문서를 이상치로 둘 수 있다.
  4. **단어 주머니**: 군집의 모든 문서를 하나로 합쳐 군집별 단어 수를 세고 L1 정규화로 군집 크기 차이를 보정한다.
  5. **c-TF-IDF**: 각 군집을 하나의 "문서"로 보고 한 군집을 다른 군집과 구별하는 단어에 높은 점수를 준다. 상위 단어가 주제의 설명이다.
  6. **선택적 미세 조정**: KeyBERTInspired, 최대 한계 관련성, LLM으로 주제 표현을 다듬는다. 대표 문서 몇 개에만 적용해 계산량이 감당 가능하다.
- **모듈성**: 단계가 대체로 독립적이라 임베딩·축소·군집·표현 모델을 갈아 끼울 수 있다. HDBSCAN 군집은 모양이 불규칙해 중심점 방식 대신 단어 주머니를 쓴다.
- **고객 의견 분석에서**: [고객의 소리 분석](#voice-of-customer)에서 의견 단위를 임베딩해 BERTopic으로 군집화하는 데 쓰인다.
- **한계**: 군집 수·세밀도 조절이 어렵고 이상치가 많이 남을 수 있다(해당 노드 출처 기준). 결과는 매개변수에 민감하므로 사람 검토가 필요하다(일반 원칙).

## 그림으로 보기
```mermaid
flowchart LR
    D["문서"] --> E["문장 임베딩"] --> U["UMAP 차원 축소"] --> H["HDBSCAN 군집"] --> C["c-TF-IDF 주제 단어"] --> R["선택: LLM으로 표현 다듬기"]
```

```mermaid
flowchart TB
    H["HDBSCAN"] --> T["주제 군집"]
    H --> O["이상치: 주제 없음"]
```

## 예시
```python
from bertopic import BERTopic
topic_model = BERTopic()                      # 기본 구성
topics, probs = topic_model.fit_transform(docs)  # docs: 문자열 리스트
topic_model.get_topic_info()                  # 주제별 요약표
```
- 쇼핑몰 리뷰 5,000건에서 "배송", "포장", "가격" 같은 주제를 자동으로 찾고 주제별 대표 문장을 확인한다.
- 교육: 같은 리뷰 모음에서 사람이 만든 분류와 BERTopic 분류를 비교해 군집이 의미와 얼마나 맞는지 토론한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| BERTopic | 임베딩 + 군집 + c-TF-IDF |
| LDA | 단어 분포 기반 확률 모델 |
| [군집화](#clustering) | 일반 기법, BERTopic의 3단계 |
| [TF-IDF](#tf-idf) | c-TF-IDF의 기초 개념 |
| [텍스트 임베딩](#text-embedding) | 1단계 입력 표현 |

## 더 읽을거리
- [BERTopic 알고리즘 문서](https://maartengr.github.io/BERTopic/algorithm/algorithm.html) — 6단계와 코드(열어서 확인).
- [BERTopic: Neural topic modeling with a class-based TF-IDF procedure (arXiv 2203.05794)](https://arxiv.org/abs/2203.05794) — 논문 초록.
