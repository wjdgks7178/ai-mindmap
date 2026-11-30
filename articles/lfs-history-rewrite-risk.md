# 기록 재작성 위험

> `git lfs migrate import`는 과거 커밋 속 큰 파일을 LFS 포인터로 바꾸려고 **Git 기록을 다시 쓴다**. 커밋 SHA가 모두 바뀌므로 원격에 반영하려면 **강제 푸시**가 필요하고, 팀원의 기존 사본·브랜치와 어긋나 협업에 큰 영향을 준다. 기록을 건드리지 않는 `--no-rewrite` 하위 모드가 안전한 대안이다.

## 쉽게 말하면
책장에 꽂힌 무거운 책을 보관증으로 바꾸면서 "책장 배치 이력 전체"를 새로 쓰는 일이다. 모두가 가진 옛 이력과 새 이력이 서로 달라져, 기존 사본을 가진 사람은 다시 맞춰야 한다. 이력을 건드리지 않고 "오늘 날짜로 교체했다"는 새 기록만 하나 더하는 방법도 있다.

## 자세히
출처: Git LFS 공식 매뉴얼 `git-lfs-migrate`(adoc 원문)를 직접 읽었다.
- **무엇을 하나**: `import` 모드는 Git 객체(blob)를 LFS로 바꾸고, `export`는 반대로 바꾸며, `info`는 파일 유형별 크기를 요약해 어떤 파일을 옮길지 판단하게 돕는다.
- **왜 위험한가(매뉴얼 표현)**: `import`와 `export`는 일반적으로 **"파괴적"** 이다. 기록을 다시 써서 **커밋이 바뀌고 새 커밋 SHA가 생성**된다. 예외는 `--no-rewrite` 하위 모드.
- **로컬만 바뀐다**: 명령은 **로컬 저장소와 작업 사본만** 바꾸고 원격은 건드리지 않는다. 의도된 설계다.
- **권장 절차(매뉴얼)**
  1. 실행 전 커밋하지 않은 작업을 **커밋 또는 스태시**.
  2. 변환 후 결과를 검증한다(예: `info` 모드, 다시 쓴 커밋 기록 확인) **푸시하기 전에**.
  3. 만족하면 다시 쓴 브랜치를 **모든 원격에 강제 푸시**. 매뉴얼은 "원격의 기록을 바꾸는 것이므로 조심해서 할 단계"라고 경고한다.
- **범위 기본값**: 현재 체크아웃된 브랜치, 그리고 **어떤 원격에도 없는 커밋**에서 추가된 파일만. 다른 브랜치까지 하려면 `--include-ref`, 모든 참조에는 `--everything`. 단, `--everything`을 써도 `refs/remotes/origin/foo` 같은 원격 추적 참조는 갱신되지 않는다(원격 기록 보호).
- **`--no-rewrite` 모드**: 기존 기록을 **다시 쓰지 않고** 새 커밋 하나로 해당 파일을 LFS 포인터로 바꾼다. 현재 브랜치에만 작용하며 다른 브랜치는 그 커밋을 병합해야 한다. 사용 전 `git lfs track`으로 패턴을 `.gitattributes`에 기록하고 커밋해야 한다. 단점(해석): 과거 커밋에 있던 큰 blob은 기록 안에 남아 저장소 크기는 줄지 않는다.
- **협업 영향(제안)**
  - 팀원은 기존 클론을 새 기록으로 **다시 클론하거나 리셋**해야 한다. 로컬에 쌓은 미푸시 커밋은 새 기록 위로 리베이스해야 한다.
  - 열린 PR, 태그, 릴리스, 서브모듈 참조가 옛 SHA를 가리키면 깨진다.
  - 보호 브랜치는 강제 푸시를 막으므로 설정을 일시 조정해야 할 수 있다.
  - 사전에 공지하고 작업 창을 정하며 백업(미러 클론)을 만든다.

## 그림으로 보기
```mermaid
flowchart TD
  A["git lfs migrate info: 대상 파일 파악"] --> B["작업 커밋 또는 스태시"]
  B --> C["migrate import: 로컬 기록 재작성(새 SHA)"]
  C --> D["결과 검증"]
  D --> E["모든 원격에 강제 푸시"]
  E --> F["팀원: 다시 클론 또는 리셋"]
```
```mermaid
flowchart LR
  R["기록 재작성"] --> X["새 SHA → 협업 영향 큼"]
  N["--no-rewrite"] --> Y["기록 유지 + 새 커밋 1개"]
```

## 예시
```bash
git lfs migrate info --everything --above=100MB     # 옮길 파일 점검
git lfs migrate import --include="*.psd" --everything
git log --oneline | head                            # 새 SHA 확인
git push --force-with-lease --all origin            # 팀 합의 후에만
# 안전한 대안: 기록은 두고 새 커밋으로 변환
git lfs track "*.zip" && git add .gitattributes && git commit -m "track zip"
git lfs migrate import --no-rewrite --yes data.zip
```
- 교육 활용: 연습용 저장소를 복제해 두고 재작성 전후의 커밋 해시를 나란히 비교하며 "왜 강제 푸시가 필요한가"를 설명하게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `migrate import` | 과거 기록 재작성, 새 SHA, 강제 푸시 필요 |
| `migrate import --no-rewrite` | 기록 유지, 새 커밋 1개로 포인터 변환 |
| `git lfs track` | 앞으로 추가될 파일의 규칙만 설정 |
| `git push --force-with-lease` | 원격이 예상과 다르면 거부하는 안전한 강제 푸시 |
| [LFS용 .gitattributes](#gitattributes-lfs-filter) | 변환 이후에도 필요한 추적 규칙 |

## 더 읽을거리
- [git-lfs-migrate 매뉴얼](https://github.com/git-lfs/git-lfs/blob/main/docs/man/git-lfs-migrate.adoc) — 파괴적 동작, 범위, `--no-rewrite`(원문 직접 읽음).
