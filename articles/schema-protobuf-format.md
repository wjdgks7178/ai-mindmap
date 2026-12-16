# 스키마 protobuf 형식

> TFDV의 스키마는 **Schema 프로토콜 버퍼(protobuf)**로 저장된다. 텍스트(pbtxt)로 읽고 쓰고 Git으로 관리할 수 있다.

## 쉽게 말하면
스키마를 사람이 읽는 설계도 파일로 두는 것이다. 코드와 같은 방식으로 저장·리뷰·롤백할 수 있다.

## 자세히
TFDV 문서(열람 2026-12):
- 스키마는 `tensorflow_metadata`의 **Schema protocol buffer** 인스턴스이며 표준 protobuf API로 수정할 수 있다. TFDV가 `schema_util.py`에 몇 가지 보조 함수를 제공.
- 예: 피처 항목 — `name`, `value_count{min,max}`, `type`, `domain`, `presence{min_fraction,min_count}`.
- 환경(`default_environment`, `in_environment`, `not_in_environment`), 비교기(`skew_comparator`, `drift_comparator`), 희소 피처(`sparse_feature`) 같은 필드도 같은 형식에 담긴다.
- **관리(제안)**: 텍스트 형식 파일로 저장해 Git에 올리면 변경이 줄 단위 diff로 보여 리뷰가 쉽다([스키마 변경 PR 리뷰](#schema-change-pr-review)). 문서도 자동 생성 스키마를 검토·수정한 뒤 **버전 관리 시스템에 체크인**하라고 한다.
- 주의: 파이썬 코드로 즉석 수정만 하고 파일에 반영하지 않으면 재현이 안 된다.

## 그림으로 보기
```mermaid
flowchart LR
  S["스키마 protobuf"] --> T["pbtxt 텍스트"]
  T --> G["Git 저장"]
  G --> V["검증 파이프라인"]
```
```mermaid
flowchart TD
  F["피처 항목"] --> VC["value_count"]
  F --> PR["presence"]
  F --> DM["domain"]
```

## 예시
```
feature { name: "payment_type" type: BYTES domain: "payment_type"
  presence { min_fraction: 1.0 min_count: 1 } value_count { min: 1 max: 1 } }
```
- 교육 활용: pbtxt를 보며 "이 필드는 무엇을 기대하나" 읽기 연습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| protobuf 스키마 | TFDV 스키마 저장 형식 |
| JSON Schema | 다른 스키마 표준 |
| DB 스키마 | 테이블 구조 정의 |
| [스키마 변경 이력](#schema-version-log) | 버전 관리 |

## 더 읽을거리
- [Get started with TFDV](https://www.tensorflow.org/tfx/data_validation/get_started) — Schema protocol buffer 설명.
