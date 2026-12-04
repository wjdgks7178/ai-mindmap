# 범위 제한 자격 증명

> 에이전트에게 계정의 전체 열쇠를 주지 않고, 그 작업에 필요한 최소 범위(저장소·권한)와 짧은 수명(분~시간)만 가진 임시 토큰을 발급해 쓰게 하는 방식.

## 쉽게 말하면
호텔 마스터키 대신 "507호만, 오늘 밤만" 열리는 카드키를 주는 것이다. 카드키를 잃어버리거나 누가 훔쳐도 피해는 507호 하룻밤으로 끝난다. 에이전트는 속거나 오작동할 수 있으므로 키를 작게 만들어 건넨다.

## 자세히
(출처: GitHub Docs 설치 액세스 토큰, AWS STS AssumeRole API 문서를 열어 확인, 2026-12-04.)
- **GitHub 앱 설치 토큰**: 발급 후 **1시간**이면 만료. 발급 요청 본문에 `repositories`(이름, 최대 500개)나 `repository_ids`로 저장소를, `permissions`로 권한을 좁힐 수 있다. 생략하면 설치에 부여된 전체 범위가 된다. 규칙: 좁히기만 가능하고 앱·설치가 가진 권한 이상으로 넓힐 수 없다.
- **AWS STS `AssumeRole`**: 임시 자격 증명(액세스 키 ID·비밀 키·세션 토큰)을 발급한다. `DurationSeconds`는 900초(15분)부터 역할의 최대 세션 시간(1~12시간)까지, 기본 3600초. **세션 정책**(인라인 JSON 또는 관리형 정책 ARN 최대 10개, 합계 2,048자 이하)을 전달하면 결과 권한은 **역할 정책과 세션 정책의 교집합**이라 권한을 늘릴 수 없고 줄이기만 한다. 역할 체이닝은 최대 1시간.
- **설계 원칙**: ① 작업 단위로 발급 ② 최소 권한 ③ 짧은 수명 ④ 가능하면 샌드박스 밖 프록시가 실제 토큰을 붙임([깃 자격 증명 프록시](#git-credential-proxy)) ⑤ 발급·사용 기록을 남김.
- **효과(논리적 귀결)**: [데이터 유출](#data-exfiltration)이나 프롬프트 인젝션이 성공해도 토큰의 범위와 수명이 피해 상한이 된다.
- **한계(내 의견)**: 범위 안에서의 악용은 막지 못한다. 쓰기 권한이 있는 저장소에는 여전히 위험한 푸시가 가능하다.

## 그림으로 보기
```mermaid
flowchart TD
  O["작업 시작"] --> I["발급자: 저장소 A·읽기만·1시간"]
  I --> T["임시 토큰"]
  T --> A["에이전트가 사용"]
  A --> X["1시간 뒤 만료"]
```
```mermaid
flowchart LR
  R["역할/앱 권한: 넓음"] --> N["교집합"]
  S["세션 정책/요청 범위: 좁음"] --> N
  N --> E["실효 권한 = 좁은 쪽"]
```

## 예시
GitHub 앱 토큰 발급 요청 본문 예: `{"repositories":["ai-mindmap"],"permissions":{"contents":"write"}}` — 해당 저장소 하나에 contents 쓰기만 가진 1시간짜리 토큰. 에이전트 세션이 끝나면 회수 없이 자동 만료된다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 범위 제한 자격 증명 | 권한·수명을 작업에 맞게 축소 |
| [일회용 실행 환경](#ephemeral-environments) | 환경 자체를 버림 |
| [깃 자격 증명 프록시](#git-credential-proxy) | 토큰을 샌드박스 밖에 보관 |
| [데이터 유출](#data-exfiltration) | 토큰이 줄이는 피해 유형 |

## 더 읽을거리
- [GitHub: 설치 액세스 토큰 생성](https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/generating-an-installation-access-token-for-a-github-app) — 1시간 만료, 저장소·권한 축소(열어서 확인).
- [AWS STS AssumeRole](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html) — 세션 정책 교집합, 지속 시간(열어서 확인).
