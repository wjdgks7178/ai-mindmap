# ROUGE

> 컴퓨터가 쓴 요약을 사람이 쓴 이상적 요약과 겹치는 단위(단어·단어열·단어쌍)의 수로 자동 채점하는 지표 모음. 이름은 Recall-Oriented Understudy for Gisting Evaluation이며 재현율 중심이다(Lin, 2004).

## 쉽게 말하면
모범 요약에 있는 핵심 표현 중 학생 요약이 몇 개나 담았는지 형광펜으로 세는 방식이다. [BLEU](#bleu-score)가 "내가 쓴 말 중 맞는 것"을 본다면 ROUGE는 "정답에 있는 말 중 내가 담은 것"을 본다.

## 자세히
- **배경**: 요약을 사람이 평가하려면 DUC 규모에서 3,000시간 넘게 든다는 점이 동기다(논문 서론). BLEU처럼 n-그램 공출현 통계를 요약 평가에 적용했다.
- **ROUGE-N**: n-그램 겹침. ROUGE-1은 단어, ROUGE-2는 단어 쌍.
- **ROUGE-L**: 가장 긴 공통 부분열(LCS)로 어순이 유지된 겹침을 본다.
- **ROUGE-W**: 연속 일치에 가중치를 주는 LCS 변형.
- **ROUGE-S**: 건너뛰기 쌍(skip-bigram). 사이에 단어가 끼어도 순서만 맞으면 센다.
- **사용**: 논문이 소개한 4가지 중 3가지가 NIST 주최 DUC 2004 평가에 쓰였다. 요약과 번역 평가에 쓰인다. 값은 0~1.
- **한계(일반론)**: 표현이 달라도 뜻이 같은 요약은 낮게 평가하고, 겹침만 보므로 사실 오류를 못 잡는다. 이 노드에서 다룬 두 출처는 한계를 자세히 논하지 않으므로 확인된 사실이 아니라 일반적 지적이다.

## 그림으로 보기
```mermaid
flowchart LR
    S["시스템 요약"] --> O["겹치는 단위 세기"]
    R["사람 요약"] --> O
    O --> N["ROUGE-N: n-그램"]
    O --> L["ROUGE-L: 최장 공통 부분열"]
    O --> K["ROUGE-S: 건너뛰기 쌍"]
```

```mermaid
flowchart LR
    B["BLEU: 후보 기준 정밀도"] --- X["같은 겹침 계산"] --- RG["ROUGE: 참조 기준 재현율"]
```

## 예시
- 참조 "고양이가 매트 위에 앉았다", 요약 "고양이가 앉았다": 참조 단어 4개 중 2개 담아 ROUGE-1 재현율 0.5(공백 단위 단순 계산).
- 파이썬: `pip install rouge-score` 후 `rouge_scorer.RougeScorer(["rouge1","rougeL"])`로 점수를 구한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ROUGE | 참조 기준(재현율), 요약 평가 |
| [BLEU](#bleu-score) | 후보 기준(정밀도), 번역 평가 |
| [n-그램 정밀도](#ngram-precision) | BLEU의 구성 요소 |
| [사람 평가](#human-evaluation-translation) | 비싸지만 가장 믿을 만한 기준 |

## 더 읽을거리
- [ROUGE: A Package for Automatic Evaluation of Summaries (Lin, 2004)](https://aclanthology.org/W04-1013.pdf) — 원 논문(초록·서론 직접 확인).
- [ROUGE (metric) (Wikipedia)](https://en.wikipedia.org/wiki/ROUGE_(metric)) — 변형 목록.
