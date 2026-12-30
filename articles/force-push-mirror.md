# force push --mirror

> 로컬에서 다시 쓴 이력을 원격 저장소에 **모든 참조(브랜치·태그 등)째 강제로 덮어쓰는** 명령(`git push --force --mirror origin`). 이력 재작성 뒤 마지막 단계에서 쓰지만 되돌릴 수 없고 다른 사람의 작업을 날릴 수 있다.

## 쉽게 말하면
공동 문서를 내 컴퓨터에서 고친 뒤 "서버 파일 전체를 내 폴더 그대로 바꿔 줘"라고 요청하는 것과 같다. 그 사이 동료가 서버에 올린 수정은 사라진다. 그래서 하기 전에 팀에 알리고, 가능하면 더 좁은 명령을 쓴다.

## 자세히
(git-push 공식 매뉴얼과 GitHub 문서 "Removing sensitive data from a repository"를 직접 읽었다.)
- **`--mirror`(git-push 문서)**: `refs/` 아래 **모든 참조**를 원격에 미러링한다. 새 로컬 참조는 push, 바뀐 참조는 **강제 갱신**, 로컬에서 삭제된 참조는 **원격에서도 삭제**한다. 원격에만 있는 `refs/remotes/*`, `refs/pull/*`도 건드릴 수 있어 의도치 않은 덮어쓰기·삭제 경고가 있다. `remote.<name>.mirror` 설정이 있으면 기본 동작이 되니 설정을 확인한다.
- **`--force`**: 빠른 전진(fast-forward) 검사를 끈다. 매뉴얼은 이것을 "이력을 잃을 작정일 때 쓰는 방법"이라고 한다. 한 참조만 강제하려면 `git push origin +브랜치`처럼 `+` 접두사를 쓴다.
- **`--force-with-lease`**: 원격 값이 내가 기대한 값일 때만 덮어써서 더 안전하다. 단, 백그라운드 `git fetch`가 원격 추적 참조를 갱신하면 보호가 조용히 무력해질 수 있어 `--force-if-includes`를 함께 쓰라고 한다. `--force`를 쓰면 이 보호도 우회된다.
- **GitHub 문서의 절차**: git-filter-repo로 로컬 재작성 → `git push --force --mirror origin`. 이때 `refs/pull/` 푸시는 읽기 전용이라 **실패하는 것이 정상**이다. 다른 브랜치가 실패하면 브랜치 보호가 force push를 막는 것이므로 임시로 해제하고 `refs/pull/`만 실패할 때까지 반복한다. `--mirror`는 정리 중 다른 사람이 올린 변경을 버린다.
- **하기 전에**: 영향받는 PR 수를 `grep -c '^refs/pull/.*/head$' .git/filter-repo/changed-refs`로 확인한다. 예상보다 많으면 이 클론을 버린다. 이후에는 되돌릴 수 없다. 협업자에게 재클론을 안내하고, 풀 리퀘스트는 머지·닫기, 브랜치 보호는 작업 후 복원한다.
- **대안(해석)**: 이력 재작성이 필요 없는 일반 브랜치 정리는 `--force-with-lease`로 충분하다. `--mirror`는 저장소 전체를 통째로 바꿀 때만 쓴다.

## 그림으로 보기
```mermaid
flowchart TD
  A["git-filter-repo로 로컬 재작성"] --> B["PR 참조 수 확인"]
  B --> C["force push --mirror"]
  C --> D["refs/pull/ 실패는 정상"]
  C --> E["브랜치 보호로 실패하면<br/>임시 해제 후 반복"]
  D --> F["협업자 재클론 안내"]
  E --> F
```
```mermaid
flowchart LR
  L["로컬 refs 전체"] -- "--mirror" --> R["원격 refs 전체를 같게 만듦"]
  L2["로컬에서 삭제한 ref"] -- 삭제 전파 --> R
```

## 예시
- 개인정보 파일을 이력에서 지운 뒤: `git push --force --mirror origin` 실행 → `refs/pull/*` 오류는 무시, `main` 보호 오류가 나면 규칙을 잠깐 풀어 다시 실행.
- 일반 기능 브랜치를 rebase한 경우: `git push --force-with-lease origin feature`면 충분하다.
- 교육 활용: 연습용 빈 저장소에서 `--force-with-lease`와 `--mirror`가 동료의 커밋을 어떻게 다르게 다루는지 실습.

## 헷갈리는 것과 비교
| 명령 | 범위·특징 |
|---|---|
| `--force` | 지정한 참조를 강제로 덮어씀 |
| `--force-with-lease` | 원격이 예상과 같을 때만 덮어씀. 더 안전 |
| `--mirror` | 모든 refs를 같게 만듦. 삭제도 전파 |
| `--all` | 모든 브랜치만(태그 제외) |
| [포크·클론에 남는 데이터](#fork-and-clone-residue) | push로는 남의 복사본을 못 지움 |

## 더 읽을거리
- [git-push 매뉴얼](https://git-scm.com/docs/git-push) — --mirror·--force·--force-with-lease의 정의와 경고(직접 읽음).
- [Removing sensitive data from a repository — GitHub Docs](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) — refs/pull 실패가 정상인 이유와 브랜치 보호 처리(직접 읽음).
