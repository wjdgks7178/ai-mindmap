# Self-Ask 프롬프팅

> Self-Ask는 **모델이 "후속 질문(Follow up) → 중간 답(Intermediate answer) → 최종 답"의 정해진 틀로 스스로 질문을 던지고 답하게 하는 퓨샷 프롬프트 기법**이다. 중간 단계에 검색 엔진을 끼워 넣기 쉽다.

## 쉽게 말하면
수학 풀이 노트에 "먼저 무엇을 알아야 하지? → 그건 이거 → 그다음은?"이라고 적어 가며 푸는 방식이다. 노트 형식이 일정해서, 모르는 칸은 **검색해서 채워 넣을** 수 있다.

## 자세히
(arXiv 2210.03350 ar5iv 판 직접 읽음, 2026-12-12. 수치는 논문의 davinci-002 등 당시 모델 기준.)
- **형식**: 퓨샷 예시에 `Are follow up questions needed here: Yes.` → `Follow up:` → `Intermediate answer:` → `So the final answer is:` 표지를 쓴다. 표지 덕에 출력을 쉽게 파싱하며, 분해와 하위 질문 답변이 분리된다.
- **검색 연결(SA+SE)**: 모델이 후속 질문을 만들면 `Intermediate answer:`에서 생성을 멈추고, 질문을 검색 엔진 API(논문은 SerpAPI)에 보내 답을 프롬프트에 넣고 이어서 생성한다. 최종 답이 나올 때까지 반복. **미세조정·구조 변경 불필요**.
- **데이터셋**: Compositional Celebrities(2단계 질문 약 8.6k, 17개 범주), Bamboogle(직접 만든 2단계 질문 125개, 검색 스니펫이 틀리게 나오도록 검증), 2WikiMultiHopQA(1.2k 부분집합), Musique(2단계 1,252개).
- **구성성 격차**: GPT-3는 2단계 질문 45.4%만 정답, 격차는 모델 크기와 무관하게 약 40%. 가장 어려운 범주에서 2단계 정확도 1.2%인데 하위 질문은 약 80% 맞힌다. 추정 격차: ChatGPT 42.9%, GPT-4 23.0%(저자는 GPT-4가 CC를 학습했을 수 있다고 언급).
- **정확도(davinci-002, %)** Bamboogle/2Wiki/Musique: 직접 17.6/25.4/5.6, [생각의 사슬](#chain-of-thought) 46.4/29.8/12.6, Self-Ask 57.6/30.0/13.8, **Self-Ask+검색 60.0/40.1/15.2**.
- **효율**: Least-to-Most보다 생성 토큰이 적고(2Wiki 569 vs 844, Musique 663 vs 1,020) 비슷하거나 나은 정확도, 30% 이상 빠르다고 보고.

## 그림으로 보기
```mermaid
flowchart TD
  Q["질문"] --> N{"후속 질문 필요?"}
  N -->|예| F["Follow up: 하위 질문"]
  F --> S["검색 엔진 / 모델이 답"]
  S --> I["Intermediate answer"]
  I --> N
  N -->|아니오| A["So the final answer is: ..."]
```
```mermaid
flowchart LR
  D["직접 답"] --> C["CoT"] --> SA["Self-Ask"] --> SE["Self-Ask+검색"]
```

## 예시
```
Question: 듄의 저자는 어디서 태어났나?
Are follow up questions needed here: Yes.
Follow up: 듄을 쓴 사람은?
Intermediate answer: 프랭크 허버트.
Follow up: 프랭크 허버트의 출생지는?
Intermediate answer: 워싱턴주 타코마.
So the final answer is: 워싱턴주 타코마.
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Self-Ask | 고정 표지로 후속 질문·검색 삽입 |
| [생각의 사슬](#chain-of-thought) | 자유 형식 추론 |
| [질문 분해](#query-decomposition) | Self-Ask가 속한 상위 개념 |
| ReAct | 행동(도구)과 추론을 번갈아 수행 |

## 더 읽을거리
- [Measuring and Narrowing the Compositionality Gap (ar5iv)](https://ar5iv.labs.arxiv.org/html/2210.03350) — 형식·검색 연결·표 수치, 직접 읽음.
