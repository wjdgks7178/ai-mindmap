# ALS 켤레기울기 풀이

> ALS의 각 단계(사용자 하나의 벡터 구하기)를 **정확한 역행렬 대신 켤레기울기(CG) 반복으로 근사**해 가속하는 옵션. `implicit`의 `use_cg`가 이를 켠다(기본 True).

## 쉽게 말하면
정확한 정답을 한 번에 계산하려면 큰 계산이 필요하다. 정답에 점점 가까워지는 짧은 반복 몇 번이면 충분히 좋은 답이 나오고 훨씬 빠르다.

## 자세히
(`implicit` 0.7.3 `cpu/als.py` docstring을 직접 읽음)
- **파라미터**: `use_cg` — "Use a faster Conjugate Gradient solver to calculate factors", 기본값 `True`. `alpha` — 양성 예제에 주는 가중치(구현에서 `alpha != 1.0`이면 신뢰도 행렬에 곱함). `factors`, `regularization`, `iterations`, `calculate_training_loss`, `num_threads`(0이면 코어 수)도 있다.
- **README**: ALS는 Hu 등의 논문과 켤레기울기 관련 논문에 기반, 멀티스레드(Cython·OpenMP), GPU(CUDA) 지원. OpenBLAS/MKL은 스레드 수를 1로 두면 큰 속도 향상이 있다고 권고.
- **원리(해석)**: ALS 한 단계는 대칭 양정치 선형 시스템(XᵀCX+λI)x=b이며, CG는 이런 시스템을 몇 번의 행렬-벡터 곱으로 근사해 푼다. 정확해(촐레스키)보다 요인 수 f가 클 때 이득이 크다.
- **트레이드오프**: 근사라 반복마다 정확도가 약간 낮을 수 있으나 전체 학습 시간이 줄어든다.

## 그림으로 보기
```mermaid
flowchart LR
    A["각 사용자: 선형 시스템 Ax=b"] --> B{"use_cg?"}
    B -->|"True"| C["켤레기울기 몇 번 반복 (근사)"]
    B -->|"False"| D["촐레스키 등 정확해"]
```
```mermaid
flowchart TD
    I["ALS 반복"] --> U["사용자 요인 갱신"] --> V["아이템 요인 갱신"] --> I
```

## 예시
```python
import implicit
model = implicit.als.AlternatingLeastSquares(factors=64, regularization=0.01, alpha=40, use_cg=True, iterations=15)
model.fit(user_item_confidence)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| CG 풀이 | 반복 근사, 빠름 |
| 정확한 풀이(촐레스키) | 정확, 요인 수 크면 느림 |
| [신뢰도 가중 ALS](#confidence-weighted-als) | 알고리즘 자체 |

## 더 읽을거리
- [benfred/implicit (GitHub)](https://github.com/benfred/implicit) — ALS 구현과 옵션.
- [Cholesky decomposition (Wikipedia)](https://en.wikipedia.org/wiki/Cholesky_decomposition) — 정확해 풀이와 비용.
