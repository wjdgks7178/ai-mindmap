# 뉴로-심볼릭 AI

> 신경망의 패턴 학습과 기호 방식의 규칙·지식·추론을 결합해 더 견고하고 신뢰할 만한 AI를 만들려는 접근.

## 쉽게 말하면
직관이 좋은 신입(신경망)과 규정집을 꿰고 있는 검수자(기호 추론)를 한 팀으로 묶는 것이다. 신입이 초안을 빠르게 내면 검수자가 규칙으로 확인한다.

## 자세히
- **동기**: 딥러닝은 효율적 학습 기반이지만 신뢰성, 데이터·에너지 효율, 공정성, 신뢰에 약점이 있다. LLM [환각](#hallucination)이 건전한 추론의 필요를 부각해 관심이 커졌다. Valiant의 표현으로 "학습의 통계적 성격과 추론의 논리적 성격을 화해시키는" 것.
- **Kautz의 분류**(구조 6가지): Symbolic[Neuro] — AlphaGo(몬테카를로 트리 탐색이 기호, 신경망이 판세 평가). Neuro|Symbolic — 신경망이 지각을 기호로 바꾸고 기호가 추론(Neuro-Symbolic Concept Learner). 기호 추론이 학습 데이터를 만드는 방식. 기호 규칙에서 신경망을 생성(Neural Theorem Prover, Logic Tensor Networks). 신경망 안에 기호 추론 내장. 기호를 다루는 신경 모델(BERT·GPT-3 같은 LLM).
- **산업 예**: Google DeepMind의 AlphaGeometry, Amazon의 Vulcan 창고 로봇과 Rufus 쇼핑 도우미에 적용했다고 출처가 서술.
- 에이전트가 계산·검증을 코드와 규칙에 맡기는 설계와 맥이 닿는다(해석).

## 그림으로 보기
```mermaid
flowchart LR
    N["신경망<br/>패턴 인식"] --> B["결합"]
    S["기호 추론<br/>규칙·논리"] --> B
    B --> R["더 견고한 AI"]
```

```mermaid
flowchart LR
    I["이미지·문장"] --> NN["신경망이 기호로 변환"] --> SR["기호 추론기"] --> A["답과 근거"]
```

## 예시
- 계약서 검토: LLM이 조항을 추출하고, 규칙 엔진이 금액·기한 규정을 확인.
- 교육: 같은 업무를 LLM 단독 / 규칙 단독 / 결합으로 비교하는 실습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 뉴로-심볼릭 | 두 패러다임의 결합 |
| [RAG](#rag) | 외부 문서 검색 결합. 추론 규칙 결합과는 다름 |
| [기호주의 대 연결주의](#symbolic-vs-connectionist) | 결합의 두 구성 요소 |

## 더 읽을거리
- [Neuro-symbolic AI (Wikipedia)](https://en.wikipedia.org/wiki/Neuro-symbolic_AI) — 동기·Kautz 분류·사례.
