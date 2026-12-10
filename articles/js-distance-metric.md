# Jensen–Shannon distance

> Jensen–Shannon 발산(JSD)에 **제곱근을 씌운 값**. 거리의 수학적 조건(삼각부등식 등)을 만족하는 진짜 거리(metric)다.

## 쉽게 말하면
두 도시의 거리는 A→B와 B→A가 같고 돌아가는 길이 더 짧아지지 않는다. JSD의 제곱근은 확률분포 사이에서 이런 "거리"의 성질을 가진다.

## 자세히
(Wikipedia 직접 확인.)
- JSD(P∥Q)는 P와 Q가 각각 혼합분포 M = ½(P+Q)에서 떨어진 KL 발산의 평균이다. **대칭**이고 항상 유한하다.
- JSD의 **제곱근이 metric**이며 이를 Jensen–Shannon distance라 한다.
- 0에 가까울수록 두 분포가 비슷하다.
- 데이터 드리프트 감지에 JSD를 쓸 때 임계값을 발산으로 줄지 거리로 줄지 명확히 해야 한다(제곱근 차이).
- TFDV 문서는 `jensen_shannon_divergence` 임계값이 수치형과 범주형 모두에서 skew를 감지한다고 안내한다.

## 그림으로 보기
```mermaid
flowchart LR
  P["분포 P"] --> M["혼합 M = (P+Q)/2"]
  Q["분포 Q"] --> M
  M --> J["JSD = KL 평균"]
  J --> D["제곱근 = JS distance"]
```

## 예시
```python
from scipy.spatial.distance import jensenshannon
d = jensenshannon([0.5,0.5,0.0],[0.4,0.4,0.2], base=2)
```
(scipy의 이 함수는 거리(제곱근)를 반환한다는 점은 scipy 문서에서 확인 필요.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| JSD | 발산(제곱 단위) |
| JS distance | JSD의 제곱근, metric |
| KL 발산 | 비대칭, 무한대 가능 |

## 더 읽을거리
- [Wikipedia: Jensen–Shannon divergence](https://en.wikipedia.org/wiki/Jensen%E2%80%93Shannon_divergence) — 직접 읽음.
