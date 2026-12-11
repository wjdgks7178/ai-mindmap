# Bag-of-Words

> 문서를 **단어 순서를 버리고 단어별 출현 횟수(빈도)만 세어 만든 벡터**로 표현하는 방법. 각 단어가 하나의 특징, 각 문서가 하나의 샘플이 된다.

## 쉽게 말하면
책을 펼쳐 단어를 가방(bag)에 쏟아 넣고 "‘고양이’ 3개, ‘우유’ 2개…"처럼 개수만 세는 것과 같다. 어떤 순서로 나왔는지는 잊지만 어떤 말을 얼마나 썼는지는 남는다.

## 자세히
(scikit-learn 공식 문서 기준)
- **절차**: ① 문서를 토큰으로 나누고 ② 토큰 출현을 세고 ③ 필요하면 정규화·가중치를 줄 수 있다. 단어 순서는 무시된다. 문서는 이를 "주요 응용 분야이며 놀랍도록 실무에서 유용하다"고 표현한다.
- **희소성**: 대부분의 문서는 전체 어휘의 아주 작은 부분만 쓴다. 문서의 예 — 이메일 1만 통, 어휘 약 10만 단어, 문서당 100~1,000개 사용 → 행렬의 99% 이상이 0. 그래서 `scipy.sparse`로 저장한다.
- **CountVectorizer**: 토큰화, 어휘 사전 구축, 카운트를 수행. 기본 토크나이저는 2글자 이상 단어를 유지한다. `vocabulary_`가 단어→열 번호를 가진다. 학습 때 없던 단어는 변환 시 무시된다. 예: `'This is the first document.'`와 `'Is this the first document?'`가 **같은 벡터**가 되어 어순 정보가 사라진다(문서 예).
- **n-gram으로 일부 보완**: `ngram_range=(1,2)`면 `'Bi-grams are cool!'`에서 `bi, grams, are, cool, bi grams, grams are, are cool`을 만든다. 문자 n-gram(`analyzer='char_wb'`)은 오탈자에 강해 `'words'`와 `'wprds'`가 문자 바이그램 8개 중 4개를 공유.
- **한계**: 의미·어순·문맥을 모르고, 흔한 단어("the", "is")가 빈도를 지배한다 → 그래서 [tf-idf](#tf-idf)로 재가중한다. 어휘가 커지면 차원이 커진다([해싱 트릭](#hashing-trick)으로 완화).
- **쓸 만한 경우**: 빠른 기준선, 짧은 텍스트 분류, 나이브 베이즈. 짧은 텍스트나 베르누이 나이브 베이즈에는 `binary=True`(출현 여부만)가 더 나을 수 있다는 언급이 있다.

## 그림으로 보기
```mermaid
flowchart LR
    D["문서: 'the cat sat on the mat'"] --> T["토큰화"]
    T --> C["카운트: the=2, cat=1, sat=1, on=1, mat=1"]
    C --> V["벡터 [2,1,1,1,1,...]<br/>어순 정보 없음"]
```

## 예시
```python
from sklearn.feature_extraction.text import CountVectorizer
v = CountVectorizer()
X = v.fit_transform(["This is the first document.", "Is this the first document?"])
# 두 문서의 벡터가 같다
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Bag-of-Words | 빈도만, 어순 무시 |
| [tf-idf](#tf-idf) | 흔한 단어를 낮게 보정한 가중치 |
| n-gram | 지역적 어순 일부 보존 |
| 임베딩 | 의미를 담은 조밀한 벡터 |

## 더 읽을거리
- [scikit-learn: Feature extraction](https://scikit-learn.org/stable/modules/feature_extraction.html) — CountVectorizer·n-gram(열어서 읽음)
- [tf–idf — Wikipedia](https://en.wikipedia.org/wiki/Tf%E2%80%93idf) — Bag-of-words의 정제로 소개
