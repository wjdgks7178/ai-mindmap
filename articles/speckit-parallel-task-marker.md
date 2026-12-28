# 병렬 작업 표시 [P]

> Spec Kit의 `tasks.md`에서 **서로 다른 파일을 건드리고 아직 끝나지 않은 작업에 의존하지 않는 작업**에만 붙이는 `[P]` 표시. 에이전트나 사람이 동시에 진행해도 안전한 작업을 알려 준다.

## 쉽게 말하면
이삿짐을 쌀 때 "주방 정리"와 "침실 정리"는 동시에 두 사람이 해도 되지만, "상자 조립"이 끝나야 "짐 담기"를 할 수 있다. [P]는 "이건 기다릴 필요 없이 같이 해도 된다"는 스티커다.

## 자세히
Spec Kit의 공식 `tasks.md` 템플릿을 직접 읽었다.
- **규칙**: [P]는 "서로 다른 파일을 다루고 미완료 작업에 의존하지 않는" 작업에만 붙인다.
- **한 줄 형식**: `- [ ] T### [P?] [US?] 설명 + 정확한 파일 경로`
  - `T001`처럼 순차 ID(실행 순서), 사용자 스토리 단계에서만 `[US1]` 같은 라벨, 파일 경로 필수.
  - 올바른 예: `- [ ] T005 [P] Implement authentication middleware in src/middleware/auth.py`, `- [ ] T012 [P] [US1] Create User model in src/models/user.py`.
  - 틀린 예: ID나 스토리 라벨이 빠진 `- [ ] [US1] Create User model`, 파일 경로가 빠진 `- [ ] T001 [US1] Create model`.
- **단계 구조**: 1 설정 → 2 기초(막는 선행 작업) → 3+ 사용자 스토리별(테스트가 요청된 경우에만 테스트, 그다음 모델·서비스·엔드포인트·통합) → 마지막 마무리. 템플릿은 스토리마다 병렬 실행 예시를 요구한다.
- **실행 의미(검색 요약, 비공식)**: 병렬 실행을 지원하지 않는 에이전트는 [P]를 무시하고 순서대로 실행하며, 순차 ID가 정식 실행 순서다. 여러 글이 이것을 "동시 실행 보장"이 아니라 **계획 수준의 표시**라고 설명한다.
- **주의**: "다른 파일"이라는 기준은 같은 파일을 안 건드린다는 뜻이지, 논리적으로 안 얽힌다는 보장은 아니다. 공유 설정·마이그레이션 같은 숨은 의존은 사람이 점검한다(이 부분은 실무 판단이며 문서로 확인한 것은 아님).

## 그림으로 보기
```mermaid
flowchart TB
  T1["T001 프로젝트 구조"] --> T2["T002 기초 설정"]
  T2 --> T5["T005 [P] 인증 미들웨어"]
  T2 --> T6["T006 [P] 로깅 설정"]
  T5 --> T12["T012 [US1] User 모델"]
  T6 --> T12
```

```mermaid
flowchart LR
  Q{"다른 파일이고<br/>미완료 작업에 의존 안 함?"} -->|"예"| P["[P] 붙임"]
  Q -->|"아니오"| N["붙이지 않음<br/>순서대로"]
```

## 예시
```markdown
- [ ] T001 Create project structure per implementation plan
- [ ] T005 [P] Implement authentication middleware in src/middleware/auth.py
- [ ] T006 [P] Configure logging in src/lib/logging.py
- [ ] T012 [P] [US1] Create User model in src/models/user.py
```
T005와 T006은 파일이 달라 두 에이전트가 동시에 맡을 수 있다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [P] | 병렬 가능 표시 |
| [US1] | 어느 사용자 스토리 소속인지 |
| T001 | 순서 번호. 병렬 표시가 있어도 정식 실행 순서 |
| [산출물](#speckit-specify-plan-tasks-artifacts) | tasks.md가 만들어지는 위치와 입력 문서 |

## 더 읽을거리
- [spec-kit templates/commands/tasks.md](https://github.com/github/spec-kit/blob/main/templates/commands/tasks.md) — 직접 읽음.
- [The Tasks Phase (workshop)](https://roelantd.github.io/spec-kit-workshop/05-tasks-phase) — 검색 요약만 확인.
- [tasks.md Explained (myspec.dev)](https://myspec.dev/spec-driven-development/spec-files/tasks-md/) — 검색 요약만 확인.
