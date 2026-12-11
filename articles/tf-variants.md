# tf 변형

> tf-idf의 tf(단어 빈도)를 세는 **여러 방식**: 이진(있다/없다), 원시 횟수, 문서 길이로 나눈 비율, 로그, 최댓값 기준 정규화(증강). 어떤 것을 쓰느냐로 긴 문서·반복 단어의 영향이 달라진다.

## 쉽게 말하면
성적을 매길 때 "시험에 응시했나(이진)", "맞힌 개수(원시)", "맞힌 비율(비율)", "맞힌 개수의 로그"처럼 환산 방식이 다르면 같은 학생도 점수가 달라진다. 단어 빈도도 어떤 눈금으로 환산하느냐의 선택이다.

## 자세히
(Wikipedia "tf–idf"의 가중 방식 표 기준; f(t,d)는 문서 d에서 단어 t의 원시 횟수)
| 방식 | tf 값 | 특징 |
|---|---|---|
| 이진(Binary) | 등장하면 1, 아니면 0 | 횟수 무시, 짧은 텍스트에 적합할 수 있음 |
| 원시 횟수(Raw count) | f(t,d) | 긴 문서가 유리 |
| 항 빈도(Term frequency) | f(t,d) / 그 문서 전체 단어 수의 합 | 문서 길이로 보정 |
| 로그 정규화 | log(1 + f(t,d)) | 반복의 영향을 완만하게(sklearn의 `sublinear_tf`가 비슷한 목적) |
| 이중 정규화 0.5 | 0.5 + 0.5 · f(t,d) / (문서 내 최대 f) | 긴 문서의 편향 완화 |
| 이중 정규화 K | K + (1−K) · f(t,d) / (문서 내 최대 f) | K로 조절 |
- **idf 짝(같은 표의 idf 변형)**: 단항 1, 기본 log(N/n(t)), 평활 log(N/(1+n(t)))+1, max형, 확률적 log((N−n(t))/n(t)). scikit-learn의 평활식은 `log((1+n)/(1+df))+1`로 약간 다르다([idf 평활](#idf-smoothing)).
- **고르는 법(일반)**: 문서 길이가 크게 다르면 비율·이중 정규화·로그, 짧은 텍스트나 존재 여부가 중요하면 이진. sklearn에서는 `CountVectorizer(binary=True)`나 `TfidfTransformer(sublinear_tf=True)`로 대응한다.
- **주의**: 변형이 달라지면 검색 순위와 분류 성능이 달라질 수 있다. 어떤 것이 좋은지는 데이터로 평가해야 한다(위키 설명에 우열 수치는 없음).
- **현대 검색**: BM25는 tf를 포화시키고 문서 길이를 보정하는 정교한 변형으로 볼 수 있다([BM25 파라미터](#bm25-parameters-tuning)).

## 그림으로 보기
```mermaid
flowchart LR
    F["원시 횟수 f"] --> B["이진: 있으면 1"]
    F --> R["비율: f / 총 단어"]
    F --> L["로그: log(1+f)"]
    F --> A["증강: 0.5+0.5 f/max"]
```

## 예시
단어 "AI"가 어떤 문서에 10번 등장:
- 원시 10 / 이진 1 / 로그 log(11) ≈ 2.40(자연로그) / 문서가 100단어면 비율 0.1.
문서 A(100단어)와 B(1,000단어)에서 같은 10번이면 비율 방식은 A에 더 큰 가중을 준다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| tf | 문서 안 단어 빈도(변형 많음) |
| idf | 말뭉치에서의 희귀도 |
| [idf 평활](#idf-smoothing) | idf의 0 나눗셈 방지 |
| [Bag-of-Words](#bag-of-words) | tf를 벡터로 모은 표현 |

## 더 읽을거리
- [tf–idf — Wikipedia](https://en.wikipedia.org/wiki/Tf%E2%80%93idf) — tf·idf 가중 방식 표(열어서 읽음)
- [scikit-learn: TF-IDF term weighting](https://scikit-learn.org/stable/modules/feature_extraction.html#tfidf-term-weighting) — sublinear_tf 등
