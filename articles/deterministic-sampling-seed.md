# 결정론적 샘플링과 시드

> 확산 모델은 **초기 노이즈를 무작위로 뽑기 때문에 실행마다 다른 이미지**가 나온다. 같은 시드(seed)와 결정론적 샘플러·알고리즘 설정을 쓰면 **같은 결과를 재현**할 수 있다(완전 보장은 아님).

## 쉽게 말하면
주사위를 굴려 시작 위치를 정하는 보드게임과 같다. **주사위 결과(시드)를 기록해 두면** 같은 판을 다시 재생할 수 있다. 다만 주사위 말고도 판 위의 바람(하드웨어 연산 차이)이 있어 가끔 조금 달라진다.

## 자세히
(Hugging Face Diffusers "Reproducibility" 문서 직접 읽음, 2026-12-12. v0.43 기준.)
- **무작위의 원천**: 파이프라인은 `torch.randn`으로 **초기 노이즈 텐서**를 만들며, 이는 매번 다른 시드를 쓴다. 같은 출력을 위해 `Generator`로 난수를 관리한다.
- **CPU Generator 권장**: 재현성이 중요하면 **CPU `Generator`** 를 쓴다. 성능 손실은 보통 미미하고 값이 더 비슷하게 나온다. GPU `Generator`는 장치에서 샘플링하므로 CPU 결과와 달라질 수 있다.
- **시드 설정**: `torch.Generator(device="cpu").manual_seed(0)`. `Generator`는 **상태가 소비·갱신**되므로, 같은 객체로 다시 호출하면 다른 결과가 나온다. 같은 시드가 다시 필요하면 **재시드하거나 새로 생성**한다.
- **결정론적 알고리즘**: PyTorch 결정론적 알고리즘은 느려질 수 있다. `enable_full_determinism()`이 `CUDA_LAUNCH_BLOCKING=1`, `CUBLAS_WORKSPACE_CONFIG=:16:8`, `torch.use_deterministic_algorithms(True)`, cuDNN `deterministic=True`·`benchmark=False`, **TF32 끄기**를 설정한다.
- **한계**: 문서는 "동일 시드에서도 무작위성을 **보장하지는 못한다**"고 명시한다.
- **샘플러와의 관계(일반)**: [DDIM](#ddim)·[확률 흐름 ODE](#probability-flow-ode) 샘플링은 **결정론적**이라 같은 초기 노이즈면 같은 결과에 수렴한다. 반면 매 단계 노이즈를 더하는 조상(ancestral)·SDE 샘플러는 시드가 같아도 단계별 난수에 의존한다.

## 그림으로 보기
```mermaid
flowchart LR
  S["시드 0"] --> G["CPU Generator"]
  G --> N["초기 노이즈"]
  N --> D["결정론적 샘플러"]
  D --> I["같은 이미지(허용 오차 내)"]
```
```mermaid
flowchart TD
  R["재현성 높이기"] --> A["CPU Generator"]
  R --> B["매 호출마다 재시드"]
  R --> C["enable_full_determinism"]
```

## 예시
```python
g = torch.Generator(device="cpu").manual_seed(0)
img = pipe("a red apple", generator=g, num_inference_steps=4).images[0]
```
디자인 반복에서 시드를 고정하고 프롬프트만 바꿔 변화 효과를 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 시드 | 난수 출발점 |
| 결정론적 샘플러 | 같은 노이즈면 같은 궤적 |
| 결정론적 알고리즘(PyTorch) | 하드웨어 연산 순서까지 고정 |
| 온도(LLM) | 다른 맥락의 무작위성 조절 |

## 더 읽을거리
- [Reproducibility — Diffusers 문서](https://huggingface.co/docs/diffusers/using-diffusers/reusing_seeds) — Generator·결정론적 설정, 직접 읽음.
