# WIP 커밋과 합치기

> AI에게 코드를 고치게 하기 전에 **임시(WIP) 커밋**을 만들어 안전한 되돌림 지점을 두고, 작업이 끝나면 임시 커밋들을 **하나로 합쳐(squash/fixup)** 깔끔한 이력으로 정리하는 방법이다.

## 쉽게 말하면
글을 고치기 전에 "현재 상태 저장"을 눌러 두고, 마음에 안 들면 그 저장본으로 돌아간다. 다 끝난 뒤에는 중간 저장본 열 개를 "최종본" 한 장으로 합쳐 제출한다.

## 자세히 (Git 공식 문서 git-rebase, git-commit 직접 읽음)
- **왜 WIP 커밋인가(AI 작업 맥락, 이 지도의 정리)**: AI가 여러 파일을 한꺼번에 바꿀 수 있으므로 편집 전에 `git commit -am "WIP: before AI edit"`처럼 상태를 남기면 `git diff`로 변경 범위를 보고 마음에 안 들면 되돌리기 쉽다. 이 부분은 일반 실무 권고이며 Git 문서의 설명은 아니다.
- **합치기 명령(git rebase -i)**: 할 일 목록에서 둘째 이후 커밋의 `pick`을 바꾼다.
  - **`squash`**: 앞 커밋에 합치고 *두 메시지를 이어 붙여* 편집할 수 있다.
  - **`fixup`**: 합치고 *이 커밋의 메시지는 버린다.* (`fixup -c`는 이 메시지를 새 메시지 후보로 쓰며 편집기를 연다. `-C`는 편집기 없이.)
  - 작성자가 다르면 합쳐진 커밋은 첫 커밋의 작성자가 된다.
- **자동화(autosquash)**: `git commit --fixup=<커밋>`은 `fixup! <대상 제목>` 커밋을, `--squash=<커밋>`은 `squash! ...` 커밋을 만든다. 이후 `git rebase -i --autosquash <기준>`을 하면 자동으로 대상 바로 뒤로 옮겨 합친다. `rebase.autoSquash=true` 설정으로 기본 적용.
- **`--amend`**: 가장 최근 커밋을 새 커밋으로 교체(`--no-edit`이면 메시지 유지). 이미 공개한 커밋을 amend하면 이력이 다시 쓰인다.
- **주의(문서의 경고)**: squash·fixup은 **커밋 해시를 바꾼다.** 다른 사람이 그 위에 작업했다면 하위 작업자가 이력을 직접 고쳐야 한다. 문서의 요약: **로컬·미푸시 작업에서는 자유롭게 합치고, 공유 브랜치에서는 이력 다시 쓰기를 피하거나 조율**. 순서를 바꾸거나 합치면 중간 커밋이 깨질 수 있어 `--exec "make test"`로 점검할 수 있다. 잘못된 rebase는 reflog(`@{1}`)로 복구 가능하다.
- **흐름 예**: WIP 커밋 → AI 편집 → 마음에 들면 WIP들을 fixup → 의미 있는 메시지로 정리 후 푸시.

## 그림으로 보기
```mermaid
flowchart LR
  A["WIP: AI 편집 전"] --> B["AI 편집 1"] --> C["fixup! 수정"] --> D["AI 편집 2"]
  D --> R["rebase -i --autosquash"]
  R --> F["의미 있는 커밋 1개"]
```
```mermaid
flowchart TD
  X{"이미 푸시했나?"} -->|"아니오"| S["자유롭게 squash·fixup"]
  X -->|"예, 남도 사용"| W["이력 재작성 피하거나 조율"]
```

## 예시
```bash
git commit -am "WIP: before AI edit"        # 되돌림 지점
# ... AI가 코드 수정 ...
git add -p && git commit --fixup=HEAD~1      # 수정분을 앞 커밋에 붙일 fixup
git rebase -i --autosquash origin/main       # 자동으로 합침(푸시 전에)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| squash | 합치고 메시지를 이어 붙임 |
| fixup | 합치고 메시지를 버림 |
| amend | 마지막 커밋 하나를 교체 |
| [AI 편집 전 커밋](#commit-before-ai-edit) | 이 방법의 첫 단계 |

## 더 읽을거리
- [Git: git-rebase](https://git-scm.com/docs/git-rebase) — squash·fixup·autosquash와 이력 재작성 경고(직접 읽음).
- [Git: git-commit](https://git-scm.com/docs/git-commit) — --fixup·--squash·--amend(직접 읽음).
