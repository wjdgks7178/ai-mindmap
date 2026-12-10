# tfdv.StatsOptions

> TFDV 통계 계산·검증 설정을 담는 객체. **의미 도메인 통계, 슬라이스, 스키마 기반 예제 검증** 등을 지정한다.

## 쉽게 말하면
계기판을 읽기 전에 "무엇을 어떻게 측정할지" 적어 둔 설정표다.

## 자세히
(TFDV 시작 문서 직접 확인.)
- `enable_semantic_domain_stats=True`: 이미지·텍스트 같은 의미 도메인 통계도 계산.
- `slice_functions=[...]`: 슬라이스별 통계(→ [지정 값 슬라이서](#specified-value-slicer)).
- `schema=schema`: 예제 단위 검증에 쓸 스키마(→ [이상 예제 통계](#anomalous-example-stats)).
```python
options = tfdv.StatsOptions(schema=schema, slice_functions=[slice_fn1])
```
- 옵션 전체 목록은 소스(stats_options.py)에서 확인해야 한다.

## 그림으로 보기
```mermaid
flowchart LR
  O["StatsOptions"] --> S["통계 계산"]
  O --> V["예제 검증"]
  O --> L["슬라이싱"]
```

## 예시
```python
stats_options = tfdv.StatsOptions(slice_functions=[slice_fn1, slice_fn2])
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| StatsOptions | 설정 객체 |
| generate_statistics_* | 통계를 계산하는 함수 |

## 더 읽을거리
- [TFDV: Get started](https://www.tensorflow.org/tfx/data_validation/get_started) — 직접 읽음.
