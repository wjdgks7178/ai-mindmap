# 허용 비율 설계

> 데이터 품질 규칙에서 "전체의 몇 %까지는 어겨도 통과"를 정하는 일(DQDL `with threshold`, GX `mostly`, Deequ `hasCompleteness(_ >= 0.95)` 등). 숫자 하나지만 근거·표본 크기·변화 추적이 없으면 알림이 쓸모없어진다.

## 쉽게 말하면
공장 검사에서 "불량 5% 이하면 출하"라고 정한다. 그런데 100개만 뽑아 검사하면 실제 불량이 4%인 날에도 5%를 넘겨 출하가 막힐 수 있고, 반대로 6%인 날에 통과하기도 한다. 합격선은 "얼마나 엄격하냐"뿐 아니라 "몇 개를 재느냐"와 같이 정해야 한다.

## 자세히
- **도구별 이름**: AWS Glue DQDL은 `with threshold > 0.8`([설명](#dqdl-threshold-expression)), Great Expectations는 `mostly`([설명](#mostly-parameter)), Deequ는 `hasCompleteness("col", _ >= 0.95)` 같은 assertion 함수다. 모두 "만족 비율에 대한 하한선"이다.
- **자동 제안은 출발점일 뿐**: AWS의 Deequ 블로그 예시에서 제약 제안기는 관측된 완결도 51%인 컬럼에 `hasCompleteness("product_description", _ >= 0.51)`("49% 미만 결측")을 제안한다. 관측치를 그대로 하한으로 삼으므로 조금만 흔들려도 실패한다. 블로그도 제안은 "데이터가 올바르다고 가정한 휴리스틱"이니 검토 후 적용하라고 적는다(직접 확인).
- **표본 크기 효과(직접 계산)**: "좋은 행 ≥95%면 통과" 규칙에서 진짜 불량률이 p일 때 통과 확률(이항분포):

| 진짜 불량률 | 100행 | 1000행 |
|---|---|---|
| 3% | 0.92 | 1.00 |
| 4% | 0.79 | 0.95 |
| 5% | 0.62 | 0.54 |
| 6% | 0.44 | 0.10 |

  100행이면 4%(실제론 합격 수준)에도 21% 확률로 실패하고 6%에도 44%가 통과한다. 행이 적은 배치는 규칙이 거의 동전 던지기다. 소규모 테이블은 임계값에 여유를 두거나 건수 기반 규칙을 쓴다.
- **설계 절차(제안)**: ① 최근 N회 배치의 실제 비율 분포를 본다 ② 정상 범위 하단에서 한 칸 아래를 임계값으로 ③ 필수 컬럼(PK·결제 금액)은 1.0, 선택 컬럼만 허용 ④ 사유와 날짜를 규칙 옆에 기록 ⑤ 분기마다 재검토. 허용치를 느슨히 올려서 알림을 끄는 습관은 위험하다.
- **함정**: 임계값이 통과해도 위반 행은 존재한다. 결과에 위반 비율을 계속 기록해 추세를 본다(GX는 통과해도 `unexpected_percent`를 보고함).

## 그림으로 보기
```mermaid
flowchart TD
    H["최근 배치 비율 이력"] --> D["정상 범위 파악"]
    D --> T["하한선 설정 + 근거 기록"]
    T --> R["배치 실행"]
    R --> Q{"통과?"}
    Q -->|아니오| A["알림·원인 조사"]
    Q -->|예| M["위반 비율 추세 기록"]
    M --> V["분기 재검토"]
    V --> T
```

```mermaid
flowchart LR
    S["표본 적음"] --> N["통과 여부가 요동"]
    L["표본 많음"] --> K["진짜 불량률 근처에서 급격히 갈림"]
```

## 예시
- 주문 테이블 `customer_id` 결측: 필수라 `IsComplete`(= 1.0).
- 선택 컬럼 `coupon_code` 결측: 지난 30일 완결도가 0.62~0.71 → `Completeness "coupon_code" > 0.55`처럼 하단 아래로 설정하고 "마케팅 캠페인 영향" 사유를 적는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 허용 비율(threshold·mostly) | 만족 비율의 하한선을 정적으로 정함 |
| [동적 규칙](#dqdl-last-aggregation-functions) | 과거 값 평균 등을 기준선으로 자동 변화 |
| [between 경계](#between-boundary-ambiguity) | 비율이 아닌 값 범위의 끝점 문제 |
| 이상 탐지 | 통계 모델로 변화를 감지. 임계값을 사람이 정하지 않음 |

## 더 읽을거리
- [Test data quality at scale with Deequ (AWS Big Data Blog)](https://aws.amazon.com/blogs/big-data/test-data-quality-at-scale-with-deequ/) — assertion 함수와 제약 제안(직접 확인)
- [DQDL reference (AWS Glue)](https://docs.aws.amazon.com/glue/latest/dg/dqdl.html) — with threshold 문법
