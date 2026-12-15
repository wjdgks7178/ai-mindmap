# package-lock.json

> `package-lock.json`은 npm이 **실제로 설치한 의존성 트리의 정확한 버전·출처·무결성 해시를 기록**해, 언제 어디서 설치해도 같은 결과가 나오게 하는 잠금 파일이다.

## 쉽게 말하면
요리 레시피(`package.json`)에는 "소금 약간"이라고 적혀 있지만, 영수증(`package-lock.json`)에는 "○○사 소금 500g, 로트번호 123"이 적혀 있다. 영수증이 있으면 다른 사람이 똑같은 재료로 똑같이 다시 만들 수 있다.

## 자세히
(npm 공식 `package-lock.json` 문서와 `npm ci` 문서 확인)
- **생성 시점**: npm이 `node_modules` 트리나 `package.json`을 바꿀 때마다 생성·갱신.
- **기록 내용**: `packages` 안에 패키지마다
  - `version`: 설치된 버전
  - `resolved`: 받아온 곳(레지스트리 tarball URL, git URL+커밋 등)
  - `integrity`: `sha512` 같은 SRI 해시로 변조·손상 검증
  - 플래그: `dev`, `optional`, `hasInstallScript` 등
  - 최상위 `lockfileVersion`(npm v9 이상은 3)
- **커밋하라**: 문서가 "소스 저장소에 커밋하도록 의도됨"이라 밝힌다. 팀원·배포·CI가 같은 의존성을 쓰고, 변경 내역(diff)으로 의존성 변화를 리뷰할 수 있다. `npm-shrinkwrap.json`이 루트에 있으면 npm은 그것을 쓰고 락 파일은 무시한다. `package-lock.json`은 패키지로 게시되지 않는다.
- **`npm install` vs `npm ci`** (npm 문서): `npm ci`는 CI·배포용 **깨끗한 재현 설치**.
  - 락 파일이 **필수**, `package.json`과 어긋나면 **오류**(락을 고치지 않음)
  - 기존 `node_modules`를 **삭제**하고 설치, 개별 패키지 추가 불가
  - `package.json`·락 파일을 **수정하지 않음**
- **[semver 범위](#semver-ranges)와의 관계**: 범위는 허용 구간, 락 파일은 그 안에서 **고른 값**. 락이 없으면 설치 시점에 따라 다른 버전이 깔린다.
- 락 파일 충돌이 나면 직접 편집하기보다 병합 후 `npm install`로 재생성하는 방법을 쓰는 경우가 많다(일반 지식).

## 그림으로 보기
```mermaid
flowchart LR
  PJ["package.json: 범위 ^1.0.0"] --> I["npm install"]
  I --> L["package-lock.json: 1.2.3 고정"]
  L --> CI["npm ci: 락 그대로 재현"]
```
```mermaid
flowchart TD
  L["lock 항목"] --> V["version"]
  L --> R["resolved: 출처 URL"]
  L --> H["integrity: 해시 검증"]
```

## 예시
```bash
npm install            # 락 파일 생성·갱신
git add package-lock.json
npm ci                 # CI에서: 락 그대로 깨끗이 설치
```
- 로컬에선 되는데 배포 서버에서 깨질 때: 락 파일이 커밋됐는지, `npm ci`로 재현되는지 확인한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| package.json | 원하는 범위(의도) |
| package-lock.json | 실제 설치된 정확한 트리(결과) |
| `npm install` | 필요 시 락 갱신 |
| `npm ci` | 락 그대로 재현, 갱신 안 함 |
| [semver 범위](#semver-ranges) | 락이 고르는 구간 |

## 더 읽을거리
- [package-lock.json (npm Docs)](https://docs.npmjs.com/cli/v10/configuring-npm/package-lock-json) — 기록 필드와 커밋 권고.
- [npm ci (npm Docs)](https://docs.npmjs.com/cli/v10/commands/npm-ci) — install과의 차이.
