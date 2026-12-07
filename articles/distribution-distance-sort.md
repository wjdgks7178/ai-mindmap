# Distribution distance 정렬

> Facets Overview에서 두 데이터셋 사이 분포가 가장 다른 특징을 맨 위로 올려 보여 주는 정렬 옵션.

## 쉽게 말하면
특징이 수십 개면 하나씩 다 볼 수 없다. 이 정렬은 "학습과 시험 사이에 가장 다르게 생긴 항목부터" 순서대로 보여 주는 이상 탐지 도우미다. 맨 위 몇 개만 봐도 데이터 문제의 대부분이 드러난다.

## 자세히
(Facets 공식 페이지 기준)
- **위치**: Overview의 "Sort by" 드롭다운에서 "Distribution distance"를 고른다. 비균일성(non-uniformity) 정렬과 함께 쓰는 옵션이다. 
- **효과**: 데이터셋 간 분포 차이가 큰 특징이 위로 올라온다.
- **페이지의 실례**: UCI Census Income의 학습·시험 세트를 비교해 정렬하자 `Target` 라벨이 맨 위로 올라왔고, 학습은 `>50K`, 시험은 `>50K.`(마침표)로 표기가 달라 서로 다른 값으로 취급되고 있음이 드러났다([라벨 표기 불일치](#label-format-mismatch)).
- **어떤 거리인가**: 열람한 페이지에는 거리 척도가 명시돼 있지 않다. TFDV는 범주형에 L∞ 거리, 수치·범주형 모두에 Jensen-Shannon 발산을 비교 척도로 제공한다(TensorFlow 문서). Facets가 같은 척도를 쓴다고 단정하지 말고 코드를 확인해야 한다(해석).
- **주의**(해석): 거리가 크다고 항상 문제는 아니다. 시험 세트가 일부러 다른 분포일 수도 있다. 정렬은 "어디부터 볼지"를 알려 줄 뿐 판단은 사람이 한다.
- 이 정렬 옵션은 [데이터셋 비교 뷰](#dataset-comparison-views)의 핵심 기능이며 코드로 하려면 [TFDV drift 비교기](#tfdv-drift-comparator)와 같은 도구를 쓴다.

## 그림으로 보기
```mermaid
flowchart LR
    F["특징 수십 개"] --> D["분포 거리 계산"] --> S["큰 순 정렬"] --> T["맨 위부터 점검"]
```

```mermaid
flowchart TB
    T1["1위: Target 라벨"] --> P["표기 불일치 발견"]
    T2["2위 이하"] --> O["필요 시 확인"]
```

## 예시
- 새 데이터 배치가 들어올 때마다 정렬 상위 5개만 확인하는 습관.
- 직접 구현: 범주형 특징마다 `max(abs(p[k]-q[k]))`를 계산해 내림차순 정렬.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 분포 거리 정렬 | 차이 큰 특징 먼저 |
| 알파벳 순 | 특징 이름 순 |
| 결측률 정렬 | 비어 있는 비율 순 |
| [비율 기준 비교](#normalized-comparison) | 크기 다른 세트를 공정하게 비교 |

## 더 읽을거리
- [Facets (PAIR-code)](https://pair-code.github.io/facets/) — Sort by Distribution distance 실례
- [Get started with TFDV](https://www.tensorflow.org/tfx/data_validation/get_started) — L∞·JS 비교 척도
