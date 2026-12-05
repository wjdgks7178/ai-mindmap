# 순환망 대 트랜스포머

> 순차 처리하는 순환 신경망(RNN)과, 전체를 한꺼번에 보는 트랜스포머의 차이. 병렬화와 장거리 의존성에서 트랜스포머가 우세해 많은 순차 과제의 주류가 바뀌었다.

## 쉽게 말하면
RNN은 책을 한 줄씩 읽으며 요약 메모를 계속 고쳐 쓰는 독자다. 트랜스포머는 책 전체를 책상에 펼쳐 놓고 필요한 쪽을 바로 찾아보는 독자다. 앞의 독자는 긴 책에서 앞부분을 잊기 쉽다.

## 자세히
- **RNN 구조**: 각 단계의 출력을 다음 단계 입력으로 되먹임하는 순환 연결, 은닉 상태가 메모리 역할. 텍스트·음성·시계열처럼 순서가 중요한 데이터에 쓰인다.
- **한계**: 전통적 RNN은 [기울기 소실](#vanishing-gradient) 때문에 장거리 의존성을 학습하기 어렵다.
- **LSTM(1997)**: Hochreiter와 Schmidhuber가 이를 해결하려고 도입해 장기 의존성용 표준 변종이 됐다. GRU는 더 계산 효율적인 대안.
- **트랜스포머**: 순환 대신 셀프 어텐션([Attention Is All You Need 2017](#attention-is-all-you-need-2017)). 장거리 의존성을 더 잘 다루고 병렬화가 쉬워 많은 순차 과제에서 지배적이 됐다.
- **RNN이 남은 곳**: 계산 효율, 실시간 처리, 데이터의 본질적 순차성이 중요한 경우.
- 선택은 과제·자원에 따라 다르다. 구조 분류는 [인코더 대 디코더](#encoder-vs-decoder).

## 그림으로 보기
```mermaid
flowchart LR
    x1["토큰1"] --> h1["상태1"] --> h2["상태2"] --> h3["상태3"]
    x2["토큰2"] --> h2
    x3["토큰3"] --> h3
```

```mermaid
flowchart TB
    T1["토큰1"] --- T2["토큰2"] --- T3["토큰3"]
    T1 --- T3
    N["트랜스포머: 모든 쌍을 직접 연결"]
```

## 예시
- 선택: 소형 기기의 실시간 센서 신호 처리는 RNN류가 쓰이는 경우가 있고, 긴 문서 이해는 트랜스포머가 일반적.
- 교육: "전달 게임(속삭이기) vs 회의실 전체 공유"로 장거리 정보 손실 체험.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| RNN | 순차 처리, 은닉 상태 메모리 |
| LSTM·GRU | 게이트로 장기 기억을 돕는 RNN 변종 |
| [트랜스포머](#transformer-attention) | 어텐션 기반 병렬 처리 |

## 더 읽을거리
- [Recurrent neural network (Wikipedia)](https://en.wikipedia.org/wiki/Recurrent_neural_network) — RNN·LSTM·쇠퇴.
- [Attention Is All You Need (Wikipedia)](https://en.wikipedia.org/wiki/Attention_Is_All_You_Need) — 순환 제거.
