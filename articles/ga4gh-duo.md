# GA4GH Data Use Ontology (DUO)

> 데이터셋에 **허용된 사용 조건을 표준 코드로 붙여** 연구 목적과 자동으로 맞춰 볼 수 있게 한 GA4GH의 온톨로지. v1.0은 2021-02-23 승인.

## 쉽게 말하면
병원마다 제각각인 동의서 문구를 "연구 목적 일반 허용", "비영리만" 같은 공통 스티커로 바꿔 붙이는 것이다. 스티커가 같으면 컴퓨터가 읽고 대조할 수 있다.

## 자세히
(GA4GH 제품 페이지와 DUO GitHub README를 직접 읽었다.)
- 목적: 동의서 언어의 불일치 때문에 **데이터 접근 위원회(DAC)** 의 승인이 느린 문제를 줄이고, 연구자의 데이터 발견을 돕는다. 개발: GA4GH의 Data Use & Researcher Identities(DURI) 워크스트림.
- 형식: OBO Foundry 원칙을 따르는 OWL 온톨로지. 라이선스 CC BY 4.0.
- 기원: dbGaP 데이터 사용 범주, Dyke 등의 Consent Codes, Woolley 등의 ADA-M 행렬.
- 용어 예: GRU, HMB, DS, NCU, NPU, NMDS, NCTRL. 예시 ID: DUO:0000046 = NCU, DUO:0000015 = NMDS, DUO:0000018 = NPUNCU. DUO_0000005(GRU-CC)는 폐기됨.
- **계층이 중요**: "암 연구" 질의는 폐암 전용 데이터를 가져오지 못하고, "폐암" 질의는 암 데이터를 가져온다.
- 도입 예: All of Us, ELIXIR EGA, TOPMed BioData Catalyst, Human Cell Atlas, BioBank Japan.
- 논문: Lawson 등(2021, Cell Genomics).
- AI 학습 데이터의 용도 제한을 코드로 관리하려는 발상과 연결되지만 DUO 자체는 생의학 중심이다.

## 그림으로 보기
```mermaid
flowchart LR
  C["동의서 문구"] --> T["DUO 용어로 태깅"]
  T --> D["데이터셋 메타데이터"]
  R["연구자의 사용 목적"] --> M["자동 대조"]
  D --> M
  M --> A["접근 승인 보조"]
```

## 예시
유전체 데이터셋에 `NCU`(비영리 사용만) 같은 태그가 붙어 있으면 기업 연구자의 검색 결과에서 자동으로 제외된다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| DUO | 데이터 사용 조건 코드 체계 |
| [기계 판독 용도 일치](#machine-readable-use-matching) | DUO를 이용한 자동 대조 |
| 라이선스(CC 등) | 저작권 이용 조건 |

## 더 읽을거리
- [GA4GH: Data Use Ontology](https://www.ga4gh.org/product/data-use-ontology-duo/) — 직접 읽음.
- [GitHub: EBISPOT/DUO](https://github.com/EBISPOT/DUO) — 직접 읽음.
