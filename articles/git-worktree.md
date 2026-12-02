# git worktree

> 한 저장소에서 작업 폴더를 여러 개 만들어 서로 다른 브랜치를 **동시에** 체크아웃해 두는 Git 기능. 브랜치를 바꿔 가며 작업하지 않아도 되고, 여러 AI 에이전트가 각자 폴더에서 일하게 할 수 있다.

## 쉽게 말하면
책상 하나에서 서류를 계속 바꿔 올리는 대신, 책상을 하나 더 가져와 급한 서류는 거기서 처리한다. 두 책상이 같은 서류함(저장소)을 공유하므로 따로 복사본을 만들 필요가 없다.

## 자세히
(Git 공식 문서 git-worktree 직접 확인 2026-12, Git 2.43.0에서 아래 명령을 직접 실행해 확인.)
- **구조(문서)**: 한 저장소에는 **주 작업 트리(main worktree)** 하나와 0개 이상의 **연결된 작업 트리(linked worktree)**가 있다. 저장소는 공유되고 refs는 공유되며(`refs/bisect`·`refs/worktree`·`refs/rewritten` 제외) `HEAD` 같은 의사 참조는 작업 트리별이다. 연결된 트리마다 `$GIT_DIR/worktrees/<이름>`에 개인 관리 데이터가 있다. `config`는 기본 공유다.
- **명령(문서)**:
  - `git worktree add <경로> [<커밋/브랜치>]`: 새 작업 트리 생성. `add ../hotfix`는 `hotfix` 브랜치를 만들어 그 폴더에 체크아웃한다. `-b <새 브랜치>`, `-d`(분리된 HEAD의 임시 트리), `--lock`.
  - `git worktree list`(`-v`, `--porcelain`), `git worktree remove <트리>`(**깨끗한 트리만**, 아니면 `--force`; 주 트리는 불가), `prune`(폴더를 직접 지운 트리 정리), `repair`(폴더를 옮긴 뒤 연결 복구), `move`·`lock`·`unlock`.
- **직접 실행한 결과**:
  1. `git worktree add ../w-feat -b feat` 후 `git worktree list`에 `/tmp/gt/w [master]`와 `/tmp/gt/w-feat [feat]`가 나왔다.
  2. 같은 브랜치를 다시 체크아웃하려 하자 `fatal: 'feat' is already used by worktree at '/tmp/gt/w-feat'`로 **거부**됐다(문서의 "한 브랜치는 기본적으로 두 작업 트리에서 동시에 체크아웃 불가"와 일치, `--force`나 `--detach`로 우회).
  3. 연결된 폴더에서 커밋한 뒤 주 저장소에서 `git branch`를 보니 `+ feat`(다른 작업 트리에서 체크아웃된 브랜치)로 표시되었고 커밋은 공유되었다. `git worktree remove ../w-feat`로 폴더가 제거되었다.
- **쓰는 장면(문서)**: 리팩터링 중 긴급 수정이 필요할 때 stash 대신 `git worktree add -b emergency-fix ../temp master`로 임시 폴더를 만들어 고친 뒤 제거한다. 다른 브랜치에서 테스트·실험, 작업을 유지한 채 브랜치 리뷰에도 쓴다.
- **주의(문서)**: 다중 체크아웃은 "아직 실험적", 서브모듈 지원이 불완전하며 슈퍼프로젝트의 다중 체크아웃은 권장하지 않는다. 의존성 폴더(`node_modules`)나 빌드 산출물은 트리마다 따로 필요하다(이 지도의 설명).
- **AI 에이전트와**: 에이전트마다 별도 worktree와 브랜치를 주면 서로 파일 변경이 섞이지 않는다([에이전트 작업별 브랜치](#branch-per-agent-task)). 도구에 따라 이 과정을 자동화한다.

## 그림으로 보기
```mermaid
flowchart TD
  R["저장소 .git 공유"] --> M["주 작업 트리: master"]
  R --> W1["연결 트리: ../w-feat (feat)"]
  R --> W2["연결 트리: ../w-fix (fix)"]
```
```mermaid
flowchart LR
  A["git worktree add ../hotfix"] --> B["폴더 생성·브랜치 체크아웃"]
  B --> C["작업·커밋"]
  C --> D["git worktree remove ../hotfix"]
```

## 예시
에이전트 A는 `../wt-docs`(브랜치 `ai/docs`), 에이전트 B는 `../wt-scripts`(브랜치 `ai/scripts`)에서 동시에 일한다. 한 사람이 주 폴더에서 main을 그대로 유지하며 두 PR을 검토한다. 끝난 트리는 `git worktree remove`로 정리한다(직접 확인한 명령 형식).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| worktree | 한 저장소의 여러 작업 폴더, 저장소 공유 |
| 새로 clone | 저장소 전체 복사, 디스크 더 사용 |
| [git stash](#git-stash) | 한 폴더에서 변경을 임시 보관 |
| 브랜치 | 이력의 갈래, worktree는 그것을 체크아웃하는 폴더 |

## 더 읽을거리
- [git-worktree 문서](https://git-scm.com/docs/git-worktree) — 명령·한 브랜치 한 트리·공유 저장소(직접 확인, 1차 출처).
