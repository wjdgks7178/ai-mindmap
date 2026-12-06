# 기울기 클리핑

> 역전파로 구한 기울기의 전체 크기(노름)가 정한 상한을 넘으면 방향은 그대로 두고 크기만 상한으로 줄이는 기법. [기울기 폭발](#exploding-gradient)을 막는 표준 안전장치다.

## 쉽게 말하면
자동차의 속도 제한 장치다. 운전자(기울기)가 어느 방향으로 가든 상관없지만 속도가 일정 이상 되면 방향은 유지한 채 속도만 제한한다. 갑자기 크게 튀는 한 걸음이 학습을 망치지 못하게 한다.

## 자세히
- **원 논문**: Pascanu·Mikolov·Bengio, "On the difficulty of training Recurrent Neural Networks"(arXiv 2012-11-21 제출, 2013-02-16 개정). 기울기 소실·폭발을 해석적·기하학적·동역학적 관점에서 분석하고, 폭발에는 **기울기 노름 클리핑**, 소실에는 소프트 제약을 제안하고 실험으로 검증했다.
- **동작**: 기울기 g의 노름이 임계값 c를 넘으면 g ← g × c/‖g‖. 방향은 유지되고 크기만 c가 된다.
- **PyTorch 구현**: `torch.nn.utils.clip_grad_norm_(parameters, max_norm, norm_type=2.0, error_if_nonfinite=False, foreach=None)`. 모든 파라미터의 기울기를 하나의 벡터로 보고 총 노름을 계산하며 기울기를 제자리(in-place)에서 수정한다. 반환값은 **클리핑 전** 총 노름이다. `error_if_nonfinite=True`면 총 노름이 NaN·무한이면 오류를 낸다.
- **사용 위치**: `loss.backward()` 후, `optimizer.step()` 전(해석: 일반적 관례).
- **한계**: 소실에는 효과가 없다. 임계값이 너무 작으면 학습이 느려진다. 반환된 노름을 로그로 남기면 폭발 징후를 잡는다(해석).
- **AMP와 함께**: GradScaler를 쓰면 클리핑 전에 `scaler.unscale_(optimizer)`가 필요하다(PyTorch AMP 문서의 관례, 이 글에서는 직접 확인하지 못함).

## 그림으로 보기
```mermaid
flowchart TD
    G["기울기 계산"] --> N["총 노름 계산"]
    N --> Q{"노름 > max_norm?"}
    Q -->|"예"| S["g를 max_norm/노름 배로 축소"]
    Q -->|"아니오"| K["그대로"]
    S --> U["옵티마이저 갱신"]
    K --> U
```

```mermaid
sequenceDiagram
    participant L as loss.backward
    participant C as clip_grad_norm_
    participant O as optimizer.step
    L->>C: 기울기
    C->>O: 크기 제한된 기울기
```

## 예시
```python
loss.backward()
total = torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
optimizer.step()
```
- LLM 파인튜닝 설정에서 max_norm=1.0이 흔한 기본값이다(관례, 해석).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 노름 클리핑 | 전체 크기를 상한으로, 방향 유지 |
| 값 클리핑 | 각 성분을 [-c, c]로 자름(방향이 바뀜) |
| 학습률 감소 | 걸음 크기를 줄임(기울기 자체는 그대로) |
| [기울기 폭발](#exploding-gradient) | 클리핑이 막는 문제 |

## 더 읽을거리
- [On the difficulty of training RNNs (arXiv 1211.5063)](https://arxiv.org/abs/1211.5063) — 클리핑 원 논문.
- [PyTorch clip_grad_norm_ 문서](https://docs.pytorch.org/docs/2.15/generated/torch.nn.utils.clip_grad_norm_.html) — 시그니처와 동작.
