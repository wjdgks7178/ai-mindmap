# npm과 package.json

> `package.json`은 Node.js 프로젝트의 **이름·버전·실행 명령·필요한 패키지**를 적은 설명서이고, **npm**은 그 패키지들을 설치·관리하는 도구다.

## 쉽게 말하면
요리 레시피 카드다. "이 요리의 이름", "필요한 재료(패키지)와 허용 가능한 브랜드 범위", "조리 명령(scripts)"이 적혀 있어, 누구든 같은 재료를 사서 따라 할 수 있다.

## 자세히
npm 공식 문서를 확인했다.
- **name / version**: 합쳐서 고유 식별자. 새 패키지 이름은 소문자·URL 안전·214자 이하. 버전은 node-semver로 해석 가능해야 하고 변경 시 버전도 바꾸는 것이 원칙(게시하려면 필수).
- **scripts**: 생명주기 이벤트·작업 이름을 명령에 대응시킨 사전. 예: `prepare`는 게시 전과 로컬 설치 때 실행. (일반 관행: `npm run dev`·`npm test`처럼 직접 이름을 붙여 실행)
- **dependencies**: 실행에 필요한 패키지와 **버전 범위**. 테스트 도구·트랜스파일러 같은 개발 도구는 여기에 넣지 말라는 안내.
- **devDependencies**: 개발에만 필요한 도구. 루트에서 `npm install` 할 때 설치되고, 이 패키지를 의존성으로 쓰는 사용자에겐 설치되지 않는다.
- **semver 범위**: `^1.5.2`는 "호환되는 버전"(1.5.2 이상 1.x), `~1.2.3`은 "대략 같은 버전"(패치 수준 변화 위주, 일반 지식).
- **package-lock.json**: 이 문서 페이지에는 용도 설명이 없고, 게시 패키지에서 기본 제외된다는 점만 나온다(고정된 정확한 버전 기록이라는 용도는 일반 지식).
- 보안 팁(일반): AI가 추천한 패키지 이름이 실존하는지·유명한지 확인하고 설치한다(없는 이름을 사칭하는 공급망 공격 위험).

## 그림으로 보기
```mermaid
flowchart LR
  PJ["package.json"] --> NI["npm install"]
  NI --> NM["node_modules/"]
  PJ --> SC["npm run scripts"]
```
```mermaid
flowchart TD
  D["dependencies: 실행 필수"]
  DD["devDependencies: 개발용"]
  D --> BUILD["배포에 포함"]
  DD --> DEV["개발 환경에만"]
```

## 예시
```json
{
  "name": "my-app",
  "version": "1.0.0",
  "scripts": { "dev": "next dev" },
  "dependencies": { "react": "^19.0.0" },
  "devDependencies": { "typescript": "^5.0.0" }
}
```
- AI가 "npm install ○○"를 안내하면 `package.json`의 dependencies에 추가되는지 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| package.json | 의도(필요한 범위) |
| package-lock.json | 실제 설치된 정확한 버전(일반 지식) |
| node_modules | 설치된 파일 더미 |
| [웹 프레임워크](#web-frameworks) | 설치해 쓰는 대상 |

## 더 읽을거리
- [package.json (npm Docs)](https://docs.npmjs.com/cli/v10/configuring-npm/package-json) — 필드 설명.
