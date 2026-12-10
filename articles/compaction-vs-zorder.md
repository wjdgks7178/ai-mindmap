# 컴팩션 vs Z-order

> **컴팩션(bin-packing)** 은 작은 파일을 **크기 기준으로 합치는** 작업이고, **Z-order** 는 비슷한 값을 **같은 파일에 모으는** 작업이다. 목적이 다르다.

## 쉽게 말하면
짐 정리에서 "작은 상자를 큰 상자 몇 개에 합치기"와 "같은 종류의 물건을 같은 상자에 모으기"는 다른 일이다.

## 자세히
(Databricks OPTIMIZE·데이터 스키핑 문서 직접 확인.)
- **bin-packing**: 크기를 기준으로 고르게 합치며 균등화 기준은 저장 크기다. **멱등**([bin-packing](#bin-packing-compaction)).
- **Z-order**: `OPTIMIZE ... ZORDER BY`로 데이터 클러스터링을 개선, 멱등이 아니다. liquid clustering이 없는 Delta 테이블에서 선택 사항(OPTIMIZE 문서).
- 문서 권고: **파티션·ZORDER·기타 레이아웃 대신 liquid clustering**을 권장.
- 두 가지를 다르게 보는 이유: 파일 수 문제는 컴팩션, 필터 스킵 효율은 클러스터링([colocation](#colocation-effect)).

## 그림으로 보기
```mermaid
flowchart TD
  O["OPTIMIZE"] --> B["컴팩션: 파일 크기 균등"]
  O --> Z["ZORDER BY: 값 모으기"]
```

## 예시
스트리밍 테이블: 컴팩션으로 작은 파일 정리, 조회 열 기준 스킵 개선은 Z-order 또는 클러스터링.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 컴팩션 | 파일 수·크기 |
| Z-order | 값의 지역성 |

## 더 읽을거리
- [Databricks: OPTIMIZE](https://docs.databricks.com/aws/en/delta/optimize) — 직접 읽음.
- [Databricks: Data skipping](https://docs.databricks.com/aws/en/delta/data-skipping) — 직접 읽음.
