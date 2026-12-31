# 유능한 AGI (Competent AGI)

> Google DeepMind의 AGI 수준 분류에서 레벨 2. 거의 모든(비물리) 인지 과제에서 숙련된 성인의 50번째 백분위 이상을 해내는 범용 AI. 논문 작성 시점(2023-09)에는 어떤 공개 시스템도 달성하지 못했다.

## 쉽게 말하면
"사람만큼 일반적으로 잘하는 AI"를 AGI라고 하면 기준이 사람마다 달라 논쟁이 끝나지 않습니다. 그래서 연구진은 AGI를 한 점이 아니라 **계단**으로 나눴습니다. 그중 "숙련된 성인의 평균 정도는 거의 모든 일에서 한다"가 Competent 단계이고, 많은 사람이 떠올리는 AGI에 가장 가깝다고 봅니다.

## 자세히
- **출처**: "Levels of AGI for Operationalizing Progress on the Path to AGI"(Morris 외, arXiv 2311.02462, ICML 2024). 성능(깊이)과 범용성(폭)의 두 축에 자율성까지 더한 분류입니다.
- **성능 레벨**(PDF 본문 표에서 확인): 0 No AI / 1 Emerging(비숙련 인간과 같거나 약간 나음) / **2 Competent(숙련 성인의 50번째 백분위 이상)** / 3 Expert(90번째) / 4 Exceptional(99번째, 초판 이름은 Virtuoso, 이후 개정에서 변경) / 5 Superhuman(모든 인간 능가).
- **Competent AGI의 조건**: 대부분의 인지 과제에서 숙련 성인의 50번째 백분위 이상이어야 하며, 일부 과제에서는 Expert·Exceptional·Superhuman일 수도 있습니다. **범용**의 범위는 학습처럼 메타인지적 과제를 포함한 광범위한 **비물리** 과제.
- **왜 중요한가**: 논문은 이 단계가 이전의 많은 AGI 개념(Legg, Shanahan, Suleyman 등의 정의)에 가장 잘 대응하는 "만능 접착제" 수준이며 달성되면 급격한 사회 변화를 일으킬 수 있다고 봅니다. 반면 OpenAI의 "노동 대체" 문턱은 Exceptional AGI에 더 가깝다고 봅니다.
- **현재 위치**: 논문은 당시 최전선 LLM이 일부 과제(짧은 에세이, 간단한 코딩)에서는 Competent이지만 수학·사실성 등 대부분 과제에서는 Emerging이므로 전체로는 Level 1 Emerging AGI라고 판단했습니다. 이후 모델의 재평가는 이번에 확인하지 못했다.
- **한계**: 백분위의 기준 집단(해당 기술을 가진 성인)을 정하기 어렵고, 표준 벤치마크가 아직 없다는 점을 저자들도 인정합니다.

## 그림으로 보기
```mermaid
flowchart LR
    L1["1 Emerging"] --> L2["2 Competent: 50번째 백분위"] --> L3["3 Expert: 90번째"] --> L4["4 Exceptional: 99번째"] --> L5["5 Superhuman"]
```

```mermaid
flowchart TD
    G["범용성 축"] --> N["Narrow: 한정된 과제"]
    G --> Ge["General: 폭넓은 비물리 과제"]
    P["성능 축"] --> L["레벨 1~5"]
    N --> M["두 축 매트릭스로 분류"]
    Ge --> M
    L --> M
```

## 예시
- Competent Narrow AI 예: 독성 댓글 탐지, 스마트 스피커, Watson. Competent **General**은 논문 시점에 "아직 달성 안 됨".
- 교육: "AGI가 왔다/안 왔다"라는 이분법 대신 "어느 과제에서 몇 레벨인가"로 대화하는 법을 가르친다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Competent AGI | 범용 + 숙련 성인 중앙값 이상 |
| Emerging AGI | 범용 + 비숙련 인간 수준(당시 ChatGPT 등) |
| [Narrow AI 초인](#narrow-ai-superhuman-examples) | 한 분야에서 초인(AlphaFold 등). 범용 아님 |
| [HLMI](#hlmi-vs-faol-gap) | 설문의 "모든 작업을 인간보다 잘하는 기계". 정의가 더 강함 |

## 더 읽을거리
- [Levels of AGI (arXiv 2311.02462)](https://arxiv.org/abs/2311.02462) — 레벨 표와 논의(PDF 본문 확인).
