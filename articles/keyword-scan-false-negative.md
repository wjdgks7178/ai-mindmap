# 키워드 검색의 놓침

> 약관에서 "scrape", "crawl", "AI training" 같은 단어를 검색해 0건이 나왔다고 **"금지 조항 없음"으로 결론 내면 틀릴 수 있다.** 본문을 못 받았거나, 다른 말로 표현했거나, 조항이 별도 문서에 있을 수 있다.

## 쉽게 말하면
도서관에서 "고양이"로만 검색해 결과가 없다고 고양이 책이 없다고 할 수는 없다. 책 제목이 "냥이"일 수도 있고, 목록 시스템이 오늘 고장 났을 수도 있고, 책이 다른 건물에 있을 수도 있다.

## 자세히
(내가 직접 만든 5개 모의 문서에 키워드 정규식을 돌려 보고, 자바스크립트 렌더링 페이지에 관한 DEV Community 글을 열어 확인했다.)
- **직접 실험**: 정규식 `scrap|crawl|machine learning|AI training|text and data mining`(대소문자 무시)을 아래 문서에 적용했다.
  | 문서 유형 | 내용 | 일치 |
  |---|---|---|
  | 평문 | "You may not scrape or crawl the Services." | 일치 |
  | 다른 표현 | "...use bots or automated means to harvest content for use in developing models." | **불일치** |
  | JS 껍데기 | `<div id='root'></div><script src='app.js'>` | **불일치**(본문 없음) |
  | 편입 문서 참조 | "These Terms include our Acceptable Use Policy..." | **불일치**(금지 조항은 AUP에 있음) |
  | 스캔 PDF | 텍스트 0자 | **불일치** |
  다섯 중 하나만 걸렸다. 나머지 네 개는 0건이어도 "금지 없음"이 아니다. 의미는 같은데 다른 단어를 쓴 경우와 본문 자체가 비어 있는 경우를 구분해야 한다.
- **본문을 못 받는 흔한 원인(DEV Community)**: 일반 HTTP 요청은 서버의 첫 응답만 본다. React·Vue 같은 SPA는 `<div id="root">` 정도만 담은 껍데기를 보내고 본문은 자바스크립트가 나중에 채운다. 확인법: 페이지 소스 보기에서 화면에 보이는 문장을 검색해 본다(있으면 일반 요청으로 받을 수 있다), 자바스크립트를 끄고 새로고침, 네트워크 탭의 XHR 확인. 해결: 내부 API 호출, Playwright/Selenium 같은 브라우저 렌더링, 렌더링 서비스. 렌더링할 때는 `load`가 아니라 특정 요소가 나타날 때까지 기다리라고 권한다.
- **절차(제안)**: ① 키워드 검색 전에 **본문 길이와 핵심 제목(예: "Terms")이 있는지** 점검 ② 0건이면 "해당 없음"이 아니라 "키워드 미검출, 사람이 읽음 필요"로 기록 ③ 동의어 사전을 쓰고(bots, automated means, harvest, extract, mining, model development, 학습, 수집 등) 해석은 사람이 한다 ④ [편입된 정책 문서](#incorporated-policy-documents)까지 같은 검사를 한다 ⑤ 검사 결과(본문 글자 수, 검색어, 일치 위치)를 [스냅샷](#tos-snapshot-storage)과 같이 남긴다.
- **한계**: 사람이 읽는 검토도 놓칠 수 있다. 판정이 중요하면 법무 확인.

## 그림으로 보기
```mermaid
flowchart TD
  S["약관 수집"] --> L{"본문이 충분히 있나"}
  L -- 아니오 --> R["렌더링·다른 방법으로 재수집"]
  L -- 예 --> K["키워드·동의어 검색"]
  K --> Z{"0건?"}
  Z -- 예 --> H["사람이 읽고 판정"]
  Z -- 아니오 --> J["일치 조항 판정"]
```
```mermaid
flowchart LR
  A["0건"] --> B1["진짜로 없음"]
  A --> B2["다른 표현"]
  A --> B3["본문 못 받음"]
  A --> B4["별도 문서에 있음"]
```

## 예시
```python
import re
text = fetched_text
if len(text.strip()) < 2000 or "terms" not in text.lower():
    status = "본문 의심: 재수집 필요"
elif re.search(r"scrap|crawl|harvest|automated means|machine learning|AI training", text, re.I):
    status = "일치: 사람이 판정"
else:
    status = "키워드 미검출: 사람이 읽음 필요"
```
- 교육: 다섯 모의 문서를 주고 어느 것이 위험한데 걸리지 않았는지 찾게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 키워드 일치 | 후보를 좁히는 보조 수단 |
| 0건 | 금지가 없다는 증거가 아님 |
| 본문 점검 | 길이·제목으로 수집 성공 확인 |
| [약관에 편입된 문서](#incorporated-policy-documents) | 본문 밖에 있는 조항의 위치 |

## 더 읽을거리
- [DEV Community: How to tell if a page uses JavaScript rendering](https://dev.to/extractdata/how-to-tell-if-a-page-uses-javascript-rendering-and-what-to-do-about-it-5af8) — SPA 판별법과 해결 옵션(개인 블로그 성격의 실무 글).
