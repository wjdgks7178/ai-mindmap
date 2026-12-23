# 쌍별 랭킹 프롬프트(PRP)

> LLM에게 질의와 후보 문서 **두 개만** 보여 주고 "어느 쪽이 더 관련 있나?"를 묻는 비교 질문을 반복해 순위를 만드는 방법. Qin 외(arXiv 2306.17563). 목록 전체를 한 번에 다루는 부담이 없다.

## 쉽게 말하면
후보 20명을 한꺼번에 순위 매기기는 어렵지만 "A와 B 중 누가 더 낫나?"는 쉽다. 이 질문을 여러 번 해서 토너먼트처럼 순위를 정한다.

## 자세히
arXiv 2306.17563 HTML 본문 확인.
- **프롬프트**: "Given a query {query}, which of the following two passages is more relevant to the query? Passage A … Passage B … Output Passage A or Passage B:". 답은 "Passage A"와 "Passage B"의 로그 가능도를 비교하는 **스코어링 모드**(생성 모드도 거의 같은 결과).
- **위치 편향 대응**: 한 쌍을 **순서를 바꿔 두 번** 묻고, 두 답이 일치할 때만 순서를 정하고 충돌하면 동점 처리([방향 편향](#pairwise-direction-bias)).
- **세 가지 집계**: **Allpair**(모든 쌍 비교, 승수+무승부 0.5점, LLM 호출 O(N²), 병렬 가능), **Sorting**(쌍별 선호를 비교 함수로 쓴 힙 정렬, O(N log N)), **Sliding-K**(아래에서 위로 버블 정렬 한 번씩 K회, 보통 K=10, O(NK)).
- **결과(nDCG@10, FLAN-UL2 20B)**: Allpair DL19 72.42·DL20 70.68, Sliding-10 72.65·70.46, Sorting 71.88·69.43. 비교 수치로 인용된 RankGPT: GPT-4 75.59·70.56, gpt-3.5-turbo 65.80·62.91, text-davinci-003(175B) 61.50·57.05. DL20에서는 20B 모델이 GPT-4와 대략 맞먹고 DL19에서는 GPT-4가 앞선다. GPT 수치는 다른 논문 값(저자가 직접 시험하지 않음).
- **입력 순서 민감도**: BM25 입력을 거꾸로 하면 Allpair는 거의 안 변하고(72.42→72.40), Sliding-1은 크게 무너진다(57.58→26.04), Sliding-10은 72.65→64.84.
- **한계**: Allpair의 O(N²) 비용, Sliding의 입력 순서 의존, 쌍별 판단의 비추이성([추이성 가정](#transitivity-assumption)), 사전학습 데이터 누출 가능성.

## 그림으로 보기
```mermaid
flowchart LR
    Q["질의 + 문서 A, B"] --> L["LLM: 어느 쪽이 더 관련?"]
    L --> R["A 또는 B"]
    R --> O["순서 바꿔 한 번 더"]
    O --> D{"일치?"}
    D -->|"예"| W["승자 결정"]
    D -->|"아니오"| T["동점"]
```
```mermaid
flowchart TD
    A["Allpair O(N²)"] --- B["Sorting O(N log N)"] --- C["Sliding-K O(NK)"]
```

## 예시
후보 4개(A,B,C,D)에서 Allpair는 6쌍×2순서=12번 호출해 승수를 센다. 힙 정렬은 비교 횟수가 적은 대신 일부 비교가 순차적이다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 쌍별(PRP) | 두 개씩 비교 |
| [리스트와이즈(RankGPT)](#rankgpt-permutation-generation) | 목록 전체를 한 번에 |
| 점별(pointwise) | 문서마다 점수 |

## 더 읽을거리
- [Large Language Models are Effective Text Rankers with Pairwise Ranking Prompting (arXiv 2306.17563)](https://arxiv.org/abs/2306.17563) — 방법·결과(HTML 확인).
