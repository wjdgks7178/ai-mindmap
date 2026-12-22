# 점 이상

> 나머지 데이터 전체와 비교해 **개별 관측 하나가** 정상 범위에서 벗어난 이상. 이상 탐지 연구의 대부분이 다루는 가장 단순한 유형이다.

## 쉽게 말하면
평소 커피값 4~6천 원을 쓰던 사람의 카드 내역에 갑자기 300만 원짜리 결제가 하나 찍힌 경우다. 그 한 건만 봐도 튄다.

## 자세히
(Chandola, Banerjee & Kumar, "Anomaly Detection: A Survey", ACM Computing Surveys 41(3), 2009, §2.2.1)
- **정의**: 한 데이터 인스턴스가 나머지 데이터에 비해 이상이면 점 이상(point anomaly).
- **조건**: 어떤 데이터에서든 생길 수 있다(점들이 서로 관련 없어도 됨).
- **예(논문)**: 한 사람의 카드 거래에서 지출액이라는 특징 하나만 볼 때, 평소 범위보다 매우 큰 금액.
- **탐지 방법**: [Z-점수](#z-score-anomaly), [수정 Z-점수](#modified-z-score-mad), [Grubbs](#grubbs-test)처럼 값의 분포에서 멀리 떨어진 점을 찾는다.
- **관계**: 점 이상도 **맥락**을 넣어 보면 맥락 이상이 될 수 있다(논문). 7월 30°C는 정상이고 1월 30°C는 이상.

## 그림으로 보기
```mermaid
flowchart LR
    D["데이터 분포"] --> N["정상 영역"]
    P["개별 값 하나"] -->|"영역 밖"| A["점 이상"]
```
```mermaid
flowchart TD
    T["이상 유형 3가지"] --> A["점 이상"]
    T --> B["맥락 이상"]
    T --> C["집단 이상"]
```

## 예시
```python
import numpy as np
amount = np.array([4.5, 5.1, 6.0, 4.8, 300.0])   # 만 원
z = (amount - amount.mean()) / amount.std()
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 점 이상 | 값 하나가 전체에서 튐 |
| [맥락 이상](#contextual-vs-behavioral-attributes) | 특정 맥락에서만 이상 |
| [집단 이상](#collective-anomaly) | 묶음으로 이상 |

## 더 읽을거리
- [Anomaly Detection: A Survey (Chandola 등, 2009)](https://arindam.cs.illinois.edu/papers/09/anomaly.pdf) — 세 유형의 정의.
