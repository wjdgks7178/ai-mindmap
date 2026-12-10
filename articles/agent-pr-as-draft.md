# 에이전트 PR은 초안으로

> AI 에이전트가 만든 PR은 **draft로 열어** 사람이 확인하기 전에 병합되거나 리뷰어를 호출하지 않게 한다.

## 쉽게 말하면
신입이 만든 보고서는 팀장 서명 전에는 "초안" 도장을 찍어 두는 것과 같다.

## 자세히
(GitHub 문서의 draft 설명에 근거한 일반 운영 원칙이다.)
- draft는 병합이 불가능하므로 **자동 병합 사고를 막는 안전장치**가 된다.
- 코드 소유자가 자동 요청되지 않아 불완전한 결과로 사람을 호출하지 않는다.
- 흐름: 에이전트 draft PR 생성 → CI·자체 검증 결과를 PR 설명에 기록 → 사람이 검토 후 ready 전환 → 정식 리뷰.
- 이 저장소 방식과의 대비: 일부 자동화 루틴은 main에 직접 푸시하지만(사용자 지시), 일반 팀에서는 draft PR이 안전하다.

## 그림으로 보기
```mermaid
flowchart LR
  A["에이전트 작업"] --> D["draft PR"]
  D --> H["사람 검토"]
  H --> R["ready for review"]
```

## 예시
에이전트가 만든 대규모 리팩터링은 draft로 올려 놓고 사람이 범위를 확인한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| draft PR | 안전한 대기 상태 |
| ready PR | 정식 리뷰·병합 가능 |

## 더 읽을거리
- [GitHub Docs: About pull requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests) — 직접 읽음.
