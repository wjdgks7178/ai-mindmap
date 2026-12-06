# Cybenko 1989

> George Cybenko가 1989년 논문 "Approximation by superpositions of a sigmoidal function"에서, 은닉층 하나짜리 시그모이드 신경망이 충분히 넓으면 컴팩트한 영역의 연속 함수를 원하는 만큼 정확히 근사할 수 있음을 증명한 결과. 보편 근사 정리의 고전이다.

## 쉽게 말하면
레고 블록을 충분히 많이 쓰면 어떤 매끄러운 곡면도 거의 똑같이 만들 수 있다는 것과 같다. 증명은 "블록(시그모이드)이 이만큼이면 된다"를 보장하지만 블록을 어디에 어떻게 쌓을지는 알려주지 않는다.

## 자세히
(위키피디아 Universal approximation theorem 기준)
- **연표**: Cybenko의 엄밀한 증명은 1988년 3월 기술 보고서로 먼저 나왔고, 1989년 12월 논문으로 출판되었다. 같은 시기 Funahashi(1988·1989)는 Kolmogorov–Arnold–Sprecher 정리와 연결해 시그모이드 단일 은닉층이 연속 사상을 근사함을 보였고, 더 깊은 망이 적은 유닛으로 될 수 있음을 언급했다.
- **증명 도구**: Hahn–Banach 정리와 Riesz 표현 정리. "판별 함수(discriminatory function)" 개념을 도입했다.
- **후속**: Hornik·Stinchcombe·White(1989)는 활성함수를 비유계·비단조·불연속·가측으로 확장(Stone–Weierstrass 이용). Hornik(1991)은 특정 활성함수보다 다층 순방향 구조가 보편 근사력을 준다고 주장. Leshno 외(1993)와 Pinkus(1999)는 활성함수가 **다항식이 아닐 때 정확히** 성립함을 보였다.
- **한계**: 존재 정리이며 구성법이 아니다. 필요한 크기도 지정하지 않고, 컴팩트 집합 K에서의 근사만 다룬다(영역 밖 외삽은 다루지 않음).
- 관련: 이 결과는 "넓이"가 임의로 커질 수 있는 설정이다. 깊이가 커지는 설정은 [폭 대 깊이](#width-vs-depth) 참고.

## 그림으로 보기
```mermaid
flowchart LR
    X["입력"] --> H["은닉층 1개<br/>시그모이드 유닛 N개"] --> Y["출력: 근사 함수"]
```

```mermaid
flowchart TD
    A["유닛 수 증가"] --> B["오차 감소"]
    B --> C["컴팩트 영역에서 임의 정밀도"]
```

## 예시
- 사인 곡선을 시그모이드 유닛들의 합으로 근사: 유닛이 늘수록 곡선이 매끄러워진다. 간단한 실습으로 유닛 수를 5, 20, 100으로 바꿔 오차를 비교할 수 있다.
- 교육 포인트: "신경망은 무엇이든 표현할 수 있다"는 말의 정확한 뜻(존재, 영역 한정)을 전달한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Cybenko 1989 | 시그모이드, 은닉층 1개, 폭이 큼 |
| Leshno 1993 | 비다항식이면 충분, 필요충분 |
| Lu 2017 | ReLU, 폭이 제한되고 깊이가 큼 |
| [보편 근사 정리](#universal-approximation) | 상위 개념 |

## 더 읽을거리
- [Universal approximation theorem (Wikipedia)](https://en.wikipedia.org/wiki/Universal_approximation_theorem) — Cybenko·Funahashi·Hornik·Leshno 연표와 한계.
