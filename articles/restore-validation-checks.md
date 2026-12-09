# 복원 검증 항목

> 백업을 복원한 뒤 "복원이 끝났다"가 아니라 "복원된 데이터·서비스가 실제로 쓸 만하다"를 행 수, 체크섬, 핵심 질의, 헬스체크 등으로 확인하는 항목들.

## 쉽게 말하면
이삿짐을 새 집에 옮긴 뒤 상자 수를 세고(행 수), 봉인이 뜯기지 않았는지 보고(체크섬), 냉장고를 켜 보고 작동하는지 확인하는(핵심 질의) 것과 같다. 상자가 도착했다는 사실만으로 이사가 성공했다고 하지 않는다.

## 자세히
- **복원 완료와 복원 성공은 다르다**: AWS Backup 복원 테스트 문서(2026-12 열람)는 선택 사항으로 **복원 후 이벤트 기반 검증**을 제공한다. 복원 작업이 `COMPLETED` 상태가 되면 EventBridge 규칙이 검증 워크플로(Lambda 등)를 호출한다. 예: EC2 인스턴스라면 헬스체크 엔드포인트에 요청을 보낸다. 이벤트에는 복원 테스트 계획 ARN, 리소스 유형, 생성된 리소스 ARN, 복원 작업 ID가 있어 검증할 대상을 알 수 있다.
- **결과 기록**: 검증 워크플로가 `PutRestoreValidationResult`로 `SUCCESSFUL` 등의 상태와 메시지를 남기면 콘솔·API에서 보이고, **한 번 정해진 검증 상태는 바꿀 수 없다**. 검증을 하려면 정리(삭제)를 1~168시간 미루도록 보존 기간을 설정한다. 검증은 콘솔이 아니라 프로그램으로 한다.
- **검증 항목 예(일반 정리)**:
  | 층 | 점검 | 예 |
  |---|---|---|
  | 구조 | 테이블·스키마 존재, 마이그레이션 버전 | 필수 테이블 N개 |
  | 규모 | 행 수·크기가 기대 범위 | 원본 대비 ±0.1% |
  | 무결성 | 체크섬·해시 일치, 외래 키 | 파티션별 해시 |
  | 기능 | 핵심 질의가 응답 | 최근 주문 조회, 로그인 |
  | 최신성 | 최신 데이터 시각이 RPO 안인가 | `max(updated_at)` |
  | 성능 | 복원 소요 시간이 RTO 안인가 | 복원 시간 기록 |
- **AI 데이터에서**: 벡터 색인은 문서 수·차원, 샘플 질의의 검색 결과가 기준과 같은지, 모델 가중치는 파일 해시와 샘플 추론 출력이 같은지를 본다([AI 색인 스냅샷 복원](#ai-index-snapshot-restore)).
- **운영 요령**: 검증 스크립트를 코드로 관리하고 결과를 지표로 남긴다. 실패하면 경보하고 복원 실패 원인(권한, 암호화 키 등)을 기록한다. 테스트로 복원된 리소스는 비용을 막으려고 자동 삭제한다.
- **한계**: 자동 검증은 미리 생각한 항목만 확인한다. 정기적으로 사람이 시나리오 전체를 훈련한다([RTO·RPO](#rto-rpo)).

## 그림으로 보기
```mermaid
flowchart LR
A["복원 작업 COMPLETED"] --> B["EventBridge 규칙"]
B --> C["검증 워크플로 Lambda"]
C --> D{"행 수·체크섬·핵심 질의"}
D -->|"통과"| E["SUCCESSFUL 기록"]
D -->|"실패"| F["FAILED 기록·경보"]
E --> G["테스트 리소스 삭제"]
F --> G
```

## 예시
```python
# 검증 함수 개요(의사 코드)
def validate(db):
    assert count(db, "orders") >= expected_min
    assert checksum(db, "orders") == expected_checksum
    assert query_ok(db, "SELECT 1 FROM orders ORDER BY id DESC LIMIT 1")
    return "SUCCESSFUL"
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 복원 검증 | 복원 결과가 쓸 만한지 확인 |
| 복원 작업 완료 | 시스템이 끝났다고 표시 |
| [무작위 복구 지점 선택](#random-recovery-point-selection) | 어떤 백업을 시험할지 |
| 백업 성공 | 백업 파일이 만들어짐(복원 가능성과 별개) |

## 더 읽을거리
- [AWS Backup: Restore testing validation](https://docs.aws.amazon.com/aws-backup/latest/devguide/restore-testing-validation.html) — EventBridge, Lambda, PutRestoreValidationResult
- [AWS Backup: Restore testing](https://docs.aws.amazon.com/aws-backup/latest/devguide/restore-testing.html) — 정리·보존 기간
