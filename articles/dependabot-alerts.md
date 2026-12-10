# Dependabot 알림

> GitHub이 **의존성 그래프와 GitHub 보안 권고 데이터베이스**를 대조해 취약한 의존성이 있으면 보내는 알림. 기본 브랜치를 스캔한다.

## 쉽게 말하면
설치한 부품 중 리콜 대상이 있는지 제조사 리콜 목록과 계속 대조해 알려 주는 서비스다.

## 자세히
(GitHub 문서 직접 확인.)
- **발생 조건**: GitHub Advisory Database에 새 취약점이 추가되거나 **의존성 그래프가 바뀔 때**(커밋으로 패키지·버전 변경).
- 기본 브랜치를 스캔하며 **GitHub가 검토한 권고**만 알림을 낸다. 새 취약점이 나타나기까지 시간이 걸릴 수 있다.
- 알림에는 취약점 상세, 심각도, 가능하면 **수정 버전**이 담긴다.
- **자동 분류 규칙**으로 위험이 낮은 알림을 자동 해제할 수 있고, 규칙은 **알림 통지 전에** 적용된다.
- 우선순위 입력: 심각도, [EPSS](#epss-score), 도달 가능성, 의존성 범위(운영/개발), 관계(직접/전이).

## 그림으로 보기
```mermaid
flowchart LR
  G["의존성 그래프"] --> M["권고 DB 대조"]
  M --> A["Dependabot 알림"]
  A --> T["자동 분류 규칙"]
```

## 예시
알림이 많다면 개발 전용 의존성의 낮은 심각도는 자동 해제 규칙으로 정리.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Dependabot 알림 | 취약점 감지 |
| Dependabot 보안 업데이트 | 수정 PR 자동 생성(별개 기능) |

## 더 읽을거리
- [GitHub Docs: About Dependabot alerts](https://docs.github.com/en/code-security/dependabot/dependabot-alerts/about-dependabot-alerts) — 직접 읽음.
