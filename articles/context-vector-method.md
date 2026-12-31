# 문맥 벡터 방식 (Context vector method)

> 단어의 뜻을 **그 단어 주변에 나타나는 단어들의 빈도 벡터**로 나타내고, 두 언어의 벡터를 시드 사전으로 같은 공간에 옮겨 비교해 번역어를 찾는 방법. "비슷한 문맥에서 쓰이는 단어는 뜻이 비슷하다"는 분포 가설에 기댄다.

## 쉽게 말하면
"크레세르(crecer)"라는 낯선 스페인어 단어 옆에 늘 일자리·경제·정책이 나온다면, 영어에서 그 옆에 비슷한 단어들이 오는 단어(grow, expand)가 번역일 가능성이 높다. 이웃들의 모습으로 신원을 추정하는 방식이다.

## 자세히
(출처: Irvine & Callison-Burch, "A Comprehensive Analysis of Bilingual Lexicon Induction"(Computational Linguistics, 2017) 본문 열람 2026-12-31. 아래 계산 예는 직접 만든 장난감 값.)
- **문맥 벡터 만들기**: 단일 언어 말뭉치에서 각 단어를 M차원 벡터로 나타낸다. 성분 값은 어휘의 각 단어가 그 단어 양옆 **두 단어 창** 안에 나타난 횟수다. 논문은 문맥 벡터의 형태로 빈도 기반 방식을 쓰고 다른 부분에서 더 큰 창도 언급한다.
- **투영**: 외국어 단어의 문맥 벡터를 시드 이중언어 사전을 통해 영어 벡터 공간의 위치로 옮긴다(사전에 있는 이웃 단어만 옮겨진다). 이렇게 얻은 희소한 투영 벡터를 모든 영어 단어의 벡터와 비교해 문맥 유사도 점수를 매긴다. 논문은 코사인 유사도를 쓴다.
- **논문 그림의 예**: 스페인어 crecer는 empleo, extranjero 같은 단어와 함께 나온다. 이 문맥 벡터를 사전을 통해 영어로 투영하면 policy, growth 같은 영어 문맥이 되고, 영어에서 비슷한 문맥을 가진 단어(expand 등)가 번역 후보가 된다.
- **장난감 계산**: 투영 벡터 {policy:3, growth:5, jobs:2}와 영어 expand {policy:3, growth:5, jobs:2} 의 코사인 유사도는 1.0, 문맥이 다른 eat {growth:1, food:6}과는 약 0.13이다(가상 값).
- **역사적 맥락**: 논문 서술에 따르면 최초 형태에서는 두 벡터 공간 사이의 사상에 이중언어 정보를 쓰지 않았고, 이후 Fung & Yee(1998), Rapp(1999)가 작은 시드 사전으로 단어 기반 문맥 벡터를 한 언어 공간에서 다른 쪽으로 투영하는 형식을 썼다. 초기 문헌의 세부 내용(어떤 거리 척도를 썼는지 등)은 출처마다 달라 원 논문으로 확인해야 한다.
- **한계**: 말뭉치가 작거나 비슷한 주제를 다루지 않으면 신호가 약하다. 논문은 저자원 언어에서 합리적 성능에 비교 말뭉치 수백만 단어가 필요하다고 결론짓는다. 시드 사전에 없는 단어는 이웃으로 쓰지 못한다. 다의어는 한 벡터에 의미가 섞인다(일반 지식).
- **계보**: 이 아이디어가 단어 임베딩(word2vec 등)과 두 언어 임베딩 공간 정렬로 이어졌다(일반 지식).

## 그림으로 보기
```mermaid
flowchart LR
    A["스페인어 crecer<br/>이웃 단어 empleo 등"] --> B["문맥 벡터"] --> C["시드 사전으로 영어 공간에 투영"] --> D["영어 단어 벡터와 코사인 비교"] --> E["grow · expand 후보"]
```

```mermaid
flowchart TD
    S["창 크기 2: 양옆 두 단어"] --> V["빈도 벡터"]
    V --> P["투영 → 유사도 점수"]
```

## 예시
```python
import math
def cos(a, b):
    ks = set(a) | set(b)
    d = sum(a.get(k, 0)*b.get(k, 0) for k in ks)
    return d/(math.sqrt(sum(x*x for x in a.values()))*math.sqrt(sum(x*x for x in b.values())))
proj = {"policy": 3, "growth": 5, "jobs": 2}          # crecer의 투영 벡터
print(cos(proj, {"policy": 3, "growth": 5, "jobs": 2}))   # expand → 1.0
```
- 교육: 같은 주제 두 언어 기사에서 어떤 단어의 양옆 두 단어를 표로 세어 보고, 번역 후보와 비교하게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 문맥 벡터 | 주변 단어 빈도로 뜻을 나타냄 |
| 단어 임베딩 | 학습된 조밀한 벡터, 문맥 벡터의 후계 |
| [이중언어 사전 추출](#bilingual-lexicon-extraction) | 문맥 벡터가 쓰이는 과제 |
| 시간 유사도 | 출현 시기 곡선으로 짝을 찾는 별도 신호 |
| TF-IDF | 문서 단위 단어 중요도, 문맥 창과 다름 |

## 더 읽을거리
- [A Comprehensive Analysis of Bilingual Lexicon Induction (2017)](https://direct.mit.edu/coli/article/43/2/273/1569/A-Comprehensive-Analysis-of-Bilingual-Lexicon) — 문맥 벡터 투영 그림과 실험.
