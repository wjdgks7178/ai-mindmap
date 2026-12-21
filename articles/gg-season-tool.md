# gg_season 사용법

> R의 feasts 패키지가 주는 `gg_season()` 함수. 시계열 데이터를 한 줄 코드로 계절 그림(연도별 곡선을 겹친 그림)으로 그려 준다. 짝꿍 `gg_subseries()`는 계절별 부분계열 그림이다.

## 쉽게 말하면
엑셀로 연도별 선을 한 차트에 겹치려면 데이터를 가로세로로 재배열해야 한다. `gg_season`은 시계열 표만 건네면 알아서 "달마다, 해마다"로 겹쳐 그려 준다.

## 자세히
(FPP3 "Seasonal plots" 코드와 feasts 문서의 인자 목록 기준)
- feasts 문서에서 확인한 인자: `y, period, facet_period, max_col, max_col_discrete, pal, polar, labels`. (이번 열람에서는 각 인자의 설명이 잘려 있었다. 아래는 FPP3 예제에서 쓰인 것만 확실하다.)
- **기본형**: `a10 |> gg_season(Cost, labels = "both")` — 항당뇨제 월 매출을 연도별로 겹치고 양쪽에 연도 라벨. `+ labs(y=..., title=...)`로 축·제목.
- **period 인자**: 여러 계절 주기 중 보고 싶은 것을 고른다. 빅토리아 전력 수요에서 `period = "day"`(일), `"week"`(주), `"year"`(연) 세 그림을 각각 그린다. 일 그림에서 서머타임 23·25시간인 날이 보인다(이미 [계절 그림](#seasonal-plot-subseries)에서 다룸).
- **gg_subseries**: `a10 |> gg_subseries(Cost)` — 계절별 작은 그래프와 평균선. 예제는 `scale_x_mixtime(time_breaks = mixtime::years(5L))`로 x축 눈금을 5년 단위로 한다. FPP3 예제에서 `gg_subseries`에 `period` 인자는 쓰이지 않았다.
- 전제: 입력은 `tsibble` 형식(시간 인덱스가 있는 tidy 시계열 표).
- 파이썬에서 비슷한 그림은 pandas로 피벗 후 matplotlib, 또는 `statsmodels.graphics.tsaplots.month_plot` 등(해석, 이번 실행에서 직접 확인 안 함).

## 그림으로 보기
```mermaid
flowchart LR
    T["tsibble 시계열"] --> G["gg_season(y)"]
    G --> P["연도별 겹침 그래프"]
    T --> U["gg_subseries(y)"]
    U --> Q["계절별 작은 그래프"]
```
```mermaid
flowchart TD
    A["period 지정"] --> B["day"]
    A --> C["week"]
    A --> D["year"]
```

## 예시
```r
library(fpp3)
vic_elec |> gg_season(Demand, period = "week") +
  theme(legend.position = "none") +
  labs(y = "MWh", title = "Electricity demand: Victoria")
```
주중과 주말의 하루 곡선 차이가 한눈에 보인다.

## 헷갈리는 것과 비교
| 함수 | 용도 |
|---|---|
| `autoplot()` | 단순 시간 그림 |
| `gg_season()` | 계절 패턴 겹치기 |
| `gg_subseries()` | 계절별 변화 |
| `gg_lag()` | [시차 그림](#lag-plot) |

## 더 읽을거리
- [FPP3: Seasonal plots](https://otexts.com/fpp3/seasonal-plots.html) — gg_season·gg_subseries 예제 코드.
- [feasts: gg_season 레퍼런스](https://feasts.tidyverts.org/reference/gg_season.html) — 인자 목록(설명은 열람 시 불완전).
