# custom_id 작명 규칙

> 배치 요청마다 붙이는 `custom_id`를 **원본 데이터와 추적 가능하게** 짓는 규칙. 결과가 순서 없이 돌아오므로 이 이름이 결과와 요청을 이어 주는 유일한 열쇠다.

## 쉽게 말하면
택배 송장 번호가 없으면 도착한 상자가 누구 것인지 알 수 없다. 요청마다 붙이는 이름표가 곧 송장 번호이므로 "어떤 원본 행에서 왔는지" 알아볼 수 있게 짓는다.

## 자세히
(Claude Message Batches 공식 문서 기준)
- **형식 제약**: 배치 요청마다 **고유한** `custom_id`가 필요하다. **1~64자**, 영문자·숫자·하이픈·밑줄만 허용(정규식 `^[a-zA-Z0-9_-]{1,64}$`).
- **역할**: 결과는 어떤 순서로도 돌아올 수 있으므로(문서: "결과가 요청 생성 순서와 일치하지 않을 수 있다") 요청과 결과를 맞추려면 **항상 `custom_id`**를 쓰라고 문서가 말한다([순서 비의존 설계](#result-order-independence)).
- **작명 패턴(제안)**:
  1. **원본 키 포함**: `doc-000123`, `ticket-88213` — 원본 DB의 기본키를 그대로
  2. **작업 종류 접두어**: `summ-doc-000123`, `cls-doc-000123` — 같은 문서에 여러 작업
  3. **버전·실행 표식**: `v3-summ-doc-000123` 또는 `20261211-…` — 재실행 시 충돌 방지
  4. **긴 키는 해시**: 64자를 넘으면 `sha1` 앞부분 12~16자를 쓰고 원본 키는 별도 매핑 테이블에 보관
  5. **금지**: 개인정보(이메일, 이름)를 이름표에 직접 넣지 않는다(로그·결과에 그대로 남는다).
- **결정적(deterministic) 생성**: 같은 입력에서 항상 같은 이름이 나오게 하면 재제출·중복 제거가 쉽다.
- **고유성 검증**: 제출 전 중복 검사(배치 안에서 고유해야 함).
- **결과 처리**: 결과의 `custom_id`로 원본 행을 찾아 저장하고, `succeeded`·`errored`·`canceled`·`expired` 상태별로 분기([부분 재시도](#partial-batch-retry)).

## 그림으로 보기
```mermaid
flowchart LR
    R["원본 행 id=123"] --> N["custom_id = summ-doc-000123"]
    N --> B["배치 요청"]
    B --> O["결과(순서 무작위)"]
    O -->|custom_id로 매칭| R2["원본 행 123 갱신"]
```

## 예시
```python
import hashlib, re
def make_id(task, key):
    cid = f"{task}-{key}"
    if len(cid) > 64 or not re.fullmatch(r"[A-Za-z0-9_-]+", cid):
        cid = f"{task}-" + hashlib.sha1(str(key).encode()).hexdigest()[:16]
    return cid
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| custom_id | 사용자가 정하는 요청 이름표 |
| 배치 ID | 서버가 부여한 배치 전체 식별자 |
| 요청 순서 | 결과 순서와 무관 |
| [순서 비의존 설계](#result-order-independence) | custom_id로 결합하는 설계 원칙 |

## 더 읽을거리
- [Claude Docs: Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing) — custom_id 제약·결과 순서(열어서 읽음)
