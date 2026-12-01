# .env 파일 쓰는 법

> API 키·DB 비밀번호 같은 설정 값을 코드가 아니라 프로젝트 폴더의 `.env` 파일에 적어 두고, 프로그램이 실행될 때 환경 변수로 읽어 쓰는 관행. 그리고 그 파일을 절대 공개 저장소에 올리지 않는 규칙.

## 쉽게 말하면
집 열쇠를 현관문에 테이프로 붙여 두면 누구나 들어올 수 있다. `.env`는 열쇠를 서랍에 넣어 두고 필요할 때만 꺼내 쓰게 하는 서랍이다. 서랍(.env)을 통째로 인터넷에 올리면 도둑맞은 것과 같다.

## 자세히
(The Twelve-Factor App "Config"와 dotenv README, 직접 확인 2026-12.)
- **원칙(12-factor)**: 배포마다 달라지는 설정(DB 주소, 외부 서비스 자격 증명, 호스트명)은 **환경 변수**에 두고 코드와 엄격히 분리한다. 판별법: **지금 코드를 오픈소스로 공개해도 자격 증명이 드러나지 않는가?** 코드 안에 상수로 박는 것보다는 버전 관리 밖의 설정 파일이 낫지만 실수로 커밋하기 쉽고 흩어지며 언어·프레임워크에 묶인다. dev·test·production처럼 환경을 묶어 이름 붙이는 방식은 스테이징·QA·개인 환경이 늘면 조합이 폭발한다. 그래서 환경 변수를 배포마다 독립적으로 관리한다.
- **dotenv(Node.js)**: 의존성이 없는 모듈로 `.env`의 변수를 `process.env`로 불러온다. 사용: ① `npm install dotenv --save` ② 프로젝트 루트에 `.env` 생성(예: `HELLO="Dotenv"`) ③ 가능한 한 일찍 `require('dotenv').config()`(ES 모듈은 `import 'dotenv/config'`) ④ `process.env`로 읽는다. 코드 변경 없이 쓰려면 CLI: `npx dotenv run -- node index.js`. 이미 환경에 설정된 변수는 `override: true`가 아니면 덮어쓰지 않는다.
- **경고**: **`.env`를 커밋하지 않는다**(dotenvx로 암호화한 경우만 예외). 실수로 올렸다면 파일 제거 + **git 기록에서도 삭제** + 이미 노출된 키는 **즉시 폐기·재발급**(노출된 키는 사실상 유출로 본다, 이 지도의 보강) + 재발 방지용 pre-commit 훅.
- **환경별 파일**: `.env`(개발), `.env.production`처럼 파일을 나누고 **파일 간 상속은 피한다**(값을 복제). 특정 파일은 `dotenv run -f .env.production -- node index.js`.
- **운영 환경**: README는 운영에는 dotenvx 사용을 권한다(`.env.production` 암호화, 서버에 `DOTENV_PRIVATE_KEY_PRODUCTION` 설정, 암호화 파일만 커밋). 클라우드 서비스의 비밀 관리 기능(비밀 저장소)을 쓰는 것이 일반적인 대안이다.
- **필수 습관(바이브코딩)**: ① `.gitignore`에 `.env`를 처음부터 넣는다 ② 저장소에는 키 이름만 적은 `.env.example`을 올린다 ③ AI에게 키를 채팅창에 붙여 넣지 않는다(코드·로그에 박힐 수 있음) ④ AI가 만든 코드에 키가 하드코딩되어 있지 않은지 확인 ⑤ 프런트엔드(브라우저)에 노출되는 변수에는 비밀을 넣지 않는다([비밀 값 관리](#secrets-env)).

## 그림으로 보기
```mermaid
flowchart LR
  E[".env 파일 (git 제외)"] --> D["dotenv가 읽음"]
  D --> P["process.env 변수"]
  P --> A["앱이 API 키 사용"]
  G[".gitignore에 .env"] -.->|"저장소에 올라가지 않음"| E
```
```mermaid
flowchart TD
  X["키를 코드에 직접 입력"] --> X1["저장소 공개 시 유출"]
  Y["키를 .env에 두고 커밋 안 함"] --> Y1["코드를 공개해도 안전"]
```

## 예시
`.env`에 `OPENAI_API_KEY=sk-...`를 적고 `.gitignore`에 `.env`를 넣는다. 팀원에게는 `.env.example`(`OPENAI_API_KEY=`만 적힘)을 공유해 각자 채우게 한다. 실수로 키가 든 `.env`를 푸시했다면 즉시 키를 폐기하고 새로 발급한 뒤 기록에서 파일을 삭제한다(절차 예시).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| .env 파일 | 로컬 설정·비밀 값 파일, 커밋 금지 |
| 환경 변수 | 프로세스에 전달되는 값, .env가 이를 채움 |
| .env.example | 키 이름만 적은 공유용 견본 |
| 비밀 저장소(secrets manager) | 운영용 보안 저장 방식 |

## 더 읽을거리
- [The Twelve-Factor App: Config](https://12factor.net/config) — 설정을 환경 변수에 두는 원칙(직접 확인).
- [dotenv README](https://github.com/motdotla/dotenv) — 사용법·경고·운영 권고(직접 확인).
