# 데이터 자산 카탈로그 등록

> 데이터 자산을 카탈로그에 **등록하고 설명(메타데이터)을 붙이고 보안 등급을 매기는** 일이다. 조직에 어떤 데이터가 있고 누가 책임지며 어디까지 쓸 수 있는지를 찾을 수 있게 만든다. 기관에 따라 데이터 보관 책임자(custodian)의 책임으로 둔다.

## 쉽게 말하면
도서관이 책을 사 오면 청구기호를 붙여 장서 목록에 올려야 이용자가 찾는다. 목록에 없는 책은 있어도 없는 것과 같다. 데이터도 카탈로그에 등록돼야 비로소 "조직의 자산"으로 관리된다.

## 자세히
- **책임 소재(NSW 정의, 기존 글에서 확인)**: NSW 정부 구도에서 데이터 보관 책임자(Responsible Executive)는 **자산을 카탈로그에 등록·문서화하고 정보보안 등급을 지정**한다([데이터 보관 책임자](#data-custodian)). 기관마다 이름·권한이 다르다.
- **무엇을 기록하나 — W3C DCAT 3(2024-08-22 권고, 직접 읽음)**: 웹에 데이터 카탈로그를 게시하기 위한 RDF 어휘로 **카탈로그 간 상호운용**을 목표로 한다.
  - 핵심 클래스: Catalog(메타데이터 모음), Resource, **Dataset**(한 주체가 발행·관리하는 데이터 모음), **Distribution**(내려받을 수 있는 형태), **DataService**(API), DatasetSeries, CatalogRecord(등록 시점·등록자).
  - 핵심 속성: 식별·설명(title, description, keyword, identifier, theme), 출처·연락처(publisher, creator, contact point), 권리(license, access rights), 날짜(issued, modified), 범위(공간·시간·해상도), 접근(distribution, access URL, download URL, landing page).
  - 목적: 데이터셋을 더 잘 찾게 하고 공통 모델로 카탈로그 간 **연합 검색**을 가능하게 한다.
- **등록 시 체크 항목(제안)**: ① 고유 식별자 ② 설명·키워드 ③ **오너·스튜어드·보관 책임자** ④ **보안 등급** ⑤ 허용 용도·라이선스 ⑥ 갱신 주기·최신 갱신일 ⑦ 품질 지표·데이터 카드 링크 ⑧ 접근 방법.
- **운영 주의**: 등록이 일회성 행사로 끝나면 카탈로그가 낡는다. 만든 사람이 등록하게 하고([생성 시점 메타데이터 기록](#metadata-by-creator)), 갱신일·담당자 유효성을 정기 점검한다. 보안 등급은 내용이 아니라 *유출 시 영향*을 기준으로 정하며 등급별 취급 규칙을 문서화한다.

## 그림으로 보기
```mermaid
flowchart LR
  D["데이터 자산"] --> R["카탈로그 등록"]
  R --> M["메타데이터<br/>설명·출처·권리·날짜"]
  R --> G["보안 등급"]
  R --> O["책임자: 오너·스튜어드"]
  M --> F["검색·발견"]
```
```mermaid
flowchart TD
  C["Catalog"] --> DS["Dataset"]
  DS --> DI["Distribution<br/>파일·다운로드"]
  C --> SV["DataService<br/>API"]
  C --> CR["CatalogRecord<br/>등록 이력"]
```

## 예시
```yaml
id: ds-orders-2026
title: 주문 거래 월 집계
steward: sales-data-team
security_level: internal
license: internal-use-only
modified: 2026-12-20
card: https://wiki.example/cards/orders
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 데이터 카탈로그 | 자산 목록·메타데이터 검색 |
| 데이터 카드 | 개별 데이터셋 설명 문서 |
| 데이터 사전 | 필드 정의 |
| DCAT | 카탈로그 상호운용용 웹 어휘(표준) |

## 더 읽을거리
- [W3C DCAT v3](https://www.w3.org/TR/vocab-dcat-3/) — 클래스·속성·목적(직접 읽음, 앞부분).
- 이 지도의 [데이터 보관 책임자](#data-custodian) 글 — NSW 정의의 카탈로그 책임.
