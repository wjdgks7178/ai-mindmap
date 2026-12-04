# 복제는 백업이 아니다

> 데이터베이스 복제(replica·standby)는 장애 시 서비스를 이어 가는 가용성 장치이지 실수로 지운 데이터를 되살리는 백업이 아니다. 잘못된 삭제도 복제본으로 거의 즉시 전파되기 때문이다.

## 쉽게 말하면
회의록을 동시에 복사해 두는 복사기가 있다고 하자. 원본에서 한 장을 지우면 복사본에서도 바로 지워진다. 복사기는 "한쪽이 불타도 다른 쪽에서 계속 일하기"에는 좋지만 "어제 상태로 되돌리기"에는 쓸 수 없다. 되돌리려면 어제 찍어 둔 사본(백업)이 따로 필요하다.

## 자세히
(출처: GitLab 블로그 "How we used delayed replication for disaster recovery with PostgreSQL", PostgreSQL 공식 문서 "Continuous Archiving and PITR"를 열어 확인, 2026-12-04. PostgreSQL 공식 페이지에는 "복제는 백업이 아니다"라는 문장이 없어 그 주장은 GitLab 글과 일반 원리에 근거한다.)
- **핵심(GitLab 글)**: 일반 복제는 실수를 되돌릴 수 없다. `DROP TABLE`은 "거의 즉시 모든 복제본에 복제"되므로 일반 복제본으로는 복구할 수 없다. 복제는 주로 **가용성과 부하 분산**을 위한 것이고, 실수 삭제·데이터센터 장애·조용한 손상 같은 사건은 **콜드 백업**이 대비한다.
- **시간 지연 복제본(delayed replica)**: WAL을 설정한 지연 시간이 지난 뒤에 적용하는 standby. GitLab은 8시간 지연(`recovery_min_apply_delay = '8h'`)을 썼다. 사고를 알아채면 지연 복제본의 WAL 재생을 멈춰 삭제가 적용되지 않게 한다. 단 이것도 백업의 완전한 대체는 아니라는 관점이 검색 결과에 있다.
- **GitLab 사례(글)**: `gitlab-ce` 프로젝트에서 사용자가 레이블을 삭제해 연결된 이슈·병합 요청 링크까지 사라졌다. 복구 목표 시점은 2018-10-12 09:25 UTC. 절차: ① 지연 복제본의 WAL 재생 일시 정지 ② 지연을 제거하고 `recovery_target_time`을 삭제 직전(작은 안전 여유)으로 ③ 재시작해 재생이 멈출 때까지 대기 ④ 삭제된 레이블과 연관을 내보내 운영에 가져오기 ⑤ 설정을 8시간 지연으로 되돌리기. **90분 안에** 복구를 마쳤고(재생 약 50분, 시간당 약 110GB WAL), 전체 베이스 백업을 아카이브에서 가져오는 약 5시간을 아꼈다.
- **PITR(공식 문서)**: 베이스 백업 + 연속 WAL 아카이빙으로 "베이스 백업 이후 임의 시점의 상태로" 복구할 수 있다. 필요: `wal_level`=`replica` 이상, `archive_mode = on`, `archive_command`; 백업은 `pg_basebackup`; 복구는 `restore_command`와 복구 목표(시각·이름 있는 복원 지점·트랜잭션 ID), `recovery.signal`. 한계: 끊김 없는 WAL이 필요하고 `pg_dump` 출력은 WAL 재생에 못 쓰며 클러스터 전체를 복원한다.
- **정리(제안)**: ① 복제는 가용성 ② 백업(+PITR)은 되돌리기 ③ 둘 다 두고 복원 연습을 한다([복원 훈련](#restore-drill)). AI가 데이터를 지우는 마이그레이션이나 에이전트 실수에 대비한 안전망은 복제가 아니라 백업이다.

## 그림으로 보기
```mermaid
flowchart TD
  P["주 DB: DELETE / DROP 실행"] --> R["복제본: 거의 즉시 동일 적용"]
  R --> X["복제본에서도 데이터 사라짐"]
  B["백업 + WAL 아카이브"] --> Y["삭제 직전 시점으로 복구"]
```
```mermaid
flowchart LR
  AV["복제: 가용성·부하 분산"] --- BK["백업·PITR: 과거 상태로 되돌리기"]
  DR["지연 복제본: 지연 시간 안에 사고를 잡으면 구제"] --- BK
```

## 예시
운영자가 실수로 `DELETE FROM labels`를 실행했다. 실시간 복제본에도 삭제가 전파되어 쓸모없다. 8시간 지연 복제본의 재생을 멈추고 삭제 직전 시각으로 복구해 필요한 행만 가져온다. 지연 복제본이 없다면 베이스 백업과 WAL 아카이브로 PITR을 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 복제 | 최신 상태를 따라가는 사본(가용성) |
| 백업 | 특정 시점의 사본(되돌리기) |
| 지연 복제본 | 일정 시간 뒤를 따라가는 복제본 |
| [복원 훈련](#restore-drill) | 백업이 실제로 복원되는지 점검 |

## 더 읽을거리
- [Delayed replication for disaster recovery with PostgreSQL (GitLab)](https://about.gitlab.com/blog/delayed-replication-for-disaster-recovery-with-postgresql/) — 복제의 한계, 지연 복제본 사례(열어서 확인).
- [Continuous Archiving and PITR (PostgreSQL Docs)](https://www.postgresql.org/docs/current/continuous-archiving.html) — 베이스 백업+WAL 복구(열어서 확인).
