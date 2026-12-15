# GitHub Checks와 CI

> GitHub Checks는 풀 리퀘스트(PR)나 커밋에 대해 **자동 테스트·린트·빌드 같은 CI 작업의 결과를 상세한 출력과 함께 보여 주는 기능**이다. GitHub Actions가 만드는 결과가 바로 이 checks이며, 보호된 브랜치가 필수로 요구하면 통과해야 병합할 수 있다.

## 쉽게 말하면
원고를 출판하기 전에 맞춤법 검사·사실 확인·형식 점검을 자동으로 돌려서 합격 도장을 받는 과정이다. 도장이 모두 찍혀야 "병합(출판)" 버튼이 활성화되도록 규칙을 둘 수 있다.

## 자세히
GitHub 문서 「About status checks」를 직접 열어 확인했다.
- **Checks vs 커밋 상태**: **Checks**는 상세 출력·주석·메시지를 담고 GitHub Apps(GitHub Actions 포함)가 만들며 PR의 Checks 탭에 보인다. **커밋 상태(commit status)**는 더 단순한 성공/실패류 신호로 보통 외부 서비스가 만든다. **GitHub Actions는 checks를 만들지 커밋 상태를 만들지 않는다.**
- **결과 값(conclusion)**: 성공(보통 병합 차단 안 함), 실패(검토 필요), 중립(의존 Actions 검사는 성공으로 취급), 취소, **건너뜀**(의존 검사는 성공으로 취급), 시간 초과(검토 필요), 조치 필요(검토 필요), 오래됨(너무 오래 걸려 stale 표시).
- **필수 검사와 병합**: 보호된 브랜치가 상태 검사를 요구하면 **통과해야 PR을 병합**할 수 있다.
- **함정 — 건너뛴 작업**: **건너뛴 작업은 "성공"으로 보고되어 필수 검사여도 병합을 막지 못한다.** 조건(`if:`)이 잘못돼 테스트가 실제로 안 돌아도 초록불이 될 수 있다.
- **커밋 메시지로 건너뛰기**: `push`·`pull_request`로 트리거된 워크플로는 커밋 메시지에 건너뛰기 지시를 넣거나, `skip-checks: true`/`request-checks: true` 트레일러로 해당 커밋의 모든 검사를 건너뛰거나 요청할 수 있다.
- **AI 코딩과의 관계**: AI가 만든 PR을 병합하기 전에 CI 초록불을 확인하는 것이 최소한의 안전망이다. 다만 AI가 테스트를 약화하거나 삭제해 통과시킬 수 있으므로 **어떤 검사가 실제로 돌았는지**와 테스트 변경 내역을 함께 본다([완료=증거](#done-means-evidence)).
- 한계: 이 문서는 `pull_request` 트리거 설정 방법 자체는 다루지 않는다(Actions 문서 참고).

## 그림으로 보기
```mermaid
flowchart LR
  P["PR 생성·푸시"] --> A["GitHub Actions 실행"]
  A --> C["Checks: 테스트·린트·빌드"]
  C --> R{"필수 검사 통과?"}
  R -->|"예"| M["병합 가능"]
  R -->|"아니오"| B["병합 차단·수정"]
```
```mermaid
flowchart TD
  K["결과"] --> S["success·neutral·skipped: 통과 취급"]
  K --> F["failure·timed out·action required: 검토 필요"]
  S -.->|"주의: skipped도 통과"| W["테스트가 안 돌아도 초록불 가능"]
```

## 예시
- PR 화면 아래 "All checks have passed"가 보여도 Checks 탭에서 `test` 작업이 **skipped**인지 확인한다.
- 간단한 워크플로(개념 예): PR이 열리면 `npm test`를 실행하고, 결과가 checks로 표시되며 보호 브랜치 규칙이 이를 필수로 지정한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Checks | 상세 출력이 있는 CI 결과(Actions 포함) |
| 커밋 상태 | 단순 성공/실패 신호(외부 서비스) |
| 필수 검사 | 병합 전에 통과해야 하는 보호 규칙 |
| 건너뜀(skipped) | 실패가 아니라 성공으로 취급 |

## 더 읽을거리
- [About status checks (GitHub Docs)](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/collaborating-on-repositories-with-code-quality-features/about-status-checks) — checks·결론 값·필수 검사.
- [Creating a pull request (GitHub Docs)](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request) — PR 만들기.
