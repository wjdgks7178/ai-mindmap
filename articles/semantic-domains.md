# 의미 도메인

> 의미 도메인(semantic domain)은 TFDV 스키마에서 특징의 **물리적 타입(문자열·정수)** 위에 "이건 자연어/이미지/URL/시간이다"라는 **의미**를 덧붙인 특수 도메인이다. 의미를 알면 그에 맞는 통계와 검증을 할 수 있다.

## 쉽게 말하면
엑셀 칸에 "20261213"이 적혀 있으면 그냥 숫자지만, 칸 서식을 "날짜"로 지정하면 달력으로 비교·정렬할 수 있다. 의미 도메인은 이 "칸 서식" 역할을 한다. 같은 문자열이라도 URL이면 URL답게, 문장이면 문장답게 검사한다.

## 자세히
(`schema.proto`의 의미 도메인 구역(BEGIN~END SEMANTIC-TYPES-PROTOS)과 TFDV 시작 문서를 직접 읽었다.)
- **개념(proto 주석)**: "의미 도메인은 특수한 특징 도메인이다. 예를 들어 문자열 특징이 특정 형식의 시간을 나타낼 수 있다." 프로토콜 버퍼로 정의해 하위 유형·특수화가 가능하다(예: `NaturalLanguageDomain`이 텍스트 언어 정보를 줄 수 있음).
- **지원 목록(proto, Feature의 `domain_info`)**: `NaturalLanguageDomain`, `ImageDomain`, `AudioDomain`, `VideoDomain`, `ContentChunkDomain`, `MIDDomain`(지식그래프 ID), `URLDomain`, `TimeDomain`, `TimeOfDayDomain`. 이와 별개로 `IntDomain`·`FloatDomain`·`StringDomain`·`BoolDomain`·`StructDomain`이 있다.
- **도메인별 설정(proto)**
  - `NaturalLanguageDomain`: `vocabulary` 이름(TFDV 통계 옵션 `vocab_paths`가 어휘 파일로 연결), 커버리지·토큰·시퀀스 길이 제약.
  - `ImageDomain`: 지원 이미지 비율 하한(`minimum_supported_image_fraction`), 디코딩 전 바이트 상한(`max_image_byte_size`).
  - `TimeDomain`: 문자열 형식(strptime의 부분집합) 또는 정수 형식(`UNIX_DAYS`, `UNIX_SECONDS`~`UNIX_NANOSECONDS`).
  - `AudioDomain`·`VideoDomain`·`URLDomain` 등은 설정 필드가 없는 표지(marker)다.
- **통계 계산(문서)**: TFDV는 기본 통계에 더해 의미 도메인(이미지·텍스트 등) 통계도 계산할 수 있다. `StatsOptions`의 `enable_semantic_domain_stats=True`로 켠다.
- **이상과의 연결**: 이미지 도메인에서는 `LOW_SUPPORTED_IMAGE_FRACTION`, `MAX_IMAGE_BYTE_SIZE_EXCEEDED` 같은 이상 유형이 나온다([이상 목록](#anomalies-proto-type-list)).

## 그림으로 보기
```mermaid
flowchart TD
  F["특징: 물리 타입 BYTES·INT"] --> D["domain_info"]
  D --> S["기본 도메인: Int·Float·String·Bool"]
  D --> M["의미 도메인"]
  M --> M1["자연어"]
  M --> M2["이미지"]
  M --> M3["URL·시간"]
```
```mermaid
flowchart LR
  I["이미지 특징"] --> V["ImageDomain 제약"]
  V --> A1["지원 이미지 비율 낮음 → 이상"]
  V --> A2["바이트 크기 초과 → 이상"]
```

## 예시
```python
stats_options = tfdv.StatsOptions(enable_semantic_domain_stats=True)
stats = tfdv.generate_statistics_from_tfrecord(path, stats_options=stats_options)
```
- 이미지 URL 열은 `URLDomain`으로, 상품 설명 열은 `NaturalLanguageDomain`으로 지정해 서로 다른 점검을 붙인다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 물리 타입(FeatureType) | BYTES·INT·FLOAT 같은 저장 형태 |
| 의미 도메인 | 그 값이 무엇을 뜻하는지 |
| [공유 문자열 도메인](#shared-string-domain) | 허용 값 목록을 이름으로 공유 |
| [TFX 스키마 프로토](#tfx-schema-proto) | 이 도메인들이 정의된 구조 |

## 더 읽을거리
- [schema.proto — tensorflow/metadata](https://github.com/tensorflow/metadata/blob/master/tensorflow_metadata/proto/v0/schema.proto) — 의미 도메인 정의(직접 읽음)
- [Get started with TFDV](https://www.tensorflow.org/tfx/data_validation/get_started) — 의미 도메인 통계 옵션(직접 읽음)
