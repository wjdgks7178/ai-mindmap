# 단어 유추와 벡터 산술

> 단어를 벡터로 바꾸면 "관계"가 벡터의 차이(offset)로 나타난다. king − man + woman 을 계산해 가장 가까운 단어를 찾으면 queen이 나오는 식이다. 2013년 Mikolov 등이 보인 word2vec 계열 임베딩의 유명한 성질이다.

## 쉽게 말하면
지도에서 "서울→부산"으로 가는 화살표(남동쪽으로 약 330km)를 그어 두었다고 하자. 이 화살표를 "인천"에서 다시 그으면 인천에서 남동쪽으로 도착하는 어떤 도시가 나온다. 단어 유추는 단어 공간에서 같은 일을 한다. "남자→왕" 화살표를 "여자"에서 그으면 "여왕" 근처에 떨어진다. 화살표가 '성별이 다른 쌍'이라는 관계를 들고 다니는 셈이다.

## 자세히
(Mikolov·Yih·Zweig 2013 「Linguistic Regularities in Continuous Space Word Representations」, NAACL를 PDF 텍스트로 직접 읽고 정리)
- **벡터 오프셋 방법**: "a:b :: c:d"에서 d를 모를 때, 단위 길이로 정규화한 x_a, x_b, x_c로 y = x_b − x_a + x_c 를 만들고, 어휘 중 **코사인 유사도가 y와 가장 큰 단어** w* = argmax x_w·y/(‖x_w‖‖y‖) 를 답으로 낸다. 같은 관계를 가진 단어 쌍은 같은 상수 오프셋으로 이어진다는 가정이다.
- **초록의 주장**: male/female 관계가 자동으로 학습되어 "King − Man + Woman"이 "Queen"에 매우 가까운 벡터가 된다. 문법(syntactic) 유추 질문에서는 약 40%를 맞혔고, 의미(SemEval-2012 Task 2, 관계 79종 중 69종으로 테스트) 평가에서도 이 방법이 기존 최고 결과를 앞섰다고 보고한다.
- **문법 테스트 세트**: 기본형 동사·명사·형용사 100단어씩을 같은 범주의 다른 5단어와 짝지어 변형을 만들어 총 **8,000문항**. (이 논문의 벡터는 RNN 언어 모델에서 나온 것. 유명해진 king−queen 시연은 이후 word2vec·GloVe에서 널리 재현됐다.)
- **word2vec 본 논문(2013-01, arXiv:1301.3781)**: 더 단순한 두 구조로 16억 단어 데이터에서 하루 안에 고품질 벡터를 학습하는 것을 주장. 구조 이름(CBOW·skip-gram)과 정확도 수치는 이 페이지에서 확인 못 함.
- **알아 둘 점(일반 지식)**: 실제 구현은 질문에 쓰인 단어 자체를 후보에서 뺀다. 빼지 않으면 정답이 종종 "king"이 된다는 지적이 있다. 또 유추 정확도는 관계 종류별로 편차가 크고, 같은 계산이 편향도 드러낸다(man − woman ≈ computer programmer − homemaker).

## 그림으로 보기
```mermaid
flowchart LR
    M["man"] -->|"성별 오프셋"| W["woman"]
    K["king"] -->|"같은 오프셋"| Q["queen"]
    Y["y = king − man + woman"] --> N["y와 코사인 유사도가<br/>가장 큰 단어 찾기"]
    N --> Q
```

```mermaid
flowchart TB
    A["유추 질문<br/>a:b = c:?"] --> B["단위 벡터로 정규화"]
    B --> C["y = x_b − x_a + x_c"]
    C --> D["어휘 전체와 코사인 비교"]
    D --> E["최대 유사 단어 = 답<br/>단, 질문 단어는 제외"]
```

## 예시
- 직접 해 볼 때(사전학습 임베딩 사용, gensim 예): `model.most_similar(positive=["king","woman"], negative=["man"])` → 상위 후보에 queen.
- 문법 관계도 같은 방식이다: walking − walk + swim ≈ swimming, 복수형·비교급·시제 같은 변화가 각각 일정한 방향 오프셋으로 나타난다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [단어 임베딩의 편향](#word-embedding-bias) | 같은 산술이 고정관념도 드러냄 |
| [코사인 유사도](#cosine-similarity) | 길이 대신 방향만 비교. 유추의 최종 검색 기준 |
| [임베딩](#text-embedding) | 단어를 벡터로 바꾸는 일반 개념. 유추는 그 성질 중 하나 |
| LLM의 문맥 임베딩 | 같은 단어도 문맥마다 벡터가 달라져 고정 오프셋 가정이 더 약함(일반 지식) |

## 더 읽을거리
- [Linguistic Regularities in Continuous Space Word Representations (NAACL 2013)](https://aclanthology.org/N13-1090.pdf) — 벡터 오프셋 방법, 8,000문항 테스트 세트
- [Efficient Estimation of Word Representations in Vector Space (arXiv:1301.3781)](https://arxiv.org/abs/1301.3781) — word2vec 원 논문 초록
