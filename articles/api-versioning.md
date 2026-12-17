# API 버전 관리

> API는 요청마다 **`anthropic-version` 헤더**로 어느 규격 버전을 쓰는지 밝힌다. SDK 버전(라이브러리 버전)과 API 버전(서버 규격 날짜)은 서로 다른 것이다.

## 쉽게 말하면
식당 메뉴판에 "2026-10-21판"이라고 찍혀 있는 것과 같다. 주문서(요청)에 어느 판의 메뉴 기준으로 주문하는지 적어야 하고, 판이 바뀌면 사라진 메뉴(파라미터)가 있을 수 있다.

## 자세히
(Anthropic *API versions* 문서, platform.claude.com, 2026-12 기준 직접 읽음)
- **필수 헤더**: 모든 요청에 `anthropic-version` 헤더(예: `anthropic-version: 2026-10-21`). 클라이언트 SDK가 이 헤더를 대신 설정해 준다.
- **같은 버전 안에서 보장되는 것**: 기존 입력 파라미터와 출력 파라미터를 보존한다.
- **같은 버전에서도 바뀔 수 있는 것**: 선택 입력 추가, 출력 값 추가, 특정 오류의 조건 변경, enum 같은 출력 값에 새 변형(예: 스트리밍 이벤트 타입) 추가 → 코드는 **모르는 값을 무시**하도록 만든다.
- **권고**: 가능하면 최신 API 버전을 쓴다.
- **버전 기록**
  | 버전 | 주요 내용 |
  |---|---|
  | 2023-01-01 | 최초 릴리스 |
  | 2023-06-01 | 스트리밍 SSE 형식 변경(증분 완성, 이름 있는 이벤트, `data: [DONE]` 제거), 옛 `exception`·`truncated` 값 제거 |
  | **2026-10-21** | Messages API에서 **`temperature`, `top_p`, `top_k` 파라미터가 제거되어 보내면 모든 모델에서 400 오류**, `document` 블록을 어시스턴트 메시지에 직접 넣거나 사용자 메시지의 `text` 블록에 비어 있지 않은 `citations`를 넣으면 400. Admin API의 필드 이름 변경(예: RBAC `roles`→`role_ids`, API 키 `workspace_id`→`scope.workspace_id`) 등 |
  Bedrock에서는 2026-10-21이 Claude 4.7 이후 모델에서만 쓰이고 이전 모델은 현재 버전을 유지한다(문서).
- **SDK 버전과의 관계(해석)**: SDK는 자신이 기본으로 보내는 API 버전을 정해 두고, SDK 업그레이드가 기본 API 버전 상승과 새 기능을 가져올 수 있다. 업그레이드 전 변경 로그와 마이그레이션 문서를 확인한다.
- **베타 기능**: 정식 버전과 별개로 베타 헤더로 켜는 기능이 있고(예: `interleaved-thinking-2025-05-14` 같은 이름) 사라지거나 정식 기능으로 바뀔 수 있다.
- **실무**: 버전을 코드나 설정에 **고정**하고, 올릴 때 테스트로 확인한다. 이 지도의 글 중 temperature 같은 샘플링 파라미터를 API에 보내라고 한 예시는 해당 버전 이후 적용되지 않을 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
    SDK["SDK 버전 (라이브러리)"] -->|"기본 헤더 설정"| H["anthropic-version: 2026-10-21"]
    H --> API["API 서버: 규격 해석"]
    API --> R["응답: 같은 버전은 기존 필드 보존"]
```
```mermaid
flowchart TD
    V1["2023-06-01"] --> V2["2026-10-21"]
    V2 --> C["temperature·top_p·top_k 제거: 400"]
```

## 예시
```bash
curl https://api.anthropic.com/v1/messages \
  -H "anthropic-version: 2026-10-21" \
  -H "x-api-key: $ANTHROPIC_API_KEY" -H "content-type: application/json" \
  -d '{"model":"claude-sonnet-5-5","max_tokens":256,"messages":[{"role":"user","content":"안녕"}]}'
```
- 교육 포인트: "API도 제품처럼 버전이 있다"와 변경 로그 읽는 습관.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| API 버전 | 서버 규격(날짜 형식, 헤더로 지정) |
| SDK 버전 | 클라이언트 라이브러리의 릴리스 번호 |
| 모델 버전 | claude-sonnet-5-5 같은 모델 식별자 |
| 베타 헤더 | 실험 기능을 켜는 별도 헤더 |

## 더 읽을거리
- [API versions (Anthropic)](https://platform.claude.com/docs/en/api/versioning) — 버전 기록과 2026-10-21 변경(직접 읽음).
