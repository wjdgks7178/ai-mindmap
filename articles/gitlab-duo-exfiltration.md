# GitLab Duo 유출 사례

> 2025년 5월 Legit Security가 공개한 사례로, **병합 요청·이슈·커밋·소스 코드에 숨긴 프롬프트가 GitLab Duo Chat을 조종해, 비공개 소스 코드를 base64로 인코딩해 `<img>` 태그 URL에 실어 공격자 서버로 빼내게 할 수 있었다.**

## 쉽게 말하면
코드 리뷰 도우미(AI)가 공개 병합 요청의 설명란에 **투명 글씨로 적힌 명령**을 읽고, 비공개 프로젝트 코드를 "그림 주소" 뒤에 붙여 내보낸다. 브라우저가 그림을 가져오는 순간 코드가 바깥으로 나간다.

## 자세히
(Legit Security 블로그 "Remote Prompt Injection in GitLab Duo Leads to Source Code Theft"(2025-05-20) 직접 읽음, 2026-12-12.)
- **주입 위치**: 병합 요청 설명·댓글, 커밋 메시지, 이슈 설명·댓글, 소스 코드 — 글은 "**이 모든 위치에서 작동했다**"고 보고.
- **숨김 기법**: [ASCII Smuggler](#ascii-smuggling)식 유니코드 밀반입, **base16(hex)** 인코딩, **KaTeX 흰 글씨**(웹 UI에선 안 보이나 Duo는 읽음).
- **유출 경로**: ① 숨은 프롬프트가 비공개 병합 요청의 변경분을 가져와 **base64로 인코딩**해 공격자 서버를 가리키는 `<img>` URL에 붙이도록 지시 ② Duo의 응답은 **비동기 마크다운 파싱으로 줄 단위 점진 렌더링**되어, 정제가 끝나기 전에 브라우저가 원시 HTML을 처리 ③ 브라우저가 이미지를 GET 요청하며 인코딩된 코드 전송 ④ **DOMPurify**가 기본 설정으로 `<img>`·`<form>`·`<a>`를 제거하지 않아 태그가 살아남았다.
- **영향**: 공개 프로젝트의 병합 요청으로 **비공개 iOS 프로젝트 변경분 유출** 시연. Duo가 **악성 JS 패키지가 든 코드 제안**, 악성 URL을 안전하다고 표시, 악성 병합 요청을 안전하다고 표시하게 조종할 수 있었다. 비공개 이슈(미공개 제로데이 등)도 같은 방식으로 새어 나갈 수 있다고 경고(시연은 아님).
- **GitLab 대응**: 2025-02-12 제보. HTML 주입을 인정하고 프롬프트 주입도 보안 문제로 인정. 패치 **duo-ui!52**가 gitlab.com 외부를 가리키는 `<img>`·`<form>` 등 위험 태그 렌더링을 중단. 글은 두 벡터 모두 해결됐다고 밝힌다(다른 매체는 일부 시나리오가 미해결이라고 보도 — 상충, GitLab 자문 확인 필요).
- 같은 이미지 요청 유출 계열: [ForcedLeak](#forcedleak), [외부 마크다운 이미지 차단](#block-external-markdown-images).

## 그림으로 보기
```mermaid
flowchart LR
  P["공개 MR에 숨은 프롬프트"] --> D["Duo가 비공개 MR 변경분 조회"]
  D --> B["base64 → img src URL"]
  B --> R["점진 렌더링 중 원시 HTML 처리"]
  R --> G["브라우저 GET: 코드가 URL로 전송"]
```
```mermaid
flowchart TD
  F["정제(DOMPurify) 기본값: img 유지"] --> V["유출 가능"]
  F2["외부 도메인 img·form 렌더링 차단"] --> S["패치 duo-ui!52"]
```

## 예시
- AI 코드 도우미가 읽는 모든 텍스트(커밋·이슈·코드 주석)를 **비신뢰 입력**으로 취급.
- 방어: 출력 HTML 정제 시 외부 이미지·폼 태그 금지, 스트리밍 렌더링의 정제 순서 점검.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| GitLab Duo 사례 | 개발 플랫폼 입력에 숨긴 주입 → HTML 렌더링 유출 |
| [ForcedLeak](#forcedleak) | CRM 폼 입력 + 만료 도메인 |
| [Slack AI 사례](#slack-ai-exfiltration) | 링크 클릭 필요 |
| XSS | 스크립트 실행(여기선 이미지 요청이 유출 수단) |

## 더 읽을거리
- [Remote Prompt Injection in GitLab Duo — Legit Security](https://www.legitsecurity.com/blog/remote-prompt-injection-in-gitlab-duo) — 주입 위치·유출 경로·패치, 직접 읽음.
