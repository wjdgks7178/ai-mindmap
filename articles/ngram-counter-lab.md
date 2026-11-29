# n-그램 세기 실습

> 파이썬 `Counter` 몇 줄로 문서의 반복 점유율(상위 n-gram 비율, 중복 n-gram 비율)을 직접 재 보는 실습이다. 정상 글과 스팸 글의 숫자를 비교해 Gopher 반복 필터의 감을 잡는다.

## 쉽게 말하면
글을 세 단어씩 끊어 카드로 만들고, 같은 카드가 몇 장 쌓였는지 세는 일이다. 같은 카드 더미가 높으면 반복이 심한 글이다.

## 자세히
(이 환경에서 아래 코드를 직접 실행해 확인.)
```python
from collections import Counter
def top_frac(words, n):          # 상위 n-gram의 글자 비율
    g = [tuple(words[i:i+n]) for i in range(len(words)-n+1)]
    t, k = Counter(g).most_common(1)[0]
    return len(' '.join(t))*k/len(' '.join(words))
def dup_frac(words, n):          # 중복 n-gram에 속한 글자 비율(겹침은 한 번만)
    g = [tuple(words[i:i+n]) for i in range(len(words)-n+1)]
    c = Counter(g); mark = [False]*len(words)
    for i, t in enumerate(g):
        if c[t] > 1:
            for j in range(i, i+n): mark[j] = True
    return sum(len(w) for w, m in zip(words, mark) if m)/sum(len(w) for w in words)
```
- **실행 결과**(단어 25개짜리 정상 문장 vs 21개짜리 스팸 반복 문장): 상위 2·3·4-gram 비율 정상 0.07·0.12·0.16, 스팸 0.25·0.41·0.52. 중복 5·6·10-gram 비율 정상 0.0, 스팸 0.84.
- 스팸은 [표 A1의 한도](#top-ngram-fraction)(0.20·0.18·0.16, 0.15~0.10)를 훨씬 넘는다.
- **주의**: 정상 문장의 4-gram 0.16은 문서가 너무 짧아 n-gram이 전부 한 번씩이라 "한 개의 점유율"이 크게 나온 것이다. 그래서 짧은 문서에서는 반복 횟수 2 이상일 때만 세거나 최소 길이 필터와 함께 써야 한다(제안, 논문에 구현 세부 없음).
- 단어 기준으로 구현했다. 글자 단위·토크나이저에 따라 값이 달라진다.

## 그림으로 보기
```mermaid
flowchart LR
  T["텍스트"] --> W["단어 분리"] --> G["n-gram 생성"] --> C["Counter 집계"]
  C --> A["상위 비율"]
  C --> B["중복 구간 표시"]
  A --> F{"한도 비교"}
  B --> F
```
```mermaid
flowchart TD
  X["정상 글: 0.07~0.16"] --- Y["한도 0.20~0.16"]
  Z["스팸 글: 0.25~0.52"] --- Y
```

## 예시
- 사내 문서 폴더에 이 두 함수를 돌려 점유율 상위 1% 문서를 눈으로 확인해 본다(복붙·템플릿 문서가 잡힌다).
- 교육 활용: 비개발자 수강생에게 "같은 말이 반복되는 글을 숫자로 어떻게 잡을까"를 코드 10줄로 보여 준다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [상위 n-그램 비율](#top-ngram-fraction) | 가장 흔한 한 구절의 점유율 |
| [중복 n-그램 비율](#duplicate-ngram-fraction) | 두 번 이상 나온 모든 구절의 점유율 |
| [문서 내부 vs 문서 간 중복](#within-vs-cross-document-dedup) | 한 문서 안 vs 문서끼리 |

## 더 읽을거리
- [Gopher (arXiv 2112.11446)](https://arxiv.org/abs/2112.11446) — 부록 A.1 표 A1 반복 임계값.
- [Python collections.Counter](https://docs.python.org/3/library/collections.html#collections.Counter) — 사용법.
