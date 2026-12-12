# CLAUDE.local.md

> `CLAUDE.local.md`는 프로젝트 루트에 두는 **개인용 지침 파일**이다. `CLAUDE.md`와 함께 로드되지만 **버전 관리에 올리지 않는다**(`.gitignore`에 추가). 내 샌드박스 주소·선호하는 테스트 데이터처럼 팀과 공유하지 않을 설정을 담는다.

## 쉽게 말하면
팀 공용 업무 매뉴얼(`CLAUDE.md`) 옆에 붙여 두는 **내 개인 메모지**다. 매뉴얼에는 모두가 따를 규칙을 적고, 메모지에는 "내 컴퓨터에서는 포트 3001을 쓴다"처럼 나만 필요한 것을 적는다.

## 자세히
Claude Code 문서 "How Claude remembers your project"(열어 확인):
- **위치와 범위**: `./CLAUDE.local.md` — "개인 프로젝트별 선호, `.gitignore`에 추가"하며, 예는 샌드박스 URL·선호 테스트 데이터. 공유 대상은 "본인만(현재 프로젝트)". 문서가 말하는 **로드 순서**는 넓은 범위에서 좁은 범위로, 그래서 프로젝트 지침이 사용자 지침 뒤에 온다.
- **로딩 방식**: 작업 디렉터리와 그 위 디렉터리의 `CLAUDE.md`·`CLAUDE.local.md`를 시작할 때 로드한다. 서브디렉터리의 것은 그 폴더의 파일을 읽거나 쓸 때 **필요할 때 로드**된다. 발견된 파일은 **덮어쓰지 않고 이어 붙인다**. 같은 디렉터리에서는 `CLAUDE.local.md`가 `CLAUDE.md` **뒤에** 붙으므로 개인 메모가 마지막에 읽힌다. 파일시스템 루트(`/`)는 건너뛴다.
- **크기**: CLAUDE.md는 **200줄 미만**을 권장(길수록 컨텍스트를 쓰고 준수율이 떨어짐). 내용이 서로 모순되면 Claude가 임의로 고를 수 있다.
- **워크트리 주의**: git 워크트리를 여러 개 쓰면 gitignore된 `CLAUDE.local.md`는 **만든 워크트리에만** 있다. 여러 워크트리에서 공유하려면 홈 디렉터리의 파일을 `@` 임포트하라고 문서가 안내한다.
- **AGENTS.md와의 상호작용**: `AGENTS.md`만 있고 `CLAUDE.md`·`CLAUDE.local.md`가 없으면 `AGENTS.md`를 읽지만, `CLAUDE.local.md`가 **하나라도 있으면 `AGENTS.md`는 읽지 않는다**. 둘 다 읽으려면 설정(`claude-md-and-agents-md`)을 바꿔야 한다(문서).
- **실무**: 비밀번호·토큰은 이 파일에도 적지 않는 편이 안전하다(일반 지식 — 파일이 컨텍스트에 그대로 들어간다).

## 그림으로 보기
```mermaid
flowchart TD
  U["사용자 CLAUDE.md (넓은 범위)"] --> P["프로젝트 CLAUDE.md"]
  P --> L["CLAUDE.local.md (개인, 마지막에 읽힘)"]
  L --> C["컨텍스트에 이어 붙여 로드"]
```
```mermaid
flowchart LR
  A["CLAUDE.md: 팀 공유, git에 포함"] --- B["CLAUDE.local.md: 개인, .gitignore"]
```

## 예시
`CLAUDE.local.md` 예:
```
- 로컬 개발 서버: http://localhost:3001
- 테스트 계정은 test-user-01 (비밀번호는 .env 참조)
- 응답은 한국어로
```
그리고 `.gitignore`에 `CLAUDE.local.md`를 추가한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| CLAUDE.md | 팀과 공유하는 프로젝트 지침 |
| CLAUDE.local.md | 나만 쓰는 프로젝트별 지침(git 제외) |
| 자동 메모리 | Claude가 스스로 적는 학습 노트(별개 기능) |
| [AGENTS.md](#agents-md-memory) | 다른 도구와 공유하는 지침 파일 표준 |

## 더 읽을거리
- [How Claude remembers your project — Claude Code 문서](https://code.claude.com/docs/en/memory) — CLAUDE.local.md, 로드 순서, 200줄(열어 확인)
