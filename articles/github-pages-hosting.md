# GitHub Pages로 정적 배포

> 저장소의 HTML·CSS·JavaScript 파일을 **무료로 웹사이트로 공개**하는 GitHub의 정적 호스팅. 이 AI 개념 지도 사이트도 같은 방식이다.

## 쉽게 말하면
게시판에 인쇄물을 붙이는 것과 같다. 완성된 파일을 올려 두면 누구나 주소로 볼 수 있다. 다만 서버에서 계산해 주는 기능(로그인, DB 처리)은 없다.

## 자세히
GitHub 공식 문서를 확인했다.
- **무엇**: 저장소의 HTML·CSS·JavaScript 파일을 가져와 (필요하면 빌드를 거쳐) 게시하는 **정적 사이트 호스팅**.
- **사이트 종류**: **사용자·조직 사이트**는 계정 이름과 같은 이름의 저장소에, 계정당 하나. **프로젝트 사이트**는 저장소의 폴더에서 서비스하고 저장소당 하나. 기본 주소는 `github.io` 도메인이며 프로젝트 사이트는 경로에 저장소 이름이 붙는다. **사용자 지정 도메인**도 쓸 수 있다.
- **사용 한도**(문서): 저장소 권장 최대 1GB, 게시 사이트 최대 1GB, **대역폭 소프트 한도 월 100GB**, 빌드 소프트 한도 시간당 10회(사용자 정의 GitHub Actions 워크플로로 빌드·게시하면 해당 없음), 배포가 10분을 넘으면 타임아웃.
- **금지·제한**: 주로 상업 목적(온라인 비즈니스, 전자상거래, 상업용 SaaS) 호스팅, 비밀번호·카드번호 같은 민감 거래 처리, 이용약관 위반 콘텐츠.
- **방문자 IP**는 보안 목적으로 기록된다.
- 적합한 곳: 문서, 포트폴리오, 데모, 정적 지식 사이트. 부적합: 로그인·결제·DB가 필요한 앱([BaaS](#baas-backend-as-a-service)나 [서버리스 함수](#serverless-functions)와 결합 필요).
- 주의(일반): 공개 저장소에 비밀 키를 올리지 않는다.

## 그림으로 보기
```mermaid
flowchart LR
  R["저장소: HTML·CSS·JS"] --> B["(선택) 빌드"]
  B --> P["GitHub Pages"]
  P --> U["github.io 주소로 접속"]
```
```mermaid
flowchart TD
  Q["서버 로직 필요?"] -->|"아니오"| S["Pages로 충분"]
  Q -->|"예"| F["서버리스·BaaS 추가"]
```

## 예시
- 마인드맵 학습 사이트: `index.html`이 `data/graph.json`과 글(Markdown)을 읽어 그린다.
- 강의 슬라이드·교안을 HTML로 올려 링크로 공유.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| GitHub Pages | 정적 파일 무료 호스팅 |
| 서버 호스팅 | 서버 코드 실행 |
| [BaaS](#baas-backend-as-a-service) | 백엔드를 서비스로 빌려 씀 |
| [정적 vs 서버](#static-vs-server) | 상위 노드 |

## 더 읽을거리
- [About GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/about-github-pages) — 개요.
- [GitHub Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) — 한도와 제한.
