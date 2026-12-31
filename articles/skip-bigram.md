# 건너뛰기 쌍 (skip-bigram)

> 문장에서 **순서만 맞으면 사이에 다른 단어가 몇 개 끼어 있어도 되는** 단어 쌍. ROUGE-S는 후보와 정답 요약이 공유하는 이런 쌍의 수로 점수를 낸다. 연속하지 않아도 어순에는 민감한 지표다.

## 쉽게 말하면
"경찰이 총격범을 사살했다"에서 "경찰 … 총격범"처럼, 중간 단어를 건너뛰어도 앞뒤 순서가 같은 두 단어를 하나의 쌍으로 센다. 같은 두 단어가 반대 순서로 나오면 같은 쌍이 아니다.

## 자세히
(출처: Lin 2004, ROUGE 원 논문 §5 열람 2026-12-31. 아래 수치는 논문 예이며 직접 코드로 재계산해 확인.)
- **정의**: skip-bigram은 문장 안에서 순서를 지키는 모든 단어 쌍(간격 제한 없음). 단어 n개 문장은 C(n,2)개의 쌍을 가진다. 4단어 문장은 6쌍이다.
- **ROUGE-S**: R = SKIP2(X,Y)/C(m,2), P = SKIP2(X,Y)/C(n,2), F = (1+β²)RP/(R+β²P). 여기서 SKIP2는 두 문장이 공유하는 skip-bigram 수다.
- **논문의 예(참조 S1 "police killed the gunman")**: S1의 쌍은 6개. 후보 S2 "police kill the gunman"은 3개 일치(ROUGE-S 0.5), S3 "the gunman kill police"는 1개(0.167), S4 "the gunman police killed"는 2개(0.333). 논문은 BLEU-2·ROUGE-L보다 직관에 맞는 순위라고 설명한다(S2 > S4 > S3). ROUGE-L은 S3와 S4를 같게 봤다([LCS](#longest-common-subsequence)).
- **LCS와 비교**: LCS는 가장 긴 하나의 순서 일치만 세고, skip-bigram은 순서가 맞는 모든 쌍을 센다. BLEU와 달리 연속 일치를 요구하지 않으면서 어순에 민감하다.
- **문제 1 — 의미 없는 쌍**: 간격 제한이 없으면 "the the", "of in" 같은 쌍도 일치로 센다. 그래서 허용 최대 간격 d_skip을 둘 수 있다(논문).
- **문제 2 — 0점**: 정답과 같은 쌍이 하나도 없으면 0점이다. 정답 S1을 완전히 뒤집은 "gunman the killed police"는 0점(직접 확인). 이를 막으려고 단어 하나(unigram)도 센 **ROUGE-SU**를 제안한다. 문장 앞에 시작 표시를 붙이는 방식으로 얻는다.

## 그림으로 보기
```mermaid
flowchart LR
    S["police killed the gunman"] --> P["쌍 6개<br/>police-killed · police-the · police-gunman<br/>killed-the · killed-gunman · the-gunman"]
```

```mermaid
flowchart TD
    A["S2 police kill the gunman"] --> A1["일치 3 · 0.5"]
    B["S4 the gunman police killed"] --> B1["일치 2 · 0.333"]
    C["S3 the gunman kill police"] --> C1["일치 1 · 0.167"]
```

## 예시
```python
from itertools import combinations
sk = lambda s: set(combinations(s.split(), 2))
ref = sk("police killed the gunman")
print(len(ref & sk("police kill the gunman")))   # 3
```
- 교육: 같은 단어를 다른 순서로 놓은 요약 3개를 주고 ROUGE-2·ROUGE-L·ROUGE-S 순위를 직접 계산해 비교하게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| skip-bigram | 순서가 맞는 모든 단어 쌍, 간격 자유 |
| bigram(ROUGE-2) | 바로 붙은 두 단어만 |
| [최장 공통 부분열](#longest-common-subsequence) | 가장 긴 하나의 순서 일치만 |
| ROUGE-SU | skip-bigram에 단어 하나도 함께 셈 |
| [ROUGE](#rouge) | 위 지표들을 담은 요약 평가 패키지 |

## 더 읽을거리
- [ROUGE: A Package for Automatic Evaluation of Summaries (Lin, 2004)](https://aclanthology.org/W04-1013.pdf) — ROUGE-S·ROUGE-SU 정의와 예.
