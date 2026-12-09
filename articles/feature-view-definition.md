# feature view 정의

> 특징(feature)의 대상(엔티티), 이름·자료형, 원본 데이터 소스, 유효 기간을 코드로 **한 번** 선언해 두는 단위. 같은 정의로 학습용(오프라인)과 서빙용(온라인) 특징을 모두 읽어 온다. Feast 용어 기준.

## 쉽게 말하면
학교 급식 메뉴표를 한 번 양식으로 만들어 두면, 영양사 검사용 장부와 식당 벽보가 모두 같은 양식에서 나온다. 두 군데를 따로 손으로 베끼면 한쪽만 틀리는 일이 생긴다. feature view는 그 "한 번 만든 양식"이다.

## 자세히
- **정의**: Feast 문서(2026-12 열람)는 feature view를 데이터 소스에서 온 시계열 특징 데이터의 논리적 묶음이라고 한다. 온라인에서는 `get_online_features`로 읽는 상태 있는 저장, 오프라인에서는 `get_historical_features`로 만드는 상태 없는 조회다.
- **구성 요소**:
  - **엔티티**: 특징이 설명하는 대상(예: driver). 0개 이상. 엔티티가 없으면 타임스탬프만 필요하다.
  - **스키마**: 필드 이름과 자료형. 선택이지만 권장이며, 생략하면 `feast apply` 때 소스 열에서 추론한다.
  - **소스**: BigQuery 테이블 같은 값 저장 위치.
  - **TTL**: 과거 데이터셋을 만들 때 얼마나 거슬러 볼지 한도. 온라인에서는 오래된 값도 반환하되 `OUTSIDE_MAX_AGE` 상태로 표시한다.
  - 그 밖에 `name`, `tags`, `owner` 등 선택 속성.
- **한 번 정의의 의미**: 같은 정의가 학습 데이터(포인트 인 타임 조인)와 서빙 조회에 쓰이므로 [학습-서빙 불일치](#training-serving-skew)를 줄인다. 정의는 git에 두고 변경을 리뷰한다.
- **온디맨드 feature view(알파)**: 기존 특징과 요청 시점 데이터에 파이썬 변환을 적용해 새 특징을 만든다. 같은 로직이 과거 조회와 온라인 조회에 모두 실행되지만 변환은 로컬에서 돌아 서빙엔 맞아도 대규모 오프라인 조회에는 확장성이 낮다고 문서는 적는다.
- **주의**: 이 노드는 Feast 기준이며 다른 특징 저장소(Tecton, Vertex AI Feature Store 등)는 용어와 세부가 다를 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
A["엔티티: driver"] --> V["feature view: driver_activity"]
B["스키마: trips_today, rating"] --> V
C["소스: BigQuery 테이블"] --> V
D["TTL"] --> V
V --> E["학습: get_historical_features"]
V --> F["서빙: get_online_features"]
```

## 예시
```python
driver = Entity(name="driver", join_keys=["driver_id"])
driver_activity_fv = FeatureView(
    name="driver_activity",
    entities=[driver],
    schema=[Field(name="trips_today", dtype=Int64),
            Field(name="rating", dtype=Float32)],
    source=BigQuerySource(table="my-project.my_dataset.driver_activity"),
)
```
이후 `feast apply`로 등록하고, 학습 때는 시점별 조회, 서빙 때는 `driver_id`로 최신값 조회.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| feature view | 특징 묶음의 정의(스키마·소스) |
| [특징 materialization](#feature-materialization) | 정의된 특징 값을 온라인 저장소에 적재하는 실행 |
| 엔티티 | 특징이 설명하는 대상(키) |
| 온디맨드 feature view | 요청 시점에 계산하는 파생 특징 |

## 더 읽을거리
- [Feast: Feature view](https://docs.feast.dev/getting-started/concepts/feature-view) — 구성 요소와 코드 예시
