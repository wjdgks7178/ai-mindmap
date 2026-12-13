# MinHash 중복 탐지

> 두 문서가 **얼마나 겹치는지(자카드 유사도)** 를 문서 전체를 비교하지 않고, 각 문서에서 뽑은 **짧은 해시 요약(스케치)** 끼리만 비교해 빠르게 추정하는 방법. 수억 개 문서에서 거의 같은 문서(근접 중복)를 찾는 데 쓴다.

## 쉽게 말하면
두 책이 거의 같은지 알려고 모든 문장을 맞대 보는 대신, 각 책에서 "무작위로 정한 규칙에 따라 뽑은 대표 문장 128개"만 비교한다. 대표 문장이 많이 겹치면 책도 많이 겹칠 가능성이 높다.

## 자세히
(datasketch 라이브러리의 MinHash 문서를 2026-12-13에 읽었고, 숫자 예는 datasketch로 이 지도에서 직접 실행했다. LSH 임계값 검색은 해당 페이지에서 설명하지 않아 확인하지 못했다.)
- **무엇을 추정하나**: 집합 A, B의 자카드 유사도 J = |A∩B| / |A∪B|. 문서는 보통 **단어나 글자 n-gram(shingle) 집합**으로 바꿔서 비교한다([쉬글링](#shingling)). 문서(datasketch)는 MinHash가 이를 "선형 시간에 작고 고정된 메모리로" 추정한다고 한다.
- **사용법(문서)**: `MinHash()` 객체를 만들고 토큰(바이트로 인코딩)마다 `update()`를 호출한 뒤 `jaccard()`로 두 스케치를 비교한다.
- **정확도 대 비용(문서)**: 순열 수 `num_perm` 기본값은 **128**, **256**이면 더 정확하다. 값이 클수록 메모리와 `jaccard()`·`merge()`·LSH 색인 비용이 선형으로 늘고 갱신 시간은 덜 영향을 받는다(128→256에서 `update_batch`가 약 10~35% 증가). 문서가 보고한 표본 오차는 `num_perm=128`에서 약 **0.03~0.04**다.
- **직접 실행한 예(이 지도)**: 두 문장 a="the quick brown fox jumps over the lazy dog", b="…jumped…"를 3글자 shingle로 나누면 정확한 자카드는 **0.837**이고, 전혀 다른 문장 c와는 **0.012**였다. MinHash 추정은 num_perm=16에서 0.875 / 0.062, 128에서 0.859 / 0.031, 256에서 0.832 / 0.008이었다. 순열이 늘수록 정확해지고 오차는 ±수 %p다(난수 해시 설정에 따라 실행마다 달라질 수 있다).
- **다른 기능(문서)**: `merge()`로 합집합 스케치를 만들어 MapReduce 방식으로 처리, `count()`로 크기 추정, `LeanMinHash`·b-bit MinHash로 메모리 절감, 대규모 집합에는 `affine64` 스킴을 권한다.
- **LLM 학습 데이터에서의 쓰임(일반 원칙)**: 웹 말뭉치에서 같은 문서가 수없이 반복되면 모델이 외우고 평가 오염도 생긴다. MinHash(+LSH)로 **근접 중복**을 묶어 하나만 남기는 것이 표준 단계다. 의미는 같고 표현이 다른 중복은 임베딩 기반 방식이 필요하다([어휘적 vs 의미적 중복 제거](#dedup-semantic-lexical)).

## 그림으로 보기
```mermaid
flowchart LR
  D["문서"] --> S["shingle 집합"]
  S --> H["MinHash 스케치<br/>128개 값"]
  H --> J["스케치끼리 비교 → 자카드 추정"]
```
```mermaid
flowchart TD
  A["수억 문서"] --> M["MinHash 스케치"]
  M --> L["LSH로 후보 쌍 찾기"]
  L --> T["임계값 이상 → 중복 묶음에서 1개만 남김"]
```

## 예시
```python
from datasketch import MinHash
def shingles(s, k=3):
    s = s.lower(); return {s[i:i+k] for i in range(len(s)-k+1)}
def sketch(text, n=128):
    m = MinHash(num_perm=n)
    for sh in shingles(text): m.update(sh.encode())
    return m
sketch(doc1).jaccard(sketch(doc2))   # 0.0~1.0
```
- 두 기사 본문이 0.85 이상이면 같은 글의 재게시로 보고 하나만 학습 데이터에 둔다.
- 교육 소재: 문장 한 개를 조금씩 바꿔 가며 자카드 값이 어떻게 떨어지는지 그래프로 그리기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [쉬글링](#shingling) | 문서를 n-gram 집합으로 만드는 전처리 |
| [MinHash LSH](#minhash-lsh) | 스케치로 후보 쌍을 빠르게 모으는 색인 |
| [어휘적 vs 의미적 중복 제거](#dedup-semantic-lexical) | 표현 겹침 vs 의미 겹침 |
| [자카드 유사도](#jaccard-similarity) | 추정 대상이 되는 지표 |

## 더 읽을거리
- [MinHash (datasketch 문서)](https://ekzhu.com/datasketch/minhash.html) — num_perm·정확도·merge·스킴(직접 읽음, LSH 설명은 미확인).
