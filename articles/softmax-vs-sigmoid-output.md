# softmax와 sigmoid 출력

> 분류 모델의 마지막 층에서 logit(원점수)을 확률로 바꾸는 두 방식. **softmax**는 클래스들이 서로 배타적일 때(정답이 하나) 합이 1인 분포를 만들고, **sigmoid**는 클래스마다 독립적인 0~1 확률을 만들어 **여러 라벨이 동시에 참**일 수 있는 다중 라벨 문제에 쓴다.

## 쉽게 말하면
시험 객관식(정답 하나)은 보기 네 개의 점수를 경쟁시켜 "A 66%, B 24%, C 10%"처럼 합이 100%가 되게 하는 것이 자연스럽다(softmax). 반면 영화 장르 태그는 "액션이면서 코미디이면서 SF"가 모두 참일 수 있어서 각 장르마다 "해당될 확률"을 따로 묻는다(sigmoid). 이때 합이 1일 필요가 없고 합쳐서 2.1이 되어도 된다.

## 자세히
(PyTorch `CrossEntropyLoss`, `BCEWithLogitsLoss` 문서를 읽고 정리, 수치는 직접 계산)
- **softmax**: σ(z)ᵢ = e^{zᵢ} / Σⱼ e^{zⱼ}. 출력이 항상 0~1이고 **합이 1**. 클래스끼리 확률을 나눠 갖는다. logit [2.0, 1.0, 0.1] → [0.659, 0.242, 0.099], 합 1.0.
- **sigmoid**: σ(z) = 1/(1+e^{−z}). 각 logit을 **독립적으로** 0~1로 보낸다. 같은 logit [2.0, 1.0, 0.1] → [0.881, 0.731, 0.525], 합 2.137. logit이 모두 3이면 softmax는 [0.333, 0.333, 0.333], sigmoid는 [0.953, 0.953, 0.953]: 모두 참이라고 말할 수 있다.
- **이진 분류에서는 동치**: 2클래스 softmax는 두 logit의 **차이**에 대한 sigmoid와 같다(1.3과 −0.4의 경우 둘 다 0.8455).
- **손실 함수와 짝**
  - 단일 라벨: `CrossEntropyLoss`는 클래스별 **정규화 전 logit**을 입력으로 받는다(문서: "unnormalized logits"). 클래스 인덱스 타깃이면 LogSoftmax + NLLLoss와 같다. 타깃은 정수 인덱스(long) 또는 같은 모양의 확률 분포이고 `label_smoothing`(0~1)으로 정답을 균일 분포와 섞을 수 있다. 입력에 softmax를 **미리 적용하지 않는다**(문서가 직접 쓰지는 않지만 logit 입력이라는 설명에서 따라 나온다).
  - 다중 라벨: `BCEWithLogitsLoss`는 sigmoid + 이진 교차 엔트로피를 한 번에 계산한다. 문서에 따르면 sigmoid 뒤 BCELoss를 따로 쓰는 것보다 log-sum-exp 기법으로 **수치적으로 더 안정적**이다. 식: lₙ = −wₙ[yₙ log σ(xₙ) + (1−yₙ) log(1−σ(xₙ))]. 클래스마다 별도의 이진 손실이며 타깃은 입력과 같은 모양의 0~1 수.
- **불균형**: `pos_weight`로 양성 예시에 가중을 준다. 1보다 크면 재현율이, 작으면 정밀도가 올라간다. 양성 100·음성 300이면 pos_weight=300/100=3.
- **수치 안정성**: softmax를 식 그대로 계산하면 logit이 1000쯤에서 e^z가 오버플로(직접 확인: 경고 발생). 그래서 프레임워크는 최댓값을 빼거나 log-sum-exp를 쓰는 결합 손실을 제공한다.
- **LLM과의 연결**: 다음 토큰 예측의 출력층은 어휘 전체에 대한 softmax다(배타적: 다음 토큰은 하나). 다중 태깅이나 안전 분류기의 여러 위험 항목은 sigmoid가 적합하다(일반 지식).

## 그림으로 보기
```mermaid
flowchart LR
    L["logits [2.0, 1.0, 0.1]"] --> S["softmax"]
    L --> G["sigmoid (각각)"]
    S --> S1["[0.659, 0.242, 0.099]<br/>합 = 1"]
    G --> G1["[0.881, 0.731, 0.525]<br/>합 = 2.137"]
```

```mermaid
flowchart TB
    Q{"정답이 하나뿐?"}
    Q -- "예 배타적" --> A["softmax + CrossEntropyLoss"]
    Q -- "아니오 여러 개 가능" --> B["sigmoid + BCEWithLogitsLoss"]
    A --> C["예: 다음 토큰, 한 장 사진의 1개 품목"]
    B --> D["예: 영화 장르 태그, 안전 위험 항목"]
```

## 예시
- 고객 문의 분류에서 한 건이 정확히 한 부서로만 가면 softmax 출력층 + CrossEntropy. "환불·배송·불만" 태그가 중복될 수 있으면 sigmoid 출력층 + BCEWithLogits로 각 태그를 독립 임계값(예: 0.5)으로 판정한다.
- 안전 분류기 여러 항목(폭력, 자해, 개인정보)은 동시에 참일 수 있으므로 sigmoid가 자연스럽다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| softmax | 합이 1. 클래스가 경쟁. 한 라벨 |
| sigmoid | 클래스별 독립 확률. 다중 라벨 |
| [혼동 행렬과 F1](#confusion-matrix-f1) | sigmoid 다중 라벨 평가는 라벨별 F1과 평균 방식 선택이 필요 |
| 확률 보정(calibration) | 출력 수치가 실제 빈도와 맞는지. softmax·sigmoid 모두 보정이 필요할 수 있음 |

## 더 읽을거리
- [PyTorch: CrossEntropyLoss](https://docs.pytorch.org/docs/2.16/generated/torch.nn.CrossEntropyLoss.html) — logit 입력, 타깃 형식, label_smoothing
- [PyTorch: BCEWithLogitsLoss](https://docs.pytorch.org/docs/2.16/generated/torch.nn.BCEWithLogitsLoss.html) — 다중 라벨, 수치 안정성, pos_weight
