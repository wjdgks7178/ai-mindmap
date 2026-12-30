# allowed_bots

> `claude-code-action`의 안전장치: **봇이 일으킨 이벤트는 기본적으로 거부**하고, `allowed_bots` 목록에 올린 봇만 허용한다. 봇이 AI를 부르고 AI의 결과가 다시 봇을 깨우는 무한 루프와 비용 폭주를 막는다.

## 쉽게 말하면
두 대의 자동 응답기가 서로에게 "접수했습니다"를 영원히 보내는 상황을 상상해 보자. 문 앞에서 "사람이 아니면 들어오지 마세요"라고 막고, 허락한 로봇만 이름표로 통과시키는 것이 이 검사다.

## 자세히
(Claude Code 공식 문서 "Claude Code GitHub Actions"의 "Who can trigger runs" 절을 직접 읽었다.)
- **두 가지 검사(문서)**: 액션은 Claude를 시작하기 전에 트리거한 행위자(actor)를 두 번 검사하고, 하나라도 거부하면 실행이 실패한다.
  1. **쓰기 권한**: 이슈·PR 이벤트에서는 트리거한 사용자가 저장소 쓰기 권한이 있어야 한다. 권한 없는 사용자를 허용하려면 `allowed_non_write_users`를 설정하고 직접 만든 `github_token`을 넘긴다. 사용자가 쓰지 않는 이벤트(예: `schedule`)는 이 검사를 건너뛴다.
  2. **사람 행위자**: 모든 이벤트에서 **봇 행위자는 `allowed_bots`에 올리지 않으면 거부**한다. 봇이 Claude를 루프로 부르는 것을 막기 위해서다.
- **예약 실행에도 적용**: GitHub는 예약 실행의 행위자를 저장소 사용자, 보통 **cron 일정을 마지막으로 수정한 사용자**로 둔다. 그 사용자가 봇이라면 `allowed_bots`에 넣어야 한다.
- **언제 쓰나**: 의존성 업데이트 봇(Dependabot 등)의 PR을 AI가 리뷰하게 하고 싶을 때, 또는 자동화 계정이 일정을 수정하는 경우.
- **주의(해석)**: 허용할 봇은 이름을 하나씩 명시하고 `*` 같은 광범위 허용은 피한다. 봇이 Claude의 코멘트에 반응해 다시 이벤트를 일으키지 않는지 점검한다. 동시 실행 제한과 `--max-turns`를 같이 둔다([AI 리뷰 비용 관리](#ai-review-cost-control)).

## 그림으로 보기
```mermaid
flowchart TD
  E["이벤트 발생"] --> A{"행위자가 봇인가"}
  A -- 아니오 --> W{"쓰기 권한 있나"}
  A -- 예 --> L{"allowed_bots에 있나"}
  L -- 아니오 --> X["실행 거부"]
  L -- 예 --> W
  W -- 아니오 --> X
  W -- 예 --> R["Claude 실행"]
```
```mermaid
flowchart LR
  B1["봇 A가 PR 생성"] --> C["Claude 리뷰 코멘트"]
  C --> B2["봇 B가 코멘트에 반응"]
  B2 --> C
  G["allowed_bots 검사"] -. 루프 차단 .-> C
```

## 예시
```yaml
- uses: anthropics/claude-code-action@v1
  with:
    anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
    allowed_bots: "dependabot[bot]"
```
- 입력 이름과 값 형식은 공식 입력 참조에서 확인한다(이 글에서는 형식을 직접 검증하지 않음).
- 교육 활용: 자동화끼리 연결할 때의 "무한 루프" 위험을 시나리오로 토론한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `allowed_bots` | 허용할 봇 행위자 목록 |
| `allowed_non_write_users` | 쓰기 권한 없는 사람 허용 |
| [claude-code-action](#claude-code-action) | 이 검사를 가진 액션 |
| 동시 실행 제한 | 루프가 나도 비용 상한을 거는 2차 방어 |

## 더 읽을거리
- [Claude Code GitHub Actions — Who can trigger runs](https://code.claude.com/docs/en/github-actions) — 쓰기 권한과 봇 검사(직접 읽음).
