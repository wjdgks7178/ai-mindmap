# 설치 결과 확인법

> Spec Kit을 설치한 뒤 내 에이전트가 어떤 형식(명령/스킬)으로 설치됐는지, 어떤 이름으로 불러야 하는지를 명령어와 생성된 파일 위치로 직접 확인하는 방법.

## 쉽게 말하면
새 가게에 입점한 뒤 "내 간판이 어느 층에 어떤 이름으로 붙었지?"를 안내판으로 확인하는 일이다. 설명서보다 실제로 붙은 간판(생성된 파일)이 정답이다.

## 자세히
(확인: 토론 #3422에서 사용자 lizuju가 제시한 진단 명령, 2026-12. 각 명령의 출력 형식은 직접 실행해 보지 못했다.)
- **통합 상태**: `specify integration status`(문서 서술 기준 `specify integration list`도 쓴다) — 어떤 통합이 활성인지 본다.
- **확장 목록**: `specify extension list` — 설치된 확장과 명령 이름.
- **실제 파일 확인**: Codex라면 `find .agents/skills -maxdepth 2 -type f | sort`로 `speckit-<이름>/SKILL.md`가 있는지 본다. 파일 위치와 이름이 곧 호출 형식(`$speckit-<이름>`)이다.
- **어긋났을 때**: `specify integration upgrade codex --force`로 통합을 다시 렌더링하고, `specify extension update <확장>`으로 확장을 갱신한다(토론의 제안).
- **읽는 법(해석)**: 슬래시 명령 통합은 명령 파일명에서 `/speckit.x`를, 스킬 통합은 디렉터리명에서 `$speckit-x`를 읽는다.

## 그림으로 보기
```mermaid
flowchart TD
  A["설치 완료"] --> B["specify integration status"]
  B --> C["specify extension list"]
  C --> D["find .agents/skills ..."]
  D --> E{"SKILL.md 있음?"}
  E -->|"예"| F["$speckit-이름 으로 호출"]
  E -->|"아니오"| G["명령 파일 /speckit.이름"]
  F --> H["안 맞으면 integration upgrade --force"]
```

## 예시
Codex에서 `/speckit.plan`을 쳐도 반응이 없을 때: `.agents/skills/speckit-plan/SKILL.md`가 있는지 확인하고, 있으면 `$speckit-plan`으로 부른다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| integration status | 활성 통합 확인 |
| extension list | 설치된 확장 확인 |
| 파일 위치 확인 | 호출 형식의 최종 근거 |
| [스킬 모드 vs 명령 모드](#skills-mode-vs-commands-mode) | 확인 결과를 해석하는 틀 |

## 더 읽을거리
- [토론 #3422](https://github.com/github/spec-kit/discussions/3422) — 진단 명령 제안(직접 읽음).
- [Spec Kit 통합 레퍼런스](https://github.github.com/spec-kit/reference/integrations.html) — 열리지 않아 내용은 확인하지 못함.
