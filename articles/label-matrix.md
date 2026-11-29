# 라벨 행렬 L

> 라벨링 함수(LF)들을 모든 데이터에 적용한 결과를 담은 표다. 행은 데이터, 열은 LF이고 칸에는 그 LF가 낸 라벨이 들어가며, 라벨을 안 붙인 칸(기권)은 -1이다.

## 쉽게 말하면
여러 심사위원(LF)이 모든 답안(데이터)을 훑고 각자 "맞음/틀림/모르겠음"을 적은 채점표다. 이 표 하나에서 어느 심사위원이 얼마나 많이 채점했는지, 서로 의견이 갈렸는지가 다 계산된다.

## 자세히
(Snorkel 공식 스팸 튜토리얼 소스를 직접 읽고 확인. 표는 이 환경에서 직접 계산한 장난감 예.)
- **정의**: `L[i, j]`는 j번째 LF가 i번째 데이터에 낸 라벨이고 기권은 -1(ABSTAIN)이다. `PandasLFApplier(lfs).apply(df)`로 만든다. LabelModel은 이 행렬만으로 LF의 정확도를 추정한다.
- **장난감 예**: 문장 8개와 LF 4개(`check out`, `check`, `http`, 짧은 글이면 HAM).

| 문장 | check_out | check | http | short_ham |
|---|---|---|---|---|
| check out my channel | 1 | 1 | -1 | -1 |
| check me out on insta | -1 | 1 | -1 | -1 |
| please check it out | -1 | 1 | -1 | -1 |
| I will check the oil | -1 | 1 | -1 | -1 |
| let me check my schedule | -1 | 1 | -1 | -1 |
| great song love it | -1 | -1 | -1 | 0 |
| visit http://spam.com now | -1 | -1 | 1 | 0 |
| subscribe to my channel | -1 | -1 | -1 | 0 |

- **열 방향 통계**: 커버리지(라벨이 -1이 아닌 비율)는 0.125, 0.625, 0.125, 0.375. 충돌(다른 LF와 라벨이 갈린 비율)은 http와 short_ham이 각각 0.125(7번째 문장에서 1 대 0).
- **행 방향 통계**: 어떤 LF도 라벨을 안 붙인 행은 0개다. 이런 행은 [미커버 데이터](#uncovered-data)로 훈련 라벨을 못 만든다.
- **희소성**: LF 대부분이 기권하므로 행렬은 -1로 가득하다. 커버리지가 낮은 LF를 넓힐지, 새 LF를 추가할지가 개선 방향이다.
- **한계(제안)**: 장난감 데이터는 8건이라 통계가 불안정하다. 실제 튜토리얼 데이터는 수천 건이다.

## 그림으로 보기
```mermaid
flowchart LR
  D["데이터 n건"] --> A["LF m개 적용"] --> L["L: n×m 행렬<br/>기권 = -1"]
  L --> S["lf_summary: 커버리지·중복·충돌"]
  L --> M["LabelModel: 정확도 추정 → 확률 라벨"]
```
```mermaid
flowchart TD
  R["행 = 데이터"] --- C["열 = LF"]
  C --> V["칸 = 라벨 또는 -1"]
```

## 예시
- 사내 문의 1만 건에 LF 12개를 적용해 L을 만들고 라벨이 하나도 없는 행의 수를 세어 새 LF가 필요한 영역을 찾는다.
- 교육 활용: 엑셀에서 문장×규칙 표를 직접 채우고 열·행 합계를 내 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 라벨 행렬 L | LF 출력의 원자료 표 |
| [lf_summary 표](#lf-summary-table) | L에서 계산한 지표 요약 |
| 확률 라벨 | LabelModel이 L을 합친 결과 |

## 더 읽을거리
- [Snorkel 스팸 튜토리얼 소스(GitHub)](https://github.com/snorkel-team/snorkel-tutorials/blob/master/spam/01_spam_tutorial.py) — L 생성과 LFAnalysis.
