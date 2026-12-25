# CoE의 네 기능

> 에이전트 CoE가 하는 일을 네 동사로 정리한 것: **Governs(통제), Enables(지원), Optimizes(최적화), Scales(확산)**.

## 쉽게 말하면
항공 관제탑이 안전 통제(Governs)만 하면 비행기가 안 뜬다. 활주로와 정비소를 제공하고(Enables), 운항 품질을 보며 개선하고(Optimizes), 잘 되는 노선을 늘린다(Scales)까지 해야 공항이 성장한다.

## 자세히
(Microsoft Learn "Build an agentic Center of Excellence", 2026-10-22 갱신본, 직접 확인 2026-12)
- **Governs(통제)**: 적절한 검토 없이는 운영에 나가지 못하도록 **릴리스 게이트**를 두고, 누가 만들고 승인했으며 무엇을 하는지 **감사 기록**을 남긴다.
- **Enables(지원)**: 만드는 사람에게 골든 패스·템플릿·교육·커뮤니티를 주어 **올바른 방법이 쉬운 방법**이 되게 한다.
- **Optimizes(최적화)**: 수명 주기 전반의 품질·비용·가치를 모니터링하고 배운 것을 에이전트와 표준에 되먹인다.
- **Scales(확산)**: 한 팀에서 잘 된 것을 조직 전체가 쓰는 반복 가능한 파이프라인으로 만든다.
- **기존 거버넌스와의 관계**: CoE는 보안·컴플라이언스, 클라우드·IT 거버넌스, 로우코드 CoE, M365 거버넌스, 책임 있는 AI 기능을 **대체하지 않고 그 위에** 에이전트 고유의 공백(소유권, 수명 주기, 결정권, 모니터링)을 채운다.
- **왜 필요한가(문서)**: CoE 없이 팀마다 따로 만들면 표준·품질이 다르고 학습이 공유되지 않는다. "처음 5개 에이전트는 괜찮지만 50개가 되면 거버넌스 위기"가 온다.
- **이 지도의 정리**: 통제(Governs)만 강한 CoE는 [문지기](#coe-failure-modes)가 된다. 네 기능이 균형을 이뤄야 한다.

## 그림으로 보기
```mermaid
flowchart LR
  G["Governs<br/>게이트·감사"] --> E["Enables<br/>골든 패스·교육"]
  E --> O["Optimizes<br/>품질·비용·가치"]
  O --> S["Scales<br/>조직 전체 확산"]
  S --> G
```

## 예시
Governs: 고위험 에이전트는 보안 검토 게이트. Enables: 템플릿과 월 1회 워크숍. Optimizes: 월간 정확도·비용 리포트. Scales: 영업팀 견적 에이전트를 다른 지역 팀이 복제해 쓰는 카탈로그.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 네 기능 | CoE가 해야 할 일의 범위 |
| [허브 앤 스포크](#hub-and-spoke-coe) | 조직 배치 방식 |
| [골든 패스](#golden-path) | Enables 기능의 핵심 수단 |
| 거버넌스 위원회 | Governs만 담당 |

## 더 읽을거리
- [Build an agentic Center of Excellence (Microsoft Learn)](https://learn.microsoft.com/en-us/agents/center-of-excellence/) — 네 기능과 실패 유형(직접 읽음).
