# LiT5와 FiD 구조

> T5 인코더-디코더 모델에 Fusion-in-Decoder(FiD) 방식을 적용한 리스트와이즈 재순위화 모델(Tamber·Pradeep·Lin, arXiv 2312.16098). 220M~3B 규모로 더 큰 LLM 재순위화기와 견줄 만한 성능을 보인다고 보고한다.

## 쉽게 말하면
후보 문서마다 따로 읽어 요약 노트(인코딩)를 만들고, 마지막에 한 명의 심사위원(디코더)이 모든 노트를 한꺼번에 보고 순위를 말한다. 큰 모델 한 방에 읽히는 것보다 작은 모델 여러 번 읽기에 가깝다.

## 자세히
arXiv 2312.16098 HTML 본문 확인.
- **구조**: 질의-패시지 쌍을 **각각 따로 인코딩**하고 디코더가 연결된 표현에 주의를 기울이는 FiD 방식의 T5 인코더-디코더. 크기 220M(base)·770M(large)·3B(XL), T5 1.1 LM-Adapted 가중치에서 시작.
- **LiT5-Distill**: RankGPT-3.5·RankGPT-4 교사의 순위를 모방하도록 학습, 출력은 "[2] > [1] > … > [N]" 식 식별자 목록. 슬라이딩 윈도 20개, 스트라이드 10, 한 번 훑기.
- **LiT5-Score**: 질의응답용으로 학습된 FiD 모델의 **교차 주의(cross-attention)**에서 관련도 점수를 얻는다 → 패시지 관련도 라벨이 필요 없다. NQ·TriviaQA에서 100개 문맥으로 학습, **100개를 한 번에** 재순위화. 각 패시지 앞 접두 토큰의 점수는 0으로 만들면 효과가 좋아졌다.
- **결과(nDCG@10)**: SPLADE++ ED 상위 100개에 대해 LiT5-Distill-XL이 DL19~DL22에서 0.771·0.768·0.746·0.687, RankZephyr(7B)·RankGPT-4와 경쟁적이고 RankVicuna(7B)보다 우수. BM25 상위 100개에서는 DL19·DL20 모두 0.722(BM25 단독 0.506·0.480). BEIR QA에서는 모델이 커질수록 점수가 오르고 대체로 Distill이 Score보다 낫다.
- **효율**: Score는 Distill보다 계산이 적다(Distill은 슬라이딩 윈도로 같은 패시지를 다시 처리하고 출력 토큰이 많다). 큰 모델은 효과가 좋지만 FLOPs가 늘어난다.
- **한계(저자)**: Distill은 DL19~20에서 RankZephyr, DL21~22에서 RankGPT-4에 뒤진다(MS MARCO v1로만 학습했기 때문일 수 있다). Score-XL은 large보다 낮아 과적합 가능성(학습 1 에폭). 일부 BEIR 데이터는 시간 부족으로 미평가. FLAN-T5 대신 T5 1.1을 써 제로샷 주장을 보존.

## 그림으로 보기
```mermaid
flowchart LR
    P1["질의+패시지1"] --> E1["인코더"]
    P2["질의+패시지2"] --> E2["인코더"]
    Pn["질의+패시지n"] --> En["인코더"]
    E1 --> D["디코더(연결된 표현에 주의)"]
    E2 --> D
    En --> D
    D --> O["[2] > [1] > ... 순위"]
```
```mermaid
flowchart TD
    DS["LiT5-Distill: 교사 순위 모방, 윈도 20"] --- SC["LiT5-Score: 교차 주의 점수, 100개 한 번에"]
```

## 예시
검색 상위 100개를 LiT5-Score로 한 번에 점수화해 순위를 만들거나, LiT5-Distill로 20개 윈도를 10개씩 밀며 정렬한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| LiT5 | T5 FiD 기반 소형 재순위화 |
| [RankZephyr](#rankzephyr) | 디코더형 오픈 LLM |
| [RankGPT](#rankgpt-permutation-generation) | 상용 LLM 프롬프팅 |

## 더 읽을거리
- [Scaling Down, LiTting Up (arXiv 2312.16098)](https://arxiv.org/abs/2312.16098) — 구조·결과·한계(HTML 확인).
