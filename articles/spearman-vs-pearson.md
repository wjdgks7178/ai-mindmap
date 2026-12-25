# 스피어먼 vs 피어슨

> 피어슨은 두 값의 **직선 관계**를, 스피어먼은 순위로 바꾼 값의 **단조(늘면 늘고 줄면 주는) 관계**를 잰다. 임베딩 노름과 아이템 빈도처럼 한쪽이 극단적으로 치우친 데이터에서는 스피어먼이 더 안전하다.

## 쉽게 말하면
키와 몸무게를 숫자 그대로 비교하면 피어슨, 키 순서와 몸무게 순서가 얼마나 같은지 비교하면 스피어먼이다. 한 명이 비정상적으로 거대해도 순서에서는 그저 "1등" 한 칸이라 결과를 크게 흔들지 못한다.

## 자세히
- **피어슨(r)**: 원래 값 사이의 *선형* 관계. 완전한 ±1은 일직선일 때만 나온다.
- **스피어먼(ρ)**: 각 값을 순위로 바꾼 뒤 피어슨을 계산한 것. 직선이 아니어도 계속 늘거나 줄기만 하면 ±1이 될 수 있다(위키백과 확인).
- **지름길 공식**: ρ = 1 − 6Σd² / [n(n²−1)] (d=순위 차이). **동점이 없을 때만** 정확하다. 동점은 평균 순위(소수 순위)를 주고 순위에 피어슨을 적용한다.
- **이상치**: 스피어먼은 이상치의 영향이 자기 순위 값으로 제한돼 덜 흔들린다.
- **scipy 사용(문서 확인)**: `scipy.stats.spearmanr(x, y)`가 상관계수와 p-value를 준다. 입력이 상수면 nan과 경고. p-value의 점근 근사는 관측이 약 500개 넘을 때 정확하고, 작은 표본은 순열 검정을 권한다.
- **빈도-노름 진단에서**: 아이템 빈도는 멱법칙(소수가 압도적)이라 피어슨이 극소수 인기 아이템에 끌려간다. 그래서 `spearman(빈도, 노름)`을 기본으로 보고, 필요하면 `log(빈도)`와 피어슨을 보조로 쓴다. 단 상관은 인과가 아니다.

## 그림으로 보기
```mermaid
flowchart LR
  D["원래 값 x, y"] --> P["피어슨<br/>직선 관계"]
  D --> R["순위로 변환"] --> S["스피어먼<br/>단조 관계"]
```
```mermaid
flowchart TD
  Q{"데이터 모양?"} -->|"선형·이상치 적음"| P["피어슨"]
  Q -->|"치우침·이상치·곡선 증가"| S["스피어먼"]
  Q -->|"동점 많음"| T["소수 순위로 계산"]
```

## 예시
```python
from scipy.stats import spearmanr, pearsonr
import numpy as np
rho, p = spearmanr(item_freq, emb_norm)
r, _ = pearsonr(np.log1p(item_freq), emb_norm)
print(rho, r)  # 둘이 크게 다르면 소수 인기 아이템이 피어슨을 끌고 간 것
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 피어슨 | 값의 선형성, 이상치에 민감 |
| 스피어먼 | 순위의 단조성, 이상치에 둔감 |
| 켄달 τ | 순위쌍의 일치 비율, 표본 작을 때 대안 |
| [노름 성장](#update-count-norm-growth) | 이 상관으로 확인하려는 현상 |

## 더 읽을거리
- [Wikipedia: Spearman's rank correlation coefficient](https://en.wikipedia.org/wiki/Spearman%27s_rank_correlation_coefficient) — 정의·동점·이상치(직접 읽음).
- [SciPy spearmanr 문서](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.spearmanr.html) — 사용법과 p-value 주의(직접 읽음).
