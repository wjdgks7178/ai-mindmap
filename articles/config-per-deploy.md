# 배포별 설정 분리

> 개발·스테이징·운영 환경마다 **달라져야 하는 값(주소·키)을 코드가 아니라 설정으로** 빼서, 같은 코드를 환경에 맞게 돌리는 방식. 비밀 값은 저장소에 넣지 않고 배포 환경(비밀 관리 서비스·환경 변수)에서 주입한다.

## 쉽게 말하면
한 가지 요리 레시피(코드)로 한식당 지점마다 재료 공급처(설정)가 다른 것과 같다. 레시피 본문에 공급처 전화번호를 적어 두면 지점이 바뀔 때마다 레시피를 고쳐야 한다. 공급처 목록을 별도 메모(설정)로 두면 레시피는 그대로 두고 메모만 지점별로 바꾸면 된다.

## 자세히
(확인: 이 루틴에서 Vite 8.4.6(Node 22.24.0)을 직접 실행한 `.env` 파일 우선순위 실험, 일반 12-factor 관행 해석. 2026-12-29.)
- **원칙**: 환경마다 다른 값(API 주소, 도메인, 기능 플래그, 비밀 키)은 코드 밖에 둔다. 코드 안에 `if (host == "prod")`처럼 값을 박지 않는다.
- **파일 방식 (Vite 실험)**: `.env`는 모든 모드에, `.env.production`은 production 빌드에 적용된다. `.env`에 `VITE_API_URL=https://staging.example.com`, `.env.production`에 `VITE_API_URL=https://prod.example.com`을 두고 `vite build`를 하면 **번들에 prod 값이 들어갔다**(모드별 파일이 기본 파일을 덮어씀).
- **셸 환경 변수가 파일을 이긴다 (실험)**: `VITE_API_URL=https://shell.example.com vite build`처럼 명령 앞에 환경 변수를 주면 파일 값 대신 그 값이 번들에 들어갔다. CI/CD가 환경별 값을 주입하기 좋은 구조다.
- **비밀 값은 따로**: 파일 방식은 값이 번들에 박히는 변수(`VITE_*`)에만 해당한다. DB 비밀번호·서버 API 키는 서버 런타임 환경 변수나 비밀 관리 서비스로 넣고 저장소에는 커밋하지 않는다([빌드 타임 vs 런타임 환경 변수](#build-time-vs-runtime-env)).
- **.env 파일 취급**: 실제 값이 든 `.env`는 `.gitignore`에 넣고, 이름만 적은 `.env.example`을 커밋해 어떤 변수가 필요한지 알려 준다([.env.example 파일](#env-example-file)).
- **함정**: 스테이징 주소로 빌드한 번들을 운영에 그대로 올리면 운영이 스테이징을 가리킨다(빌드 타임 치환). 환경별로 빌드하거나 런타임 설정(서버가 주는 설정 JSON 등)을 쓴다.

## 그림으로 보기
```mermaid
flowchart TD
  C["같은 코드"] --> D["개발: .env"]
  C --> S["스테이징: .env.staging / CI 변수"]
  C --> P["운영: .env.production / 비밀 관리"]
  D --> R1["API: localhost"]
  S --> R2["API: staging.example.com"]
  P --> R3["API: prod.example.com"]
```
```mermaid
flowchart LR
  F[".env 파일 값"] --> M["최종 값"]
  G[".env.production 값"] --> M
  H["셸 환경 변수"] --> M
  H -.->|"가장 우선(실험)"| M
```

## 예시
```bash
# 운영 빌드: 파일 값 대신 CI가 주입
VITE_API_URL=https://prod.example.com vite build --mode production
```
실험에서 번들에 `prod.example.com`(또는 셸로 준 `shell.example.com`)이 들어갔고 `.env`의 `staging` 값은 쓰이지 않았다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 배포별 설정 | 환경마다 값을 다르게 주입 |
| 하드코딩 | 코드에 값을 박음(환경이 바뀌면 코드 수정) |
| 비밀 관리 서비스 | 키를 암호화해 보관하고 런타임에 주입 |
| [.env.example 파일](#env-example-file) | 필요한 변수 목록을 공유 |
| [빌드 타임 vs 런타임 환경 변수](#build-time-vs-runtime-env) | 값이 박히는 시점 |

## 더 읽을거리
- [Vite: Env Variables and Modes](https://vite.dev/guide/env-and-mode) — 공식 문서(열지 않음, 동작은 직접 빌드 실험으로 확인).
