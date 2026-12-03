# CI 시크릿 다루기

> CI(자동 빌드·배포)에서 API 키·토큰 같은 비밀값을 **코드에 쓰지 않고 암호화된 저장소에 두고, 실행 때만 주입**하는 방법이다. (아래는 GitHub Actions 기준)

## 쉽게 말하면
금고 번호를 포스트잇에 적어 모니터에 붙이지 않고, 금고지기(CI 플랫폼)에게 맡겨 두었다가 필요한 작업 때만 잠깐 건네는 방식이다. 로그에 번호가 찍히면 가려서(redact) 보여 준다.

## 자세히
(출처: GitHub 공식 문서 "Using secrets in GitHub Actions"를 열어 확인, 2026-12-03. 문서에 없던 '최소 권한' 등은 일반론으로 표시.)
- **만드는 곳**: 저장소(Settings > Secrets and variables > Actions), **환경(Environment) 범위**, 조직(저장소 접근 정책으로 공개 범위 지정). CLI: `gh secret set NAME`(`--env`, `--org`), `gh secret list`.
- **쓰는 법**: `${{ secrets.NAME }}`을 스텝의 `with:` 또는 `env:`에 넣는다. `if:` 조건에서는 직접 못 쓰므로 잡 수준 환경 변수로 옮겨 검사한다. 설정 안 된 시크릿은 빈 문자열.
- **로그 가림(redaction)**: GitHub가 로그에서 시크릿 값을 가린다. 시크릿이 아닌 민감값은 `::add-mask::VALUE`로 가린다. (큰 시크릿 우회 방식으로 출력한 값은 가려지지 않는다.)
- **접근 제한**: **포크에서 트리거된 워크플로에는 시크릿이 전달되지 않는다**(`GITHUB_TOKEN` 제외). 재사용 워크플로에는 자동 전달되지 않고, Dependabot 트리거 워크플로에도 없다. 클라우드 접근은 **OIDC**로 장기 자격 증명 저장을 피할 수 있다.
- **안전한 취급**: 명령줄 인자 대신 환경 변수·STDIN으로 전달(인자는 다른 사용자에게 보이거나 감사 로그에 남을 수 있음). 셸에서 `"$SUPER_SECRET"`처럼 따옴표로 감싼다.
- **한도**: 48KB 초과는 우회가 필요(gpg로 파일을 암호화해 커밋하고 암호만 시크릿으로). Base64는 인코딩일 뿐 **암호화가 아니다**.
- **일반론**: 최소 권한 토큰(읽기 전용, 짧은 수명), 환경별 분리(운영 키는 승인 필요한 environment에), 유출 시 즉시 폐기·재발급, AI 에이전트가 쓰는 키도 같은 원칙.

## 그림으로 보기
```mermaid
flowchart LR
  S["Secrets 저장소<br/>암호화 보관"] --> J["워크플로 실행"]
  J --> E["env로 주입"]
  E --> T["스텝에서 사용"]
  T --> L["로그: 값은 가려짐"]
```
```mermaid
flowchart TD
  F["포크 PR 워크플로"] -.->|"시크릿 전달 안 됨"| X["보호"]
  O["OIDC"] --> C["클라우드 임시 자격 증명"]
```

## 예시
```yaml
jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - run: ./deploy.sh
        env:
          API_TOKEN: ${{ secrets.API_TOKEN }}
```
금지 예: 코드에 `API_TOKEN="sk-..."` 하드코딩 후 커밋, `./deploy.sh --token $API_TOKEN`처럼 명령줄 인자로 전달.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Secrets | 암호화 저장된 비밀값 |
| Variables | 비밀이 아닌 설정 값(로그에 보임) |
| 환경(Environment) 시크릿 | 특정 배포 환경에만 열리고 승인 규칙 가능 |
| OIDC | 장기 키 없이 임시 토큰으로 클라우드 접근 |
| [CI/CD](#ci-cd) | 시크릿이 쓰이는 자동화 파이프라인 |

## 더 읽을거리
- [GitHub — Using secrets in GitHub Actions](https://docs.github.com/en/actions/security-for-github-actions/security-guides/using-secrets-in-github-actions) — 생성·사용·가림·포크 제한·OIDC(열어서 확인).
