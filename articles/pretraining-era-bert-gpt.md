# 사전학습 시대 BERT·GPT

> 2018년부터 "먼저 대량의 글로 사전학습하고, 이후 과제에 맞춰 조정한다"는 방식이 표준이 됐다. 인코더형 BERT와 디코더형 GPT가 두 갈래.

## 쉽게 말하면
먼저 도서관의 책을 폭넓게 읽혀 언어 감각을 키운 뒤(사전학습), 특정 업무에 맞게 짧게 연수(미세조정)시키는 것이다. 과제마다 처음부터 가르치던 방식과 비교해 효율이 크게 올랐다.

## 자세히
- **BERT(2018년 10월, Google)**: 인코더 전용 트랜스포머. 토큰의 약 15%를 가리고 맞히는 마스크드 언어 모델링과 다음 문장 예측으로 학습. 크기는 BASE 1.1억, LARGE 3.4억 매개변수. 좌우 문맥을 모두 보는 양방향. 분류·질의응답 등으로 미세조정해 쓴다. Google 검색에는 2019년 10월 영어 질의에 적용, 2019년 12월 70개 이상 언어로 확대했다고 보고됐다. 인코더 전용이라 프롬프트로 부리거나 고품질 글을 생성하기는 어렵다.
- **GPT 계열(OpenAI)**: 디코더 전용, 다음 토큰 예측으로 생성적 사전학습 후 과제별 미세조정. GPT-1(2018, BookCorpus), GPT-2(2019, 15억 매개변수, WebText 약 40GB·웹 페이지 800만 개), GPT-3(2020, 1,750억 매개변수, 퓨샷·제로샷 학습이 두드러짐), InstructGPT(RLHF로 정렬, ChatGPT의 직계), GPT-4(2023-03-14).
- **갈림길**: 이해·분류에 강한 BERT류와 생성·대화에 강한 GPT류. 대중화는 생성형이 이끌었다([ChatGPT 2022](#chatgpt-moment-2022)).
- 둘 다 [Attention Is All You Need](#attention-is-all-you-need-2017)의 트랜스포머 위에 있다. 학습 단계 전반은 [LLM 학습 단계](#llm-training-stages).

## 그림으로 보기
```mermaid
flowchart LR
    T["트랜스포머 2017"] --> B["BERT 2018<br/>인코더·양방향"]
    T --> G["GPT 2018~<br/>디코더·다음 토큰"]
    G --> C["ChatGPT 2022"]
```

```mermaid
flowchart LR
    P["대량 무라벨 글로 사전학습"] --> F["작은 데이터로 미세조정"] --> A["분류·질의응답 등"]
```

## 예시
- 업무: BERT류는 문서 분류·검색 랭킹, GPT류는 요약·초안 생성에 쓰이는 식으로 구분해 설명.
- 교육: "빈칸 맞히기(BERT)와 다음 단어 맞히기(GPT)" 게임으로 두 학습법 체험.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| BERT | 인코더, 양방향, 이해·분류형 |
| GPT | 디코더, 단방향 생성형 |
| 미세조정 | 사전학습 후 과제용 추가 학습 |

## 더 읽을거리
- [BERT (language model) (Wikipedia)](https://en.wikipedia.org/wiki/BERT_(language_model)) — 학습 방식·크기·검색 적용.
- [Generative pre-trained transformer (Wikipedia)](https://en.wikipedia.org/wiki/Generative_pre-trained_transformer) — GPT 계보.
