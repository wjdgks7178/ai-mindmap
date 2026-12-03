# 깃 이력 재작성

> 이미 커밋된 비밀·개인정보를 **Git 이력 전체에서 지워 다시 쓰는** 작업이다. 하지만 **비밀값(키·토큰)은 이력 정리보다 먼저 폐기·재발급**하는 것이 기본이다. 이력 재작성은 폐기할 수 없는 데이터(개인정보 등)에 쓰는 무거운 수단이다.

## 쉽게 말하면
돈 봉투를 길에 흘렸다면 **먼저 통장을 정지**해야지, 길에서 봉투를 주운 사람 목록을 찾는 게 우선이 아니다. 정지가 끝나면(키 폐기) 그 봉투 흔적을 청소하는 일은 부수적이다.

## 자세히
(출처: GitHub 공식 문서 "Removing sensitive data from a repository"를 열어 확인, 2026-12-03. 문서는 BFG와 git-filter-repo를 비교하지 않으므로 BFG는 다루지 않는다.)
- **1. 먼저 폐기·교체**: 비밀번호·토큰·자격 증명은 폐기하거나 교체한다. 더 이상 접근 권한을 주지 못하면 보통 **이력을 다시 쓸 필요가 없다.** 시크릿 스캐닝 알림이 오면 "폐기됨"으로 표시하고 그대로 둔다. 이력 재작성은 **폐기할 수 없는 데이터**(개인정보·지식 재산)에 쓴다.
- **2. 로컬에서 재작성(git-filter-repo v2.47+)**: `--sensitive-data-removal` 플래그 필요.
```shell
git-filter-repo --sensitive-data-removal --invert-paths --path src/module/phone-numbers.txt
git-filter-repo --sensitive-data-removal --replace-text ../passwords.txt
```
  파일이 이동·이름 변경됐으면 옛 위치마다 `--path`를 추가한다.
- **3. 영향받는 PR 확인**: `grep -c '^refs/pull/.*/head$' .git/filter-repo/changed-refs` — 숫자가 예상보다 크면 이 클론을 폐기. **푸시하면 되돌릴 수 없다.**
- **4. 강제 푸시**: `git push --force --mirror origin`. `refs/pull/` 아래는 읽기 전용이라 실패한다. 다른 ref가 실패하면 브랜치 보호를 일시적으로 끄고 다시 푸시.
- **5. GitHub 지원팀 연락**: 커밋의 캐시된 보기를 지우려면 지원이 필요하다. 소유자·저장소 이름, 영향 PR 수, filter-repo 출력의 "First Changed Commit(s)", 데이터 종류와 이유(실제 값은 제외)를 준비.
- **6. 포크·클론**: 다른 사람의 클론에서는 지울 수 없다. 협업자는 옛 이력 기반 브랜치를 **merge가 아니라 rebase**해야 한다. 포크는 커밋을 유지하므로 포크 소유자에게 삭제를 요청. 지원팀이 처리하기 전까지 커밋은 SHA로 접근 가능.
- **7. 재발 방지**: `.gitignore`, 환경 변수·시크릿 매니저, 커밋 전 스캐너(git-secrets, gitleaks), `git add .`·`git commit -a` 지양과 `git diff --cached` 검토, [푸시 보호](#push-protection) 켜기.

## 그림으로 보기
```mermaid
flowchart TD
  L["비밀 유출 발견"] --> R["1. 키 폐기·재발급"]
  R --> Q{"폐기할 수 있는 데이터?"}
  Q -->|"예"| E["이력 유지 가능"]
  Q -->|"아니오 개인정보 등"| F["filter-repo로 재작성"]
  F --> P["force push + 지원팀 연락"]
```
```mermaid
flowchart LR
  A["내 저장소 재작성"] --> B["다른 클론·포크에는 옛 데이터 남음"]
  B --> C["rebase 안내·포크 삭제 요청"]
```

## 예시
- 실수로 `.env`를 커밋·푸시 → 해당 API 키를 즉시 재발급 → 필요하면 `git-filter-repo --sensitive-data-removal --invert-paths --path .env` → 강제 푸시.
- 교육 활동: 테스트 저장소에 가짜 키를 커밋하고 `git log -p`로 이력에 남는 것을 확인한 뒤 재작성 전후를 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 키 폐기·재발급 | 유출된 비밀을 무효로 만듦(최우선) |
| 이력 재작성 | 이력에서 흔적 제거(폐기 불가 데이터용) |
| `git revert` | 새 커밋으로 되돌림(이전 커밋에 비밀이 남음) |
| [Push protection](#push-protection) | 푸시 전에 막는 예방 |
| [시크릿 매니저](#secrets-manager) | 비밀을 코드 밖에 보관 |

## 더 읽을거리
- [GitHub — Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) — 폐기 우선, git-filter-repo 단계, 포크·클론 처리(열어서 확인).
