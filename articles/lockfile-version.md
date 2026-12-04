# lockfileVersion

> `package-lock.json` 맨 위에 적힌 락파일 형식 버전 번호. npm 버전에 따라 만드는 형식이 달라서, 팀원이 다른 npm 버전을 쓰면 락파일이 불필요하게 바뀌어 diff가 시끄러워질 수 있다.

## 쉽게 말하면
문서 파일에 "이 문서는 워드 2016 형식"이라고 적힌 표시와 같다. 최신 프로그램은 옛 형식도 읽지만, 저장할 때 형식을 바꾸면 내용이 같아도 파일이 통째로 바뀐 것처럼 보인다.

## 자세히
(출처: npm 공식 문서 `package-lock.json`(v10)을 열어 확인, 2026-12-04.)
- **버전 값(문서)**
  - 버전 표기 없음: npm v5 이전의 오래된 shrinkwrap 파일
  - **1**: npm v5·v6이 사용
  - **2**: npm v7·v8이 사용, 버전 1과 하위 호환
  - **3**: npm v9 이상이 사용, npm v7과 하위 호환
- **읽기 호환**: npm은 공식 지원하지 않는 버전의 락파일이라도 읽을 수 있는 데이터는 최대한 읽는다.
- **실무 문제(제안)**: 한 사람이 옛 npm으로, 다른 사람이 새 npm으로 `npm install`하면 락파일 형식이 서로 덮어써져 PR diff에 의미 없는 변경이 대량 생긴다. 해결: 팀이 쓰는 Node/npm 버전을 고정(`.nvmrc`, `package.json`의 `engines`, CI와 동일 버전)하고, `lockfileVersion` 필드가 의도 없이 바뀌었는지 PR에서 확인한다.
- **에이전트 시사점**: AI 에이전트의 실행 환경 npm 버전이 팀 환경과 다르면 락파일이 통째로 재작성되어 리뷰가 어려워진다([락파일 diff 리뷰](#lockfile-diff-review)). 에이전트 환경도 같은 버전으로 맞춘다.
- **관련**: 락파일 형식 이해는 [integrity 해시](#integrity-hash)·[npm ci](#npm-ci)와 함께 보면 좋다.

## 그림으로 보기
```mermaid
flowchart LR
  V1["lockfileVersion 1: npm 5·6"] --> V2["2: npm 7·8 (1과 호환)"] --> V3["3: npm 9+ (7과 호환)"]
```
```mermaid
flowchart TD
  A["옛 npm이 저장"] --> D["락파일 형식 다툼"]
  B["새 npm이 저장"] --> D
  D --> N["의미 없는 대규모 diff"]
  P["npm 버전 고정"] --> OK["diff 깨끗"]
```

## 예시
락파일 맨 위: `"lockfileVersion": 3`. PR에서 이 값이 2 → 3으로 바뀌었다면 의존성 변경이 아니라 npm 업그레이드의 부수 효과일 수 있으니 의도한 변경인지 확인한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| lockfileVersion | 락파일 형식 버전 |
| package.json의 version | 패키지 자신의 버전 |
| [npm ci](#npm-ci) | 락파일대로 설치하는 명령 |
| [락파일 diff 리뷰](#lockfile-diff-review) | 형식 변경과 실제 변경을 구분 |

## 더 읽을거리
- [package-lock.json (npm Docs)](https://docs.npmjs.com/cli/v10/configuring-npm/package-lock-json) — lockfileVersion 표(열어서 확인).
