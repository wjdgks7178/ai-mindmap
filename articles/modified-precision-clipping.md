# 정밀도 클리핑 (수정된 n-gram 정밀도)

> BLEU가 후보 번역의 단어(n-gram)를 셀 때, 각 단어의 개수를 **정답 문장들에 나온 최대 횟수까지만** 인정하는 규칙. "the the the the…"처럼 같은 단어를 반복해 점수를 부풀리는 꼼수를 막는다.

## 쉽게 말하면
시험 답안에 정답 단어가 몇 번 나오든 정답지에 두 번만 나오면 두 번까지만 점수를 준다. 정답 단어 하나를 열 번 적는다고 열 번 점수를 받지는 못한다.

## 자세히
(출처: Wikipedia "BLEU" 열람 2026-12-31, 원 논문 Papineni 외 2002 설명을 요약한 부분. 계산 숫자는 직접 확인.)
- **문제**: 단순 정밀도는 "후보의 단어 중 정답에 있는 비율"이다. 후보가 "the the the the the the the"(7개)이면 모든 단어가 정답에 있어 7/7이 된다.
- **클리핑**: 각 n-gram의 후보 내 횟수를 어느 한 정답 문장에서의 최대 횟수로 자른다. 정답 "the cat is on the mat"에서 "the"는 최대 2번이므로 위 후보는 2/7 ≈ 0.29로 줄어든다(직접 계산 확인).
- **다중 정답**: 정답이 여러 개면 각 n-gram의 최대 횟수를 정답들 중 최댓값으로 잡는다. 정답 "there is a cat on the mat"를 더해도 "the"의 최댓값은 2다.
- **n-gram 확장**: 같은 방식으로 단어 2개씩(bigram) 등도 센다. 후보 "the cat the cat on the mat"는 1-gram 5/7, 2-gram 4/6이다(직접 계산).
- **한계**: 클리핑은 반복 꼼수만 막는다. 너무 짧은 번역은 [길이 벌점](#brevity-penalty)이, 여러 n-gram의 균형은 [기하평균](#geometric-mean-metric)이 맡는다. BLEU 점수가 높다고 번역이 더 낫다고 보장되지 않는다. 오늘날의 유창한 번역은 BLEU로 구분하기 어렵다는 지적이 있다(Wikipedia).

## 그림으로 보기
```mermaid
flowchart LR
    C["후보: the×7"] --> N["단순 정밀도 7/7"]
    C --> K["클리핑: the 최대 2회"] --> P["수정 정밀도 2/7"]
```

```mermaid
flowchart TD
    A["후보 n-gram 횟수"] --> M["min 후보 횟수, 정답 최대 횟수"]
    R["정답 문장들 중 최대 횟수"] --> M
    M --> S["합산 후 후보 총 n-gram 수로 나눔"]
```

## 예시
- 후보 "the cat the cat on the mat"와 정답 "the cat is on the mat": the 3→2, cat 2→1, on 1, mat 1 → 합 5, 후보 7개 → 5/7.
- 교육: 같은 단어를 반복한 엉터리 번역을 수강생이 직접 만들어 단순 정밀도와 클리핑 정밀도를 비교하게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 정밀도 클리핑 | 같은 단어 반복 점수를 막음 |
| [길이 벌점](#brevity-penalty) | 너무 짧은 번역을 막음 |
| [n-gram 정밀도](#ngram-precision) | 클리핑이 적용된 단어 묶음 일치율 |
| [SacreBLEU](#sacrebleu) | 토큰화를 고정한 표준 구현 |

## 더 읽을거리
- [BLEU (Wikipedia)](https://en.wikipedia.org/wiki/BLEU) — 클리핑 예, 길이 벌점, 한계.
