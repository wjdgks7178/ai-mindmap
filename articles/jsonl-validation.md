# JSONL 검증

> JSONL(JSON Lines) 파일이 **줄마다 올바른 JSON 한 개**인지 제출 전에 확인하는 절차. 빈 줄, BOM, 줄 중간 개행, 잘못된 JSON 같은 오류를 미리 잡아 일괄 작업 실패를 막는다.

## 쉽게 말하면
택배 상자에 물건을 한 칸씩 정해진 방식으로 넣어야 하는데 빈 칸이나 찢어진 포장이 있으면 전체 접수가 거절된다. 보내기 전에 한 칸씩 훑어 문제가 있는 칸만 고쳐 두는 검수 과정이다.

## 자세히
(jsonlines.org, Python `json` 문서 기준)
- **JSON Lines의 세 요구사항(jsonlines.org)**: ① **UTF-8** 인코딩, **BOM을 포함하면 안 된다** ② **각 줄이 올바른 JSON 값** — 객체·배열·`null` 등도 허용되지만 **빈 줄은 안 된다** ③ 줄 끝 구분자는 `\n`(`\r\n`도 앞뒤 공백이 무시되므로 동작). 마지막 줄 끝 구분자는 권장되나 선택.
- **관례**: 확장자 `.jsonl`, 압축은 `.jsonl.gz`·`.jsonl.bz2`, MIME 타입 `application/jsonl`(아직 표준화 전).
- **BOM(Python)**: RFC는 JSON 텍스트 앞의 BOM을 금지하며 `json.dump`는 쓰지 않는다. Python 디코더는 **초기 BOM이 있으면 `ValueError`**(`JSONDecodeError`도 해당)를 낸다. 해결: `utf-8-sig`로 읽어 BOM을 제거.
- **줄 중간 개행**: 한 JSON 값 안에 실제 줄바꿈 문자가 들어가면 그 값이 두 줄로 쪼개져 둘 다 잘못된 JSON이 된다. 문자열 속 줄바꿈은 `\n`으로 **이스케이프**되어야 한다(`json.dumps`가 처리). `indent` 옵션으로 보기 좋게 쓴 JSON을 그대로 한 줄 한 레코드로 쓰면 안 된다 → `separators=(',', ':')`로 한 줄에.
- **오류 위치 파악**: `JSONDecodeError`에 `msg`, `pos`, `lineno`, `colno`가 있다. JSONL에서는 **줄 번호**를 직접 세어 어느 레코드가 문제인지 보고한다.
- **검증 항목(제안)**: ① UTF-8 디코드 성공 ② 시작 BOM 없음 ③ 빈 줄 없음 ④ 각 줄 파싱 성공 ⑤ 최상위 타입이 기대한 것(객체) ⑥ 필수 키·고유 `custom_id` 확인 ⑦ 파일·요청 크기 한도(예: 배치 256MB) ⑧ 오류는 줄 번호와 함께 모아서 보고.

## 그림으로 보기
```mermaid
flowchart TB
    F["JSONL 파일"] --> B{"BOM 있음?"}
    B -->|예| X1["utf-8-sig로 제거 또는 오류"]
    B -->|아니오| L["줄 단위로 읽기"]
    L --> E{"빈 줄?"}
    E -->|예| X2["오류: 줄 번호 보고"]
    E -->|아니오| P{"json.loads 성공?"}
    P -->|아니오| X3["오류: 줄·열 보고"]
    P -->|예| K["스키마·custom_id 검사"]
```

## 예시
```python
import json
errors, seen = [], set()
with open("requests.jsonl", encoding="utf-8-sig") as f:
    for n, line in enumerate(f, 1):
        if not line.strip():
            errors.append((n, "빈 줄")); continue
        try:
            obj = json.loads(line)
        except json.JSONDecodeError as e:
            errors.append((n, f"JSON 오류 열 {e.colno}")); continue
        cid = obj.get("custom_id")
        if cid in seen: errors.append((n, "중복 custom_id"))
        seen.add(cid)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| JSONL 검증 | 줄마다 올바른 JSON인지 |
| JSON 스키마 검증 | 구조·타입 규칙 검사 |
| BOM | 파일 앞의 보이지 않는 표식(금지) |
| [JSONL vs JSON 배열](#jsonl-vs-json-array) | 형식 자체의 차이 |

## 더 읽을거리
- [JSON Lines](https://jsonlines.org/) — 세 요구사항·관례(열어서 읽음)
- [Python json 문서](https://docs.python.org/3/library/json.html) — JSONDecodeError·BOM(열어서 읽음)
