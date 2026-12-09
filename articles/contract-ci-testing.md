# 계약 CI 테스트

> 데이터 계약을 **CI/CD 파이프라인에서 자동으로 시험**하는 것이다. 코드를 올릴 때마다 계약 파일을 린트하고, 실제 데이터에 대해 스키마·품질 검사를 돌려 어기면 배포를 막는다.

## 쉽게 말하면
자동차 공장 출고 전 검사 라인과 같다. 부품(코드·데이터)이 나올 때마다 자동으로 규격(계약)에 맞는지 재고, 불량이면 출고 레일이 멈춘다. 사람이 가끔 눈으로 보는 것보다 매번 빠짐없이 재는 게 핵심이다.

## 자세히
(datacontract-action의 GitHub README와 datacontract-cli README를 직접 읽었다. 아래 워크플로 예시는 README의 구조를 요약한 것이다.)
- **CLI 명령**: `lint`(계약 문법 검증), `test`(서버에 접속해 스키마·품질 검사 실행, 자격 증명은 환경 변수), `breaking`(두 버전을 비교해 소비자 보장을 깨면 실패). `ci` 명령은 목록에만 있고 README에 세부 설명이 없다.
- **GitHub Action(`datacontract/datacontract-action`)**: `datacontract/cli` 도커 이미지를 실행하고 JUnit XML 보고서(기본 `TEST-datacontract.xml`)를 작업 공간에 쓴다. 입력은 `location`(로컬 계약 파일 또는 원격 URL), `server`(시험할 서버 이름 또는 `all`), `junit-test-report`, `publish`(결과를 Data Mesh Manager 등의 엔드포인트에 올릴 때). 서버 자격 증명은 GitHub Secrets에서 환경 변수로 넘기길 권장한다.
- **워크플로 구성(README 예시 요약)**: ① 체크아웃 ② 컨테이너가 비루트 사용자라 작업 공간을 쓰기 가능하게 `chmod` ③ 계약 시험 액션 실행 ④ `dorny/test-reporter`로 JUnit 결과를 요약(`if: always()`로 실패해도 표시, 선택).
- **언제 돌리나(일반 원칙)**: 계약 파일을 바꾸는 PR에서는 `lint`와 `breaking`, 데이터 파이프라인 배포·정기 일정에서는 `test`. 운영 데이터에 접속하는 시험은 읽기 전용 계정과 비용(쿼리량)을 고려한다.
- **한계**: 시험이 통과해도 계약에 적히지 않은 기대는 보장되지 않는다. 계약 자체의 완전성은 사람이 리뷰해야 한다.

## 그림으로 보기
```mermaid
flowchart LR
  PR["계약·코드 변경 PR"] --> L["lint"]
  L --> B["breaking 비교"]
  B --> T["test: 실제 데이터 검사"]
  T --> R{"통과?"}
  R -->|"예"| D["배포"]
  R -->|"아니오"| X["배포 중단·보고서"]
```
```mermaid
sequenceDiagram
  participant CI as CI 러너
  participant C as datacontract 컨테이너
  participant S as 데이터 서버
  CI->>C: 계약 파일·자격 증명 전달
  C->>S: 스키마·품질 쿼리
  S-->>C: 결과
  C-->>CI: JUnit XML 보고서
```

## 예시
- PR에서 `orders.odcs.yaml`이 바뀌면 `breaking`으로 열 삭제를 검출해 병합을 막고, 매일 새벽 일정으로 `test`를 돌려 최신성과 행 수 SLA를 확인.
- 교육 소재: 가상의 계약과 CI 단계 4개를 카드로 만들어 순서대로 배열하고 각 단계가 막는 사고를 연결.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 계약 CI 테스트 | 계약 대비 자동 시험 |
| [깨지는 변경과 SemVer](#breaking-change-semver) | 변경이 호환되는지 판정 |
| [데이터 계약](#data-contract) | 시험 대상이 되는 명세 |
| [오픈소스 품질 도구 비교](#open-source-dq-tools-comparison) | 계약 시험이 내부적으로 쓰는 검사 엔진 후보 |

## 더 읽을거리
- [datacontract-action (GitHub)](https://github.com/datacontract/datacontract-action) — 입력과 예시 워크플로(직접 읽음).
- [datacontract-cli (GitHub)](https://github.com/datacontract/datacontract-cli) — lint·test·breaking(직접 읽음).
