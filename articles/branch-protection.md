# 브랜치 보호 규칙

> `main` 같은 중요한 브랜치에 **직접 푸시·강제 푸시·삭제를 막고, 리뷰·테스트 통과를 머지 조건으로 강제**하는 GitHub 설정이다. AI가 코드를 빠르게 만드는 시대일수록 "사람이 보고 자동 검사를 통과해야 합쳐진다"는 관문이 중요하다.

## 쉽게 말하면
회사 결재 라인이다. 신입(또는 AI)이 작성한 문서는 바로 공지되지 않고, 팀장 승인(리뷰)과 형식 검사(CI 통과)를 거쳐야 게시된다. 누구도 몰래 게시판을 고칠 수 없게 잠가 둔다.

## 자세히
(출처: GitHub 공식 문서 "About protected branches"를 열어 확인, 2026-12-03. 일부 옵션은 요금제·저장소 종류에 따라 다르다.)
- **주요 설정(문서의 이름)**
  - **Require pull request reviews before merging**: 승인 리뷰 필수. 옵션: 오래된 승인 무효화, 코드 오너 리뷰 필수, 마지막 푸시에 대한 승인 필수.
  - **Require status checks before merging**: 지정한 CI 검사가 통과해야 머지. "Require branches to be up to date before merging"를 켜면 엄격(strict) 모드.
  - **Require conversation resolution before merging**: PR 댓글을 모두 해결해야 머지.
  - **Require signed commits**: 서명·검증된 커밋만.
  - **Require linear history**: 머지 커밋 금지, squash·rebase만.
  - **Require merge queue**: 바쁜 브랜치에서 최신 대상 기준으로 테스트하며 자동 머지.
  - **Require deployments to succeed before merging**: 지정 환경 배포가 성공해야 머지.
  - **Lock branch**: 읽기 전용(삭제도 불가).
  - **Do not allow bypassing the above settings**: 관리자·우회 권한자에게도 적용.
  - **Allow force pushes / Allow deletions**: 기본은 꺼짐.
- **우회(bypass)**: 기본적으로 관리자와 "bypass branch protections" 권한자는 제한에서 제외된다. 우회 목록은 조직 저장소에서만 설정 가능.
- **규칙 vs 룰셋**: 브랜치 보호 규칙은 한 번에 **하나만** 적용돼 겹치면 예측하기 어렵다. **룰셋(rulesets)** 은 이 제한이 없고 기존 규칙을 룰셋으로 변환할 수 있다. 브랜치 이름 패턴은 `fnmatch`(예 `*release*`).
- **AI 시대 포인트(일반론)**: 에이전트가 푸시 권한을 가졌더라도 main에는 PR+CI 통과만 허용하면 [테스트 속이기](#reward-hacking-tests) 같은 사고가 운영에 직행하지 않는다.

## 그림으로 보기
```mermaid
flowchart LR
  A["작업 브랜치"] --> PR["풀 리퀘스트"]
  PR --> RV["리뷰 승인"]
  PR --> CI["필수 검사 통과"]
  RV --> M["머지 허용"]
  CI --> M
  M --> MAIN["main"]
  X["직접 푸시·강제 푸시"] -.->|"차단"| MAIN
```
```mermaid
flowchart TD
  R["브랜치 보호"] --> R1["리뷰"]
  R --> R2["CI 통과"]
  R --> R3["강제 푸시·삭제 금지"]
  R --> R4["서명 커밋·선형 이력"]
```

## 예시
- 설정 예: main에 리뷰 1명 + 상태 검사 `test`·`lint` 필수 + 강제 푸시 금지 + 관리자 우회 금지.
- 교육 활동: 보호 전후로 main에 직접 푸시를 시도해 거부 메시지를 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 브랜치 보호 규칙 | 한 번에 하나만 적용되는 전통 방식 |
| 룰셋 | 여러 규칙을 겹쳐 적용하는 새 방식 |
| CODEOWNERS | 누가 리뷰해야 하는지 지정 |
| [CI/CD](#ci-cd) | 필수 검사를 실제로 돌리는 자동화 |
| [CI 시크릿 다루기](#secrets-in-ci) | CI에서 키를 안전하게 쓰는 방법 |

## 더 읽을거리
- [GitHub — About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) — 설정 이름과 우회·룰셋(열어서 확인).
