# 구조 브랜치 만들기

> 잃어버린 커밋의 해시를 찾았다면 **복구 전에 먼저 그 해시에 브랜치를 만들어** 이름을 붙여 둔다. 브랜치가 가리키면 커밋이 "도달 가능"해져 `gc`로 정리되지 않고, 이후 작업이 실패해도 원본이 안전하다.

## 쉽게 말하면
물에 빠진 물건을 건졌으면 일단 **이름표를 붙여 보관함에 넣는다.** 닦거나 고치는 일은 그다음이다. 이름표(브랜치) 없이 들고 있으면 또 잃어버릴 수 있다.

## 자세히
(Git 공식 문서 git-branch와 git-fsck, git-reflog를 2026-12-14에 읽었다.)
- **명령(문서)**: `git branch <branch-name> [<start-point>]`는 `<start-point>`(브랜치 이름, 커밋 ID, 태그)를 가리키는 새 브랜치를 만든다. 생략하면 현재 `HEAD`다. **브랜치를 만들어도 전환(checkout)되지는 않는다.** 만들면서 전환하려면 `git switch -c <새브랜치> [<start-point>]`를 쓴다.
- **구조 절차(이 지도의 정리)**
  1. 잃은 커밋의 해시를 찾는다: `git reflog show`(HEAD@{n} 표기)나 `git fsck --lost-found`([git fsck](#git-fsck-lost-found)).
  2. **먼저 보존**: `git branch rescue/<설명> <해시>`.
  3. 내용을 확인: `git show rescue/...`, `git log --oneline rescue/...`.
  4. 필요한 것만 되살린다: 현재 브랜치에 `git cherry-pick`·`git merge`, 또는 `git switch rescue/...`로 이어서 작업.
  5. 다 끝나면 브랜치 삭제(`-d`는 병합 완료 시만, `-D`는 강제).
- **왜 브랜치부터인가**: 브랜치에서 도달 가능한 커밋은 reflog 만료 기준이 90일(도달 가능)로 늘고 정리 대상에서 빠진다([reflog 보존 기간](#reflog-expiry)). 해시만 메모해 두면 사고가 또 나기 쉽다.
- **삭제 주의(문서)**: `git branch -d`는 병합이 끝난 브랜치만 지우고, `-D`는 병합 여부와 무관하게 지운다. 브랜치를 지우면 그 브랜치의 reflog도 함께 지워진다. 구조용 브랜치는 구조가 확실히 끝난 뒤에 지운다.
- **이름 규칙(문서)**: 브랜치 이름은 `git check-ref-format` 검사를 통과해야 한다.

## 그림으로 보기
```mermaid
flowchart TD
  F["잃은 커밋 해시 발견"] --> B["git branch rescue/x 해시"]
  B --> V["git show로 확인"]
  V --> M["cherry-pick·merge로 되살림"]
  M --> D["구조 끝나면 브랜치 삭제"]
```
```mermaid
flowchart LR
  H["해시만 메모"] --> R["gc 후 사라질 위험"]
  N["브랜치 이름 붙임"] --> S["도달 가능 → 안전"]
```

## 예시
```bash
git reflog show | head
git branch rescue/lost-feature a1b2c3d
git log --oneline rescue/lost-feature
git cherry-pick a1b2c3d
```
- 업무: AI 에이전트가 `reset --hard`로 작업 커밋을 날렸을 때 reflog에서 해시를 찾아 가장 먼저 구조 브랜치를 만든다.
- 교육 소재: "복구보다 보존이 먼저"라는 사고 대응 원칙.

## 헷갈리는 것과 비교
| 명령 | 차이 |
|---|---|
| `git branch name hash` | 브랜치만 만듦, 전환 안 함 |
| `git switch -c name hash` | 만들고 전환 |
| `git checkout hash` | detached HEAD 상태. 이름이 없어 위험 |
| [git reflog 복구](#git-reflog-recovery) | 해시 찾는 단계 |

## 더 읽을거리
- [git-branch (Git 공식)](https://git-scm.com/docs/git-branch) — start-point로 브랜치 만들기, 삭제 규칙(직접 읽음).
- [git-fsck](https://git-scm.com/docs/git-fsck), [git-reflog](https://git-scm.com/docs/git-reflog) — 해시 찾기(직접 읽음).
