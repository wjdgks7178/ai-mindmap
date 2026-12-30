# 폐기 먼저, 재작성은 나중

> 비밀값(키·토큰·비밀번호)이 저장소에 올라갔다면 **이력을 지우기 전에 먼저 그 값을 폐기·재발급**한다. 폐기하면 값이 쓸모없어지므로 대개 이력을 다시 쓸 필요도 없다.

## 쉽게 말하면
집 열쇠 복사본을 길에 흘렸을 때 흘린 자리를 청소하는 것보다 **자물쇠를 바꾸는 것이 먼저**다. 자물쇠를 바꾸면 주운 사람이 있어도 소용이 없다. 청소는 그다음에 해도 된다.

## 자세히
(GitHub 공식 문서 "Removing sensitive data from a repository"와 "Remediating a leaked secret"을 직접 읽었다. 단계 번호와 위험도 판단 방식은 문서 요약이며 조직 사정에 맞게 고친다.)
- **이유**: 코드에서 값을 지우거나 새 커밋을 올리거나 저장소를 지웠다 다시 만들어도 **비밀은 폐기되기 전까지 유효**하다. 이미 복사됐을 수 있기 때문이다. 문서는 유출된 비밀을 "즉시 침해된 것"으로 다루라고 한다.
- **권장 순서(Remediating a leaked secret)**
  1. 위험 평가 — 아직 유효한가, 공개 저장소인가, 운영 자격 증명인가.
  2. **폐기·교체** — 제공자 쪽에서 폐기. 서비스가 의존하면 새 값을 만들어 앱을 옮긴 뒤 옛 값을 폐기해 중단을 줄일 수 있다.
  3. 관계자 알림 — 비밀 소유자, 저장소 관리자, 보안 담당.
  4. 영향받는 서비스 찾아 갱신·시험 — 배포 키, 시크릿, 변수, 연동.
  5. **무단 사용 확인** — GitHub 감사 로그와 제공자 로그(AWS CloudTrail 등).
  6. 저장소 정리 — 가능하면 이력에서 제거하되 재작성의 혼란과 규정 의무를 저울질한다.
  7. 경보를 "Revoked"로 닫고 기록 — 시크릿 스캐닝 경보.
  8. 재발 방지 — push protection, 환경 변수·시크릿 저장소, 정기 교체, 교육.
- **재작성이 필요한 경우**: 폐기할 수 없는 데이터(개인정보, 지식 재산)일 때. 재작성은 force push가 필요하고 커밋 해시와 서명이 바뀌는 파괴적 작업이라 의도적으로 결정해야 한다([깃 이력 재작성](#git-history-rewrite)).
- **함정**: 재작성을 먼저 하느라 폐기를 미루면 그동안 키가 살아 있다. 로그 확인을 건너뛰면 이미 쓰인 흔적을 못 찾는다.

## 그림으로 보기
```mermaid
flowchart TD
  A["비밀 유출 발견"] --> B["폐기·재발급"]
  B --> C["서비스 갱신·시험"]
  C --> D["사용 흔적 로그 확인"]
  D --> E{"폐기 불가 데이터?"}
  E -- 예 --> F["이력 재작성"]
  E -- 아니오 --> G["경보 Revoked로 닫고 기록"]
```
```mermaid
sequenceDiagram
  participant D as 개발자
  participant P as 제공자
  participant R as 저장소
  D->>P: 키 폐기·신규 발급
  D->>R: 신규 키는 시크릿 저장소에 등록
  D->>P: 감사 로그 확인
  D->>R: 필요하면 이력 재작성
```

## 예시
- 실수로 올린 클라우드 액세스 키: 5분 안에 콘솔에서 키를 비활성화하고 새 키를 환경 변수로 주입한 뒤, 로그에서 모르는 호출이 있었는지 본다.
- 고객 명단 CSV를 올린 경우: 폐기할 수 없으므로 이력 재작성과 지원팀 요청까지 고려한다.
- 교육 활용: 수강생이 "키를 흘렸을 때 5단계 체크리스트"를 만들어 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 폐기·재발급 | 값을 무효로 만듦. 유출 대응의 핵심 |
| [깃 이력 재작성](#git-history-rewrite) | 과거 커밋에서 데이터를 지움. 값이 폐기되지는 않음 |
| 새 커밋으로 삭제 | 이력에 그대로 남음 |
| [시크릿 매니저](#secrets-manager) | 값을 코드 밖에서 보관·교체 |

## 더 읽을거리
- [Removing sensitive data from a repository — GitHub Docs](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) — 먼저 폐기하라는 원칙과 재작성 절차(직접 읽음).
- [Remediating a leaked secret — GitHub Docs](https://docs.github.com/en/code-security/secret-scanning/working-with-secret-scanning-and-push-protection/remediating-a-leaked-secret) — 8단계 대응 순서(직접 읽음).
