# GitHub App 설치 토큰

> `GITHUB_TOKEN`은 워크플로가 있는 **그 저장소만** 다룰 수 있다. 다른 저장소나 조직 자원을 다뤄야 할 때, 사람 계정의 개인 액세스 토큰 대신 **GitHub App을 만들어 그 설치 액세스 토큰(1시간 만료)** 을 쓰는 방법이다.

## 쉽게 말하면
회사 출입증(GITHUB_TOKEN)은 우리 사무실 층만 열린다. 옆 사무실 일을 도와야 할 때 사원증에 모든 층을 넣는 대신, 옆 사무실만 열리는 임시 방문증을 따로 발급받는 것이 앱 설치 토큰이다. 방문증은 한 시간 뒤 사라진다.

## 자세히
(GitHub Docs의 "Making authenticated API requests with a GitHub App in a GitHub Actions workflow"와 "Generating an installation access token for a GitHub App"을 직접 읽었다. PAT와의 비교는 문서에 없는 해석이다.)
- **왜 필요한가**: `GITHUB_TOKEN`은 워크플로 저장소 한정이다. GitHub App은 조직이나 다른 저장소의 자원에 접근할 수 있다.
- **설정 단계**
  1. 필요한 권한만 넣어 GitHub App 등록.
  2. 앱의 **클라이언트 ID**(앱 ID와 다름)를 설정 변수로 저장.
  3. 앱의 **비공개 키**를 생성해 BEGIN/END 줄 포함 전체를 시크릿으로 저장.
  4. 앱을 계정에 설치하고 필요한 저장소에만 접근 허용.
  5. 워크플로에서 `actions/create-github-app-token`으로 설치 토큰을 만들어 다음 단계에 전달.
- **토큰 성질**: 설치 액세스 토큰은 **1시간 뒤 만료**된다. 앱 자신의 JWT를 비공개 키로 서명해 `/app/installations/{id}/access_tokens`에 요청해 얻는다. 생성 때 `repositories`(또는 `repository_ids`, 최대 500개)로 **저장소를, `permissions`로 권한을 더 좁힐 수 있다**. 생략하면 설치가 허용한 전체 저장소와 앱이 가진 전체 권한이 된다. 앱 권한이나 설치 범위를 넘을 수는 없다.
- **`permissions` 블록**: 워크플로에 `permissions:`가 있으면 나열하지 않은 권한은 none이다(GITHUB_TOKEN 쪽 설정).
- **PAT 대비(해석)**: PAT는 사람 계정에 묶이고 퇴사·계정 정지에 영향받으며 범위가 넓기 쉽다. 앱 토큰은 사람과 분리되고 짧게 살며 저장소·권한을 좁혀 발급할 수 있어 최소 권한에 유리하다. 대신 앱 등록과 비공개 키 관리라는 운영 부담이 생기므로 비공개 키는 [시크릿 매니저](#secrets-manager)나 보호된 환경 시크릿에 둔다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant W as 워크플로
  participant G as GitHub
  W->>G: 앱 비공개 키로 서명한 JWT 전송
  G-->>W: 설치 액세스 토큰 1시간 유효
  W->>G: 다른 저장소 API 호출(토큰 사용)
```
```mermaid
flowchart TD
  A["GITHUB_TOKEN<br/>이 저장소만"] --> N["다른 저장소가 필요?"]
  N -- 아니오 --> A
  N -- 예 --> B["GitHub App 설치 토큰<br/>저장소·권한 좁혀 발급"]
```

## 예시
```yaml
- id: app-token
  uses: actions/create-github-app-token@v3
  with:
    client-id: ${{ vars.APP_CLIENT_ID }}
    private-key: ${{ secrets.APP_PRIVATE_KEY }}
- run: gh api repos/ORG/other-repo
  env:
    GH_TOKEN: ${{ steps.app-token.outputs.token }}
```
- 모노레포 릴리스 봇이 다른 저장소에 태그를 푸시할 때 쓴다.
- 교육 활용: "열쇠 vs 방문증" 비유로 PAT, GITHUB_TOKEN, 앱 토큰의 범위·수명을 표로 비교한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| GITHUB_TOKEN | 잡마다 자동, 이 저장소 한정 |
| GitHub App 설치 토큰 | 앱이 발급, 1시간, 저장소·권한 좁힘 가능 |
| 개인 액세스 토큰(PAT) | 사람 계정 권한, 수명·범위가 넓기 쉬움 |
| [GITHUB_TOKEN permissions](#github-token-permissions) | 기본 토큰 권한을 줄이는 설정 |

## 더 읽을거리
- [Making authenticated API requests with a GitHub App in a GitHub Actions workflow](https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/making-authenticated-api-requests-with-a-github-app-in-a-github-actions-workflow) — 설정 단계와 예제(직접 읽음).
- [Generating an installation access token for a GitHub App](https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/generating-an-installation-access-token-for-a-github-app) — 만료·범위 좁히기(직접 읽음).
