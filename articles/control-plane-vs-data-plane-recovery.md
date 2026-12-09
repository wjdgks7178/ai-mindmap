# control plane vs data plane 복구

> 시스템은 "설정·관리를 하는 층(control plane)"과 "실제 서비스를 처리하는 층(data plane)"으로 나뉜다. 장애 복구 절차가 control plane 작업(새로 만들기·설정 바꾸기)에 의존하면, 그 층이 같이 망가졌을 때 복구가 막힌다. 그래서 복구는 data plane만으로 되게 설계한다.

## 쉽게 말하면
건물에서 엘리베이터가 실제로 사람을 나르는 일(data plane)과, 관리 사무실이 엘리베이터 운행표를 바꾸는 일(control plane)은 다르다. 정전으로 관리 사무실이 멈춰도 엘리베이터는 마지막 운행표대로 움직이는 편이 좋다. 비상시에 "사무실에 전화해서 새 엘리베이터를 만들어 달라"고 하면 복구가 늦어진다.

## 자세히
- **정의(AWS Well-Architected REL11-BP04, 검색 결과 요약 2026-12)**: control plane은 리소스를 구성하는 층, data plane은 서비스를 제공하는 층이다. data plane은 보통 더 높은 가용성 목표와 낮은 복잡도를 갖는다. 복구 단계가 control plane 연산을 호출하면 복원력이 낮아질 수 있다. 예: Route 53에서 DNS 질의 응답은 data plane이지만 라우팅 정책 변경은 control plane이므로 복구에 control plane을 쓰지 않는다.
- **정적 안정성(AWS Fault Isolation Boundaries 백서, 직접 확인)**: data plane은 control plane이 주는 정보에 의존하지만, 의존성이 손상돼도 가용성 영향을 최소화하도록 설계된다(우아한 성능 저하). 또 복구 자체가 **정적**이다. 장애에 동적으로 변경해 대응하지 않고 미리 장애를 견디게 구성해 두므로 control plane이 손상돼도 복구가 실패할 위험이 줄어든다. 이 둘의 결합이 정적 안정성이다. 백서가 든 패턴:
  1. **독립 시작**: 의존성이 없어도 저하된 상태로 시작해 순환 의존으로 인한 재시작 루프를 피함.
  2. **사전 프로비저닝**: 한 가용 영역 손실에 대비해 남은 영역에 인스턴스를 미리 확보. Auto Scaling이 새 인스턴스를 띄우는 것은 EC2 control plane에 의존한다는 점을 지적한다.
  3. **기존 상태 유지**: 의존성이 안 될 때 마지막으로 알던 상태로 동작.
  4. **비동기 상호작용**: control plane 업데이트를 큐로 data plane에 비동기 전달(큐는 크기를 제한).
- **AI 시스템에 적용(일반 정리)**: 장애 복구 시나리오에서 ① 모델 서버 교체가 "새 GPU 인스턴스 생성"(control plane)에 의존하는지 ② 설정 저장소·프롬프트 저장소가 죽으면 서빙이 멈추는지(마지막 설정 캐시로 동작하는지) ③ 벡터 색인 복원이 관리 API가 아니라 미리 준비된 복제본 승격으로 되는지 점검한다([AI 색인 스냅샷 복원](#ai-index-snapshot-restore)). 복구 문서에 "이 단계는 어느 plane에 의존하나"를 표시한다.
- **한계**: 사전 프로비저닝은 비용이 든다. 항상 data plane만으로 복구할 수는 없으니 어떤 단계가 control plane을 쓰는지 알고 그 층의 장애 시 대안을 준비하는 것이 현실적 목표다.

## 그림으로 보기
```mermaid
flowchart TD
C["control plane: 생성·설정 변경"] -.->|"설정 정보 제공"| D["data plane: 요청 처리"]
D --> U["사용자 서비스"]
F["control plane 장애"] -->|"data plane은 마지막 상태로 계속 동작"| D
R["복구: 사전 확보한 용량 사용"] --> D
X["복구에 새 리소스 생성 필요"] -.->|"control plane 의존: 위험"| C
```

## 예시
- 추론 서버가 3개 영역에 분산된 서비스에서 한 영역이 죽는다. 자동 확장으로 새 인스턴스를 띄우는 방식(control plane 의존) 대신, 영역마다 평상시 용량의 150%를 미리 확보해 남은 영역이 즉시 부하를 흡수하게 한다(수치는 예시이며 비용과 균형).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| control plane | 리소스 생성·설정·정책 변경 |
| data plane | 실제 요청 처리와 트래픽 |
| 정적 안정성 | 장애 시 변경 없이 계속 동작하는 성질 |
| 능동 대기(failover) | 장애 시 다른 곳으로 전환(전환 방식이 control plane을 쓰는지가 관건) |

## 더 읽을거리
- [AWS: Static stability (Fault Isolation Boundaries)](https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/static-stability.html) — 정적 안정성과 네 가지 패턴
- [AWS REL11-BP04: Rely on the data plane and not the control plane during recovery](https://docs.aws.amazon.com/wellarchitected/2022-03-31/framework/rel_withstand_component_failures_avoid_control_plane.html) — 복구에 data plane 의존(검색으로 확인)
