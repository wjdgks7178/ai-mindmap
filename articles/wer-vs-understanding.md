# WER과 이해의 차이

> 단어 오류율(WER)이 낮다고 해서 그 음성 인식 결과를 받은 시스템이 **의미를 더 잘 이해한다는 보장은 없다.** WER은 글자 그대로의 일치만 보고, 오류의 의미상 무게는 가리지 않는다.

## 쉽게 말하면
"이건 고양이야"를 받아적을 때 "이건 **그** 고양이야"라고 쓴 사람과 "이건 **고래**야"라고 쓴 사람은 둘 다 한 단어를 틀렸다. WER 점수는 똑같지만 뜻은 앞사람이 거의 맞고 뒷사람은 완전히 달라진다. 채점표는 틀린 개수만 세기 때문이다.

## 자세히
- **WER의 구조적 한계**: 단어 편집 거리라 치환·삽입·삭제를 모두 같은 무게로 센다(Wikipedia). 위키는 "WER이 낮다고 언어 이해가 좋아지는 것은 아니다"라는 Microsoft Research 연구도 소개한다.
- **Facebook AI, Semantic Distance(Kim 외, 2021, arXiv 2104.02138)**: 참조 "This is a cat"에 대해 "This is the cat"과 "This is a cap"은 WER이 같은(치환 1개) 값이지만 하류 NLU 시스템은 앞의 것을 선호한다고 든다. 제안은 **SemDist** — 정답과 인식 결과를 RoBERTa 문장 임베딩으로 바꿔 임베딩 공간의 거리로 재는 것. 의도 인식·의미 파싱·개체명 인식 같은 하류 작업에서 효과를 보였다고 주장(논문 초록).
- **오래된 증거**: Microsoft Research, Wang·Acero·Chelba(2003, "Is word error rate a good indicator for spoken language understanding accuracy") — 인식 모델의 WER이 더 나빠도 이해 오류가 줄 수 있다는 실험. 구체 수치는 2차 요약만 확인(원문 PDF 미열람).
- **대안 지표**: 개체명 오류율(EER)·불용어 제거 WER·정보 보존량(WIP)·SemDist, 또는 하류 과제 정확도(슬롯 F1 등)를 직접 측정.
- **LLM 시대의 의미**: 음성→텍스트→LLM으로 이어지는 캐스케이드에선 숫자·이름·부정어 오류가 치명적이고, 조사·군더더기 오류는 거의 무해하다. 그래서 WER 하나로 모델을 고르면 위험하다. 

## 그림으로 보기
```mermaid
flowchart LR
    R["정답: 이건 고양이야"] --> A["인식 A: 이건 그 고양이야<br/>치환 1"]
    R --> B["인식 B: 이건 고래야<br/>치환 1"]
    A --> W["WER 같음"]
    B --> W
    A --> U["이해: 거의 유지"]
    B --> V["이해: 의미 붕괴"]
```
```mermaid
flowchart LR
    X["인식 결과"] --> Y["하류 작업<br/>의도·슬롯·QA"]
    Y --> Z["진짜 목표: 작업 정확도"]
    X -.->|WER은 여기 못 봄| Z
```

## 예시
콜센터 STT 평가에서 모델 A(WER 8%)는 숫자(전화번호·금액)를 자주 틀리고 모델 B(WER 10%)는 조사만 틀린다면, 주문 처리 정확도는 B가 더 높을 수 있다. 그래서 WER과 함께 "핵심 개체 정확도"를 같이 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [WER](#wer) | 문자 그대로 일치. 의미 무게 없음 |
| [CER](#cer) | 글자 단위. 마찬가지로 의미 무시 |
| SemDist | 문장 임베딩 거리로 의미 차이를 반영 |
| 하류 과제 지표 | 의도 정확도·슬롯 F1처럼 실제 목적 기준 |

## 더 읽을거리
- [Semantic Distance: A New Metric for ASR Performance Analysis (arXiv 2104.02138)](https://arxiv.org/pdf/2104.02138) — 초록·서론 열어서 읽음
- [Word error rate — Wikipedia](https://en.wikipedia.org/wiki/Word_error_rate) — WER의 한계 목록
- [Wang·Acero·Chelba 2003, Microsoft Research](https://www.microsoft.com/en-us/research/wp-content/uploads/2003/01/2003-wang-acero-chelba-asru.pdf) — 원문 미열람(검색 결과로만 확인)
