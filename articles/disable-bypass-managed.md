# 관리형 설정으로 bypass 금지

> 조직 관리자가 **관리형 설정**에 `permissions.disableBypassPermissionsMode: "disable"`을 넣어 Claude Code의 `bypassPermissions` 모드(거의 모든 확인을 끄는 모드)를 개발자가 못 쓰게 잠그는 방법이다. HIPAA 같은 규정 준수 절에서도 같은 권고가 반복된다.

## 쉽게 말하면
회사 차량에 "안전벨트 경고음 끄기" 스위치가 있다고 하자. 직원 각자가 알아서 끄지 못하게 정비 담당이 스위치를 잠가 두는 것과 같다. 설정이 관리형이라 개인이 풀 수 없다.

## 자세히
(Claude Code 공식 문서 "Permission modes"를 직접 읽었다. 문서 끝 약 3.1만 자는 읽지 못했다. 설정 파일 전체 형식은 발췌에 없어 키 경로에서 추정한 형태다.)
- **문서의 문장**: "관리자는 관리형 설정에 `permissions.disableBypassPermissionsMode`를 `"disable"`로 설정해 이 모드를 막을 수 있다." HIPAA 절에도 같은 항목이 있다.
- **구성 예(키 경로 기준 추정)**
```json
{ "permissions": { "disableBypassPermissionsMode": "disable" } }
```
- **관련 조건(문서)**: `--restricted`로 시작한 세션은 bypass를 거부한다. 루트·`sudo`에서는 `--dangerously-skip-permissions`가 실패한다. 이런 조건과 별개로 조직 전체의 모드 잠금은 관리형 설정이 맡는다.
- **함께 잠글 것(해석)**: auto 모드를 막는 `permissions.disableAutoMode`, 위험 경로 `Read`·`Edit` deny, 작업 폴더 밖 쓰기 차단 설정을 같은 관리형 설정에 둔다([관리형 설정과 모드 잠금](#managed-settings-permissions)).
- **한계**: 모드를 잠가도 개발자가 다른 방식(직접 스크립트, 다른 도구)으로 우회할 수 있다. 규정이 엄격하면 네트워크·파일 수준 통제와 감사를 병행한다.

## 그림으로 보기
```mermaid
flowchart TD
  A["개발자가 bypassPermissions 요청"] --> M{"관리형 설정에<br/>disable?"}
  M -- 예 --> X["모드 사용 불가"]
  M -- 아니오 --> O["모드 사용 가능"]
```
```mermaid
flowchart LR
  P["조직 정책"] --> MS["관리형 설정"]
  MS --> D1["bypass 금지"]
  MS --> D2["auto 모드 금지"]
  MS --> D3["위험 경로 deny"]
```

## 예시
- 의료 정보를 다루는 조직이 규정 준수 점검표에 "bypass 모드 비활성화"를 넣고 관리형 설정으로 일괄 배포한다.
- 교육 활용: 보안 점검표의 각 항목을 "관리형 설정으로 강제 가능한가/교육으로 해결할 것인가"로 분류해 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 관리형 bypass 금지 | 조직이 강제로 모드를 잠금 |
| 개인 설정의 금지 | 개발자가 스스로 풀 수 있음 |
| `--restricted` | 해당 세션의 bypass 거부 |
| [bypassPermissions 위험](#bypass-permissions-risk) | 금지의 이유 |

## 더 읽을거리
- [Claude Code — Permission modes](https://code.claude.com/docs/en/permission-modes) — bypass 모드 금지 설정과 HIPAA 권고(직접 읽음, 마지막 약 3.1만 자 제외).
