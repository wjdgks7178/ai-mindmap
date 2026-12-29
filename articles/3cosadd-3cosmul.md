# 3CosAdd와 3CosMul

> 단어 유추 문제 "a : b = c : ?"를 단어 벡터로 푸는 두 가지 공식. **3CosAdd**는 `b − a + c`와 코사인 유사도가 가장 큰 단어를 고르고, **3CosMul**(Levy & Goldberg, 2014)은 코사인 유사도를 곱셈·나눗셈으로 결합해 한 항이 유난히 지배하는 것을 막는다.

## 쉽게 말하면
"한국:서울 = 일본:?"을 풀 때, 서울이 한국과 갖는 관계(수도)를 일본에 적용하는 계산이다. 3CosAdd는 "서울 − 한국 + 일본"이라는 지점을 찾아 가장 가까운 단어(도쿄)를 고른다. 3CosMul은 세 가지 조건("서울과 비슷하고, 일본과 비슷하고, 한국과는 다르다")을 곱해서 한 조건이 크게 틀리지 않게 균형을 맞춘다.

## 자세히
(확인: 이 루틴에서 `gensim` 라이브러리로 GloVe 50차원 벡터(`glove-wiki-gigaword-50`, 위키백과+Gigaword, 어휘 40만 개)를 직접 내려받아 실행. 소형 모델이므로 대형 모델이나 최신 임베딩과는 결과가 다르다. 2026-12-29.)
- **3CosAdd(= vector offset)**: 후보 d 중에서 cos(d, b − a + c)가 최대인 것을 선택. 구현에서는 보통 **질문 단어 a, b, c는 후보에서 제외**한다(아래 [유추의 한계](#analogy-limits) 참조).
- **3CosMul**: cos(d, b)·cos(d, c) / (cos(d, a) + ε)가 최대인 d. 코사인을 [0,1]로 옮겨 곱하므로 한 유사도가 크다고 다른 항을 압도하지 못한다(Levy & Goldberg 2014의 제안을 gensim이 `most_similar_cosmul`로 제공).
- **직접 실행 1**: `king − man + woman` 후보는 3CosAdd가 queen 0.852, throne 0.766, prince 0.759, daughter 0.747. 3CosMul은 queen 0.929, throne 0.882, elizabeth 0.879, princess 0.877. 1위는 같고 점수 눈금이 다르다(곱셈 결합의 점수는 서로 다른 값이다).
- **직접 실행 2 (유추 8문제 맛보기)**: 두 방식 모두 **5/8 정답**이었다.

| 문제 a:b = c:? | 3CosAdd | 3CosMul | 기대 정답 |
|---|---|---|---|
| paris:france = tokyo:? | japan | japan | japan |
| walking:walked = swimming:? | athletics | athletics | swam |
| good:better = bad:? | worse | worse | worse |
| big:bigger = small:? | larger | larger | smaller |
| man:woman = uncle:? | daughter | **niece** | aunt |
| france:paris = italy:? | rome | rome | rome |
| doctor:nurse = man:? | woman | woman | woman |
| china:beijing = japan:? | tokyo | tokyo | tokyo |

  작은 8문제에서 두 방식은 `uncle` 문제의 오답만 다르게 냈다(daughter vs niece). 이 표본으로 어느 쪽이 낫다고 결론낼 수 없다.
- **언제 3CosMul이 낫다고 보고되나**: 원 논문은 대규모 평가에서 3CosMul이 3CosAdd보다 정확도가 높다고 보고했다. 나는 이를 8문제로는 확인하지 못했다(논문 본문은 이 루틴에서 읽지 않았다).
- **주의**: 정답 한 개만 인정하는 평가는 `bigger → larger`처럼 합리적인 오답도 틀린 것으로 센다.

## 그림으로 보기
```mermaid
flowchart LR
  A["a=man"] --> V["b − a + c 계산"]
  B["b=woman"] --> V
  C["c=king"] --> V
  V --> N["코사인이 가장 큰 단어 검색"]
  N --> X["후보에서 a, b, c 제외"]
  X --> R["queen"]
```
```mermaid
flowchart TD
  M["3CosAdd: 벡터 합 → 한 번의 코사인"] --> D1["큰 코사인 항이 점수를 좌우할 수 있음"]
  U["3CosMul: 코사인 곱/나눗셈"] --> D2["항들의 균형을 유지"]
```

## 예시
```python
import gensim.downloader as api
kv = api.load("glove-wiki-gigaword-50")
kv.most_similar(positive=["king","woman"], negative=["man"], topn=3)         # 3CosAdd
kv.most_similar_cosmul(positive=["king","woman"], negative=["man"], topn=3)  # 3CosMul
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 3CosAdd | 벡터 연산 b − a + c의 코사인 |
| 3CosMul | 코사인의 곱·나눗셈 결합 |
| 코사인 유사도 | 두 벡터 방향의 닮음 |
| [단어 유추 산술](#word-analogy-arithmetic) | 상위 개념 |
| [유추의 한계](#analogy-limits) | 질문 단어 제외 등 평가 함정 |

## 더 읽을거리
- [gensim 다운로더 데이터셋 glove-wiki-gigaword-50](https://github.com/piskvorky/gensim-data) — 사용한 벡터 데이터(내려받아 사용, 문서 페이지는 열지 않음).
