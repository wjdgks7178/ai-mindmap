# 풀 리퀘스트 기초

> 풀 리퀘스트(PR)는 **내 브랜치의 변경을 본 코드에 합쳐 달라는 제안**이다. 합치기 전에 토론·검토·자동 검사를 거치는 GitHub의 협업 중심 기능이다.

## 쉽게 말하면
논문 투고처럼 "이 수정안을 검토하고 합쳐 주세요"라고 내는 제출물이다. 편집자(리뷰어)가 의견을 달고 통과 기준(테스트)을 확인한 뒤 승인한다.

## 자세히
GitHub 문서를 확인했다.
- PR은 프로젝트에 코드 변경을 **병합하자는 제안**이며, 병합 전 논의와 검토를 가능하게 한다.
- **초안(Draft) PR**: 작업 중인 PR. **초안은 병합할 수 없고**, 코드 소유자 리뷰도 자동 요청되지 않는다. 준비되면 "리뷰 준비됨"으로 바꾸고, 언제든 다시 초안으로 되돌릴 수 있다.
- **화면 구성**: Conversation(설명·타임라인·댓글·리뷰), Commits(브랜치 변화), Files changed(리뷰어가 보는 diff), Checks(테스트·빌드 등 자동 검증), Findings(코드 스캔 경고 같은 자동 리뷰 결과).
- PR 머리와 병합 상자에 병합 상태(차단 요소, 필요한 승인 등)가 표시된다. 병합 방식(merge/squash/rebase)은 이 문서에서 다루지 않아 확인하지 못했다.
- 쓰는 법(제안): 작은 PR, 명확한 제목·설명(왜 바꿨나), 테스트 결과 첨부.
- AI와 함께: AI가 만든 변경은 PR로 올려 사람이 diff를 읽고 승인한다(리뷰가 병목이 되기 쉬우므로 [PR 크기 상한](#pr-size-limit) 참고).

## 그림으로 보기
```mermaid
flowchart LR
  B["기능 브랜치"] --> PR["PR 생성"]
  PR --> RV["리뷰·자동 검사"]
  RV -->|"승인·통과"| M["병합"]
  RV -->|"수정 요청"| B
```
```mermaid
flowchart TD
  D["Draft PR"] -->|"준비됨"| R["리뷰 요청"]
  R -->|"되돌리기"| D
```

## 예시
- 바이브코딩으로 만든 기능을 `feature/login` 브랜치로 푸시하고 PR 생성 → 테스트 통과 확인 → 병합.
- 설명 예시: "무엇을/왜 바꿨는지, 어떻게 확인했는지(테스트·스크린샷)".

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| PR | 병합 제안·검토 |
| 커밋 | 변경 기록 단위 |
| [브랜치 병합](#git-branching) | 실제 합치는 동작 |
| 이슈 | 해야 할 일·문제 기록 |

## 더 읽을거리
- [About pull requests (GitHub Docs)](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests) — 개념과 화면 구성.
