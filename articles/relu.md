# ReLU

> max(0, x). 양수는 그대로, 음수는 0으로 만드는 가장 흔한 활성화 함수(Rectified Linear Unit).

## 쉽게 말하면
수도꼭지가 "양의 방향으로만 열리는" 밸브다. 물이 앞으로 흐르면 그대로 통과시키고, 거꾸로 흐르면 막는다. 단순해서 계산이 빠르고 신호가 잘 전달된다.

## 자세히
- **역사**: 1941년 Alston Householder가 생물 신경망의 수학적 추상으로 사용, 1969년 Fukushima가 계층 신경망의 시각 특징 추출에 사용, 2010년경부터 다시 널리 쓰이기 시작.
- **장점**: 희소 활성화(무작위 초기화 시 은닉 유닛의 약 50%만 0이 아닌 값), 시그모이드 같은 포화 함수보다 [기울기 소실](#vanishing-gradient)이 덜함, 비교와 덧셈뿐이라 효율적, 스케일 불변.
- **죽은 ReLU**: 어떤 뉴런이 거의 모든 입력에 대해 0을 내면 기울기가 흐르지 않아 계속 멈춘다. 학습률이 너무 클 때 자주 생긴다. Leaky ReLU로 완화할 수 있으나 과제에 따라 성능이 떨어질 수 있다.
- **변형**: Leaky ReLU(2013, 음수 구간 작은 기울기 α 0.01~0.3), PReLU(2015, α를 학습), GELU(2016, x·Φ(x), BERT 같은 많은 트랜스포머의 기본), SiLU/Swish(x·sigmoid(x), GELU보다 계산이 가벼움).
- 활성화 함수 전체는 [활성화 함수](#activation-function).

## 그림으로 보기
```mermaid
flowchart LR
    X["입력 x"] --> D{"x > 0 ?"}
    D -- 예 --> A["x 그대로"]
    D -- 아니오 --> B["0"]
```

```mermaid
flowchart LR
    R["ReLU"] --> L["Leaky ReLU"] --> P["PReLU"]
    R --> G["GELU"] --> S["SiLU/Swish"]
```

## 예시
- 은닉층의 기본 선택. 죽은 뉴런이 많다면 학습률을 낮추거나 Leaky ReLU 시도.
- 교육: 종이에 y=max(0,x) 그래프를 그려 "꺾인 직선"임을 보며 비선형을 체감.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ReLU | 음수를 0으로 |
| 시그모이드 | 0~1로 눌러 포화 |
| [softmax](#softmax) | 출력층에서 확률로 변환 |

## 더 읽을거리
- [Rectifier (neural networks) (Wikipedia)](https://en.wikipedia.org/wiki/Rectifier_(neural_networks)) — 역사·장점·변형.
