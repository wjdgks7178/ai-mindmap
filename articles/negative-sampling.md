# 네거티브 샘플링

> Word2Vec 학습에서 "이웃 단어 맞히기" 대신 "진짜 이웃인가?"라는 이진 분류를 풀게 하고, 가짜 이웃(랜덤 단어)을 몇 개만 섞어 학습을 빠르게 하는 기법.

## 쉽게 말하면
시험에서 "이 단어 옆에 올 수 있는 단어를 수만 개 중에서 고르시오" 대신 "이 짝은 진짜입니까? O/X"를 내는 것이다. 정답만 계속 보여 주면 항상 O라고 답하는 학생이 만점을 받으니, 엉터리 짝 몇 개를 섞어 X를 가르친다.

## 자세히
- **배경**: Skip-gram은 가운데 단어로 주변 단어를 예측한다. 어휘 전체에 대한 소프트맥스는 비싸서, Mikolov 외(2013, arXiv 1310.4546)는 계층적 소프트맥스의 단순한 대안으로 네거티브 샘플링을 제안했다. 같은 논문은 빈출 단어 서브샘플링(학습 속도 향상, 표현이 더 규칙적)과 구(phrase) 탐지도 다룬다.
- **작동**(Alammar 글 기준): 창 크기 2에서 "thou shalt not make a machine"의 `not` 주변은 (not,thou),(not,shalt),(not,make),(not,a) 네 개의 양성 쌍(라벨 1). 여기에 같은 입력 단어와 무작위 단어를 짝지은 음성 쌍(라벨 0)을 더한다. 문제가 신경망 소프트맥스에서 로지스틱 회귀로 바뀐다.
- **개수**: 원 논문은 양성 1개당 음성 5~20개, 큰 데이터에서는 2~5개로 충분하다고 한다. Gensim 기본값은 5.
- **학습 단계**: 입력은 Embedding 행렬, 후보는 Context 행렬에서 꺼내 내적 → 시그모이드 → (정답−예측)만큼 두 벡터를 갱신.
- **계산 예시**(내 계산): 음성 5개면 양성 4쌍은 4×(1+5)=24행(음성 20행).
- 음성 단어는 빈도에 비례해 뽑는 분포를 쓴다고 알려져 있으나 이 글에서는 세부 지수를 확인하지 못했다.

## 그림으로 보기
```mermaid
flowchart LR
    A["(not, thou) 양성 → 1"] --> M["로지스틱 회귀<br/>내적 + 시그모이드"]
    B["(not, aaron) 음성 → 0"] --> M
    C["(not, taco) 음성 → 0"] --> M
    M --> U["두 벡터 갱신"]
```
```mermaid
flowchart TD
    S["전체 어휘 소프트맥스: 매 단계 수만 번 계산"] -->|"대체"| N["양성 1 + 음성 k개만 계산"]
```

## 예시
```python
from gensim.models import Word2Vec
m = Word2Vec(sentences, vector_size=100, window=5, sg=1, negative=5, min_count=5)
```
`sg=1`은 Skip-gram, `negative=5`가 음성 개수. 사내 문서 코퍼스로 용어 유사어를 찾는 가벼운 도구에 쓴다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 네거티브 샘플링 | 음성 몇 개로 이진 분류, 근사 |
| 계층적 소프트맥스 | 트리 구조로 소프트맥스를 줄임 |
| [CBOW vs Skip-gram](#cbow-vs-skipgram) | 모델 방향. 네거티브 샘플링은 둘 다에 적용 가능 |
| [단어 임베딩](#word-embeddings-nlp) | 이 기법이 만드는 결과물 |

## 더 읽을거리
- [The Illustrated Word2vec](https://jalammar.github.io/illustrated-word2vec/) — 양성/음성 쌍을 그림으로.
- [Distributed Representations of Words and Phrases (arXiv 1310.4546)](https://arxiv.org/abs/1310.4546) — 원 논문 초록.
