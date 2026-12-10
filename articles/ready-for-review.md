# Ready for review 전환

> draft PR을 **"Ready for review"로 바꾸면 그때 코드 소유자(CODEOWNERS)에게 리뷰가 요청**된다. 되돌리기(draft 전환)도 언제든 가능하다.

## 쉽게 말하면
초안 원고를 편집자에게 보여 주기 전엔 "작성 중" 표시를 달아 두고, 완성되면 표시를 떼어 정식 검토를 요청하는 것과 같다.

## 자세히
(GitHub 문서 직접 확인.)
- draft PR은 병합할 수 없고 코드 소유자가 자동으로 리뷰 요청되지 않는다.
- 피드백을 받으려면 draft를 **ready for review**로 전환한다. 이때 코드 소유자에게 리뷰가 요청된다.
- 언제든 PR을 다시 draft로 되돌릴 수 있다.
- 에이전트 작업 흐름: 에이전트가 만든 PR은 draft로 열고, 테스트·자체 점검이 끝난 뒤 사람이 ready로 전환한다([에이전트 PR은 초안으로](#agent-pr-as-draft)).

## 그림으로 보기
```mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> Ready: Ready for review
  Ready --> Draft: Convert to draft
  Ready --> Merged: 병합
```

## 예시
CI가 통과하고 자체 설명을 채운 뒤에 ready로 바꿔 리뷰어 알림을 보낸다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Draft | 병합 불가, 소유자 미요청 |
| Ready | 리뷰 요청 가능 |

## 더 읽을거리
- [GitHub Docs: About pull requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests) — 직접 읽음.
