# 초안 PR

> 리뷰를 정식으로 요청하지 않고 "작업 중인 변경"을 공유하려고 만드는 Draft(초안) 상태의 Pull Request. 병합할 수 없고, 준비되면 Ready for review로 바꿔 리뷰를 요청한다.

## 쉽게 말하면
공사 중 건물에 "공사 중" 표지를 붙여 두고 지나가는 사람에게 진행 상황을 보여 주는 것과 같다. 아직 입주(병합)는 안 되고, 완공 표지를 떼면 그때부터 검사관(리뷰어)이 정식으로 온다.

## 자세히
(GitHub Docs "About pull requests" 직접 확인 2026-12. 사용 가능한 저장소 유형(공개·비공개)과 플랜 조건은 이 페이지에 없어 확인하지 못했다.)
- **무엇인가**: PR을 만들 때 초안으로 만들면 리뷰를 정식으로 요청하지 않고 진행 중인 작업을 공유할 수 있다.
- **제한(문서)**: "초안 PR은 병합할 수 없고, 코드 소유자(code owners)에게 자동으로 리뷰가 요청되지 않는다."
- **준비 완료**: 피드백을 받고 싶을 때 Ready for review로 바꾸면 코드 소유자에게 리뷰가 요청된다. 필요하면 언제든 다시 초안으로 되돌릴 수 있다.
- **언제 쓰나(이 지도의 정리)**: ① 방향이 맞는지 일찍 확인하고 싶을 때 ② CI(자동 테스트)를 먼저 돌려 보고 싶을 때 ③ 큰 작업을 쪼개 진행을 공유할 때 ④ 팀원에게 "아직 리뷰하지 마세요"를 명확히 알리고 싶을 때.
- **AI 에이전트와 함께**: 에이전트가 만든 PR은 초안으로 올리고, 사람이 [diff](#review-ai-diff)와 테스트 결과를 확인한 뒤 Ready로 바꾸는 흐름이 안전하다. 사람 검토 전에 자동 병합되지 않게 하는 완충 장치다. 설명은 [PR 설명 템플릿](#pr-description-template)으로 채운다.
- **주의**: 초안이어도 코드는 저장소 참여자에게 보인다. 비밀 키 등 민감 정보를 올리지 않는다. CLI로 만드는 옵션 이름은 이번에 확인하지 않았다.

## 그림으로 보기
```mermaid
flowchart LR
  A["작업 브랜치 push"] --> B["초안 PR 생성"]
  B --> C["CI·진행 공유"]
  C --> D["Ready for review"]
  D --> E["코드 소유자 리뷰 요청"]
  E --> F["승인 후 병합"]
```
```mermaid
flowchart TD
  D["초안: 병합 불가·자동 리뷰 요청 없음"] -->|"준비됨"| R["Ready"]
  R -->|"다시 수정 필요"| D
```

## 예시
에이전트가 결제 화면 리팩터링을 맡아 초안 PR을 올렸다. CI가 통과하고 사람이 diff를 확인한 뒤 Ready로 바꾸자 코드 소유자(결제팀)에게 리뷰 요청이 갔다(가상 사례).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 초안 PR | 작업 중 공유, 병합 불가 |
| 일반 PR(Ready) | 리뷰·병합 대상 |
| 브랜치 push만 | PR 없이 코드만 올림 |
| [코드 리뷰](#code-review-basics) | Ready 이후 정식 검토 절차 |

## 더 읽을거리
- [About pull requests (GitHub Docs)](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests) — 초안 PR의 제한과 Ready 전환(직접 확인).
