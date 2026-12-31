# ASI 정의 (초지능)

> Nick Bostrom(2014)의 정의: 사실상 모든 관심 영역에서 인간의 인지 성능을 크게 능가하는 지성. AGI(사람 수준의 범용)보다 한 단계 위로 상정된다.

## 쉽게 말하면
AlphaGo는 바둑만, AlphaFold는 단백질만 사람을 이깁니다(좁은 초인). ASI는 "거의 모든 지적 영역에서" 사람을 크게 앞서는 가상의 존재입니다. 지금은 존재하지 않고, 어떻게 가능한지·위험한지에 관한 논의의 대상입니다.

## 자세히
- **정의**: Bostrom: "any intellect that greatly exceeds the cognitive performance of humans in virtually all domains of interest"(위키백과 Superintelligence 인용).
- **세 가지 유형**(위키백과):
  - **속도 초지능**: 인간 수준의 정신이 훨씬 빠른 하드웨어에서 돌아가는 경우(생물 뉴런 발화가 전자 프로세서보다 느리다는 점이 근거).
  - **집단 초지능**: 많은 추론 시스템이 잘 소통·조정해 개별 구성원보다 훨씬 뛰어난 능력을 내는 경우.
  - **품질**: 새로운 추론 능력(장기 계획, 언어 사용 같은)의 개선으로 인간을 침팬지와 가르듯 능가하는 경우(위키백과는 세 유형 중 하나로 명시하진 않음).
- **경로**: 인공지능(대형 언어 모델의 재귀적 자기 개선이 유력한 경로로 거론, David Chalmers는 AGI→ASI가 매우 가능성 높다고 주장), 인간 뇌 에뮬레이션, 생물학적 향상(선택 번식·유전자 공학·뇌-컴퓨터 인터페이스 등).
- **지능 폭발**: AI가 자기 지능을 높이고 향상된 AI가 다시 더 효율적으로 자신을 개선하는 되먹임이 초지능을 낳는다는 개념.
- **레벨 체계와의 관계**: Google DeepMind의 AGI 수준 분류에서 최상위 Level 5 "Superhuman"(모든 인간 능가)을 범용 시스템에 적용한 것이 ASI에 해당한다([유능한 AGI](#competent-agi)). 논문 표는 초인 수준의 Narrow AI 사례(예: AlphaFold)와 ASI를 구분합니다(자율성 5단계 "AI as an Agent"의 위험으로 정렬 실패·권력 집중이 열거됨).
- **불확실성**: 도달 가능 여부·시점은 합의가 없고, 설문마다 다른 예측이 나옵니다([HLMI와 FAOL 격차](#hlmi-vs-faol-gap)).

## 그림으로 보기
```mermaid
flowchart LR
    N["좁은 AI: 한 분야 초인"] --> G["AGI: 사람 수준의 범용"] --> S["ASI: 거의 모든 분야에서 인간 능가"]
```

```mermaid
flowchart TD
    A["ASI 유형"] --> B["속도: 더 빠른 사고"]
    A --> C["집단: 협업하는 다수"]
    A --> D["품질: 새 추론 능력"]
```

## 예시
- 교육: "AI가 똑똑하다"를 좁은 초인/범용/초지능 세 단계로 나눠 설명하면 뉴스 속 과장을 구분하기 쉽다.
- 위험 논의: 정렬 실패, 권력 집중 같은 주제를 ASI 시나리오와 연결해 토론.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ASI | 거의 모든 영역에서 인간을 크게 능가 |
| AGI | 사람 수준의 범용 |
| [좁은 AI 초인 사례](#narrow-ai-superhuman-examples) | 한 영역에서만 초인(AlphaGo, AlphaFold) |
| 지능 폭발 | ASI에 이르는 한 가설적 경로 |

## 더 읽을거리
- [Superintelligence (Wikipedia)](https://en.wikipedia.org/wiki/Superintelligence) — 정의·유형·경로·지능 폭발(앞 약 10만 자만 읽음).
- [Levels of AGI (arXiv 2311.02462)](https://arxiv.org/abs/2311.02462) — Level 5 Superhuman과 자율성 위험.
