# 앞으로 고치기 vs 되돌리기

> 운영 DB 변경이 잘못됐을 때 **되돌리기(rollback, undo)**로 이전 상태로 가느냐, **앞으로 고치기(roll forward, fix forward)**로 새 마이그레이션을 추가해 바로잡느냐의 전략 선택이다.

## 쉽게 말하면
문서를 잘못 고쳤을 때 "실행 취소(Ctrl+Z)"를 누를지, 그 위에 올바른 내용을 새로 덧쓸지의 차이다. 방금 저장 직전이면 취소가 쉽지만, 이미 여러 사람이 이어서 편집했다면 덧쓰는 편이 안전하다.

## 자세히
(Redgate "Failed Flyway database deployments: roll back or fix forward" 확인, 검색 요약 포함. Redgate는 Flyway 판매사라는 점을 감안)
- **배포 중 실패**: 트랜잭션 DDL을 지원하는 DB(예: PostgreSQL)는 실패한 마이그레이션이 자동으로 이전 상태로 돌아간다. MySQL·MariaDB·SQLite 등은 DDL 트랜잭션이 안 돼 중간 상태에 머물 수 있다 → 준비한 롤백 스크립트나 백업 복원이 필요.
- **성공 후 문제 발견**
  - **통제된 앞으로 고치기**: 핫픽스 브랜치에서 새 마이그레이션 작성 → 스테이징 테스트 → 승인 → 새 버전으로 배포. 소스 관리·테스트를 건너뛴 임기응변을 경계.
  - **기능 토글**: 새 기능 문제면 스키마 변경 없이 끈다.
  - **백업 복원**: 마지막 수단(다운타임, 이후 데이터 손실).
- **되돌리기(undo) 스크립트의 한계**: 컬럼·표 삭제는 데이터를 복구할 수 없다. 배포 이후 DB 상태가 달라졌다면 roll forward를 권장한다. 되돌릴 구간의 **모든 버전에 undo 파일**이 있어야 하고, Flyway undo는 Teams/Enterprise 기능이다.
- **실무 요약**: 운영 DB는 기본값으로 **roll forward**(감사 이력도 보존). undo는 파이프라인 초기 단계 실패에 쓰고, 데이터 손실이 걸린 일은 **백업**에 기댄다. 다만 Redgate는 잘 테스트한 undo가 둘 다의 위험을 줄인다고 말한다.
- 팁: 컬럼 삭제를 두 단계로 나누면(→ [2단계 컬럼 삭제](#two-step-column-removal)) 되돌릴 일이 줄어든다.

## 그림으로 보기
```mermaid
flowchart TD
  P["변경 후 문제 발견"] --> Q{"어디서?"}
  Q -->|"배포 중 실패"| R["트랜잭션 DDL 지원?"]
  R -->|"예"| R1["자동 롤백"]
  R -->|"아니오"| R2["롤백 스크립트 또는 백업 복원"]
  Q -->|"배포 성공 후"| S{"데이터가 이미 바뀜?"}
  S -->|"예/불확실"| S1["Roll forward: 새 마이그레이션"]
  S -->|"아니오·검증된 undo 있음"| S2["Undo 실행"]
```
```mermaid
flowchart LR
  V1["V1"] --> V2["V2 (문제)"] --> V3["V3 (수정본)"]
  V2 -.->|"undo"| V1
```

## 예시
- 컬럼 이름을 잘못 지었다면 `V5__rename_phone.sql`을 추가해 이름을 바로잡는다(V4를 고치지 않는다).
- AI가 만든 마이그레이션을 운영에 적용하기 전에는 먼저 [복원 테스트](#restore-test) 가능한 백업을 확보한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Roll forward | 이력이 앞으로만 늘어 감사에 유리 |
| Rollback/Undo | 이전 버전으로 복귀, 데이터 손실 변경엔 무력 |
| 백업 복원 | 전체 되돌림, 이후 데이터 손실 |
| [체크섬 불일치](#checksum-mismatch) | 적용된 파일을 고치지 말아야 하는 이유 |

## 더 읽을거리
- [Roll back or fix forward (Redgate)](https://www.red-gate.com/hub/product-learning/flyway/failed-flyway-database-deployments-roll-back-or-fix-forward) — 상황별 선택.
- [Rollbacks, Undos and Undonts (Redgate)](https://www.red-gate.com/hub/product-learning/flyway/rollbacks-undos-and-undonts/) — undo 한계.
- [Flyway Undo Alternative (Atlas)](https://atlasgo.io/guides/flyway-undo-alternative) — 비판적 시각(경쟁사 글).
