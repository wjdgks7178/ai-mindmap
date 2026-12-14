# reflog 보존 기간

> Git의 reflog는 영원히 남지 않는다. 기본으로 **현재 브랜치에서 도달 가능한 항목은 90일, 도달 불가능한 항목은 30일** 동안 보관된 뒤 `git gc`가 정리한다. 복구 가능한 기간이 정해져 있다는 뜻이다.

## 쉽게 말하면
휴대폰 "최근 삭제된 항목" 폴더처럼 일정 기간만 남는다. 기간이 지나면 영구 삭제되므로 실수를 발견했다면 서둘러 구조해야 한다.

## 자세히
(Git 공식 문서 git-reflog를 2026-12-14에 읽었다.)
- **기본값(문서)**: `gc.reflogExpire`가 **90일**(도달 가능), `gc.reflogExpireUnreachable`이 **30일**(도달 불가)이다. `--expire`를 주지 않으면 이 설정이 쓰인다.
  - 도달 가능: 현재 브랜치 이력에서 이어지는 커밋을 가리키는 항목.
  - 도달 불가: 리셋·브랜치 삭제 등으로 어느 브랜치에서도 이어지지 않게 된 커밋을 가리키는 항목(실수로 `reset --hard`한 커밋이 여기에 해당).
- **정리 시점**: `git reflog expire`가 만료 항목을 지운다. 문서는 이 명령을 최종 사용자가 직접 쓰는 일은 드물고 `git gc`를 보라고 한다. 즉 자동 `gc`가 돌 때 정리된다.
- **옵션(문서)**: `--expire=<time>`, `--expire-unreachable=<time>`, `--expire=never`(도달 가능 항목 정리 중지), `--expire-unreachable=never`(조기 정리 끔), `--expire=all`(나이와 무관하게 정리), `-n`/`--dry-run`(지우지 않고 대상만 표시).
- **설정 예(문서에 없는 예시)**: `git config gc.reflogExpire 180.days`처럼 기간을 늘릴 수 있다. 값은 예시다.
- **reflog의 성격**: 로컬 저장소에서 참조가 바뀐 기록이라 **원격에 공유되지 않고 클론에도 따라가지 않는다**(문서 표현 근거). 다른 컴퓨터의 실수는 거기서 구조해야 한다.
- **실수 후 행동(해석)**: 30일이 지나면 도달 불가 항목이 정리될 수 있으니, 잃은 커밋을 찾았다면 즉시 [구조 브랜치](#rescue-branch)를 만들어 이름을 붙여 둔다. 브랜치로 연결되면 도달 가능해져 정리되지 않는다.

## 그림으로 보기
```mermaid
flowchart LR
  A["커밋 도달 가능"] --> B["reflog 90일 보존"]
  C["커밋 도달 불가<br/>reset·삭제 후"] --> D["reflog 30일 보존"]
  B --> G["git gc 정리"]
  D --> G
```
```mermaid
flowchart TD
  L["잃은 커밋 발견"] --> R["브랜치로 이름 붙이기"] --> K["도달 가능 → 정리 대상에서 제외"]
```

## 예시
```bash
git reflog show HEAD           # 최근 이동 기록
git config gc.reflogExpire 180.days
git config gc.reflogExpireUnreachable 60.days
git reflog expire --dry-run --expire-unreachable=now --all
```
- 업무: AI가 `reset --hard`로 커밋을 날렸다면 30일 안에 reflog에서 해시를 찾아 구조.
- 교육 소재: "휴지통은 영원하지 않다" — 안전망의 유효기간 개념.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| reflog | 로컬 참조 이동 기록. 만료 있음 |
| 커밋 이력(log) | 저장소에 영구히 남는 커밋 그래프 |
| `git gc` | 도달 불가 객체와 만료 reflog를 정리 |
| [git reflog 복구](#git-reflog-recovery) | 상위 노드 |

## 더 읽을거리
- [git-reflog (Git 공식)](https://git-scm.com/docs/git-reflog) — 90일·30일 기본값, expire 옵션(직접 읽음).
