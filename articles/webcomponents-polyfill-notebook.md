# webcomponents 폴리필과 노트북

> Facets Overview·Dive는 **HTML Import** 방식의 웹 컴포넌트라서, 노트북에서 쓰려면 `webcomponents-lite.js` 폴리필을 먼저 불러와야 하고 Jupyter 경로·protobuf·Chrome 같은 조건이 맞아야 화면이 뜬다.

## 쉽게 말하면
오래된 가전제품을 새 집 콘센트에 꽂으려면 변환 어댑터(폴리필)가 필요하다. HTML Import는 브라우저들이 표준에서 빼 버린 기능이라, 어댑터를 먼저 꽂아 줘야 옛 방식의 부품(Facets 컴포넌트)이 동작한다.

## 자세히
(출처: GitHub PAIR-code/facets README를 열어 확인, 2026-12-05. 노트북 환경을 이 세션에서 띄워 보지는 않았으므로 동작 자체는 직접 검증하지 못했다.)
- **왜 폴리필인가**: README는 두 시각화가 *HTML Import*를 쓰므로 webcomponents 폴리필을 먼저 로드하라고 한다. 예: `<script src="https://cdnjs.cloudflare.com/ajax/libs/webcomponentsjs/1.3.3/webcomponents-lite.js"></script>`.
- **Jupyter에서 Overview**: ① Overview 파이썬 코드가 불러오는 경로를 *커널이 실행되는 위치에 맞게* 수정 ② Protocol Buffers 파이썬 런타임 설치(Jupyter를 pip로 깔았으면 pip, Anaconda면 conda로 같은 도구 사용).
- **Jupyter에서 큰 Dive**: 데이터 전송 한도를 올려 실행 — `jupyter notebook --NotebookApp.iopub_data_rate_limit=10000000`.
- **알려진 제약**: 시각화는 Chrome에서만 동작한다는 이슈가 있고, 저장소는 2024-07-27부로 보관(읽기 전용)이다. 오래된 폴리필 버전(1.3.3)을 쓰는 구조라 최신 브라우저·노트북 환경과의 호환은 직접 확인이 필요하다(추정).
- **앞 단계 주의**: 통계 생성부(`facets-overview` 패키지)는 최신 pandas에서 DataFrame을 그대로 못 받는 문제가 관찰됐다([facets-overview 파이썬 패키지](#facets-overview-python-package)).
- **대안(일반 지식)**: 외부 스크립트 로딩이 막힌 환경에서는 TFDV의 통계 시각화나 정적 표·그래프로 대체한다.

## 그림으로 보기
```mermaid
flowchart TD
  N["Jupyter 노트북"] --> P["webcomponents-lite.js 폴리필 로드"]
  P --> C["HTML Import 컴포넌트 등록"]
  C --> V["Overview·Dive 화면"]
  S["통계 protobuf"] --> V
```
```mermaid
flowchart LR
  A["폴리필 없음"] --> X["컴포넌트가 비어 보임"]
  B["폴리필 + 올바른 경로 + protobuf"] --> OK["화면 표시"]
```

## 예시
```html
<script src="https://cdnjs.cloudflare.com/ajax/libs/webcomponentsjs/1.3.3/webcomponents-lite.js"></script>
```
```bash
pip install facets-overview protobuf
jupyter notebook --NotebookApp.iopub_data_rate_limit=10000000   # 큰 Dive 시각화용
```

## 헷갈리는 것과 비교
| 항목 | 역할 |
|---|---|
| 폴리필(webcomponents-lite) | 브라우저에 없는 HTML Import 기능을 보충 |
| protobuf 런타임 | 통계 직렬화·역직렬화 |
| iopub_data_rate_limit | 노트북이 한 번에 보낼 수 있는 데이터량 |
| [facets-overview 패키지](#facets-overview-python-package) | 통계 계산 쪽 |

## 더 읽을거리
- [PAIR-code/facets (GitHub)](https://github.com/PAIR-code/facets) — 폴리필·Jupyter 설정·알려진 이슈(열어 확인).
