# DARPA의 AI 지원

> 미국 국방고등연구계획국(DARPA)은 수십 년간 AI 연구의 가장 큰 후원자 중 하나였다. 지원 방식은 자유로운 기초 연구에서 임무 지향 프로젝트로 옮겨 가며 급증과 삭감을 반복했다.

## 쉽게 말하면
큰손 후원자의 기분이 곧 학계의 기후가 되는 구조다. 후원자가 "자유롭게 해 보세요" 하던 시절엔 연구실이 번창했고, "목표 달성 증명"을 요구하자 방향이 바뀌고 일부는 떠났다.

## 자세히
(위키피디아 DARPA, Strategic Computing Initiative, AI winter, Mansfield Amendment 기준)
- **설립**: 1958-02-07 Eisenhower 대통령이 스푸트니크 충격에 대응해 창설(ARPA). J. C. R. Licklider가 정보처리기술실(IPTO)의 초대 책임자. MIT의 Project MAC에 초기 200만 달러를 지원했다(Multics 관련). 음성 인식·신호 처리와 Shakey 로봇 일부도 지원했다. 이들 지원이 AI에 직접 쓰였다는 연도별 규모는 이 글이 읽은 출처에서 확인하지 못했다.
- **방향 전환**: 1969년 [맨스필드 수정안](#mansfield-amendment)으로 임무 지향 연구를 요구받았다. 1974년 카네기멜런 음성 이해 계약(연 약 300만 달러)을 취소하고, 1973~74년 학술 AI 지원을 줄여 자율 전차·전투 관리 같은 특정 프로젝트로 돌렸다(AI winter 항목). 전투 관리 시스템 DART는 걸프전에서 성공으로 평가된다.
- **Strategic Computing Initiative(1983~1993)**: 일본 제5세대 컴퓨터 프로젝트에 대한 대응. 국방부가 총 약 10억 달러를 썼고 1985년까지 60개 기관 92개 프로젝트에 1억 달러. 목표는 "보고 듣고 말하고 생각하는" 완전한 기계 지능이었으나 1980년대 후반 통합·조직·소통 문제로 달성하지 못할 것이 분명해졌고, 1987년 Jack Schwarz가 IPTO를 맡으며 AI 소프트웨어 지원을 대폭 삭감했다. 고수준 기계 지능에는 도달하지 못했지만 자율 지상 주행 등 일부 목표를 달성했고 ALV·Navlab은 이후 DARPA Grand Challenge의 토대가 되었다. 1991년 도입된 DART는 사막의 폭풍 작전에 쓰였고 1995년까지 지난 30년간 DARPA AI 총지원액에 맞먹는 비용을 절감했다고 서술된다.
- **최근**: 2023년 Anthropic·Google·Microsoft·OpenAI와 AI Cyber Challenge(AIxCC)를 운영, 결선은 2024·2025 DEF CON. (DARPA Grand Challenge 2004·2005와 2018년 AI Next 예산은 이 글이 읽은 출처에서 확인하지 못했다.)
- **교훈**(해석): 기대가 부풀면 대형 지원, 성과가 늦으면 삭감이라는 패턴이 AI 겨울의 한 메커니즘이다.

## 그림으로 보기
```mermaid
flowchart LR
    A["1960s: 자유로운 기초 연구 지원"] --> B["1969·1973: 임무 지향 요구"]
    B --> C["1974: 음성 이해 계약 취소"]
    C --> D["1983: 전략 컴퓨팅 구상"]
    D --> E["1987: 소프트웨어 지원 대폭 삭감"]
```

```mermaid
flowchart TD
    G["큰 목표: 완전한 기계 지능"] --> P["통합 어려움"]
    P --> S["삭감"]
    G --> R["부분 성과: 자율 주행 기반, DART"]
```

## 예시
- 교육 포인트: 공공 R&D 지원이 연구 방향을 어떻게 바꾸는지 사례. 기업 AI 투자도 같은 구조(큰 기대 → 요구 → 삭감)를 겪는다고 연결한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| DARPA | 미 국방부 소속 연구 기관 |
| Strategic Computing Initiative | 1983~1993 DARPA의 대형 컴퓨팅·AI 구상 |
| 제5세대 프로젝트 | 일본의 대응 상대 |
| [맨스필드 수정안](#mansfield-amendment) | 지원 방식을 바꾼 법 |

## 더 읽을거리
- [Strategic Computing Initiative (Wikipedia)](https://en.wikipedia.org/wiki/Strategic_Computing_Initiative) — 목표, 예산, 결과.
- [DARPA (Wikipedia)](https://en.wikipedia.org/wiki/DARPA) — 설립, Licklider, Project MAC.
- [AI winter (Wikipedia)](https://en.wikipedia.org/wiki/AI_winter) — 1970년대 삭감과 반론.
