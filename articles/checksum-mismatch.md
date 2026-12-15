# 체크섬 불일치

> **체크섬 불일치(checksum mismatch)**는 이미 DB에 적용된 마이그레이션 파일이 나중에 **내용이 바뀌었다**는 걸 도구가 발견해 멈추는 오류다. Flyway가 대표적이다.

## 쉽게 말하면
영수증에 도장 찍은 금액을 나중에 펜으로 고치면 회계 감사가 바로 알아채는 것과 같다. "이미 처리한 장부 내용을 몰래 바꾸지 말고, 고칠 게 있으면 새 영수증을 끊어라"는 안전장치다.

## 자세히
(Redgate의 Flyway validate·repair 설명, Baeldung 요약을 검색해 확인 — 공식 문서 직접 페이지는 일부 열리지 않음)
- Flyway는 적용한 마이그레이션 파일의 **체크섬**을 스키마 이력 표(`flyway_schema_history`)에 기록한다. 실행 전 `validate`가 파일 체크섬과 기록을 비교하고, 다르면 `Migration checksum mismatch`로 멈춘다.
- **원인**: 적용된 파일을 수정(공백·주석 포함), 줄바꿈 인코딩 차이, 병합 중 파일 변경 등. 그 밖에 낮은 버전 파일이 뒤늦게 추가되거나 적용된 파일이 삭제돼도 검증이 실패하지만 처리법이 다르다.
- **해결 두 가지** (Redgate 오류 코드 안내):
  1. **파일 변경을 되돌린다** — 실수로 고쳤다면 가장 안전.
  2. **`flyway repair`** — 스키마 이력의 체크섬을 현재 파일 값으로 갱신하고 실패한 마이그레이션 기록을 지운다. 마이그레이션은 실행하지 않는다.
- **repair의 한계**: 기록만 바꾼다. 파일 수정으로 달라진 DB 변경 자체는 반영되지 않으므로 파일과 실제 스키마가 어긋난 채로 남을 수 있다. 반복 실행(repeatable) 마이그레이션 체크섬도 함께 갱신된다는 지적이 있다(커뮤니티 글).
- **원칙**: 적용된 마이그레이션은 **불변**으로 두고, 정정은 **새 버전 파일**로 한다.
- Alembic에는 같은 체크섬 방식이 없고 리비전 ID 체인으로 관리한다(일반 지식).

## 그림으로 보기
```mermaid
flowchart TD
  A["V3__add_col.sql 적용됨 (체크섬 기록)"] --> B["파일 내용 수정"]
  B --> C["flyway migrate/validate"]
  C --> D["체크섬 비교: 불일치"]
  D --> E["오류로 중단"]
  E --> F["수정 되돌리기"]
  E --> G["flyway repair"]
  E --> H["새 V4 파일로 정정"]
```
```mermaid
flowchart LR
  F2["파일 체크섬"] --- CMP{"같은가?"}
  H2["이력 표 체크섬"] --- CMP
  CMP -->|"같음"| OK["계속 진행"]
  CMP -->|"다름"| ERR["Validate failed"]
```

## 예시
```bash
flyway validate   # 불일치 확인
flyway repair     # 이력 체크섬을 현재 파일에 맞춤 (스키마는 안 바뀜)
```
- AI 코딩 도구가 "오타를 고치겠다"며 이미 배포된 `V3__...sql`을 고쳤다면 repair 전에 git diff로 되돌릴 수 있는지 먼저 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 체크섬 불일치 | 적용된 파일의 **내용**이 바뀜 |
| 버전 순서 위반 | 낮은 버전이 뒤늦게 추가됨 |
| `repair` | 기록 정정, 스키마 변경 없음 |
| [마이그레이션 장부](#schema-migrations-table) | 체크섬이 저장되는 곳 |
| [앞으로 고치기 vs 되돌리기](#roll-forward-vs-rollback) | 정정 전략 |

## 더 읽을거리
- [Flyway's Repair Command Explained Simply (Redgate)](https://www.red-gate.com/hub/product-learning/flyway/flyways-repair-command-explained-simply) — repair 동작.
- [Flyway's Validate Command Explained Simply (Redgate)](https://www.red-gate.com/hub/product-learning/flyway/flyways-validate-command-explained-simply/) — 검증 항목.
- [Baeldung: Flyway repair](https://www.baeldung.com/spring-boot-flyway-repair) — 오류 사례.
