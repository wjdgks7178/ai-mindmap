# GMLP 지침 10원칙

> **GMLP(Good Machine Learning Practice, 우수 머신러닝 실무)** 는 의료기기에 쓰는 AI·ML을 개발할 때 따라야 할 **10가지 지침 원칙**이다. 2021년 10월 미국 FDA·캐나다 보건부·영국 MHRA가 먼저 냈고, 2025년 1월 IMDRF가 이를 토대로 최종 문서를 냈다.

## 쉽게 말하면
의약품에 "제조·품질 우수 관리 기준(GMP)"이 있듯, 의료용 AI에는 "데이터를 어떻게 모으고, 어떻게 시험하고, 출시 후 어떻게 지켜보나"를 열 가지로 정리한 모범 규범이 있다. 처음부터 끝까지(전 생애주기) 사람의 안전을 기준으로 삼는다.

## 자세히
(영국 정부 게시본(2021년 10월 FDA·캐나다·MHRA 문서)을 직접 읽었다. FDA 페이지는 열었으나 원칙 전문은 PDF 링크로만 제공되어 읽지 못했고, 2025년 1월 IMDRF N88 최종 문서는 내려받지 못해 읽지 못했다. 아래 번역·요약은 영국 게시본 기준이며 IMDRF 최종판과 표현이 다를 수 있다.)
1. **다학제 전문성**을 제품 전 생애주기에 활용 — 임상 흐름에서 모델의 위치와 이익·환자 위험을 이해.
2. **좋은 소프트웨어 공학과 보안** 실천 — 데이터 품질·관리, 사이버보안, 위험 관리와 데이터 무결성 문서화.
3. **임상 연구 참가자와 데이터셋이 의도한 환자 집단을 대표** — 나이·성별·인종·민족 같은 특성이 충분히 포함돼 결과가 일반화되고 편향이 관리됨. ([데이터 대표성](#data-representativeness))
4. **학습 데이터셋이 시험 데이터셋과 독립** — 환자·획득 방식·기관 등 의존 요인을 식별해 처리.
5. **참조 데이터셋은 입수 가능한 최선의 방법으로** 구축 — 한계를 이해하고 의도한 집단에 대한 견고성을 지원.
6. **모델 설계가 가용 데이터와 사용 목적에 맞춤** — 과적합·성능 저하·보안 위협 완화, 성능 목표는 임상적 이익과 위험에 근거.
7. **인간-AI 팀의 성능**에 초점 — 사람이 출력을 검토하면 인적 요인과 해석 가능성을 평가해 모델 단독이 아니라 팀을 평가. ([인간-AI 팀 성능](#human-ai-team-performance))
8. **임상적으로 의미 있는 조건에서 성능을 시험으로 입증** — 통계적으로 타당하고 학습 데이터와 독립이며 의도한 집단·중요 하위 집단·임상 환경·교란 요인 반영.
9. **사용자에게 명확하고 핵심적인 정보 제공** — 사용 목적, 하위 집단 성능, 학습·시험 데이터, 허용 입력, 알려진 한계, 업데이트와 우려 보고 경로. ([데이터 격차 공개](#data-gap-disclosure))
10. **배포된 모델 성능을 모니터링하고 재학습 위험을 관리** — 출시 후 재학습에는 과적합·의도치 않은 편향·드리프트에 대한 통제.
- **데이터 품질 관점(해석)**: 3·4·5·8번이 데이터 대표성·독립성·참조 데이터 품질·하위 집단 검증을 요구한다. 이는 [5259-2의 대표성·다양성 특성](#iso-5259-2-additional-characteristics)과 직접 통한다.
- **적용 범위**: 의료기기 규범이지만 다른 고위험 AI의 점검표로도 응용할 수 있다. 법적 요건이 아니라 지침 원칙이라는 점에 유의.

## 그림으로 보기
```mermaid
flowchart TD
  D["데이터<br/>3 대표성 · 4 독립 · 5 참조"] --> M["모델<br/>6 설계 · 7 인간-AI 팀"]
  M --> T["시험<br/>8 임상 조건"]
  T --> U["사용자 정보<br/>9 투명성"]
  U --> P["운영<br/>10 모니터링·재학습 관리"]
  X["1 다학제 · 2 공학·보안"] -.-> D
  X -.-> M
```
```mermaid
flowchart LR
  A["2021.10 FDA·캐나다·MHRA"] --> B["2025.01 IMDRF 최종"]
```

## 예시
- 영상 진단 AI를 한 병원 데이터로만 학습하고 같은 병원 환자로 시험하면 3·4번 위반. 다른 기관·인구 집단의 외부 시험 세트를 확보하고 환자 단위로 분리.
- 교육 소재: 10원칙을 데이터·모델·시험·운영 4칸으로 분류하고 자기 AI 프로젝트에서 빠진 칸을 찾기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| GMLP | 의료 AI 개발 지침 원칙 10개 |
| GMP | 의약품 제조 품질 관리 기준 |
| [5259-2](#iso-5259-2-additional-characteristics) | 일반 AI·ML 데이터 품질 특성 |
| [AI 사용 제외 조건](#exclusion-criteria-ai-use) | 9번(사용자 정보)에서 요구하는 한계 명시의 한 가지 |

## 더 읽을거리
- [GOV.UK: Good machine learning practice for medical device development: guiding principles](https://www.gov.uk/government/publications/good-machine-learning-practice-for-medical-device-development-guiding-principles/good-machine-learning-practice-for-medical-device-development-guiding-principles) — 2021년 10원칙(직접 읽음).
- [FDA: GMLP guiding principles](http://www.fda.gov/medical-devices/artificial-intelligence-enabled-medical-devices/good-machine-learning-practice-medical-device-development-guiding-principles) — 2021년 10월·2025년 1월 연혁(직접 읽음, 원칙 본문은 PDF 링크).
