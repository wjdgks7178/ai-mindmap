# npm ci

> 락파일(`package-lock.json`)에 적힌 의존성 트리를 그대로, 깨끗하게 설치하는 CI·배포용 npm 명령. 락파일과 `package.json`이 어긋나면 오류로 멈추며 락파일을 고쳐 쓰지 않는다.

## 쉽게 말하면
요리 레시피대로 정확한 재료만 새 주방에 차려 놓는 것이다. `npm install`은 "대충 이 정도 재료면 되겠지" 하고 상황에 따라 재료를 바꿔 넣을 수 있지만, `npm ci`는 레시피(락파일)와 재료 목록이 다르면 요리를 시작하지 않는다.

## 자세히
(출처: npm 공식 문서 `npm ci`(v10)를 열어 확인, 2026-12-04. 옵션은 npm 버전별로 다를 수 있다.)
- **정의**: 자동화 환경(CI·테스트·배포)을 위한 clean-install 명령.
- **`npm install`과의 차이(문서)**
  - 프로젝트에 이미 `package-lock.json` 또는 `npm-shrinkwrap.json`이 **있어야** 한다.
  - 락파일과 `package.json`이 불일치하면 락파일을 갱신하지 않고 **오류로 종료**한다.
  - 기존 `node_modules`를 **먼저 삭제**한다.
  - `package.json`과 락파일을 **수정하지 않는다**(설치가 동결됨).
  - 개별 패키지를 추가하는 데는 쓸 수 없고 프로젝트 전체 설치만 한다.
- **주요 옵션**: `install-strategy`(hoisted·nested·shallow·linked), `omit`/`include`(의존성 종류), `ignore-scripts`(패키지 라이프사이클 스크립트 생략), `audit`·`fund`. `--legacy-peer-deps`나 `--install-links` 같은 플래그는 락파일을 만들 때 쓴 것과 같아야 한다.
- **왜 CI에서 쓰나**: 같은 락파일이면 같은 의존성이라 재현성이 높고, 의도치 않은 버전 변경이 CI에서 조용히 들어오지 않는다. 락파일이 어긋난 PR은 CI에서 실패해 발견된다.
- **공급망 관점(제안)**: `--ignore-scripts`로 설치 중 임의 스크립트 실행을 줄일 수 있지만 일부 패키지는 설치 스크립트가 필요하다. [락파일 diff 리뷰](#lockfile-diff-review)와 [integrity 해시](#integrity-hash)와 함께 쓴다.
- **에이전트 시사점**: AI 에이전트가 의존성을 추가할 때 `npm install <pkg>` 후 락파일을 함께 커밋하게 하고, CI는 `npm ci`로 검증한다.

## 그림으로 보기
```mermaid
flowchart TD
  C["npm ci"] --> L{"락파일 있음?"}
  L -->|"없음"| X["오류 종료"]
  L -->|"있음"| M{"package.json과 일치?"}
  M -->|"불일치"| X2["오류 종료 (락파일 수정 안 함)"]
  M -->|"일치"| D["node_modules 삭제 → 락파일대로 설치"]
```
```mermaid
flowchart LR
  I["npm install: 락파일 갱신 가능"] -.-> A["개발"]
  CI["npm ci: 동결·엄격"] -.-> B["CI·배포"]
```

## 예시
```yaml
# GitHub Actions
- run: npm ci
- run: npm test
```
개발자가 `package.json`에 의존성을 추가하고 락파일을 갱신하지 않은 채 푸시하면 CI의 `npm ci`가 불일치로 실패한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| npm ci | 락파일 그대로 엄격 설치, 파일 수정 없음 |
| npm install | 락파일을 갱신할 수 있음 |
| [integrity 해시](#integrity-hash) | 설치된 패키지 내용을 검증 |
| [락파일 diff 리뷰](#lockfile-diff-review) | 의존성 변경을 사람이 검토 |

## 더 읽을거리
- [npm ci (npm Docs)](https://docs.npmjs.com/cli/v10/commands/npm-ci) — clean install 동작과 옵션(열어서 확인).
