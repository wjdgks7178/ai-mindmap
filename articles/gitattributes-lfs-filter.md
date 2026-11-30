# LFS용 .gitattributes

> Git LFS는 **`.gitattributes`에 적힌 패턴**에 맞는 파일만 LFS 필터(clean/smudge)에 태운다. `git lfs track "*.zip"`이 이 줄을 만들어 주고, `git lfs install`이 필터 자체를 Git 설정에 등록한다. 이 두 가지 중 하나라도 빠지면 큰 파일이 일반 Git 객체로 들어가 버린다.

## 쉽게 말하면
택배 분류기(필터)는 기계에 설치되어 있어야 하고(`install`), 분류 규칙표(`.gitattributes`)가 "이런 이름의 짐은 창고로 보내라"고 적혀 있어야 한다. 기계가 없으면 규칙표가 소용없고, 규칙표에 없는 짐은 그냥 집으로 들어온다.

## 자세히
출처: Git LFS 공식 문서(`git-lfs-install`, `git-lfs-track` 매뉴얼, 스펙 문서)의 원문을 직접 읽었다.
- **필터 구조(스펙)**
  - **clean 필터**: 파일을 `git add`할 때 실행. 표준입력으로 파일 내용을 받아 임시 파일에 쓰면서 SHA-256을 계산하고, `.git/lfs/objects/{OID 경로}`에 옮긴 뒤 **포인터 파일을 표준출력으로 내보낸다**. 이때 서버로 올리지는 않는다(`git push` 때 pre-push 훅이 LFS 파일을 먼저 올린다).
  - **smudge 필터**: 체크아웃할 때 실행. 앞 100바이트를 읽어 포인터 형식이면 로컬 객체를 찾고 없으면 서버에서 내려받아 내용을 출력하며, 포인터가 아니면 그대로 통과시킨다.
- **언제 필터가 도나**: `.gitattributes`가 결정한다. 스펙의 예: 
  ```
  *.mp3 filter=lfs -text
  *.zip filter=lfs -text
  ```
  `git lfs track`으로 이 파일을 보고 추가한다.
- **`git lfs track` 동작(매뉴얼)**: 인수 없이 실행하면 현재 추적 패턴 목록을 보여 주고, 패턴을 주면 `.gitattributes`에 기록해 추적을 시작한다. 패턴은 gitignore 규칙(`*`, `?`, `[ ]`가 특수 문자). 문자 그대로 쓰려면 `--filename`이나 역슬래시 이스케이프. 옵션: `--lockable`(편집 시 잠금, 잠기지 않은 상태는 작업 사본에서 읽기 전용), `--json`, `--dry-run`, `--no-excluded`.
  - 예: `git lfs track "*.gif"`, `git lfs track --lockable "*.psd"`, `git lfs track --filename "project [1].psd"`.
- **`git lfs install` 동작(매뉴얼)**: ① "lfs"라는 이름의 clean·smudge 필터를 **전역 Git 설정**에 등록 ② 저장소 안에서 실행하면 **pre-push 훅** 설치(`core.hooksPath`가 설정돼 있으면 그 디렉터리에). 옵션: `--local`(저장소 설정), `--worktree`, `--system`, `--force`(덮어쓰기), `--skip-smudge`(clone·pull 때 자동 다운로드 건너뜀, 이후 `git lfs pull` 필요), `--skip-repo`, `--manual`(기존 훅이 있을 때 수동 통합 안내).
- **함정(제안)**
  1. `.gitattributes` 변경은 **커밋해야** 팀원에게 전달된다. 이미 일반 Git으로 커밋된 큰 파일은 소급해서 LFS로 바뀌지 않는다(이력 재작성은 `git lfs migrate`이며 [기록 재작성 위험](#lfs-history-rewrite-risk)이 있다).
  2. 새 머신에서는 `git lfs install`을 한 번 해야 필터가 동작한다.
  3. 패턴이 너무 넓으면 작은 파일까지 LFS로 간다. 경로 단위 패턴(`data/**/*.bin`)을 고려한다.
  4. `-text` 속성은 줄바꿈 변환 대상에서 제외한다는 뜻이다(스펙 예시에 포함).

## 그림으로 보기
```mermaid
flowchart LR
  A["git add big.zip"] --> B{".gitattributes에 *.zip filter=lfs?"}
  B -->|"예"| C["clean 필터: 내용은 .git/lfs/objects, 포인터를 Git에 저장"]
  B -->|"아니오"| D["일반 Git 객체로 저장(저장소 비대)"]
  C --> E["git push: pre-push 훅이 LFS 파일 업로드"]
```
```mermaid
flowchart TD
  I["git lfs install: 필터 + pre-push 훅 설정"] --> T["git lfs track 패턴: .gitattributes에 규칙"]
  T --> C2["git add / commit"]
```

## 예시
```bash
git lfs install                      # 한 번(머신당): 전역 필터 등록
git lfs track "*.zip"               # .gitattributes에 *.zip filter=lfs 추가
git lfs track                       # 추적 패턴 목록
git add .gitattributes data.zip
git commit -m "Track zip with LFS"
git push                            # LFS 객체 먼저 업로드
```
- 교육 활용: `.gitattributes` 없이 큰 파일을 커밋한 경우와 있는 경우의 `.git` 크기(`du -sh .git`)와 `git show`(포인터) 결과를 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `git lfs install` | 필터와 훅을 설치(머신/저장소 설정) |
| `git lfs track` | 어떤 파일을 LFS로 보낼지 `.gitattributes`에 규칙 기록 |
| `.gitattributes` | 규칙표. 커밋해서 공유 |
| [Git LFS 포인터 파일](#git-lfs-pointer-file) | clean 필터가 Git에 남기는 작은 텍스트 |

## 더 읽을거리
- [git-lfs-install 매뉴얼](https://github.com/git-lfs/git-lfs/blob/main/docs/man/git-lfs-install.adoc) — 필터와 훅 설정, 옵션(직접 읽음).
- [git-lfs-track 매뉴얼](https://github.com/git-lfs/git-lfs/blob/main/docs/man/git-lfs-track.adoc) — 패턴 규칙과 옵션(직접 읽음).
- [Git LFS 스펙](https://github.com/git-lfs/git-lfs/blob/main/docs/spec.md) — clean·smudge 동작과 .gitattributes 예(직접 읽음).
