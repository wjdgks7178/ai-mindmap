# RTO·RPO

> **RTO(Recovery Time Objective)** 는 장애 후 서비스를 다시 쓸 수 있을 때까지 허용하는 최대 시간, **RPO(Recovery Point Objective)** 는 복구 시 잃어도 되는 최대 데이터 기간(마지막 복구 지점 이후 시간)이다.

## 쉽게 말하면
워드 문서를 쓰다 컴퓨터가 꺼졌다고 하자. 자동 저장이 10분마다였다면 최대 10분치를 잃는다(RPO=10분). 다시 켜서 이어 쓰기까지 30분 이내여야 한다고 정하면 RTO=30분이다. 하나는 "얼마나 잃어도 되나", 하나는 "얼마나 빨리 돌아와야 하나"다.

## 자세히
- **정의(AWS Well-Architected와 재해복구 백서, 2026-12 열람)**: RPO는 마지막 복구 지점 이후 허용되는 최대 시간으로 감내 가능한 데이터 손실을 정한다. RTO와 RPO는 재해복구 전략을 짤 때 조직이 가장 흔히 기준으로 삼는 두 목표다. 장애 시 데이터 복구는 이 RPO·RTO 안에서 이뤄지도록 백업 또는 재생성 방안을 세운다(REL09-BP01).
- **데이터별로 다르게**: 데이터 원천을 식별하고 중요도로 분류한다. 어떤 것은 RPO가 거의 0이어야 하고 어떤 것은 어느 정도 손실을 감내한다. 복원에 걸리는 시간은 백업 유형·재생성 복잡도에 달려 있고 RTO 안에 들어야 한다. 백업 주기는 RPO에 따라 정한다.
- **전략별 일반 목표(AWS REL13-BP02)**: 백업 후 복원은 RPO 수 시간·RTO 최대 24시간, 파일럿 라이트는 RPO 수 분·RTO 수십 분, 웜 스탠바이는 RPO 수 초·RTO 수 분. 수치는 AWS의 일반 지침이며 워크로드마다 다르다. 단순할수록 RTO·RPO가 크고, 준비 수준이 높을수록 비용이 든다.
- **백업 대신 재생성**: 캐시나 읽기 복제본처럼 다른 소스에서 다시 만들 수 있고 RPO·RTO를 맞추면 백업이 필요 없을 수 있다. 복원이 재생성보다 오래 걸려 RTO를 어기는 경우도 고려한다.
- **AI 시스템에 적용(일반 정리)**: 학습 데이터·특징 저장소·모델 가중치·벡터 색인·프롬프트 설정마다 RPO·RTO를 따로 정한다. 예: 벡터 색인은 원문에서 재생성 가능하지만 시간이 길어 RTO가 문제일 수 있다([AI 색인 스냅샷 복원](#ai-index-snapshot-restore)).
- **검증 필수**: 목표를 정해도 복원 시험을 하지 않으면 달성 여부를 모른다([복원 검증 항목](#restore-validation-checks)).

## 그림으로 보기
```mermaid
flowchart LR
A["마지막 백업"] -->|"RPO: 잃을 수 있는 데이터 구간"| B["장애 발생"]
B -->|"RTO: 복구까지 허용 시간"| C["서비스 재개"]
```

## 예시
- 상담 챗봇의 대화 로그: RPO 1시간(시간당 백업), RTO 4시간. 모델 가중치: 변경이 드물어 RPO 1일, RTO 2시간. 벡터 색인: 원문에서 재생성하면 6시간 걸리므로 RTO 1시간을 맞추려고 스냅샷 복원 방식을 택한다(가상 수치).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| RPO | 데이터를 얼마나 잃어도 되는가(시점) |
| RTO | 얼마나 빨리 복구해야 하는가(시간) |
| SLA 가용성 | 연간 가동률 약속(복구 목표와 관련은 있으나 다름) |
| 백업 보존 기간 | 백업을 얼마나 오래 두는가 |

## 더 읽을거리
- [AWS Well-Architected REL09-BP01](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_backing_up_data_identified_backups_data.html) — 데이터 분류, RPO에 따른 백업 주기, 재생성 대안
- [AWS: Disaster Recovery of Workloads on AWS](https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html) — 전략별 RTO·RPO
