# 혼합 로봇 군집 창고

> 바퀴 자율주행 로봇(AMR), 로봇 팔, 휴머노이드를 한 창고에서 함께 굴리는 운영 방식. 핵심 과제는 로봇 성능이 아니라 **여러 제조사 로봇을 하나의 작업 흐름으로 묶는 오케스트레이션**이다.

## 쉽게 말하면
택배 터미널에 지게차, 컨베이어, 사람 분류원이 섞여 있다고 하자. 누가 어디로 가고 어느 문을 먼저 통과할지 정하는 관제실이 없으면 서로 막힌다. 혼합 군집 창고는 이 관제실을 소프트웨어로 만들고, 휴머노이드는 "사람 자리 같은 마지막 한 구간"에 끼워 넣는 구조다.

## 자세히
WarehouseRoboticsReport의 정리는 직접 읽었다. 휴머노이드 시범 배치 글(The Humanoid Race)은 **출처가 보관본·미확인**이라 수치를 참고용으로만 쓴다.
- **세 용어**: 플릿 관리(감시·제어), 오케스트레이션(작업·자원 조율로 끝까지 흐르게 함), 자동화(사람 개입 감소).
- **핵심 기능**: 제조사 가로지르는 가시성, 작업 배정·재배정, 교차로·충전소 교통 제어, 충전 최적화, WMS·MES·ERP 연동, 예지 정비.
- **표준**: VDA 5050(AMR·AGV와 중앙 관리 시스템 간 통신, v3.0이 2026-03 GitHub 공개·04-21 발표, MQTT 기반) / MassRobotics 상호운용 표준(로봇과 관리자가 위치·상태를 직접 공유) / Open-RMF(여러 플랫폼과 건물 시스템 조율). 한 출처 요약으로 "VDA는 제어, MRIS는 정보 공유, Open-RMF는 다중 플랫폼 조율".
- **한계**: 표준은 "어떻게 말하나"만 정하고 "무엇을 결정하나"는 정하지 않는다. 경로·우선순위·정체·교착 해결은 플랫폼이 구현해야 한다. 안전도 표준 범위 밖.
- **엣지화**: 정책은 중앙에서 정하고 국소 자율은 엣지에 두는 배치가 2026년 우수 사례로 소개된다.
- **휴머노이드 시범(미확인 출처, 벤더 주장)**: 기존 컨베이어·AMR은 그대로 두고 토트 피킹·팔레타이징 같은 마지막 구간에 투입. 미들웨어(ROS2·벤더 API)로 WMS·AMR 관리자·컨베이어 PLC와 연결. 혼합 군집의 스케줄·충돌 회피가 어려웠고, 통합에 8~28주가 걸렸다는 보고. 포장 변형·가려진 바코드·좁은 통로가 약점. 비용 수치(대당 15만~40만 달러 등)는 확인 불가.
- **시장 수치(보고서 인용, 이해관계 있는 출처)**: 신규 AMR 설치 중앙값 2024년 15대→2026년 35대, 충전 최적화로 가동률 15~20% 향상 주장.

## 그림으로 보기
```mermaid
flowchart TB
  W["WMS·ERP"] --> O["오케스트레이션 계층<br/>작업 배정·교통·충전"]
  O --> A["AMR 군집<br/>VDA 5050"]
  O --> B["로봇 팔<br/>스테이션"]
  O --> H["휴머노이드<br/>마지막 구간"]
  O --> P["사람 작업자<br/>안전 구역 규칙"]
```

```mermaid
sequenceDiagram
  participant WMS
  participant ORC as 오케스트레이터
  participant AMR
  participant HUM as 휴머노이드
  WMS->>ORC: 주문
  ORC->>AMR: 토트 이송
  AMR->>HUM: 스테이션 도착
  HUM->>ORC: 피킹 완료
  ORC->>WMS: 상태 보고
```

## 예시
- 기존 AMR·컨베이어를 유지한 채 출고 끝단 팔레타이저 자리에만 휴머노이드를 시범 투입한다.
- 도입 검토 질문: 표준이 정해 주지 않는 정체·교착 처리는 누가 만드는가? 사람과의 인계 절차는?

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [휴머노이드 폼팩터 논쟁](#humanoid-form-factor-debate) | 형태 선택. 이 노드는 섞어 운영하는 현실 해법 |
| [하드웨어 비종속 로봇 소프트웨어](#hardware-agnostic-robot-software) | 응용 계층을 몸체에서 분리하는 설계 |
| VDA 5050 | 통신 규약. 의사결정은 범위 밖 |
| Open-RMF | 오픈소스 다중 플랫폼 조율 |

## 더 읽을거리
- [Warehouse Robot Fleet Management Software](https://warehouseroboticsreport.com/posts/warehouse-robot-fleet-management-software) — 직접 읽음.
- [Warehouse Dispatch: humanoids 2025–26](https://thehumanoidrace.com/news/warehouse-dispatch-where-humanoid-robots-actually-moved-boxes-in-2025-26-mrej26rs) — 직접 읽었으나 출처 미확인 표시, 벤더 주장.
- [Warehouse AMRs in 2026 (Promwad)](https://promwad.com/news/warehouse-amrs-in-2026-what-changes-when-perception-routing-and-fleet-logic-move-to-the-edge) — 검색 요약만 확인.
