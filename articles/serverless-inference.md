# 서버리스 추론

> **내 서버나 GPU를 직접 띄우지 않고, 공급자의 공유 용량에 요청을 보내 쓴 만큼(보통 토큰당)만 내는 추론 방식**. 준비·확장·장애 대응을 공급자가 맡아 시작이 쉽지만, 속도 제한·공급자 의존·(일부 구조에서는) 콜드 스타트를 감수해야 한다.

## 쉽게 말하면
**택시와 자가용**의 차이다. 자가용(전용 GPU)은 쓰지 않아도 주차비·보험이 들고 차를 직접 관리해야 한다. 택시(서버리스)는 필요할 때 부르고 탄 만큼만 낸다. 단, 러시아워에는 배차가 느릴 수 있고 요금제는 택시 회사가 정한다.

## 자세히
(Hugging Face *Inference Providers*·*Inference Endpoints autoscaling* 문서, 직접 읽음)
- **서버리스의 모습(Inference Providers)**: 하나의 토큰·하나의 API로 여러 공급자(Cerebras·Fireworks·Together AI·Replicate 등)가 서빙하는 오픈 모델을 호출한다. **종량제(pay-as-you-go)**이며 공급자 가격에 **추가 마진이 없다**고 한다. 요청은 모델을 서빙하는 공급자로 가고 장애·속도 제한이면 **다른 공급자로 자동 전환**된다. 모델 이름 뒤에 `:fastest`(처리량 최고)·`:cheapest`(최저 가격)·공급자 이름을 붙여 선택 정책을 바꿀 수 있고, OpenAI 호환 엔드포인트(`router.huggingface.co/v1`)라 기존 코드의 base URL만 바꿔 쓸 수 있다.
- **전용(dedicated) 엔드포인트와 비교**: 같은 서비스의 Inference Endpoints는 **내 전용 복제본**을 띄우는 방식이다. 하드웨어 사용률 80%에서 복제본을 늘리고(GPU는 1분 평균, 확장 판단 1분마다·축소 판단 2분마다), **15분간 요청이 없으면 0으로 축소**(scale-to-zero)할 수 있다. 0에서 첫 요청은 **콜드 스타트**이며 새 복제본이 뜨는 동안 **502 Bad Gateway**를 돌려주고 **요청 대기열이 없어** 클라이언트가 큐와 재시도를 구현하라고 권한다([콜드 스타트](#cold-start)).
- **트레이드오프(해석)**
  | 항목 | 서버리스(공유) | 전용·예약 |
  |---|---|---|
  | 비용 구조 | 쓴 만큼, 유휴 비용 없음 | 켜 둔 시간만큼(유휴도 과금) |
  | 지연 | 공급자·시간대에 따라 변동 | 안정적 |
  | 제어 | 모델·설정 선택 제한 | 모델·미세조정본·런타임 제어 |
  | 데이터 | 외부 공급자에 전송(약관·지역 확인) | 환경을 직접 통제 |
- **언제 쓰나(해석)**: 트래픽이 들쭉날쭉한 시제품·내부 도구·여러 모델 비교에 적합. 상시 대량 트래픽·엄격한 지연·규제 데이터는 전용·예약 용량이 낫다([예약 용량](#reserved-capacity)).
- **주의**: 공급자 가격·한도·정책은 자주 바뀌므로 계약 전 최신 문서를 확인한다. 속도 제한(429)에 대비해 **재시도·백오프**와 대체 공급자를 설계한다.

## 그림으로 보기
```mermaid
flowchart LR
    A["내 앱"] --> R["라우터/게이트웨이"]
    R --> P1["공급자 A"]
    R --> P2["공급자 B"]
    P1 -.장애·제한.-> P2
```
```mermaid
flowchart TD
    Q["트래픽 특성"] --> Q1["들쭉날쭉·시제품 → 서버리스"]
    Q --> Q2["상시·지연 민감 → 전용·예약"]
    Q --> Q3["규제 데이터 → 직접 통제"]
```

## 예시
```python
from openai import OpenAI
client = OpenAI(base_url="https://router.huggingface.co/v1", api_key=os.environ["HF_TOKEN"])
resp = client.chat.completions.create(
    model="deepseek-ai/DeepSeek-R1:cheapest",     # 가장 싼 공급자로 라우팅
    messages=[{"role": "user", "content": "회의록 요약해 줘"}])
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [콜드 스타트](#cold-start) | 서버리스·scale-to-zero 구조의 대표 지연 |
| [예약 용량](#reserved-capacity) | 약정으로 상시 확보. 유휴 비용이 있으나 지연·가격 안정 |
| [LLM 라우터](#llm-router) | 질문별 모델 선택. 서버리스는 공급자 선택·과금 방식 |
| [배치 API](#batch-api) | 비실시간 대량 처리 할인. 서버리스는 실시간 종량제 |

## 더 읽을거리
- [Hugging Face: Inference Providers](https://huggingface.co/docs/inference-providers/index) — 종량제·무마진·자동 전환·선택 정책(직접 읽음).
- [Hugging Face: Inference Endpoints 자동 확장](https://huggingface.co/docs/inference-endpoints/autoscaling) — scale-to-zero·콜드 스타트·502(직접 읽음).
