# 필수 상태 검사

> 브랜치 보호(또는 룰셋)에서 "이 CI 검사들이 통과해야만 병합할 수 있다"고 정해 두는 규칙. AI 에이전트나 사람이 만든 변경이 테스트·린트를 통과하지 않은 채 `main`에 들어가는 것을 막는 가장 기본적인 관문이다.

## 쉽게 말하면
공항 보안 검색대처럼, 검사(테스트)를 통과하지 못한 짐(PR)은 비행기(main)에 실을 수 없다. 검색대를 직원이 몰래 우회하지 못하게 규칙으로 못 박는 것이 "필수"의 뜻이다.

## 자세히
(출처: GitHub Docs "About protected branches"를 열어 확인, 2026-12-04. 세부 설정 화면은 바뀔 수 있다.)
- **통과로 인정하는 상태**: 필수 검사(체크 또는 커밋 상태)는 병합 전에 `successful`, `skipped`, `neutral`로 보고되어야 한다. 문서가 보류(pending)를 직접 다루지는 않지만 인정 목록에 없으므로 병합을 막는 것으로 읽힌다(내 해석).
- **출처 제한**: 검사의 출처를 특정 GitHub 앱으로 고정할 수 있다. 고정하지 않으면 쓰기 권한이 있는 누구나(사람·통합) 상태를 설정할 수 있고, 예상치 못한 출처에서 온 상태면 병합이 막힌다.
- **엄격(strict, 기본) / 느슨(loose)**: 엄격 모드는 PR 브랜치가 기준 브랜치와 **최신 상태**여야 병합할 수 있다(다른 변경이 먼저 들어오면 재빌드가 늘어남). 느슨 모드는 최신일 필요가 없어 재빌드가 적지만, 검사를 통과했어도 병합 후 변경이 서로 호환되지 않으면 실패할 수 있다. 비활성이면 병합 제한이 없다.
- **작업 이름 유일성**: 모든 워크플로에서 잡(job) 이름을 고유하게 한다. 중복되면 검사 결과가 모호해져 PR 병합이 막힐 수 있다.
- **에이전트 시사점(제안)**: AI 에이전트의 PR이 [special-casing](#special-casing)이나 테스트 삭제로 통과하는 것을 막으려면 필수 검사에 테스트·린트·타입 검사·보안 검사를 넣고, 테스트 파일 변경 검사도 추가한다([테스트 파일 보호](#test-file-protection)). 우회 권한을 에이전트에게 주지 않는다([GitHub 룰셋](#github-rulesets)).
- **한계**: 검사가 약하면(테스트 부족) 필수여도 의미가 적다. 필수 검사는 품질의 하한선이다.

## 그림으로 보기
```mermaid
flowchart TD
  PR["PR 생성"] --> CI["CI 실행: test · lint · type"]
  CI --> S{"필수 검사 모두 success/skipped/neutral?"}
  S -->|"예"| M["병합 가능"]
  S -->|"아니오"| B["병합 차단"]
```
```mermaid
flowchart LR
  ST["엄격: 최신 필요 → 재빌드 ↑ · 안전"] --- LO["느슨: 재빌드 ↓ · 병합 후 충돌 위험"]
```

## 예시
필수 검사 목록: `test`, `lint`, `typecheck`. PR이 `test`에서 실패하면 병합 버튼이 막힌다. 에이전트가 테스트를 삭제해 통과시키려 해도 "테스트 파일 변경 금지" 검사가 별도로 실패하도록 구성한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 필수 상태 검사 | CI 통과를 병합 조건으로 강제 |
| [머지 큐](#merge-queue) | 병합 직전 최신 기준으로 다시 검사 |
| [GitHub 룰셋](#github-rulesets) | 필수 검사를 담는 규칙 묶음 |
| [장애 복구 순서](#incident-recovery-order) | 재발 방지로 이 검사를 추가 |

## 더 읽을거리
- [About protected branches (GitHub Docs)](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) — Require status checks before merging(열어서 확인).
