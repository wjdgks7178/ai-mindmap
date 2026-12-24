# TimesFM

> Google Research의 **디코더 전용 시계열 파운데이션 모델**. 패치 단위로 읽고 쓰며, 학습 없이(제로샷) 여러 시계열을 예측한다. 저장소 README 기준 2.5(2025-09)까지 가중치는 Apache-2.0, 3.0은 비상업 라이선스다.

## 쉽게 말하면
LLM이 문장의 다음 단어를 맞히듯, TimesFM은 시계열의 "다음 묶음"을 맞힌다. 숫자를 한 점씩이 아니라 여러 점을 한 덩어리(패치)로 읽어, 긴 과거도 빨리 훑고 미래도 덩어리째 내놓는다.

## 자세히
(GitHub `google-research/timesfm` README와 Hugging Face `timesfm-2.5-200m-pytorch` 카드를 열어 확인. 3.0 내용은 README의 주장이며 직접 실행하지 못했다)
- **구조**: 디코더 전용 트랜스포머 + 패치 입력. 출력 패치를 입력보다 길게 해 자기회귀 단계를 줄인다([입력·출력 패치 길이](#input-vs-output-patch-length)).
- **2.5(2025-09-15)**: 파라미터 500M(2.0) → **200M**, 문맥 2,048 → **16k**, 선택적 30M **분위수 헤드**로 최대 1k 예측 길이까지 연속 분위수 예측, `frequency` 지시자 제거. 2025-10-29에 XReg로 **공변량** 지원. 모델 카드 출력은 평균+10~90% 분위수.
- **2026년 갱신(README)**: 2026-03-19 AGENTS·SKILL.md 추가, 2026-04-09 **LoRA 파인튜닝** 예제, 2026-08 **3.0** 공개(네이티브 다변량·과거/미래 공변량, MLX·BigQuery `AI.FORECAST` 백엔드, fev-bench·TIME·GIFT-Eval 상위 주장).
- **라이선스 주의**: 코드는 Apache-2.0, 2.5까지 가중치도 Apache-2.0. **3.0 가중치는 "비상업·비프로덕션" 전용**이고 상업 사용은 BigQuery ML 같은 Google Cloud 서비스로만 허용된다고 README가 밝힌다.
- **사용 예(2.5 카드)**: 소스 설치 후 `TimesFM_2p5_200M_torch.from_pretrained(...)`, `ForecastConfig`로 컴파일 후 `model.forecast(horizon=12, inputs=[...])`. 카드는 공식 지원 제품이 아니라고 덧붙인다.
- **Chronos와 비교(해석)**: Chronos는 값을 토큰으로 양자화해 분류하고, TimesFM은 연속 값을 패치로 임베딩해 회귀한다.

## 그림으로 보기
```mermaid
flowchart LR
    A["과거 시계열"] --> B["패치로 묶기"]
    B --> C["패치 임베딩"]
    C --> D["디코더 트랜스포머"]
    D --> E["출력 패치<br/>미래 여러 점"]
    E --> F["필요하면 되먹임"]
```
```mermaid
flowchart TD
    V1["2.0<br/>500M·문맥 2k"] --> V25["2.5<br/>200M·16k·분위수"]
    V25 --> V3["3.0<br/>다변량·공변량·라이선스 제한"]
```

## 예시
```python
import timesfm, numpy as np
model = timesfm.TimesFM_2p5_200M_torch.from_pretrained("google/timesfm-2.5-200m-pytorch")
model.compile(timesfm.ForecastConfig(max_context=1024, max_horizon=256,
              use_continuous_quantile_head=True))
point, q = model.forecast(horizon=12, inputs=[np.sin(np.linspace(0, 24, 72))])
```
(카드 예시를 줄인 것. 직접 실행은 하지 않았다.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| TimesFM | 디코더 전용, 연속 값 패치, 출력 패치 길게 |
| [Chronos-3](#chronos-3) | 인코더 계열, 그룹 어텐션·공변량 |
| 지역 모델 | 시계열마다 적합([파운데이션 vs 지역](#foundation-vs-local-models)) |

## 더 읽을거리
- [google-research/timesfm](https://github.com/google-research/timesfm) — 버전 이력·라이선스·사용법.
- [timesfm-2.5-200m-pytorch (Hugging Face)](https://huggingface.co/google/timesfm-2.5-200m-pytorch) — 2.5 설정·예시.
