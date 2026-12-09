# 스프레드시트를 계보 객체로 등록

> 데이터 파이프라인 중간에 사람이 만지는 엑셀 파일이 끼어 있으면 자동 수집 도구는 그 구간의 계보를 못 본다. 엑셀을 카탈로그의 **객체(파일)** 로 직접 등록하고 **열 단위 매핑**을 손으로 이어 주면 끊긴 계보가 이어진다.

## 쉽게 말하면
택배 추적에서 중간 창고가 전산에 연결되어 있지 않아 "A 창고 출발 → (정보 없음) → B 창고 도착"으로 뜨는 상황이다. 담당자가 그 창고를 추적 시스템에 수동으로 등록해 주면 경로가 끊기지 않는다. 엑셀이 바로 그 창고다.

## 자세히
도구마다 방식은 다르지만 공통 골격은 "객체를 정의 → 객체 사이를 경로로 연결 → 필요하면 열끼리 매핑"이다. 아래는 공식 문서를 열어 확인한 내용이다.
- **Alation 일괄 업로드(베타)**: 관리자가 `bulk_upload_template.xlsx`를 내려받아 채운다. 시트는 두 개 — **Nodes**(Row ID, Object Type, Datasource ID, Fully Qualified Name)와 **Paths**(Row ID, Source Row ID, External ID, Content, Target Row ID). 객체 유형에 `file`·`directory`·`table`·`attribute`(열) 등이 있고 열 이름은 `schema.table.column` 형식이다. 시트·열 구조를 바꾸면 안 되고, 시트당 기본 최대 200행이며 대상 자산이 이미 카탈로그에 있어야 한다.
- **PyApacheAtlas(Microsoft Purview/Apache Atlas)**: 엑셀 템플릿의 **UpdateLineage** 탭이 Process 엔터티로 원천과 대상을 잇고, **ColumnMapping** 탭이 원천 열과 대상 열을 한 행씩 잇는다. Purview의 기본 Process 타입에는 `columnMapping` 속성이 없어 사용자 정의 타입이 필요하다.
- **한계(주의)**: 손으로 만든 계보는 파일이 바뀌어도 자동으로 갱신되지 않는다. 한 데이터 카탈로그 업체 블로그는 수동 지도가 금방 낡는다고 주장하는데, 업체 홍보 글이므로 참고만 한다.
- **운영 팁(일반 원칙)**: 엑셀 객체에 담당자·갱신 주기를 메타데이터로 붙이고, 가능하면 [개방 포맷 내보내기](#open-format-export)로 파이프라인 안에 편입시켜 수동 구간을 줄인다.

## 그림으로 보기
```mermaid
flowchart LR
  DB["원천 DB 테이블"] --> X["엑셀 파일<br/>수동 가공"]
  X --> DW["분석 테이블"]
  X -.->|"자동 수집 불가"| G["계보 끊김"]
```
```mermaid
flowchart TD
  N["Nodes: 객체 정의<br/>파일·테이블·열"] --> P["Paths: 원천→대상 연결"]
  P --> C["열 매핑: 원천 열→대상 열"]
  C --> L["카탈로그에 계보 표시"]
```

## 예시
- 재무팀이 ERP 추출값을 엑셀에서 환율 보정한 뒤 BI에 올린다 → 엑셀을 `file` 객체로 등록하고 `환산금액` 열이 `원화금액`·`환율` 열에서 왔음을 열 매핑으로 기록.
- 교육 소재: 수강생 회사의 "엑셀 거쳐 가는 보고서" 하나를 골라 Nodes/Paths 표를 직접 그려 보기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 스프레드시트 계보 객체 | 수동 구간을 파일 객체로 등록 |
| 자동 계보 수집 | SQL·ETL 로그를 파싱해 자동 생성 |
| [수동 단계로 인한 계보 공백](#lineage-gaps-manual-steps) | 문제 자체. 이 노드는 그 해법 중 하나 |

## 더 읽을거리
- [Alation: Bulk-Upload Lineage](https://docs.alation.com/en/latest/analyst/Lineage/BulkUploadLineage.html) — 엑셀 템플릿 구조와 제한(직접 읽음).
- [PyApacheAtlas Excel Config](https://wjohnson.github.io/pyapacheatlas-docs/latest/readers/excel-config.html) — UpdateLineage·ColumnMapping 탭(직접 읽음).
