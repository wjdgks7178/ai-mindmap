# 서빙 부하 시험

> LLM 서버에 **동시 요청 수·요청 속도를 단계적으로 올려 보내며 처리량과 지연(TTFT·ITL)이 어떻게 변하는지 재는** 시험. 서비스를 열기 전에 "몇 명까지 쾌적한가"를 숫자로 알게 해 준다.

## 쉽게 말하면
식당을 열기 전에 손님이 1명, 10명, 50명 올 때 음식이 나오는 시간을 재 보는 리허설이다. 몇 명부터 주문이 밀리는지 알아야 직원(GPU)을 얼마나 둘지 정한다.

## 자세히
(vLLM 공식 문서의 벤치마크 CLI 페이지를 2026-12-13에 읽었다. 명령과 옵션은 버전에 따라 바뀔 수 있다.)
- **도구(문서)**: `vllm bench serve`는 실행 중인 vLLM의 OpenAI 호환 서버를 **클라이언트 쪽에서** 벤치마크한다. 문서는 주로 특정 기능 평가와 회귀 시험용이라고 하며, **운영 서버에는 GuideLLM**을 권한다.
- **핵심 옵션(문서)**
  - `--num-prompts`: 보낼 요청 수.
  - `--request-rate`: 목표 초당 요청 수. 기본 `inf`는 **전부 한꺼번에** 보낸다. 유한 값이면 기본적으로 **푸아송 과정**으로 도착시킨다.
  - `--burstiness`: 트래픽 변동성(유한한 request-rate일 때만).
  - `--max-concurrency`: 동시에 처리 중인 요청 상한(기본 무제한).
  - `--dataset-name`: 워크로드 선택(`sharegpt`, `random`, `hf`, `custom`, `spec_bench`).
- **보고 지표(문서)**
  - **TTFT**: 요청 전송부터 첫 스트림 출력까지.
  - **ITL**: 연속된 스트림 출력 사이의 간격(요청 전체로 집계).
  - **TPOT**: 요청별 (종단 지연 − TTFT) ÷ (출력 토큰 수 − 1)을 집계.
  - **처리량**: 요청 처리량, 출력 토큰 처리량, 전체 토큰 처리량, 최대 출력 토큰 처리량.
- **예시 명령(문서)**: 먼저 `vllm serve <model>`로 서버를 띄운 뒤
  ```
  vllm bench serve --backend vllm --model NousResearch/Hermes-3-Llama-3.1-8B \
    --endpoint /v1/completions --dataset-name sharegpt --dataset-path <path> --num-prompts 10
  ```
- **함정(문서)**: 같은 서버에 시드를 바꾸거나 캐시를 초기화하지 않고 반복 실행하면 **프리픽스 캐시 적중**으로 처리량이 부풀려질 수 있다.
- **시험 설계(제안)**: ① 실제 서비스와 비슷한 입력·출력 길이 분포를 쓴다(`random`보다 실로그). ② `--request-rate`나 `--max-concurrency`를 1, 2, 4, 8, … 단계로 올려 곡선을 그린다. ③ 지연 목표(예: TTFT p95 2초)를 넘는 지점이 **서비스 용량**이다. ④ 평균보다 **p95·p99 지연**을 본다. ⑤ [처리량 대 지연](#throughput-vs-latency) 설정(`max_num_batched_tokens` 등)을 바꿔 곡선이 어떻게 이동하는지 비교한다.

## 그림으로 보기
```mermaid
flowchart LR
  G["부하 생성기<br/>request-rate·concurrency 증가"] --> S["LLM 서버 vLLM"]
  S --> M["TTFT·ITL·TPOT·처리량"]
  M --> C["용량 곡선: 지연 목표를 넘는 지점"]
```
```mermaid
flowchart TD
  L["부하 낮음"] --> A["지연 낮음, 처리량 낮음"]
  H["부하 높음"] --> B["처리량 포화, 지연 급증"]
```

## 예시
```bash
vllm serve Qwen/Qwen3-8B &
vllm bench serve --backend vllm --model Qwen/Qwen3-8B \
  --dataset-name random --num-prompts 200 --request-rate 8
```
- request-rate를 2, 4, 8, 16으로 올리며 TTFT p95가 2초를 넘는 지점을 찾아 "이 GPU 한 장의 서비스 용량은 초당 약 N건"이라고 정한다.
- 교육 소재: 같은 서버를 부하 단계별로 측정해 "지연-처리량" 그래프를 직접 그리기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [처리량 대 지연](#throughput-vs-latency) | 트레이드오프 개념. 부하 시험은 그것을 측정하는 방법 |
| [연속 배칭](#continuous-batching) | 서버 내부 스케줄링 기법 |
| 정확도 평가 | 답이 맞는지. 부하 시험은 속도·용량 |
| [배치 API](#batch-api) | 대량 오프라인 처리 서비스 |

## 더 읽을거리
- [vLLM 벤치마크 CLI 문서](https://docs.vllm.ai/en/latest/benchmarking/cli/) — vllm bench serve 옵션과 지표(직접 읽음).
