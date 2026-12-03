# 사람만 실행 옵션 (disable-model-invocation)

> Claude Code 스킬·명령의 frontmatter에 `disable-model-invocation: true`를 적으면 **모델이 스스로 이 스킬을 호출하지 못하고, 사람이 `/이름`으로 직접 칠 때만** 실행된다. 배포·커밋처럼 부작용이 있는 작업의 안전장치다.

## 쉽게 말하면
회사 금고의 "직접 열쇠를 돌려야 열리는 칸"이다. 비서(모델)가 서류함은 마음대로 뒤져도, 송금 버튼은 사장(사람)이 직접 눌러야 한다. 비서가 "필요해 보여서" 대신 누르는 사고를 막는다.

## 자세히
(출처: Claude Code 공식 문서 Skills 페이지, 2026-12-03 확인. 버전에 따라 달라질 수 있다.)
- **`disable-model-invocation: true`**: Claude가 자동으로 스킬을 로드·실행하지 못한다. 기본값은 `false`. 사용자가 메시지에 `/deploy`처럼 명령을 직접 쓰지 않았는데 Claude가 호출하려 하면 Claude Code가 호출을 막는다.
- **설명이 컨텍스트에서도 빠진다**: 보통 스킬은 description이 항상 컨텍스트에 올라가고 본문은 호출 때 로드된다. 이 옵션을 켜면 description조차 올라가지 않아 → 모델은 그 스킬이 있다는 것도 모른다. 부수 효과로 **컨텍스트 토큰도 아낀다**.
- **반대 옵션 `user-invocable: false`**: `/` 메뉴에서 숨기고 Claude만 쓰게 한다(배경 지식용). 단, 이건 Claude의 호출을 막지 않는다 — 막으려면 위 옵션을 쓴다.
- **세 가지 조합**
  | frontmatter | 사람 | Claude | 컨텍스트 |
  |---|---|---|---|
  | 기본 | O | O | description 상주 |
  | `disable-model-invocation: true` | O | 스스로는 X | description 없음 |
  | `user-invocable: false` | X | O | description 상주 |
- **함께 쓰는 필드**: `allowed-tools`(그 턴 동안 허락 없이 쓸 도구, 예 `Bash(git commit *)`), `context: fork`(서브에이전트에서 실행). `allowed-tools`는 도구 사용을 제한하는 게 아니라 **승인 프롬프트를 생략**해 주는 것이다.
- **언제 쓰나**: 배포, 커밋·푸시, 메일 발송, 데이터 삭제, 비용이 드는 API 호출 등 "타이밍을 사람이 정해야 하는" 작업.

## 그림으로 보기
```mermaid
flowchart TD
  Q["스킬 호출 시도"] --> W{"누가 호출?"}
  W -->|"사람이 /deploy 입력"| OK["실행"]
  W -->|"Claude가 스스로"| F{"disable-model-invocation?"}
  F -->|"false 기본"| OK
  F -->|"true"| BL["차단"]
```
```mermaid
flowchart LR
  A["기본 스킬"] --> A1["description 컨텍스트 상주"]
  B["disable-model-invocation"] --> B1["description 없음<br/>사람 호출 때만 본문 로드"]
```

## 예시
```yaml
---
name: deploy
description: Deploy the application to production
disable-model-invocation: true
allowed-tools: Bash(git push *)
---
Deploy $ARGUMENTS to production:
1. 테스트 실행  2. 빌드  3. 배포 대상에 push  4. 성공 확인
```
사람이 `/deploy staging`을 칠 때만 돈다. 교육 활동: 같은 스킬을 옵션 유무로 두 개 만들어 "배포해 줘"라고 말했을 때의 차이를 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `disable-model-invocation` | 모델의 자동 호출 금지(사람만) |
| `user-invocable: false` | 사람의 호출 금지(모델만) |
| 권한 규칙(permissions) | 도구 단위 허용·거부. 이 옵션은 스킬 단위 |
| [Claude Code 플러그인](#claude-code-plugins) | 스킬을 묶어 배포. 플러그인 안 스킬에도 같은 옵션 적용 |
| [팀 프롬프트 라이브러리](#team-prompt-library) | 팀 명령 공유 운영법 |

## 더 읽을거리
- [Claude Code Skills 문서](https://code.claude.com/docs/en/skills) — 두 필드의 정의와 deploy·commit 예제(열어서 확인).
