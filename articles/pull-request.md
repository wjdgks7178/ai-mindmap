# 풀 리퀘스트

> 내 브랜치의 변경을 메인 코드에 합쳐 달라고 제안하고, 합치기 전에 사람들이 읽고 논의·검토하는 GitHub의 협업 기능(PR).

## 쉽게 말하면
원고를 출판사 원본에 바로 덮어쓰지 않고 "이렇게 고쳤으니 검토 후 반영해 주세요"라는 쪽지를 붙여 제출하는 것이다. 편집자가 어디가 달라졌는지 보고 의견을 남긴 뒤 승인해야 합쳐진다. AI가 쓴 코드도 PR을 거치면 사람이 한 번 걸러낼 수 있다.

## 자세히
(GitHub Docs: About pull requests, About PR merges, Best practices for PRs, 직접 확인 2026-12.)
- **정의**: 프로젝트에 코드 변경을 병합하자는 **제안**. 변경이 합쳐지기 전에 토론과 검토가 이뤄지는 GitHub의 핵심 협업 기능이다.
- **구성**: Conversation 탭(설명·타임라인·댓글·리뷰), Files changed 탭(리뷰어가 보는 diff), Findings 탭(코드 스캔 같은 자동 검토 결과), 헤더와 머지 박스의 병합 상태(차단 요소·필요한 승인).
- **초안(Draft) PR**: 아직 작업 중인 변경을 공식 리뷰 요청 없이 공유한다. 초안은 병합할 수 없고 코드 소유자에게 자동 리뷰 요청도 가지 않는다. 준비되면 "리뷰 준비"로 전환한다.
- **협업 모델**: **포크 후 PR**(오픈소스: 원본 저장소를 포크해 내 포크에 푸시) / **공유 저장소**(소규모 팀: 한 저장소에 토픽 브랜치를 푸시하고 PR로 검토 시작).
- **병합 방식 3가지**: ① **Merge commit**(기본): PR 브랜치의 모든 커밋을 보존하고 병합 지점을 추가 ② **Squash and merge**: 모든 커밋을 하나로 합쳐 기록이 간결, 중간 커밋은 남지 않음(잔 수정이 많은 하나의 논리적 변경에 적합) ③ **Rebase and merge**: 병합 커밋 없이 커밋을 대상 브랜치에 올려 선형 기록(커밋 SHA가 새로 생김). 장기 브랜치에서 squash는 반복 충돌을 낼 수 있다.
- **좋은 PR 습관(공식 권장)**: ① **작고 집중된 PR**(커지면 쪼갠다) ② 문제·접근·결과를 설명하고 핵심 파일과 검토 순서, 원하는 피드백 종류를 적는다 ③ 관련 이슈를 연결(닫기 키워드) ④ **내 PR을 먼저 직접 리뷰**(diff, 실수로 들어간 변경, 빌드·테스트 확인) ⑤ 의존성·인증·권한·워크플로·민감 데이터 변경은 **보안 관점**으로 특히 꼼꼼히 ⑥ 상태 라벨(ready for review, blocked, in progress).
- **AI 코딩과 PR(이 지도의 제안)**: AI가 만든 큰 변경은 PR을 작게 나눠 달라고 요청하고, 설명란에 AI가 한 일과 사람이 확인한 것을 적고, 테스트·린트 통과를 병합 조건으로 건다. 비밀 값(.env)·권한 설정 변경은 사람이 반드시 확인([.env 쓰는 법](#dotenv-usage)).

## 그림으로 보기
```mermaid
flowchart LR
  B["브랜치에서 작업·커밋"] --> P["PR 생성(초안 가능)"]
  P --> R["리뷰·댓글·자동 검사"]
  R --> A{"승인 + 검사 통과?"}
  A -->|"아니오"| B
  A -->|"예"| M["병합: merge / squash / rebase"]
```
```mermaid
flowchart TD
  M1["Merge commit: 모든 커밋 보존"]
  M2["Squash: 하나로 합침"]
  M3["Rebase: 선형 기록"]
```

## 예시
"로그인 화면 추가" PR을 만들며 설명에 "문제: 이메일 로그인 없음 / 접근: 폼+검증 / 확인: 단위 테스트 통과, 화면 스크린샷"을 적고, 직접 diff를 읽어 실수로 들어간 `.env` 변경을 제거한 뒤 리뷰를 요청한다. 승인 후 잔 수정 커밋이 많으므로 squash로 병합한다(가상 예시).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 풀 리퀘스트 | 병합을 제안·검토하는 절차(GitHub 기능) |
| [브랜치 병합](#branch-merge) | git 자체의 합치기 동작 |
| Draft PR | 병합 불가인 공유용 초안 |
| 이슈 | 해야 할 일·문제 기록, PR은 변경 제안 |

## 더 읽을거리
- [About pull requests (GitHub Docs)](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests) — PR 정의·초안·리뷰·협업 모델(직접 확인).
- [About pull request merges](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges) — 세 가지 병합 방식(직접 확인).
- [Best practices for pull requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/getting-started/best-practices-for-pull-requests) — 작은 PR·설명·보안 검토(직접 확인).
