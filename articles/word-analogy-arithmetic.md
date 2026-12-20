# 단어 유추와 벡터 산술

> 단어 벡터끼리 더하고 빼서 "왕 − 남자 + 여자 ≈ 여왕"처럼 단어 사이의 관계를 계산하는 현상과 그 평가 방식.

## 쉽게 말하면
지도에서 "서울에서 부산까지의 방향·거리"를 화살표로 그려 두면, 같은 화살표를 대전에 붙여 도착지를 찾을 수 있다. 단어 벡터에서도 "남자→여자"의 화살표가 "왕→여왕", "삼촌→이모"에서 비슷하게 나타난다는 발견이다.

## 자세히
- **발견**(Mikolov, Yih, Zweig, NAACL 2013): 신경망 언어모델 입력층에서 학습한 단어 벡터가 구문·의미 규칙성을 잘 포착하고, 관계마다 **고유한 벡터 오프셋**이 있다. 초록 예: "King − Man + Woman"의 결과 벡터가 "Queen"에 매우 가깝다. 구문 유추 문제의 거의 40%를 맞혔고, SemEval-2012 Task 2에서 당시 최고 시스템을 앞섰다.
- **풀이 방식**: "a는 a*, b는 ?" 문제에서 벡터 a* − a + b를 만들고 가장 가까운 단어를 찾는다(질문에 나온 단어는 후보에서 제외하는 것이 일반적).
- **재해석**(Levy & Goldberg, CoNLL 2014): 벡터를 더하고 빼서 가까운 단어를 찾는 것은 **세 쌍별 유사도의 선형 결합을 최대화하는 단어 찾기와 동치**임을 보였다. 이를 바탕으로 개선 방법(3CosMul)을 제안해 두 유추 데이터셋 최고 기록을 높였다고 한다. 또 유추 회복이 신경망 임베딩만의 성질이 아니고, 전통적 분포 표현(희소·명시적 벡터)에서도 비슷한 정도로 가능하다고 보였다.
- **해석할 때의 주의**: 항상 되는 마법이 아니라 통계적 규칙성이며 데이터에 든 편견도 같이 학습된다(→ [임베딩 속 편향](#embedding-bias)).
- 이 벡터는 [단어 임베딩](#word-embeddings-nlp)이고 문맥별로 바뀌는 [문맥 임베딩](#contextual-vs-static-embedding)에는 같은 방식이 그대로 적용되지 않는다(해석).

## 그림으로 보기
```mermaid
flowchart LR
    A["왕"] --> R["왕 − 남자 + 여자"]
    B["남자"] --> R
    C["여자"] --> R
    R --> Q["가장 가까운 단어: 여왕"]
```
```mermaid
flowchart TD
    M["남자 → 여자 오프셋"] --> K["왕 + 오프셋 ≈ 여왕"]
    M --> U["삼촌 + 오프셋 ≈ 이모"]
```

## 예시
```python
from gensim.models import KeyedVectors
# 사전학습 벡터를 불러왔다고 가정
print(wv.most_similar(positive=["king", "woman"], negative=["man"], topn=3))
```
사내 용어 임베딩에서 "A사:제품X = B사:?"를 시험해 도메인 임베딩 품질을 가늠하는 용도로 쓸 수 있다(결과는 데이터에 따라 달라 검증 필요).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 벡터 유추 | 관계를 오프셋으로 풀이 |
| 유사도 검색 | 가장 비슷한 단어 찾기 |
| 3CosAdd / 3CosMul | 유추 풀이 점수식 두 가지(Levy & Goldberg) |
| 명시적(희소) 표현 | 유추가 신경망 임베딩 전용이 아님 |

## 더 읽을거리
- [Linguistic Regularities in Continuous Space Word Representations (NAACL 2013)](https://aclanthology.org/N13-1090/) — King − Man + Woman 원 논문.
- [Linguistic Regularities in Sparse and Explicit Word Representations (CoNLL 2014)](https://aclanthology.org/W14-1618/) — 유추 방식의 재해석.
