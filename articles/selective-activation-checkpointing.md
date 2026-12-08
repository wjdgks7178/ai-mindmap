# 선택적 활성값 체크포인팅

> 역전파에 필요한 중간값(활성값)을 연산별로 골라 **저장할 것과 다시 계산할 것**을 나누는 기법. 전부 다시 계산하는 일반 체크포인팅보다 계산 낭비가 적다.

## 쉽게 말하면
이삿짐을 쌀 때 "다시 사기 쉬운 물건은 버리고 새로 사고, 구하기 힘든 물건은 박스에 보관"하는 것과 같다. 일반 체크포인팅은 짐 대부분을 버리고 나중에 다시 사는 방식이고, 선택적 방식은 비싼 것만 골라 보관한다.

## 자세히
(PyTorch checkpoint 문서 기준)
- **정책 함수**: `SelectiveCheckpointContext`, 연산(`OpOverload`), 인자를 받아 `CheckpointPolicy`를 돌려준다.
- **정책 값**: `MUST_SAVE`/`PREFER_SAVE`(순전파 결과를 보관), `MUST_RECOMPUTE`/`PREFER_RECOMPUTE`(버리고 역전파 때 재계산), `MUST_CPU_OFFLOAD`/`PREFER_CPU_OFFLOAD`(CPU로 내렸다가 다시 올림). `MUST_*`는 `torch.compile` 등이 정책을 바꾸지 못하게 한다.
- **API**: `create_selective_checkpoint_contexts(policy_fn_or_list, ...)`가 `context_fn`을 만든다. 연산 리스트를 주면 "그 연산은 저장, 나머지는 재계산"의 약식이다. `checkpoint(..., use_reentrant=False)`와 함께 써야 한다(`context_fn`은 비재진입 모드에서만 지원).
- **트레이드오프**: 더 많이 저장하면 재계산이 줄고 메모리가 늘고, 재계산이 많으면 반대다. 항상 `PREFER_RECOMPUTE`면 일반 체크포인팅과 같다. 반대로 항상 `PREFER_SAVE`는 "체크포인팅 없음"과 같지 않다(기울기에 필요 없는 텐서까지 저장하므로).
- **왜 쓰나(해석)**: 행렬곱처럼 재계산이 비싼 연산은 저장하고, 활성화 함수·드롭아웃 같은 싼 연산은 재계산하는 식이 흔한 선택이다. 대형 모델 학습에서 메모리·속도 균형을 맞추는 수단이다.
- 기반 개념: [활성값 체크포인팅](#activation-checkpointing)이 역방향 모드의 메모리 부담([순·역방향 비교](#reverse-mode-vs-forward-mode-ad))을 계산과 맞바꾸는 방법이고, 이 노드는 그 세밀 버전이다.

## 그림으로 보기
```mermaid
flowchart LR
    F["순전파"] --> D{"정책 함수"}
    D -->|"비싼 연산: 저장"| S["메모리에 보관"]
    D -->|"싼 연산: 버림"| R["역전파 때 재계산"]
    S --> B["역전파"]
    R --> B
```

```mermaid
flowchart TD
    A["전부 저장<br/>메모리 최대, 계산 최소"] --- B["선택적 저장<br/>둘의 중간"] --- C["전부 재계산<br/>메모리 최소, 계산 최대"]
```

## 예시
```python
from torch.utils.checkpoint import checkpoint, create_selective_checkpoint_contexts
import torch
ops_to_save = [torch.ops.aten.mm.default]          # 행렬곱 결과는 저장
ctx = lambda: create_selective_checkpoint_contexts(ops_to_save)
out = checkpoint(block, x, use_reentrant=False, context_fn=ctx)
```
(문서의 API 설명을 바탕으로 쓴 예이며 직접 실행은 하지 않았다: 이 환경에 PyTorch가 없다.)
- 교육 포인트: "메모리를 아끼려면 계산을 더 쓴다"는 모든 시스템 설계의 교환 원리를 보여 주는 사례.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 일반 체크포인팅 | 구간 경계 외에는 다 재계산 |
| 선택적 체크포인팅 | 연산 단위로 저장/재계산/오프로드 선택 |
| 그래디언트 누적(마이크로배치) | 메모리를 배치 크기로 줄이는 다른 방법 |
| 오프로드 | 메모리 대신 PCIe 전송 시간을 쓴다 |

## 더 읽을거리
- [torch.utils.checkpoint 문서(2.15)](https://docs.pytorch.org/docs/2.15/checkpoint.html) — 정책 값, `create_selective_checkpoint_contexts`, `use_reentrant`.
