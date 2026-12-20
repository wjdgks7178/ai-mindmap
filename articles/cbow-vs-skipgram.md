# CBOW vs Skip-gram

> Word2Vec의 두 학습 방식. CBOW는 주변 단어로 가운데 단어를 맞히고, Skip-gram은 가운데 단어로 주변 단어를 맞힌다.

## 쉽게 말하면
빈칸 채우기 두 가지다. CBOW는 "나는 ___를 마셨다"의 앞뒤 단서를 모두 보고 빈칸을 채우고, Skip-gram은 "커피"라는 한 단어를 보고 그 곁에 어떤 단어가 올지 맞힌다.

## 자세히
- **출처**: Mikolov 외(2013, arXiv 1301.3781)가 큰 데이터에서 단어 벡터를 계산하는 두 새 구조를 제안했다. 초록은 16억 단어 데이터에서 하루 미만에 고품질 벡터를 학습하고, 이전 신경망 기법보다 정확도가 크게 올랐다고 주장한다. (초록에는 두 구조의 세부가 없어 아래 방향 설명은 널리 알려진 내용이다.)
- **CBOW**: 윈도우 안 문맥 단어들을 합쳐(평균) 가운데 단어를 예측한다. 보통 학습이 빠르고 빈출 단어에 강하다고 알려져 있다(일반 지식).
- **Skip-gram**: 가운데 단어 하나로 주변 단어 각각을 예측한다. 학습 쌍이 더 많아 느리지만 드문 단어 표현에 유리하다고 알려져 있다(일반 지식, 이번 출처에서 확인하지 못함).
- **Gensim 설정**(공식 문서): `sg=0`이 기본(CBOW), `sg=1`이 Skip-gram. 기본값 `window=5`, `vector_size=100`, `min_count=5`, `negative=5`(문서상 보통 5~20). 문서는 둘 중 무엇이 낫다는 안내는 하지 않고 원 논문을 참고하라고 한다.
- 학습 목표를 빠르게 만드는 기법은 [네거티브 샘플링](#negative-sampling)이 담당한다.

## 그림으로 보기
```mermaid
flowchart LR
    C1["나는"] --> M1["합침"]
    C2["를 마셨다"] --> M1
    M1 --> T1["예측: 커피"]
```
```mermaid
flowchart LR
    T2["입력: 커피"] --> P1["예측: 나는"]
    T2 --> P2["예측: 마셨다"]
```

## 예시
```python
from gensim.models import Word2Vec
cbow = Word2Vec(sentences, sg=0, window=5, vector_size=100, min_count=5)
skip = Word2Vec(sentences, sg=1, window=5, vector_size=100, min_count=5)
```
사내 용어 코퍼스처럼 작은 데이터이면 두 설정을 모두 돌려 유사어 결과(`most_similar`)를 눈으로 비교해 선택한다.

## 헷갈리는 것과 비교
| 구분 | 입력 → 출력 | 경향(일반 지식) |
|---|---|---|
| CBOW | 주변 → 가운데 | 빠름 |
| Skip-gram | 가운데 → 주변 | 느리지만 희귀 단어에 유리 |
| [단어 임베딩](#word-embeddings-nlp) | — | 두 방식이 만드는 결과 |
| [문맥 임베딩](#contextual-vs-static-embedding) | — | 두 방식과 달리 문맥마다 벡터가 바뀜 |

## 더 읽을거리
- [Efficient Estimation of Word Representations in Vector Space](https://arxiv.org/abs/1301.3781) — word2vec 원 논문.
- [Gensim Word2Vec 문서](https://radimrehurek.com/gensim/models/word2vec.html) — `sg` 등 매개변수.
