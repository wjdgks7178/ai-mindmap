# 품사 태깅 (POS tagging)

> 문장의 각 단어에 **품사(명사·동사·형용사 등) 라벨**을 하나씩 붙이는 작업. 같은 단어도 문맥에 따라 품사가 달라서(예: book은 명사도, 동사도 됨) "맞는 품사를 고르는 모호성 해소" 문제다. 영어에서는 정확도 약 97%로 사실상 사람 수준이다.

## 쉽게 말하면
"Janet will back the bill"에서 back은 "등"이 아니라 "지지하다"(동사)다. 문장 전체를 보고 각 단어의 역할 이름표를 붙이는 일이다. 이름표가 붙으면 그 뒤의 문장 구조 분석이나 정보 추출이 쉬워진다.

## 자세히
(출처: Jurafsky & Martin, "Speech and Language Processing" 3판 초안(2026-08-19) 18장 열람 2026-12-31.)
- **정의**: 입력은 토큰 열 x₁…xₙ과 태그 집합, 출력은 각 단어에 하나씩 대응되는 태그 열 y₁…yₙ이다. 예: Janet(NOUN) will(AUX) back(VERB) the(DET) bill(NOUN).
- **품사 분류**: 닫힌 부류(전치사·대명사처럼 구성원이 거의 고정된 기능어)와 열린 부류(명사·동사·형용사·부사처럼 새 단어가 계속 생김)로 나눈다.
- **태그 집합**: 영어 전용 Penn Treebank 태그 집합이 널리 쓰인다(핵심 36개 품사 태그 + 구두점 등; 트리뱅크-3 기준 45개 태그로 서술됨). 여러 언어를 위한 Universal Dependencies 태그 집합도 쓰인다. 자세한 구성은 [Penn Treebank](#penn-treebank).
- **모호성**: 책 속 통계(WSJ·Brown)에서 단어 종류(type)의 85~86%는 태그가 하나뿐(Janet은 항상 NNP)이지만, 모호한 14~15%가 매우 자주 쓰여서 실제 문장 속 단어(token)의 55~67%는 모호하다. that, back, down, put, set 등이 특히 그렇다.
- **정확도**: 영어 트리뱅크에서 알고리즘과 상관없이 약 97%(HMM·CRF·BERT가 비슷), 15개 언어 UD 트리뱅크에서도 97% 넘는 결과가 있다. 이 97%는 사람의 수행과 비슷한 수준이다(Manning 2011).
- **기준선**: 각 단어에 학습 데이터에서 가장 자주 나온 태그를 붙이는 방식도 정확도가 약 92%라서 최고 성능과의 차이는 약 5%p다. 책은 "항상 분류기를 최소한 가장 흔한 클래스 기준선과 비교하라"고 강조한다([다수 클래스 기준선](#majority-baseline)).
- **방법**: 규칙 기반 → 은닉 마르코프 모델(HMM) → 조건부 무작위장(CRF) → 신경망·BERT 계열로 발전했다. 모두 문맥 정보를 쓴다.

## 그림으로 보기
```mermaid
flowchart LR
    W["Janet will back the bill"] --> T["품사 태거"] --> O["NOUN AUX VERB DET NOUN"]
```

```mermaid
flowchart TD
    A["단어 종류 중 85% 모호하지 않음"] --> B["그래도 실제 문장 속 단어의 55~67%는 모호"]
    B --> C["문맥으로 태그 선택"]
    C --> D["정확도 약 97% · 기준선 약 92%"]
```

## 예시
```python
import nltk
nltk.download("averaged_perceptron_tagger_eng")
print(nltk.pos_tag("Janet will back the bill".split()))
```
- 교육: "I saw her duck" 같은 모호한 문장을 놓고 가능한 품사 조합을 모두 찾아보게 하고, 사람도 문맥 없이는 정할 수 없음을 체험시킨다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 품사 태깅 | 단어마다 품사 하나, 문장 구조는 안 만듦 |
| [구문 분석](#syntactic-parsing) | 문장의 트리 구조를 찾음 |
| 개체명 인식 | 사람·장소·조직 등 개체를 표시, 같은 시퀀스 라벨링 방식 |
| [Penn Treebank](#penn-treebank) | 품사 태그를 단 대표 말뭉치 |
| [규칙 기반 대 통계 NLP](#rule-based-vs-statistical-nlp) | 태깅 방법이 규칙에서 통계로 바뀐 흐름 |

## 더 읽을거리
- [Speech and Language Processing (Jurafsky & Martin), Ch.18 Sequence Labeling](https://web.stanford.edu/~jurafsky/slp3/18.pdf) — 품사 태그 집합·모호성·정확도·알고리즘.
- [Building a Large Annotated Corpus of English: The Penn Treebank (1993)](https://aclanthology.org/J93-2004.pdf) — 태그 집합 설계.
