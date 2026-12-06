# 범위 일치 평가

> 개체명 인식(NER)에서 예측한 개체의 경계(시작~끝)와 종류가 정답과 **둘 다 정확히** 같을 때만 맞힌 것으로 세는 엄격한 채점 방식. CoNLL 대회에서 굳어진 표준이다.

## 쉽게 말하면
"서울 시청"에 밑줄을 그어야 하는데 "시청"만 그었다면, 비슷하게 맞혔어도 오답이다. 시험 채점에서 답이 완전히 같아야만 점수를 주는 서술형 단답 채점과 같다. 부분 점수가 없어서 엄격하지만 점수의 의미가 분명하다.

## 자세히
- **단위는 토큰이 아니라 개체(chunk)**: B-/I- 태그가 이어진 한 덩어리를 한 개체로 보고, 덩어리 전체가 정답과 같아야 TP다. 경계가 한 토큰만 어긋나도 FP 1개 + FN 1개가 생긴다.
- **지표**: 개체 단위 TP·FP·FN으로 precision, recall, F1을 계산한다. CoNLL은 micro 평균 F1을 쓴다.
- **seqeval 예(공식 README)**: 정답 2개(MISC 3~5, PER 0~1) 중 PER만 맞고 MISC 시작이 한 칸 빠르면 TP=1, FP=1, FN=1 → P=R=F1=0.50. MISC는 0.00, PER는 1.00.
- **기본 모드와 strict 모드**: seqeval 기본은 conlleval 스크립트를 흉내 낸다. `mode='strict', scheme=IOB2`로 바꾸면 태그 규칙을 엄격히 검사한다. 정답 `B-NP I-NP O`에 예측 `I-NP I-NP O`는 기본 모드 F1 1.00, strict(IOB2) 0.00이다. 지원 방식: IOB1·IOB2·IOE1·IOE2는 두 모드, IOBES·BILOU는 strict만.
- **다른 채점과의 구분(nervaluate)**: strict = 경계+종류 일치, exact = 경계만 일치(종류 무시), partial = 경계가 겹치면 부분 인정(종류 무시), 점수 계산에 0.5점을 쓰기도 한다. 서로 다른 방식의 점수는 직접 비교할 수 없다(SeqScore 논문의 지적).
- 주의: 같은 모델도 채점기·태그 방식에 따라 F1이 달라져 논문 간 재현이 어긋난다.

## 그림으로 보기
```mermaid
flowchart TD
    P["예측 개체"] --> B{"경계가 정답과 같은가"}
    B -->|"아니오"| W["오답: FP 1 + FN 1"]
    B -->|"예"| T{"종류가 같은가"}
    T -->|"아니오"| W
    T -->|"예"| OK["정답: TP"]
    OK --> F["precision·recall·F1"]
    W --> F
```

```mermaid
flowchart LR
    S1["엄격 strict<br/>경계+종류"] --> S2["exact<br/>경계만"] --> S3["partial<br/>겹치면 인정"]
```

## 예시
- 문장 "삼성전자 이재용 회장": 정답이 ORG(삼성전자), PER(이재용)이다. 모델이 "삼성전자 이재용"을 하나의 ORG로 뽑으면 둘 다 틀려 TP=0, FP=1, FN=2.
- LLM에 개체를 뽑게 할 때도 같은 채점기를 쓰면 공정한 비교가 된다. 교육에서는 "느슨한 채점이면 점수가 오르는가"를 직접 계산해 보게 하면 평가 설계의 의미가 전달된다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 범위 일치(strict) | 경계·종류 모두 일치해야 정답 |
| 토큰 단위 정확도 | 토큰 하나씩 채점. 점수가 후하게 나옴 |
| partial 채점 | 겹치면 부분 점수 |
| [개체명 인식](#named-entity-recognition) | 과제 자체. 이 노드는 그 채점법 |
| [평가셋](#eval-set) | 정답을 모은 데이터 |

## 더 읽을거리
- [seqeval (GitHub)](https://github.com/chakki-works/seqeval) — 개체 단위 F1, strict 모드, 사용 예.
- [SeqScore (arXiv 2107.14154)](https://arxiv.org/pdf/2107.14154v1) — NER 채점 재현성 문제.
- [nervaluate (GitHub)](https://www.github.com/MantisAI/nervaluate) — strict·exact·partial 채점 구분.
