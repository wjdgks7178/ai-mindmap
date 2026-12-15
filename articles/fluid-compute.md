# Fluid compute

> **Fluid compute**는 Vercel Functions의 실행 모델로, **하나의 함수 인스턴스가 여러 요청을 동시에 처리**하게 해 콜드 스타트와 비용을 줄이는, 서버리스와 서버의 중간 방식이다.

## 쉽게 말하면
전통 서버리스는 손님 한 명마다 직원 한 명을 새로 불러 일을 시키는 것과 같다. Fluid compute는 이미 와 있는 직원이 전화 응대를 기다리는 짬에 다른 손님도 함께 받는 방식이다. 기다리는 시간이 긴 일(외부 API 호출)에서 특히 효율이 좋다.

## 자세히
(Vercel 공식 Fluid compute 문서, 갱신 2026-08-24 확인 — 벤더 문서, 플랜·수치는 수시로 변경)
- **핵심 특징**
  - **최적화된 동시성**: 한 인스턴스가 여러 호출을 처리. Node.js와 Python 런타임. AI 앱의 임베딩 조회·벡터 DB 질의·외부 API 호출처럼 **I/O 대기가 큰 작업**에 유리(문서 설명).
  - **동적 확장**: 확장 전에 기존 자원을 먼저 활용.
  - **백그라운드 처리**: 응답 후에도 `waitUntil`로 로깅·분석 같은 작업 계속.
  - **콜드 스타트 완화**: 자동 바이트코드 최적화(Node.js 20+, **프로덕션 환경만**, 첫 요청은 아직 캐시 전)와 프로덕션 함수 사전 워밍.
  - **격리**: microVM을 호출마다 쓰지 않고 **같은 프로세스를 여러 호출이 공유**. 처리되지 않은 예외가 나면 오류를 기록하고 현재 요청이 끝난 뒤 프로세스를 멈춰 다른 요청에 영향을 주지 않도록 한다. → 전역 변수가 요청 간 **공유될 수 있다**는 점에 주의(일반 지식).
- **켜기**: 2025-04-23부터 새 프로젝트는 **기본 활성화**. 대시보드 Functions 설정 또는 `vercel.json`의 `"fluid": true`.
- **지원 런타임**: Node.js, Python, Edge, Bun, Rust.
- **플랜별 기본값**(문서 표): 기본 최대 실행 시간 300초, Pro·Enterprise는 최대 800초, 확장 최대 1,800초는 베타. 멀티 리전 함수는 Pro 최대 3곳(이 페이지 표), 지역 페이지에는 Pro 5곳이라고 되어 있어 **문서 간 수치가 다르니 현재 문서에서 확인**할 것.
- **요금**: active CPU·프로비저닝 메모리·호출 수 기준(상세는 요금 문서).
- 무제한 실행이 필요하면 Workflows 같은 별도 기능(문서 언급).

## 그림으로 보기
```mermaid
flowchart LR
  subgraph 전통["전통 서버리스"]
    R1["요청1"] --> I1["인스턴스 A"]
    R2["요청2"] --> I2["인스턴스 B"]
    R3["요청3"] --> I3["인스턴스 C"]
  end
  subgraph Fluid["Fluid compute"]
    Q1["요청1"] --> J["인스턴스 A"]
    Q2["요청2"] --> J
    Q3["요청3"] --> J
  end
```
```mermaid
sequenceDiagram
  participant U as 사용자
  participant F as 함수 인스턴스
  participant API as 외부 AI API
  U->>F: 요청1
  F->>API: 호출 (대기)
  U->>F: 요청2 (같은 인스턴스가 처리)
  API-->>F: 응답1
  F-->>U: 결과1
  F->>F: waitUntil: 로깅
```

## 예시
```json
{
  "$schema": "https://openapi.vercel.sh/vercel.json",
  "fluid": true
}
```
- 챗봇 API가 LLM 응답을 기다리는 동안 다른 사용자 요청도 같은 인스턴스가 받는다.
- 주의: 전역에 사용자 정보를 저장하는 코드는 요청 간에 섞일 수 있으니 요청별 변수만 쓴다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 전통 서버리스 | 호출당 격리 인스턴스, 콜드 스타트 부담 |
| Fluid compute | 인스턴스 내 동시 처리, 요금은 active CPU 기준 |
| 상시 서버 | 항상 켜 둠, 확장·관리 부담 |
| [서버리스 함수](#serverless-functions) | 상위 개념 |
| [함수 지역과 지연](#function-region-latency) | 같이 조정하는 설정 |

## 더 읽을거리
- [Fluid compute (Vercel Docs)](https://vercel.com/docs/fluid-compute) — 동시성·격리·기본값.
