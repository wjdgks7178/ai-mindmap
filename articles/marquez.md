# Marquez

> OpenLineage 이벤트를 받아 저장하고 데이터 흐름(계보) 그래프로 보여 주는 오픈소스 메타데이터 서비스. OpenLineage의 참조 구현으로 쓰이며, WeWork에서 공개했다.

## 쉽게 말하면
택배 알림(OpenLineage 이벤트)을 받아 모아 두고 "이 물건이 어디서 와서 어디로 갔나" 지도를 보여 주는 물류 관제 화면이다. 알림을 보내는 쪽(작업)과 보는 쪽(사람)을 이어 준다.

## 자세히
Marquez GitHub README(2026-12 열람)에서 확인한 내용이다.
- **역할**: 데이터 생태계의 메타데이터를 수집·집계·시각화한다. 데이터셋이 어떻게 만들어지고 쓰이는지, 작업의 실행 시간과 실행 빈도, 데이터셋의 수명주기를 추적한다.
- **구성 요소**:
  - **API**: 핵심 HTTP API(`api` 모듈)가 메타데이터를 수집한다. 포트 5000, 관리용 포트 5001(`/healthcheck`, `/metrics`).
  - **웹 UI**: `web` 모듈이 계보 그래프와 실행 이력을 `http://localhost:3000`에서 보여 준다.
  - **데이터베이스**: PostgreSQL 14가 필요하고 연결은 `marquez.yml`에서 설정한다.
- **계보 수집**: OpenLineage 이벤트를 Lineage API(OpenAPI 문서의 `/lineage` POST 경로)로 받는다. OpenLineage 연동 도구가 이벤트를 보내게 해도 된다([OpenLineage RunEvent](#openlineage-run-event)).
- **빠른 시작(Docker)**: macOS·Linux는 `./docker/up.sh`, 옵션 `--build`(소스에서 이미지 빌드), `--seed`(샘플 계보 데이터 적재). macOS는 5000번 포트가 예약되어 있어 `./docker/up.sh --api-port 9000`을 쓴다. Windows는 먼저 `git config --global core.autocrlf false` 후 `sh ./docker/up.sh`. Docker 구성의 포트는 3000(UI)·5000(API)·5001(관리)이며 README의 소스 빌드 절에는 8080·8081이 나와 설정에 따라 다르다.
- **AI·데이터 팀에서의 쓰임(일반 해석)**: 학습 데이터셋이 어느 원천에서 왔는지, 어떤 작업이 모델 입력 테이블을 갱신했는지 UI로 추적하고, 실패한 상류 작업이 어떤 하류에 영향을 주는지 본다([데이터 계보](#data-lineage)).
- **주의**: 이 노드는 README 수준이며 실제 설치와 운영(인증, 확장성, 보존)은 직접 실행해 확인한 것이 아니다. 계보의 정확도는 연동이 보내는 이벤트(facet)의 품질에 달려 있다.

## 그림으로 보기
```mermaid
flowchart LR
A["Airflow·Spark·dbt 작업"] -->|"OpenLineage 이벤트 POST /lineage"| B["Marquez API :5000"]
B --> C[("PostgreSQL 14")]
C --> D["Web UI :3000 계보 그래프·실행 이력"]
```

## 예시
```bash
git clone https://github.com/MarquezProject/marquez && cd marquez
./docker/up.sh --seed     # 샘플 계보 데이터와 함께 실행
# 브라우저: http://localhost:3000 (macOS는 --api-port 9000 추가)
```
(README의 명령을 옮긴 것이며 이 환경에서 실행해 보지는 않았다.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Marquez | OpenLineage 이벤트를 저장·조회하는 서버 |
| OpenLineage | 이벤트 형식(사양)과 클라이언트 |
| 데이터 카탈로그 | 사람이 설명을 관리하는 도구(계보 수집은 선택 기능) |
| 로그 수집 | 비정형 텍스트(구조화된 계보 그래프가 아님) |

## 더 읽을거리
- [Marquez (GitHub)](https://github.com/MarquezProject/marquez) — 구성, 빠른 시작, 포트
- [OpenLineage: Run Cycle](https://openlineage.io/docs/spec/run-cycle/) — Marquez가 받는 이벤트의 형식
