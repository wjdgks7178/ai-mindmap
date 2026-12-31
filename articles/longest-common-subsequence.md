# 최장 공통 부분열 (LCS)

> 두 문장에서 **순서는 유지하되 붙어 있지 않아도 되는** 공통 단어를 가장 길게 이은 것. ROUGE-L은 이 길이로 후보 요약과 정답 요약의 닮은 정도를 잰다.

## 쉽게 말하면
두 사람이 같은 영화를 이야기하는데 순서만 같다면 중간에 다른 말이 끼어 있어도 "같은 흐름"으로 본다. 반면 순서가 뒤바뀐 이야기는 같은 단어를 써도 흐름이 다르다고 본다. LCS는 "흐름이 이어지는 공통 단어"를 센다.

## 자세히
(출처: Lin 2004, ROUGE 원 논문 §3 열람 2026-12-31. 수식은 논문 기준.)
- **정의**: 수열 Z가 X의 부분열이려면 X에서 인덱스를 순서대로 골라 Z를 만들 수 있어야 한다(연속일 필요 없음). 두 수열 X·Y의 LCS는 둘의 공통 부분열 중 가장 긴 것이다.
- **ROUGE-L**: 참조 요약 X(m단어)와 후보 Y(n단어)에서 R = LCS(X,Y)/m, P = LCS(X,Y)/n, F = (1+β²)RP / (R + β²P). DUC 평가에서는 β를 매우 크게 두어 사실상 재현율만 본다.
- **논문의 예**: 참조 S1 "police killed the gunman". 후보 S2 "police kill the gunman"과 S3 "the gunman kill police"는 ROUGE-2 점수가 같다(둘 다 bigram "the gunman" 하나). 하지만 ROUGE-L(β=1)은 S2가 3/4 = 0.75, S3가 2/4 = 0.5로 S2가 낫다고 구분한다. 의미가 다른 문장을 순서로 가려낸다.
- **장점**: 연속 일치를 요구하지 않고 순서만 보므로 문장 수준 어순을 반영하고, 미리 n-gram 길이를 정할 필요가 없다.
- **단점**: 가장 긴 하나만 센다. 후보 S4 "the gunman police killed"는 "the gunman"과 "police killed" 둘 다 맞지만 LCS는 둘 중 하나만 세어 S3와 같은 점수가 된다. 이 경우 ROUGE-2는 S4를 더 높게 본다.
- **요약 수준 LCS**: 참조 문장마다 후보의 모든 문장과의 LCS를 합집합으로 합친다. 논문 예에서 참조 w1w2w3w4w5와 후보 c1=w1w2w6w7w8, c2=w1w3w8w9w5의 합집합 LCS는 w1w2w3w5로 4/5다.
- **다른 쓰임**: 철자가 비슷한 단어 쌍 찾기(LCS 비율), 파일 비교(diff)에도 쓰인다. 동적계획법으로 O(m·n)에 계산한다(일반 지식).

## 그림으로 보기
```mermaid
flowchart LR
    R["참조: police killed the gunman"] --> L["LCS 길이 계산"]
    C["후보: police kill the gunman"] --> L
    L --> S["LCS = police · the · gunman = 3"]
    S --> F["R = 3/4 · P = 3/4 · F = 0.75"]
```

```mermaid
flowchart TD
    A["S2: police kill the gunman"] --> A1["ROUGE-L 0.75"]
    B["S3: the gunman kill police"] --> B1["ROUGE-L 0.5"]
    A --> C["ROUGE-2는 둘 다 같음"]
    B --> C
```

## 예시
```python
def lcs(a, b):
    dp = [[0]*(len(b)+1) for _ in range(len(a)+1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            dp[i+1][j+1] = dp[i][j]+1 if x == y else max(dp[i][j+1], dp[i+1][j])
    return dp[-1][-1]
print(lcs("police killed the gunman".split(), "police kill the gunman".split()))  # 3
```
- 교육: 같은 단어로 순서만 바꾼 문장 쌍을 만들어 ROUGE-2와 ROUGE-L 결과가 어떻게 달라지는지 비교하게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 최장 공통 부분열 | 순서 유지, 연속 불필요 |
| 최장 공통 부분문자열 | 연속이어야 함 |
| n-gram 일치 | 정해진 길이 n의 연속 단어 일치 |
| [건너뛰기 쌍](#skip-bigram) | 사이를 건너뛰는 모든 단어 쌍을 셈 |
| [ROUGE](#rouge) | LCS를 쓰는 요약 평가 지표 계열 |

## 더 읽을거리
- [ROUGE: A Package for Automatic Evaluation of Summaries (Lin, 2004)](https://aclanthology.org/W04-1013.pdf) — ROUGE-L 정의와 예.
