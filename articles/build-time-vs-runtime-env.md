# 빌드 타임 vs 런타임 환경 변수

> 환경 변수를 **빌드할 때 코드 안에 박아 넣는지**(빌드 타임), **프로그램이 실행될 때 읽는지**(런타임)의 차이. 프론트엔드 번들러(Vite 등)의 `VITE_` 변수는 빌드 타임에 **공개 JS 파일에 글자 그대로 들어간다.** 그래서 비밀 값을 넣으면 안 된다.

## 쉽게 말하면
인쇄소에서 포스터를 찍을 때 전화번호를 포스터에 "인쇄"하면(빌드 타임) 번호가 바뀌어도 이미 찍힌 포스터는 그대로다. 반대로 포스터에 "접수처에 물어보세요"라고 쓰고 접수처 전화번호를 매번 알려 주면(런타임) 번호가 바뀌어도 포스터를 다시 찍지 않아도 된다. 그리고 포스터에 인쇄된 내용은 누구나 읽을 수 있다.

## 자세히
(확인: 이 루틴에서 Vite 8.4.6(Node 22.24.0)을 직접 설치해 `vite build`를 실행하고 결과 번들을 grep으로 확인. 로컬 실험이며 다른 프레임워크는 규칙이 다를 수 있다. 2026-12-29.)
- **빌드 타임 치환**: `import.meta.env.VITE_API_URL`은 빌드할 때 **값이 코드에 직접 치환**된다. 번들 안에서 `console.log("API URL:", "https://prod.example.com")` 같은 문자열로 남았다.
- **VITE_ 접두사가 없으면 노출 안 됨**: `.env`에 `SECRET_KEY=sk-should-not-leak`를 두고 코드에서 `import.meta.env.SECRET_KEY`를 읽으면 번들에는 `void 0`(undefined)이 들어갔다. 접두사 없는 변수는 클라이언트 번들에 포함되지 않는다.
- **하지만 VITE_를 붙이면 바로 노출**: `VITE_SECRET_TOKEN=sk-oops-123`을 만들었더니 번들 JS 안에 `sk-oops-123`이 **그대로 들어 있었다.** 브라우저 개발자 도구로 누구나 읽을 수 있다.
- **빌드 후 .env를 고쳐도 소용없음**: `.env`의 값을 바꿨지만 이미 만든 `dist/`에는 예전 값(`staging.example.com`)이 그대로였다. 값을 바꾸려면 **다시 빌드**해야 한다.
- **우선순위(실험)**: `.env`(VITE_API_URL=staging)와 `.env.production`(prod)이 있을 때 `vite build`는 production 모드라 prod 값이 번들에 들어갔다. 셸에서 `VITE_API_URL=https://shell.example.com vite build`처럼 환경 변수를 주면 그 값이 파일 값을 이겼다.
- **런타임 환경 변수**: Node 서버가 `process.env.X`를 읽는 방식은 서버가 **시작될 때** 값이 정해지고 코드에는 박히지 않는다. 서버 쪽 비밀(API 키, DB 비밀번호)은 이쪽에 둔다.
- **판단 규칙**: 브라우저로 가는 코드에 들어갈 값은 "공개되어도 되는 값"(공개 API 주소, 공개 키)만. 비밀은 서버(런타임)에서만 쓰고 프론트엔드는 서버를 호출한다. 자세한 위험은 [프론트엔드 비밀 노출](#frontend-secret-exposure).

## 그림으로 보기
```mermaid
flowchart LR
  E[".env: VITE_API_URL=..."] --> B["vite build"]
  B --> J["dist/*.js<br/>값이 글자로 박힘"]
  J --> U["사용자 브라우저: 누구나 읽음"]
  S["SECRET_KEY (접두사 없음)"] --> B2["번들에서 undefined"]
```
```mermaid
flowchart TD
  C["값을 바꾸고 싶다"] --> Q{"빌드 타임 변수?"}
  Q -->|"예"| R["다시 빌드·배포 필요"]
  Q -->|"런타임 변수"| R2["서버 재시작이면 충분"]
```

## 예시
```bash
# .env
VITE_API_URL=https://staging.example.com     # 공개되어도 되는 값
SECRET_KEY=sk-...                            # 번들에 안 들어감
VITE_SECRET_TOKEN=sk-oops                    # 번들에 들어감 → 금지
vite build && grep -o 'sk-oops' dist/assets/*.js   # 발견되면 유출
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 빌드 타임 변수 | 번들에 문자열로 박힘, 바꾸려면 재빌드 |
| 런타임 변수 | 프로세스 시작 시 읽음, 코드에 안 박힘 |
| `VITE_` 접두사 | 클라이언트에 노출을 허용한다는 표시 |
| [프론트엔드 비밀 노출](#frontend-secret-exposure) | 위험 사례 |
| [배포별 설정 분리](#config-per-deploy) | 환경마다 값을 달리하는 법 |

## 더 읽을거리
- [Vite: Env Variables and Modes](https://vite.dev/guide/env-and-mode) — 공식 문서(페이지는 열지 않았고, 동작은 직접 빌드 실험으로 확인).
