# Detoxify 모델 3종

> 오픈소스 독성 댓글 분류기 Detoxify의 세 모델이다. `original`(2018 위키 댓글), `unbiased`(2019 정체성 편향 완화), `multilingual`(2020 다국어)로, 각각 Kaggle Jigsaw 대회 하나에 대응한다.

## 쉽게 말하면
같은 "나쁜 말 감지기"를 세 가지 용도로 맞춘 것이다. 기본형은 영어 욕설을 잡고, 편향 완화형은 특정 집단 이름이 나왔다는 이유만으로 오탐하지 않도록 다듬었고, 다국어형은 여러 언어를 처리한다.

## 자세히
(`unitaryai/detoxify` GitHub README를 2026-11-29에 직접 읽음.)
| 모델 | 기반 모델 | 학습 대회·데이터 | Detoxify 점수 / 상위권 점수 |
|---|---|---|---|
| `original` | bert-base-uncased | 2018 Toxic Comment Classification, 위키 댓글 | 98.64 / 98.86 |
| `unbiased` | roberta-base | 2019 Unintended Bias, Civil Comments(+ 1·2차 대회 데이터로 갱신) | 93.74 / 94.73 |
| `multilingual` | xlm-roberta-base | 2020 Multilingual, 위키+Civil 댓글과 번역 데이터 | 92.11 / 95.36 |
- **점수 의미**: 대회별 지표로, original은 평균 AUC, unbiased·multilingual은 편향을 반영한 대회 지표다(README 표 기준). 상위권은 앙상블이며 이 라이브러리는 사용하기 쉬운 단일 모델을 목표로 한다고 밝힌다.
- **변경 이력**: 2021-09 unbiased 가중치 갱신(93.64→93.74), 2021-10 multilingual 갱신(AUC 89.71→92.11)과 클래스 이름 통일(original의 `identity_hate`→`identity_attack`), 소형 Albert 모델 `original-small`·`unbiased-small`(original-small 평균 AUC 98.28), 2026-10 최신 Python·PyTorch 2.11 대응과 ModernBERT 학습 설정 추가.
- **라벨**: original은 독성·심한 독성·외설·위협·모욕·정체성 공격 등, unbiased·multilingual은 `toxicity`, `severe_toxicity`, `obscene`, `threat`, `insult`, `identity_attack`, `sexual_explicit`을 출력한다.
- **다국어**: 학습 언어 7개(영어·프랑스어·스페인어·이탈리아어·포르투갈어·터키어·러시아어)에서만 테스트해야 한다. README의 언어별 AUC는 이탈리아어 89.18, 프랑스어 89.61, 러시아어 89.81, 포르투갈어 91.00, 스페인어 92.74, 터키어 97.19. 한국어는 목록에 없다.
- **사용**: `pip install detoxify` 후 `Detoxify("original").predict("텍스트")`, GPU는 `device="cuda"`.
- **한계(README)**: 욕설·모욕 단어가 있으면 의도(유머·자기비하)와 무관하게 독성으로 분류될 가능성이 높아 취약 집단에 불리할 수 있다. 연구용, 현실 인구를 반영한 데이터로의 미세조정, 중재자 보조 용도로 쓰라고 권한다.

## 그림으로 보기
```mermaid
flowchart TD
  D["Detoxify"] --> O["original<br/>BERT 2018"]
  D --> U["unbiased<br/>RoBERTa 2019"]
  D --> M["multilingual<br/>XLM-R 2020"]
```
```mermaid
flowchart LR
  T["텍스트"] --> C["Detoxify 모델 선택"]
  C --> S["라벨별 독성 점수"]
  S --> H["임계값 → 검수 또는 제거"]
```

## 예시
- 영어 댓글 모더레이션 보조에는 `unbiased`로 정체성 언급 오탐을 점검. 다국어 서비스는 `multilingual`이지만 한국어는 직접 검증.
- 교육 활용: 같은 문장을 세 모델에 넣어 점수 차이를 비교하는 실습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Detoxify | 독성 댓글 분류(점수) |
| [Llama Guard 분류 체계](#llama-guard-taxonomy) | 대화의 위험 범주 판정 |
| [공개 안전 분류기 대안](#open-safety-classifiers) | 여러 공개 분류기 비교 |

## 더 읽을거리
- [Detoxify README (GitHub)](https://github.com/unitaryai/detoxify) — 모델 표, 라벨, 한계.
