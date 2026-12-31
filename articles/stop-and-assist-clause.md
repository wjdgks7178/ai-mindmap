# 중단하고 돕는 조항

> OpenAI 헌장의 약속: 가치를 공유하고 안전을 중시하는 다른 프로젝트가 우리보다 먼저 AGI에 근접하면, 경쟁을 멈추고 그 프로젝트를 돕겠다.

## 쉽게 말하면
달리기 경주에서 "내가 이기는 것보다 안전하게 결승선을 넘는 것이 중요하다. 더 안전하게 달리는 선수가 앞서면 방해하지 않고 도와주겠다"는 약속입니다. AGI 개발 경쟁에서 서로 안전을 줄이며 속도만 올리는 것을 막으려는 장치입니다.

## 자세히
- **위치**: OpenAI 헌장의 4원칙(광범위한 이익 공유, 장기적 안전, 기술적 리더십, 협력적 자세) 중 **장기적 안전** 원칙 안에 있습니다.
- **원문 취지**: "if a value-aligned, safety-conscious project comes close to building AGI before we do, we commit to stop competing with and start assisting this project."
- **조건**: ① 가치를 공유하고 안전을 중시하는 프로젝트일 것 ② OpenAI보다 먼저 AGI 개발에 근접할 것.
- **세부**: 구체적 내용은 사례별 합의로 정하며, 전형적인 발동 조건의 예로 "향후 2년 내 성공 가능성이 50%를 넘는 경우"(a better-than-even chance of success in the next two years)를 듭니다. 고정 조건이 아니라 "전형적" 예시입니다.
- **해석 쟁점**(일반 논의): "누가 가치 정렬·안전 중시 프로젝트인지"를 누가 판정하는지, 실제로 발동된 적이 있는지는 이번 조사에서 확인하지 못했다. 이 조항은 [경쟁 압력과 안전](#race-dynamics) 문제에 대한 자기 구속 장치로 읽힌다.
- **다른 연구소 문서와 비교**: Anthropic의 책임 있는 확장 정책(RSP)은 능력 임계점(ASL)마다 안전 조치를 요구하고, 조치를 충족하지 못하면 더 강력한 모델의 학습을 중단하도록 설계해 안전 문제를 푸는 유인을 만듭니다. 방식은 다르지만 "경쟁보다 안전"이라는 방향은 비슷합니다([AI 연구소 거버넌스 문서](#ai-lab-governance-documents)).

## 그림으로 보기
```mermaid
flowchart TD
    A["다른 프로젝트가 AGI에 근접"] --> B{"가치 정렬·안전 중시인가?"}
    B -- "예" --> C{"우리보다 앞서는가?"}
    C -- "예" --> D["경쟁 중단, 지원 시작"]
    C -- "아니오" --> E["기존대로 진행"]
    B -- "아니오" --> E
```

```mermaid
flowchart LR
    R["경쟁 압력"] --> S["안전 투자 줄이기 유인"]
    S --> X["위험 증가"]
    P["중단하고 돕는 조항"] -. "유인 완화" .-> R
```

## 예시
- 기업 윤리 교육에서 "경쟁 중 안전 기준을 낮추려는 압력을 자기 구속으로 막는 방법"의 사례로 사용.
- 토론 주제: 이 조항이 현실에서 작동하려면 어떤 판정 절차가 필요한가.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 중단하고 돕는 조항 | 경쟁자가 앞서면 협력으로 전환한다는 약속 |
| Anthropic RSP의 학습 중단 | 안전 조치 미충족 시 자사 학습을 멈춤 |
| [OpenAI 헌장](#openai-charter) | 이 조항이 들어 있는 상위 문서 |
| 법적 규제 | 외부 강제력. 헌장은 자율 약속 |

## 더 읽을거리
- [OpenAI Charter](https://openai.com/charter/) — 4원칙과 조항 원문.
- [Anthropic Responsible Scaling Policy 소개](https://www.anthropic.com/news/anthropics-responsible-scaling-policy) — 비교용 사례(ASL, 학습 중단 조건).
