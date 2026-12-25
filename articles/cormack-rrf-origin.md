# RRF의 기원

> 상호 순위 융합(Reciprocal Rank Fusion, RRF)은 Cormack·Clarke·Büttcher가 SIGIR 2009 단신 논문에서 제안한, 여러 검색 시스템의 순위를 **점수 없이 순위만으로** 합치는 아주 단순한 방법이다. 원래는 학습 기반 순위 방법을 연구하다 기준선(baseline)으로 만든 것이 의외로 강했다.

## 쉽게 말하면
여러 심사위원이 각자 순위를 매겼다. 점수 기준이 제각각이니 점수는 못 합친다. 대신 "각 심사위원 순위의 역수"를 더해 합산한다. 1등은 크게, 100등은 거의 0에 가깝게 반영하되, 몇몇 심사위원이 높게 준 항목은 올라온다.

## 자세히 (논문 본문 직접 읽음)
- **공식**: RRFscore(d) = Σ_{r∈R} 1 / (k + r(d)), r(d)는 시스템 r에서 문서 d의 순위, **k = 60**. 순위를 더하는 단순한 점수식이다.
- **직관(저자)**: 높은 순위가 더 중요하지만 낮은 순위의 중요도도 지수 함수처럼 순식간에 사라지지 않는다. 상수 k는 **한 시스템이 이상치처럼 높은 순위를 주는 영향**을 완화한다.
- **경쟁 방법**: Condorcet Fuse(문서 쌍마다 입력 순위의 다수결로 정렬), CombMNZ(점수 합 × 상위 컷오프 안에 든 시스템 수; 시스템별 점수 함수 필요).
- **실험**: Wumpus Search 설정 30개로 TREC 4개 컬렉션 파일럿(Table 1: k=60에서 MAP .2145, Condorcet .2074, CombMNZ .2039, 최고 개별 .2016) → 실제 TREC 참가 제출물(TREC 3·5·9, 2004 Robust) → LETOR 3 메타 학습기. 저자 결론: RRF가 Condorcet·CombMNZ·최고 시스템을 **평균 4~5%** 앞섰다(부호 검정: Condorcet 상대 7번 모두 우위 p≈0.008, CombMNZ는 7번 중 6번 p≈0.04). TREC 9에서는 사람이 개입한 최고 순위가 더 좋았다. LETOR 3 전체(583,850 문서-쿼리 쌍)에서 RRF MAP 0.6051로 ListNet·RankSVM 등 개별 학습 순위 방법을 모두 앞섰고(p<.003), CombMNZ는 소폭 앞섰으나 유의하지 않았다.
- **장점(저자)**: 특별한 투표 알고리즘이나 전역 정보 없이 시스템별로 순위를 더해 나가면 되므로 메모리가 적다. 점수 스케일을 신경 쓸 필요가 없다. RRF가 Condorcet보다 나은 이유로 "한두 시스템이 높게 평가한 문서가 인기 문서보다 크게 올라올 수 있는 다양성 활용"을 **추측**한다(확정 아님).
- **한계**: 4쪽 단신, 텍스트 검색·TREC/LETOR 환경 결과. 현대 하이브리드 검색(BM25+벡터)에 같은 이득이 난다는 것은 별도 확인이 필요하다.

## 그림으로 보기
```mermaid
flowchart LR
  A["시스템 A 순위"] --> F["문서별 Σ 1/(60+순위)"]
  B["시스템 B 순위"] --> F
  C["시스템 C 순위"] --> F
  F --> R["융합 순위"]
```
```mermaid
flowchart TD
  P["파일럿: Wumpus 30개 구성"] --> T["TREC 제출 순위 융합"]
  T --> L["LETOR 3 메타 학습기"]
  L --> C["결론: 4~5% 우위"]
```

## 예시
```python
def rrf(rankings, k=60):
    score = {}
    for r in rankings:                      # 각 r: 문서 id 리스트(순위순)
        for rank, d in enumerate(r, 1):
            score[d] = score.get(d, 0) + 1/(k + rank)
    return sorted(score, key=score.get, reverse=True)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| RRF | 순위의 역수 합, 점수 불필요 |
| Condorcet Fuse | 쌍별 다수결 |
| CombMNZ | 점수 합×등장 횟수 |
| [순위 상수 k](#rank-constant-k) | 이 논문에서 60으로 고정 |

## 더 읽을거리
- [Cormack, Clarke, Büttcher — Reciprocal Rank Fusion outperforms Condorcet and individual Rank Learning Methods (SIGIR 2009)](https://cormack.uwaterloo.ca/cormacksigir09-rrf.pdf) — 직접 읽음.
