# 블록 분할 병렬화

> 사용자×항목 행렬 R을 K×L개 **블록으로 쪼개** 블록마다 다른 기계(mapper)가 기울기 조각을 계산하고, reduce 단계에서 사용자(또는 항목)별로 합쳐 요인 벡터를 갱신하는 분산 학습 방식.

## 쉽게 말하면
수천만 장의 설문지를 한 사람이 채점하면 너무 오래 걸린다. 설문지를 "지역 × 연령대" 칸으로 나눠 팀별로 채점시키고, 마지막에 사람(응답자)별로 점수 조각을 모아 합산하면 된다. 각 팀 책상에는 자기 칸의 설문지와 그 칸에 해당하는 사람들의 정보만 있으면 되니, 전체가 한 책상에 안 올라가도 괜찮다.

## 자세히
(Johnson, "Logistic Matrix Factorization for Implicit Feedback Data", 5절 Scaling Up — PDF를 변환해 확인)
- **배경**: 교대 경사 상승의 각 반복은 모든 요인 벡터의 기울기를 구한다. 기울기(식 5·6)는 "사용자 하나·항목 하나에만 의존하는 항들의 합"이라 MapReduce 패러다임에 잘 맞는다.
- **분할**: R을 K행 × L열 블록으로 나눈다(K ≪ n, L ≪ m이 병렬화 계수). 사용자 행렬 X는 K개, 항목 행렬 Y는 L개 블록으로 나눈다. 한 블록은 최대 n/K명의 사용자와 m/L개 항목만 필요로 하므로, K·L을 골라 각 블록이 메모리에 들어가게 한다.
- **Map 단계**: 같은 블록의 관측 r_ui, 사용자 벡터 x_u, 항목 벡터 y_i를 같은 mapper로 보낸다. 각 쌍 (u, i)에 대해 기울기 조각 v_ui = α·r_ui·y_i − y_i(1+α·r_ui)·exp(·)/(1+exp(·))와 편향 조각 b_ui를 병렬 계산한다.
- **Reduce 단계**: 사용자 반복이면 u를, 항목 반복이면 i를 키로 해 같은 키의 v_ui, b_ui를 같은 reducer로 보내 합산(∂/∂x_u = Σ_i v_ui, ∂/∂β_u = Σ_i b_ui).
- **갱신**: 합산한 기울기로 [AdaGrad](#adagrad-optimizer) 식을 적용해 x_u, β_u를 갱신. 사용자 쪽 → 항목 쪽 순으로 번갈아 한다.
- **규모(논문 주장)**: Spotify에서 4,000만 사용자·2,000만 곡까지 확장해 Discover, Radio, Related Artists 기능을 구동한다고 적었다. 클러스터 크기·시간은 적지 않았다.
- 참고: Hadoop·Spark 같은 프레임워크로 구현할 수 있다고 소개하며, 이런 블록 분할은 다른 잠재 요인 모델에서도 쓰인다고 인용한다(논문 참고문헌 4, 7).

## 그림으로 보기
```mermaid
flowchart TD
    R["R: n×m 희소 행렬"] --> B["K×L 블록으로 분할"]
    B --> M1["Mapper 블록(1,1)<br/>v_ui, b_ui 계산"]
    B --> M2["Mapper 블록(1,2)"]
    B --> M3["Mapper 블록(K,L)"]
    M1 --> Red["Reduce: 사용자 u 별 합산"]
    M2 --> Red
    M3 --> Red
    Red --> Up["x_u, β_u 갱신"]
```
```mermaid
sequenceDiagram
    participant Map as Map(블록)
    participant Red as Reduce(키=사용자)
    Map->>Red: (u, v_ui, b_ui)
    Red->>Red: Σ v_ui, Σ b_ui
    Red-->>Map: 갱신된 x_u(다음 반복)
```

## 예시
n=5,000만 사용자, m=2,000만 곡이라면 K=500, L=200으로 두면 블록당 약 10만 사용자·10만 곡만 메모리에 올리면 된다(수치는 설명용 가정). 블록 수를 늘리면 메모리는 줄지만 shuffle(네트워크) 비용이 늘어난다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 데이터 병렬(미니배치) | 데이터를 나눠 같은 모델 복제본이 학습 |
| 블록 분할(이 글) | 행렬과 요인 벡터를 함께 격자로 분할 |
| [부정 서브샘플링](#negative-subsampling-lmf) | 계산량 자체를 줄이는 근사. 병렬화와 함께 쓰임 |
| [로지스틱 MF](#logistic-mf) | 이 병렬화가 적용된 모델 |

## 더 읽을거리
- [Logistic Matrix Factorization for Implicit Feedback Data (Johnson, 2014)](https://web.stanford.edu/~rezab/nips2014workshop/submits/logmat.pdf) — 5절, PDF를 변환해 확인.
