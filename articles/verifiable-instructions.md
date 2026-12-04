# 검증 가능한 지침 문장

> "코드를 잘 정리해"처럼 모호한 지시 대신 "들여쓰기는 스페이스 2칸"처럼 지켰는지 확인할 수 있을 만큼 구체적으로 쓴 지시. Claude Code 문서가 CLAUDE.md 작성의 핵심으로 꼽는 원칙이다.

## 쉽게 말하면
"깨끗하게 청소해"는 사람마다 기준이 달라 검사가 안 된다. "바닥에 먼지가 없고 쓰레기통이 비어 있다"는 보고 확인할 수 있다. 에이전트도 확인 가능한 문장이면 지킬 수 있다.

## 자세히
(출처: Claude Code 메모리 문서 "Write effective instructions"를 열어 확인, 2026-12-04.)
- **원칙**: Claude는 CLAUDE.md를 강제 설정이 아닌 맥락으로 다룬다. 더 구체적이고 간결할수록 더 일관되게 따른다. "검증할 수 있을 만큼 구체적"으로 쓴다.
- **문서의 비교 예시**
  - "Use 2-space indentation" ← "Format code properly"
  - "Run `npm test` before committing" ← "Test your changes"
  - "API handlers live in `src/api/handlers/`" ← "Keep files organized"
- **좋은 문장의 조건(제안)**: ① 대상(어디에·언제) ② 행동(무엇을) ③ 판정 기준(명령 실행 결과·파일 존재·수치) ④ 예외. 예: "PR 전에 `npm test`가 통과해야 한다; 실패하면 PR을 만들지 않는다".
- **검증 방법**: 지시마다 "이 지시를 어겼는지 누군가 판정할 수 있나?"를 자문한다. 없으면 다시 쓴다. 자동 검증이 가능한 것은 훅이나 CI로 확인([훅 matcher](#hook-matcher)).
- **함정**: 구체적이어도 지시가 서로 모순되면 소용없다([지침 충돌 해소](#instruction-conflict-resolution)). 지시를 많이 늘리면 파일이 길어져 준수율이 떨어진다([CLAUDE.md 200줄 권장](#claude-md-size-limit)).
- **프롬프트 일반**: 이 원칙은 CLAUDE.md뿐 아니라 시스템 프롬프트와 [도구 설명 작성법](#tool-description-design)에도 같다.

## 그림으로 보기
```mermaid
flowchart TD
  V["모호: 테스트를 잘 해라"] --> Q{"판정 가능?"}
  Q -->|"아니오"| R["다시 쓰기"]
  R --> G["구체: 커밋 전에 npm test 통과"]
  G --> Q2{"판정 가능?"}
  Q2 -->|"예"| OK["지시 확정"]
```
```mermaid
flowchart LR
  I["지시"] --> T["대상"]
  I --> A["행동"]
  I --> C["판정 기준"]
  I --> E["예외"]
```

## 예시
| 모호 | 검증 가능 |
|---|---|
| 코드를 깔끔하게 | 들여쓰기는 스페이스 2칸, 한 파일 300줄 이하 |
| 보안에 신경 써 | 비밀 키는 환경 변수로만, 코드에 문자열로 쓰지 않는다 |
| 문서도 갱신해 | API 변경 시 `docs/api.md`의 해당 절을 같은 커밋에서 수정 |

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 검증 가능한 지침 | 판정 기준이 있는 문장 |
| [지침 충돌 해소](#instruction-conflict-resolution) | 모순을 없애는 관리 |
| [prompt-audit 점검](#prompt-audit) | 지침 품질의 정기 점검 |
| [도구 설명 작성법](#tool-description-design) | 같은 원칙을 도구에 적용 |

## 더 읽을거리
- [How Claude remembers your project](https://code.claude.com/docs/en/memory) — Write effective instructions(열어서 확인).
