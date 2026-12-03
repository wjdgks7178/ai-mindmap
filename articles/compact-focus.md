# 초점 지정 압축 (/compact with instructions)

> Claude Code의 `/compact`는 긴 대화를 요약해 컨텍스트를 줄이는 명령이다. 뒤에 **"무엇을 남길지" 지시문**을 붙이면 요약이 내가 중요하게 여기는 정보(코드 예시, 테스트 결과 등)를 우선 보존한다.

## 쉽게 말하면
회의록을 줄일 때 "결정 사항과 담당자만 남겨 줘"라고 요청하는 것과 같다. 지시 없이 줄이면 서기가 중요하다고 생각한 것만 남지만, 지시를 주면 내가 필요한 것이 남는다.

## 자세히
(출처: Claude Code 공식 문서 "Manage costs effectively"를 열어 확인, 2026-12-03. 버전에 따라 동작이 다를 수 있다.)
- **명령 형태**: `/compact Focus on code samples and API usage` — 요약 시 보존할 내용을 지정한다.
- **상시 규칙으로 만들기**: 프로젝트 루트 `CLAUDE.md`에 `# Compact instructions` 절을 두고 "compact할 때는 테스트 출력과 코드 변경에 집중하라"처럼 적어 두면 압축할 때마다 반영된다.
- **자동 압축**: 대화가 auto-compact window에 가까워지면 Claude Code가 오래된 기록을 자동 요약한다. 자동일 때도 CLAUDE.md의 Compact instructions가 쓰인다.
- **비용 주의**: `/compact`는 요약할 대화 전체를 **읽어야 하므로 그 자체가 큰 요청**이다. 컨텍스트가 큰 상태에서 압축하면 비용이 든다. 연속성이 필요 없으면 `/clear`가 공짜다. 압축·도구 결과 정리 직후엔 프롬프트 캐시가 다시 만들어진다("expected rebuild").
- **권장 보존 항목 예**: 현재 목표, 결정된 설계와 이유, 수정한 파일 목록, 실패한 시도(되풀이 방지), 남은 할 일, 중요한 명령어·오류 메시지.
- **한계**: 요약은 손실 압축이다. 정확한 값(숫자·경로)이 중요하면 파일(메모, 계획서)에 따로 적어 두고 요약에 의존하지 않는다.

## 그림으로 보기
```mermaid
flowchart LR
  L["긴 대화"] --> C["/compact + 초점 지시"]
  C --> S["요약: 코드·결정·할 일 보존"]
  S --> N["짧아진 컨텍스트로 이어서 작업"]
```
```mermaid
flowchart TD
  Q{"연속성이 필요한가?"} -->|"예"| CP["/compact + 지시"]
  Q -->|"아니오 · 다른 작업"| CL["/clear"]
```

## 예시
- `/compact Focus on test output and code changes` — 디버깅 세션을 줄이되 실패한 테스트 로그와 수정 내용은 유지.
- CLAUDE.md:
```markdown
# Compact instructions
When you are using compact, please focus on test output and code changes
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `/compact` | 요약해서 이어 가기(비용 발생) |
| `/clear` | 새로 시작(비용 없음, 맥락 소실) |
| 자동 압축 | 한도 근처에서 자동 요약 |
| [압축(compaction)](#compaction) | 개념 전반 |
| [작업 사이 /clear](#clear-between-tasks) | 주제가 바뀔 때의 선택 |

## 더 읽을거리
- [Manage costs effectively (Claude Code)](https://code.claude.com/docs/en/costs) — /compact 지시, Compact instructions, 비용 관리(열어서 확인).
