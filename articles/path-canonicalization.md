# 경로 정규화 (canonicalization)

> 파일 경로를 **`..`·`.`·심볼릭 링크·인코딩을 모두 풀어 하나의 표준 절대 경로로 바꾼 뒤** 허용 범위 안인지 검사하는 방어. 경로 조작(path traversal) 방지의 핵심 단계다.

## 쉽게 말하면
"3층 갔다가 1층 갔다가 2층"처럼 돌려 쓴 주소도 결국 "2층"이다. 경로도 최종 도착지를 먼저 계산한 뒤 "이 도착지가 우리 건물 안인가?"를 확인해야 속지 않는다.

## 자세히
(OWASP Path Traversal, CWE-59, 2026-12-16 확인.)
- 공격: `?file=../../../../etc/passwd`처럼 `../`로 웹 루트 밖의 파일을 읽는다. 절대 경로(`/etc/passwd`), 인코딩(`%2e%2e%2f`, `..%2f`, `%2e%2e%5c`), 과도한 UTF-8(`..%c0%af`), 널 바이트(`%00`)로 검증을 우회하려는 변형이 있다(OWASP).
- OWASP의 방어 목록: 파일 호출에 사용자 입력을 쓰지 않기, **인덱스·코드로 대체**(5 → 언어 파일), 사용자가 경로 전체를 정하지 못하게 감싸기, **알려진 안전한 값만 허용**(정화보다 허용 목록), chroot·코드 접근 정책, 입력을 **파일 I/O 전에 정규화**(Java `URI.normalize()` 예), 민감 설정은 웹 루트 밖에.
- CWE-59(링크 해석): 이름이 링크로 풀려 의도하지 않은 자원을 가리키는 문제. CERT 규칙 FIO02-C "신뢰할 수 없는 출처의 경로 이름을 정규화하라"와 연결.
- 구현 패턴(일반 권고): ① 베이스 폴더를 정하고 ② `resolve`/`realpath`로 최종 경로를 구한 뒤 ③ 그 경로가 베이스 폴더로 시작하는지 확인 ④ 아니면 거부. 정규화 후에 검사해야 한다(검사 후 정규화는 우회됨).
- AI 에이전트 맥락: 파일 도구가 모델이 만든 경로를 받으므로 같은 방어가 필요하다([MCP roots](#mcp-roots-vs-sandbox) 같은 범위 제한과 함께).

## 그림으로 보기
```mermaid
flowchart LR
  I["입력 경로<br/>../../etc/passwd"] --> R["realpath로 표준화"]
  R --> C{"허용 폴더 안인가?"}
  C -->|"예"| O["파일 접근"]
  C -->|"아니오"| X["거부"]
```

## 예시
```python
from pathlib import Path
BASE = Path("/srv/data").resolve()
p = (BASE / user_input).resolve()
if BASE not in p.parents and p != BASE:
    raise PermissionError
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 정규화 | 경로를 표준 형태로 바꿈 |
| 문자열 검사(`..` 금지) | 인코딩·링크로 우회됨 |
| 샌드박스 | 프로세스 자체의 접근 범위 제한 |

## 더 읽을거리
- [OWASP Path Traversal](https://community.owasp.org/attacks/Path_Traversal) — 공격 예와 방어.
- [CWE-59](https://cwe.mitre.org/data/definitions/59.html) — 링크 해석 문제와 CERT 매핑.
