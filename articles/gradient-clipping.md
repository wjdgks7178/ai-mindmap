# 기울기 클리핑

> 기울기(gradient)의 크기가 정해 둔 상한을 넘으면 **상한에 맞게 줄이는** 기법. 기울기 폭발로 한 스텝에 가중치가 엉뚱한 곳으로 튀거나 NaN이 나는 것을 막는다.

## 쉽게 말하면
내리막길에서 경사가 갑자기 **절벽처럼 가팔라지면** 한 걸음을 크게 내딛다 굴러떨어집니다. 클리핑은 "아무리 가팔라도 한 걸음은 최대 1m"로 **보폭 상한**을 두는 안전장치입니다. 방향은 그대로, 걸음 크기만 줄입니다.

## 자세히
- **배경**: Pascanu·Mikolov·Bengio(2012, arXiv 1211.5063)는 순환 신경망(RNN) 학습이 어려운 이유인 **기울기 폭발·소실**을 분석하고, 폭발에는 **기울기 노름 클리핑**, 소실에는 소프트 제약을 제안했다.
- **노름 클리핑(PyTorch 2.16 문서)**: `torch.nn.utils.clip_grad_norm_(parameters, max_norm, norm_type=2.0, error_if_nonfinite=False, foreach=None)`. 모든 파라미터의 기울기를 **하나의 긴 벡터처럼** 합친 총 노름을 구해, `max_norm`을 넘으면 그 비율로 **제자리(in-place)** 축소한다. 반환값은 **클리핑 전의 총 노름**이다. `error_if_nonfinite=True`이면 총 노름이 NaN·inf일 때 오류를 낸다.
- **수식**: g ← g · min(1, c / ‖g‖). 상한 c 이하면 변화 없음.
- **직접 계산(numpy, 2027-01-02)**: 기울기 g=(30, −40), ‖g‖=50, 상한 c=1.
  - **노름 클리핑** → (0.6, −0.8), 노름 ≈ 1.0. **방향 유지**(0.6, −0.8 = g/‖g‖).
  - **값 클리핑**(각 성분을 [−1,1]로 자름) → (1, −1). 방향이 (0.707, −0.707)로 **바뀐다**. 그래서 보통 노름 클리핑을 쓴다.
- **실무**: 트랜스포머·LLM 학습의 흔한 기본값은 `max_norm=1.0`(관행, 모델마다 다름). 클리핑 전 노름을 **로그로 남겨** 얼마나 자주 잘리는지 본다 — 자주 잘리면 학습률이 너무 크거나 데이터·초기화 문제일 수 있다.
- **순서**: `loss.backward()` → (혼합 정밀도면 스케일 해제) → `clip_grad_norm_` → `optimizer.step()`. fp16 손실 스케일링 중에는 **스케일을 푼 뒤** 클리핑해야 한다([혼합 정밀도 학습](#mixed-precision-training)).
- **한계**: 클리핑은 증상 완화다. 근본 원인(나쁜 초기화, 너무 큰 학습률, 잘못된 데이터)을 고치지 않으면 학습이 느려질 수 있다([NaN·inf 디버깅](#nan-and-inf-debugging)).

## 그림으로 보기
```mermaid
flowchart LR
  G["기울기 g"] --> N["총 노름 ‖g‖ 계산"]
  N --> Q{"‖g‖ > 상한 c?"}
  Q -- "예" --> S["g × c/‖g‖ (방향 유지)"]
  Q -- "아니오" --> K["그대로"]
  S --> U["옵티마이저 갱신"]
  K --> U
```
```mermaid
flowchart TD
  A["노름 클리핑"] --> A1["방향 보존, 크기만 축소"]
  B["값 클리핑"] --> B1["성분별 자름, 방향 왜곡"]
```

## 예시
- `loss.backward(); norm = torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0); log(norm); optimizer.step()`.
- 교육: (30,−40)을 두 방식으로 클리핑해 화살표 방향이 바뀌는지 그려 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 노름 클리핑 | 전체 기울기 크기를 상한에 맞춤, 방향 유지 |
| 값 클리핑 | 각 성분을 [−c,c]로 자름, 방향 왜곡 |
| 학습률 감소 | 모든 스텝을 줄임 — 클리핑은 큰 스텝만 줄임 |
| 가중치 감쇠 | 가중치 크기를 규제 — 기울기와 별개 |

## 더 읽을거리
- [On the difficulty of training recurrent neural networks (arXiv 1211.5063)](https://arxiv.org/abs/1211.5063) — 기울기 폭발과 노름 클리핑 제안.
- [torch.nn.utils.clip_grad_norm_ (PyTorch 2.16)](https://docs.pytorch.org/docs/2.16/generated/torch.nn.utils.clip_grad_norm_.html) — 시그니처와 동작.
