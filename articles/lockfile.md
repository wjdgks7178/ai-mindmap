# 락파일 (Lockfile)

> 프로젝트가 쓰는 **모든 패키지의 정확한 버전과 출처, 무결성 해시**를 기록한 파일이다(npm은 `package-lock.json`). 누가 언제 설치해도 같은 의존성이 깔리게 하고, 의존성 변경을 diff로 보이게 한다.

## 쉽게 말하면
레시피에 "밀가루 적당히"라고만 적으면 사람마다 맛이 다르다. 락파일은 "A사 박력분 1.2kg, 로트 번호 123, 봉인 확인"까지 적은 **장보기 영수증**이다. 영수증대로 사면 언제나 같은 요리가 나온다.

## 자세히
(출처: npm 공식 문서 package-lock.json, npm ci를 열어 확인, 2026-12-03. 다른 생태계(pip·uv·poetry·cargo)도 비슷한 파일을 쓴다.)
- **무엇이 기록되나**: 패키지마다 `version`(해당 패키지 package.json의 버전), `resolved`(받은 곳: 레지스트리 tarball URL 또는 git URL+커밋 SHA), `integrity`(sha512/sha1 SRI 해시). npm이 `node_modules`나 `package.json`을 바꿀 때 자동 생성·갱신된다.
- **저장소에 커밋한다**: 문서는 락파일이 "저장소에 커밋하도록 의도된" 파일이라 한다. 팀원·배포·CI가 같은 의존성을 설치하고, 의존성 트리 변화가 코드 리뷰 diff에 나타난다.
- **`lockfileVersion`**: 1(npm v5·v6), 2(v7·v8, 1과 호환), 3(v9 이상, v7과 호환). 버전이 다르면 형식이 다르다.
- **`npm install` vs `npm ci`**: `npm ci`는 CI·배포용 **깨끗한 설치**. 락파일이 반드시 있어야 하고, 락파일이 `package.json`과 맞지 않으면 갱신하지 않고 **오류로 실패**한다. 전체를 한 번에 설치하며 기존 `node_modules`를 지우고 `package.json`·락파일을 **절대 쓰지 않는다**.
- **보안·AI 맥락(일반론)**: `integrity` 해시 덕분에 같은 버전이라도 내용이 바뀐 패키지가 오면 설치가 실패한다. AI 에이전트가 의존성을 추가할 때 락파일 diff를 리뷰하면 낯선 패키지·대량 변경을 잡을 수 있다 → [의존성 위험](#dependency-risk).
- **주의**: 락파일 없이 배포하면 빌드 시점마다 버전이 달라져 "어제는 됐는데"가 생긴다. 락파일 충돌은 임의로 합치지 말고 재생성 후 테스트한다.

## 그림으로 보기
```mermaid
flowchart LR
  P["package.json<br/>범위 ^1.2.0"] --> I["npm install"]
  I --> L["package-lock.json<br/>정확한 버전·해시"]
  L --> CI["npm ci<br/>락파일대로 설치"]
  CI --> OK["동일한 node_modules"]
```
```mermaid
flowchart TD
  M["락파일과 package.json 불일치"] --> F["npm ci는 실패<br/>npm install은 갱신"]
```

## 예시
- CI 스크립트: `npm ci && npm test`. 개발 중 새 패키지 추가: `npm install zod` 후 `package-lock.json` 변경을 함께 커밋.
- 교육 활동: 락파일을 지운 환경과 있는 환경에서 한 달 뒤 설치 결과의 버전 차이를 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| package.json | 허용 버전 **범위**를 선언 |
| 락파일 | 실제 설치된 **정확한 버전**을 고정 |
| `npm install` | 락파일을 갱신할 수 있음 |
| `npm ci` | 락파일 그대로 엄격 설치 |
| [SBOM](#sbom) | 구성 요소 목록을 공유용으로 표준화한 문서 |

## 더 읽을거리
- [npm — package-lock.json](https://docs.npmjs.com/cli/v10/configuring-npm/package-lock-json) — 기록 필드와 lockfileVersion(열어서 확인).
- [npm — npm ci](https://docs.npmjs.com/cli/v10/commands/npm-ci) — 설치 방식 차이(열어서 확인).
