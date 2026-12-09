# DR을 위한 IaC

> 재해복구(DR) 리전의 인프라를 손으로 만들지 않고 코드(IaC, Infrastructure as Code)로 정의해, 기본 리전과 DR 리전에 같은 방식으로 반복 배포하는 방법. 복구 속도와 일관성을 함께 확보한다.

## 쉽게 말하면
건물 설계도가 있으면 같은 건물을 다른 도시에 똑같이 다시 지을 수 있다. 설계도 없이 "대충 이렇게 지었다"는 기억만 있으면 새 도시에서 짓는 데 시간이 오래 걸리고 어딘가 다르게 지어진다.

## 자세히
AWS 재해복구 백서와 CloudFormation 문서(2026-12 열람)에서 확인한 내용이다.
- **IaC가 없을 때의 문제**: 백서는 인프라를 빠르고 오류 없이 다시 배포하려면 항상 IaC(AWS CloudFormation, CDK)로 배포하라고 하며, IaC 없이는 복구 리전에서 워크로드를 복원하기가 복잡해져 복구 시간이 늘고 RTO를 넘길 수 있다고 경고한다.
- **백업할 것은 데이터만이 아니다**: 데이터 외에 코드와 설정, EC2에 쓰는 AMI도 백업한다. CodePipeline으로 애플리케이션 코드·설정 재배포를 자동화할 수 있다. 골든 AMI를 Image Builder로 만들어 기본·백업 리전에 복사해 두면 새 리전에서 재배포·확장에 필요한 모든 것이 갖춰진다.
- **파일럿 라이트·웜 스탠바이에서의 모양**: 기본 리전에는 전체 인프라를, DR 리전에는 축소·꺼 둔 인프라를 같은 IaC로 배포한다. CloudFormation은 의사 매개변수로 계정·리전을 식별하므로 **조건 로직으로 DR 리전에만 축소판을 배포**할 수 있다. 리전마다 계정을 따로 쓰면 자원·보안 격리가 가장 강하다(자격 증명 유출 대비).
- **여러 계정·리전에 한 번에**: StackSets는 관리자 계정에서 하나의 템플릿을 정의해 선택한 대상 계정·리전에 스택을 만들고 갱신·삭제하는 일을 단일 작업으로 수행하게 한다. 문서 목차에는 대상 계정 게이트, 드리프트 탐지, 모범 사례, 매개변수 재정의 등이 있다(세부는 열람하지 않았다). CDK는 익숙한 프로그래밍 언어로 인프라를 정의하고 CloudFormation으로 변환해 배포한다.
- **운영 요령(일반 정리)**: ① 변경은 항상 IaC로만(콘솔 수동 변경 금지) ② 기본·DR 배포를 같은 파이프라인에서 동시에 ③ 드리프트(코드와 실제의 차이) 정기 점검 ④ DR 훈련에서 빈 리전에 IaC만으로 환경을 복원해 시간을 잰다([RTO·RPO](#rto-rpo)) ⑤ 비밀·키는 코드에 넣지 않고 별도 관리.
- **AI 인프라에 적용**: GPU 노드 그룹, 모델 서빙 배포, 벡터 DB, 모델 저장소 접근 권한을 코드화한다. 모델 가중치와 데이터는 코드가 아니므로 별도 복제·백업이 필요하다.

## 그림으로 보기
```mermaid
flowchart LR
A["Git: IaC 템플릿"] --> B["배포 파이프라인"]
B --> C["기본 리전: 전체 인프라"]
B --> D["DR 리전: 축소 또는 꺼 둔 인프라"]
D -->|"장애 시 전체로 확장"| E["운영 용량"]
F["드리프트 점검"] -.-> C
F -.-> D
```

## 예시
```yaml
# 의사 예시: DR 리전에서는 인스턴스 수를 줄여 배포
Conditions:
  IsPrimary: !Equals [!Ref "AWS::Region", "ap-northeast-2"]
Resources:
  Inference:
    Type: AWS::AutoScaling::AutoScalingGroup
    Properties:
      DesiredCapacity: !If [IsPrimary, 20, 2]
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| IaC | 인프라를 코드로 정의·배포 |
| 백업·복제 | 데이터를 복사해 둠 |
| 구성 관리(Ansible 등) | 서버 내부 설정 자동화 |
| 드리프트 | 코드와 실제 인프라의 불일치 |

## 더 읽을거리
- [AWS: Disaster recovery options in the cloud](https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html) — IaC로 복구 리전 재배포, 조건 로직, StackSets
- [AWS CloudFormation StackSets](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/what-is-cfnstacksets.html) — 여러 계정·리전에 스택 배포
