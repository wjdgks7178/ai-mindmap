# 관리형 설정과 모드 잠금

> 조직 관리자가 **개발자가 못 바꾸는 최상위 설정**(managed settings)으로 deny 규칙을 강제하고, 모든 권한 확인을 끄는 `bypassPermissions` 모드나 auto 모드를 금지하는 방법이다.

## 쉽게 말하면
회사 보안 규정은 개인 노트북 설정보다 위에 있다. 직원이 "내 설정에서는 허용"이라고 바꿔도 회사 정책이 금지하면 금지다. 관리형 설정은 이 회사 규정을 Claude Code에 심는 장치다.

## 자세히
(Claude Code 공식 문서 "Permissions"의 관리형 설정 관련 부분을 직접 읽었다. `allowManagedPermissionRulesOnly`의 세부 의미는 문서에서 더 자세히 다루지 않아 확인하지 못했다.)
- **우선순위(문서)**: 관리형 설정은 사용자·프로젝트 설정보다 **위**다. 관리형 **deny는 `--allowedTools`로 덮어쓸 수 없고**, `--disallowedTools`는 제한을 더할 수 있다. 일반 원칙으로 어느 수준에서든 도구가 deny되면 다른 수준에서 허용할 수 없다.
- **`allowManagedPermissionRulesOnly`**: 관리자가 이 관리형 전용 키로 **개발자 설정의 어떤 권한 규칙이 적용될지 제한**한다(자세한 의미는 문서에 더 없다).
- **`disableBypassPermissionsMode`**: 값을 `"disable"`로 하면 `bypassPermissions` 모드를 막는다. 보통 관리형 설정에 두지만 어느 범위에서도 동작한다. `permissions.disableAutoMode`도 auto 모드에 같은 역할을 한다.
- **평가 순서 속 위치**: 규칙은 deny → ask → allow 순으로 평가되고 첫 매칭이 결과를 정한다. 관리형 deny는 모든 범위를 합친 규칙 중 deny에 포함되므로 다른 allow가 뚫을 수 없다.
- **조직 적용 팁(해석)**: ① 비밀 경로 `Read` deny와 위험 도구 deny를 관리형에 둔다 ② `bypassPermissions`·auto 모드를 정책에 맞게 잠근다 ③ 개발자에게 허용할 규칙 범위를 문서로 안내한다. 규칙은 [Bash 규칙의 한계](#bash-rule-matching-limits)가 있어 샌드박스·네트워크 정책과 함께 쓴다.

## 그림으로 보기
```mermaid
flowchart TD
  M["관리형 설정<br/>조직 정책"] --> U["사용자 설정"]
  U --> P["프로젝트 설정"]
  M -. deny는 다른 수준이 덮어쓸 수 없음 .-> X["최종 권한"]
  U --> X
  P --> X
```
```mermaid
flowchart LR
  A["disableBypassPermissionsMode: disable"] --> B["bypassPermissions 모드 금지"]
  C["permissions.disableAutoMode"] --> D["auto 모드 금지"]
```

## 예시
```json
{
  "permissions": {
    "deny": ["Read(**/.env)"],
    "disableBypassPermissionsMode": "disable"
  }
}
```
- 위 구성은 개념 예이며 정확한 키 위치와 형식은 공식 문서에서 확인한다.
- 교육 활용: "내 설정 vs 회사 정책" 층 구조를 우선순위 사다리로 그려 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 관리형 설정 | 조직이 강제하는 최상위 설정 |
| 사용자·프로젝트 설정 | 개인·저장소 수준 |
| CLI `--allowedTools` | 관리형 deny를 못 덮음 |
| [훅과 권한 규칙의 평가 순서](#hook-vs-permission-rule-order) | 훅도 deny를 이기지 못함 |

## 더 읽을거리
- [Claude Code — Permissions](https://code.claude.com/docs/en/permissions) — 관리형 설정, 모드 잠금(직접 읽음).
