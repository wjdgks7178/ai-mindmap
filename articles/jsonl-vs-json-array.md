# JSONL vs JSON 배열

> 같은 레코드 묶음을 **한 줄에 하나씩(JSONL)** 저장하느냐, **하나의 큰 `[...]` 배열(JSON)**로 저장하느냐의 차이. JSONL은 스트리밍·이어 붙이기·부분 실패에 강하고, JSON 배열은 한 문서로 표준 도구가 읽기 쉽다.

## 쉽게 말하면
방명록을 한 장짜리 두루마리(JSON 배열)에 쓰면 새 이름을 적으려 두루마리 전체를 풀어야 하지만, 명함 상자(JSONL)에는 명함 한 장만 뒤에 끼우면 된다. 상자는 한 장씩 꺼내 보기도 쉽다.

## 자세히
(jsonlines.org, Python `json` 문서 기준 — 두 형식의 비교는 이 글의 정리이며 jsonlines.org 페이지는 JSON 배열과의 차이를 직접 다루지 않는다)
- **JSONL**: 줄마다 독립된 JSON 값. 로그·파이프라인·프로세스 간 메시지에 적합하고 레코드를 하나씩 처리할 수 있다. 빈 줄 불가, BOM 불가, UTF-8, `\n` 구분.
- **JSON 배열**: `[ {...}, {...} ]` 한 문서. 전체가 하나의 JSON이어야 파싱된다.
- **차이(일반 정리)**:

| 항목 | JSONL | JSON 배열 |
|---|---|---|
| 스트리밍 읽기 | 한 줄씩 쉽게([스트리밍](#jsonl-streaming-read)) | 전체를 읽어야 안전(스트리밍 파서 필요) |
| 이어 붙이기(append) | 파일 끝에 한 줄 추가 | 닫는 `]` 앞에 쉼표·삽입 필요 |
| 부분 오류 | 그 줄만 건너뜀 | 하나가 깨지면 문서 전체가 실패 |
| 사람이 읽기 | 줄마다 한 레코드 | 들여쓰기로 보기 좋게 가능 |
| 도구 호환 | `grep`·`head`·`wc -l` 같은 줄 기반 도구 | 대부분의 JSON 도구·API |
| 최상위 구조 | 레코드 나열 | 배열·객체 어느 것이든 |
| 압축·분할 | 줄 경계로 쉽게 분할 | 분할이 어려움 |

- **배치 API에서**: 배치 결과를 `.jsonl`로 줄마다 `{"custom_id": ..., "result": ...}` 형태로 제공하는 방식은 큰 결과를 스트리밍하기 위한 선택이다(Claude 문서: 결과가 클 수 있어 스트리밍 권장). 요청은 보통 요청 배열로 제출하고, 결과가 줄 단위 파일로 돌아온다.
- **파이썬**: `json.dumps(obj, separators=(',', ':'))`로 한 줄에 쓰고(`ensure_ascii` 기본값은 비ASCII를 이스케이프하고 False로 하면 그대로 출력), `json.loads(line)`로 읽는다.
- **선택 기준**: 대량·스트리밍·누적 기록 → JSONL. 작은 설정·API 응답·한 번에 교환하는 문서 → JSON 배열.

## 그림으로 보기
```mermaid
flowchart LR
    subgraph L["JSONL"]
      L1["{...}"] --> L2["{...}"] --> L3["{...}"]
    end
    subgraph A["JSON 배열"]
      A1["[ {...}, {...}, {...} ]"]
    end
    L --> S["줄 단위 스트리밍·append"]
    A --> W["전체 파싱"]
```

## 예시
JSONL:
```
{"custom_id":"a","result":"..."}
{"custom_id":"b","result":"..."}
```
JSON 배열:
```
[{"custom_id":"a","result":"..."},{"custom_id":"b","result":"..."}]
```
10GB 로그에 새 이벤트를 계속 추가하는 상황은 JSONL이 자연스럽다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| JSONL(NDJSON) | 줄 단위 레코드 |
| JSON 배열 | 한 문서 안의 배열 |
| CSV | 평평한 표, 중첩 불가 |
| [JSONL 검증](#jsonl-validation) | JSONL 특유의 형식 오류 점검 |

## 더 읽을거리
- [JSON Lines](https://jsonlines.org/) — 형식 요구사항(열어서 읽음)
- [Python json 문서](https://docs.python.org/3/library/json.html) — dumps·loads·separators(열어서 읽음)
