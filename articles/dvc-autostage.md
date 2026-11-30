# DVC 자동 스테이징

> DVC 설정 `core.autostage`를 켜면 DVC 명령이 만들거나 바꾼 DVC 파일(`.dvc`, `dvc.lock` 등)을 **자동으로 `git add`** 해 준다. 기본값은 꺼짐(false)이다. **커밋은 하지 않으므로** 사용자가 `git commit`을 해야 버전이 확정된다.

## 쉽게 말하면
택배를 포장하고 송장을 붙이는 일(`dvc add`) 뒤에, 송장을 "발송 대기 상자(스테이징)"에 넣는 일까지 자동으로 해 주는 옵션이다. 상자를 실제로 보내는 일(커밋)은 여전히 사람이 한다.

## 자세히
DVC 공식 문서(설정 페이지, `dvc add` 명령 페이지)를 직접 읽었다.
- **설정**: `core.autostage` — 기본값 `false`, 값은 `true`/`false`. 문서 설명: 켜면 DVC가 DVC 명령이 생성·수정한 DVC 파일을 자동으로 스테이징(`git add`)하며 **파일은 커밋되지 않는다**.
- **`dvc add`와의 관계**: 이 명령은 대상 데이터를 캐시로 옮기고(`.dvc/cache/files/md5/…`) `<이름>.dvc` 포인터 파일을 만들며, 대상 경로를 `.gitignore`에 추가해 데이터 자체가 Git에 들어가지 않게 한다(`dvc init --no-scm`이면 제외). 이 명령 페이지는 "생성된 `.dvc` 파일은 `core.autostage`가 설정되면 자동으로 스테이징될 수 있다"고 적고 있다.
- **켜기**: `dvc config core.autostage true` (프로젝트 설정 `.dvc/config`에 기록. 개인 설정은 `--local`, 전체는 `--global`).
- **끄고 켜는 효과(제안)**
  - 끈 상태: `dvc add data.csv` → 직접 `git add data.csv.dvc .gitignore` → `git commit`. 실수로 `.gitignore`나 `.dvc` 파일 스테이징을 빠뜨리기 쉽다.
  - 켠 상태: 위 `git add` 단계가 줄어든다. 단, 어떤 파일이 스테이징됐는지 `git status`로 확인하는 습관은 필요하다. 문서는 `.gitignore`까지 자동 스테이징되는지 명시하지 않으므로 직접 확인한다.
- **주의**: 스테이징만 하고 커밋은 안 하므로 `dvc push`로 데이터를 원격에 올렸더라도 `.dvc` 파일이 커밋되지 않으면 다른 사람이 해당 버전을 받을 수 없다. 팀 규칙으로 "add → commit → push(git) → dvc push" 순서를 정해 두면 좋다.

## 그림으로 보기
```mermaid
flowchart LR
  A["dvc add data.csv"] --> B["data.csv.dvc 생성, 캐시 저장, .gitignore에 data.csv 추가"]
  B --> C{"core.autostage?"}
  C -->|"true"| D["DVC 파일 자동 git add"]
  C -->|"false"| E["사람이 git add"]
  D --> F["git commit은 사람이"]
  E --> F
```
```mermaid
flowchart TD
  S["스테이징 ≠ 커밋"] --> W["커밋해야 버전이 기록됨"]
```

## 예시
```bash
dvc config core.autostage true
dvc add data/train.csv     # data/train.csv.dvc 생성 + 자동 스테이징
git status                 # 스테이징된 파일 확인
git commit -m "Add training data v1"
dvc push                   # 실제 데이터는 원격 저장소로
```
- 교육 활용: autostage를 껐을 때와 켰을 때 `git status` 출력을 비교해 보게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `core.autostage` | DVC 파일을 자동으로 `git add` |
| `git commit` | 스테이징된 변경을 기록(자동 아님) |
| `dvc commit` | 캐시에 데이터를 확정(`--no-commit` 후 사용), Git 커밋과 다름 |
| [DVC 포인터 파일](#dvc-pointer-files) | 스테이징 대상이 되는 `.dvc` 파일 |

## 더 읽을거리
- [DVC 설정 문서: core 섹션](https://doc.dvc.org/user-guide/project-structure/configuration) — `core.autostage` 기본값과 설명(직접 읽음).
- [dvc add 명령](https://doc.dvc.org/command-reference/add) — 생성 파일, .gitignore 동작(직접 읽음).
