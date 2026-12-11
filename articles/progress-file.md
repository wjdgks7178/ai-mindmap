# 진행 파일

> 에이전트가 세션마다 **한 일·남은 일·주의점**을 적어 두는 파일(예: `claude-progress.txt`). 새 컨텍스트 창으로 시작한 에이전트가 이 파일과 git 기록만 읽고도 프로젝트 상태를 파악하게 한다.

## 쉽게 말하면
교대 근무자가 남기는 인수인계 노트다. 전 근무자의 기억이 사라져도 "어디까지 했고 뭐가 문제였고 다음에 뭘 할지"가 적혀 있으면 다음 근무자가 헤매지 않는다.

## 자세히
(Anthropic Engineering, "Effective harnesses for long-running agents" 기준)
- **역할**: 진행 파일과 git 이력이 있어 새 컨텍스트 창이 프로젝트 상태를 빠르게 이해한다. git은 나쁜 변경을 되돌리고 동작하는 상태를 복구하게 해 준다.
- **초기 생성**: [초기화 에이전트](#initializer-agent)가 첫 세션에 `claude-progress.txt`를 만든다.
- **사용 흐름**: 코딩 에이전트는 시작할 때 `pwd` → git 로그 → 진행 파일 → 기능 목록 순으로 읽고, 끝날 때 설명적인 커밋과 **진행 파일 갱신**으로 깨끗한 상태(병합 가능한 코드)를 남긴다.
- **무엇을 적나(일반 권고)**: 날짜·세션 번호, 완료한 기능, 막힌 지점과 시도한 해법, 다음 우선순위, 실행·테스트 방법, 하지 말아야 할 것. 한 줄 요약 위주로 짧게.
- **왜 파일인가**: 컨텍스트 창은 세션이 끝나면 사라지지만 파일은 남는다. Anthropic의 컨텍스트 엔지니어링 글도 에이전트가 컨텍스트 밖에 정기적으로 노트를 저장했다가 다시 불러오는 구조적 노트 작성을 권한다.
- **형식 선택**: 기능 완료 여부는 덮어쓰기 위험이 적은 JSON, 서술형 진행 기록은 텍스트·Markdown으로 나누는 구성이 문서의 사례(기능 목록은 JSON).
- **함정**: 진행 파일이 낡거나 너무 길면 오히려 혼란을 준다([노트 위생](#note-hygiene)).

## 그림으로 보기
```mermaid
sequenceDiagram
    participant A as 세션 N 에이전트
    participant F as 진행 파일 + git
    participant B as 세션 N+1 에이전트
    A->>F: 작업 끝: 커밋 + 진행 기록 갱신
    Note over A: 컨텍스트 소멸
    B->>F: 시작: git 로그·진행 파일 읽기
    B->>B: 상태 파악 후 이어서 작업
```

## 예시
```
2026-12-11 세션 4
- 완료: 로그인 화면, 이메일 목록(테스트 통과)
- 막힘: 첨부파일 업로드 시 413 오류 — nginx 한도 의심
- 다음: 업로드 한도 설정 → 첨부 기능 테스트
- 실행: ./init.sh 후 http://localhost:3000
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 진행 파일 | 세션 인수인계 기록 |
| 기능 목록 | 할 일 전체와 완료 여부 |
| [NOTES.md](#notes-md-pattern) | 에이전트가 자유롭게 쌓는 메모 관행(진행 파일을 포함하는 개념) |
| git 로그 | 코드 변경 이력 |

## 더 읽을거리
- [Anthropic: Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) — claude-progress.txt 사례(열어서 읽음)
- [Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) — 구조적 노트 작성
