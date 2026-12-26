# 직교 Procrustes 정렬

> 점들의 모양(거리·각도)은 그대로 둔 채 **회전·반사만으로** 한 벡터 공간을 다른 공간에 최대한 겹치게 맞추는 선형 변환 `R`을 구하는 방법. 옛 임베딩 모델과 새 임베딩 모델의 공간을 맞출 때 쓴다.

## 쉽게 말하면
같은 도시를 그린 두 지도가 있는데 하나는 북쪽이 위, 다른 하나는 옆으로 돌아가 있다. 지도를 늘리거나 찌그러뜨리지 않고 돌려 보기만 해서 가장 잘 겹치는 각도를 찾는 것이 Procrustes 정렬이다. 거리 관계가 보존되므로 "비슷한 것끼리 가깝다"는 성질이 깨지지 않는다.

## 자세히
- **문제 정의**(SciPy `orthogonal_procrustes` 문서 v1.18.0 직접 읽음, 2026-12): 같은 모양의 행렬 A, B가 있을 때 `‖A·R − B‖_F`(프로베니우스 노름)를 최소화하는 직교행렬 R(`RᵀR = I`)을 찾는다. 반환값은 R과 scale(= AᴴB의 특이값 합). 회전·반사만 쓰고 **크기 조절·평행이동은 하지 않는다**. 해법은 AᴴB의 특이값 분해(SVD)에 기초하며 참고문헌은 Schönemann(1966)이다(문서에 절차 설명은 없음 — SVD 사용은 scale 정의로부터의 이 지도 추론).
- **임베딩 정렬에 쓰기**: 같은 텍스트 N개를 옛 모델과 새 모델로 각각 임베딩해 행렬 A(옛), B(새)를 만들고(차원이 같아야 함), R을 학습한다. 이후 새 모델 질의 벡터에 `R`의 역(직교이므로 전치)을 곱해 옛 인덱스와 비교하는 식으로 **재색인 없이 임시 호환**을 얻을 수 있다.
- **역사적 사례**: Conneau 외 "Word Translation Without Parallel Data"(arXiv 1710.04087, ICLR 2018)는 언어별로 따로 학습한 단어 임베딩 공간을 정렬해 병렬 데이터 없이 이중언어 사전을 만들었다(초록 확인; 초록엔 Procrustes 언급이 없어 이 글에선 방법 세부를 확인하지 못했다).
- **한계**: 두 모델 공간이 "회전 관계"에 가까울 때만 잘 맞는다. 서로 다른 모델은 구조가 달라 오차가 남는다 → 정렬 후 반드시 검색 품질(recall@k)을 재측정한다. 차원이 다르면 직교 Procrustes를 바로 쓸 수 없다(패딩·사영 필요).

## 그림으로 보기
```mermaid
flowchart LR
  T["같은 텍스트 N개"] --> A["옛 모델 임베딩 A"]
  T --> B["새 모델 임베딩 B"]
  A --> S["SVD로 R 계산<br/>min ‖A·R − B‖"]
  B --> S
  S --> R["직교 행렬 R"]
  R --> U["새 질의 × Rᵀ → 옛 인덱스 검색"]
```

## 예시
```python
import numpy as np
from scipy.linalg import orthogonal_procrustes
R, scale = orthogonal_procrustes(A_old, B_new)   # A_old, B_new: (N, d)
q_in_old_space = q_new @ R.T                      # 직교 R이므로 R^-1 = R^T
```
이 방식으로 3,000개 쌍으로 R을 학습한 뒤 검증셋 recall@10이 원래의 몇 %인지 확인하고, 충분하지 않으면 전체 재색인한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 직교 Procrustes | 회전·반사만. 거리 보존 |
| 일반 선형 회귀 어댑터 | 임의의 선형 변환. 더 유연하나 거리 왜곡 가능 |
| 전체 재색인 | 가장 정확하나 비용 큼 |
| [모델 간 정렬](#cross-model-alignment) | 이 방법이 속한 상위 문제 |

## 더 읽을거리
- [scipy.linalg.orthogonal_procrustes](https://docs.scipy.org/doc/scipy/reference/generated/scipy.linalg.orthogonal_procrustes.html) — 정의와 예제.
- [Word Translation Without Parallel Data (arXiv 1710.04087)](https://arxiv.org/abs/1710.04087) — 임베딩 공간 정렬의 대표 응용.
