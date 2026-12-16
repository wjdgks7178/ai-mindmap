# 역정규화 (action de-normalization)

> 모델이 낸 **정규화된 행동값**(예: −1~1)을 **로봇 데이터셋 고유의 실제 단위**(미터·라디안·그리퍼 비율)로 되돌리는 마지막 변환.

## 쉽게 말하면
요리 레시피를 "소금 0.3 스푼 단위 비율"로 외웠다면 실제 냄비 크기에 맞춰 "소금 1.5g"으로 환산해야 한다. 모델 출력이 비율이라면 역정규화가 현장 단위 환산이다.

## 자세히
- 서로 다른 로봇 데이터셋은 단위·범위가 다르다. 학습 전에 데이터셋별 통계(예: 1~99 백분위)로 행동을 정규화하면 한 모델이 여러 데이터셋을 함께 학습할 수 있다. [256구간 토큰화](#action-tokenization-256-bins)도 같은 백분위로 구간을 만든다(OpenVLA 논문).
- 추론에서는 모델 출력을 **어느 데이터셋의 통계로 되돌릴지** 알려 줘야 한다. OpenVLA README는 `vla.predict_action(**inputs, unnorm_key="bridge_orig", do_sample=False)`처럼 `unnorm_key`를 넘긴다(README 2026-12-16 확인; 내부에서 어떤 통계를 쓰는지는 README에 설명 없음).
- 파인튜닝 시 데이터셋 이름을 `bridge_orig`로 바꾸라는 주의가 README에 있다. 키가 맞지 않으면 런타임 오류가 날 수 있다.
- 흔한 실수: 다른 로봇의 `unnorm_key`를 쓰면 이동량 크기가 틀어져 로봇이 과하게 움직이거나 거의 안 움직인다(일반적 위험, 이 문서에서 직접 실험하지 않음).

## 그림으로 보기
```mermaid
flowchart LR
  M["모델 출력<br/>정규화 값"] --> D["역정규화<br/>데이터셋 통계 적용"]
  D --> A["실제 행동<br/>m·rad·그리퍼"]
  A --> R["로봇 컨트롤러"]
  K["unnorm_key<br/>데이터셋 이름"] --> D
```

## 예시
```python
action = vla.predict_action(**inputs, unnorm_key="bridge_orig", do_sample=False)
robot.act(action)
```
- 자기 로봇 데이터로 파인튜닝했다면 그 데이터셋 이름을 `unnorm_key`로 쓴다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 정규화 | 학습 전 값 범위 맞춤 |
| 역정규화 | 추론 후 실제 단위로 복원 |
| 토큰 복원(detokenize) | 번호→구간 대표값; 그 뒤 역정규화 |

## 더 읽을거리
- [OpenVLA GitHub](https://github.com/openvla/openvla) — `predict_action`·`unnorm_key` 사용 예.
- [OpenVLA 논문](https://arxiv.org/abs/2406.09246) — 백분위 기반 구간화.
