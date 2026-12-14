# stash -p와 --staged

> 작업 트리의 변경 **전부**가 아니라 **일부만** stash하는 두 방법. `-p`(`--patch`)는 조각(hunk)을 하나씩 골라 치우고, `--staged`(`-S`)는 **스테이징한 변경만** 치운다.

## 쉽게 말하면
책상 위 서류 중 "지금 안 쓰는 몇 장만" 서랍에 넣고 나머지는 펼쳐 둔 채 일하는 것이다. 전부 치우면 하던 일이 끊기고, 아무것도 안 치우면 방해된다.

## 자세히
(Git 공식 문서 git-stash를 2026-12-14에 읽었다. `--staged`가 추가된 Git 버전은 문서에서 확인하지 못했으니 쓰는 Git 버전에서 지원하는지 확인한다.)
- **`-p` / `--patch`(문서)**: HEAD와 작업 트리의 diff에서 조각을 **대화식으로** 골라 stash한다. 만들어진 stash 항목의 인덱스 상태는 저장소의 인덱스 상태와 같고, 작업 트리에는 **선택한 변경만** 들어 있다. `--patch`는 `--keep-index`를 함의하며 `--no-keep-index`로 끌 수 있다.
- **`--staged` / `-S`(문서)**: 현재 **스테이징된 변경만** stash한다. 기본 `git commit`과 비슷하지만 커밋 대신 stash에 저장한다. `--patch`가 우선한다(둘을 같이 쓰면 patch 동작).
- **`--keep-index` / `-k`(문서)**: 이미 인덱스에 추가한 변경은 그대로 둔다(`push`·`save`에서만).
- **문서의 예시 흐름**: `git add --patch foo`로 별개 변경을 인덱스에 올림 → `git stash push --staged`로 저장 → 현재 작업을 끝내 `git commit` → 다른 브랜치로 옮겨 `git stash pop`으로 저장해 둔 변경을 마저 작업.
- **쓰는 기준(해석)**: 한 파일 안에서 일부만 치우려면 `-p`, 이미 의도에 맞게 스테이징해 뒀다면 `--staged`가 빠르다. `git add -p`와 `stash --staged`를 합치면 "조각 선택 → 보관"이 된다.
- **AI 작업 맥락**: AI가 여러 목적의 수정을 한 번에 만들었을 때 목적별로 나눠 커밋하거나 일부만 보관하는 데 쓴다.

## 그림으로 보기
```mermaid
flowchart TD
  W["작업 트리 변경 조각 1·2·3"] --> P["stash -p<br/>조각을 골라 보관"]
  W --> A["git add -p → 일부 스테이징"]
  A --> S["stash --staged<br/>스테이징한 것만 보관"]
```
```mermaid
flowchart LR
  D["문서의 예시"] --> E1["git add -p"] --> E2["stash push --staged"] --> E3["다른 작업 커밋"] --> E4["stash pop"]
```

## 예시
```bash
git add -p file.py            # 보관할 조각만 스테이징
git stash push --staged -m "extract: helper func"
# 현재 작업 마무리 후
git stash pop
```
- 교육 소재: "변경을 의미 단위로 쪼개 관리하기" 습관 — AI가 만든 큰 diff를 검토 가능한 크기로 나누는 연습.

## 헷갈리는 것과 비교
| 옵션 | 치우는 범위 |
|---|---|
| (없음) | 추적 파일 변경 전부 |
| `-p` | 대화식으로 고른 조각 |
| `--staged` | 이미 스테이징한 변경 |
| `-u`/`-a` | 새 파일/무시 파일까지 확장([stash -u](#stash-include-untracked)) |

## 더 읽을거리
- [git-stash (Git 공식)](https://git-scm.com/docs/git-stash) — `--patch`, `--staged`, `--keep-index`와 예시(직접 읽음).
