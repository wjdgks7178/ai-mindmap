# revert vs reset

> 둘 다 "되돌리기"지만 `revert`는 **되돌리는 새 커밋을 추가**(역사 보존, 공유 브랜치에 안전), `reset`은 **브랜치 포인터를 옮겨 역사를 다시 씀**(공유 브랜치에 위험)이다.

## 쉽게 말하면
회계 장부에서 잘못된 줄을 지우개로 지우면(reset) 기록이 사라진다. 반대로 "취소 전표"를 새로 끼우면(revert) 기록이 남고 모두가 같은 내용을 본다.

## 자세히
git 공식 문서와 Pro Git "Reset Demystified"를 확인했다.
- **revert**: 지정 커밋의 변경을 되돌리는 **새 커밋**을 만든다. 이전 커밋은 남아 이미 푸시한 공유 브랜치에도 안전. 작업 트리가 깨끗해야 한다. 옵션: `-n`(커밋 없이 반영), `-m 1`(병합 커밋을 되돌릴 때 메인라인 부모 지정). 병합을 되돌린 뒤 다시 병합하면 되돌린 병합의 조상 커밋 변경은 다시 안 들어오는 함정이 있다.
- **reset의 세 나무**: HEAD(마지막 커밋), 인덱스(스테이징), 작업 디렉터리. `reset`은 순서대로 ① 브랜치 이동(`--soft`는 여기까지) ② 인덱스를 HEAD와 같게(`--mixed`, 기본) ③ 작업 디렉터리까지 같게(`--hard`).
- **`--hard`가 위험**: 커밋하지 않은 작업이 **복구 불가**로 덮어써진다. 커밋된 작업은 `reflog`로 되살릴 수 있다. 다른 형태의 reset은 대체로 쉽게 되돌린다.
- 경로를 주면(`git reset file.txt`) 해당 파일을 **스테이징 해제**한다.
- 선택 기준: 이미 공유했으면 `revert`, 내 로컬 커밋 정리는 `reset`.

## 그림으로 보기
```mermaid
flowchart LR
  A["커밋 A"] --> B["커밋 B(문제)"] --> C["revert B: 새 커밋 C"]
  C --> D["역사 보존"]
```
```mermaid
flowchart TD
  R["git reset"] --> S["--soft: 커밋만 취소, 스테이징 유지"]
  R --> M["--mixed: 커밋·스테이징 취소, 파일 유지"]
  R --> H["--hard: 파일까지 덮어씀 (위험)"]
```

## 예시
```bash
git revert HEAD            # 직전 커밋을 되돌리는 새 커밋
git reset --soft HEAD~2    # 최근 2커밋을 하나로 합치려 할 때
git reset --hard HEAD~1    # 위험: 작업 중 변경 소실
```
- AI가 대규모 수정을 망쳤을 때: 커밋해 둔 상태라면 `revert`나 `reset`으로 복구하기 쉽다([AI 작업 전 커밋](#commit-before-ai)).

## 헷갈리는 것과 비교
| | revert | reset |
|---|---|---|
| 역사 | 보존 | 재작성 |
| 공유 브랜치 | 안전 | 위험 |
| 미커밋 작업 | 깨끗한 트리 필요 | --hard는 폐기 |
| 용도 | 공개된 실수 취소 | 로컬 정리 |

## 더 읽을거리
- [git-revert 문서](https://git-scm.com/docs/git-revert) — 옵션과 주의.
- [Reset Demystified (Pro Git)](https://git-scm.com/book/en/v2/Git-Tools-Reset-Demystified) — 세 나무 설명.
