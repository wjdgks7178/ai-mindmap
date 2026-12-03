# Data Docs 배포

> **Data Docs**는 GX의 기대(규칙)와 검증 결과를 **사람이 읽는 HTML 문서**로 만든 것이다. 기본은 내 컴퓨터의 로컬 파일이라, 팀이 보게 하려면 **S3·GCS·Azure Blob 같은 곳에 올려 호스팅**하고 접근을 제한해야 한다.

## 쉽게 말하면
검사 보고서를 내 책상 서랍에만 두면 나만 본다. 사내 게시판에 붙이면 팀이 볼 수 있다. 다만 보고서에 민감한 내용이 있으면 아무나 보는 거리 게시판이 아니라 **사내 출입증이 있어야 보는 게시판**에 붙여야 한다.

## 자세히
(GX 0.18.21 "Data Docs 호스팅·공유" 문서를 직접 읽었다. 최신 GX 문서는 다를 수 있다.)
- **정의(문서)**: Data Docs는 "기대, 검증 결과, 기타 메타데이터를 사람이 읽을 수 있는 문서로 번역"한다. **호스팅 선택지**는 Amazon S3, Azure Blob Storage, Google Cloud Storage(GCS), 로컬 파일 시스템이다.
- **설정 위치(문서)**: `great_expectations.yml`의 `data_docs_sites` 아래에 사이트별로 `class_name: SiteBuilder`, `store_backend`(`TupleS3StoreBackend`·`TupleAzureBlobStoreBackend`·`TupleGCSStoreBackend`·`TupleFilesystemStoreBackend`), `site_index_builder`(`DefaultSiteIndexBuilder`)를 둔다. 원격 사이트 하나만 쓰려면 기본 `local_site` 항목을 지우라고 한다. 선택 설정으로 S3 하위 폴더용 `prefix`, 사설 DNS 접근용 `base_public_path`가 있다.
- **백엔드별 주의(문서)**: **S3**는 버킷을 만들고 버킷 정책을 적용하며 정적 웹사이트 호스팅을 선택적으로 켠다(정책 `Resource`에 `arn:aws:s3:::{사이트}/*` 포함). **Azure**는 연결 문자열을 `config_variables.yml`에 두고 `$web` 컨테이너는 GX가 해석하도록 `$` 앞에 `\`를 쓴다([GX config_variables](#gx-config-variables)). **GCS**는 IP 기반 접근을 권하며 Google App Engine 앱을 배포하는 방식이라고 한다. **로컬 파일 시스템**은 `great_expectations init`의 기본이며 공유하려면 `base_directory`의 디렉터리를 **압축해 배포**한다.
- **빌드·열기(문서)**: `context.build_data_docs()`로 사이트를 만들고, 이름이 있는 사이트는 `site_names=`로 지정한 뒤 `context.open_data_docs(site_name=...)`로 연다.
- **접근 통제 경고(문서)**: Data Docs 사이트에는 **민감한 정보가 들어 있을 수 있어 공개 접근을 허용하면 안 된다.** IP 기반 정책, 방화벽, 네트워크 규칙으로 승인된 사용자만 보게 하라고 한다. 앞 노드에서 본 `partial_unexpected_list`처럼 **실제 데이터 값**이 문서에 보일 수 있기 때문이다([GX 검증 결과 JSON](#gx-validation-result-json)).
- **운영 요령(해석)**: ① CI가 검증 후 `build_data_docs()`로 사이트를 갱신해 호스팅 위치에 올린다([CI에서 GX 실행](#gx-ci-run)) ② 사내 SSO 뒤의 정적 호스팅이나 사내망 한정 접근 ③ 개인정보 열은 결과에서 제외하거나 마스킹 ④ 결과 보존 기간 정책.

## 그림으로 보기
```mermaid
flowchart LR
  V["검증 실행"] --> B["build_data_docs()"]
  B --> L["로컬 HTML"]
  B --> S3["S3 · GCS · Azure Blob 호스팅"]
  S3 --> T["팀원이 브라우저로 열람"]
  S3 -.->|"접근 제한 필수"| AC["IP·방화벽·SSO"]
```
```mermaid
flowchart TD
  D["Data Docs"] --> K{"민감 정보 포함?"}
  K -->|"가능성 있음"| R["공개 금지 · 승인된 사용자만"]
  K -->|"없음"| O["사내 공유"]
```

## 예시
```yaml
# great_expectations.yml (개념 예시)
data_docs_sites:
  team_site:
    class_name: SiteBuilder
    store_backend:
      class_name: TupleS3StoreBackend
      bucket: my-team-data-docs
    site_index_builder:
      class_name: DefaultSiteIndexBuilder
```
```python
context.build_data_docs(site_names=["team_site"])
```
- 업무 장면: 매일 밤 검증 후 팀 사이트를 갱신해 두면 아침에 데이터 담당자가 URL 하나로 어제 검증 결과를 확인한다(접근은 사내망 한정).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Data Docs | 검증 결과·규칙을 읽기 좋게 만든 HTML |
| [검증 결과 JSON](#gx-validation-result-json) | 기계가 읽는 원문 |
| [검증 지표 저장소](#validation-metrics-store) | 결과에서 뽑은 지표 시계열 |
| 로컬 사이트 | 내 컴퓨터에서만 보임 |

## 더 읽을거리
- [Host and share Data Docs (GX 0.18)](https://docs.greatexpectations.io/docs/0.18/oss/guides/setup/configuring_data_docs/host_and_share_data_docs/) — 호스팅 선택지·설정·접근 통제 경고(직접 읽음).
