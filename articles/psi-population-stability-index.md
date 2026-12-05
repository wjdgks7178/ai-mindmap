# PSI (모집단 안정성 지수)

> 기준 시점과 현재의 **구간별 비율 차이를 하나의 숫자로 요약한 지표**다. 신용평가 모델 모니터링에서 오래 쓰였고, 관행적 신호등 기준 0.1·0.25가 유명하지만 표본 크기와 구간 수를 고려하지 않는다는 비판이 있다.

## 쉽게 말하면
작년과 올해 고객의 연령대 비율표를 나란히 놓고 "전체적으로 얼마나 달라졌나"를 점수 하나로 매기는 것이다. 점수가 0.1보다 작으면 "거의 같다", 0.25를 넘으면 "크게 달라졌다"로 읽는 것이 업계 관행이다. 다만 점수의 눈금이 표본 수와 칸 수에 따라 달라져서, 같은 기준으로 모든 상황을 재면 틀릴 수 있다.

## 자세히
(출처: arXiv 2303.01227 "A critical review of existing and new population stability testing procedures in credit risk scoring"을 PDF에서 텍스트로 추출해 읽고 확인, 그리고 이 세션에서 직접 시뮬레이션. 2026-12-05.)
- **식**: Ψ(q, P) = Σⱼ (Pⱼ − qⱼ) · log(Pⱼ / qⱼ). qⱼ는 개발(기준) 시점 j구간의 비율, Pⱼ는 검토 시점의 비율.
- **관행적 해석(Lewis 제안, 논문 인용)**: Ψ < 0.1 — 큰 변화 없음, 0.1 ≤ Ψ < 0.25 — 작은 변화, Ψ ≥ 0.25 — 큰 변화. 같은 논문은 이 기준이 *통계적 유형 I·II 오류와 무관한 관행*이라고 소개한다(검색 결과의 Journal of Risk Model Validation 요약도 학계 근거가 없다고 지적).
- **비판(논문 인용)**: 해석이 표본 크기와 수준(구간) 수를 고려하지 않는다. PSI의 임계값은 표본이 커질수록 *작아지고*, 구간이 많을수록 *커진다*(구간 비율이 같을 때). 어떤 수준이 한쪽 집단에만 있으면(관측 0) 계산이 깨진다. 적절히 변환한 PSI는 점근적으로 카이제곱 분포를 따르며, 표본·구간 수에 의존하는 임계값 사용이 제안된다.
- **직접 시뮬레이션(변화 없음, 균등 비율의 두 표본)**: 우연히 생기는 PSI의 99백분위

| 구간 수 | n=500 | n=5,000 | n=50,000 |
|---|---|---|---|
| 5 | 0.0528 | 0.0050 | 0.0005 |
| 10 | 0.0898 | 0.0080 | 0.0008 |
| 20 | **0.1461** | 0.0142 | 0.0014 |

  - 변화가 전혀 없어도 구간 20개·표본 500개에서는 PSI가 0.1을 넘을 수 있다(관행 기준으로 "변화 있음"). 반대로 표본이 5만이면 진짜로 작은 변화도 0.0014를 넘기는 순간 우연과 구분되기 시작한다. 즉 **0.1/0.25를 고정 기준으로 쓰면 작은 표본에서는 오경보, 큰 표본에서는 둔감해질 수 있다.**
- **실무 지침(제안)**: ① 구간 경계는 기준 데이터로 고정한다([고정 구간 경계](#fixed-bin-edges)) ② 관행 기준은 *참고 신호등*으로만 쓰고 [정상 분포 기반](#null-distribution-threshold)으로 자기 데이터의 임계값을 구한다 ③ 비율이 0인 구간에는 작은 값(예: 1e-6)을 더하는 보정 규칙을 명시한다(시뮬레이션에서 사용) ④ 큰 변화 한두 칸에 집중되는지 구간별 기여도를 같이 본다.

## 그림으로 보기
```mermaid
flowchart LR
  B["기준 구간 비율 q"] --> F["Σ (P − q) · log(P / q)"]
  C["현재 구간 비율 P"] --> F
  F --> S["PSI 점수"]
  S --> T["0.1 / 0.25 관행 신호등"]
```
```mermaid
flowchart TD
  N["표본 작음 + 구간 많음"] --> A["우연한 PSI 큼 → 오경보 가능"]
  M["표본 큼"] --> B["우연한 PSI 매우 작음 → 민감"]
```

## 예시
```python
import numpy as np
def psi(p, q, eps=1e-6):
    p, q = np.clip(p, eps, None), np.clip(q, eps, None)
    return float(((p - q) * np.log(p / q)).sum())
# 기준 경계를 고정해 비율을 만든 뒤
score = psi(p_today, p_baseline)
state = "안정" if score < 0.1 else "주의" if score < 0.25 else "큰 변화"   # 관행 신호등
```

## 헷갈리는 것과 비교
| 지표 | 특징 |
|---|---|
| PSI | 구간 비율 기반 요약 점수, 관행적 신호등 |
| [JS 발산](#jensen-shannon-divergence) | 0~1로 유계, 대칭적 |
| [L∞ 거리](#l-infinity-distance) | 한 구간 최대 차이 |
| [통계 검정](#statistical-test-vs-distance-threshold) | 우연 여부, 큰 표본에서 과민 |

## 더 읽을거리
- [A critical review of existing and new population stability testing procedures (arXiv:2303.01227)](https://arxiv.org/abs/2303.01227) — PSI 식, 관행 기준, 표본·구간 수 비판(PDF 본문 열어 확인).
- [Coralogix — A practical introduction to PSI](https://coralogix.com/ai-blog/a-practical-introduction-to-population-stability-index-psi) — 실무 개요(검색 결과로만 확인, 본문은 열지 않음).
