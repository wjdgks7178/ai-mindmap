# CODEOWNERS

> 저장소의 **파일·폴더별 책임자(코드 소유자)를 적어 두는 파일**. PR이 그 경로를 바꾸면 해당 소유자에게 **리뷰 요청이 자동으로** 가고, 브랜치 보호와 함께 쓰면 소유자 승인이 없으면 병합할 수 없다. AI 에이전트가 많은 PR을 올릴 때 "누가 어디를 반드시 확인하나"를 고정하는 장치다.

## 쉽게 말하면
회사 건물 도면에 "이 구역 = 시설팀, 저 구역 = 보안팀" 담당표를 붙여 두는 것과 같다. 누가 어느 구역을 고치려 하면 담당 팀에 **자동 결재 요청**이 간다.

## 자세히
(GitHub Docs *About code owners*, 직접 읽음)
- **위치**: `.github/`, 저장소 루트, `docs/` 중 하나에 `CODEOWNERS` 파일. 여러 개면 이 순서에서 **먼저 찾은 것**을 쓴다. 파일은 브랜치별이며 리뷰 요청에는 **PR의 대상(base) 브랜치**에 있어야 한다.
- **문법**: 한 줄에 gitignore 스타일 **경로 패턴 + 소유자들**. 소유자는 `@사용자`, `@조직/팀`, 계정에 연결된 이메일. 소유자는 **쓰기(write) 권한**이 명시적으로 있어야 하고 팀은 보이는 상태+쓰기 권한이 필요. 한 패턴에 소유자 여럿은 **같은 줄**에 쓴다(안 그러면 마지막 소유자만 적용). 경로는 대소문자 구분. 잘못된 줄은 건너뛰고, 모르는/권한 부족한 소유자는 지정되지 않는다. gitignore 기능 중 `#` 이스케이프, `!` 부정, `[ ]` 범위는 **동작하지 않는다**.
- **우선순위**: **마지막으로 일치한 패턴이 이긴다** → 일반 규칙을 위에, 구체적 규칙을 아래에 둔다.
- **크기**: 3MB 미만이어야 하며 넘으면 로드되지 않아 소유자가 표시·요청되지 않는다 → 와일드카드로 통합.
- **강제**: 브랜치 보호 규칙(또는 룰셋)에서 **"Require review from Code Owners"**를 켜면, 변경된 파일의 소유자 **중 한 명**의 승인으로 요건이 충족된다. CODEOWNERS 파일 자체를 보호하려면 `/.github/CODEOWNERS @owner`처럼 소유자를 둔다.
- **초안 PR**: draft PR에는 소유자에게 요청이 가지 않고, **리뷰 준비 상태**로 바뀌면 알림이 간다.
- **문서의 예**: `* @global-owner1 @global-owner2`(기본 소유자), `*.js @js-owner`, `*.txt @octo-org/octocats`(팀), `/build/logs/ @doctocat`, `docs/* docs@example.com`(최상위만), `**/logs @octocat`(어느 깊이든), 상위 `/apps/ @octocat` 뒤 `/apps/github`(소유자 없음)로 하위 폴더 소유권 제거.
- AI 코딩 맥락(해석): 인증·결제·마이그레이션·`.github/workflows` 같은 **민감 경로**에 사람 소유자를 지정하면, 에이전트가 만든 PR이 그 경로를 건드릴 때 반드시 사람이 본다.

## 그림으로 보기
```mermaid
flowchart LR
    PR["PR: src/auth/login.ts 변경"] --> M["CODEOWNERS 일치 패턴 검색: 마지막 일치"] --> O["@security-team 리뷰 자동 요청"] --> B["브랜치 보호: 소유자 승인 필요"] --> MG["병합"]
```
```mermaid
flowchart TD
    A["* @team-all"] --> B["/src/auth/ @security-team"] --> C["/docs/ @docs-team"]
    D["마지막 일치 패턴이 우선"]
```

## 예시
```text
# .github/CODEOWNERS
*                      @org/maintainers
/src/auth/             @org/security
/.github/workflows/    @org/platform
/db/migrations/        @org/dba @org/backend
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 브랜치 보호 | 규칙을 강제. CODEOWNERS는 "누가"를 정함 |
| [AI 보조 리뷰](#ai-assisted-review) | AI가 먼저 보는 리뷰. 소유자는 책임 승인 |
| 리뷰어 수동 지정 | 매번 사람이 지정. CODEOWNERS는 자동 |
| `.gitignore` | 문법만 비슷 |

## 더 읽을거리
- [About code owners (GitHub Docs)](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners) — 위치·문법·강제·예(직접 읽음).
