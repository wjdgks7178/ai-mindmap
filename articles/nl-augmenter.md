# NL-Augmenter

> NL-Augmenter는 오타·동의어 교체·문장 변형 같은 **텍스트 변형(transformation)** 과 입력을 특성별로 나누는 **필터(filter)** 를 여러 사람이 GitHub에서 함께 모은 공개 파이썬 라이브러리다(Dhole 외, 2021).

## 쉽게 말하면
자동차 안전 시험장의 "장애물 키트"다. 빗길, 자갈길, 급커브 같은 장애물이 모여 있어서 어떤 차든 같은 장애물을 통과시켜 보고 어디에서 약한지 본다. NL-Augmenter는 언어 모델용 장애물 키트다.

## 자세히
(Dhole 외, 「NL-Augmenter: A Framework for Task-Sensitive Natural Language Augmentation」(arXiv 2112.02721 v2, 2022-10-11)의 초록, 3절 프레임워크, 4절 견고성 분석을 PDF 원문 텍스트로 직접 읽었다. 부록의 개별 변형 목록은 읽지 않았다.)
- **구성(논문)**: 참여형 파이썬 프레임워크로, **변형**(데이터를 고침)과 **필터**(입력을 특성에 따라 나눔, 출력은 불리언)를 모두 지원한다. 논문 시점의 초기 모음은 **변형 117개, 필터 23개**이고 계속 늘어난다. 코드·데이터카드·분석 결과는 GitHub `GEM-benchmark/NL-Augmenter`에 공개된다.
- **형식(논문 Figure 2)**: 참가자는 `SentenceOperation` 같은 인터페이스를 따르는 파이썬 클래스를 쓴다. 이름, 적용 가능한 과제(text classification, text-to-text generation 등), 언어, 변환을 분류하는 키워드(예: lexical, rule-based, possible-meaning-alteration, high-precision)를 선언하고 `generate(sentence)`가 변형 문장들을 반환한다.
- **참여 방식(논문)**: GitHub에서 구현을 제출하면 공저자로 올리는 참여형 워크숍으로 모았다.
- **평가 세트의 세 종류(논문)**: 변형(원본 테스트를 교란: 역번역·오타 등), 부분 모집단(복잡도·길이 등으로 필터링), 데이터 변화(원본과 겹치지 않는 새 테스트 세트).
- **견고성 분석 설정(논문 4.1절)**: SST-2·IMDB(감성), QQP(중복 질문), MNLI(추론) 4개 데이터셋에 각 과제별 허깅페이스 최다 다운로드 모델(roberta-base-SST-2, roberta-base-imdb, roberta-large-mnli, bert-base-uncased-QQP)을 평가. 검증 세트의 무작위 20%에 변형을 적용하고 원본 대비 성능 하락(score variation)과 변형 적용 비율(transformation rate)을 보고했다.
- **결과(논문 4.2절)**: 견고성 시험용으로 설계한 변형은 평균 성능이 9~13.7% 떨어졌다. 증강용으로 설계된 34개 문장 변형도 4~13% 하락해 둘이 비슷했다. **문자·형태 수준 변형이 어휘·구문 변형보다 훨씬 큰 하락**을 냈다. roberta-large-mnli는 문자 수준 변형 평균 31%, 형태 변형 28% 하락, 어휘 변형은 4.4%. `visual_attack_letters`(비슷하게 생긴 문자로 교체)는 SST 모델을 94%→56%, QQP 모델을 92→69, MNLI 모델을 91→47로 떨어뜨려 OCR 텍스트 같은 상황의 위험을 시사한다. "의미 보존이 높다"고 표시된 22개 변형이 "의미가 바뀔 수 있다"고 표시된 20개보다 평균 하락이 큰 놀라운 결과도 있었다.
- **한계(논문)**: 분석은 얕고 변형마다 별도의 분석이 필요하다고 스스로 밝힌다. 의미 보존 표시는 기여자의 주관적 태깅이다.

## 그림으로 보기
```mermaid
flowchart LR
  I["원본 테스트 입력"] --> T["변형: 오타·동의어·역번역 등 117개"]
  I --> F["필터: 복잡도·길이 등 23개"]
  T --> E["변형된 테스트"]
  F --> S["부분 모집단"]
  E --> M["모델 성능 하락 측정"]
  S --> M
```
```mermaid
flowchart TD
  C["변형 클래스"] --> C1["tasks"]
  C --> C2["languages"]
  C --> C3["keywords"]
  C --> C4["generate()"]
```

## 예시
- 고객 리뷰 분류 모델에 오타 변형을 20% 적용하고 정확도 변화를 본다. 문자 수준 변형에서 크게 떨어진다면 입력 정규화 단계를 추가한다.
- OCR 문서 처리: `visual_attack_letters` 같은 변형으로 모델이 OCR 오류 문자에 얼마나 약한지 확인한다.
- 교육 소재: 문장에 오타를 넣어 AI 답이 얼마나 흔들리는지 직접 확인하는 실습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| NL-Augmenter | 변형·필터를 모은 라이브러리(자동, 대규모) |
| [대조 세트](#contrast-sets) | 수작업으로 만든 정답이 바뀌는 최소 쌍 |
| [불변과 등변 평가](#invariance-vs-equivariance) | 변형 후 출력 관계를 검사하는 시험 방식 |
| [ImageNet-C·ImageNet-P](#imagenet-c-p) | 이미지 쪽 합성 손상 벤치마크 |

## 더 읽을거리
- [NL-Augmenter (arXiv 2112.02721)](https://arxiv.org/abs/2112.02721) — 프레임워크, 117 변형·23 필터, 견고성 분석(원문 직접 읽음).
- [GEM-benchmark/NL-Augmenter (GitHub)](https://github.com/GEM-benchmark/NL-Augmenter) — 논문이 공개 저장소로 안내(저장소는 직접 열지 않음).
