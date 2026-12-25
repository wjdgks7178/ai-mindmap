# 임베딩 건강 점검

> 임베딩 건강 점검은 학습된 임베딩 표가 멀쩡한지 몇 가지 수치로 훑어보는 일이다. **노름 분포, 분산, 특이값 스펙트럼(차원 붕괴)** 세 가지를 본다.

## 쉽게 말하면
건강검진의 혈압·혈당·키처럼, 임베딩에도 "정상 범위"가 있다. 모든 아이템이 거의 같은 방향을 가리키거나, 일부 아이템만 터무니없이 크거나, 128차원을 줬는데 실제로는 5차원만 쓰고 있다면 모델은 아프다.

## 자세히
- **① 노름 분포**: 아이템별 ‖e‖ 히스토그램, 인기·빈도와의 상관([스피어먼 vs 피어슨](#spearman-vs-pearson)). 빈도가 낮은데 노름이 큰 아이템, 노름이 0에 붙은 아이템을 찾는다([노름·빈도 진단](#norm-vs-frequency-diagnostic)).
- **② 차원별 분산**: 차원마다 평균·분산이 거의 0이면 그 차원은 죽어 있다.
- **③ 차원 붕괴(dimensional/embedding collapse)**: 임베딩 행렬의 특이값(SVD)을 내림차순으로 그렸을 때 몇 개만 크고 나머지가 0에 수렴하면 붕괴다. 문헌에서 확인되는 정의:
  - 추천 모델을 키워도 성능이 안 오르는 이유가 임베딩 행렬이 *저차원 부분공간*만 차지하기 때문이라고 보고, 임베딩 집합 여러 개를 두는 multi-embedding으로 완화했다(arXiv 2310.04400, 초록 확인).
  - 대조학습 기반 협업 필터링에서도 사용자·아이템 임베딩이 저차원 부분공간만 차지한다는 관찰, 이를 줄이는 비대조 목적 nCL 제안(arXiv 2312.17468, 초록 확인).
- **스칼라 요약 지표**(검색 요약, 정의는 논문별 상이): 정보 풍부도(특이값 합 / 최대 특이값), RankMe·유효 랭크(특이값 분포의 엔트로피). 값이 높을수록 덜 붕괴.
- **참고**: 단순히 차원을 128→64로 줄여서는 붕괴가 해결되지 않는다는 보고가 있다(검색 요약).
- 한 번 점검하고 끝내지 말고 **학습 중 일정 주기마다** 기록해 추세를 본다.

## 그림으로 보기
```mermaid
flowchart TD
  E["임베딩 표<br/>아이템×차원"] --> N["노름 분포"]
  E --> V["차원별 분산"]
  E --> S["SVD 특이값 스펙트럼"]
  N --> R["이상 아이템 목록"]
  V --> R
  S --> R
```
```mermaid
flowchart LR
  A["특이값이 고르게 분포"] --> H["건강"]
  B["소수 특이값만 큼"] --> C["차원 붕괴"]
  C --> M["완화: multi-embedding·비대조 손실"]
```

## 예시
```python
import numpy as np
E = model.item_emb.weight.detach().cpu().numpy()
norms = np.linalg.norm(E, axis=1)
s = np.linalg.svd(E - E.mean(0), compute_uv=False)
p = s / s.sum()
eff_rank = np.exp(-(p * np.log(p + 1e-12)).sum())
print(norms.mean(), norms.std(), eff_rank)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 차원 붕괴 | 소수 방향만 사용 |
| 노름 폭발 | 일부 벡터만 커짐 |
| 과적합 | 학습·검증 성능 차이, 임베딩 모양과 별개 |
| [Xavier 초기화](#xavier-normal-init) | 시작 상태 설계 |

## 더 읽을거리
- [On the Embedding Collapse When Scaling Up Recommendation Models (arXiv 2310.04400)](https://arxiv.org/abs/2310.04400) — 직접 읽음(초록).
- [Towards Mitigating Dimensional Collapse of Representations in CF (arXiv 2312.17468)](https://arxiv.org/abs/2312.17468) — 직접 읽음(초록).
