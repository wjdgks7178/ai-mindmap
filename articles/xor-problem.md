# XOR 문제

> 두 입력이 서로 다를 때만 1을 내는 XOR 함수를 단층 퍼셉트론이 학습하지 못한다는 사실. 신경망에 은닉층이 필요한 이유를 보여 주는 고전적 예다.

## 쉽게 말하면
점 4개를 종이에 찍고 직선 한 줄로 "같은 편끼리" 나눠 보자. AND·OR은 되는데 XOR은 어떤 직선을 그어도 안 된다. 선을 두 번 긋거나 종이를 접어야(층을 더해야) 한다.

## 자세히
- **진리표**: (0,0)→0, (0,1)→1, (1,0)→1, (1,1)→0. 1인 점끼리 대각선에 있어 직선 하나로 0과 1을 가를 수 없다(선형 분리 불가).
- **역사**: Minsky·Papert의 1969년 『Perceptrons』가 단층 퍼셉트론의 이런 한계를 증명했고 XOR이 대표 예로 거론된다. 다만 비판자들은 이를 "신경망 전체의 한계"로 오독했다고 본다([Perceptrons 책](#perceptrons-book)).
- **해법**: 은닉층을 넣은 [다층 퍼셉트론](#multilayer-perceptron)과 비선형 활성화 함수로 풀 수 있다. 일반적 설명으로, 은닉 뉴런 둘이 각각 OR와 AND 비슷한 역할을 하고 출력이 "OR이면서 AND는 아님"을 계산한다(출처가 직접 서술한 것은 아님).
- **교훈**: 한 층의 선형 모델은 표현력이 제한적이다. 층을 쌓아 새 표현을 만드는 것이 딥러닝의 출발점이다.

## 그림으로 보기
```mermaid
flowchart LR
    A["입력 두 개"] --> H1["은닉 OR 역할"]
    A --> H2["은닉 AND 역할"]
    H1 --> O["출력 OR이고 AND 아님"]
    H2 --> O
```

```mermaid
flowchart TB
    S["단층: 직선 하나"] --> F["XOR 실패"]
    M["다층: 은닉층"] --> OK["XOR 성공"]
```

## 예시
- 교육: 모눈종이에 점 4개를 찍고 직선으로 나눠 보는 5분 활동.
- 실습: 스프레드시트로 은닉 뉴런 2개짜리 XOR 계산을 따라가 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| XOR 문제 | 선형 분리 불가의 대표 예 |
| [조합 폭발](#combinatorial-explosion) | 경우의 수 폭증. 전혀 다른 한계 |
| [과적합](#overfitting) | 학습 데이터에 지나치게 맞는 문제 |

## 더 읽을거리
- [Multilayer perceptron (Wikipedia)](https://en.wikipedia.org/wiki/Multilayer_perceptron) — MLP가 XOR 한계를 넘으려 개발됐다는 서술.
- [Perceptrons (book) (Wikipedia)](https://en.wikipedia.org/wiki/Perceptrons_(book)) — 한계 증명과 오독 논쟁.
