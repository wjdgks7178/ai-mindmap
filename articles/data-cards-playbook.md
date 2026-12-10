# Data Cards Playbook

> Google PAIR가 2022년에 낸, **데이터셋 문서(Data Card)를 사람 중심으로 만들고 평가하는 도구 모음**.

## 쉽게 말하면
제품 설명서의 "성분표"를 데이터에 붙이려면 무엇을 적고 어떻게 검증할지 알려 주는 작성 가이드다.

## 자세히
(Google PAIR 플레이북 페이지를 직접 읽었다.)
- Data Card는 ML 데이터셋의 핵심 사실을 구조화한 요약이다. 목표는 책임 있는 AI 개발을 위해 **사람 중심·목적 지향·실행 가능**한 문서를 만드는 것.
- 4개 모듈: **Ask**(템플릿 만들기) → **Inspect**(템플릿 평가) → **Answer**(작성) → **Audit**(완성 카드 평가).
- 보조 섹션: Activities, Foundations, Patterns, Labs, User Guide, 템플릿.
- 템플릿은 **15개 주제**(출처·주석과 라벨링·동기와 의도 등)를 다룬다.
- 2022년 시점의 탐색적 작업이며 이후 문서화 관행이 바뀌었을 수 있다는 단서가 페이지에 있다.

## 그림으로 보기
```mermaid
flowchart LR
  A["Ask: 템플릿 설계"] --> I["Inspect: 템플릿 평가"]
  I --> N["Answer: 카드 작성"]
  N --> U["Audit: 완성 카드 감사"]
```

## 예시
사내 데이터셋마다 카드 15개 주제를 채우고 분기 감사를 하는 운영 방식.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Data Cards Playbook | 카드를 만드는 방법론 |
| Datasheets for Datasets | 비슷한 목적의 다른 문서화 제안 |
| Dataset card(HF) | 플랫폼의 카드 형식 |

## 더 읽을거리
- [Data Cards Playbook (Google PAIR)](https://sites.research.google/datacardsplaybook/) — 직접 읽음.
