# 오픈 모델 자체 호스팅

> 내려받은 **오픈 가중치 모델을 내 PC나 서버에 올려 직접 돌리는 것**이다. 데이터가 밖으로 나가지 않고 호출당 요금이 없는 대신, 하드웨어·운영·보안·라이선스 준수는 내가 책임진다.

## 쉽게 말하면
외식(API)과 집밥(자체 호스팅)의 차이다. 집밥은 재료·조리 기구를 마련하고 설거지도 해야 하지만, 레시피와 재료가 집 밖으로 안 나가고 먹는 만큼 돈이 더 들지 않는다. 주방을 못 갖췄다면 외식이 더 싸다.

## 자세히
(2026-12-19, vLLM 공식 Quickstart와 Ollama GitHub README를 열어 읽고 정리. 메모리 계산은 일반 산술이며 공식 문서에서 확인한 값이 아니다)
- **대표 도구 두 갈래**
  - **Ollama**: 설치 한 줄(macOS·Linux `curl … | sh`, Windows PowerShell) 후 `ollama run <모델>`로 바로 대화한다(README 예시는 gemma4). 모델 목록은 ollama.com/library, REST 호출 예시는 `http://localhost:11434/api/chat`. 개인 PC·실험용에 알맞다.
  - **vLLM**: 서버용 추론 엔진. NVIDIA GPU·Linux·Python 3.11~3.14 기준으로 `uv pip install vllm --torch-backend=auto`, `vllm download-kernels`(시작 시 수분의 컴파일을 줄임) 후 `vllm serve Qwen/Qwen2.5-1.5B-Instruct`로 **OpenAI 호환 서버**(`http://localhost:8000/v1/chat/completions` 등)를 연다. 한 서버가 한 모델을 호스팅하고, `--api-key`로 키를 요구할 수 있다. 오프라인 배치는 `LLM(...).generate(...)`이며 채팅 모델은 템플릿을 직접 적용하거나 `llm.chat`을 쓴다.
- **하드웨어 어림(제안)**: 필요한 메모리 ≈ 파라미터 수 × 파라미터당 바이트 + KV 캐시 등 여유. 7B 모델은 16비트면 약 14GB, 4비트 양자화면 약 3.5~4GB 정도를 가중치로 쓴다(여유분 별도). 문서에서 확인한 GPU 요구량은 없으므로 모델 카드와 직접 시험으로 확인한다.
- **자체 호스팅 체크리스트(제안)**
  1. **라이선스**: 상업 이용·규모·이름 규칙·사용 제한 확인 → [버전별 조건 변화](#license-version-changes).
  2. **보안**: 서버를 인터넷에 열지 말고 내부망·API 키·접근 제어, 모델·도구 공급망(가중치 출처) 확인.
  3. **운영**: 업데이트, 모니터링, 장애 시 폴백(클라우드 API로 우회).
  4. **비용**: GPU 구매·전기·인건비 vs API 사용료. 사용량이 적으면 API가 싸다 → [CapEx vs OpEx](#capex-vs-opex).
  5. **품질**: 같은 급의 호스팅 API와 비교(작은 모델은 능력 한계 있음).
- **언제 맞나**: 민감 데이터 처리, 오프라인 환경, 사용량이 많고 안정적일 때, 모델을 직접 수정·미세조정할 때.

## 그림으로 보기
```mermaid
flowchart TD
    W["오픈 가중치 내려받기"] --> E["추론 엔진<br/>Ollama·vLLM·llama.cpp"]
    E --> S["로컬 API 서버"]
    S --> A["내 앱·에이전트"]
    S --> K["API 키·내부망 접근 제어"]
```
```mermaid
flowchart LR
    Q{"선택"} -->|"민감 데이터·대량·수정 필요"| H["자체 호스팅"]
    Q -->|"소량·최신 성능 필요·운영 인력 없음"| C["클라우드 API"]
```

## 예시
- `vllm serve …` 후 기존 OpenAI SDK 코드의 `base_url`만 `http://localhost:8000/v1`로 바꿔 같은 코드로 로컬 모델을 호출.
- 교육 포인트: "내 데이터가 어디로 가는가"를 기준으로 클라우드/로컬을 고르는 의사결정 연습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 자체 호스팅 | 내 장비에서 직접 실행 |
| 호스팅 API | 제공사 서버에서 실행(종량제) |
| [오픈 가중치](#open-weights) | 호스팅할 수 있는 가중치가 공개된 모델 |
| [llama.cpp](#llama-cpp) | CPU·소형 GPU 중심의 경량 추론 엔진 |
| [오픈 모델 사용 제한](#usage-restrictions-open-models) | 라이선스상 규모·용도 조건 |

## 더 읽을거리
- [vLLM Quickstart](https://docs.vllm.ai/en/latest/getting_started/quickstart.html) — 설치, `vllm serve`, OpenAI 호환 서버.
- [Ollama (GitHub)](https://github.com/ollama/ollama) — 설치와 `ollama run`, REST API.
