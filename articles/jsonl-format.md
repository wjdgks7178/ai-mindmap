# JSONL 형식

> JSONL(JSON Lines, 줄 단위 JSON)은 **한 줄에 유효한 JSON 값 하나씩 담는 텍스트 파일 형식**이다. 로그, 대량 요청·응답, 학습 데이터처럼 레코드를 하나씩 처리하는 곳에 쓴다.

## 쉽게 말하면
엑셀 한 행이 하나의 레코드이듯, 파일의 한 줄이 하나의 완결된 JSON 레코드다. 파일 전체를 한꺼번에 읽어 해석하지 않아도 한 줄씩 읽고 바로 처리할 수 있고, 줄을 이어 붙여도 여전히 유효한 파일이다.

## 자세히
(jsonlines.org 공식 설명 직접 확인, 2026-12-10.)
- **세 가지 요건**: ① **UTF-8 인코딩**(바이트 순서 표시 BOM 금지) ② **각 줄이 유효한 JSON 값** — 대개 객체·배열이지만 `null`도 가능하고 **빈 줄은 안 된다** ③ **줄 끝 문자는 `\n`**(`\r\n`도 공백으로 무시되어 허용). 마지막 값 뒤의 줄바꿈은 강하게 권장되며, 있으면 파일의 마지막 바이트여야 한다.
- **관례**: 확장자 `.jsonl`, 압축은 `.jsonl.gz`·`.jsonl.bz2`(스트림 압축 권장). MIME 타입은 `application/jsonl` 정도이나 표준화되지 않았다. 첫 줄의 값을 "값 1"이라 부른다.
- **장점**: 유닉스 텍스트 도구(`head`, `grep`, `wc -l`)와 파이프라인에 잘 맞고, 로그와 프로세스 간 메시지 전달에 알맞다. 이어 붙이기·분할이 쉽다.
- **일반 JSON 배열과 차이**: 큰 JSON 배열은 전체를 파싱해야 하지만 JSONL은 **스트리밍·병렬 처리**가 쉽다. 단점은 줄 안에 개행을 쓰면 안 되어 사람이 읽기 불편하다.
- **AI 작업에서의 쓰임**: ① **배치 API 결과** — Anthropic Message Batches 결과는 줄마다 `custom_id`와 `result`를 담은 `.jsonl`이다 ② **미세조정 학습 데이터**([JSONL 학습 형식](#jsonl-training-format)) ③ 평가 결과·에이전트 실행 로그(runs.jsonl 등).
- **흔한 오류**: 마지막 줄 쉼표, 줄 중간 줄바꿈, 빈 줄, 작은따옴표 사용. 한 줄에 객체 둘을 붙이는 것도 안 된다.

## 그림으로 보기
```mermaid
flowchart TD
  F["data.jsonl"] --> L1["줄 1: JSON 객체"]
  F --> L2["줄 2: JSON 객체"]
  F --> L3["줄 3: JSON 객체"]
  L1 --> P["한 줄씩 읽어 처리"]
  L2 --> P
  L3 --> P
```
```mermaid
flowchart LR
  A["JSON 배열 파일<br/>전체 로드 필요"] --> X["메모리 부담"]
  B["JSONL 파일<br/>줄 단위"] --> Y["스트리밍 처리"]
```

## 예시
```
{"custom_id":"doc-1","result":{"type":"succeeded"}}
{"custom_id":"doc-2","result":{"type":"expired"}}
```
```python
import json
with open("results.jsonl", encoding="utf-8") as f:
    for line in f:
        rec = json.loads(line)   # 한 줄 = 한 레코드
```
`wc -l results.jsonl`로 레코드 수를 바로 센다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| JSONL | 줄마다 JSON 값, 스트리밍에 적합 |
| JSON 배열 | 한 문서에 `[ ... ]`, 전체 파싱 필요 |
| CSV | 평평한 표, 중첩 구조 표현이 약함 |
| [custom_id 매칭](#custom-id-matching) | 배치 결과 줄을 요청과 짝짓는 방법 |

## 더 읽을거리
- [JSON Lines (jsonlines.org)](https://jsonlines.org/) — 요건·관례, 직접 읽음.
- [Batch processing (Anthropic)](https://docs.anthropic.com/en/docs/build-with-claude/batch-processing) — 배치 결과가 .jsonl, 직접 읽음.
