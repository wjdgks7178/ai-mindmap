# 이용약관의 AI 조항 검토

> 웹사이트·서비스의 이용약관에서 스크래핑, 자동 수집, 텍스트·데이터 마이닝(TDM), AI 학습 사용을 금지하거나 허락하는 문구를 **사람이 직접 읽고** 도메인별로 기록하는 절차. robots.txt가 허용해도 약관이 금지하면 따로 판단해야 한다.

## 쉽게 말하면
공원 입구의 출입 허용 표지(robots.txt)가 "개방"이어도, 공원 규칙 안내문(이용약관)에 "상업 촬영 금지"가 적혀 있으면 따로 지켜야 한다. 두 문서는 따로 읽고 따로 기록해야 한다.

## 자세히
(W3C TDMRep 최종 커뮤니티 보고서를 열어 읽었고, 약관 문구 사례와 집행 가능성은 검색 요약이다. 법률 자문이 아니다.)
- **무엇을 찾나(제안)**: ① 자동 수집·크롤링·스크래핑 금지 ② "AI 학습·머신러닝 용도" 명시 금지 ③ 텍스트·데이터 마이닝 권리 유보 ④ 상업적 이용 제한 ⑤ API 이용 조건 ⑥ 별도 허락을 구하는 연락처.
- **사례 문구(검색 요약)**: IPTC의 옵트아웃 모범 사례는 "텍스트·데이터 마이닝과 AI 학습에 대한 모든 권리를 유보한다"는 저작권 문구와 데이터 마이닝·로봇·유사 추출 방식을 금지하는 문장을 눈에 띄게 일관되게 쓰도록 권한다. 법률 FAQ는 약관에 "머신러닝·AI 학습을 위한 스크래핑, 크롤링, 자동 수집"을 명시하라고 권한다.
- **기계가 읽는 표시: TDMRep(W3C 문서 확인)**: 세 가지 방법이 있다. ① `/.well-known/tdmrep.json`에 `location` 패턴과 `tdm-reservation` 값(필수), 선택적 `tdm-policy` URL을 담은 JSON 배열 ② HTTP 응답 헤더 `tdm-reservation`(현재 선호 방식) ③ HTML `meta` 태그. 값 `1`은 권리 유보, `0`은 유보하지 않음, 그 외는 오류로 보고 미설정 취급. 방법이 여러 개면 파일 → 헤더 → HTML 순으로 덮어쓴다. 정책 URL을 읽지 못해도 오류는 아니며, 에이전트는 허락받을 방법이 없다고 가정한다. 이 문서는 W3C 표준이 아니라 **커뮤니티 그룹 최종 보고서**다.
- **집행 가능성(검색 요약, 법률 자문 아님)**: AI 학습이 공정 이용인지에 대한 최종 판결이 아직 없고, 약관 위반 스크래핑은 계약 위반 등으로 다툴 수 있으나 브라우즈랩(동의 클릭 없는 약관)은 집행이 더 어려울 수 있다는 설명이 있다. arXiv 2504.00961은 AI 학습 금지 약관이 있는 페이지를 긁는 봇이 약관을 실제로 안다고 볼 수 있다는 논지를 내놓는다. 어느 쪽이든 구체 사안은 변호사 검토가 필요하다.
- **기록 양식(제안)**: 도메인 / 약관 URL / 확인일 / 해당 조항 원문 한 줄 / 판정(허용·금지·불명) / 확인자 / 다음 점검일. 약관 페이지도 [스냅샷과 해시](#robots-txt-snapshot-hashing)로 보관한다.

## 그림으로 보기
```mermaid
flowchart TD
  D["도메인"] --> R["robots.txt"]
  D --> T["이용약관"]
  D --> M["TDMRep 신호"]
  R --> J{"세 곳 모두 허용?"}
  T --> J
  M --> J
  J -- 아니오 --> X["수집 보류, 허락 문의"]
  J -- 불명 --> Y["법무 검토"]
```
```mermaid
flowchart LR
  F["tdmrep.json"] --> H["HTTP 헤더가 덮어씀"] --> E["HTML meta가 덮어씀"]
```

## 예시
```json
[{"location": "/*", "tdm-reservation": 1,
  "tdm-policy": "https://example.com/tdm-policy.json"}]
```
- 뉴스 사이트 약관에 "자동화된 수단으로 콘텐츠를 수집해 AI를 학습시키는 것을 금지"가 있으면 판정 "금지", 조항 원문 한 줄을 기록하고 수집 목록에서 뺀다.
- 교육: 서로 다른 사이트 3곳의 약관에서 AI 관련 조항을 찾아 표로 정리하게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| robots.txt | 크롤러 접근 규칙. 기술 표준(RFC 9309) |
| 이용약관 | 계약 조건. 사람이 읽고 판단 |
| TDMRep | TDM 권리 유보를 기계가 읽게 한 W3C 커뮤니티 보고서 |
| [RFC 9309의 4xx·5xx 처리](#rfc9309-4xx-5xx-handling) | robots.txt 오류 상황의 가정 |

## 더 읽을거리
- [W3C: TDM Reservation Protocol (TDMRep)](https://www.w3.org/community/reports/tdmrep/CG-FINAL-tdmrep-20240510/) — 표시 방법, 값, 우선순위, 지위.
- [IPTC: Generative AI Opt Out Best Practices](https://iptc.org/wp-content/uploads/2025/05/IPTC-Generative-AI-Opt-Out-Best-Practices.pdf) — 권리 유보 문구 사례(검색 결과로 요약 확인, 원문 미열람).
- [terms.law: AI Training on Your Content FAQ](https://terms.law/FAQ/ip-copyright/ai-scraping-content-faq.html) — 약관 문구와 집행 논점(검색 결과 요약 확인, 법률 자문 아님).
