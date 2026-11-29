# contextlog 전송 항목

> Label Studio가 `COLLECT_ANALYTICS`가 켜져 있을 때 `https://tele.labelstud.io`로 보내는 사용 로그 한 건의 필드 목록이다. 소스 코드(`core/utils/contextlog.py`) 기준이며, 사용자 ID·이메일·IP가 포함된다.

## 쉽게 말하면
매장에서 손님이 무엇을 만졌는지 CCTV 요약을 본사로 보내는 것과 비슷하다. 영상 전체가 아니라 요약이지만, 누가(이메일·IP) 언제 어느 화면에서 무엇을 했는지는 담긴다.

## 자세히
(label-studio `develop` 브랜치 `label_studio/core/utils/contextlog.py`를 2026-11-29에 직접 읽음. 코드는 바뀔 수 있으므로 쓰는 버전의 소스로 재확인.)
- **전송 대상**: `CONTEXTLOG_URL = https://tele.labelstud.io`. `COLLECT_ANALYTICS`가 꺼져 있으면 보내지 않는다([COLLECT_ANALYTICS 설정](#collect-analytics-setting)).
- **어떤 요청을 보내나**: `all_urls.json`에 이름이 있는 뷰만 보내고, 목록에 없거나 `exclude_from_logs`가 켜진 뷰, 쿼리가 `interaction=timer`인 요청은 제외한다.
- **payload 필드(코드의 `create_payload`)**
  - 식별: `server_id`(설정 폴더 `user_id` 파일의 UUID, 쓰기 실패 시 `np-` 접두), `user_id`, `user_email`, `session_id`, `client_ip`.
  - 요청: `url`(쿼리 포함 전체), `view_name`, `namespace`, `scheme`, `method`, `values`(GET 쿼리), `json`(요청 본문), `advanced_json`, `language`, `content_type`, `content_length`.
  - 응답: `status_code`, `response`(JSON 응답).
  - 환경: `is_docker`, `python`, `version`, `server_time`, 브라우저가 있으면 `browser`·`browser_version`·`os`·`os_version`·`device`·`platform_system`·`platform_release` 및 모바일·봇 여부.
- **가림 처리(`_secure_data`)**: 가입·로그인 POST의 본문은 비운다. 상태 코드가 400 이상이면 본문을 비운다. 주석 생성·수정과 초안 요청의 `result`는 `from_name`, `to_name`, `type`, `origin`만 남긴다. 작업 목록·템플릿·내보내기 형식·컬럼 등은 개수나 이름 목록으로 요약한다. 그 밖의 뷰는 `all_urls.json`의 `log_payloads` 설정에 따라 필드를 고르며, 설정이 없으면 본문·응답이 그대로 남는지 확인하지 못했다(제안: 직접 `DEBUG_CONTEXTLOG`로 확인).
- **전송 방식**: 크기 1MB를 넘으면 `json`·`response`를 비우고 `truncated: true`로 표시. 1KB를 넘으면 gzip 압축. 한 백그라운드 스레드가 크기 256의 큐에서 꺼내 보내며, 큐가 차면 이벤트를 버리고 타임아웃은 3초다. `DEBUG_CONTEXTLOG`이면 보내지 않고 로그에만 남기며 테스트 환경에서는 보내지 않는다.
- **이전 글과의 차이**: 2026-11-21 정리 때는 "스레드 + 타임아웃 3초"였으나, 지금 코드는 한 스레드 큐와 keep-alive 세션을 쓴다.

## 그림으로 보기
```mermaid
flowchart LR
  R["요청·응답"] --> C{"COLLECT_ANALYTICS?"}
  C -->|"false"| X["전송 안 함"]
  C -->|"true"| F{"all_urls.json 대상?"}
  F -->|"아니오"| X
  F -->|"예"| P["payload 생성·가림"]
  P --> Q["큐 256"] --> T["tele.labelstud.io"]
```
```mermaid
flowchart TD
  S["전송 필드"] --> I["식별: user_id·email·IP"]
  S --> RQ["요청: url·view·method·json"]
  S --> RS["응답: status·response"]
  S --> E["환경: 버전·OS·브라우저"]
```

## 예시
- 사내망에서 개인정보가 섞인 라벨링을 한다면 `COLLECT_ANALYTICS=false`로 끄고, 켜야 한다면 `DEBUG_CONTEXTLOG=true`로 실제 payload를 로그로 먼저 확인.
- 교육 활용: "도구가 어떤 데이터를 밖으로 보내는가"를 소스 코드에서 찾아 보는 보안 점검 실습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| contextlog payload | 한 건의 전송 내용 |
| [COLLECT_ANALYTICS 설정](#collect-analytics-setting) | 전송을 켜고 끄는 스위치 |
| [라벨링 도구 네트워크 격리](#labeling-tool-network-isolation) | 스위치와 무관하게 외부 통신을 막는 방법 |

## 더 읽을거리
- [label-studio contextlog.py (GitHub)](https://github.com/HumanSignal/label-studio/blob/develop/label_studio/core/utils/contextlog.py) — 이 글의 근거 소스.
