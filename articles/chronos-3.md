# Chronos-3

> Amazon의 시계열 파운데이션 모델 계열의 후속 세대. Hugging Face 모델 카드 기준으로 Chronos-2(2025-10 공개)보다 **문맥 길이 32,768**, **분위수 103개**, **5가지 크기(25M~1.5B)**를 갖췄다.

## 쉽게 말하면
같은 "날씨 예보관"이 해마다 새 판으로 바뀐다고 하자. 첫 판(Chronos)은 숫자를 글자처럼 읽어 한 칸씩 이어 썼고, 둘째 판(Chronos-2)은 여러 센서와 외부 정보(프로모션 일정)를 함께 보게 됐고, 셋째 판(Chronos-3)은 더 긴 기억과 더 촘촘한 확률 눈금, 더 다양한 체급을 갖췄다.

## 자세히
(Amazon Science 블로그, Hugging Face 카드 `amazon/chronos-2`·`amazon/chronos-3-base`를 열어 확인. Chronos-3 카드엔 공개 날짜가 없다)
- **세대 흐름**: Chronos(문맥 512, 예측 64) → Chronos-Bolt(문맥 2,048, 예측 64) → Chronos-2(문맥 8,192, 예측 1,024, 120M) → Chronos-3(문맥 최대 32,768).
- **Chronos-2의 핵심(2025-10-20 블로그)**: 인코더 전용 트랜스포머. 블록마다 **시간 어텐션**(한 시계열 안)과 **그룹 어텐션**(같은 그룹의 여러 시계열을 같은 패치 위치에서 연결)을 번갈아 쓴다. 덕분에 단변량·다변량·공변량(휴일·프로모션 같은 범주형 포함) 예측을 한 모델이 처리한다. 다변량 사전학습 데이터가 부족해 **합성 데이터**로 구조를 만들어 학습했다고 한다. 라이선스 Apache-2.0.
- **Chronos-3 카드의 새 점(카드 기준)**: 분위수 21 → **103개**(0.001~0.999), **집계 예측**(합·최대·최소), **텍스트로 조정(steering)**, 크기 2종 → **5종**(25M~1.5B). 카드의 `base`는 약 473M으로 "큰 모델의 절반 비용에 거의 최고 정확도"라 소개하며 GPU가 필요하다. 미세조정은 Chronos-3에서 "coming soon"이다.
- **카드가 밝힌 점수**(Seasonal Naive 대비 확률 예측 기술점수, 높을수록 좋음): fev-bench 53.1 vs Chronos-2 47.3, GIFT-Eval 56.5 vs 51.5, TIME 48.1 vs 44.4. 모델 제작사 자체 보고라 독립 검증은 아니다.
- **주의**: 카드의 설치 안내(`chronos-forecasting>=3.0`)와 사이드바 코드가 서로 다른 클래스를 쓰는 등 문서가 아직 정리 중으로 보인다.

## 그림으로 보기
```mermaid
flowchart LR
    A["Chronos<br/>문맥 512"] --> B["Chronos-Bolt<br/>문맥 2,048"]
    B --> C["Chronos-2<br/>문맥 8,192·공변량"]
    C --> D["Chronos-3<br/>문맥 32,768·분위수 103"]
```
```mermaid
flowchart TD
    T["시간 어텐션<br/>한 시계열 내부"] --> G["그룹 어텐션<br/>같은 그룹 시계열끼리"]
    G --> T2["시간 어텐션"]
    T2 --> Q["분위수 예측"]
```

## 예시
```python
import pandas as pd
from chronos import Chronos3Pipeline  # 카드 안내: chronos-forecasting>=3.0
pipe = Chronos3Pipeline.from_pretrained("amazon/chronos-3-base", device_map="cuda")
pred = pipe.predict_df(context_df, prediction_length=24,
        quantile_levels=[0.1, 0.5, 0.9],
        id_column="id", timestamp_column="timestamp", target="target")
```
매장별 수요에 프로모션 일정을 공변량으로 주고 24일 앞 10·50·90% 분위수를 얻는 식이다(구조는 카드 예시를 따름, 직접 실행은 GPU 부재로 못 함).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Chronos | 값 토큰화 + 자기회귀 샘플링([샘플링 확률 예측](#probabilistic-sampling-forecast)) |
| Chronos-Bolt | 패치 + 직접 분위수([직접 다단계 예측](#direct-multi-step-forecasting)) |
| Chronos-2 | 그룹 어텐션·공변량, 문맥 8,192 |
| Chronos-3 | 문맥 32,768, 분위수 103, 5종 크기 |

## 더 읽을거리
- [Introducing Chronos-2 (Amazon Science)](https://www.amazon.science/blog/introducing-chronos-2-from-univariate-to-universal-forecasting) — 그룹 어텐션·공변량·벤치마크.
- [amazon/chronos-2 (Hugging Face)](https://huggingface.co/amazon/chronos-2) — 120M, 문맥 8,192, 사용법.
- [amazon/chronos-3-base (Hugging Face)](https://huggingface.co/amazon/chronos-3-base) — Chronos-3 변경점·점수표.
