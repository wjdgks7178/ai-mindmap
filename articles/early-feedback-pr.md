# 이른 피드백용 PR (draft PR)

> 코드가 완성되기 전에 **방향(설계)을 확인받으려고 일찍 올리는 풀 리퀘스트**. GitHub의 **초안(draft) PR**은 병합되지 않고 코드 소유자에게 자동 리뷰 요청도 가지 않아, "아직 완성은 아니니 방향만 봐 달라"고 안전하게 공유할 수 있다.

## 쉽게 말하면
집을 다 짓고 나서 "구조가 잘못됐네요"라는 말을 듣는 대신, **뼈대만 세웠을 때** 건축사에게 보여 주는 것이다. 아직 입주는 못 하지만(병합 불가) 방향을 일찍 바로잡을 수 있다.

## 자세히
(GitHub Docs *About pull requests*, Google eng-practices *Speed of code reviews*, *Small CLs* — 직접 읽음)
- **초안 PR의 성격**: 작업 중인 PR을 **정식 리뷰 요청 없이** 공유한다. 문서는 "draft PR은 병합할 수 없다"고 밝힌다. **코드 소유자에게 자동 리뷰 요청이 가지 않으며**, **리뷰 준비(ready for review)**로 바꾸면 그때 요청이 간다. 언제든 다시 초안으로 되돌릴 수 있다([CODEOWNERS](#codeowners)와 연결).
- **PR 화면이 보여 주는 것**: 대화(설명·댓글), 커밋 이력, 체크(테스트·빌드), 변경 파일(diff), 자동 코드 리뷰 결과, 병합 상태(막는 요인).
- **왜 일찍 올리나**: Google 가이드는 리뷰어가 **설계 수준의 피드백을 일찍** 줘 개발자가 막힘 없이 움직이게 하라고 한다. 큰 변경을 끝까지 만들고 나서 방향이 거절되면 낭비가 크다 — 작은 변경이 좋은 이유의 하나로 "리뷰어가 전체 방향을 거절해도 버려지는 일이 적다"를 든다.
- **리뷰 속도 원칙**: 리뷰어는 **최대 1영업일 안에** 응답, 개별 응답은 전체 리뷰 완료보다 더 빨라야 한다. 바쁘면 언제 볼지 알리거나 큰 설계 코멘트만 먼저 준다. 큰 변경은 더 작고 의존적인 변경들로 쪼개 달라고 요청하고, 못 쪼개면 전체 설계에 대해서만 코멘트하고 돌려보낸다.
- **AI 에이전트 활용(해석)**: 에이전트가 만든 큰 작업은 완성 전에 draft PR로 올려 "접근법이 맞는지" 먼저 사람이 확인한다. PR 본문에 **피드백 받고 싶은 질문**(예: "상태 관리를 A안으로 가도 되나요?")을 적는다.

## 그림으로 보기
```mermaid
flowchart LR
    W["뼈대만 구현"] --> D["Draft PR 열기"] --> F["방향 피드백"] --> I["본 구현"] --> R["Ready for review: 소유자 자동 요청"] --> M["병합"]
```
```mermaid
flowchart TD
    A["늦은 PR: 큰 완성본"] --> B["방향 거절 시 큰 낭비"]
    C["이른 PR: 작은 뼈대"] --> D["방향 수정 비용 작음"]
```

## 예시
- PR 제목 `[draft] 결제 재시도 큐 도입`, 본문: "아직 테스트 없음. 질문: 재시도 상태를 DB에 둘지 큐 메타데이터에 둘지? 의견 부탁."
- 에이전트에게: "구현 시작 30분 안에 draft PR을 열고 설계 질문 두 개를 본문에 적어라."

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 정식 PR | 병합·소유자 리뷰 요청 가능 |
| [Draft PR](#draft-pull-request) | 병합 불가, 리뷰 요청 없음 |
| [PR](#pull-request) | 변경 제안·리뷰 단위 전반 |
| WIP 커밋 | 로컬 기록용. draft PR은 공유용 |

## 더 읽을거리
- [About pull requests (GitHub Docs)](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests) — 초안 PR(직접 읽음).
- [Speed of code reviews (Google)](https://google.github.io/eng-practices/review/reviewer/speed.html) — 응답 시간·설계 피드백(직접 읽음).
- [Small CLs (Google)](https://google.github.io/eng-practices/review/developer/small-cls.html) — 작은 변경 기준(직접 읽음).
