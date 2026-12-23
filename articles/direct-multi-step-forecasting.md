# 직접 다단계 예측

> 미래 H개 시점을 **한 번에 직접 출력**하는 예측 방식. 한 시점씩 예측해 다시 입력으로 되먹임하는 **재귀(자기회귀) 방식**과 달리 반복 호출이 없다. Chronos-Bolt는 분위수 예측을 한 번에 낸다.

## 쉽게 말하면
내일부터 일주일 날씨를 알려 줄 때, "내일 → 그걸 가정하고 모레 → …"로 하루씩 이어 가는 방식(재귀)과, 일주일 치를 한꺼번에 적어 주는 방식(직접)이 있다. 하루씩 이어 가면 앞날의 작은 오차가 뒷날로 쌓이고 시간이 오래 걸린다.

## 자세히
(Chronos 저장소 README의 Chronos-Bolt 설명을 열어 확인, 재귀·직접 비교는 일반 지식에 기반한 해석)
- **Chronos-Bolt(README)**: 원래 Chronos의 **패치 기반 변형**. 과거 문맥을 여러 관측씩 묶은 **패치**로 쪼개 인코더에 넣고, 디코더가 그 표현을 이용해 **분위수 예측을 직접 생성**한다. 즉 미래 여러 시점의 분위수를 한 번의 디코더 통과로 낸다.
- **속도·메모리·정확도 주장(README)**: 같은 크기의 원래 Chronos보다 **최대 250배 빠르고 메모리 효율은 20배**라고 한다. 또 같은 크기에서 **오차가 5% 낮다**는 공지가 있다. 크기: tiny(9M), mini(21M), small(48M), base(205M) 파라미터.
- **재귀와의 차이(해석)**: 원래 Chronos는 토큰을 하나씩 **샘플링해 이어 붙이는** 자기회귀 방식이라([샘플링 확률 예측](#probabilistic-sampling-forecast)) 예측 길이 H와 경로 수에 비례해 디코딩 횟수가 늘고 오차가 앞 토큰 샘플에 의존해 누적될 수 있다. 직접 방식은 한 번에 H개를 내므로 지연이 줄고 구조상 오차 누적이 없다.
- **분위수 직접 출력**: 분위수 수준(예: 0.1~0.9)을 출력 헤드가 직접 내므로 경로 샘플링과 꼬리 추정 불안정이 사라진다. 대신 **시점 간 결합 분포**(경로의 일관성)는 정보를 잃는다(해석).
- **한계(해석)**: 출력 길이 H가 모형 설계에 묶인다. 더 긴 예측은 반복 호출이 필요할 수 있다. 정확한 한계는 모형 카드를 확인한다.
- **참고**: 이 노드의 속도 수치는 README의 주장이며 직접 측정하지 않았다.

## 그림으로 보기
```mermaid
flowchart LR
    C["문맥 패치들"] --> E["인코더"]
    E --> D["디코더 한 번"]
    D --> Q["H개 시점 × 분위수<br/>한꺼번에"]
```
```mermaid
flowchart TD
    R["재귀: t+1 → t+2 → ... → t+H"] --> R1["H번 반복·오차 누적"]
    S["직접: t+1..t+H 동시 출력"] --> S1["1번 호출"]
```

## 예시
```python
import torch
from chronos import BaseChronosPipeline
pipeline = BaseChronosPipeline.from_pretrained("amazon/chronos-bolt-small")
quantiles, mean = pipeline.predict_quantiles(context=torch.tensor(y),
                     prediction_length=12, quantile_levels=[0.1, 0.5, 0.9])
```
(실행해 확인하지는 않은 사용 예시. 정확한 API는 저장소 README를 확인할 것.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 직접 다단계 | H개를 한 번에 출력, 호출 1번 |
| 재귀 다단계 | 한 시점씩 예측해 되먹임, 오차 누적 |
| 패치(patch) | 연속 관측을 묶어 하나의 입력 토큰으로 |
| [샘플링 확률 예측](#probabilistic-sampling-forecast) | 원 Chronos의 자기회귀 샘플링 방식 |

## 더 읽을거리
- [amazon-science/chronos-forecasting](https://github.com/amazon-science/chronos-forecasting) — Chronos-Bolt 설명(README 확인).
