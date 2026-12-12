# Alpaca식 합성 데이터

> Alpaca는 **Self-Instruct 방식으로 text-davinci-003이 만든 5.2만 개 지시-응답 데이터로 LLaMA 7B를 파인튜닝한 Stanford의 모델**이다. 적은 비용으로 지시 따르는 모델을 만드는 "합성 데이터 레시피"의 원조다.

## 쉽게 말하면
강한 선생님(text-davinci-003)에게 문제와 모범 답안을 5만 개 만들어 달라고 해서, 작은 학생(LLaMA 7B)에게 그걸로 가르친 것이다. **교재 제작비 500달러 미만, 수업료 100달러 미만**이라는 점이 충격이었다.

## 자세히
(Stanford CRFM Alpaca 블로그 직접 읽음, 2023-03-13 글, 2026-12-12 확인.)
- **데이터**: 사람이 쓴 **시드 175쌍**에서 시작해 [Self-Instruct](#self-instruct) 방식으로 OpenAI text-davinci-003이 더 많은 지시·출력을 생성. **5.2만 개**, 데이터 비용 **500달러 미만**.
- **학습**: Hugging Face 학습 프레임워크로 **8×A100(80GB)에서 약 3시간**, 대부분의 클라우드에서 **100달러 미만**.
- **성능(저자 블로그)**: self-instruct 평가 세트의 블라인드 사람 비교에서 Alpaca **90승** 대 text-davinci-003 **89승**.
- **라이선스·제약**: **학술 연구용**으로만, 상업 사용 금지. 이유는 LLaMA의 비상업 라이선스, OpenAI 약관의 경쟁 모델 개발 금지, 안전장치 미흡([합성 데이터와 약관](#synthetic-data-license)).
- **한계**: 환각이 심하고 때로 text-davinci-003보다 더하다. 잘못된 정보·유해 콘텐츠·고정관념을 만들 수 있다(예: 탄자니아 수도를 다르에스살람이라고 오답). 답이 짧은 경향.
- **이후**: 품질 문제를 다룬 [AlpaGasus](#alpagasus), 소량 고품질로 간 [LIMA](#lima)로 이어진다.

## 그림으로 보기
```mermaid
flowchart LR
  S["시드 175쌍"] --> T["text-davinci-003이 5.2만 지시 생성"]
  T --> F["LLaMA 7B 파인튜닝: 8×A100, 3시간"]
  F --> A["Alpaca 7B"]
```
```mermaid
flowchart TD
  C1["데이터 <$500"] --> R["저비용 지시 모델"]
  C2["학습 <$100"] --> R
  R --> L["제약: 연구용·환각"]
```

## 예시
- 사내 연습: 시드 50개 + 강한 모델로 생성 + 소형 오픈 모델 튜닝, 이후 [샘플 검수](#data-review-sampling)로 품질 확인.
- 상용 서비스 용도에는 데이터를 만든 모델의 약관을 반드시 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Alpaca식 | 강한 모델이 만든 합성 지시로 소형 모델 학습(증류와 유사) |
| [Self-Instruct](#self-instruct) | 합성 방법 자체 |
| [LIMA](#lima) | 사람 엄선 1,000개 |
| [지시 튜닝](#instruction-tuning) | 일반 개념 |

## 더 읽을거리
- [Alpaca: A Strong, Replicable Instruction-Following Model — Stanford CRFM](https://crfm.stanford.edu/2023/03/13/alpaca.html) — 데이터·비용·제약·한계, 직접 읽음.
