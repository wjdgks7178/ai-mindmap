# 10-5 규칙과 섭동

> 집계표의 작은 숫자가 개인을 드러내지 않도록 쓰는 두 방식. **10-5 규칙**은 10 미만을 숨기고 나머지를 5 단위로 반올림한다. **섭동(perturbation)**은 모든 칸에 작은 정수 노이즈를 더한다.

## 쉽게 말하면
동네 병원 통계에서 "이 마을 희귀병 환자 1명"이라고 쓰면 누군지 짐작된다. 10-5 규칙은 "10명 미만은 비공개, 나머지는 5명 단위로 어림"으로 가린다. 섭동은 숫자를 조금씩 흔들어 "이 1이 진짜인지 알 수 없게" 만든다.

## 자세히
(영국 ONS의 "Comparison of post-tabular SDC methods" 문서와 Wikipedia "Differential privacy"를 읽고 정리. 문서에 없는 판단은 "제안"으로 표시.)
- **10-5 규칙(ONS 문서)**: 10 미만 빈도는 숨기고 10 이상은 가장 가까운 5의 배수로 반올림. 단순하고 적용 사실을 사용자가 알아보기 쉬워, 이전 발표와의 일관성이나 민감 주제에서 선호될 수 있다. 단점은 **정보 손실**: 5변수 전체 표에서 총 노이즈가 노이즈 임계치 없는 섭동의 약 10배, 칸의 80% 넘게 값이 바뀜. 10 미만은 아예 못 낸다.
- **셀 키 섭동(ONS)**: ① 레코드마다 난수 키 ② 칸의 키 = 그 칸 레코드 키의 합 ③ (칸 값, 칸 키)로 p표를 조회해 정수 p를 얻음 ④ 원래 값에 p를 더함. 같은 레코드 조합은 어느 표에서든 같은 섭동을 받아, 표를 다르게 합쳐 빼는 **차분 공격(differencing)**이 막힌다. 센서스 2021 p표는 256개 키를 쓴다. 0인 칸도 섭동되며, 작은 값을 공개할 수 있다. 단점은 구현이 복잡하고 임계치를 더하면 노이즈가 늘어난다는 점.
- **차분 프라이버시와의 관계**: 카운트에 라플라스 노이즈(규모 1/ε)를 더하는 방식은 ε가 작을수록 보호가 강하지만 노이즈가 커진다. 노이즈 크기는 카운트와 무관해서 작은 카운트일수록 상대 왜곡이 크다(예: ε=0.1이면 오차 규모 약 10).
- 다른 기관 관행(검색 요약이라 원문 미확인): OpenSAFELY는 5 이하 삭제에서 7 이하 삭제 후 반올림으로 이동. 기관마다 임계값이 다르다. 최소 임계값 선택에 통계적 근거가 약하다는 지적도 있다(Wikipedia SDC).
- 제안: 표를 내보낼 때 ① 목적(공개/내부) ② 일관성 필요 ③ 차분 공격 위험을 보고 방식을 고르고, 적용한 규칙을 표에 명시한다.

## 그림으로 보기
```mermaid
flowchart LR
  C["원래 칸 값"] --> T{"10 미만인가"}
  T -- 예 --> S["숨김"]
  T -- 아니오 --> R["5의 배수로 반올림"]
```
```mermaid
flowchart LR
  K["레코드 키 합 = 칸 키"] --> P["p표 조회"]
  V["칸 값"] --> P
  P --> N["값 + p = 공개 값"]
```

## 예시
- 연령×지역 평가 표에서 칸 건수 7이 있으면 10-5는 "비공개", 섭동은 "6 또는 8" 같은 값을 낸다.
- 반올림 예: 23 → 25, 12 → 10.
- 교육: 같은 표를 두 방식으로 가려 보고, 합계가 맞는지·작은 칸이 보이는지 비교한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 10-5 규칙 | 숨김+반올림. 단순하나 손실 큼 |
| 섭동 | 노이즈 더하기. 작은 값 공개 가능, 차분 공격에 강함 |
| [칸 병합](#cell-merge-for-sample-size) | 범주를 합쳐 작은 칸 자체를 없앰 |
| [작은 칸 표시](#crosstab-small-cell-flag) | 값은 두고 신뢰도 경고만 붙임 |

## 더 읽을거리
- [ONS: Comparison of post-tabular SDC methods](https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/populationestimates/methodologies/comparisonofposttabularstatisticaldisclosurecontrolmethods) — 10-5와 섭동의 비교 실험.
- [Wikipedia: Differential privacy](https://en.wikipedia.org/wiki/Differential_privacy) — 라플라스 메커니즘과 ε.
- [Wikipedia: Statistical disclosure control](https://en.wikipedia.org/wiki/Statistical_disclosure_control) — 억제·반올림·한계.
