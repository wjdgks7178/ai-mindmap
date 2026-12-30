# AI 리뷰 비용 관리

> PR마다 AI가 코드를 리뷰하면 **GitHub Actions 분과 AI 토큰**이 계속 든다. `--max-turns`, 워크플로 타임아웃, 동시 실행 제한, 간결한 `CLAUDE.md`, 구체적 요청으로 한 번 실행에 쓰는 양과 동시에 도는 횟수를 제한한다.

## 쉽게 말하면
택시를 무제한으로 부를 수 있는 법인 카드를 팀에 주면 어느 달에 청구서가 폭탄이 된다. 한 번에 갈 수 있는 거리(턴 수), 한 번 이용 시간(타임아웃), 동시에 부를 수 있는 대수(동시성)에 상한을 둔다.

## 자세히
(Claude Code 공식 문서의 "Manage costs"와 "Pass CLI arguments" 절, GitHub Docs의 동시성 개념은 문서에서 이름만 언급되어 세부는 확인하지 않았다.)
- **비용 두 종류(문서)**: ① GitHub 호스트 러너가 쓰는 **Actions 분** ② 상호작용마다 프롬프트·응답 길이, 작업 복잡도, 코드 규모에 따라 드는 **API 토큰**. OAuth(구독) 토큰으로 인증하면 API 과금이 아닌 구독 사용량을 쓴다.
- **줄이는 방법(문서)**
  - 구체적인 `@claude` 요청 — 필요한 턴 수가 줄어든다.
  - 이슈 템플릿으로 맥락을 미리 제공.
  - `CLAUDE.md`를 간결하게 — 매 실행마다 읽는다.
  - `claude_args`에 `--max-turns`(예: `--max-turns 5`)로 반복 횟수 제한.
  - 워크플로 수준 **타임아웃**으로 폭주 방지.
  - GitHub **동시성 제어**로 병렬 실행 제한.
- **모델 선택**: `--model`로 모델을 고른다. 지정하지 않으면 계정 유형과 액션이 설치한 버전의 기본 모델이며 최신이 아닐 수 있다. 비용과 품질을 맞춘다.
- **리뷰가 건너뛰는 PR**: 초안, 닫힘, 사소한 PR, 이미 코멘트가 있는 PR은 건너뛰어 불필요한 호출을 막는다([인라인 리뷰 코멘트](#review-comment-inline)).
- **감시(문서)**: 조직 단위 분석 대시보드와 사용량 모니터링 문서가 있다.
- **설계 팁(해석)**: PR당 상한 비용을 정해 `max-turns`로 환산해 보고, 실행 기록에서 평균·최댓값을 본다. 봇 루프를 막는 [allowed_bots](#allowed-bots)와 함께 쓴다.

## 그림으로 보기
```mermaid
flowchart LR
  PR["PR 이벤트"] --> G{"건너뛸 PR?"}
  G -- 예 --> S["실행 안 함"]
  G -- 아니오 --> R["리뷰 실행<br/>max-turns·타임아웃"]
  R --> C["동시성 제어로 병렬 제한"]
```
```mermaid
flowchart TD
  COST["비용"] --> A["Actions 분"]
  COST --> T["API 토큰"]
  T --> T1["요청 구체화"]
  T --> T2["CLAUDE.md 간결"]
  T --> T3["max-turns"]
```

## 예시
```yaml
concurrency:
  group: claude-review-${{ github.ref }}
  cancel-in-progress: true
jobs:
  review:
    timeout-minutes: 15
    steps:
      - uses: anthropics/claude-code-action@v1
        with:
          claude_args: "--max-turns 5"
```
- 한 PR에 커밋을 연달아 푸시해도 이전 리뷰를 취소하고 마지막 것만 돌린다(동시성 그룹 + cancel-in-progress, 일반적 GitHub 기능).
- 교육 활용: 월 PR 수 × PR당 평균 토큰으로 간단한 예산표를 만들어 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `--max-turns` | 한 번 실행에서 대화 반복 상한 |
| 타임아웃 | 시간 상한 |
| 동시성 | 병렬로 도는 실행 수·중복 취소 |
| [claude-code-action](#claude-code-action) | 비용이 드는 액션 |

## 더 읽을거리
- [Claude Code GitHub Actions — Manage costs](https://code.claude.com/docs/en/github-actions) — 비용 구성과 절감 방법(직접 읽음).
