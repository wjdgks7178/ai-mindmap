# 학습형 위치 임베딩

> 학습형 위치 임베딩(learned absolute position embedding)은 위치 0, 1, 2, …마다 **벡터를 하나씩 따로 두고 학습으로 값을 정하는** 방식이다. 간단하지만 학습 때 정한 최대 길이를 넘는 위치는 표현할 수 없다.

## 쉽게 말하면
좌석표를 떠올리면 된다. 극장에 좌석이 512개면 번호표도 512장만 인쇄한다. 513번째 손님이 오면 그 사람의 번호표가 없다. 학습형 위치 임베딩은 위치마다 번호표(벡터)를 따로 만들어 두는 방식이라 좌석 수가 곧 최대 길이다.

## 자세히
- **구조**: 크기 (최대 길이 × 임베딩 차원)의 표(lookup table)를 두고, i번째 토큰에 i번째 행을 더한다. 값은 모델 가중치처럼 학습된다. [사인·코사인 방식](#sinusoidal-position)이 공식으로 만든 고정 벡터를 쓰는 것과 대비된다.
- **대표 한도**(검색 결과 요약, 2차 출처): BERT 512, GPT-2 1024, GPT-3 2048로 흔히 인용된다.
- **약점 1 — 길이 한계**: 표 밖의 위치는 학습된 벡터가 없다. arXiv 2009.13658에서도 절대 위치 방식은 학습 최대 길이 밖에 적용할 수 없다고 지적한다.
- **약점 2 — 끝쪽 부족 학습**: 한 서베이(arXiv 2606.24937)는 최대 길이 끝 근처 임베딩이 덜 학습된다고 보고하지만 검증된 주장은 아니다.
- **약점 3 — 상대 거리 부재**: 위치마다 독립된 벡터라 "3칸 차이"라는 개념이 구조에 없다. 상대 위치 방식이 길이 일반화에서 훨씬 낫다는 보고가 있다(arXiv 2210.12574).
- 그래서 최근 LLM 다수가 [RoPE](#rope)나 [ALiBi](#alibi-position) 같은 방식으로 옮겨 갔다(이 글에서 모델별로 확인하지는 않았다).
- 장점: 구현이 단순하고 데이터에 맞게 위치 표현을 최적화할 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
  T["토큰 임베딩"] --> A["더하기"]
  P["위치 i"] --> L["위치 표에서 i번째 행"]
  L --> A
  A --> M["트랜스포머 층"]
```
```mermaid
flowchart TD
  X["입력 길이 ≤ 최대 길이"] --> OK["표에서 벡터 조회, 정상"]
  Y["입력 길이 > 최대 길이"] --> NO["해당 행 없음, 처리 불가"]
```

## 예시
- BERT 계열 모델에 긴 문서를 넣을 때 512토큰씩 잘라 처리해야 하는 이유가 이 한도다.
- 직접 확인: Hugging Face에서 `config.max_position_embeddings`를 열어 보면 위치 표의 크기를 볼 수 있다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 학습형 위치 임베딩 | 위치마다 학습된 벡터, 최대 길이 고정 |
| [사인·코사인](#sinusoidal-position) | 공식으로 만든 고정 벡터, 이론상 길이 제한 없지만 실제 외삽은 약함 |
| [RoPE](#rope) | Q·K를 회전해 상대 거리 표현 |
| [위치 인코딩](#positional-encoding) | 위 방식들의 상위 개념 |

## 더 읽을거리
- [Improve Transformer Models with Better Relative Position Embeddings](https://arxiv.org/pdf/2009.13658) — 절대 방식의 한계와 상대 방식 비교.
- [Learning Position — Trainable Embeddings from BERT to GPT](https://www.storminthecastle.com/posts/02_learned_embeddings/) — 학습형 임베딩 소개.
- [The Curious Case of Absolute Position Embeddings](https://arxiv.org/pdf/2210.12574) — 절대 위치 임베딩의 성질 분석.
