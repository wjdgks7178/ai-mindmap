# Chronos-Bolt 패치 방식

> Chronos-Bolt는 입력 이력을 **패치(여러 관측값 묶음)** 로 인코더에 넣고, 디코더가 **여러 미래 시점의 분위수를 한 번에** 내는(직접 다단계) 변형이다. 원본 Chronos보다 훨씬 빠르다.

## 쉽게 말하면
원본 Chronos는 한 글자씩 이어 쓰는 필기, Bolt는 한 줄 단위로 읽고 한 번에 한 문단을 답으로 적는 방식이다. 같은 내용을 훨씬 적은 단계로 처리한다.

## 자세히
(amazon-science/chronos-forecasting README 기준)
- **구조**: 과거 맥락을 패치로 나눠 인코더가 처리하고, 디코더가 여러 미래 스텝의 분위수 예측을 직접 출력한다.
- **원본과 차이**: 원본은 스케일링+양자화 토큰 → 교차 엔트로피 → **샘플링으로 경로 생성**([양자화](#quantization-binning)). Bolt는 샘플링 없이 분위수를 바로 낸다.
- **성능(주장 + 릴리스 노트)**: 같은 크기 원본 대비 최대 250배 빠르고 메모리 20배 효율, 오차 약 5% 낮음.
- **모델(2024-11-26 Hugging Face)**: tiny 9M, mini 21M, small 48M, base 205M. 2026년 기준 README의 예제는 후속 Chronos-3(`Chronos3Pipeline`, `chronos-forecasting>=3.0`)를 쓴다.
- **트레이드오프(해석)**: 직접 다단계는 빠르지만 경로(trajectory) 단위 샘플이 아니라 시점별 분위수라 시점 간 상관을 직접 다루기 어렵다.

## 그림으로 보기
```mermaid
flowchart LR
    H["과거 이력"] --> P["패치로 묶기"] --> E["인코더"] --> D["디코더"] --> Q["미래 분위수 한 번에"]
```
```mermaid
flowchart TD
    A["원본 Chronos"] --> A1["토큰 하나씩 생성: 느림"]
    B["Chronos-Bolt"] --> B1["다단계 직접 출력: 빠름"]
```

## 예시
수요 예측에서 향후 24시간의 10·50·90% 분위수를 한 번의 모델 호출로 받아 안전재고를 정한다. 코드는 README의 파이프라인 예제를 따른다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Chronos | 토큰 샘플링 |
| Chronos-Bolt | 패치 + 직접 분위수 |
| [TimesFM 패치 디코더](#timesfm-patched-decoder) | 비슷한 패치 아이디어, 디코더 전용 |

## 더 읽을거리
- [amazon-science/chronos-forecasting](https://github.com/amazon-science/chronos-forecasting) — Bolt 설명과 릴리스.
