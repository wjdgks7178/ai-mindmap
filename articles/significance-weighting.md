# 유의성 가중

> 유의성 가중(significance weighting)은 두 사용자(또는 아이템)가 **공통으로 평가한 항목 수 n이 기준 x보다 적으면** 유사도에 n/x를 곱해 줄이는 보정이다. 우연히 높게 나온 유사도를 믿지 않기 위한 장치다.

## 쉽게 말하면
두 사람이 같이 본 영화가 딱 2편인데 둘 다 5점을 줬다고 "취향 쌍둥이"라 단정하면 안 된다. 같이 본 게 200편인데 취향이 맞는 사람보다 믿을 근거가 훨씬 약하다. 근거가 적을수록 점수를 깎아서 반영한다.

## 자세히
- **문제**: 피어슨 등 유사도는 공통 평가 항목이 매우 적으면 극단값(±1)이 쉽게 나온다. 신뢰도가 낮은 이웃이 예측을 좌우하게 된다.
- **해법(Lathia의 정리, 본문 직접 읽음)**: Herlocker 외(1999)가 도입했다. 공통 평가 수 n이 임계값 x보다 작으면 유사도에 **n/x**를 곱한다. 공통 항목이 많을수록 유사도가 믿을 만해진다는 점을 반영하며 예측력에 긍정적 효과가 있다고 서술한다.
  - 임계값 x: 검색 요약에서 50이 흔히 인용되나(예: "공통 평가 50개 미만이면 절감") 원논문을 직접 확인하지 못했다. **x는 데이터에 따라 조정할 하이퍼파라미터**로 취급한다.
  - 같은 정리에서 *제약 피어슨*(사용자 평균 대신 평점 척도의 중간값을 사용)도 함께 소개된다. 변형으로 분산 가중(Yu 외 2001: 커뮤니티 평가 분산이 큰 항목에 가중)도 있다.
- **수식**: sim′ = sim × min(n, x)/x.
- **효과**: 이웃 선택에서 우연한 높은 유사도 후보가 뒤로 밀린다.
- **유사한 아이디어**: 축소(shrinkage) sim′ = sim × n/(n+λ). 연속적으로 줄여 임계값이 필요 없다.
- **주의**: 임계값이 너무 크면 희소한 데이터에서 모든 유사도가 눌려 이웃이 사라진다.

## 그림으로 보기
```mermaid
flowchart LR
  P["유사도 계산"] --> C{"공통 평가 수 n ≥ x?"}
  C -->|"예"| K["그대로 사용"]
  C -->|"아니오"| W["× n/x 로 감쇠"]
  W --> N["이웃 선정"]
  K --> N
```
```mermaid
flowchart TD
  A["공통 2편, 유사도 1.0"] --> B["×2/50 = 0.04"]
  C["공통 200편, 유사도 0.6"] --> D["그대로 0.6"]
  B --> E["신뢰 높은 이웃이 우선"]
  D --> E
```

## 예시
```python
def sig_weight(sim, n, x=50):
    return sim * min(n, x) / x
print(sig_weight(1.0, 2), sig_weight(0.6, 200))  # 0.04, 0.6
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 유의성 가중 | n<x일 때 n/x로 선형 감쇠 |
| 유사도 축소 | n/(n+λ)로 연속 감쇠 |
| 이웃 수 제한(k-NN) | 몇 명을 쓸지의 문제 |
| [조정 코사인](#adjusted-cosine) | 척도 차이 보정, 이 글은 신뢰도 보정 |

## 더 읽을거리
- [Lathia, Computing Recommendations with Collaborative Filtering](https://nlathia.github.io/papers/lathia_computingrecs08.pdf) — 유의성 가중·제약 피어슨·분산 가중 정리(직접 읽음).
- [Herlocker 외(1999) An algorithmic framework for performing collaborative filtering](https://experts.umn.edu/en/publications/an-algorithmic-framework-for-performing-collaborative-filtering/) — 원논문 서지(본문 미열람).
