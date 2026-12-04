# 락파일 diff 리뷰

> PR에서 `package.json`만이 아니라 `package-lock.json`의 변경(특히 `resolved` 주소·새 패키지)을 검토하는 습관과 도구. AI가 추가한 의존성이나 락파일 조작(lockfile injection)이 공급망 공격의 통로가 될 수 있기 때문이다.

## 쉽게 말하면
상품 주문서(package.json)만 확인하고 실제 배송 송장(락파일)의 "배송 출발지"를 안 보면, 주문서와 다른 창고에서 온 물건이 섞여도 모른다. 락파일은 "어느 주소에서 정확히 무엇을 받는가"의 기록이라 거기가 바뀌면 같은 이름의 다른 물건이 들어올 수 있다.

## 자세히
(출처: lockfile-lint 저장소 README를 열어 확인, npm 문서, 웹 검색 결과 요약. 공격 설명은 업체·개인 블로그 중심이라 "주장"으로 읽고 원 자료를 확인한다. 2026-12-04.)
- **락파일의 의미(npm 문서)**: 정확한 의존성 트리를 기록해 설치를 일치시키고, 소스 컨트롤 diff에서 변경을 검토할 수 있게 한다([integrity 해시](#integrity-hash)).
- **lockfile injection(검색 결과의 주장)**: PR에서 매니페스트(package.json)는 그대로 두고 락파일의 `resolved` 다운로드 URL만 바꿔, 설치가 정상 패키지 대신 공격자의 내용을 받게 한다. 패키지 이름·버전이 같아 매니페스트만 본 리뷰어는 이상을 못 본다. GitHub이 큰 락파일 diff를 기본으로 접어 두는 점도 놓치는 이유로 거론된다.
- **도구: lockfile-lint(저장소 README 확인)**: npm·yarn 락파일을 린트해 신뢰 정책 위반(예: PR에 끼어든 악성 리소스)을 잡는다. 옵션 예: `--path`(락파일 경로), `--type npm`(비표준 이름일 때; `package-lock.json`·`npm-shrinkwrap.json`은 자동 감지), `--allowed-hosts`(신뢰하는 레지스트리 제한), `--validate-https`. 예: `npx lockfile-lint --path yarn.lock --allowed-hosts npm yarn --validate-https`. 출력이 없으면 통과. `--validate-integrity`는 내가 읽은 페이지에는 없어 확인하지 못했다.
- **보완 관행(검색 결과)**: 락파일을 CODEOWNERS에 넣어 관리자 승인 필요, 단일 비공개 레지스트리 사용(외부 호스트 URL이 눈에 띔), 큰 락파일 diff는 수동 검토 대신 도구로, 설치는 `npm ci`([npm ci](#npm-ci)).
- **한계**: lockfile-lint는 URL·호스트 정책을 검사할 뿐 패키지 내용이 악성인지 판단하지 못하므로 취약점·악성코드 스캔과 병행한다.
- **AI 에이전트 시사점**: 에이전트가 의존성을 추가하는 PR은 락파일 diff를 요약해 사람에게 보여 주고(새 패키지, 새 호스트, 버전 점프), CI에서 lockfile-lint와 `npm ci`를 필수 검사로 둔다([필수 상태 검사](#required-status-checks)).

## 그림으로 보기
```mermaid
flowchart TD
  PR["의존성 변경 PR"] --> M["package.json 확인"]
  PR --> L["락파일 diff 확인: 새 패키지·resolved 호스트·integrity"]
  L --> T["lockfile-lint: 허용 호스트·HTTPS"]
  T --> OK["통과 시 병합 후보"]
```
```mermaid
flowchart LR
  A["매니페스트는 그대로"] --> B["resolved URL만 바뀜"]
  B --> C["같은 이름·버전, 다른 내용"]
```

## 예시
```bash
npx lockfile-lint --path package-lock.json --allowed-hosts npm --validate-https
```
CI에서 위 명령이 출력을 내면(정책 위반) PR을 막고 `resolved` 호스트가 `registry.npmjs.org` 밖인 항목을 확인한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 락파일 diff 리뷰 | 설치될 실제 주소·해시 변경 검토 |
| [integrity 해시](#integrity-hash) | 받은 파일이 기록과 같은지 검증 |
| [npm ci](#npm-ci) | 락파일 그대로 엄격 설치 |
| 취약점 스캔 | 알려진 취약점·악성 패키지 탐지 |

## 더 읽을거리
- [lockfile-lint (GitHub)](https://github.com/lirantal/lockfile-lint) — 락파일 린트 CLI(열어서 확인).
- [package-lock.json (npm Docs)](https://docs.npmjs.com/cli/v10/configuring-npm/package-lock-json) — 락파일 목적·필드(열어서 확인).
