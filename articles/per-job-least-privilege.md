# 잡별 최소 권한

> CI 워크플로를 만들 때 **기본 권한은 읽기 전용으로 두고, 쓰기나 배포 권한은 그것이 꼭 필요한 잡에만** 따로 주는 설계. 한 잡이 뚫려도 다른 잡의 권한까지 얻지 못하게 한다.

## 쉽게 말하면
건물 청소원, 택배 기사, 경리 담당이 모두 같은 마스터키를 쓰면 한 명이 키를 잃어버렸을 때 전체가 위험하다. 청소원에게는 복도 키, 경리에게는 금고실 키를 각각 주는 것이 잡별 최소 권한이다.

## 자세히
(GitHub Docs "Secure use reference/Security hardening for GitHub Actions"와 워크플로 문법 `permissions` 절을 직접 읽었다. "빌드는 읽기, 배포만 쓰기"의 구성 예는 이 문서의 제안이다.)
- **원칙(GitHub 문서)**: 기본 `GITHUB_TOKEN` 권한을 저장소 내용 **읽기 전용**으로 두고, 필요한 잡에서만 올린다. 토큰 권한을 줄이면 노출됐을 때의 피해도 줄어든다.
- **왜 잡을 나누나**: 문서는 한 워크플로의 잡들이 공유 파일, 환경 변수, Docker 소켓을 통해 **서로 영향을 주고 침해할 수 있다**고 경고한다. 그러니 잡마다 권한을 나눠 두면 침해된 잡이 닿는 범위가 좁아진다.
- **구성 방법**: 최상위에 `permissions: contents: read`. 배포 잡에만 `jobs.deploy.permissions`로 필요한 쓰기 권한을 더한다. 잡 수준에서 지정하면 그 잡의 나열되지 않은 권한은 none이 된다([GITHUB_TOKEN permissions](#github-token-permissions)).
- **함께 쓰는 보호(GitHub 문서)**
  - 서드파티 액션은 **전체 길이 커밋 SHA로 고정**(태그는 옮겨질 수 있다). 포크가 아닌 원 저장소의 SHA인지 확인한다.
  - **환경(Environment)에 필수 검토자**를 두면 승인 전에는 잡이 그 환경 시크릿에 접근하지 못한다(자체 호스팅 러너는 격리가 약함).
  - 장기 자격 증명 대신 **OIDC**로 단기·범위 한정 토큰을 받는다.
  - 시크릿은 JSON 덩어리로 저장하지 말고 값마다 따로(마스킹이 정확 일치 기반), 로그에 비밀이 보이면 로그를 지우고 교체한다.
- **함정**: 워크플로 최상위에 `write-all`을 두면 모든 잡이 쓰기 권한을 가진다. PR에서 실행되는 잡(특히 `pull_request_target`)에는 비밀이나 쓰기 권한을 주지 않는다.

## 그림으로 보기
```mermaid
flowchart LR
  T["최상위 permissions<br/>contents: read"] --> B["build 잡<br/>읽기만"]
  T --> L["lint 잡<br/>읽기만"]
  T --> D["deploy 잡<br/>+ id-token: write"]
  D --> E["환경 승인 후에만<br/>배포 비밀 사용"]
```
```yaml
permissions:
  contents: read
jobs:
  build:
    runs-on: ubuntu-latest
    steps: [{ uses: actions/checkout@<전체 SHA> }]
  deploy:
    needs: build
    environment: production
    permissions:
      contents: read
      id-token: write
```

## 예시
- 오픈소스 CI: 풀 리퀘스트 테스트 잡은 읽기 전용, 릴리스 잡만 `contents: write`와 태그 보호 환경을 사용한다.
- 교육 활용: 워크플로 YAML 하나를 주고 잡마다 필요한 권한을 표로 정리한 뒤 최소 권한 버전으로 다시 쓰기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 잡별 최소 권한 | 잡마다 필요한 권한만 부여 |
| 워크플로 전체 권한 | 한 번에 모든 잡에 적용. 단순하지만 넓음 |
| [GITHUB_TOKEN permissions](#github-token-permissions) | 권한 키의 문법과 규칙 |
| [접근·관리·감사 권한 분리](#secret-iam-separation) | 같은 발상을 시크릿 저장소에 적용 |

## 더 읽을거리
- [Security hardening for GitHub Actions](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions) — 읽기 전용 기본, SHA 고정, 환경 검토자, OIDC(직접 읽음).
- [Workflow syntax — permissions](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#permissions) — 잡 수준 권한과 계산 순서(직접 읽음, 앞부분만).
