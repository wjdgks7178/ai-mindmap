# 브라우저 측 외부 요청 점검

> 서버를 사내망에 가둬도, **라벨러의 브라우저가 화면을 열면서 외부 분석·오류 수집 주소로 직접 요청**을 보낼 수 있다. 브라우저 개발자 도구나 CSP로 어떤 외부 주소와 통신하는지 확인하고 막는 점검이다.

## 쉽게 말하면
사무실 문을 잠가도, 직원이 들고 다니는 스마트폰이 따로 밖으로 연락하면 소용없다. 서버 방화벽은 서버의 통신만 막는다. 사용자 브라우저는 자기 네트워크로 따로 나가므로 그쪽 요청을 따로 봐야 한다.

## 자세히
(Chrome DevTools 네트워크 문서와 MDN CSP 가이드를 직접 열어 확인.)
- **DevTools로 관찰**: `Ctrl+Shift+J`(Mac은 `Cmd+Option+J`)로 열고 **Network** 탭을 본다. 열려 있는 동안만 기록하므로 연 상태에서 페이지를 새로고침하거나 작업을 한다. 표 머리글을 우클릭해 **Domain** 열을 켜면 요청마다 도메인이 보인다. Filter 상자에 `domain:호스트명`을 쓰거나 `-`를 앞에 붙여 제외할 수 있다. **Initiator** 탭은 그 요청을 일으킨 스크립트 체인을 보여 준다.
- **차단 시험**: `Ctrl+Shift+P` → `block` → **Show Request Blocking**에 패턴을 추가하고 새로고침하면 막힌 요청이 빨갛게 표시된다. 막아도 화면이 정상인지 확인한다.
- 이 문서가 다루지 않는 항목(Preserve log, HAR 내보내기, 제3자 전용 필터)은 별도 참조 문서에서 확인해야 한다.
- **CSP로 허용 호스트 제한**: `Content-Security-Policy: default-src 'self'; connect-src 'self' https://api.example.com`처럼 쓰면 `fetch()`·XHR·WebSocket 등 네트워크 요청이 같은 출처와 지정 호스트로만 가게 된다(`connect-src`의 설명은 MDN 지시어 일람 기준 일반 지식이며 이 페이지에는 상세 설명이 없다고 도구가 알렸다). `connect-src`가 없으면 `default-src`로 대체된다.
- **Report-Only로 먼저 시험**: `Content-Security-Policy-Report-Only`는 정책을 집행하지 않고 위반만 보고한다. 막기 전에 어떤 요청이 나가는지 수집하기 좋다. `<meta>`로는 배달할 수 없다. 보고는 `Reporting-Endpoints`와 `report-to`로 받는다(`report-uri`는 비권장).
- 주의: 도구가 자기 CSP를 이미 내보내고 있으면 거기에 분석 주소가 허용 목록으로 들어 있을 수 있다. 이 목록은 "허용"일 뿐 실제 요청을 뜻하지 않으므로 네트워크 탭으로 실제 발생 여부를 확인한다([라벨링 도구 네트워크 격리](#labeling-tool-network-isolation)).

## 그림으로 보기
```mermaid
flowchart LR
  B["라벨러 브라우저"] --> S["사내 라벨링 서버"]
  B -.->|"의심 요청"| A["외부 분석·오류 수집"]
  B --> CSP["CSP connect-src로 제한"]
  CSP -.->|"차단·보고"| A
```
```mermaid
flowchart TD
  O["DevTools Network 열기"] --> D["Domain 열 켜기"] --> F["화면 사용하며 외부 도메인 기록"]
  F --> R["Report-Only CSP로 확인"] --> E["connect-src 집행"]
```

## 예시
- 라벨링 화면을 연 채 10분간 작업한 뒤 Domain 열을 정렬해 사내 도메인 외의 요청 목록을 만든다.
- 교육: "서버를 막았다 = 끝"이 아님을 개발자 도구 실습으로 보여 준다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 브라우저 측 점검 | 사용자 기기에서 나가는 요청 확인 |
| [외부 송신 기본 차단](#egress-default-deny) | 서버에서 나가는 통신 통제 |
| CSP | 브라우저가 지킬 허용 호스트 정책(서버가 헤더로 전달) |

## 더 읽을거리
- [Chrome DevTools: Network features](https://developer.chrome.com/docs/devtools/network) — 도메인 열, 필터, 요청 차단.
- [MDN: Content Security Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP) — default-src, Report-Only, report-to.
