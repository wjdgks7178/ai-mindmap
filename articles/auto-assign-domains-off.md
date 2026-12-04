# 운영 도메인 자동 연결 해제

> Vercel에서 롤백(Instant Rollback)을 하면 프로덕션 도메인의 자동 연결(auto-assignment)이 꺼져, 이후 프로덕션 브랜치에 새로 푸시해도 롤백된 배포가 교체되지 않는다. 롤백 상태를 풀려면 다른 배포를 승격(promote)해야 한다.

## 쉽게 말하면
화재 후 비상 대피로를 열어 두면 새 공사 자재가 들어오지 못하게 입구를 잠가 두는 것과 같다. 사고 원인을 해결하기 전에 새 변경이 또 나가 상황을 악화시키지 않게 하는 안전 장치다. 다만 잠금을 풀어야 정상 배포가 재개된다.

## 자세히
(출처: Vercel 공식 문서 "Performing an Instant Rollback on a Deployment"(최종 갱신 표기 2026-07-07)를 열어 확인, 2026-12-04.)
- **Instant Rollback**: 이전 프로덕션 배포로 즉시 되돌린다. Vercel은 도메인을 선택한 배포로 다시 가리키게 한다(문서: "롤백은 즉시 일어난다"). 롤백된 배포는 이전 배포의 복원본으로 취급된다.
- **자동 연결 해제**: 롤백 후 Vercel은 프로덕션 도메인의 **자동 할당을 끈다**. 그래서 프로덕션 브랜치로의 새 푸시가 롤백된 배포를 대체하지 않는다.
- **롤백 되돌리기(Undo a rollback)**: 롤백 상태에서는 프로덕션 배포 타일에 **Manage** 버튼이 나타난다. 승격할 배포를 골라 Confirm하면 해당 배포가 프로덕션이 되고 자동 할당이 다시 켜진다. CLI는 `vercel promote [deployment-id or url]` — 같은 효과.
- **환경 변수는 안 바뀐다**: 롤백은 이전 **빌드**로 돌아가므로 그 사이 프로젝트 설정에서 환경 변수를 바꿔도 반영되지 않는다. 롤백된 배포의 설정이 낡을 수 있다.
- **그 밖의 주의(문서)**: 크론 작업 정의는 대상 배포의 것으로 복원되지만 "Disable Cron Jobs" 설정은 유지된다. 커스텀 alias는 이전 프로덕션 배포에 있었던 경우에만 포함된다. 프로젝트당 한 번에 하나의 롤백/승격만 진행(진행 중 새 롤백은 409). 외부 API·DB·CMS의 동작이 바뀌었을 수 있다는 확인 안내가 뜬다.
- **자격**: Pro·Enterprise는 프로덕션 도메인에 연결됐던 모든 배포로, Hobby는 직전 배포로 롤백 가능. 프리뷰처럼 한 번도 프로덕션에 연결된 적 없는 배포는 대상이 아니다.
- **운영 팁(제안)**: 롤백 직후 "자동 할당이 꺼진 상태"임을 팀에 공지하고, 수정본을 승격한 뒤 상태를 확인한다([장애 복구 순서](#incident-recovery-order)).

## 그림으로 보기
```mermaid
flowchart TD
  A["프로덕션 배포 v5 장애"] --> R["Instant Rollback → v4"]
  R --> O["자동 할당 OFF"]
  O --> P["main 푸시 v6 → 프로덕션 교체 안 됨"]
  P --> U["수정본을 promote → 자동 할당 ON"]
```
```mermaid
flowchart LR
  S1["정상 상태: 푸시 = 배포"] --> S2["롤백 상태: 푸시는 프리뷰처럼 대기"] --> S3["promote로 정상 복귀"]
```

## 예시
```bash
vercel promote https://my-app-abc123.vercel.app   # 수정본을 승격해 롤백 상태 해제
```
대시보드에서는 프로덕션 타일의 Manage → 배포 선택 → Confirm.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 자동 할당 해제 | 롤백 뒤 새 푸시가 자동으로 안 나가게 함 |
| [배포 승격(promote)](#promote-deployment) | 롤백 상태를 해제하는 동작 |
| [git revert와 롤백 차이](#git-revert-vs-rollback) | 코드 이력 vs 서비스 상태 |
| [DB 마이그레이션과 롤백 호환](#db-migration-rollback-compat) | 롤백으로 안 돌아오는 부분 |

## 더 읽을거리
- [Instant Rollback (Vercel Docs)](https://vercel.com/docs/instant-rollback) — 롤백, 자동 할당 해제, 되돌리기(열어서 확인).
