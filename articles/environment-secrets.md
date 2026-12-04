# 환경 시크릿

> GitHub Actions에서 저장소 전체가 아니라 특정 배포 환경(예: `prod`, `staging`)에만 연결된 시크릿. 해당 환경을 쓰는 작업만 값을 읽을 수 있어 프로덕션 키를 좁게 보호한다.

## 쉽게 말하면
회사 금고를 층마다 따로 두는 것이다. 개발 금고는 모두가 쓰지만 프로덕션 금고는 그 층(환경)에 배정된 작업만 열 수 있다. 일반 작업이 실수로 프로덕션 열쇠를 집어 가지 못한다.

## 자세히
(출처: GitHub Docs "Using secrets in GitHub Actions"를 열어 확인, 2026-12-04. 이 페이지는 필수 검토자(required reviewers) 설정을 다루지 않아, 그 부분은 확인하지 못했다.)
- **시크릿 수준 세 가지(문서)**: 저장소 시크릿(한 저장소의 워크플로에서 사용; 조직 저장소는 `write` 권한 필요), **환경 시크릿**(배포 환경에 범위 지정; 조직 저장소는 `admin` 접근, 개인 저장소는 소유자 필요), 조직 시크릿(접근 정책으로 여러 저장소 공유: 전체·비공개만·선택 저장소; GitHub Free에서는 비공개 저장소가 접근 불가).
- **의미**: 환경 시크릿은 "이 값은 `prod` 환경 작업에만"이라는 범위를 만든다. 환경 단위의 보호 규칙(승인자, 허용 브랜치 등)과 결합할 수 있다는 점은 GitHub의 환경 관리 문서에 있으나 이번에 확인하지 못했으므로 해당 문서를 따로 확인한다.
- **OIDC와의 관계**: OIDC 토큰의 `environment` 클레임으로 클라우드 쪽에서도 "prod 환경 작업만 배포 권한"을 조건화할 수 있다([OIDC 클라우드 인증](#oidc-cloud-auth)). 장기 키를 환경 시크릿에 저장하는 것보다 OIDC로 키 자체를 없애는 편이 안전하다(문서도 클라우드 자원에는 OIDC를 권한다).
- **사용 규칙(문서)**: 시크릿은 `if:` 조건에서 직접 참조할 수 없어 작업 수준 환경 변수로 설정해야 한다. 설정되지 않은 시크릿은 빈 문자열로 평가된다. 명령줄 인자로 시크릿을 넘기지 말고 환경 변수나 표준 입력을 쓴다.
- **크기**: 48 KB 초과 시크릿은 우회가 필요하다(gpg로 파일을 암호화해 커밋하고 암호만 시크릿으로 저장; 복호화된 내용이 로그에 찍히면 GitHub가 가려 주지 않음).
- **에이전트 시사점(제안)**: AI 에이전트가 수정하는 워크플로가 프로덕션 시크릿에 닿지 않게, 환경을 분리하고 프로덕션 환경은 사람 승인 뒤에만 쓰이게 설계한다([dry_run 기본값](#dry-run-default)).

## 그림으로 보기
```mermaid
flowchart TD
  R["저장소 시크릿: 모든 job"] --> J1["테스트 job"]
  E1["staging 환경 시크릿"] --> J2["staging 배포 job"]
  E2["prod 환경 시크릿"] --> J3["prod 배포 job만"]
```
```mermaid
flowchart LR
  S["시크릿 수준"] --> A["조직: 여러 저장소"]
  S --> B["저장소: 한 저장소"]
  S --> C["환경: 한 배포 환경"]
```

## 예시
```yaml
jobs:
  deploy:
    environment: prod
    runs-on: ubuntu-latest
    steps:
      - run: ./deploy.sh
        env:
          API_KEY: ${{ secrets.PROD_API_KEY }}
```
`environment: prod`인 job만 `PROD_API_KEY`(환경 시크릿)를 읽는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 환경 시크릿 | 특정 환경 job에만 |
| 저장소 시크릿 | 저장소의 모든 job |
| [OIDC 클라우드 인증](#oidc-cloud-auth) | 저장 키 자체를 없앰 |
| [포크 PR과 시크릿](#fork-pr-secrets) | 외부 기여자 코드에 시크릿을 안 넘기는 규칙 |

## 더 읽을거리
- [Using secrets in GitHub Actions (GitHub Docs)](https://docs.github.com/en/actions/security-for-github-actions/security-guides/using-secrets-in-github-actions) — 시크릿 수준, 사용 규칙(열어서 확인).
