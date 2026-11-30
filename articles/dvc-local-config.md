# DVC 로컬 설정

> DVC의 `--local` 설정은 **Git이 무시하는 `.dvc/config.local` 파일**에 값을 저장한다. 비밀번호·키·개인 경로처럼 **저장소에 커밋되면 안 되는 설정**을 두는 곳이다. 공유되는 프로젝트 설정(`.dvc/config`)에는 비밀을 넣지 않는다.

## 쉽게 말하면
회사 공용 게시판(프로젝트 설정)에는 "창고 주소"만 붙여 두고, 창고 열쇠(비밀 키)는 각자 서랍(로컬 설정)에 넣어 둔다. 서랍은 Git이라는 복사기에 들어가지 않으므로 열쇠가 퍼지지 않는다.

## 자세히
DVC 문서의 설정 페이지와 `dvc remote add` 페이지를 직접 읽었다.
- **설정 파일 4단계(우선순위 높은 순)**
  1. **Local**: `.dvc/config.local` — **Git 무시**. 공유하지 않을 설정용.
  2. **Project**(기본): `.dvc/config` — Git으로 추적·공유.
  3. **Global**: 사용자별(Linux `~/.config/dvc/config`, macOS `~/Library/Application Support/dvc/config`, Windows `%LocalAppData%\iterative\dvc\config`).
  4. **System**: 머신 전체(Linux `/etc/xdg/dvc/config` 등).
  `dvc config`와 `dvc remote add`에 `--local`, `--global`, `--system`(기본은 project)으로 대상 단계를 고른다. 높은 우선순위의 값이 낮은 쪽을 덮어쓴다(문서의 "loading priority" 표현).
- **`--local`의 설명**: "Git이 무시하는 로컬 설정 파일(`.dvc/config.local`)에 원격 설정을 저장한다. Git으로 추적·공유하고 싶지 않은 개인 원격 설정에 유용하다."
- **비밀 정보**: 설정 문서는 프로젝트 파일은 Git에 커밋되므로 비밀번호나 SSH 키 같은 민감 정보를 넣지 말고, 예컨대 데이터베이스 비밀번호는 Git 무시 `.dvc/config.local`에 두라고 안내한다.
- **원격에 자격 증명 설정(제안)**: `dvc remote add -d storage s3://bucket/path`로 원격 주소는 프로젝트 설정에 공유하고, 키는 `dvc remote modify --local storage access_key_id …`처럼 `--local`로 넣는다. (`remote modify`의 `--local` 동작은 이 노드에서 직접 확인하지 못했으니 사용 전 `dvc remote modify --help`를 본다.) 가능하면 환경 변수나 클라우드 자격 증명 도구(IAM 역할 등)를 우선한다.
- **주의**: `.dvc/config.local`은 팀원에게 전달되지 않으므로 팀 온보딩 문서에 "각자 로컬에 설정하는 값"을 적어 둔다. 이미 Git에 커밋된 비밀은 `--local`로 옮겨도 이력에 남으므로 키를 폐기·재발급해야 한다.

## 그림으로 보기
```mermaid
flowchart TD
  L[".dvc/config.local: Git 무시, 비밀·개인"] --> P[".dvc/config: Git 공유, 비밀 없음"]
  P --> G["global: 사용자별"]
  G --> S["system: 머신 전체"]
  L -.->|"우선순위 높음"| R["최종 적용 값"]
```
```mermaid
flowchart LR
  U["원격 URL"] --> P2["프로젝트 설정(공유)"]
  K["액세스 키"] --> L2["로컬 설정(커밋 안 됨)"]
```

## 예시
```bash
dvc remote add -d storage s3://my-bucket/dvc          # 프로젝트 설정(.dvc/config)
dvc remote modify --local storage profile myprofile   # 개인 설정(.dvc/config.local)
git status    # .dvc/config.local은 보이지 않아야 정상
```
- 교육 활용: `.dvc/config`와 `.dvc/config.local`을 각각 열어 보고 어떤 값이 어디에 있는지 분류하게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `--local` | `.dvc/config.local`, Git 무시, 우선순위 최상 |
| 기본(project) | `.dvc/config`, Git으로 공유 |
| `--global` | 사용자 전체 프로젝트에 적용 |
| 환경 변수 | 설정 파일 없이 자격 증명 전달(이 노드에서는 미확인) |
| [DVC 원격 저장소](#dvc-remote-storage) | 로컬 설정에 키를 두는 대상 |

## 더 읽을거리
- [DVC 설정 문서](https://doc.dvc.org/user-guide/project-structure/configuration) — 4단계 설정 파일과 비밀 안내(직접 읽음).
- [dvc remote add](https://doc.dvc.org/command-reference/remote/add) — `--local` 설명(직접 읽음).
