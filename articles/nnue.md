# NNUE

> "Efficiently Updatable Neural Network". 체스·장기 엔진의 평가 함수 자리에 작은 신경망을 넣되, 수를 둘 때마다 바뀐 부분만 빠르게 다시 계산하도록 설계해 **CPU에서도 빠르게** 돌리는 구조.

## 쉽게 말하면
시험 채점표가 매번 처음부터 모든 항목을 다시 세는 대신, 바뀐 답 한두 개만 고쳐서 점수를 갱신하는 방식이다. 말 하나 움직였을 뿐인데 판 전체를 다시 평가하면 낭비이므로, 바뀐 입력만 빼고 더한다.

## 자세히
(chessprogramming.org 기준)
- **기원**: 2018년 Yu Nasu가 장기(쇼기)용으로 도입. Kunihito Hoki의 Bonanza의 킹 위치 기반 기물-칸 표가 바탕. Nodchip이 Stockfish 10에 개념 증명으로 넣었고, 체스 커뮤니티가 2020년 여름에 크게 반응했다.
- **구조**: 입력은 768개 이진 특징(기물 6종 × 색 2 × 칸 64). 첫 은닉층이 **accumulator**(상위 엔진은 1024 이상, 일부 3072). 수를 둔 쪽·상대 쪽 두 관점의 accumulator를 이어 붙여 뉴런 1개의 출력층으로 간다.
- **효율적 갱신**: 조용한 수는 입력 2개, 잡기는 3개, 캐슬링은 4개가 바뀐다. 이전 단계 accumulator에서 해당 가중치 열을 빼고 더한다. 첫 층만 선형이라 이 방식이 가능하다.
- **정수 양자화**: 부동소수점으로 학습하고 정수로 변환해 증분 갱신 중 오차 누적을 막는다(QA=255, QB=64, SCALE=400).
- **효과**: 탐색 속도는 대략 절반으로 줄었지만 평가가 훨씬 정확해져 엔진이 더 강해졌다. Stockfish 12의 큰 향상이 NNUE 덕으로 서술된다. 정확한 날짜·Elo 수치는 이 글이 읽은 출처에서 확인하지 못했다. 이후 Komodo Dragon(2020-11-10), Fat Fritz 2.0(2021-02) 등이 채택했다.
- **CPU 추론 기법**: SIMD, copy-make, 지연 갱신, Finny 테이블.
- **의미**: 사람이 짠 점수표([기물 가치](#material-values), [기물-칸 표](#piece-square-tables))를 학습된 평가로 대체했지만 탐색은 그대로 알파-베타다. 신경망 + 고전 탐색의 결합이다.

## 그림으로 보기
```mermaid
flowchart LR
    B["보드 768 특징"] --> A["accumulator 첫 은닉층"]
    A --> H["두 관점 이어붙임"]
    H --> O["출력: 평가값"]
```

```mermaid
flowchart TD
    M["수를 둠"] --> D["바뀐 입력 2~4개"]
    D --> U["이전 accumulator에서 빼고 더함"]
    U --> E["평가 완료"]
```

## 예시
- Stockfish 같은 엔진은 탐색 중 수백만 번 평가해야 해서 GPU 없이 CPU만으로 빠른 신경망이 필요했다. NNUE가 그 답이다.
- 교육 포인트: "큰 모델이 늘 정답이 아니다. 문제 구조(수 하나의 변화는 작다)를 이용한 작은 모델이 이긴다."

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| NNUE | CPU용 증분 갱신 신경망 평가 |
| AlphaZero | 큰 신경망 + MCTS, GPU/TPU 중심 |
| 손수 짠 평가 함수 | 사람이 정한 항의 합 |
| [평가 함수](#chess-evaluation-function) | 상위 개념 |

## 더 읽을거리
- [NNUE (Chessprogramming wiki)](https://www.chessprogramming.org/NNUE) — 구조, 양자화, 채택 연표.
- [Stockfish 공식 블로그](https://stockfishchess.org/blog/) — 릴리스 목록(NNUE 설명은 짧음).
