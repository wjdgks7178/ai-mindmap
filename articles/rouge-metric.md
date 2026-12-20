# ROUGE 지표

> 컴퓨터가 만든 요약과 사람이 쓴 참조 요약 사이에 겹치는 단위(n-gram, 단어 열, 단어 쌍)의 수로 요약 품질을 자동 평가하는 지표 모음. 재현율 중심이다.

## 쉽게 말하면
모범 답안과 내 답안을 나란히 놓고 "모범 답안의 핵심 단어가 내 답안에 몇 개나 들어 있나"를 세는 채점이다. 단어가 많이 겹치면 점수가 높다. 의미가 맞는지, 문장이 매끄러운지는 직접 보지 못한다.

## 자세히
(Lin, 2004, "ROUGE: A Package for Automatic Evaluation of Summaries" 기준)
- **이름**: Recall-Oriented Understudy for Gisting Evaluation. 사람이 만든 이상적 요약과의 비교로 요약 품질을 자동 판정한다.
- **네 가지 지표**: **ROUGE-N**(n-gram 재현율), **ROUGE-L**(최장 공통 부분열), **ROUGE-W**(가중 최장 공통 부분열), **ROUGE-S**(단어 쌍, skip-bigram). 이 중 셋이 NIST 주관 DUC 2004 평가에 쓰였다.
- **왜 만들었나**: 요약을 사람이 평가하면 DUC 규모에서 3,000시간이 넘는 노력이 든다고 논문은 말한다.
- **ROUGE-N**: 후보 요약과 참조 요약들의 n-gram 재현율. 분모가 참조 요약 쪽 n-gram 총합이라 재현율 성격이고, BLEU(기계번역)는 후보 쪽을 분모로 하는 정밀도 성격이다. 참조 요약이 여러 개면 쌍별 점수 중 최댓값(또는 잭나이프 방식 평균)을 쓴다.
- **직접 계산한 예**(내 계산): 참조 "the cat sat on the mat", 후보 "the cat was on the mat". 1-gram 겹침 5개/참조 6개 → ROUGE-1 재현율 0.833, 2-gram 겹침 3개/참조 5개 → ROUGE-2 0.6, 최장 공통 부분열 길이 5(→ ROUGE-L 재현율 5/6≈0.833).
- **한계**: 겹침만 세므로 같은 뜻을 다른 말로 쓴 요약은 낮게, 단어는 같지만 사실이 틀린 요약은 높게 받을 수 있다. 충실성은 따로 점검해야 한다([요약 충실성 점검](#summary-faithfulness-check)). 위키피디아도 응집성을 판단하지 못한다고 지적한다([추출 vs 생성 요약](#extractive-vs-abstractive)).

## 그림으로 보기
```mermaid
flowchart LR
    R["참조 요약"] --> O["겹치는 n-gram 세기"]
    C["후보 요약"] --> O
    O --> S["ROUGE-N = 겹침 수 / 참조 n-gram 수"]
```
```mermaid
flowchart TD
    N["ROUGE-N: n-gram 겹침"] --- L["ROUGE-L: 최장 공통 부분열"]
    L --- W["ROUGE-W: 연속 일치에 가중"]
    W --- S2["ROUGE-S: 순서 있는 단어 쌍"]
```

## 예시
```python
# rouge-score 패키지 (pip install rouge-score)
from rouge_score import rouge_scorer
sc = rouge_scorer.RougeScorer(["rouge1", "rouge2", "rougeL"])
print(sc.score("the cat sat on the mat", "the cat was on the mat"))
```
(한국어는 띄어쓰기·형태소 문제로 기본 토크나이저가 맞지 않을 수 있어 별도 토큰화가 필요하다 — 일반적 주의.)

## 헷갈리는 것과 비교
| 지표 | 중심 | 용도 |
|---|---|---|
| ROUGE | 재현율(참조가 얼마나 포함) | 요약 |
| BLEU | 정밀도(후보가 얼마나 맞음) | 기계번역 |
| [WER·CER](#character-vs-word-error-rate) | 편집 거리 기반 오류율 | 음성·문자 인식 |
| 사람 평가 | 비용 큼, 가장 신뢰 | 최종 검증 |

## 더 읽을거리
- [ROUGE: A Package for Automatic Evaluation of Summaries](https://aclanthology.org/W04-1013/) — 네 가지 지표 정의.
