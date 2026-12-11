# 초기화 에이전트

> 장시간 작업의 **첫 세션에서만** 환경과 작업 틀(기능 목록, 진행 파일, 실행 스크립트, 첫 커밋)을 세팅하는 전용 에이전트 역할. 이후 세션은 코딩 에이전트가 이어받는다.

## 쉽게 말하면
공사 현장에서 첫날 측량·설계도·공구 정리를 전담하는 반장이다. 그가 도면(기능 목록)과 작업일지, 출입문 열쇠(실행 스크립트)를 준비해 두면, 이후 일꾼들은 매일 아침 일지만 읽고 바로 이어서 일할 수 있다.

## 자세히
(Anthropic Engineering, "Effective harnesses for long-running agents" 기준)
- **첫 세션의 일(초기화 에이전트)**: ① 전용 프롬프트로 환경 준비 ② 사용자의 요청을 **기능 목록**으로 확장(예제 claude.ai 복제 앱은 **200개 이상** 기능, 처음에는 모두 failing) ③ 개발 서버를 띄우는 `init.sh` 작성 ④ 활동 기록용 `claude-progress.txt` 생성 ⑤ 추가된 파일을 보여 주는 **최초 git 커밋**.
- **이후 세션의 일(코딩 에이전트)**: 한 번에 **한 기능**만 작업(한꺼번에 하려는 것을 막음). 시작 때 `pwd`, git 로그, 진행 파일, 기능 목록을 읽고 `init.sh`와 기본 end-to-end 테스트로 이전 세션이 남긴 버그를 확인. 끝에는 설명적인 git 커밋과 진행 파일 갱신으로 깨끗한 상태를 남긴다.
- **해결하는 실패 유형(문서의 표)**: 너무 일찍 "끝났다" 선언 → 기능 목록이 기준 / 버그·미기록 진행 → git·진행 노트 / 기능을 성급히 완료 처리 → 자기 검증 후에만 passing / 앱 실행법 알아내는 시간 낭비 → `init.sh`.
- **기능 목록 형식**: JSON, 항목마다 `category`, `description`, `steps`, `passes`. 코딩 에이전트는 `passes`만 바꿀 수 있고 테스트를 지우거나 고치지 말라고 강하게 경고. 문서는 모델이 Markdown보다 JSON을 덜 부적절하게 덮어쓴다는 이유로 JSON을 선택했다고 설명.
- **테스트**: 지시 없으면 단위 테스트나 `curl`만 하고 완료 처리하는 경향. 브라우저 자동화(Puppeteer MCP)로 사람처럼 테스트하라고 지시하면 크게 개선. 한계: 브라우저 기본 alert 창은 이 도구에 안 보여 해당 기능은 버그가 더 많았다.
- **같은 모델 두 역할**: 두 에이전트는 별도 모델이 아니라 **프롬프트만 다른** 역할 분리다(문서는 "초기화 에이전트"와 "코딩 에이전트"를 구분해 서술; 모델 동일 여부는 이 글에서 명시 확인 안 함).

## 그림으로 보기
```mermaid
flowchart TB
    U["사용자 요청"] --> I["세션 1: 초기화 에이전트"]
    I --> F["features.json 200+ 항목<br/>모두 failing"]
    I --> S["init.sh"]
    I --> P["claude-progress.txt"]
    I --> G["초기 git 커밋"]
    F --> C["세션 2…N: 코딩 에이전트<br/>한 번에 한 기능"]
    S --> C
    P --> C
    G --> C
```

## 예시
"웹메일 클라이언트를 만들어 줘" → 1회차에서 기능 200개 JSON·`init.sh`·진행 파일·초기 커밋 → 2회차부터는 로그와 진행 파일을 읽고 "이메일 목록 보기" 한 기능만 구현·테스트·커밋.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 초기화 에이전트 | 첫 세션의 환경·계획 세팅 |
| 코딩 에이전트 | 이후 세션의 점진 구현 |
| [진행 파일](#progress-file) | 세션 간 인수인계 기록 |
| [NOTES.md 패턴](#notes-md-pattern) | 에이전트가 쓰는 일반 메모 관행 |

## 더 읽을거리
- [Anthropic: Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) — 초기화·코딩 에이전트(열어서 읽음)
- [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) — 노트·압축·서브에이전트
