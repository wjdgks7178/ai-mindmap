# JSONL 스트리밍 읽기

> 큰 JSONL 파일을 **한 줄씩 읽어 즉시 처리하고 버리는** 패턴. 파일 전체를 메모리에 올리지 않아 수 GB 파일도 일정한 메모리로 다룬다.

## 쉽게 말하면
긴 두루마리 편지를 한 번에 펴지 않고 한 줄씩 읽으며 필요한 것만 메모하는 것과 같다. 책상(메모리)이 작아도 얼마든지 긴 편지를 읽을 수 있다.

## 자세히
(jsonlines.org, Claude Message Batches 문서 기준)
- **왜 가능한가**: JSON Lines는 **한 줄이 독립된 JSON 값**이라 레코드를 따로따로 처리할 수 있다. 로그 파일, 유닉스 텍스트 도구, 셸 파이프라인, 프로세스 간 메시지에 적합하다(jsonlines.org).
- **Claude 배치 결과 문서의 권고**: 결과가 클 수 있으므로 **한꺼번에 내려받지 말고 스트리밍으로** 받으라고 한다. `results_url`은 줄마다 `{"custom_id": "...", "result": {"type": "succeeded", ...}}` 형태의 `.jsonl`을 준다.
- **파이썬 패턴**:
  - 파일 객체를 `for line in f`로 순회하면 한 줄씩 읽는다(내부 버퍼링).
  - 줄마다 `json.loads(line)` → 처리 → 저장 → 다음 줄.
  - 압축 파일은 `gzip.open(path, "rt", encoding="utf-8")`로 같은 방식.
- **메모리 팁**: 결과 목록을 리스트에 계속 쌓지 말고 DB 삽입이나 출력 파일 쓰기로 바로 흘려보낸다. 정렬·집계가 필요하면 키만 보관하거나 외부 정렬을 쓴다.
- **오류 격리**: 줄 하나가 깨져도 `try/except`로 그 줄만 기록하고 계속한다(전체 JSON 배열이었다면 하나의 오류로 전부 실패).
- **재개 가능성**: 처리한 줄 번호나 파일 오프셋을 저장해 두면 중단 후 이어서 읽을 수 있다(일반 패턴).
- **병렬화**: 줄 단위가 독립이므로 청크로 나눠 여러 워커에 분배하기 쉽다(주의: 청크 경계는 개행에 맞춘다).
- **한계**: 한 줄이 매우 크면(수십 MB) 그 한 줄은 메모리에 올라온다.

## 그림으로 보기
```mermaid
flowchart LR
    S["디스크/스트림<br/>results.jsonl"] --> R["한 줄 읽기"]
    R --> P["json.loads"]
    P --> H["처리·저장"]
    H --> R
    H --> D["메모리에 누적하지 않음"]
```

## 예시
```python
import json, gzip
with gzip.open("results.jsonl.gz", "rt", encoding="utf-8") as f:
    for n, line in enumerate(f, 1):
        try:
            r = json.loads(line)
        except json.JSONDecodeError:
            log_bad(n); continue
        save(r["custom_id"], r["result"])
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 스트리밍 읽기 | 한 줄씩 처리, 메모리 일정 |
| 전체 로드 | `json.load` — 큰 파일엔 메모리 위험 |
| [JSONL 검증](#jsonl-validation) | 읽기 전에 형식 오류 점검 |
| [결과 순서 비의존](#result-order-independence) | 스트리밍으로 읽어도 키로 결합 |

## 더 읽을거리
- [JSON Lines](https://jsonlines.org/) — 레코드 독립성과 용도(열어서 읽음)
- [Claude Docs: Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing) — 결과 스트리밍 권고(열어서 읽음)
