# git worktree 격리

> **하나의 git 저장소에 작업 폴더를 여러 개 붙여**, 브랜치마다 별도의 폴더에서 동시에 작업하게 하는 기능이 `git worktree`다. AI 에이전트를 여러 개 병렬로 돌릴 때 **서로의 파일을 덮어쓰지 않게 격리**하는 가장 흔한 수단이다. Claude Code 서브에이전트의 `isolation: worktree` 설정도 이 원리를 쓴다.

## 쉽게 말하면
한 권의 원고를 여러 편집자가 동시에 고친다고 하자. 같은 종이 한 장에 모두가 쓰면 엉망이 된다. 복사본을 각자 책상(작업 폴더)에 두되, 서고(저장소의 기록)는 하나로 공유하면 각자 자유롭게 고치고 나중에 합칠 수 있다.

## 자세히
(git 공식 문서 `git-worktree`를 2026-12-18에 직접 읽고, 임시 폴더에서 명령을 직접 실행해 확인)
- **개념**: 하나의 저장소에 **연결된 작업트리(linked worktree)**를 여러 개 붙인다. 원래 클론이 **메인 작업트리**. 각 연결 작업트리는 자기 `HEAD`·인덱스·작업 파일을 갖고, 나머지(ref·객체 DB)는 저장소와 **공유**한다.
- **주요 명령**: `git worktree add <경로> [<커밋>]`(경로 이름으로 브랜치 자동 생성, `-b`로 새 브랜치, `-d`로 분리된 HEAD의 일회용), `list`, `lock/unlock`, `move`, `prune`, `remove`, `repair`.
- **한 브랜치 = 한 작업트리**: 이미 다른 작업트리에 체크아웃된 브랜치는 `--force` 없이는 또 체크아웃되지 않는다. **직접 확인**: `feat-a`를 `wt-a`에 붙인 뒤 `wt-c`에 다시 붙이려 하자 `fatal: 'feat-a' is already used by worktree at '.../wt-a'`.
- **정리**: 폴더를 그냥 지우면 메타데이터가 남으므로 `git worktree remove`를 쓰고, 이미 지웠다면 `git worktree prune`. 깨끗하지 않은 작업트리는 `--force` 없이 삭제 불가.
- **주의(문서)**: 다중 체크아웃은 **실험적** 기능이고, 서브모듈 지원이 불완전하다(상위 프로젝트 다중 체크아웃은 권장되지 않음).
- **AI 병렬 작업에서의 쓰임(해석)**: 에이전트마다 별도 worktree와 브랜치를 주면 같은 파일을 동시에 수정해도 충돌하지 않고, 끝난 뒤 브랜치를 병합한다. 단 의존성 설치(`node_modules` 등)는 폴더마다 필요해 디스크·시간이 늘 수 있다.

## 그림으로 보기
```mermaid
flowchart TD
    R["저장소(.git) 하나<br/>객체·ref 공유"] --> M["메인 작업트리: master"]
    R --> A["worktree A: feat-a<br/>에이전트 1"]
    R --> B["worktree B: feat-b<br/>에이전트 2"]
    A --> MG["각 브랜치를 나중에 병합"]
    B --> MG
```
```mermaid
sequenceDiagram
    participant O as 오케스트레이터
    participant A1 as 에이전트 1
    participant A2 as 에이전트 2
    O->>A1: git worktree add ../wt-a -b feat-a
    O->>A2: git worktree add ../wt-b -b feat-b
    A1->>A1: wt-a에서 작업·커밋
    A2->>A2: wt-b에서 작업·커밋
    O->>O: 브랜치 병합 후 git worktree remove
```

## 예시
```bash
git worktree add -b feat-a ../wt-a      # 새 브랜치 + 새 폴더
git worktree add -b feat-b ../wt-b
git worktree list                        # 세 작업트리 확인
git worktree remove ../wt-a              # 정리
```
- 긴 리팩터링 중 급한 버그 수정이 들어오면 `git worktree add -b hotfix ../hotfix master`로 별도 폴더에서 처리(문서의 예와 같은 용도).
- 교육 포인트: "병렬 작업의 핵심은 공유 자원을 분리하는 것" — 책상은 분리하고 서고는 공유한다는 비유.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| worktree | 한 저장소·여러 작업 폴더, 객체 공유(가벼움) |
| `git clone` 여러 개 | 저장소 전체를 복제(디스크·동기화 부담) |
| 브랜치 전환(checkout) | 한 폴더에서 번갈아 작업(동시 불가) |
| [병렬 작업 표시](#parallel-task-marking) | 어떤 작업이 병렬 가능한지 계획에 표시 |

## 더 읽을거리
- [git-worktree 매뉴얼](https://git-scm.com/docs/git-worktree) — 명령, 한 브랜치 한 작업트리 규칙, 주의사항을 확인.
