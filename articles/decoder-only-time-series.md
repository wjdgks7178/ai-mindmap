# 디코더 전용 시계열 모델

> LLM처럼 **디코더만 쌓은 트랜스포머**가 시계열 패치를 입력으로 받아 다음 패치를 예측하도록 사전학습한 구조. TimesFM이 대표 사례다.

## 쉽게 말하면
소설의 앞부분을 읽고 다음 문단을 이어 쓰는 작가처럼, 과거 구간을 보고 다음 구간을 이어 쓰는 모델이다. 문장 대신 숫자 묶음을 이어 쓴다.

## 자세히
- **TimesFM**(Google, arXiv 2310.10688): "patched-decoder style attention model"을 대규모 시계열 코퍼스로 사전학습. 별도 학습 없이(제로샷) 여러 공개 데이터에서 데이터셋별로 학습한 최신 지도 모델에 근접한 정확도를 보였다. 다양한 이력 길이·예측 길이·시간 해상도에서 작동한다.
- **블로그 보충**: 약 200M 파라미터로 현재 LLM보다 훨씬 작다.
- **인코더-디코더와 비교**: Chronos는 T5(인코더-디코더) 기반으로 [양자화 토큰](#quantization-binning)을 쓰고, TimesFM은 연속 값을 패치로 묶는 디코더 전용 구조다(해석).
- **장점**: 기존 LLM 학습 기법을 재사용, 길이 가변. **한계**: 인과 마스크 때문에 미래 정보 없이 앞에서 뒤로만 읽는다.

## 그림으로 보기
```mermaid
flowchart LR
    P["패치 1~n"] --> E["패치 임베딩"] --> T["디코더 트랜스포머 (인과 마스크)"] --> N["다음 패치 예측"]
```
```mermaid
flowchart TD
    A["인코더-디코더 (Chronos/T5)"] --- B["디코더 전용 (TimesFM)"]
```

## 예시
전력 수요 이력을 패치로 쪼개 넣으면 다음 패치(향후 수 시간)를 출력하고, 이를 이어 붙여 더 먼 미래를 만든다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 디코더 전용(TimesFM) | 패치→다음 패치 |
| 인코더-디코더(Chronos) | 토큰화된 값을 인코더가 읽고 디코더가 생성 |
| [입력·출력 패치 길이](#input-vs-output-patch-length) | TimesFM의 핵심 설정 |

## 더 읽을거리
- [A decoder-only foundation model for time-series forecasting (arXiv 2310.10688)](https://arxiv.org/abs/2310.10688) — 논문 초록.
- [Google Research 블로그](https://research.google/blog/a-decoder-only-foundation-model-for-time-series-forecasting/) — 설정과 결과.
