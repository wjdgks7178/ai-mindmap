# 작은 PR 자동 병합 기준

> **작은 PR 자동 병합**은 에이전트가 올린 **작고 위험이 낮은 변경**은 사람 리뷰를 기다리지 않고 **필수 검사가 통과하면 자동으로 병합**하는 운영 방식이다. 무엇을 "자동 병합 가능"으로 볼지 기준을 미리 정해야 한다.

## 쉽게 말하면
마트 셀프 계산대와 같다. 몇 개 안 되는 간단한 물건(작은 변경)은 기계가 바코드를 확인(자동 검사)하고 바로 계산한다. 큰 짐이나 주류(위험한 변경)는 직원 확인(사람 리뷰)이 필요하다.

## 자세히
(Google Engineering Practices "Small CLs", GitHub Docs "Automatically merging a pull request", OpenAI "Harness engineering" 확인)
- **OpenAI 글의 맥락**: 사람이 매주 금요일 근무의 약 20%를 AI 슬롭 정리에 쓰던 방식이 확장되지 않아, 백그라운드 에이전트가 위반을 스캔하고 **목표가 분명한 작은 리팩터링 PR**을 연다. 대부분은 **1분 안에 검토**하거나 **자동 병합**할 수 있다고 한다. 기술 부채를 작게 지속적으로 갚는 "가비지 컬렉션"이다. → [기술 부채 가비지 컬렉션](#tech-debt-gc)
- **작은 변경이 유리한 이유**(Google): 리뷰가 빠르고 더 꼼꼼하며, 버그가 적고, 방향이 틀렸을 때 낭비가 적고, 병합·롤백이 쉽다. **작다 = 한 가지를 하는 독립적 변경**(관련 테스트 포함, 시스템이 계속 동작). 크기 감각: 약 100줄은 보통 적당, 약 1,000줄은 대개 너무 큼, 파일 수도 중요. **리팩터링은 기능·버그 수정과 분리**.
- **GitHub 자동 병합 기능**: 필수 리뷰와 상태 검사가 모두 통과하면 PR을 자동 병합. 저장소 설정에서 허용하고, **기본 브랜치에 리뷰 또는 상태 검사를 요구하는 보호 규칙**이 있어야 하며 쓰기 권한이 필요하다. 쓰기 권한 없는 사람이 푸시하거나 base 브랜치가 바뀌면 자동 해제.
- **자동 병합 기준 예시**(제안, 팀이 정함)
  1. 변경 줄 수·파일 수 상한(예: 100줄 이하, 5파일 이하).
  2. 변경 종류 허용 목록(문서 링크 수정, 린트 자동 수정, 이름 규칙, 의존성 패치 업데이트).
  3. 필수 CI 통과(테스트·린트·구조 테스트).
  4. **금지 영역**: 인증·결제·마이그레이션·보안 설정 등.
  5. 사고 시 즉시 되돌릴 수 있는 롤백 절차.
- **주의**: 자동 병합은 검증 장치(테스트·린트)가 신뢰할 만할 때만 안전하다. [에이전트의 시험 맞춤 코딩](#agent-test-gaming)이 있으면 통과가 곧 안전이 아니다.

## 그림으로 보기
```mermaid
flowchart TD
  PR["에이전트가 PR 생성"] --> C{"작음·허용 종류·금지 영역 아님?"}
  C -->|"예"| CI["필수 검사 실행"]
  CI -->|"통과"| AM["자동 병합"]
  CI -->|"실패"| FX["에이전트가 수정"]
  C -->|"아니오"| HR["사람 리뷰"]
```
```mermaid
flowchart LR
  S["작은 변경"] --> A["빠른 리뷰"]
  S --> B["쉬운 롤백"]
  S --> D["적은 충돌"]
```

## 예시
```text
자동 병합 정책 v1
- 허용: docs 링크 수정, 린트 --fix, 이름 규칙 정리, 패치 버전 의존성
- 상한: 100줄·5파일
- 금지: auth/, payments/, migrations/
- 조건: CI 전부 통과 + 라벨 automerge-ok
```
- GitHub에서 PR 화면의 **Enable auto-merge**를 누르거나 자동화로 라벨 기반 설정.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 자동 병합 | 조건 충족 시 사람 개입 없이 병합 |
| 사람 승인 병합 | 승인 후 수동 병합 |
| 머지 큐 | 병합 순서·충돌을 관리(자동 병합과 별개 기능) |
| [기술 부채 가비지 컬렉션](#tech-debt-gc) | 이 방식이 쓰이는 맥락 |

## 더 읽을거리
- [Small CLs (Google Engineering Practices)](https://google.github.io/eng-practices/review/developer/small-cls.html) — 작은 변경의 이점과 크기 감각.
- [Automatically merging a pull request (GitHub Docs)](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/automatically-merging-a-pull-request) — 기능 조건.
- [Harness engineering (OpenAI)](https://openai.com/index/harness-engineering/) — 작은 PR을 자동 병합하는 가비지 컬렉션.
