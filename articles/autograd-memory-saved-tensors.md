# 저장된 텐서와 autograd 메모리

> 역전파에 필요한 **순전파의 중간값**(입력·출력)을 autograd가 자동으로 붙들어 두는 것이 **saved tensors**다. 학습 중 GPU 메모리의 큰 몫이 이 중간값(활성값)이며, 배치 크기와 층 수에 **비례해** 늘어난다.

## 쉽게 말하면
요리 중 "소금을 넣기 전 간"을 **나중에 수정할 때 쓰려고** 작은 접시에 떠 두는 것과 같습니다. 접시(저장된 텐서)는 요리를 끝내고 수정까지 마쳐야 치울 수 있어서, 단계가 많고 양이 클수록 주방(GPU) 자리가 모자랍니다.

## 자세히
- **왜 저장하나**(PyTorch 2.16 autograd 노트): x ↦ x²의 미분은 2x이므로 **입력 x를 저장**해야 한다. 내장 연산은 필요한 텐서를 **자동으로 저장**하고, 커스텀 `Function`은 forward에서 `save_for_backward()`로 저장한 뒤 backward에서 `saved_tensors`로 꺼낸다([커스텀 autograd Function](#custom-autograd-function)).
- **들여다보기**: `y.grad_fn`의 `_saved`로 시작하는 속성이 저장된 내용이다. 예: `y = x.pow(2)`이면 `y.grad_fn._saved_self`가 입력이다. 저장된 출력이 같은 저장소를 공유하는 다른 텐서 객체일 수 있지만 문서는 **구현 세부라 의존하지 말라**고 한다.
- **메모리**: 문서는 autograd의 "적극적인 버퍼 해제·재사용"으로 효율적이고, **in-place 연산은 메모리를 크게 줄이는 일이 드물어 대부분 권장하지 않는다**고 한다. 역전파가 끝나면(`retain_graph=False`) 저장된 텐서가 해제되므로, 같은 그래프로 두 번 backward하면 오류가 난다는 취지의 서술이 여러 곳에 있다.
- **규모 어림(직접 계산, 2027-01-02)**: 폭 n=4096, 24층 MLP를 fp32로 학습한다고 가정(층마다 출력 활성값 하나만 저장한다고 단순화).
  - 가중치: 4096²×4B×24 ≈ **1,536 MiB**(배치와 무관).
  - 활성값: 배치 32 → **12 MiB**, 256 → 96 MiB, 2048 → **768 MiB**. 활성값은 **배치 크기에 정비례**한다. 실제 모델은 어텐션 행렬·정규화 중간값 등이 더해져 훨씬 크다.
- **줄이는 방법**: ① **체크포인팅**(`torch.utils.checkpoint`: 일부 중간값을 버리고 backward 때 재계산 — 시간↔메모리 맞교환) ② **saved tensor hooks**(`pack_hook`/`unpack_hook`로 저장본을 디스크·CPU로 옮기기. 문서: pack은 한 번, unpack은 여러 번 호출될 수 있고 일부 최적화가 꺼진다) ③ 혼합 정밀도 ④ 배치 줄이고 [기울기 누적](#batch-gradient-accumulation).
- **추론 때**: `torch.no_grad()`로 계산하면 저장하지 않아 메모리가 크게 준다([requires_grad와 no_grad](#requires-grad-and-no-grad)).

## 그림으로 보기
```mermaid
flowchart LR
  F["순전파: y = f(x)"] --> S["필요한 중간값을 저장(saved tensors)"]
  S --> B["역전파: 저장값으로 dx 계산"]
  B --> R["역전파 끝 → 저장값 해제"]
```
```mermaid
flowchart TD
  M["GPU 메모리 부족"] --> A["배치↓ + 기울기 누적"]
  M --> C["체크포인팅: 재계산으로 절약"]
  M --> H["saved tensor hooks: CPU·디스크로 이동"]
  M --> P["혼합 정밀도: 저장 크기 절반"]
```

## 예시
- 학습 중 CUDA OOM(메모리 부족)이 나면 배치를 절반으로 줄이고 누적 스텝을 2로 올려 같은 유효 배치를 유지.
- 교육: `print(y.grad_fn._saved_self)`로 "저장된 것"을 눈으로 확인하는 실습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 저장된 텐서 | 역전파용 순전파 중간값(활성값 메모리의 주범) |
| 모델 파라미터 메모리 | 배치와 무관한 가중치 자체 |
| 옵티마이저 상태 | Adam 모멘트 등 — 파라미터당 추가 메모리 |
| 체크포인팅 | 저장을 줄이고 재계산으로 메운다 |

## 더 읽을거리
- [Autograd mechanics — PyTorch 2.16 docs](https://docs.pytorch.org/docs/2.16/notes/autograd.html) — saved tensors와 saved tensor hooks.
