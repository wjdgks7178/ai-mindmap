# Actions로 Pages 배포

> **커스텀 GitHub Actions 워크플로**로 Pages를 배포하는 방식이다. 빌드(예: Next.js·Astro 정적 빌드) 결과물을 아티팩트로 올리고, 배포 액션이 그것을 사이트로 게시한다.

## 쉽게 말하면
택배 포장(빌드)과 배송(배포)을 각각 다른 직원이 맡고, 포장 상자(아티팩트)를 넘겨받아 배송하는 흐름이다. 배송 직원은 포장이 끝나기를 기다려야 하고(needs), 배송 허가증(권한)이 있어야 한다.

## 자세히
(GitHub Docs "Using custom workflows with GitHub Pages" 확인; 액션 버전은 문서 기재 기준 — 사용 시 최신 확인)
- **먼저**: 저장소 Pages 설정에서 게시 소스를 **GitHub Actions**로 선택해야 한다.
- **세 액션**(문서 기재 버전)
  - `actions/configure-pages@v5`: Pages 설정·사이트 메타데이터 수집
  - `actions/upload-pages-artifact@v4`: 사이트를 포장·업로드. 아티팩트는 **tar 하나가 든 gzip**, **10GB 미만**, **심볼릭·하드 링크 금지**
  - `actions/deploy-pages@v4`: 업로드된 아티팩트 배포
- **권한**: 배포 job에 최소 **`pages: write`**, **`id-token: write`**.
- **환경**: 기본 `github-pages` 환경을 쓰면 브랜치·배포 보호 규칙이 적용된다. 환경 `url`은 배포 단계의 `page_url` 출력으로.
- **job 연결**: 배포 job에 `needs: build`를 둔다. 없으면 아티팩트가 만들어지기 전에 배포가 독립 실행되어 계속 아티팩트를 찾는다.
- **커스텀 도메인과의 관계**: 이 방식은 `CNAME` 파일을 만들지 않으므로 도메인은 Pages 설정 화면에서 지정한다. → [Pages 사용자 지정 도메인](#pages-custom-domain)
- 브랜치 게시(루트·`/docs` 폴더)는 빌드 없는 단순 사이트에 간단하고, 빌드 단계가 있으면 Actions 방식이 맞다.

## 그림으로 보기
```mermaid
flowchart LR
  P["main에 push"] --> B["build job: 빌드"]
  B --> U["upload-pages-artifact"]
  U --> D["deploy job: deploy-pages (needs build)"]
  D --> S["사이트 게시: github-pages 환경 URL"]
```
```mermaid
flowchart TD
  W["워크플로 permissions"] --> W1["pages: write"]
  W --> W2["id-token: write"]
  W --> W3["contents: read"]
```

## 예시
```yaml
name: Deploy Pages
on: { push: { branches: [main] } }
permissions: { contents: read, pages: write, id-token: write }
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/configure-pages@v5
      - run: npm ci && npm run build
      - uses: actions/upload-pages-artifact@v4
        with: { path: ./dist }
  deploy:
    needs: build
    runs-on: ubuntu-latest
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    steps:
      - id: deployment
        uses: actions/deploy-pages@v4
```
- 위는 공식 문서가 설명한 요소를 엮은 예시이며, 빌드 명령·`checkout` 버전은 프로젝트에 맞게 바꾼다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Actions 배포 | 빌드 후 아티팩트를 배포, `CNAME` 파일 없음 |
| 브랜치 게시 | 지정 브랜치·폴더의 파일을 그대로 게시 |
| [GitHub Pages 호스팅](#github-pages-hosting) | 상위 개념 |
| [Pages 사용자 지정 도메인](#pages-custom-domain) | 도메인은 설정 화면에서 |

## 더 읽을거리
- [Using custom workflows with GitHub Pages (GitHub Docs)](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages) — 액션·권한·환경.
