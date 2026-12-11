# JSONL 압축 보관

> JSONL 파일을 **gzip(`.jsonl.gz`)이나 bzip2(`.jsonl.bz2`)로 압축**해 저장하는 관례. 텍스트 반복이 많은 로그·결과 파일의 용량을 크게 줄이면서도 줄 단위 스트리밍 읽기가 가능하다.

## 쉽게 말하면
이삿짐 박스를 진공 압축팩에 넣어 부피를 줄이되, 필요하면 한 개씩 꺼내 쓸 수 있게 해 두는 것이다. 용량은 줄고 내용은 그대로다.

## 자세히
(jsonlines.org 기준)
- **관례**: 확장자 `.jsonl`, 압축 시 **gzip 또는 bzip2**로 `.jsonl.gz`, `.jsonl.bz2`. MIME 타입 `application/jsonl`은 쓸 수 있으나 **아직 표준화되지 않았다**.
- **요구사항은 압축 전 내용에 적용**: UTF-8(BOM 없음), 줄마다 유효한 JSON(빈 줄 없음), 줄 끝 `\n`([검증](#jsonl-validation)).
- **스트리밍 읽기**: 파이썬 `gzip.open(path, "rt", encoding="utf-8")`로 열어 `for line in f`로 한 줄씩 읽으면 압축을 풀면서 스트리밍한다([스트리밍 읽기](#jsonl-streaming-read)).
- **쓰기**: `gzip.open(path, "wt", encoding="utf-8")`로 줄마다 `json.dumps(obj, ensure_ascii=False, separators=(',', ':')) + "\n"`을 쓴다. 압축 파일에 이어 쓰기(append)는 gzip이 여러 멤버를 연결하는 방식으로 가능한 경우가 있으나 도구마다 지원이 달라 주의(일반 지식).
- **장단점(일반)**: 장점 — 저장·전송 비용 절감, 반복 키가 많은 JSONL은 압축률이 높다. 단점 — 임의 위치 접근이 어렵고(처음부터 풀어야 함), `grep`은 `zgrep`을 써야 한다, CPU 비용.
- **운영 팁**: 큰 결과는 일 단위·배치 단위로 나눠 압축하고 파일 이름에 날짜·배치 ID를 넣는다. 압축 전 무결성 검증을 통과한 뒤에만 원본을 삭제한다. 개인정보 파일은 압축과 별개로 암호화·삭제 정책이 필요하다([배치 데이터 보존](#batch-data-retention)).
- **다른 압축**: bzip2는 압축률이 높지만 느리다는 것이 일반적인 경향(수치 미확인).

## 그림으로 보기
```mermaid
flowchart LR
    J["results.jsonl"] --> Z["gzip"]
    Z --> F["results.jsonl.gz"]
    F --> S["gzip.open rt → 줄 단위 스트리밍"]
    S --> P["처리"]
```

## 예시
```python
import gzip, json
with gzip.open("results.jsonl.gz", "wt", encoding="utf-8") as out:
    for r in records:
        out.write(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n")
with gzip.open("results.jsonl.gz", "rt", encoding="utf-8") as f:
    for line in f:
        obj = json.loads(line)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| .jsonl.gz | gzip 압축된 JSONL |
| .jsonl.bz2 | bzip2 압축 |
| 압축하지 않은 JSONL | 줄 단위 도구로 바로 처리 |
| [JSONL vs JSON 배열](#jsonl-vs-json-array) | 구조의 차이(압축과 별개) |

## 더 읽을거리
- [JSON Lines](https://jsonlines.org/) — 확장자·압축 관례(열어서 읽음)
- [Python json 문서](https://docs.python.org/3/library/json.html) — dumps 옵션(열어서 읽음)
